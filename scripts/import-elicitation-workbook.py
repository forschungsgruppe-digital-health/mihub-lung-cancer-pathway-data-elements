#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Wandelt eine ausgefüllte Excel-Erhebungs-Vorlage in YAML-Datenelement-ENTWÜRFE um.

Die erzeugten YAMLs sind bewusst nur ein Ausgangspunkt (publication_status: AuthorDraft):
Codings, Standard-Mappings und die endgültige semantische Definition bleiben Aufgabe des
MI-Teams. Es wird NICHTS committet und der Bestand unter `elements/` wird NICHT überschrieben —
die Entwürfe landen in einem Staging-Verzeichnis (Default: `elements/_incoming/`, gitignored).

Aufruf:
  pip install openpyxl
  python scripts/import-elicitation-workbook.py ausgefuellt.xlsx
  python scripts/import-elicitation-workbook.py ausgefuellt.xlsx --out /tmp/drafts --validate

Danach Dubletten prüfen:  python scripts/check-duplicates.py --candidates <out-dir>
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
import uuid
from datetime import date, datetime, timezone
from pathlib import Path

import yaml
from openpyxl import load_workbook

import _elicitation as E
from _marking import with_header
import importlib.util as _ilu

_spec = _ilu.spec_from_file_location("schema_2_0", Path(__file__).with_name("migrations") / "schema_2_0.py")
M = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(M)  # Zuordnungen für Schema 2.0 (Frequenz, Rollen, Rolle der Codings)
SOURCES = {s["id"]: s for s in yaml.safe_load((E.ROOT / "registry" / "sources.yaml").read_text())["sources"]}


def roles_or_none(text: str):
    """Rollen-Codes aus Freitext (Rollenwörter wie im Katalog oder Bezeichnungen aus registry/roles.yaml)."""
    labels = {r["label_de"]: r["id"] for r in E._registry("roles.yaml", "roles")}
    try:
        return M.parse_roles(text)
    except SystemExit:
        parts = [p.strip() for p in re.split(r" / | \+ |,", text) if p.strip()]
        if parts and all(p in labels for p in parts):
            return [labels[p] for p in parts], None
        return None


def frequency_or_none(text: str):
    if text in M.FREQUENCY:
        return M.copy.deepcopy(M.FREQUENCY[text])
    if text in M.PATTERNS:
        return {"patterns": [text]}
    return None

_UMLAUT = {"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue"}


def camel_name(label: str) -> str:
    """Erzeugt einen schema-konformen camelCase-`name` aus einer deutschen Bezeichnung."""
    for k, v in _UMLAUT.items():
        label = label.replace(k, v)
    label = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode()
    words = [w for w in re.split(r"[^A-Za-z0-9]+", label) if w]
    if not words:
        return "neuesDatenelement"
    head, *tail = words
    name = head[:1].lower() + head[1:] + "".join(w[:1].upper() + w[1:] for w in tail)
    if not re.match(r"^[a-z]", name):
        name = "x" + name
    return re.sub(r"[^A-Za-z0-9]", "", name)


def _rows(ws, columns) -> list[dict]:
    """Zeilen eines Blatts, Spalten über die Kopfzeile zugeordnet (robust gegen eingefügte Spalten)."""
    return E.rows_by_header(ws, columns)


def build_flows(flow_rows: list[dict], local_id: str) -> list[dict]:
    flows = []
    for fr in flow_rows:
        if fr.get("local_id") != local_id:
            continue
        system = E.map_value(fr.get("system"), E.SYSTEM_LAYMEN, default="other")
        usage = E.map_value(fr.get("usage_type"), E.USAGE_LAYMEN, default="other")
        flow = {"system": system, "usage_type": usage}
        if fr.get("system_label"):
            flow["system_label"] = fr["system_label"]
        if fr.get("actor_role"):
            parsed = roles_or_none(fr["actor_role"])
            if parsed:
                flow["actor_roles"] = parsed[0]
            else:
                flow["notes"] = f"Rolle laut Erhebung: {fr['actor_role']} (vom MI-Team zuzuordnen)"
        sector = E.map_value(fr.get("sector"), E.SECTOR_LAYMEN, default="")
        if sector:
            flow["sector"] = sector
        mand = E.map_value(fr.get("mandatory"), E.JA_NEIN, default=None)
        if isinstance(mand, bool):
            flow["mandatory"] = mand
        if fr.get("notes"):
            flow["notes"] = f"{flow['notes']}; {fr['notes']}" if flow.get("notes") else fr["notes"]
        flows.append(flow)
    return flows


