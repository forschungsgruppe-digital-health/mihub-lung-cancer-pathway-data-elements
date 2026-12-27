#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Erzeugt aus allen YAML-Datenelementen die generierten Sichten des Katalogs.

Aufruf:
  python scripts/build-catalog.py            # schreibt alle Sichten neu
  python scripts/build-catalog.py --check    # schreibt nichts; Exit-Code 1, wenn eine Sicht veraltet ist
  python scripts/build-catalog.py --out DIR  # schreibt nach DIR/catalog/… und DIR/docs/… statt ins Repo

Erzeugte Dateien (nicht von Hand ändern):
  catalog/data-dictionary.csv   flache Sicht, eine Zeile je Datenelement; Listenfelder vollständig, mit " | " getrennt
  catalog/data-dictionary.md    1:1-Spiegel der CSV in Markdown
  catalog/codings.csv           Langformat: eine Zeile je Coding (mit Anzeigetext)
  catalog/mappings.csv          Langformat: eine Zeile je Standard-Mapping (mit Pfad und Hinweisen)
  catalog/references.csv        Langformat: eine Zeile je Quellenangabe (ohne den Wortlaut der eigenen Erhebungen)
  catalog/statistics.md         Kennzahlen (Elemente, Codings, Mappings, Quellen, Herkunft, offene Punkte)
  catalog/README.md             Begleittext: Lizenz, Drittinhalte und Pflichtvermerke (auch für die CSV-Dateien)
  docs/phases-overview.md       lesefreundliche Übersicht je Versorgungsphase

