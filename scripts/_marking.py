#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Kennzeichnung der Datenelemente: Publikationsstatus und KI-Nutzung.

Jede Elementdatei beginnt mit einer Kommentarzeile, die Status und KI-Nutzung nennt. So ist auch eine einzeln
geöffnete oder weitergegebene Datei als Entwurf und als KI-gestützt erstellt erkennbar (AI_USAGE.md §5.2).
Die Zeile folgt aus `iso13972_metadata.publication_status`; `scripts/validate.py` prüft sie, die generierten
Sichten (`scripts/build-catalog.py`, `scripts/build-fhir-logical-models.py`) verwenden dieselben Texte.

Aufruf:
  python scripts/_marking.py            # setzt oder aktualisiert die Kopfzeile in allen elements/<phase>/*.yaml
  python scripts/_marking.py PFAD …     # nur diese Dateien oder Ordner (z. B. Entwürfe)
  python scripts/_marking.py --check    # schreibt nichts; Exit-Code 1, wenn eine Kopfzeile fehlt oder veraltet ist
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Kurzform je Status (Bedeutung: GLOSSARY.md §21). Kein Status sagt etwas über die Zweckbestimmung (DISCLAIMER.md).
STATUS_TEXT = {
    "AuthorDraft": "ENTWURF, klinisch nicht geprüft",
    "CommitteeDraft": "ENTWURF in fachlicher Abstimmung",
    "Submitted": "ENTWURF, zur Freigabe eingereicht",
    "ApprovedForTesting": "zur Erprobung freigegeben",
    "ApprovedForProductionUse": "freigegeben",
    "Superseded": "durch eine neuere Fassung ersetzt",
    "Withdrawn": "zurückgezogen",
    "Rejected": "abgelehnt",
}
DRAFT_STATUS = {"AuthorDraft", "CommitteeDraft", "Submitted"}
# Wert der Spalte `ai_usage` in den CSV-Sichten
AI_USAGE_VALUE = "KI-gestützt erstellt"
HEADER_START = "# Status: "
STATUS_LINE = re.compile(r"^\s+publication_status:\s*['\"]?(\w+)", re.M)


def header_line(status: str) -> str:
    """Kopfzeile einer Elementdatei."""
    return (f"{HEADER_START}{status} – {STATUS_TEXT.get(status, 'Status unbekannt')} · {AI_USAGE_VALUE} · "
            "siehe AI_USAGE.md und DISCLAIMER.md")


def with_header(text: str, status: str) -> str:
    """Text der Elementdatei mit aktueller Kopfzeile (eine vorhandene wird ersetzt)."""
    first, sep, rest = text.partition("\n")
    body = rest if first.startswith(HEADER_START) and sep else text
    return header_line(status) + "\n" + body


def header_error(text: str, status: str) -> str | None:
    """Meldung, wenn die Kopfzeile fehlt oder nicht zum Status passt."""
    first = text.partition("\n")[0].rstrip("\r")
    if first == header_line(status):
        return None
    what = "ist veraltet" if first.startswith(HEADER_START) else "fehlt"
    return f"Kopfzeile mit Status und KI-Hinweis {what} (python scripts/_marking.py)"


def catalog_note(statuses: list[str]) -> str:
    """Hinweis am Anfang der generierten Markdown-Sichten; die Zahlen folgen aus dem Bestand."""
    total = len(statuses)
    count = Counter(statuses)
    if count.get("AuthorDraft") == total:
        status = (f"Alle {total} Datenelemente haben den Status `AuthorDraft`: Sie sind klinisch noch nicht geprüft und "
                  "können Fehler enthalten.")
    else:
        parts = ", ".join(f"{n} × `{s}`" for s, n in sorted(count.items()))
        status = (f"Status der {total} Datenelemente: {parts}. Nur `ApprovedForProductionUse` ist klinisch freigegeben.")
    head = "Entwurf – mit KI-Unterstützung erstellt." if DRAFT_STATUS & set(count) else "Mit KI-Unterstützung erstellt."
    return (f"> ⚠️ **{head}** {status} Definitionen, Codes, Zuordnungen und Quellenangaben sind mit Unterstützung von "
            "KI-Sprachmodellen (Anthropic Claude) entstanden; Umfang, Modelle und Prüfung stehen in `AI_USAGE.md`. Nicht für "
            "die Versorgung von Patient:innen und nicht für klinische Entscheidungen verwenden (`DISCLAIMER.md`).")


def collect(paths: list[str]) -> list[Path]:
    if not paths:
        return sorted((ROOT / "elements").glob("*/*.yaml"))
    out: list[Path] = []
    for p in map(Path, paths):
        out.extend(sorted(p.rglob("*.yaml")) if p.is_dir() else [p])
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Setzt oder prüft die Kopfzeile mit Status und KI-Hinweis in den Elementdateien.",
                                 epilog="Exit-Codes: 0 = gesetzt bzw. aktuell, 1 = --check hat Abweichungen gefunden oder ein Status fehlt.")
    ap.add_argument("paths", nargs="*", metavar="PFAD", help="Dateien oder Ordner; ohne Angabe alle elements/<phase>/*.yaml")
    ap.add_argument("--check", action="store_true", help="nichts schreiben, nur prüfen")
    args = ap.parse_args(argv)
    changed, problems = 0, []
    files = collect(args.paths)
    for fp in files:
        text = fp.read_text(encoding="utf-8")
        m = STATUS_LINE.search(text)
        if not m:
            problems.append(f"{fp}: publication_status nicht gefunden")
            continue
        err = header_error(text, m.group(1))
        if not err:
            continue
        if args.check:
            problems.append(f"{fp}: {err}")
        else:
            fp.write_text(with_header(text, m.group(1)), encoding="utf-8", newline="\n")
            changed += 1
    for p in problems:
        print("FAIL ", p)
    print(f"{len(files)} Dateien, {changed} geändert, {len(problems)} Abweichungen")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
