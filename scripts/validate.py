#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Validiert alle YAML-Datenelemente gegen schemas/data-element.schema.json.

Aufruf:
  python scripts/validate.py                 # validiert alle elements/<phase>/*.yaml
  python scripts/validate.py path/to.yaml    # validiert eine Datei
  python scripts/validate.py elements/palliative/   # validiert alle *.yaml eines Ordners
  python scripts/validate.py --help

Exit-Codes: 0 = alle Dateien gültig, 1 = mindestens eine Datei ungültig oder nicht lesbar,
2 = falscher Aufruf.

Zusätzlich zur Schema-Prüfung (Konsistenz über Dateien hinweg):
  - `id` = mihub.lung.<phase>.<name>.v<major>.<minor> (Phase und Name stimmen mit den Feldern überein)
  - Dateiname = `name`, Ordner passt zur Phase (screening, initial-entry, follow-up, surveillance, palliative, primary-care)
  - `id`, `name`, `uuid` sind katalogweit eindeutig
  - `related_elements[].target` ist die vollständige `id` eines existierenden Datenelements (keine Selbstreferenz)
  - Formate laut Schema (`date`, `uuid`) werden geprüft
  - Die erste Zeile jeder Elementdatei unter elements/<phase>/ nennt Status und KI-Nutzung (`scripts/_marking.py`)
  - `iso13972_metadata.language` enthält `en` nur, wenn die englischen Inhalte gepflegt sind
  - Verweise auf die Verzeichnisse existieren (Schema 2.0): `guideline_references[].source` und
    `care_process.frequency.schedules[].source` in registry/sources.yaml, `provenance.verification[].run` in
    registry/verification-runs.yaml; `issues[].id` ist im Element eindeutig
  - Teil-Ganzes (`hasPart`/`isPartOf`) und Ober-/Unterbegriff (`generalizes`/`specializes`) stehen in
    beiden Elementen (docs/methodology.md §3.2); eine fehlende Gegenrichtung ist ein Fehler, außer bei den
    in RECIPROCITY_PENDING genannten, offen dokumentierten Fällen (dort nur ein Hinweis)

