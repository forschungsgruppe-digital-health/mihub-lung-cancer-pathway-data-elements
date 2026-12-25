#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Migration der Datenelemente von Schema 1.x auf Schema 2.0 (2026-12-21).

Aufruf (aus dem Repo-Wurzelverzeichnis):
  python scripts/migrations/schema_2_0.py              # alle elements/<phase>/*.yaml
  python scripts/migrations/schema_2_0.py --check      # nur prüfen, nichts schreiben
  python scripts/migrations/schema_2_0.py --write-runs # zusätzlich registry/verification-runs.yaml schreiben
  python scripts/migrations/schema_2_0.py pfad.yaml    # einzelne Dateien (z. B. Entwürfe vor der Aufnahme)

Bericht und Begründung: docs/reviews/2026-12-21-schema-pruefung.md, docs/schema-2.0-migration.md.
Werte, die das Skript nicht zuordnen kann, bricht es mit einer Meldung ab (kein stilles Raten).

Umgesetzt:
  2.1  value_set.codings[].role (concept | value | encounter-type | document-class | reason);
       binding_strength nur für Werte, concept_binding_strength für den Code des Elements
  2.2  care_process.frequency {patterns[], schedules[], notes} statt frequency_pattern
  2.3  care_process.responsible_roles[] und data_flows[].actor_roles[] (registry/roles.yaml), role_notes
  2.5  provenance.history[].changes[] je Änderung
  2.6  issues[] als Objekte {id, type, status, text, ref}
  2.7  guideline_references[].source = id aus registry/sources.yaml; evidence_level {value, scale, notes};
       recommendation_grade/evidence_level „n/a“ entfallen; version/url nur noch im Verzeichnis
  2.8  provenance.created_by und git_commit entfallen (authors bzw. Git)
  2.9  datatype text → string; unit → units[]; reference_targets[] für Reference
  2.10 tumor_entity lung_cancer_any → [NSCLC, SCLC]
  2.12 provenance.verification[] verweist auf registry/verification-runs.yaml