def build_codings(code_rows: list[dict], local_id: str) -> list[dict]:
    """value_set.codings[] aus dem Blatt 'Codes' (System + Code Pflicht)."""
    codings = []
    for cr in code_rows:
        if cr.get("local_id") != local_id:
            continue
        system, code = cr.get("terminology_system", "").strip(), cr.get("code", "").strip()
        if not (system and code):
            continue
        c = {"system": system, "code": code}
        # Anzeigetexte von KDL, ICD-O-3 und ICF vorläufig nicht übernehmen (NOTICE.md, Audit-Log §33)
        if cr.get("display") and system not in ("kdl", "icd-o-3", "icf"):
            c["display"] = cr["display"]
        codings.append(c)
    return codings


def to_element(er: dict, flow_rows: list[dict], code_rows: list[dict], today: str) -> dict:
    phase = E.map_value(er.get("phase"), E.PHASE_LAYMEN, default="")
    if phase == "other" or not phase:
        other = (er.get("phase_other") or "newphase").lower()
        for k, v in _UMLAUT.items():
            other = other.replace(k.lower(), v.lower())
        phase = re.sub(r"[^a-z]", "", other)[:40] or "newphase"
    name = camel_name(er.get("label_de", ""))
    datatype = E.map_value(er.get("datatype"), E.DATATYPE_LAYMEN, default="string")
    cardinality = E.map_value(er.get("cardinality"), E.CARDINALITY_LAYMEN, default="0..1")

    doc: dict = {
        "id": f"mihub.lung.{phase}.{name}.v0.1",
        "uuid": str(uuid.uuid4()),
        "schema_version": "2.1",
        "name": name,
        "label_de": er.get("label_de", ""),
        "definition_de": er.get("definition_de", ""),
        "phase": phase,
        "datatype": datatype,
        "cardinality": cardinality,
    }
    if er.get("tumor_entity"):
        ents = [e.strip() for e in er["tumor_entity"].replace(";", ",").split(",") if e.strip()]
        out = []
        for e in ents or ["NSCLC", "SCLC"]:
            for x in (["NSCLC", "SCLC"] if e == "lung_cancer_any" else [e]):
                if x not in out:
                    out.append(x)
        doc["tumor_entity"] = out
    category = E.map_value(er.get("category"), E.CATEGORY_LAYMEN, default="")
    if category in E.CATEGORY_LAYMEN.values():
        doc["category"] = category
    if er.get("unit"):
        doc["units"] = [er["unit"]]

    # value_set: Binding + Status (Roh-Enums aus strikten Dropdowns) + Codings (Blatt 'Codes')
    codings = build_codings(code_rows, er.get("local_id", ""))
    vs: dict = {}
    if er.get("binding_strength"):
        vs["binding_strength"] = er["binding_strength"]
    if er.get("standard_binding_status"):
        vs["standard_binding_status"] = er["standard_binding_status"]
    if codings:
        vs["codings"] = codings
    if vs:
        doc["value_set"] = M.migrate_value_set(name, datatype, vs, {})

    # standard_mappings: primäres Ziel (MI-Team ergänzt Profil/Pfad)
    if er.get("standard_primary"):
        doc["standard_mappings"] = [{"standard": er["standard_primary"]}]

    care: dict = {}
    todo: list[str] = []
    if er.get("trigger"):
        care["trigger"] = er["trigger"]
    if er.get("frequency_pattern"):
        fr = frequency_or_none(er["frequency_pattern"])
        if fr:
            care["frequency"] = fr
        else:
            todo.append(f"Erhebungsfrequenz laut Erhebung: {er['frequency_pattern']} — als frequency strukturieren.")
    if er.get("responsible_role"):
        parsed = roles_or_none(er["responsible_role"])
        if parsed:
            care["responsible_roles"] = parsed[0]
            if parsed[1]:
                care["role_notes"] = parsed[1]
        else:
            todo.append(f"Verantwortliche Rolle laut Erhebung: {er['responsible_role']} — Rollen aus registry/roles.yaml zuordnen.")
    flows = build_flows(flow_rows, er.get("local_id", ""))
    if flows:
        care["data_flows"] = flows
    if care:
        doc["care_process"] = care

    if er.get("guideline_source") or er.get("guideline_section"):
        label = er.get("guideline_source") or "andere"
        ids = [sid for sid, s in SOURCES.items() if s.get("label") == label]
        ref = {"source": ids[0] if len(ids) == 1 else label, "section": er.get("guideline_section", "")}
        if len(ids) != 1:
            todo.append(f"Quelle „{label}“ in registry/sources.yaml zuordnen bzw. dort eintragen (Version, URL).")
        if er.get("recommendation_grade") and er["recommendation_grade"] != "n/a":
            ref["recommendation_grade"] = er["recommendation_grade"]
        if er.get("evidence_level") and er["evidence_level"] != "n/a":
            scale = (SOURCES.get(ref["source"]) or {}).get("evidence_scale", "none")
            try:
                ref["evidence_level"] = M.evidence_level(er["evidence_level"], scale)
            except SystemExit:
                todo.append(f"Evidenzlevel laut Erhebung: {er['evidence_level']} — mit Skala eintragen.")
        doc["evidence"] = {"guideline_references": [ref]}

    issues = []
    if er.get("notes"):
        issues.append(er["notes"])
    issues.extend(todo)
    issues.append("Aus Excel-Erhebung importiert — Codes/Mappings/Definition und Rolle der Codings durch MI-Team zu finalisieren.")
    doc["issues"] = M.structure_issues(issues)

    doc["iso13972_metadata"] = {
        "keywords": ["Lungenkarzinom", phase],
        "version_number": "0.1.0",
        "creation_date": today,
        "publication_status": "AuthorDraft",
        "publisher": "MiHUB Konsortium AP8",
        "language": ["de"],
        "license": "CC-BY-4.0",
        "authors": [er.get("contact") or "Klinik-Spur (Excel-Import)"],
    }
    doc["provenance"] = {
        "reviewers": [],
        "origin": {"type": "expert-erhebung", "description": "Import aus einer Excel-Erhebungsmappe", "date": today},
        "history": [{"version": "0.1.0", "date": today,
                     "changes": [{"date": today, "change": "Entwurf aus Excel-Erhebung importiert"}]}],
    }
    return doc


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workbook")
    ap.add_argument("--out", default=str(E.ROOT / "elements" / "_incoming"))
    ap.add_argument("--validate", action="store_true", help="scripts/validate.py über die Entwürfe laufen lassen")
    args = ap.parse_args()

    wb = load_workbook(args.workbook, data_only=True)
    if "Datenelemente" not in wb.sheetnames:
        print("FEHLER: Blatt 'Datenelemente' nicht gefunden.", file=sys.stderr)
        return 2
    elem_rows = _rows(wb["Datenelemente"], E.ELEMENT_COLUMNS)
    flow_rows = _rows(wb["Datennutzung"], E.FLOW_COLUMNS) if "Datennutzung" in wb.sheetnames else []
    code_rows = _rows(wb["Codes"], E.CODE_COLUMNS) if "Codes" in wb.sheetnames else []
    today = datetime.now(timezone.utc).date().isoformat()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for er in elem_rows:
        if E.is_example(er.get("local_id")):
            print(f"  ignoriert (Beispielzeile): {er.get('local_id')}")
            continue
        if not er.get("label_de"):
            print(f"  übersprungen (Bezeichnung fehlt): {er.get('local_id')}")
            continue
        if not er.get("definition_de"):
            # Klinische Mappen enthalten oft nur Bezeichnungen (z. B. Export des Katalogs ohne Definitionsspalte):
            # Entwurf trotzdem erzeugen, Platzhalter setzen und als offenen Punkt markieren.
            er["definition_de"] = "TBD — klinische Definition fehlt in der Erhebung (vom MI-Team mit den Einreichenden zu ergänzen)."
            er["_definition_missing"] = True
        doc = to_element(er, flow_rows, code_rows, today)
        if er.get("_definition_missing"):
            doc["issues"] = M.structure_issues(["Klinische Definition fehlte in der Excel-Erhebung — Platzhalter, bitte ergänzen."]
                                               + [i["text"] for i in doc.get("issues") or []])
        fp = out_dir / f"{doc['phase']}__{doc['name']}.yaml"
        fp.write_text(with_header(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False), "AuthorDraft"), encoding="utf-8")
        written.append(fp)
        print(f"  -> {fp.relative_to(E.ROOT) if E.ROOT in fp.parents else fp}  (id: {doc['id']})")

    print(f"\n{len(written)} Entwurf/Entwürfe in {out_dir}")
    print("Nächste Schritte: 1) Dubletten prüfen  python scripts/check-duplicates.py --candidates "
          f"{out_dir}\n                  2) MI-Team: Codes/Mappings ergänzen, dann nach elements/<phase>/ verschieben")

    if args.validate and written:
        print("\n--- Schema-Validierung der Entwürfe ---")
        subprocess.run([sys.executable, str(E.ROOT / "scripts" / "validate.py"), *map(str, written)])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
