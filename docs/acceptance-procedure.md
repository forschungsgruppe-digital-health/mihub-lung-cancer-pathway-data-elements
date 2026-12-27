# Fachliche Abnahme der Datenelemente

> **Vorschlag, noch nicht bestätigt** (Stand 2026-12-25). Offen sind die Zuordnung der Stellen, die Wirkung auf den Status und die Fristen.
> Entschieden wird das von der Projektleitung. Bis dahin ändert dieses Dokument keine Regel aus [`CONTRIBUTING.md`](../CONTRIBUTING.md)
> oder [`methodology.md`](methodology.md) §7.

Alle Datenelemente des Katalogs sind KI-gestützte Entwürfe (`AuthorDraft`) und noch nicht fachlich abgenommen. Dieses Verfahren holt die
fachliche Zustimmung mit einer Excel-Mappe ein: ein Blatt je Phase, eine Zeile je Datenelement, eine Spalte je Stelle. Die Fachseite braucht
weder GitHub noch YAML.

## 1 Ablauf

| Schritt | Wer | Was |
| --- | --- | --- |
| 1 Vorbereiten | Koordination | Prüfskripte laufen lassen, Stand festhalten, Gesamtdatei und Kopien erzeugen (Abschnitt 6) |
| 2 Prüfen | jede Stelle allein | Eigene Kopie in zwei Wochen ausfüllen; einmal wird erinnert |
| 3 Zusammenführen | Koordination | Kopien mit dem Skript in die Gesamtdatei übernehmen, Hinweise unter „Bitte ansehen“ klären |
| 4 Kurztermin je Phase | zuständige Stellen, Koordination | Nur strittige Zeilen besprechen |
| 5 Ergebnis eintragen | Koordination | Je Zeile „abgenommen“, „mit Auflage“ oder „nicht abgenommen“ |
| 6 In den Katalog übernehmen | Medizininformatik | Auflagen und Status je Element einzeln per Pull Request gegen `dev`, mit Eintrag im [Audit-Log](audit-log.md) |

**Probelauf:** Vorgeschlagen ist die Phase „Konventioneller Einstieg“, die kleinste mit 12 Elementen. Danach Zeitbedarf und Fragen anpassen.

## 2 Woran geprüft wird

Je Datenelement fünf Fragen:

1. **Nötig?** Wird die Angabe in dieser Phase für Entscheidung, Übergabe oder Auswertung gebraucht?
2. **Verständlich?** Ist die Bedeutung ohne Rückfrage klar?
3. **Fachlich richtig?** Passt sie zu Leitlinie und Praxis?
4. **Passende Werte?** Sind die Antwortmöglichkeiten vollständig? Stimmen Einheit und Häufigkeit?
5. **Erfassbar?** Mit vertretbarem Aufwand, zum genannten Zeitpunkt und durch die genannte Rolle?

Antworten je Element: `OK`, `OK, Hinweis`, `Ändern`, `Nicht nötig`, `Nicht mein Gebiet`. Bei 130 Elementen steht außerdem eine gelb hinterlegte Frage zu
einem offenen Punkt, die in einem Satz beantwortet wird; die Blätter Diagnostik und Therapie enthalten noch keine solchen Fragen. Am Ende jedes Blatts folgen zwei Fragen zur ganzen Phase (vollständig und schlank, stimmig) mit
`ja`, `nein` oder `teilweise`.

Form, Codes, Fundstellen und Lizenzen prüft die Medizininformatik vorab; die Fachseite muss sie nicht ansehen. Offene Datenschutzfragen (74 Elemente, in der
Gesamtdatei gekennzeichnet) klärt das Projekt gesondert.

## 3 Regeln

- **Zwei Stimmen.** Abgenommen ist ein Element, wenn beide zuständigen Stellen ausdrücklich OK sagen, niemand widerspricht und ihre Antworten
  zusammenpassen. Andere Stellen können freiwillig mitprüfen; ihr Einwand zählt, ihre Zustimmung ersetzt keine zuständige Stelle.
- **Menschen entscheiden.** Der automatische Stand in der Mappe ist eine Zählhilfe. Das Ergebnis trägt ein Mensch ein, keine KI und kein Skript.
- **Schweigen zählt nicht.** Ein leeres Feld heißt „nicht geprüft“. Nach einer Erinnerung fragt die Koordination eine andere Stelle; diese wird dann
  zuständig (Abschnitt 6, „Springt eine Stelle ein“).
- **Niemand wird überstimmt.** Bleibt ein begründeter Einwand nach dem Kurztermin, bleibt das Element Entwurf.
- **Fester Stand.** Die Abnahme gilt für die Fassung, die in der Mappe genannt ist. Wird eine Auflage genau wie notiert umgesetzt, gilt sie weiter, und
  beide Stellen erhalten die Zeile zur Kenntnis. Jede weitere Änderung, nach der die fünf Fragen fragen, braucht eine neue Abstimmung.
