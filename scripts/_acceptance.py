# SPDX-License-Identifier: Apache-2.0
"""Gemeinsame Bausteine der Abnahme-Mappe (build-acceptance-workbook.py, merge-acceptance-workbooks.py)."""
from __future__ import annotations

import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "templates" / "acceptance" / "config.yaml"
QUESTIONS = ROOT / "templates" / "acceptance" / "questions.yaml"
WORKBOOK = ROOT / "templates" / "datenelement-abnahme.xlsx"

HEAD = 5                                   # Kopfzeile der Phasenblätter
NR, THEMA, ELEMENT, BEDEUTUNG, EINTRAG, WANN, SCHRITT, FRAGE = FIXED = [
    "Nr.", "Thema", "Datenelement", "Bedeutung (Definition im Katalog)", "Was wird eingetragen?",
    "Wann und durch wen?", "Schritt im Pfadmodell", "Offene Frage an Sie"]
ANTWORT, STAND, ERGEBNIS, AUFLAGE, WER, QUELLE, DATEI = TAIL = [
    "Antwort oder Anmerkung", "Stand (gilt nach dem Zusammenführen)", "Ergebnis", "Auflage oder Änderung",
    "Wer, bis wann", "Quelle", "Quelldatei (technisch)"]
NEU_SPALTEN = [ELEMENT, BEDEUTUNG, EINTRAG, WANN]   # Spalten für Vorschläge neuer Elemente

VOTES = ["OK", "OK, Hinweis", "Ändern", "Nicht nötig", "Nicht mein Gebiet"]
RESULTS = ["abgenommen", "mit Auflage", "nicht abgenommen"]
YES_NO = ["ja", "nein", "teilweise"]
STRONG = "CFE0F5"                          # Füllfarbe der zuständigen Stellen, beim Zusammenführen ausgewertet
MAX_HEIGHT = 408                           # Excel erlaubt höchstens 409 Punkt je Zeile

MINUTEN_GEMELDET = "gemeldete Minuten"     # Spalte im Blatt „Übersicht“
FELD_STAND = "Stand"                       # Zeile im Blatt „Start“ mit Datum und Commit des Katalogs
FELD_STELLE, FELD_MINUTEN, FELD_FRIST = "Ihre Stelle (Kürzel, kein Name)", "Benötigte Minuten (bitte notieren)", "Rückmeldung bis"


def text(value) -> str:
    return "" if value is None else str(value).strip()


def columns(ws) -> dict[str, int]:
    """Spaltenüberschrift -> Spaltennummer."""
    return {c.value: c.column for c in ws[HEAD] if c.value}


def is_phase_sheet(ws) -> bool:
    return ws.cell(HEAD, 1).value == NR


def partner_columns(ws) -> list[str]:
    """Die Spalten der Stellen stehen zwischen der offenen Frage und der Antwort."""
    cols = columns(ws)
    return [h for h, c in cols.items() if cols[FRAGE] < c < cols[ANTWORT]]


def is_element(number: str) -> bool:
    return bool(re.fullmatch(r"[A-Z]+\d+", number))


def put_text(cell, value) -> None:
    """Schreibt fremden Text; ein führendes „=“ darf nicht zur Formel werden."""
    cell.value = value
    if isinstance(value, str) and value.startswith("="):
        cell.data_type = "s"


def line_count(value, width: float) -> int:
    """Geschätzte Zahl der Zeilen eines Textes in einer Spalte dieser Breite; umbrochen wird wie in Excel zwischen Wörtern."""
    return sum(max(1, len(textwrap.wrap(part, max(1, int(width))))) for part in str(value or "").split("\n"))