Alle CSV-Dateien: Trennzeichen Semikolon, UTF-8 ohne BOM. Der Wortlaut der eigenen MiHUB-Erhebungen, die
Versionshistorie und die offenen Punkte stehen nur in den YAML-Dateien.
"""
from __future__ import annotations

import argparse
import csv
import io
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

from _marking import AI_USAGE_VALUE, catalog_note

ROOT = Path(__file__).resolve().parent.parent
SEP = " | "  # Trenner für Listenfelder innerhalb einer CSV-Zelle


def _registry(name: str, key: str) -> dict[str, dict]:
    fp = ROOT / "registry" / name
    return {str(x["id"]): x for x in (yaml.safe_load(fp.read_text(encoding="utf-8")) or {}).get(key) or []}


SOURCES = _registry("sources.yaml", "sources")
ROLES = _registry("roles.yaml", "roles")

# Phasen in fester Reihenfolge: (Ordner, phase-Wert im YAML, Titel, Beschreibung)
PHASES = [
    ("screening", "screening", "Krebsfrüherkennung (Lungenkrebs-Früherkennung mittels Niedrigdosis-CT)",
     "Datenelemente der Screening-Episode nach LuKrFrühErkV / G-BA Krebsfrüherkennungs-Richtlinie: Eignungsprüfung, "
     "Raucheranamnese, Bericht, Aufklärung, Niedrigdosis-CT, Befundung und Befundkategorie, Empfehlung, Abklärung. "
     "Gilt nur für symptomfreie Personen; Quellen und Herleitung in docs/screening/. Die Elemente zum Lungenrundherd, "
     "die Packungsjahre, das Kontrollintervall und das weitere Vorgehen gelten auch für den konventionellen Einstieg."),
    ("initial-entry", "initialentry", "Konventioneller Einstieg (Symptome, Notfall, Zufallsbefund)",
     "Datenelemente vom ersten Verdacht bis zur Überweisung: Zugangsweg, Symptome, Anamnese und Risikofaktoren, "
     "Basislabor, erste Thorax-Bildgebung und Ergebnis der ambulanten Abklärung (S3-LL Lungenkarzinom Kap. 6; "
     "BPMN-Modell Initialer Einstieg)."),
    ("diagnostics", "diagnostics", "Diagnostik und Staging",
     "Datenelemente von der Überweisung bei Verdacht bis zur Therapieentscheidung: Diagnosesicherung, Staging, "
     "Pathologie an der Biopsie und Biomarker."),
    ("treatment", "treatment", "Therapieplanung und Therapie",
     "Datenelemente zu Tumorkonferenz und Therapieentscheidung, Operation mit Resektat-Pathologie, Strahlen-, "
     "System- und Supportivtherapie (kurativ und palliativ intendiert, bei nicht heilbarer Erkrankung nur die erste Therapielinie). Die Verlaufskontrolle unter "
     "Systemtherapie liegt in surveillance."),
    ("follow-up", "followup", "Onkologische Nachsorge (kurativ behandelt)",
     "Datenelemente nach Abschluss einer multimodalen Therapie mit lokal ablativem Verfahren (OP, RT, RCT; "
     "Stadium I–IIIC und oligometastasierte Erkrankung (OMD); S3-LL Lungenkarzinom Empf. 16.1). "
     "Mit Ergebnis-Artefakten zu Bildgebung und Lungenfunktion."),
    ("surveillance", "surveillance", "Verlaufsbeobachtung / Surveillance (unter Systemtherapie)",
     "Datenelemente unter laufender palliativer Systemtherapie, mit Regime und Nebenwirkungen ab der zweiten Therapielinie. "
     "Mit Ergebnis-Artefakten zu Mutationstest und CTCAE-Grad."),
    ("palliative", "palliative", "Palliativversorgung",
     "Datenelemente in der spezialisierten und allgemeinen Palliativversorgung."),
    ("primary-care", "primarycare", "Hausärztliche Versorgung / sektorenübergreifende Basisdaten",
     "Datenelemente aus hausärztlicher Perspektive (Übergabe Onkologie ↔ Hausarztpraxis, Langzeitbegleitung; "
     "Erhebung Allgemeinmedizin + LoTeCaS-GP). Phasenübergreifend nutzbar."),
]
PHASE_ORDER = [p[1] for p in PHASES]

# Spalten der flachen Sicht mit Markern für die Katalog-Spalten (nicht für das Datenelement):
# * = im Schema Pflichtangabe, + = empfohlen, ohne Marker = optional oder berechnet.
COLUMNS = [
    ("id*", "id"),
    ("uuid+", "uuid"),
    ("phase*", "phase"),
    ("tumor_entity+", "tumor_entity"),
    ("category", "category"),
    ("label_de*", "label_de"),
    ("name*", "name"),
    ("definition_de*", "definition_de"),
    ("datatype*", "datatype"),
    ("cardinality*", "cardinality"),
    ("units", "units"),
    ("binding_strength+", "binding_strength"),
    ("concept_binding_strength", "concept_binding_strength"),
    ("standard_binding_status", "standard_binding_status"),
    ("value_set_systems+", "value_set_systems"),
    ("value_set_codings+", "value_set_codings"),
    ("n_codings", "n_codings"),
    ("standards+", "standards"),
    ("standard_mappings+", "standard_mappings"),
    ("standard_mapping_resources+", "standard_mapping_resources"),
    ("n_mappings", "n_mappings"),
    ("trigger+", "trigger"),
    ("frequency+", "frequency"),
    ("responsible_roles+", "responsible_roles"),
    ("care_process_data_flows", "care_process_data_flows"),
    ("guideline_sources+", "guideline_sources"),
    ("guideline_refs+", "guideline_refs"),
    ("recommendation_grades", "recommendation_grades"),
    ("evidence_levels", "evidence_levels"),
    ("n_guideline_refs", "n_guideline_refs"),
    ("n_open_issues", "n_open_issues"),
    ("publication_status*", "publication_status"),
    ("ai_usage", "ai_usage"),
    ("iso13972_type+", "iso13972_type"),
    ("version*", "version"),
]
HEADER = [c[0] for c in COLUMNS]
KEYS = [c[1] for c in COLUMNS]

CODING_COLUMNS = ["id", "name", "phase", "position", "system", "code", "display", "role", "publication_status", "ai_usage"]
MAPPING_COLUMNS = ["id", "name", "phase", "position", "standard", "profile_or_url", "resource", "path", "notes",
                   "publication_status", "ai_usage"]
REFERENCE_COLUMNS = ["id", "name", "phase", "position", "source", "source_title", "version", "section", "locator",
                     "recommendation_grade", "evidence_level", "url", "accessed", "publication_status", "ai_usage"]


# --- Zugriff auf die Listenfelder -----------------------------------------------------------

def codings_of(doc: dict[str, Any]) -> list[dict]:
    return (doc.get("value_set") or {}).get("codings") or []


def coding_label(c: dict) -> str:
    """Coding als `system:code (Anzeigetext)`.

    Die LOINC-Lizenz verlangt, dass ein LOINC-Code mit seinem LOINC-Namen weitergegeben wird; der Katalog gibt
    deshalb bei jedem Coding den Anzeigetext mit aus (NOTICE.md).
    """
    label = f"{c.get('system', '')}:{c.get('code', '')}"
    display = " ".join(str(c.get("display", "") or "").split())
    return f"{label} ({display})" if display else label


THIRD_PARTY_NOTE = ("> **Drittinhalte:** Codes und Anzeigetexte fremder Terminologien (SNOMED CT, LOINC, ICD-10-GM, OPS, "
                    "ICD-O-3, ICF, ATC, KDL, UCUM, RadLex, NCI Thesaurus, DICOM, RadElement, openEHR, HL7 Terminology, EBM) stehen "
                    "nicht unter CC BY 4.0, sondern "
                    "unter den Bedingungen ihrer "
                    "Rechteinhaber; Hinweise und Pflichtvermerke in `NOTICE.md`.")

# Pflichtvermerk der LOINC-Lizenz (Wortlaut vorgeschrieben); steht in jeder Markdown-Sicht und in
# catalog/README.md, dem Begleittext der CSV-Dateien
LOINC_NOTE = ("> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief "
              "Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is "
              "available at no cost under the license at http://loinc.org/license. LOINC® is a registered United "
              "States trademark of Regenstrief Institute, Inc.")

# Pflichtvermerk des SNOMED CT Global Patient Set (CC BY-ND 4.0), wortgleich mit NOTICE.md und README.md;
# steht in jeder Markdown-Sicht und in catalog/README.md
SNOMED_GPS_NOTE = ("> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus "
                   "dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons "
                   "Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, "
                   "https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der "
                   "Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. "
                   "SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen "
                   "nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED "
                   "International hat diesen Katalog weder geprüft noch empfohlen.")


def mappings_of(doc: dict[str, Any]) -> list[dict]:
    return doc.get("standard_mappings") or []


def references_of(doc: dict[str, Any]) -> list[dict]:
    return (doc.get("evidence") or {}).get("guideline_references") or []


def generic_only(doc: dict[str, Any]) -> bool:
    """Element hat Mappings, aber nur auf FHIR-R4-Basisressourcen (kein nationales oder internationales Profil)."""
    maps = mappings_of(doc)
    return bool(maps) and all(m.get("standard") == "fhir-r4-base" for m in maps)


def unique(values: list[str]) -> list[str]:
    """Reihenfolge-erhaltend ohne Dubletten und ohne leere Werte."""
    seen: list[str] = []
    for v in values:
        if v and v not in seen:
            seen.append(v)
    return seen


def source_title(ref: dict) -> str:
    """Kurzname der Quelle aus registry/sources.yaml (Schema 2.0: `source` ist die id)."""
    src = str(ref.get("source", "") or "")
    return str((SOURCES.get(src) or {}).get("label") or src)


def source_field(ref: dict, key: str) -> str:
    """Feld der Quelle aus dem Verzeichnis; `url` der Fundstelle geht der URL der Quelle vor."""
    if key == "url" and ref.get("url"):
        return str(ref["url"])
    return str((SOURCES.get(str(ref.get("source", ""))) or {}).get(key, "") or "")


def evidence_text(ref: dict) -> str:
    """Evidenzlevel als Text (Schema 2.0: Objekt mit value und scale)."""
    ev = ref.get("evidence_level")
    if isinstance(ev, dict):
        return str(ev.get("value", ""))
    return str(ev or "")


def role_labels(roles: list) -> str:
    return " / ".join(str((ROLES.get(r) or {}).get("label_de", r)) for r in roles or [])


_UNIT = {"Y": ("Jahr", "Jahre", "Jahren"), "M": ("Monat", "Monate", "Monaten"), "W": ("Woche", "Wochen", "Wochen"),
         "D": ("Tag", "Tage", "Tagen")}


def dur(d: str, dative: bool = False) -> str:
    """ISO-8601-Dauer lesbar: P3M → 3 Monate, PT72H → 72 h."""
    m = re.fullmatch(r"PT(\d+)H", str(d))
    if m:
        return f"{m.group(1)} h"
    parts = []
    for n, u in re.findall(r"(\d+)([YMWD])", str(d)):
        parts.append(f"{n} {_UNIT[u][0 if n == '1' else (2 if dative else 1)]}")
    return " ".join(parts) or str(d)


def schedule_text(sc: dict) -> str:
    head = []
    if sc.get("source"):
        head.append(source_title({"source": sc["source"]}) + (f" {sc['section']}" if sc.get("section") else ""))
    if sc.get("applies_to"):
        head.append("/".join(sc["applies_to"]))
    if sc.get("condition"):
        head.append(sc["condition"])
    body = []
    for iv in sc.get("intervals") or []:
        if iv.get("every_max"):
            lo, hi = dur(iv["every"]).split(" "), dur(iv["every_max"]).split(" ")
            every = f"{lo[0]}–{hi[0]} {hi[1]}" if lo[1][:4] == hi[1][:4] else f"{dur(iv['every'])} bis {dur(iv['every_max'])}"
        else:
            every = dur(iv["every"])
        span = ""
        if iv.get("to"):
            lo = dur(iv["from"]) if iv.get("from") not in (None, "P0M") else "0"
            hi = dur(iv["to"])
            if lo != "0" and lo.split(" ")[1][:4] == hi.split(" ")[1][:4]:
                lo = lo.split(" ")[0]
            span = f" ({lo} bis {hi})"
        elif iv.get("from") and iv["from"] != "P0M":
            span = f" (ab {dur(iv['from'])})"
        body.append(f"alle {every}{span}")
    if sc.get("at"):
        body.append("nach " + ", ".join(dur(x, True) for x in sc["at"]))
    if sc.get("at_optional"):
        body.append("fakultativ nach " + ", ".join(dur(x, True) for x in sc["at_optional"]))
    if sc.get("anchor"):
        body.append(f"ab {sc['anchor']}")
    if sc.get("notes"):
        body.append(sc["notes"])
    text = "; ".join(body)
    return f"{', '.join(head)}: {text}" if head else text


def frequency_text(cp: dict) -> str:
    """care_process.frequency in einer Zeile: Muster · Zeitpläne · Hinweis."""
    fr = cp.get("frequency") or {}
    parts = [", ".join(fr.get("patterns") or [])]
    parts += [schedule_text(sc) for sc in fr.get("schedules") or []]
    if fr.get("notes"):
        parts.append(fr["notes"])
    return " · ".join(p for p in parts if p)


def open_issues(doc: dict) -> list:
    return [i for i in doc.get("issues") or [] if not isinstance(i, dict) or i.get("status", "open") == "open"]


def status_of(doc: dict) -> str:
    return str((doc.get("iso13972_metadata") or {}).get("publication_status", "") or "")


def is_set(value: Any) -> bool:
    return value not in (None, "", "n/a")


def ref_summary(ref: dict) -> str:
    """Eine Quellenangabe in einer Zeile: Quelle: Fundstelle [Empfehlungsgrad; LoE]."""
    text = source_title(ref)
    where = ref.get("locator") or ref.get("section") or ""
    if where:
        text += f": {where}"
    grading = []
    if is_set(ref.get("recommendation_grade")):
        grading.append(str(ref["recommendation_grade"]))
    if evidence_text(ref):
        grading.append(f"LoE {evidence_text(ref)}")
    if grading:
        text += f" [{'; '.join(grading)}]"
    return text


def data_flows_summary(cp: dict[str, Any]) -> str:
    """Flacht care_process.data_flows[] zu 'System/Rolle:Nutzung · …' (eine CSV-Zelle)."""
    parts: list[str] = []
    for fl in cp.get("data_flows") or []:
        seg = fl.get("system_label") or fl.get("system", "")
        if fl.get("actor_roles"):
            seg += "/" + "+".join(str((ROLES.get(r) or {}).get("label_de", r)) for r in fl["actor_roles"])
        if fl.get("usage_type"):
            seg += f":{fl['usage_type']}"
        if seg:
            parts.append(seg)
    return " · ".join(parts)


# --- Flache Sicht ---------------------------------------------------------------------------

def row(doc: dict[str, Any]) -> dict[str, str]:
    vs = doc.get("value_set") or {}
    cp = doc.get("care_process") or {}
    md = doc.get("iso13972_metadata") or {}
    cods, maps, refs = codings_of(doc), mappings_of(doc), references_of(doc)
    return {
        "id": doc.get("id", ""),
        "uuid": doc.get("uuid", ""),
        "phase": doc.get("phase", ""),
        "tumor_entity": ",".join(doc.get("tumor_entity", []) or []),
        "category": doc.get("category", ""),
        "label_de": doc.get("label_de", ""),
        "name": doc.get("name", ""),
        "definition_de": " ".join(str(doc.get("definition_de", "") or "").split()),
        "datatype": doc.get("datatype", ""),
        "cardinality": doc.get("cardinality", ""),
        "units": SEP.join(doc.get("units") or []),
        "binding_strength": vs.get("binding_strength", ""),
        "concept_binding_strength": vs.get("concept_binding_strength", ""),
        "standard_binding_status": vs.get("standard_binding_status", ""),
        "value_set_systems": SEP.join(unique([str(c.get("system", "")) for c in cods])),
        "value_set_codings": SEP.join(coding_label(c) for c in cods),
        "n_codings": str(len(cods)),
        "standards": SEP.join(unique([str(m.get("standard", "")) for m in maps])),
        "standard_mappings": SEP.join(
            f"{m.get('standard', '')}:{m.get('profile_or_url') or m.get('resource', '')}" for m in maps),
        "standard_mapping_resources": SEP.join(unique([str(m.get("resource", "")) for m in maps])),
        "n_mappings": str(len(maps)),
        "trigger": cp.get("trigger", ""),
        "frequency": frequency_text(cp),
        "responsible_roles": role_labels(cp.get("responsible_roles")),
        "care_process_data_flows": data_flows_summary(cp),
        "guideline_sources": SEP.join(unique([source_title(r) for r in refs])),
        "guideline_refs": SEP.join(ref_summary(r) for r in refs),
        "recommendation_grades": SEP.join(
            unique([str(r.get("recommendation_grade", "")) for r in refs if is_set(r.get("recommendation_grade"))])),
        "evidence_levels": SEP.join(unique([evidence_text(r) for r in refs if evidence_text(r)])),
        "n_guideline_refs": str(len(refs)),
        "n_open_issues": str(len(open_issues(doc))),
        "publication_status": md.get("publication_status", ""),
        "ai_usage": AI_USAGE_VALUE,
        "iso13972_type": md.get("type", ""),
        "version": md.get("version_number", ""),
    }


def to_csv(header: list[str], rows: list[list[Any]]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";")
    w.writerow(header)
    for r in rows:
        w.writerow(["" if v is None else v for v in r])
    return buf.getvalue()


def long_rows(docs: list[dict]) -> tuple[list[list], list[list], list[list]]:
    cod_rows, map_rows, ref_rows = [], [], []
    for d in docs:
        key = [d.get("id", ""), d.get("name", ""), d.get("phase", "")]
        marks = [status_of(d), AI_USAGE_VALUE]
        for i, c in enumerate(codings_of(d), 1):
            cod_rows.append(key + [i, c.get("system", ""), c.get("code", ""), c.get("display", ""), c.get("role", "")]
                            + marks)
        for i, m in enumerate(mappings_of(d), 1):
            map_rows.append(key + [i, m.get("standard", ""), m.get("profile_or_url", ""), m.get("resource", ""),
                                   m.get("path", ""), " ".join(str(m.get("notes", "") or "").split())] + marks)
        for i, r in enumerate(references_of(d), 1):
            ref_rows.append(key + [i, r.get("source", ""), source_title(r), source_field(r, "version"),
                                   " ".join(str(r.get("section", "") or "").split()), r.get("locator", ""),
                                   r.get("recommendation_grade", ""), evidence_text(r),
                                   source_field(r, "url"), r.get("accessed", "")] + marks)
    return cod_rows, map_rows, ref_rows


# --- Markdown -------------------------------------------------------------------------------

def md_escape(value: Any) -> str:
    """Escape Markdown-Tabellen-Zellinhalt (Pipe + Newlines)."""
    if value is None:
        return ""
    s = str(value)
    s = s.replace("|", "\\|").replace("\n", " ").replace("\r", " ")
    return s.strip()


def md_table(header: list[str], rows: list[list[Any]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * len(header)) + " |"]
    for r in rows:
        lines.append("| " + " | ".join(md_escape(v) if v != "" else "" for v in r) + " |")
    return lines


def render_mirror(rows: list[dict], total: int, note: str) -> str:
    """1:1-Markdown-Spiegelung der flachen CSV (gleiche Spalten, gleiche Reihenfolge)."""
    lines: list[str] = []
    lines.append("# Data Dictionary — Markdown-Mirror der `data-dictionary.csv`")
    lines.append("")
    lines.append("> **Auto-generiert** durch `scripts/build-catalog.py`. 1:1-Spiegelung der CSV in Markdown-Form "
                 "für GitHub-PR-Diffs, Web-UI-Suche und Element-Direktverlinkung.")
    lines.append("")
    lines.append(note)
    lines.append("")
    lines.append(THIRD_PARTY_NOTE)
    lines.append("")
    lines.append(LOINC_NOTE)
    lines.append("")
    lines.append(SNOMED_GPS_NOTE)
    lines.append("")
    lines.append(f"> **Zielgruppe:** technische Nutzer:innen (flache Sicht, eine Zeile je Datenelement, {len(HEADER)} "
                 "Spalten). Listenfelder (Codings, Mappings, Quellen) sind vollständig und mit ` | ` getrennt; "
                 "Einzelheiten je Eintrag stehen im Langformat in `codings.csv`, `mappings.csv` und `references.csv`, "
                 "Kennzahlen in `statistics.md`. Der Wortlaut der eigenen MiHUB-Erhebungen, "
                 "Versionshistorie und offene Punkte stehen nur im YAML. Lesefreundliche Phasen-Übersicht: `docs/phases-overview.md`.")
    lines.append("")
    lines.append("Marker im Header gelten für die Katalog-Spalten, nicht für das Datenelement: `*` = im Schema "
                 "Pflichtangabe · `+` = empfohlen · (kein Suffix) = optional oder berechnet. Ob ein Datenelement bei der "
                 "Erhebung Pflicht ist, sagt die Spalte `cardinality*`. Stand: " + str(total) + " Datenelemente.")
    lines.append("")
    lines.extend(md_table(HEADER, [[r[k] for k in KEYS] for r in rows]))
    lines.append("")
    return "\n".join(lines)


def render_overview(docs_by_dir: dict[str, list[dict]], total: int, note: str) -> str:
    """Lesefreundliche Phasen-Übersicht (Klinik-Zielgruppe)."""
    header = ["Bezeichnung (DE)", "name", "Kategorie", "Datentyp · Card", "Codings", "Standards",
              "Trigger", "Frequenz", "Rolle", "Quellen"]
    out: list[str] = []
    out.append("# Phasenübersicht — Datenelemente")
    out.append("")
    out.append(note)
    out.append("")
    out.append(f"Lesefreundliche {len(header)}-Spalten-Sicht je Versorgungsphase. "
               "Quelle: `elements/<phase>/*.yaml` (autogeneriert durch `scripts/build-catalog.py`).")
    out.append("")
    out.append(f"Stand: **{total} Datenelemente**. Codings, Standards und Quellen sind je Element vollständig "
               "aufgeführt, in Kurzform: Codings als `system:code (Anzeigetext)`, Standards als Kennung, Quellen als "
               "Fundstelle mit Empfehlungsgrad. Profil-URLs, Abschnittstexte und der Wortlaut der eigenen MiHUB-Erhebungen "
               "stehen im YAML "
               "(Link in der Spalte `name`). Für Auswertungen: `catalog/data-dictionary.csv` (flache Sicht, "
               f"{len(HEADER)} Spalten), `catalog/codings.csv`, `catalog/mappings.csv`, `catalog/references.csv` "
               "und `catalog/statistics.md`.")
    out.append("")
    out.append(THIRD_PARTY_NOTE)
    out.append("")
    out.append(LOINC_NOTE)
    out.append("")
    out.append(SNOMED_GPS_NOTE)
    out.append("")
    for phase_dir, _phase, title, desc in PHASES:
        docs = docs_by_dir.get(phase_dir, [])
        mapped = sum(1 for d in docs if mappings_of(d))
        out.append(f"## {title}")
        out.append("")
        out.append(desc)
        out.append("")
        generic = sum(1 for d in docs if generic_only(d))
        out.append(f"{len(docs)} Datenelemente, davon {mapped} mit mindestens einem Standard-Mapping "
                   f"({generic} davon nur mit generischem FHIR-R4-Ziel) und {len(docs) - mapped} ohne.")
        out.append("")
        rows: list[list[str]] = []
        for d in docs:
            cp = d.get("care_process") or {}
            name = d.get("name", "")
            rows.append([
                d.get("label_de", ""),
                f"[`{name}`](../elements/{phase_dir}/{name}.yaml)",
                d.get("category", "") or "—",
                f"{d.get('datatype', '')} · {d.get('cardinality', '')}",
                ", ".join(coding_label(c) for c in codings_of(d)) or "—",
                ", ".join(unique([str(m.get("standard", "")) for m in mappings_of(d)])) or "—",
                cp.get("trigger", "") or "—",
                frequency_text(cp) or "—",
                role_labels(cp.get("responsible_roles")) or "—",
                "; ".join(ref_summary(r) for r in references_of(d)) or "—",
            ])
        out.extend(md_table(header, rows))
        out.append("")
    return "\n".join(out)


def count_table(title: str, first_col: str, counter_items: list[tuple[str, int, int]], unit: str) -> list[str]:
    """Tabelle 'Wert | Anzahl | Elemente' aus (Wert, Anzahl, Elemente).

    Ist die Einheit selbst 'Elemente' (Merkmal mit genau einem Wert je Element), genügen zwei Spalten.
    """
    lines = [f"## {title}", ""]
    if unit == "Elemente":
        lines.extend(md_table([first_col, unit], [[k, n] for k, n, _e in counter_items]))
    else:
        lines.extend(md_table([first_col, unit, "Elemente"], [[k, n, e] for k, n, e in counter_items]))
    lines.append("")
    return lines


def tally(docs: list[dict], getter) -> list[tuple[str, int, int]]:
    """Zählt Einträge und betroffene Elemente je Wert; sortiert nach Anzahl (absteigend), dann Name."""
    entries: Counter = Counter()
    elements: Counter = Counter()
    for d in docs:
        values = [str(v) for v in getter(d)]
        entries.update(values)
        elements.update(set(values))
    return sorted(((k, n, elements[k]) for k, n in entries.items()), key=lambda x: (-x[1], x[0]))


def matrix(docs: list[dict], getter, col_title: str) -> list[str]:
    """Kreuztabelle Wert × Phase: Zahl der Elemente mit mindestens einem Eintrag."""
    values = [k for k, _n, _e in tally(docs, getter)]
    rows = []
    for v in values:
        per_phase = [sum(1 for d in docs if d.get("phase") == p and v in {str(x) for x in getter(d)})
                     for p in PHASE_ORDER]
        rows.append([v] + per_phase + [sum(per_phase)])
    return md_table([col_title] + PHASE_ORDER + ["gesamt"], rows)


def render_statistics(docs: list[dict], note: str) -> str:
    total = len(docs)
    n_cod = sum(len(codings_of(d)) for d in docs)
    n_map = sum(len(mappings_of(d)) for d in docs)
    n_ref = sum(len(references_of(d)) for d in docs)
    n_iss = sum(len(open_issues(d)) for d in docs)
    all_maps = [m for d in docs for m in mappings_of(d)]
    targets = {(m.get("standard", ""), m["profile_or_url"]) for m in all_maps if m.get("profile_or_url")}
    n_without_url = sum(1 for m in all_maps if not m.get("profile_or_url"))
    lines: list[str] = []
    lines.append("# Kennzahlen des Katalogs")
    lines.append("")
    lines.append("> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml`. "
                 "Nicht von Hand ändern. Zahlen in README, Release-Notes und Publikationen bitte von hier übernehmen.")
    lines.append("")
    lines.append(note)
    lines.append("")
    lines.append(THIRD_PARTY_NOTE)
    lines.append("")
    lines.append(LOINC_NOTE)
    lines.append("")
    lines.append(SNOMED_GPS_NOTE)
    lines.append("")
    lines.append("## Überblick")
    lines.append("")
    lines.extend(md_table(["Kennzahl", "Wert"], [
        ["Datenelemente", total],
        ["Codings", n_cod],
        ["Standard-Mappings", n_map],
        ["verschiedene Mapping-Ziele mit Profil/URL (Standard + Profil/URL)", len(targets)],
        ["Mappings ohne Profil/URL (nur Ressource angegeben)", n_without_url],
        ["Elemente mit mindestens einem Standard-Mapping", sum(1 for d in docs if mappings_of(d))],
        ["davon nur mit generischem FHIR-R4-Ziel (alle Einträge `fhir-r4-base`)",
         sum(1 for d in docs if generic_only(d))],
        ["Elemente ohne Standard-Mapping", sum(1 for d in docs if not mappings_of(d))],
        ["Quellenangaben", n_ref],
        ["offene Punkte (`issues`)", n_iss],
        ["Elemente mit offenen Punkten", sum(1 for d in docs if open_issues(d))],
    ]))
    lines.append("")

    lines.append("## Datenelemente je Phase")
    lines.append("")
    rows = []
    for p in PHASE_ORDER:
        ds = [d for d in docs if d.get("phase") == p]
        rows.append([p, len(ds), sum(1 for d in ds if mappings_of(d)), sum(1 for d in ds if generic_only(d)),
                     sum(1 for d in ds if not mappings_of(d)),
                     sum(len(codings_of(d)) for d in ds), sum(len(references_of(d)) for d in ds),
                     sum(len(open_issues(d)) for d in ds)])
    rows.append(["gesamt", total, sum(r[2] for r in rows), sum(r[3] for r in rows), sum(r[4] for r in rows),
                 n_cod, n_ref, n_iss])
    lines.extend(md_table(["Phase", "Elemente", "mit Mapping", "davon nur generisch", "ohne Mapping", "Codings",
                           "Quellenangaben", "offene Punkte"], rows))
    lines.append("")
    lines.append("„Nur generisch“ heißt: Alle Mapping-Einträge des Elements haben den Standard `fhir-r4-base`. Ob es ein "
                 "spezifisches Profil oder Feld gibt, wurde am 2026-11-28 für Nachsorge, Surveillance und Palliativ geprüft "
                 "(in den geprüften Standards keines gefunden; Berichte: `docs/audit-log.md` §17.6), "
                 "für die übrigen Phasen nicht in gleicher Weise.")
    lines.append("")

    lines.extend(count_table("Codings je Codesystem", "Codesystem",
                             tally(docs, lambda d: [c.get("system", "") for c in codings_of(d)]), "Codings"))
    lines.extend(count_table("Mappings je Standard", "Standard",
                             tally(docs, lambda d: [m.get("standard", "") for m in mappings_of(d)]), "Mappings"))
    lines.append("### Elemente mit Mapping je Standard und Phase")
    lines.append("")
    lines.extend(matrix(docs, lambda d: [m.get("standard", "") for m in mappings_of(d)], "Standard"))
    lines.append("")
    lines.extend(count_table("Quellenangaben je Quelle", "Quelle",
                             tally(docs, lambda d: [source_title(r) for r in references_of(d)]), "Quellenangaben"))
    lines.append("Die Sammelquelle `andere` ist hier nach dem Kurztitel aus `version` aufgeteilt.")
    lines.append("")
    lines.append("### Elemente mit Beleg je Quelle und Phase")
    lines.append("")
    lines.extend(matrix(docs, lambda d: [source_title(r) for r in references_of(d)], "Quelle"))
    lines.append("")
    lines.extend(count_table(
        "Empfehlungsgrade", "Empfehlungsgrad",
        tally(docs, lambda d: [r.get("recommendation_grade") or "ohne" for r in references_of(d)]), "Quellenangaben"))
    lines.extend(count_table(
        "Evidenzlevel", "Evidenzlevel (Notation der jeweiligen Quelle)",
        tally(docs, lambda d: [(f"{evidence_text(r)} ({r['evidence_level']['scale']})" if evidence_text(r) else "ohne")
                               for r in references_of(d)]), "Quellenangaben"))
    lines.append("Die Evidenzlevel stammen aus verschiedenen Skalen (u. a. Oxford 2009/2011, SIGN, GRADE); "
                 "siehe `GLOSSARY.md` und die Quelle je Zeile in `catalog/references.csv`.")
    lines.append("")

    def one(getter):
        return lambda d: [getter(d)]

    lines.extend(count_table("Kategorien", "Kategorie", tally(docs, one(lambda d: d.get("category") or "—")), "Elemente"))
    lines.extend(count_table("Datentypen", "Datentyp", tally(docs, one(lambda d: d.get("datatype", ""))), "Elemente"))
    lines.extend(count_table(
        "Herkunft der Elemente", "provenance.origin.type",
        tally(docs, one(lambda d: ((d.get("provenance") or {}).get("origin") or {}).get("type", "") or "—")),
        "Elemente"))
    lines.extend(count_table(
        "Publikationsstatus", "publication_status",
        tally(docs, one(lambda d: (d.get("iso13972_metadata") or {}).get("publication_status", "") or "—")),
        "Elemente"))
    return "\n".join(lines)


# --- Aufbau und Ausgabe ---------------------------------------------------------------------

def render_catalog_readme(total: int, note: str) -> str:
    """Begleittext zu catalog/: Entwurfs- und KI-Hinweis, Lizenz, Drittinhalte und Pflichtvermerke für die
    CSV-Dateien, die selbst keinen Kopf mit Hinweisen tragen können (Status und KI-Nutzung stehen dort je Zeile)."""
    lines = [
        "# catalog/ — erzeugte Sichten des Datenelement-Katalogs",
        "",
        "> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml` "
        f"({total} Datenelemente). Nicht von Hand ändern.",
        "",
        note,
        "",
        "| Datei | Inhalt |",
        "| --- | --- |",
        "| `data-dictionary.csv` | flache Sicht, eine Zeile je Datenelement |",
        "| `data-dictionary.md` | Spiegel der CSV in Markdown |",
        "| `codings.csv` | eine Zeile je Coding, mit Anzeigetext |",
        "| `mappings.csv` | eine Zeile je Standard-Mapping |",
        "| `references.csv` | eine Zeile je Quellenangabe, ohne wörtliches Zitat |",
        "| `statistics.md` | Kennzahlen |",
        "",
        "In jeder CSV-Zeile nennen die Spalten `publication_status` (Reifegrad) und `ai_usage` (KI-Nutzung) die Kennzeichnung "
        "des Datenelements. Bitte beim Weitergeben oder Auswerten nicht entfernen.",
        "",
        "## Lizenz und Drittinhalte",
        "",
        "Eigene Inhalte (Auswahl, Struktur, Definitionen, Hinweise): CC BY 4.0, siehe `LICENSE`. "
        "Dieser Hinweis gilt für alle Dateien in diesem Ordner, auch für die CSV-Dateien. "
        "Wer eine CSV-Datei weitergibt, gibt diesen Text mit.",
        "",
        THIRD_PARTY_NOTE,
        "",
        LOINC_NOTE,
        "",
        SNOMED_GPS_NOTE,
        "",
        "Alle weiteren Pflichtvermerke (BfArM für ICD-10-GM, OPS, ICD-O-3 und ICF; Hinweise Dritter zu "
        "einzelnen LOINC-Begriffen; UCUM; RadLex mit Lizenztext; NCI Thesaurus; DICOM; RadElement; openEHR; HL7 Terminology; EBM): `NOTICE.md`.",
        "",
    ]
    return "\n".join(lines)


def build_outputs() -> tuple[dict[str, str], int]:
    """Erzeugt alle Sichten im Speicher: relativer Pfad -> Inhalt."""
    docs_by_dir: dict[str, list[dict]] = {}
    docs: list[dict] = []
    # Sortierschlüssel aus den Pfadteilen: pathlib vergleicht unter Windows ohne Groß-/Kleinschreibung,
    # die Reihenfolge wäre sonst je Betriebssystem verschieden
    for fp in sorted((ROOT / "elements").glob("*/*.yaml"), key=lambda p: p.relative_to(ROOT).parts):
        with fp.open(encoding="utf-8") as g:
            doc = yaml.safe_load(g)
        docs.append(doc)
        docs_by_dir.setdefault(fp.parent.name, []).append(doc)
    rows = [row(d) for d in docs]
    cod_rows, map_rows, ref_rows = long_rows(docs)
    note = catalog_note([status_of(d) for d in docs])
    outputs = {
        "catalog/data-dictionary.csv": to_csv(HEADER, [[r[k] for k in KEYS] for r in rows]),
        "catalog/data-dictionary.md": render_mirror(rows, len(docs), note),
        "catalog/codings.csv": to_csv(CODING_COLUMNS, cod_rows),
        "catalog/mappings.csv": to_csv(MAPPING_COLUMNS, map_rows),
        "catalog/references.csv": to_csv(REFERENCE_COLUMNS, ref_rows),
        "catalog/statistics.md": render_statistics(docs, note),
        "catalog/README.md": render_catalog_readme(len(docs), note),
        "docs/phases-overview.md": render_overview(docs_by_dir, len(docs), note),
    }
    return outputs, len(docs)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Erzeugt die generierten Sichten des Katalogs aus elements/<phase>/*.yaml.",
        epilog="Ohne Option werden catalog/*.csv, catalog/*.md und docs/phases-overview.md im Repo neu geschrieben. "
               "Exit-Codes: 0 = geschrieben bzw. aktuell, 1 = --check hat Abweichungen gefunden.")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true",
                      help="nichts schreiben; nur prüfen, ob die Dateien im Repo aktuell sind (Exit-Code 1 bei Abweichung)")
    mode.add_argument("--out", metavar="DIR",
                      help="statt ins Repo nach DIR schreiben (DIR/catalog/…, DIR/docs/phases-overview.md)")
    args = ap.parse_args(argv)
    if args.out is not None and not args.out.strip():
        ap.error("--out braucht ein Verzeichnis")

    outputs, total = build_outputs()

    if args.check:
        stale = []
        for rel, content in outputs.items():
            path = ROOT / rel
            # errors="replace": eine Datei in anderer Kodierung gilt als veraltet, statt den Lauf abzubrechen
            current = path.read_bytes().decode("utf-8", errors="replace") if path.exists() else None
            # Zeilenenden angleichen: ein Checkout mit CRLF (Windows, autocrlf) ist kein inhaltlicher Unterschied
            if current is None or current.replace("\r\n", "\n") != content.replace("\r\n", "\n"):
                stale.append(f"{rel} ({'fehlt' if current is None else 'veraltet'})")
        if stale:
            print("Nicht aktuell: " + ", ".join(stale))
            print("Bitte 'python scripts/build-catalog.py' ausführen und das Ergebnis einchecken.")
            return 1
        print(f"Alle {len(outputs)} generierten Sichten sind aktuell ({total} Datenelemente).")
        return 0

    base = Path(args.out) if args.out is not None else ROOT
    for rel, content in outputs.items():
        path = base / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
        print(f"Wrote {rel} ({total} elements)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
