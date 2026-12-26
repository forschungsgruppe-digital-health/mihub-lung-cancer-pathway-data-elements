#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Führt ausgefüllte Abnahme-Kopien der Stellen in der leeren Gesamtdatei zusammen.

Aufruf (alle Kopien in einem Lauf, je Stelle nur eine):
  python scripts/merge-acceptance-workbooks.py derived/abnahme/rueckmeldungen/*.xlsx --out derived/abnahme/ergebnis.xlsx

Mit --master die Gesamtdatei angeben, die zusammen mit den Kopien erzeugt wurde. Es wird nichts geschrieben, wenn eine
Datei nicht lesbar oder keiner Stelle zuzuordnen ist, eine Stelle doppelt vorkommt, die Phasen nicht zur Gesamtdatei
passen, diese schon Rückmeldungen enthält oder die Ausgabedatei existiert. Übernommen wird eine Zeile nur, wenn ihr Text
mit der Gesamtdatei übereinstimmt. Auffälligkeiten stehen am Ende unter „Bitte ansehen“.
Das Skript zählt nur; die Ergebnisse trägt ein Mensch ein (Verfahren: docs/acceptance-procedure.md).
"""
from __future__ import annotations

import argparse
import datetime
import re
import sys
import zipfile
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter
from openpyxl.utils.exceptions import InvalidFileException

import _acceptance as A
from _acceptance import text


def rows(ws) -> dict[str, int]:
    """Nummer in Spalte A -> Zeile (nur unterhalb der Kopfzeile)."""
    return {text(r[0].value): r[0].row for r in ws.iter_rows(min_row=A.HEAD + 1, max_col=1) if r[0].value}


def start_field(wb, label: str) -> str:
    return next((text(r[1].value) for r in wb["Start"].iter_rows(max_col=2) if text(r[0].value) == label), "")


def content(ws, row: int) -> list[str]:
    """Was die Stelle gelesen hat, zum Vergleich von Kopie und Gesamtdatei (Leerraum vereinheitlicht)."""
    cols = A.columns(ws)
    label = text(ws.cell(row, cols[A.ELEMENT]).value).split("\n")[0]   # die Gesamtdatei ergänzt dort den Datenschutzhinweis
    return [" ".join(x.split()) for x in
            (label, *(text(ws.cell(row, cols[h]).value) for h in (A.BEDEUTUNG, A.EINTRAG, A.WANN, A.FRAGE)))]


def phase_sheets(wb) -> dict[str, object]:
    """Titel der Phase (Zelle A1) -> Blatt; unabhängig vom Blattnamen."""
    return {text(ws["A1"].value): ws for ws in wb if A.is_phase_sheet(ws)}


def load(path: Path):
    try:
        return openpyxl.load_workbook(path)
    except (OSError, KeyError, ValueError, SyntaxError, zipfile.BadZipFile, InvalidFileException):   # SyntaxError: defektes XML
        return None


class Merger:
    def __init__(self, master: Path):
        self.wb = load(master)
        if self.wb is None or "Start" not in self.wb.sheetnames:
            sys.exit(f"ABBRUCH: {master} ist keine lesbare Gesamtdatei.")
        if start_field(self.wb, A.FELD_STELLE):
            sys.exit(f"ABBRUCH: {master} ist die Kopie einer Stelle, nicht die Gesamtdatei.")
        self.sheets = phase_sheets(self.wb)
        self.partners = {p for ws in self.sheets.values() for p in A.partner_columns(ws)}
        self.notes: list[str] = []
        self.touched: set[tuple[str, int]] = set()

    # --- 1. Zuordnung prüfen, bevor etwas übernommen wird ---
    def assign(self, files: list[Path]) -> dict[str, openpyxl.Workbook]:
        found, errors = {}, []
        for f in files:
            if f.name.startswith("~$"):          # Sperrdatei einer gerade geöffneten Mappe
                self.notes.append(f"{f.name}: übersprungen, die Datei ist vermutlich noch in Excel geöffnet")
                continue
            wb = load(f)
            if wb is None:
                errors.append(f"{f}: nicht als Excel-Datei lesbar")
                continue
            if "Start" not in wb.sheetnames:
                errors.append(f"{f}: keine Abnahme-Kopie (Blatt „Start“ fehlt)")
                continue
            raw = start_field(wb, A.FELD_STELLE)
            partner = next((p for p in self.partners if p.casefold() == raw.casefold()), None)
            if not partner:
                errors.append(f"{f}: Stelle „{raw}“ ist unbekannt (Blatt „Start“, Feld „Ihre Stelle“)")
            elif partner in found:
                errors.append(f"{f}: zweite Datei von {partner}; bitte nur die gültige Fassung einlesen")
            elif set(phase_sheets(wb)) != set(self.sheets):
                differ = set(phase_sheets(wb)) ^ set(self.sheets)
                errors.append(f"{f}: andere Phasen als in der Gesamtdatei ({'; '.join(sorted(differ))}); "
                              "bitte mit --master die Gesamtdatei angeben, die mit den Kopien erzeugt wurde")
            else:
                found[partner] = wb
                if start_field(wb, A.FELD_STAND) != start_field(self.wb, A.FELD_STAND):
                    self.notes.append(f"{partner}: Die Kopie hat einen anderen Katalogstand als die Gesamtdatei")
        for ws in self.sheets.values():
            cols = A.columns(ws)
            for r in rows(ws).values():
                new = text(ws.cell(r, 1).value).startswith("neu")
                if any(text(ws.cell(r, cols[h]).value) for h in (*A.partner_columns(ws), A.ANTWORT, *(A.NEU_SPALTEN if new else ()))):
                    errors.append(f"Die Gesamtdatei enthält schon Rückmeldungen ({ws.title}); bitte die leere Fassung verwenden")
                    break
        if errors:
            sys.exit("ABBRUCH, nichts übernommen:\n" + "\n".join(errors))
        return found

    # --- 2. Übernehmen ---
    def take(self, partner: str, copy) -> None:
        count = dict.fromkeys(("Stimmen", "Antworten", "Vorschläge"), 0)
        for ws in copy:
            if ws.title not in self.wb.sheetnames and not A.is_phase_sheet(ws):
                self.notes.append(f"{partner}: zusätzliches Blatt „{ws.title}“, NICHT übernommen, bitte ansehen")
            for c in (c for line in ws.iter_rows() for c in line if c.comment):
                where = text(ws.cell(c.row, 1).value) if A.is_phase_sheet(ws) else ""
                self.notes.append(f"{partner} {ws.title} {where or c.coordinate}: Excel-Kommentar, NICHT übernommen: {text(c.comment.text)}")
        for phase, ws in phase_sheets(copy).items():
            target, title = self.sheets[phase], self.sheets[phase].title
            self._misplaced(partner, ws)
            if partner not in A.partner_columns(target):
                continue
            cols, target_cols, target_rows = A.columns(ws), A.columns(target), rows(target)
            missing = {partner, *A.FIXED, A.ANTWORT} - set(cols)
            if missing:
                self.notes.append(f"{partner} {title}: Spalte {', '.join(sorted(missing))} fehlt, Blatt NICHT übernommen")
                continue
            for number, r in rows(ws).items():
                raw = ws.cell(r, cols[A.ANTWORT]).value
                vote, answer = " ".join(text(ws.cell(r, cols[partner]).value).split()), text(raw)
                proposal = [ws.cell(r, cols[h]).value for h in A.NEU_SPALTEN] if number.startswith("neu") else []
                if not (vote or answer or any(map(text, proposal))):
                    continue
                if ws.row_dimensions[r].hidden and A.is_element(number) and not self._responsible(partner, target, number):
                    self.notes.append(f"{partner} {number}: Eintrag in einer Zeile, die für diese Stelle ausgeblendet war, "
                                      f"NICHT übernommen: {'; '.join(x for x in (vote, answer) if x)}")
                    continue
                if isinstance(raw, (datetime.date, datetime.time)):
                    self.notes.append(f"{partner} {number}: Excel hat die Antwort in ein Datum umgewandelt ({answer}), bitte nachfragen")
                if proposal:
                    count["Vorschläge"] += self._proposal(partner, title, number, proposal, answer)
                    continue
                z = target_rows.get(number)
                if z is None:
                    self.notes.append(f"{partner} {title} {number}: Zeile fehlt in der Gesamtdatei, NICHT übernommen")
                    continue
                if content(ws, r) != content(target, z):
                    self.notes.append(f"{partner} {number}: Text oder Frage weicht von der Gesamtdatei ab, NICHT übernommen")
                    continue
                if vote:
                    allowed = A.VOTES if A.is_element(number) else A.YES_NO
                    vote = next((v for v in allowed if v.casefold() == vote.casefold()), vote)
                    A.put_text(target.cell(z, target_cols[partner]), vote)
                    count["Stimmen"] += 1
                    if vote not in allowed:
                        self.notes.append(f"{partner} {number}: unbekannte Eingabe „{vote}“, bitte klären")
                    if vote in ("Ändern", "Nicht nötig") and not answer:
                        self.notes.append(f"{partner} {number}: „{vote}“ ohne Begründung, bitte nachfragen")
                if answer:
                    cell = target.cell(z, target_cols[A.ANTWORT])
                    cell.value = (f"{cell.value}\n" if cell.value else "") + f"{partner}: {answer}"
                    cell.alignment = Alignment(wrap_text=True, vertical="top")
                    count["Antworten"] += 1
                    self.touched.add((title, z))
        minutes = start_field(copy, A.FELD_MINUTEN)
        self._minutes(partner, minutes)
        print(f"{partner}: " + ", ".join(f"{v} {k}" for k, v in count.items())
              + (f", {minutes} Minuten" if minutes else ", Minuten nicht angegeben"))
        if not sum(count.values()):
            self.notes.append(f"{partner}: Die Datei enthält keine Rückmeldung")

    @staticmethod
    def _responsible(partner: str, ws, number: str) -> bool:
        """Zuständige Stellen sind in der Gesamtdatei kräftig blau; ihre Zeilen dürfen sie selbst ausblenden."""
        r = rows(ws).get(number)
        return bool(r) and str(ws.cell(r, A.columns(ws)[partner]).fill.fgColor.rgb).endswith(A.STRONG)

    def _misplaced(self, partner: str, ws) -> None:
        """Meldet Einträge an Stellen, die das Zusammenführen nicht liest."""
        cols = A.columns(ws)
        foreign = [h for h in (*A.partner_columns(ws), A.ERGEBNIS, A.AUFLAGE, A.WER) if h != partner and h in cols]
        for line in ws.iter_rows(min_row=A.HEAD + 1):
            number, r = text(line[0].value), line[0].row
            if not number:
                lost = [text(c.value) for c in line if text(c.value)]
            else:
                lost = [f"{h}: {text(ws.cell(r, cols[h]).value)}" for h in foreign if text(ws.cell(r, cols[h]).value)]
            if lost:
                self.notes.append(f"{partner} {ws.title} {number or f'Zeile {r}'}: Eintrag an falscher Stelle, NICHT übernommen: {'; '.join(lost)}")

    def _proposal(self, partner: str, title: str, number: str, values: list, answer: str) -> int:
        ws = self.wb[title]
        cols = A.columns(ws)
        used = [cols[h] for h in (*A.NEU_SPALTEN, A.ANTWORT)]
        z = next((r for n, r in rows(ws).items() if n.startswith("neu") and not any(text(ws.cell(r, c).value) for c in used)), None)
        if z is None:
            self.notes.append(f"{partner} {title} {number}: kein Platz mehr, NICHT übernommen: {[text(v) for v in values]} {answer}")
            return 0
        for h, v in zip(A.NEU_SPALTEN, values):
            A.put_text(ws.cell(z, cols[h]), v)
        if not text(values[0]):
            ws.cell(z, cols[A.ELEMENT]).value = "(ohne Bezeichnung)"
        ws.cell(z, cols[A.ANTWORT]).value = f"{partner}: {answer or 'Vorschlag'}"
        self.touched.add((title, z))
        return 1

    def _workload_rows(self) -> tuple[int, dict[str, int]]:
        """Tabelle „Aufwand je Stelle“: Kopfzeile und Zeile je Stelle, die in dieser Mappe etwas zu prüfen hat."""
        ws = self.wb["Übersicht"]
        head = next(r[0].row for r in ws.iter_rows(max_col=1) if r[0].value == "Stelle")
        return head, {r[0].value: r[0].row for r in ws.iter_rows(min_row=head + 1, max_col=1) if r[0].value}

    def silent(self, copies) -> list[str]:
        return [p for p in self._workload_rows()[1] if p not in copies]

    def _minutes(self, partner: str, value: str) -> None:
        ws, (head, found) = self.wb["Übersicht"], self._workload_rows()
        col, row = next(c.column for c in ws[head] if c.value == A.MINUTEN_GEMELDET), found.get(partner)
        if value and row:
            ws.cell(row, col).value = float(value.replace(",", ".")) if re.fullmatch(r"\d+([.,]\d+)?", value) else value

    def fit_rows(self) -> None:
        """Zeilenhöhe an die übernommenen Texte anpassen."""
        for title, r in self.touched:
            ws = self.wb[title]
            cols = A.columns(ws)
            width = lambda c: (ws.column_dimensions[get_column_letter(c)].width or 10) - 1
            lines = max(A.line_count(ws.cell(r, cols[h]).value, width(cols[h])) for h in (*A.FIXED, A.ANTWORT))
            ws.row_dimensions[r].height = min(A.MAX_HEIGHT, max(ws.row_dimensions[r].height or 0, 13 * lines + 8))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("copies", nargs="+", type=Path, help="ausgefüllte Kopien der Stellen")
    ap.add_argument("--master", type=Path, default=A.WORKBOOK, help="leere Gesamtdatei")
    ap.add_argument("--out", type=Path, required=True, help="neue Datei für das Ergebnis")
    args = ap.parse_args()
    if args.out.exists():
        sys.exit(f"ABBRUCH: {args.out} gibt es schon. Bitte einen neuen Namen angeben.")

    merger = Merger(args.master)
    copies = merger.assign(args.copies)
    for partner, copy in copies.items():
        merger.take(partner, copy)
    merger.fit_rows()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    merger.wb.save(args.out)
    silent = merger.silent(copies)
    if silent:
        print("\nOhne Rückmeldung: " + ", ".join(silent))
    print("\nBitte ansehen:\n" + "\n".join(merger.notes) if merger.notes else "\nkeine Auffälligkeiten")
    print(f"\nGeschrieben: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