- **Neue Elemente** gehen zuerst durch die Dublettenprüfung und kommen in die nächste Runde.

## 4 Stellen und Wirkung auf den Status (Vorschlag)

| Kürzel | Stelle | Sicht |
| --- | --- | --- |
| AMED | TU Dresden, Abteilung Allgemeinmedizin / Forschungspraxennetz | Hausarztpraxis |
| PRAXIS | eine Hausarztpraxis aus dem Forschungspraxennetz, noch zu benennen | Hausarztpraxis |
| SKC-CIM | Klinikum Chemnitz, Klinik für Innere Medizin IV | Innere Medizin (Schwerpunkt zu bestätigen) |
| SKC-RAD | Klinikum Chemnitz, Institut für Radiologie und Neuroradiologie | Radiologie |
| MUL-CT | Medizinische Universität Lausitz – Carl Thiem, Cottbus | Onkologie, Pneumologie |
| NCT | NCT/UCC Dresden | Onkologie |
| PALL | noch zu benennen, möglichst extern | Palliativmedizin |
| FGDH | TU Dresden, Forschungsgruppe Digital Health | Koordination, ohne fachliche Stimme |

Die Zuordnung stützt sich auf die Beteiligtenlisten im Pfad-Repository, die dort selbst Platzhalter sind. Welche zwei Stellen für welches Thema zuständig
sind, steht in [`templates/acceptance/config.yaml`](../templates/acceptance/config.yaml) und im Blatt „Stellen“. Personen werden nur intern benannt,
nicht in der Mappe und nicht im Repository.

| Ergebnis | `publication_status` |
| --- | --- |
| abgenommen | `ApprovedForTesting` |
| mit Auflage | `CommitteeDraft`, bis die Auflage umgesetzt ist |
| nicht abgenommen | bleibt `AuthorDraft`, mit Vermerk „überarbeiten“ oder „entfällt“ |

`ApprovedForTesting` ist die Erstfreigabe: Das Element erhält Version 1.0.0 und eine neue ID mit `v1.0`
([`howto-add-element.md`](howto-add-element.md) §C). Ohne Auflage wird `CommitteeDraft` dabei übersprungen, anders als in der Statusfolge in
[`CONTRIBUTING.md`](../CONTRIBUTING.md). Für den Einsatz in der Versorgung reicht die Abnahme nicht; `ApprovedForProductionUse` setzt eine Erprobung voraus.

**Aufwand, geschätzt:** 3 Minuten je Element mit offener Frage, 1,5 Minuten ohne. Das ergibt je Stelle etwa 1 bis 7 Stunden. Es sind Annahmen, keine
Messwerte; der Probelauf soll sie prüfen.

## 5 Warum dieses Verfahren