Nur Hinweise (kein Fehler, Exit-Code unverändert):
  - Zyklen über `dependsOn` (A -> B -> A); Semantik von dependsOn offen (Issue #21)
  - lokaler Code (`system: local-no-standard-binding`) bei `value_set.standard_binding_status` ungleich
    `no-standard-found` (Regel für gemischte Wertebereiche offen, Issue #23)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml  # PyYAML
from jsonschema import Draft202012Validator

from _marking import header_error

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "data-element.schema.json"


def rel(path: Path) -> str:
    """Pfad relativ zum Repo-Root, sonst der unveränderte Pfad (z. B. Staging-Verzeichnisse)."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def load_schema() -> dict:
    with SCHEMA_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def collect_files(args: list[str]) -> list[Path]:
    """Dateien wie angegeben; Ordner werden zu ihren *.yaml (auch in Unterordnern) aufgelöst."""
    if not args:
        return sorted((ROOT / "elements").glob("*/*.yaml"))
    files: list[Path] = []
    for a in args:
        p = Path(a)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.yaml")))
        else:
            files.append(p)
    return files


def validate_file(validator: Draft202012Validator, path: Path) -> list[str]:
    try:
        with path.open(encoding="utf-8") as f:
            doc = yaml.safe_load(f)
    except OSError as e:
        return [f"Datei nicht lesbar: {e.strerror or e}"]
    except UnicodeDecodeError as e:
        return [f"Datei nicht lesbar: keine gültige UTF-8-Kodierung ({e.reason} an Position {e.start})"]
    except yaml.YAMLError as e:
        return [f"YAML parse error: {e}"]
    errors = list(validator.iter_errors(doc))
    return [f"{'.'.join(str(p) for p in e.absolute_path) or '<root>'}: {e.message}" for e in errors]


PHASE_DIRS = {"followup": "follow-up", "primarycare": "primary-care", "initialentry": "initial-entry"}

# Beziehungen, die in beiden Elementen gepflegt werden müssen (docs/methodology.md §3.2)
INVERSE_RELATION = {"hasPart": "isPartOf", "isPartOf": "hasPart",
                    "generalizes": "specializes", "specializes": "generalizes"}
# Bekannte, offen dokumentierte Fälle ohne Gegenrichtung (Quelle, Relation, Ziel) mit Grund.
# Sie werden nur als Hinweis gemeldet; nach der Klärung den Eintrag entfernen.
RECIPROCITY_PENDING = {
    ("mihub.lung.primarycare.currentTumorStatus.v0.1", "generalizes",
     "mihub.lung.followup.recurrenceOrSecondPrimary.v0.1"):
        "Gegenrichtung erst nach der Entscheidung zu Issue #31 (docs/audit-log.md §21)",
    ("mihub.lung.primarycare.tumorBoardDecision.v0.1", "hasPart",
     "mihub.lung.followup.curativeRecurrencePotential.v0.1"):
        "Ziel führt dependsOn auf die Quelle; offen, ob isPartOf das dependsOn ersetzt (docs/audit-log.md §21)",
}


def load_doc(path: Path) -> dict | None:
    try:
        with path.open(encoding="utf-8") as f:
            doc = yaml.safe_load(f)
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return None
    return doc if isinstance(doc, dict) else None


def registry_ids(name: str, key: str) -> set[str]:
    """ids eines Verzeichnisses unter registry/ (leer, wenn die Datei fehlt)."""
    fp = ROOT / "registry" / name
    if not fp.exists():
        return set()
    return {str(x["id"]) for x in (yaml.safe_load(fp.read_text(encoding="utf-8")) or {}).get(key) or []}


SOURCE_IDS = registry_ids("sources.yaml", "sources")
RUN_IDS = registry_ids("verification-runs.yaml", "runs")


def registry_errors(doc: dict) -> list[str]:
    """Verweise auf registry/ und eindeutige issue-ids."""
    errs: list[str] = []
    for i, r in enumerate((doc.get("evidence") or {}).get("guideline_references") or []):
        if r.get("source") not in SOURCE_IDS:
            errs.append(f"evidence.guideline_references.{i}.source: '{r.get('source')}' fehlt in registry/sources.yaml")
    for i, sc in enumerate(((doc.get("care_process") or {}).get("frequency") or {}).get("schedules") or []):
        if sc.get("source") and sc["source"] not in SOURCE_IDS:
            errs.append(f"care_process.frequency.schedules.{i}.source: '{sc['source']}' fehlt in registry/sources.yaml")
    for i, v in enumerate((doc.get("provenance") or {}).get("verification") or []):
        if v.get("run") not in RUN_IDS:
            errs.append(f"provenance.verification.{i}.run: '{v.get('run')}' fehlt in registry/verification-runs.yaml")
    ids = [x.get("id") for x in doc.get("issues") or [] if isinstance(x, dict)]
    for d in sorted({x for x in ids if ids.count(x) > 1}):
        errs.append(f"issues: id {d} mehrfach vergeben")
    return errs


def catalog_index() -> dict[str, dict]:
    """id -> doc für alle Datenelemente unter elements/ (Grundlage der Verweisprüfung)."""
    index: dict[str, dict] = {}
    for fp in sorted((ROOT / "elements").glob("*/*.yaml")):
        doc = load_doc(fp)
        if doc and doc.get("id"):
            index[str(doc["id"])] = doc
    return index


# Englische Felder, die gepflegt sein müssen, bevor `language` den Wert en tragen darf.
# definition_en zählt mit, sobald das Schema das Feld kennt.
def english_fields(schema: dict) -> list[str]:
    return [f for f in ("label_en", "definition_en") if f in (schema.get("properties") or {})]


def reciprocity_messages(doc: dict | None, all_docs: dict[str, dict]) -> tuple[list[str], list[str]]:
    """Fehlende Gegenrichtung von hasPart/isPartOf und generalizes/specializes: (Fehler, Hinweise)."""
    errs: list[str] = []
    notes: list[str] = []
    if not doc:
        return errs, notes
    eid = str(doc.get("id", ""))
    for i, r in enumerate(doc.get("related_elements") or []):
        rel, t = (r or {}).get("relation"), str((r or {}).get("target", ""))
        inv = INVERSE_RELATION.get(rel)
        target = all_docs.get(t)
        if not inv or not target or t == eid:
            continue
        back = [x for x in (target.get("related_elements") or [])
                if isinstance(x, dict) and str(x.get("target", "")) == eid and x.get("relation") == inv]
        if back:
            continue
        msg = (f"related_elements.{i}: {rel} '{t}' ohne Gegenrichtung "
               f"(im Ziel fehlt {inv} '{eid}'; docs/methodology.md §3.2)")
        reason = RECIPROCITY_PENDING.get((eid, rel, t))
        if reason:
            notes.append(f"{msg} – offen: {reason}")
        else:
            errs.append(msg)
    return errs, notes


def binding_notes(doc: dict | None) -> list[str]:
    """Hinweis: lokaler Code bei einem Bindungsstatus ungleich no-standard-found (Issue #23)."""
    notes: list[str] = []
    if not isinstance(doc, dict) or not isinstance(doc.get("value_set"), dict):
        return notes
    vs = doc["value_set"]
    status = vs.get("standard_binding_status")
    for c in vs.get("codings") or []:
        if isinstance(c, dict) and c.get("system") == "local-no-standard-binding" and status != "no-standard-found":
            notes.append(f"lokaler Code {c.get('code')} bei standard_binding_status={status} "
                         f"(Schema value_set.codings[].system; Issue #23)")
    return notes


def depends_on_cycles(all_docs: dict[str, dict]) -> list[list[str]]:
    """Einfache Zyklen über dependsOn (id -> target), je Zyklus einmal, beginnend beim kleinsten Knoten."""
    graph: dict[str, list[str]] = {}
    for eid, d in all_docs.items():
        for r in (d.get("related_elements") or []) if isinstance(d, dict) else []:
            if isinstance(r, dict) and r.get("relation") == "dependsOn":
                t = str(r.get("target", ""))
                if t in all_docs and t != eid:
                    graph.setdefault(eid, []).append(t)
    nodes = sorted(graph)
    order = {n: i for i, n in enumerate(nodes)}
    cycles: list[list[str]] = []
    for start in nodes:
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            for nxt in sorted(set(graph.get(node, [])), reverse=True):
                if nxt == start:
                    cycles.append(path + [start])
                elif nxt in order and order[nxt] > order[start] and nxt not in path:
                    stack.append((nxt, path + [nxt]))
    return sorted(cycles)


def consistency_errors(path: Path, doc: dict | None, known_ids: set[str], en_fields: list[str]) -> list[str]:
    """Konsistenzprüfungen; bei ungültiger Struktur (Schema-Fehler) bricht sie mit einer Meldung ab."""
    try:
        return _consistency_errors(path, doc, known_ids, en_fields)
    except (AttributeError, TypeError, KeyError) as e:
        return [f"Konsistenzprüfung abgebrochen (Struktur ungültig, siehe Schema-Fehler): {type(e).__name__}: {e}"]


def _consistency_errors(path: Path, doc: dict | None, known_ids: set[str], en_fields: list[str]) -> list[str]:
    if not doc:
        return []
    errs: list[str] = []
    phase, name, eid = doc.get("phase"), doc.get("name"), str(doc.get("id", ""))
    if phase and name and not eid.startswith(f"mihub.lung.{phase}.{name}.v"):
        errs.append(f"id: '{eid}' passt nicht zu phase '{phase}' und name '{name}'")
    vn = str((doc.get("iso13972_metadata") or {}).get("version_number", ""))
    m = re.search(r"\.v(\d+)\.(\d+)$", eid)
    if m and vn and ".".join(vn.split(".")[:2]) != f"{m.group(1)}.{m.group(2)}":
        errs.append(f"id-Suffix v{m.group(1)}.{m.group(2)} passt nicht zu version_number {vn} (Regel: docs/howto-add-element.md §C)")
    langs = (doc.get("iso13972_metadata") or {}).get("language") or []
    if isinstance(langs, list) and {"en", "eng"} & set(langs) and not all(doc.get(f) for f in en_fields):
        errs.append("iso13972_metadata.language: Englisch nur angeben, wenn die englischen Inhalte gepflegt sind "
                    f"({', '.join(en_fields)})")
    hist = (doc.get("provenance") or {}).get("history") or []
    if hist and vn and hist[-1].get("version") != vn:
        errs.append(f"provenance.history: letzter Eintrag {hist[-1].get('version')} ≠ version_number {vn}")
    try:
        inside = path.resolve().relative_to((ROOT / "elements").resolve())
    except ValueError:
        inside = None
    if inside is not None and len(inside.parts) == 2:
        if name and path.stem != name:
            errs.append(f"Dateiname '{path.name}' entspricht nicht name '{name}'")
        if phase and inside.parts[0] != PHASE_DIRS.get(phase, phase):
            errs.append(f"Ordner '{inside.parts[0]}' passt nicht zu phase '{phase}' (erwartet '{PHASE_DIRS.get(phase, phase)}')")
        marking = header_error(path.read_text(encoding="utf-8"), str((doc.get("iso13972_metadata") or {}).get("publication_status", "")))
        if marking:
            errs.append(marking)
    errs.extend(registry_errors(doc))
    for i, r in enumerate(doc.get("related_elements") or []):
        t = str((r or {}).get("target", ""))
        if t == eid:
            errs.append(f"related_elements.{i}.target: Selbstreferenz")
        elif t not in known_ids:
            errs.append(f"related_elements.{i}.target: '{t}' ist keine id eines existierenden Datenelements")
    return errs


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Validiert YAML-Datenelemente gegen schemas/data-element.schema.json und prüft die "
                    "Konsistenz über Dateien hinweg (id, Dateiname, Ordner, Eindeutigkeit, Verweise).",
        epilog="Exit-Codes: 0 = alle gültig, 1 = mindestens eine Datei ungültig oder nicht lesbar, 2 = falscher Aufruf.")
    ap.add_argument("paths", nargs="*", metavar="PFAD",
                    help="YAML-Datei(en) oder Ordner; ohne Angabe alle elements/<phase>/*.yaml")
    args = ap.parse_args(argv)
    # Ausgabe immer als UTF-8: Meldungen enthalten Zeichen wie "≠" und "·" und zitieren YAML-Inhalte;
    # die Standardkodierung von Windows (cp1252) bricht sonst bei umgeleiteter Ausgabe ab
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    schema = load_schema()
    # format_checker: sonst prüft jsonschema die im Schema deklarierten Formate (date, uuid) nicht
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    files = collect_files(args.paths)
    if not files:
        print("Keine YAML-Dateien gefunden.")
        return 0
    index = catalog_index()
    docs = {f: load_doc(f) for f in files}
    known_ids = set(index) | {str(d["id"]) for d in docs.values() if d and d.get("id")}
    # katalogweite Eindeutigkeit (über alle Elemente + die geprüften Dateien)
    seen: dict[tuple[str, str], list[str]] = {}
    for d in list(index.values()) + [d for d in docs.values() if d]:
        for key in ("id", "name", "uuid"):
            if d.get(key):
                seen.setdefault((key, str(d[key])), [])
                if d.get("id") not in seen[(key, str(d[key]))]:
                    seen[(key, str(d[key]))].append(str(d.get("id")))
    dup = {k: v for k, v in seen.items() if len(v) > 1}
    # Gegenrichtung: geprüfte Dateien gehen den Elementen unter elements/ mit gleicher id vor
    all_docs = dict(index)
    all_docs.update({str(d["id"]): d for d in docs.values() if d and d.get("id")})
    failed = 0
    for f in files:
        errors = validate_file(validator, f) + consistency_errors(f, docs.get(f), known_ids, english_fields(schema))
        try:
            rec_errs, rec_notes = reciprocity_messages(docs.get(f), all_docs)
        except (AttributeError, TypeError) as e:
            rec_errs, rec_notes = [f"Prüfung der Gegenrichtung abgebrochen (Struktur ungültig): {type(e).__name__}: {e}"], []
        errors += rec_errs
        d = docs.get(f) or {}
        for key in ("id", "name", "uuid"):
            if d.get(key) and (key, str(d[key])) in dup:
                errors.append(f"{key}: '{d[key]}' ist nicht eindeutig (auch in {', '.join(x for x in dup[(key, str(d[key]))] if x != d.get('id'))})")
        if errors:
            failed += 1
            print(f"FAIL  {rel(f)}")
            for err in errors:
                print(f"      - {err}")
        else:
            print(f"OK    {rel(f)}")
        for note in rec_notes + binding_notes(docs.get(f)):
            print(f"      Hinweis: {note}")
    # dependsOn-Zyklen: nur Hinweis, bis die Semantik entschieden ist (Issue #21); nur Zyklen mit geprüften Dateien
    checked = {str(d["id"]) for d in docs.values() if d and d.get("id")}
    for cyc in depends_on_cycles(all_docs):
        if checked.intersection(cyc):
            names = [str(all_docs[c].get("name") or c) for c in cyc]
            print(f"Hinweis: dependsOn-Zyklus {' -> '.join(names)} (Semantik offen, Issue #21)")
    print(f"\nValidiert: {len(files)} · OK: {len(files) - failed} · FAIL: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