"""
from __future__ import annotations

import argparse
import copy
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_VERSION = "2.0"
MIGRATION_DATE = "2026-12-21"
MIGRATION_REF = "docs/audit-log.md §32"
MIGRATION_NOTE = ("Migration auf Schema 2.0 (nur Struktur, ohne inhaltliche Änderung): Rolle je Coding, Frequenz, "
                  "Rollen, Quellen und offene Punkte strukturiert; Version unverändert")

# ---------------------------------------------------------------------------------------------
# 2.1 Rollen der Codings
# ---------------------------------------------------------------------------------------------
CODED = {"CodeableConcept", "code", "Coding"}
DOC_RE = re.compile(r"note|report|summary|document|letter|plan\b|Bericht|Brief", re.I)
# SNOMED-CT-Semantic-Tags (FSN) der verwendeten Codes, abgefragt an tx.fhir.org am 2026-12-21.
SCT_CONCEPT_TAGS = {"observable entity", "assessment scale"}
SCT_DOCUMENT_TAGS = {"record artifact"}
SCT_TAGS_FILE = Path(__file__).with_name("schema_2_0_sct_tags.yaml")

# Abweichungen von der Regel, je Element und Code (geprüft 2026-12-21).
ROLE_OVERRIDES = {
    "followUpHistoryFinding": {"84100007": "concept"},
    "followUpVisitDate": {"185389009": "encounter-type", "390906007": "encounter-type", "Z08": "reason"},
    "firstFollowUpVisitDate": {"390906007": "encounter-type"},
    "postInductionEvaluationDate": {"390906007": "encounter-type"},
    "surveillanceVisit": {"390906007": "encounter-type"},
    "laboratoryTestFollowUp": {"15220000": "concept", "58410-2": "value", "24326-1": "value"},
    "physicalExaminationFinding": {"5880005": "concept", "37931006": "concept", "29545-1": "concept"},
    "advanceDirectiveDocument": {"371538006": "document-class", "42348-3": "document-class"},
    "painIntensityNrs": {"72514-3": "concept"},
    "phq9DepressionScore": {"44261-6": "concept"},
    "functionalStatus": {"d4": "concept", "d5": "concept"},
    "symptomAssessmentInstrument": {"718975008": "value", "451021004": "value", "718973001": "value"},
    "comorbidity": {"398192003": "concept"},
    "dischargeOrVisitReport": {"373942005": "document-class"},
    "historyTakingPrimaryCare": {"11329-0": "concept"},
    "immunizationStatus": {"304250009": "concept", "425457005": "concept", "105580-5": "document-class"},
    "mentalHealthStatus": {"391281002": "concept"},
    "riskFactorAndAlert": {"80943009": "concept"},
    "laboratoryPanelSurveillance": {"15220000": "concept"},
    "molecularRetestingCtdna": {"405825005": "concept"},
    "patientReportedSymptomWeb": {"89194-5": "concept", "840297006": "concept"},
    "palliativeCareTier": {"Z51.5": "reason"},
}


def coding_role(name: str, datatype: str, c: dict, tags: dict) -> str:
    if name in ROLE_OVERRIDES and c["code"] in ROLE_OVERRIDES[name]:
        return ROLE_OVERRIDES[name][c["code"]]
    s, tag = c["system"], tags.get(c["code"], "") if c["system"] == "snomed-ct" else ""
    if s == "kdl" or tag in SCT_DOCUMENT_TAGS:
        return "document-class"
    if s == "loinc":
        if c["code"].startswith("LA"):
            return "value"
        return "document-class" if DOC_RE.search(c.get("display", "")) else "concept"
    if tag in SCT_CONCEPT_TAGS:
        return "concept"
    return "value" if datatype in CODED else "concept"


# ---------------------------------------------------------------------------------------------
# 2.2 Frequenz
# ---------------------------------------------------------------------------------------------
PATTERNS = {"once", "once-per-treatment-completion", "once-per-transition", "once-per-line", "per-encounter",
            "per-encounter-if-indicated", "per-event", "per-procedure", "per-imaging-event", "per-cycle",
            "per-line", "per-update", "ad-hoc", "ongoing", "scheduled"}


def iv(every, frm=None, to=None, every_max=None):
    d = {"every": every}
    if every_max:
        d["every_max"] = every_max
    if frm:
        d["from"] = frm
    if to:
        d["to"] = to
    return d


S3, PAL = "s3-lungenkarzinom-5.1", "s3-palliativmedizin-3.0"
ONK_N, ONK_S = "onkopedia-nsclc-2025-04", "onkopedia-sclc-2026-08"
S3_FOLLOWUP = [iv("P3M", "P0M", "P2Y"), iv("P6M", "P2Y", "P5Y")]
SCLC_FOLLOWUP = [iv("P3M", "P0M", "P1Y"), iv("P6M", "P1Y", "P2Y"), iv("P12M", "P2Y", "P5Y")]
RESTAGING = [
    {"applies_to": ["NSCLC"], "condition": "Erstlinientherapie", "source": S3, "section": "Empf. 8.84, 8.100",
     "notes": "erste Kontrolle nach 2, spätestens nach 3 Zyklen (6–9 Wochen)"},
    {"applies_to": ["NSCLC", "SCLC"], "condition": "unter laufender System- oder Erhaltungstherapie",
     "source": S3, "section": "Empf. 16.9, Kap. 16.4", "intervals": [iv("P6W", every_max="P9W")]},
    {"applies_to": ["NSCLC"], "condition": "therapiefreie Beobachtung nach Erstlinientherapie",
     "source": ONK_N, "section": "Kap. 8.2", "intervals": [iv("P6W", every_max="P8W")]},
    {"applies_to": ["SCLC"], "condition": "Induktionstherapie", "source": ONK_S, "section": "Kap. 6.1.1.4.1.7",
     "notes": "Ansprechensbeurteilung nach frühestens 2, in der Regel 3–4 Zyklen"},
    {"condition": "nach Abschluss der Induktionsbehandlung", "source": S3, "section": "Empf. 16.9",
     "anchor": "Abschluss der Induktionsbehandlung", "at": ["P1M"]},
]

# Alter Wert → neue Struktur. Jeder Wert des Bestands muss hier stehen.
FREQUENCY = {
    "per-encounter": {"patterns": ["per-encounter"]},
    "ad-hoc": {"patterns": ["ad-hoc"]},
    "per-imaging-event": {"patterns": ["per-imaging-event"]},
    "once-per-treatment-completion": {"patterns": ["once-per-treatment-completion"]},
    "once": {"patterns": ["once"]},
    "per-procedure": {"patterns": ["per-procedure"]},
    "per-event": {"patterns": ["per-event"]},
    "per-line": {"patterns": ["per-line"]},
    "per-encounter-if-indicated": {"patterns": ["per-encounter-if-indicated"]},
    "ongoing": {"patterns": ["ongoing"]},
    "per-cycle": {"patterns": ["per-cycle"]},
    "once-per-transition": {"patterns": ["once-per-transition"]},
    "per-update": {"patterns": ["per-update"]},
    "once-per-line": {"patterns": ["once-per-line"]},
    "once-then-ongoing": {"patterns": ["once", "ongoing"]},
    "weekly": {"patterns": ["scheduled"], "schedules": [{"intervals": [iv("P1W")]}]},
    "weekly (Beispiel der S3-LL Palliativmedizin 3.0, Kap. 7.4.1; evidenzbasierte Zeitpunkte fehlen)": {
        "patterns": ["scheduled"],
        "schedules": [{"source": PAL, "section": "Kap. 7.4.1", "intervals": [iv("P1W")],
                       "notes": "Beispiel der Leitlinie; evidenzbasierte Zeitpunkte fehlen"}]},
    "once (Update ad-hoc)": {"patterns": ["once"], "notes": "Aktualisierung bei Bedarf"},
    "once (Update bei Zweittumor)": {"patterns": ["once"], "notes": "Aktualisierung bei Zweittumor"},
    "once (Update bei Re-Biopsie)": {"patterns": ["once"], "notes": "Aktualisierung bei Re-Biopsie"},
    "once je Primärtumor (neue Angabe bei Zweittumor)": {
        "patterns": ["once"], "notes": "je Primärtumor; neue Angabe bei Zweittumor"},
    "once-per-treatment-completion (Aktualisierung bei Änderung des Nachsorgeplans)": {
        "patterns": ["once-per-treatment-completion"], "notes": "Aktualisierung bei Änderung des Nachsorgeplans"},
    "once-per-treatment-completion (Aktualisierung ad-hoc)": {
        "patterns": ["once-per-treatment-completion"], "notes": "Aktualisierung bei Bedarf"},
    "per-encounter (täglich in Sterbephase)": {
        "patterns": ["per-encounter", "scheduled"],
        "schedules": [{"condition": "Sterbephase", "intervals": [iv("P1D")]}]},
    "per-encounter / Q1M": {"patterns": ["per-encounter", "scheduled"], "schedules": [{"intervals": [iv("P1M")]}]},
    "per-encounter / Q1M in SPV": {
        "patterns": ["per-encounter", "scheduled"],
        "schedules": [{"condition": "in der spezialisierten Palliativversorgung (SPV)", "intervals": [iv("P1M")]}]},
    "per-event; Abfrage bei jedem Kontakt (per-encounter)": {
        "patterns": ["per-event", "per-encounter"], "notes": "Abfrage bei jedem Kontakt"},
    "per-line; zusätzlich bei Regimewechsel innerhalb der Linie": {
        "patterns": ["per-line", "per-event"], "notes": "zusätzlich bei Regimewechsel innerhalb der Linie"},
    "Q3M-Y1-Y2;Q6M-Y3-Y5": {"patterns": ["scheduled"], "schedules": [{"intervals": S3_FOLLOWUP}]},
    "Q6-9W oder Q3M": {
        "patterns": ["scheduled"],
        "schedules": [{"intervals": [iv("P6W", every_max="P9W")]}, {"intervals": [iv("P3M")]}],
        "notes": "zwei Alternativen: alle 6–9 Wochen oder alle 3 Monate"},
    "Re-Evaluation der Feststellung spätestens nach 72 h im multiprofessionellen Team (S3-LL Palliativmedizin 3.0, Kap. 21.2)": {
        "patterns": ["per-event", "scheduled"],
        "schedules": [{"source": PAL, "section": "Kap. 21.2", "anchor": "Feststellung der Sterbephase",
                       "at": ["PT72H"], "notes": "Re-Evaluation im multiprofessionellen Team, spätestens nach 72 h"}]},
    "regelmäßig + bei klinischer Veränderung; instrumentabhängig (z. B. MIDOS stationär 1–2× täglich, IPOS in regelmäßigen Intervallen, z. B. wöchentlich)": {
        "patterns": ["scheduled", "per-event"],
        "schedules": [{"condition": "MIDOS, stationär", "intervals": [iv("P1D")], "notes": "1–2× täglich"},
                      {"condition": "IPOS", "intervals": [iv("P1W")], "notes": "Beispiel: wöchentlich"}],
        "notes": "regelmäßig und bei klinischer Veränderung; Intervall abhängig vom Instrument"},
    "ad-hoc (je Therapieentscheidung/Therapiezieländerung) + regelmäßige Re-Evaluation; in der Sterbephase kontinuierlich": {
        "patterns": ["ad-hoc", "ongoing"],
        "notes": "je Therapieentscheidung bzw. Therapiezieländerung; regelmäßige Re-Evaluation; in der "
                 "Sterbephase kontinuierlich"},
    "once je Staging-Ereignis (cTNM vor Therapiebeginn, pTNM nach Resektion, ycTNM/ypTNM nach neoadjuvanter Therapie, rTNM bei Rezidiv); eine festgesetzte Klassifikation bleibt unverändert – Folgeereignisse als eigene Klassifikation mit Präfix erfassen, nicht überschreiben": {
        "patterns": ["per-event"],
        "notes": "je Staging-Ereignis (cTNM vor Therapiebeginn, pTNM nach Resektion, ycTNM/ypTNM nach "
                 "neoadjuvanter Therapie, rTNM bei Rezidiv); eine festgesetzte Klassifikation bleibt unverändert – "
                 "Folgeereignisse als eigene Klassifikation mit Präfix erfassen, nicht überschreiben"},
    "NSCLC: Q6-9M-Y1-Y3 (Onkopedia; S3 nennt kein Intervall) · SCLC LD ohne PCI: Q3M-Y1;Q6M-Y2;Q12M-Y3 (Mo 3–36 obligat, Mo 48/60 fakultativ; Onkopedia SCLC Tab. 9) · ad-hoc bei klinischem Verdacht bzw. vor Resektion des Primärtumors (SCLC LD)": {
        "patterns": ["scheduled", "ad-hoc"],
        "schedules": [
            {"applies_to": ["NSCLC"], "source": ONK_N, "intervals": [iv("P6M", "P0M", "P3Y", every_max="P9M")],
             "notes": "S3-LL nennt kein Intervall"},
            {"applies_to": ["SCLC"], "condition": "limitiertes Stadium ohne PCI", "source": ONK_S,
             "section": "Tab. 9",
             "intervals": [iv("P3M", "P0M", "P1Y"), iv("P6M", "P1Y", "P2Y"), iv("P12M", "P2Y", "P3Y")],
             "notes": "Monat 3–36 obligat, Monat 48 und 60 fakultativ"}],
        "notes": "ad-hoc bei klinischem Verdacht bzw. vor Resektion des Primärtumors (SCLC LD)"},
    "S3 (Visitenrhythmus Empf. 16.7; CT dort nur eine der bildgebenden Optionen, kein CT-spezifisches Intervall): Q3M-Y1-Y2;Q6M-Y3-Y5 · Onkopedia NSCLC: M12;M24;M36;M48;M60 (+M3;M6;M18 nach RT/RCT) · Onkopedia SCLC: Q3M-Y1;Q6M-Y2;Q12M-Y3-Y5": {
        "patterns": ["scheduled"],
        "schedules": [
            {"source": S3, "section": "Empf. 16.7", "intervals": S3_FOLLOWUP,
             "notes": "Visitenrhythmus; CT dort nur eine der bildgebenden Optionen, kein CT-spezifisches Intervall"},
            {"applies_to": ["NSCLC"], "source": ONK_N, "at": ["P12M", "P24M", "P36M", "P48M", "P60M"]},
            {"applies_to": ["NSCLC"], "condition": "nach Radio- bzw. Radiochemotherapie", "source": ONK_N,
             "at": ["P3M", "P6M", "P18M"], "notes": "zusätzlich zu den übrigen Zeitpunkten"},
            {"applies_to": ["SCLC"], "source": ONK_S, "intervals": SCLC_FOLLOWUP}]},
    "S3: Q3M-Y1-Y2;Q6M-Y3-Y5 · Onkopedia NSCLC: M3;M6;M12;M18;M24;M36;M48;M60 · Onkopedia SCLC: Q3M-Y1;Q6M-Y2;Q12M-Y3-Y5": {
        "patterns": ["scheduled"],
        "schedules": [
            {"source": S3, "intervals": S3_FOLLOWUP},
            {"applies_to": ["NSCLC"], "source": ONK_N,
             "at": ["P3M", "P6M", "P12M", "P18M", "P24M", "P36M", "P48M", "P60M"]},
            {"applies_to": ["SCLC"], "source": ONK_S, "intervals": SCLC_FOLLOWUP}]},
    "NSCLC: M3;M6;(M12;M18;M24) · SCLC: M3;M6;M9;(M12;M18;M24) · nach RT/RCT: bis Ende Pneumonitis-Risiko": {
        "patterns": ["scheduled"],
        "schedules": [
            {"applies_to": ["NSCLC"], "at": ["P3M", "P6M"], "at_optional": ["P12M", "P18M", "P24M"]},
            {"applies_to": ["SCLC"], "at": ["P3M", "P6M", "P9M"], "at_optional": ["P12M", "P18M", "P24M"]},
            {"condition": "nach Radio- bzw. Radiochemotherapie", "notes": "bis zum Ende des Pneumonitis-Risikos"}]},
    "NSCLC ALK+/ROS1+/NTRK+/RET+/MET-Exon-14+: Q3-9M, auch asymptomatisch (S3 Empf. 8.132/8.139/8.143/8.145/8.147; Onkopedia NSCLC ALK+: z. B. Q3-6M) · NSCLC EGFR+: Q6M oder Q12M (S3 Empf. 8.120: z. B. halbjährlich oder jährlich) · SCLC ED mit active surveillance statt PCI: Q3M-Y1;Q6M-PostY1 (S3 Empf. 9.26) · ad-hoc bei klinischem Verdacht auf Hirnmetastasen (S3 Empf. 16.9)": {
        "patterns": ["scheduled", "ad-hoc"],
        "schedules": [
            {"applies_to": ["NSCLC"], "condition": "ALK+, ROS1+, NTRK+, RET+ oder MET-Exon-14+; auch asymptomatisch",
             "source": S3, "section": "Empf. 8.132, 8.139, 8.143, 8.145, 8.147",
             "intervals": [iv("P3M", every_max="P9M")], "notes": "Onkopedia NSCLC (ALK+): z. B. alle 3–6 Monate"},
            {"applies_to": ["NSCLC"], "condition": "EGFR+", "source": S3, "section": "Empf. 8.120",
             "intervals": [iv("P6M", every_max="P12M")], "notes": "z. B. halbjährlich oder jährlich"},
            {"applies_to": ["SCLC"], "condition": "extensives Stadium mit aktiver Überwachung statt PCI",
             "source": S3, "section": "Empf. 9.26", "intervals": [iv("P3M", "P0M", "P1Y"), iv("P6M", "P1Y")]}],
        "notes": "ad-hoc bei klinischem Verdacht auf Hirnmetastasen (S3 Empf. 16.9)"},
    "per-imaging-event (gekoppelt an restagingImagingDate): NSCLC-Erstlinie erstmals nach 2, spätestens 3 Zyklen (6–9 W; S3 Empf. 8.84/8.100) · Q6-9W unter laufender System-/Erhaltungstherapie, NSCLC und SCLC (S3 Empf. 16.9, Kap. 16.4) · Q6-8W in der therapiefreien Beobachtung nach Erstlinientherapie, NSCLC (Onkopedia NSCLC Kap. 8.2) · SCLC-Induktion: nach frühestens 2, i. d. R. 3–4 Zyklen (Onkopedia SCLC Kap. 6.1.1.4.1.7) · 1 Monat nach Abschluss der Induktionsbehandlung (S3 Empf. 16.9)": {
        "patterns": ["per-imaging-event", "scheduled"], "schedules": RESTAGING,
        "notes": "gekoppelt an restagingImagingDate"},
    "NSCLC-Erstlinie: erste Kontrolle nach 2, spätestens 3 Zyklen (6–9 W; S3 Empf. 8.84/8.100) · Q6-9W unter laufender System-/Erhaltungstherapie, NSCLC und SCLC (S3 Empf. 16.9, Kap. 16.4) · Q6-8W in der therapiefreien Beobachtung nach Erstlinientherapie, NSCLC (Onkopedia NSCLC Kap. 8.2) · SCLC-Induktion: Ansprechensbeurteilung nach frühestens 2, i. d. R. 3–4 Zyklen (Onkopedia SCLC Kap. 6.1.1.4.1.7) · 1 Monat nach Abschluss der Induktionsbehandlung (S3 Empf. 16.9)": {
        "patterns": ["scheduled"], "schedules": RESTAGING},
    "Q3-6W unter laufender Erhaltungstherapie (S3 Empf. 16.9: „mindestens alle 3-6 Wochen“) · Q6-9W unter laufender Systemtherapie, gekoppelt an das CT-Restaging (Intervall lt. Expert:innen-Erhebung DE-042/043; S3 Empf. 16.9 nennt 6–9 Wochen für CT-Kontrollen) · Q6-8W in der therapiefreien Beobachtung nach Erstlinientherapie, NSCLC (Onkopedia NSCLC Kap. 8.2)": {
        "patterns": ["scheduled"],
        "schedules": [
            {"condition": "unter laufender Erhaltungstherapie", "source": S3, "section": "Empf. 16.9",
             "intervals": [iv("P3W", every_max="P6W")], "notes": "mindestens in diesem Abstand"},
            {"condition": "unter laufender Systemtherapie, gekoppelt an das CT-Restaging",
             "source": "mihub-erhebung-nachsorge-wg-2026-07", "section": "DE-042, DE-043",
             "intervals": [iv("P6W", every_max="P9W")],
             "notes": "S3 Empf. 16.9 nennt 6–9 Wochen für CT-Kontrollen"},
            {"applies_to": ["NSCLC"], "condition": "therapiefreie Beobachtung nach Erstlinientherapie",
             "source": ONK_N, "section": "Kap. 8.2", "intervals": [iv("P6W", every_max="P8W")]}]},
}

# ---------------------------------------------------------------------------------------------
# 2.3 Rollen
# ---------------------------------------------------------------------------------------------
ROLE_WORDS = {
    "Onkolog:in": "oncologist", "Onkologie": "oncologist", "Pneumolog:in": "pulmonologist",
    "Pneumologie": "pulmonologist", "Thoraxchirurg:in": "thoracic-surgeon",
    "Strahlentherapeut:in": "radiation-oncologist", "Radiolog:in": "radiologist", "Radiologie": "radiologist",
    "Nuklearmedizin": "nuclear-medicine-physician", "Patholog:in": "pathologist", "Pathologie": "pathologist",
    "Molekularpathologie": "molecular-pathologist", "Hausärzt:in": "gp", "MFA": "mfa", "Pflege": "nurse",
    "Palliativ-Team": "palliative-team", "Psychoonkologie": "psycho-oncologist",
    "Psychoonkolog:in": "psycho-oncologist", "Sozialdienst": "social-worker", "Seelsorge": "chaplain",
    "Reha-Einrichtung": "rehabilitation-facility", "MDT (Tumorboard)": "tumor-board", "Tumorboard": "tumor-board",
    "MDT": "tumor-board", "Lead-Clinician": "lead-clinician", "Apotheke": "pharmacist", "Krankenhaus": "hospital",
    "Ernährungsmedizin": "nutrition-specialist", "Tumordokumentar:in": "tumor-documentalist", "Labor": "laboratory",
    "Forscher:in": "researcher", "Patient:in": "patient",
}
# Werte, die sich nicht nur aus Rollenwörtern zusammensetzen: (Rollen, Erläuterung)
ROLE_SPECIAL = {
    "Lead-Clinician (Onkolog:in / Pneumolog:in / Thoraxchirurg:in / Strahlentherapeut:in)": (
        ["lead-clinician"], "Lead-Clinician: Onkolog:in, Pneumolog:in, Thoraxchirurg:in oder Strahlentherapeut:in"),
    "Lead-Clinician (Onkolog:in / Pneumolog:in / Thoraxchirurg:in)": (
        ["lead-clinician"], "Lead-Clinician: Onkolog:in, Pneumolog:in oder Thoraxchirurg:in"),
    "Onkolog:in / Pneumolog:in / Thoraxchirurg:in (Pflege supportiv)": (
        ["oncologist", "pulmonologist", "thoracic-surgeon", "nurse"], "Pflege supportiv"),
    "Onkolog:in (Pflege supportiv)": (["oncologist", "nurse"], "Pflege supportiv"),
    "Primärbehandelnde (Onkolog:in, Hausärzt:in) bzw. APV-Behandelnde mit palliativmedizinischer Zusatzqualifikation / SPV-Palliativ-Team": (
        ["primary-treating", "apv-physician", "palliative-team"],
        "Primärbehandelnde: Onkolog:in, Hausärzt:in; APV-Behandelnde mit palliativmedizinischer "
        "Zusatzqualifikation; in der SPV das Palliativ-Team"),
    "Ärzt:in und Pflegefachperson unter Einbeziehung des multiprofessionellen Teams (Palliativ-Team / Lead-Clinician); Dokumentation durch die verantwortliche Fachperson": (
        ["physician", "nurse", "palliative-team", "lead-clinician"],
        "Ärzt:in und Pflegefachperson unter Einbeziehung des multiprofessionellen Teams; Dokumentation durch die "
        "verantwortliche Fachperson"),
    "Palliativ-Team / Pflege / Patient:in (Selbsteinschätzung)": (
        ["palliative-team", "nurse", "patient"], "Patient:in: Selbsteinschätzung"),
    "Primärbehandelnde (Onkolog:in, Hausärzt:in; Indikationsstellung und Einbeziehung von APV/SPV) bzw. Palliativ-Team / MDT": (
        ["primary-treating", "palliative-team", "tumor-board"],
        "Primärbehandelnde (Onkolog:in, Hausärzt:in): Indikationsstellung und Einbeziehung von APV/SPV"),
    "Palliativ-Team / Patient:in (Selbsteinschätzung)": (["palliative-team", "patient"], "Patient:in: Selbsteinschätzung"),
    "Behandlungsteam (Primärbehandelnde/Onkologie; APV-Behandelnde mit palliativmedizinischer Zusatzqualifikation; in SPV Palliativ-Team); Patient:in (Selbsteinschätzung per PROM bevorzugt)": (
        ["treatment-team", "patient"],
        "Behandlungsteam: Primärbehandelnde bzw. Onkologie, APV-Behandelnde mit palliativmedizinischer "
        "Zusatzqualifikation, in der SPV das Palliativ-Team; Patient:in: Selbsteinschätzung, bevorzugt per PROM"),
    "Onkolog:in / Pneumolog:in (Therapieführung) + Palliativ-Team": (
        ["oncologist", "pulmonologist", "palliative-team"], "Onkolog:in bzw. Pneumolog:in: Therapieführung"),
    "Patient:in (PROM); Onkologie-Triage": (["patient", "oncologist"], "Patient:in: PROM; Onkologie: Triage"),
    "Onkologie / PROM-Plattform": (["oncologist"], "Erfassung über eine PROM-Plattform"),
    "Tumorboard / MDT": (["tumor-board"], None),
}


def parse_roles(text: str) -> tuple[list[str], str | None]:
    if text in ROLE_SPECIAL:
        return list(ROLE_SPECIAL[text][0]), ROLE_SPECIAL[text][1]
    parts = [p.strip() for p in re.split(r" / | \+ ", text) if p.strip()]
    roles = []
    for p in parts:
        if p not in ROLE_WORDS:
            raise SystemExit(f"Rolle nicht zuordenbar: {p!r} (aus {text!r})")
        if ROLE_WORDS[p] not in roles:
            roles.append(ROLE_WORDS[p])
    return roles, None


# ---------------------------------------------------------------------------------------------
# 2.7 Quellen und Evidenzlevel
# ---------------------------------------------------------------------------------------------
def source_id(ref: dict) -> str:
    s, v, u = ref["source"], ref.get("version", ""), ref.get("url", "")
    simple = {"S3-LL Lungenkarzinom": "s3-lungenkarzinom-5.1", "S3-LL Palliativmedizin": "s3-palliativmedizin-3.0",
              "S3-LL Tabakentwöhnung": "s3-tabak-3.1", "Onkopedia NSCLC": "onkopedia-nsclc-2025-04",
              "Onkopedia SCLC": "onkopedia-sclc-2026-08", "OCP Lung (AU)": "ocp-lung-2", "G-BA KFE-RL": "gba-kfe-rl",
              "LuKrFrühErkV": "lukrfrueherkv"}
    if s in simple:
        return simple[s]
    if s == "AG LONKO / Survivorship":
        return "ag-lonko-uag-daten-2021" if "UAG_Daten" in u else "ag-lonko-uag-versorgungsmodelle-2021"
    if s == "Expert:innen-Erhebung MiHUB":
        if "Allgemeinmedizin" in v:
            return "mihub-erhebung-allgemeinmedizin-2026-10"
        if "Nachsorge-WG" in v:
            return "mihub-erhebung-nachsorge-wg-2026-07"
    if s == "andere":
        for key, sid in (("Klein A-A", "klein-2026"), ("Supportive Therapie", "s3-supportive-2.1"),
                         ("DKG Erhebungsbogen", "dkg-eb-lunge-k1"), ("Psychoonkologie", "s3-psychoonkologie-2.1"),
                         ("Impfungen bei malignen", "onkopedia-impfungen-2026-05"), ("STIKO", "stiko-2026"),
                         ("EORTC QLQ-C30", "eortc-qlq-c30-manual-3")):
            if key in v:
                return sid
    raise SystemExit(f"Quelle nicht zuordenbar: {s!r} / {v!r}")


def evidence_level(value: str, default_scale: str) -> dict:
    v = str(value).strip()
    notes = None
    m = re.match(r"^(.*?)\s*\((.*)\)$", v)
    if m:
        v, notes = m.group(1).strip(), m.group(2).strip()
    if "⊕" in v:
        scale = "grade"
    elif re.match(r"^I", v):
        scale = "agiho-escmid"
        notes = None if notes and notes.startswith("AGIHO/ESCMID-Skala") else notes
    elif re.match(r"^\d[ab]$", v):
        scale = "oxford-2009"
    elif re.match(r"^\d(\+\+|\+|-)$", v):
        scale = "sign"
    else:
        scale = default_scale
    if scale == "none":
        raise SystemExit(f"Evidenzlevel {value!r} ohne Skala der Quelle")
    d = {"value": v, "scale": scale}
    if notes:
        d["notes"] = notes
    return d


# ---------------------------------------------------------------------------------------------
# 2.5 Historie, 2.6 offene Punkte, 2.12 Prüfläufe
# ---------------------------------------------------------------------------------------------
SPLIT_RE = re.compile(r";\s+(?=(?:Abgleich\s+)?20\d\d-\d\d-\d\d(?:\s+\([^)]*\))?:\s)")
HEAD_RE = re.compile(r"^(?:Abgleich\s+)?(20\d\d-\d\d-\d\d)(?:\s+\(([^)]*)\))?:\s+(.*)$", re.S)


def split_history(entry: dict) -> dict:
    out = {"version": entry["version"]}
    if entry.get("id"):
        out["id"] = entry["id"]
    out["date"] = entry["date"]
    changes = []
    for i, seg in enumerate(SPLIT_RE.split(entry["change"])):
        seg = seg.strip().rstrip(";").strip()
        m = HEAD_RE.match(seg) if i else None
        if m:
            prefix = m.group(2)
            text = m.group(3).strip()
            if seg.startswith("Abgleich"):
                prefix = "Abgleich" if not prefix else f"Abgleich, {prefix}"
            changes.append({"date": m.group(1), "change": f"{prefix}: {text}" if prefix else text})
        else:
            changes.append({"date": str(entry["date"]), "change": seg})
    out["changes"] = changes
    if entry.get("reference"):
        out["reference"] = entry["reference"]
    return out


ISSUE_TYPES = [  # Reihenfolge = Vorrang; maschinell vorbelegt, im Review zu prüfen
    ("privacy", r"Consent|Datenschutz|Zugriffsrecht|schutzbedürftig|personenbezogen"),
    ("mapping", r"Mapping|Profil|\bFHIR\b|oBDS|MII[- ]|KBV|ISiK|mCODE|openEHR|Extension|Ressource|DocumentReference"),
    ("terminology", r"SNOMED|LOINC|ICD|OPS\b|\bATC\b|KDL|Coding|Code\b|Codes\b|ValueSet|Terminolog|Wertebereich|\$lookup"),
    ("modelling", r"Kardinalität|Datentyp|Element(e)? (trennen|zusammenführen|aufteilen)|eigene[ns]? Element|Teil-Elemente|Komponente"),
    ("scope", r"Abgrenzung|Phase|Geltungsbereich|aufnehmen\?|zurückgestellt"),
    ("source", r"Leitlinie|S3|Onkopedia|Empf\.|Quelle"),
]


def structure_issues(items: list) -> list:
    out = []
    for i, text in enumerate(items, 1):
        if isinstance(text, dict):
            out.append(text)
            continue
        typ = next((t for t, rx in ISSUE_TYPES if re.search(rx, text)), "clinical")
        d = {"id": f"I{i}", "type": typ, "status": "open", "text": text}
        refs = sorted(set(re.findall(r"Issue #(\d+)", text)), key=int)
        if refs:
            d["ref"] = ", ".join(f"#{r}" for r in refs)
        out.append(d)
    return out


def run_id(date: str, report: str) -> str:
    stem = re.sub(r"^docs/(reviews/)?", "", report.split(";")[0].strip())
    stem = re.sub(r"\.md.*$", "", stem.split("/")[-1])
    stem = re.sub(r"^\d{4}-\d\d-\d\d-", "", stem)
    sect = re.search(r"§\s*([\d.]+)", report)
    if "audit-log" in report and sect:
        stem = "audit-log-" + sect.group(1).replace(".", "-")
    return f"{date}-{stem}"


def collect_runs(docs: list[dict]) -> dict:
    """(date, report) → {id, date, method (kürzeste Fassung), report}."""
    groups: dict = {}
    for d in docs:
        for v in (d.get("provenance") or {}).get("verification") or []:
            if "run" in v:
                continue
            k = (str(v["date"]), v["report"])
            g = groups.setdefault(k, {"id": run_id(*k), "date": k[0], "method": v["method"], "report": v["report"]})
            if len(v["method"]) < len(g["method"]):
                g["method"] = v["method"]
    ids = [g["id"] for g in groups.values()]
    dup = {i for i in ids if ids.count(i) > 1}
    for k, g in groups.items():
        if g["id"] in dup:
            g["id"] = run_id(k[0], k[1]) + "-" + re.sub(r"[^a-z]+", "-", g["method"].lower())[:24].strip("-")
    return groups


def migrate_verification(entries: list, runs: dict) -> list:
    out = []
    for v in entries:
        if "run" in v:
            out.append(v)
            continue
        g = runs[(str(v["date"]), v["report"])]
        if not v["method"].startswith(g["method"]):
            raise SystemExit(f"Prüflauf-Methode passt nicht zur Basis: {v['method'][:80]!r}")
        d = {"run": g["id"]}
        if v.get("scope"):
            d["scope"] = v["scope"]
        if v.get("result"):
            d["result"] = v["result"]
        rest = v["method"][len(g["method"]):].lstrip(";").strip()
        if rest:
            d["notes"] = rest
        out.append(d)
    return out


# ---------------------------------------------------------------------------------------------
# 2.9 Reference-Ziele und Einheiten
# ---------------------------------------------------------------------------------------------
REFERENCE_TARGETS = {
    "survivorshipCarePlan": ["DocumentReference"],
    "advanceDirectiveDocument": ["DocumentReference", "Consent"],
    "treatmentDecisionDocumentation": ["DocumentReference", "CarePlan"],
    "coTreatingProviderContact": ["CareTeam", "PractitionerRole"],
    "currentMedicationPlan": ["List", "MedicationRequest"],
    "diagnosticReportDocument": ["DocumentReference", "DiagnosticReport"],
    "dischargeOrVisitReport": ["DocumentReference", "Composition"],
    "laboratoryResultsReport": ["DiagnosticReport"],
    "referralOrder": ["ServiceRequest"],
    "responsiblePrimaryCarePhysician": ["Practitioner", "PractitionerRole"],
}
UNITS_ADDED = {"ecogPerformanceStatus": ["{score}"], "ecogPerformanceStatusSurveillance": ["{score}"],
               "therapyLineNumber": ["1"]}


# ---------------------------------------------------------------------------------------------
def migrate(doc: dict, tags: dict, sources: dict, runs: dict) -> dict:
    if doc.get("schema_version") == SCHEMA_VERSION:
        return doc
    name, dt = doc["name"], doc["datatype"]
    new: dict = {}
    for k, v in doc.items():
        if k == "uuid":
            new[k] = v
            new["schema_version"] = SCHEMA_VERSION
        elif k == "tumor_entity":
            ents = []
            for t in v or []:
                for x in (["NSCLC", "SCLC"] if t == "lung_cancer_any" else [t]):
                    if x not in ents:
                        ents.append(x)
            new[k] = ents
        elif k == "datatype":
            new[k] = "string" if v == "text" else v
        elif k == "cardinality":
            new[k] = v
            if dt == "Reference":
                if name not in REFERENCE_TARGETS:
                    raise SystemExit(f"{name}: Reference ohne Zielangabe in REFERENCE_TARGETS")
                new["reference_targets"] = REFERENCE_TARGETS[name]
            if "unit" not in doc and name in UNITS_ADDED:
                new["units"] = UNITS_ADDED[name]
        elif k == "unit":
            new["units"] = [v]
        elif k == "value_set":
            new[k] = migrate_value_set(name, dt, v or {}, tags)
        elif k == "care_process":
            new[k] = migrate_care_process(v or {})
        elif k == "evidence":
            new[k] = {"guideline_references": [migrate_ref(r, sources) for r in v.get("guideline_references") or []]}
        elif k == "provenance":
            p = {kk: vv for kk, vv in v.items() if kk not in ("created_by", "git_commit")}
            if p.get("history"):
                p["history"] = [split_history(h) for h in p["history"]]
                last = p["history"][-1]
                last["changes"].append({"date": MIGRATION_DATE, "change": MIGRATION_NOTE})
                ref = last.get("reference", "")
                if MIGRATION_REF not in ref:
                    last["reference"] = f"{ref}; {MIGRATION_REF}" if ref else MIGRATION_REF
            if p.get("verification"):
                p["verification"] = migrate_verification(p["verification"], runs)
            new[k] = p
        elif k == "issues":
            new[k] = structure_issues(v or [])
        else:
            new[k] = v
    if "schema_version" not in new:
        new = {"schema_version": SCHEMA_VERSION, **new}
    return new


def migrate_value_set(name: str, dt: str, vs: dict, tags: dict) -> dict:
    out = {}
    codings = [dict(c, role=coding_role(name, dt, c, tags)) for c in vs.get("codings") or []]
    has_value = any(c["role"] == "value" for c in codings) or bool(vs.get("uri"))
    has_concept = any(c["role"] in ("concept", "encounter-type", "document-class") for c in codings)
    for k, v in vs.items():
        if k == "binding_strength":
            if has_value:
                out["binding_strength"] = v
            elif has_concept:
                out["concept_binding_strength"] = v
            # ohne Codes und ohne uri ist die Bindungsstärke gegenstandslos und entfällt
        elif k == "codings":
            out["codings"] = [{"system": c["system"], "code": c["code"], **({"display": c["display"]} if "display" in c else {}),
                               "role": c["role"]} for c in codings]
        else:
            out[k] = v
    return out


def migrate_care_process(cp: dict) -> dict:
    out = {}
    for k, v in cp.items():
        if k == "frequency_pattern":
            if v not in FREQUENCY:
                raise SystemExit(f"Frequenz nicht zuordenbar: {v!r}")
            f = FREQUENCY[v]
            assert set(f["patterns"]) <= PATTERNS, f
            out["frequency"] = copy.deepcopy(f)
        elif k == "responsible_role":
            roles, note = parse_roles(v)
            out["responsible_roles"] = roles
            if note:
                out["role_notes"] = note
        elif k == "data_flows":
            flows = []
            for fl in v or []:
                g = {}
                for kk, vv in fl.items():
                    if kk == "actor_role":
                        g["actor_roles"] = parse_roles(vv)[0]
                    else:
                        g[kk] = vv
                flows.append(g)
            out[k] = flows
        else:
            out[k] = v
    return out


def migrate_ref(r: dict, sources: dict) -> dict:
    if r.get("source") in sources:
        return r
    sid = source_id(r)
    src = sources[sid]
    norm = lambda s: re.sub(r"\s+", " ", str(s or "")).strip()
    # bei „andere“ stand der Titel in version; die Zuordnung erfolgt dort über eindeutige Stichwörter
    if r["source"] != "andere" and norm(r.get("version")) != norm(src.get("version")):
        raise SystemExit(f"Version weicht vom Verzeichnis ab ({sid}): {r.get('version')!r}")
    out = {"source": sid}
    for k, v in r.items():
        if k in ("source", "version"):
            continue
        if k == "url" and v == src.get("url"):
            continue
        if k == "recommendation_grade" and v == "n/a":
            continue
        if k == "evidence_level":
            if v == "n/a":
                continue
            out[k] = evidence_level(v, src["evidence_scale"])
            continue
        out[k] = v
    return out


def load_tags() -> dict:
    return yaml.safe_load(SCT_TAGS_FILE.read_text())["tags"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write-runs", action="store_true")
    a = ap.parse_args()
    files = [Path(p) for p in a.paths] or sorted((ROOT / "elements").glob("*/*.yaml"))
    sources = {s["id"]: s for s in yaml.safe_load((ROOT / "registry/sources.yaml").read_text())["sources"]}
    tags = load_tags()
    docs = {f: yaml.safe_load(f.read_text()) for f in files}
    runs_file = ROOT / "registry/verification-runs.yaml"
    known = yaml.safe_load(runs_file.read_text())["runs"] if runs_file.exists() else []
    runs = {(str(r["date"]), r["report"]): r for r in known}
    for k, g in collect_runs(list(docs.values())).items():
        runs.setdefault(k, g)
    changed = 0
    for f, d in docs.items():
        new = migrate(d, tags, sources, runs)
        if new != d:
            changed += 1
            if not a.check:
                f.write_text(yaml.safe_dump(new, allow_unicode=True, sort_keys=False, width=100))
    if a.write_runs and not a.check:
        lst = sorted(runs.values(), key=lambda r: (r["date"], r["id"]))
        runs_file.write_text("# Prüfläufe über mehrere Elemente (Schema 2.0). Die Elemente verweisen in\n"
                             "# provenance.verification[].run auf die id; elementbezogene Ergebnisse stehen im Element.\n"
                             + yaml.safe_dump({"runs": lst}, allow_unicode=True, sort_keys=False, width=100))
    print(f"{'Zu migrieren' if a.check else 'Migriert'}: {changed} von {len(files)} Dateien")
    return 0


if __name__ == "__main__":
    sys.exit(main())