| Methode | Entscheidung | Grund |
| --- | --- | --- |
| Zwei unabhängige Prüfungen, danach nur Strittiges besprechen | **gewählt** | Verringert Gruppendruck; kurze Termine reichen ([Hanea et al. 2021](https://doi.org/10.1111/risa.13718)). Ähnlich entstand der [GECCO-Datensatz](https://pmc.ncbi.nlm.nih.gov/articles/PMC7751265/): Tabelle an Fachleute, danach Redaktion |
| Stille Zustimmung nach Fristablauf | nicht gewählt | Im Pfad-Projekt genügte eine Einspruchsfrist, weil die Modelle vorher gemeinsam gesichtet wurden ([Checkliste v0.4.0, § 3a](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.7.0-rc.3/docs/governance/abnahme-checkliste-bpmn-patientenpfad.md)). Bei KI-Entwürfen ist die Gefahr größer, Fehler zu übersehen ([Biro et al. 2025](https://doi.org/10.1038/s41746-025-01586-2), übertragen) |
| Delphi in mehreren Runden | nicht gewählt | Klärt, was wichtig ist, nicht ob eine Definition stimmt; für wenige Stellen zu aufwendig |
| Punktwerte (CVI, RAND/UCLA) | nicht gewählt | Bei zwei bis fünf Personen müssten ohnehin alle zustimmen |
| Stichprobe | nicht gewählt | Bei einer Fehlergrenze von 5 % wären in einer Phase mit 34 Elementen 28 zu prüfen |
| Förmliche öffentliche Kommentierung | später | Sinnvoll, wenn der Katalog über das Projekt hinaus genutzt werden soll ([MII-KDS-Governance 4.0](https://www.medizininformatik-initiative.de/sites/default/files/2026-07/KDS-Governance-v4.pdf)) |

Die Fragen und Regeln sind eine eigene Ableitung, kein geprüftes Messinstrument. Keine der gelesenen Quellen beschreibt genau diesen Fall. Herkunft je
Kriterium und je Regel sowie die Adressen der Quellen (geprüft am 2026-12-25) stehen im Blatt „Kriterien“ der Mappe.

## 6 Mappe erzeugen und auswerten

```bash
# Vorlage mit allen Phasen neu erzeugen -> templates/datenelement-abnahme.xlsx
python scripts/build-acceptance-workbook.py

# Runde starten: Gesamtdatei und je Stelle eine Kopie, die nur deren Zeilen zeigt
python scripts/build-acceptance-workbook.py --out derived/abnahme/gesamt.xlsx --copies --due 15.01.2027

# Probelauf mit einer Phase, in einem eigenen Ordner
python scripts/build-acceptance-workbook.py --phase initialentry --out derived/abnahme/probelauf/gesamt.xlsx --copies --due 15.01.2027

# Alle Rückmeldungen einer Runde in einem Lauf zusammenführen
python scripts/merge-acceptance-workbooks.py derived/abnahme/rueckmeldungen/*.xlsx \
  --master derived/abnahme/gesamt.xlsx --out derived/abnahme/ergebnis.xlsx
```

`derived/` ist von Git ausgenommen: Kopien und Rückmeldungen gehören nicht ins Repository. Je Runde einen eigenen Ordner nehmen und mit `--master` die
Gesamtdatei angeben, die zusammen mit den Kopien erzeugt wurde. Passen die Phasen nicht zusammen, bricht das Skript ab. Weicht der Text einer Zeile ab (Definition,
Werte, Zeitpunkt, Rolle oder Frage), übernimmt es die Zeile nicht und meldet sie.

**Springt eine Stelle ein:** Beim betroffenen Thema in `config.yaml` unter `pruefen` die neue Stelle eintragen und Gesamtdatei und Kopien in einen neuen Ordner
erzeugen. Danach die schon ausgefüllten Kopien und die neue zusammen einlesen, mit der neuen Gesamtdatei als `--master`.

**Freiwillige Rückmeldungen** von Stellen, die keine Kopie erhalten oder dort andere Zeilen sehen, trägt die Koordination nach dem Zusammenführen von Hand in die
Ergebnisdatei ein.

**Was die Mappe je Element zeigt:** deutsche Bezeichnung, Definition aus dem Katalog, einzutragende Werte, Zeitpunkt und Rolle, Schritt im Pfadmodell und
offene Frage. Auswahlwerte aus fremden Terminologien stehen aus Lizenzgründen teils auf Englisch.

**Schritt im Pfadmodell:** Die Angabe kommt aus `care_process.pathway_refs`. Hinterlegt ist sie bei 306 von 320 Elementen. Bei den übrigen 14 wurde kein
passender Schritt gefunden ([Audit-Log](audit-log.md) §39 und §41); dort steht „kein Schritt hinterlegt“. Kommt ein Schritt nicht aus dem Modell der eigenen Phase,
steht der Name des Modells in Klammern dahinter. Die Zuordnung ist KI-gestützt und noch nicht klinisch geprüft.

**Pflege:** Stellen, Themen, Namen der Pfadmodelle und Texte stehen in [`config.yaml`](../templates/acceptance/config.yaml), die Fragen je Element in
[`questions.yaml`](../templates/acceptance/questions.yaml). Das Skript warnt, wenn eine Frage auf einen geschlossenen Punkt verweist oder ein Element umbenannt
wurde. Vorhandene Dateien überschreibt es nicht, nur die Vorlage selbst. Nach Änderungen an Elementen die Vorlage neu erzeugen.

## 7 Offen

- Zuordnung der Stellen bestätigen, PRAXIS und PALL benennen.
- Stellen für Thoraxchirurgie, Strahlentherapie und Pathologie benennen ([Audit-Log](audit-log.md) §41.6).
- Fragen für die Blätter Diagnostik und Therapie auswählen.
- Fristen bestätigen (zwei Wochen, eine Erinnerung).
- Wirkung auf den Status bestätigen, auch den Sprung auf Version 1.0.0 mit neuer ID.
  `CommitteeDraft` ist bisher uneinheitlich beschrieben: „in Konsultation“ im [Glossar](../GLOSSARY.md), „nach interner
  Konsultation“ in [`methodology.md`](methodology.md) §7.
- Probelauf durchführen; die Mappe ist mit LibreOffice geprüft, nicht mit Microsoft Excel.
- Zuordnung der Pfadschritte klinisch prüfen, vor allem die 19 groben ([Audit-Log](audit-log.md) §39).

Verfahren, Fragen und Skripte sind KI-gestützt entstanden (Claude Opus 5.6, 2026-12-25) und von Menschen noch nicht fachlich geprüft.
