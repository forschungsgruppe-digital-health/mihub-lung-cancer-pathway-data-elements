# Bezug zum BPMN-Patientenpfad (Paket 4) — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „nochmals im Pfad-Repo prüfen bzw. Kategorien zur Zuordnung hinterfragen“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

**Befund.** Kein Datenelement des Bestands verweist auf einen Schritt im BPMN-Pfad. README und CITATION.cff versprechen mehr (README: Daten „an den Aktivitäten und Übergängen des Pfads“). Nur zwei der vier Phasen haben ein eigenes BPMN-Modell (`followup` ↔ `aftercare`, `palliative` ↔ `palliative-care`); 58 von 112 Elementen haben kein eigenes Phasenmodell. BPMN-IDs überleben den Neuaufbau eines Modells nicht (Nachsorge: 1 von 32 blieb erhalten), und eine Ummodellierung aller Modelle ist angekündigt (Pfad-Repo Issue #49).

**Vorschlag in sieben Schritten.** Jeder Schritt braucht die Freigabe der Maintainer:in. Die letzte Spalte sagt, ob zusätzlich je Datenelement zuzustimmen ist.

| # | Was | Wo | Aufwand | Je Element |
|--:|---|---|:-:|:-:|
| 1 | Wortlaut berichtigen: Der Bezug besteht bisher nur auf Ebene der Phase (Texte in 8.1 und 8.2). | `README.md`, `CITATION.cff` | S | nein |
| 2 | Tabelle Phase ↔ BPMN-Modell aufnehmen, mit Lücken und Begriffsklärung „Surveillance“. Nur eine Phasentabelle, abgestimmt mit Paket 9. | `README.md`, `GLOSSARY.md`, Phasenliste in `scripts/build-catalog.py` (erzeugt `docs/phases-overview.md`) | S | nein |
| 3 | Issue im Pfad-Repo anlegen (durch die Maintainer:in): gleicher Wortlaut dort, falsche Annahme zu `care_process.trigger`, Bitte um Erhalt der IDs (8.3). | Pfad-Repo | S | nein |
| 4 | Form der Zuordnung festlegen: eigene Zuordnungsdatei (Option C), Ziele und drei Beziehungsarten (Abschnitt 6). Regel „einzige Quelle“ ergänzen. | `AGENTS.md` | S | nein |
| 5 | Zuordnungsdatei, Prüfskript und Generator für die Querverweis-Seite bauen (Skizze in Abschnitt 7). | neu: `mappings/pathway-links.yaml`, Prüfskript, Generator, `docs/pathway-crossref.md` | M | nein |
| 6 | Pilot Nachsorge: die 34 `followup`-Elemente zuordnen, Start mit Anhang B, bezogen auf Tag `v0.6.3-rc.1`. | `mappings/pathway-links.yaml` | M | ja |
| 7 | Screening-Entwürfe (Katalog-PR #16) vor dem Merge in dieselbe Form bringen und an einen Tag binden. | Branch `feat/screening-episode-preparation` | M | ja |

Aufwand: S = wenige Stunden, M = 1 bis 2 Tage, L = mehr. Alles Schätzungen der KI-Agenten; für die Schritte 3, 4 und 7 nennt die Recherche keine Zahl. Später mit AP3: Palliativ nach Überarbeitung des Entwurfsmodells, Verweis aus dem BPMN auf Katalog-IDs (Option D, L).

**Erster Schritt diese Woche:** Entscheidung 1 treffen und die Schritte 1 und 2 freigeben (zusammen 1 bis 2 Stunden, mit Audit-Eintrag und Glossar). Vorher die Tabellenzeile zu `surveillance` fachlich bestätigen lassen.

**Bereits umgesetzt (2026-11-28, nicht eingecheckt, im Repo geprüft):** Die Anleitung nennt in Abschnitt C `uuid` und `name` als stabile Schlüssel, und die flache CSV führt die `uuid`. Darauf baut die Zuordnungsdatei auf. Vom Vorschlag selbst ist nichts umgesetzt: `README.md` und `CITATION.cff` haben an den genannten Stellen den alten Wortlaut, `mappings/` und `docs/pathway-crossref.md` gibt es nicht.

**Nicht bekannt oder nicht bestätigt**

- Alle Zuordnungen (Abschnitte 2.3 und 5, Anhang B) sind Einschätzungen von KI-Agenten, nicht klinisch geprüft. Die Anteile „8 von 14“ und „22 von 34“ hängen daran.
- Ob `surveillance` fachlich zum Behandlungsabschnitt gehört und wie `primarycare` gegen `initial-entry` abzugrenzen ist.
- Ob der Katalog BPMN-Bezeichnungen (CC BY-SA 4.0) übernehmen darf. Das betrifft auch Anhang A dieses Dokuments (Paket 7).
- Arbeitszeit einer Person für die Zuordnung (geschätzt, nicht gemessen). Einen Termin für die Ummodellierung nennt die Recherche nicht.
- ISO 13940:2026: Ausgabe bestätigt; nicht bestätigt sind „zweite Ausgabe“ und „ersetzt 2015“. FHIR R6 `PlanDefinition` ist nicht geprüft.

**Entscheidungen der Maintainer:in** (ausführlich in Abschnitt 9)

| Frage | Optionen | Empfehlung |
|---|---|---|
| 1 Wortlaut und Phasentabelle jetzt ändern? | a) jetzt · b) zusammen mit Paket 9 · c) nicht | b), wenn Paket 9 zeitnah kommt, sonst a) |
| 2 Wo liegt die Zuordnung auf Schritt-Ebene? | a) Feld im Element-YAML · b) eigene Zuordnungsdatei · c) nur im BPMN · d) vorerst nicht | b) |
| 3 Wann beginnen? | a) Pilot Nachsorge jetzt, auf `v0.6.3-rc.1` · b) nach der Ummodellierung · c) nicht | a), nach Absprache mit AP3; Palliativ nach b) |
| 4 Welche Ziele und Beziehungen? | a) nur Aufgaben · b) Aufgabe, Gateway, Datenobjekt/-speicher, Ereignis · c) zusätzlich Rollen | b) |
| 5 Umgang mit `primarycare` und `surveillance`? | a) Werte lassen, Abweichung erklären · b) umbenennen (bricht IDs) · c) Merkmal „Setting“ einführen | a) |
| 6 BPMN-Bezeichnungen (CC BY-SA 4.0) übernehmen? | a) nur IDs, Namen nur in der generierten Seite · b) Namen auch in der Datei · c) erst rechtlich klären | a), Frage an Paket 7 |
| 7 Issue im Pfad-Repo anlegen? | a) ja · b) nein | a) |
| 8 Erste Sichtung `followup` (Anhang B) als Start nutzen? | a) ja, als Entwurf · b) nein, von Grund auf | a) |
| 9 BPMN-Verweise der Screening-Entwürfe (PR #16)? | a) Freitext belassen · b) vor dem Merge überführen, an Tag binden · c) entfernen | b) |

## Fragen an AP3 und die klinischen Partner (zum Ausfüllen)

Die Fragen 1 bis 3 sind vor dem Piloten zu klären (Abschnitt 7, Empfehlung Punkt 4). Die Fragen 4 und 5 stammen aus den offenen Risiken der Gegenprüfung. Frage 6 gehört zu Entscheidung 3.

| # | Frage | Antwort |
|--:|---|---|
| 1 | Können die IDs der BPMN-Elemente bei Überarbeitungen erhalten bleiben, statt Elemente neu anzulegen? | |
| 2 | Nimmt das Pfad-Repo einen Hinweis auf, dass seine IDs von außen referenziert werden? | |
| 3 | Auf welchen Tag des Pfad-Repos soll sich die Zuordnung beziehen? Vorschlag: `v0.6.3-rc.1`. | |
| 4 | Gehört die Verlaufskontrolle unter Systemtherapie (Katalog-Phase `surveillance`) fachlich zum Abschnitt Behandlung? | |
| 5 | Wie grenzen sich die hausärztlichen Elemente (`primarycare`) gegen das Modell `initial-entry` ab? | |
| 6 | Wann ist die Ummodellierung aus Issue #49 des Pfad-Repos geplant? | |

## Grundlage der Prüfung

- **Pfad-Repo:** `forschungsgruppe-digital-health/mihub-lung-cancer-pathway`, Tag `v0.6.3-rc.1` (= `main`, Commit `93c3925`, 2026-11-16). Dazu alle 18 Branches (Dateilisten, abweichende Modelle) und für den ID-Vergleich acht der zehn Tags. Abruf per flachem Klon und `gh api` am 2026-11-28. Der Inhalt wurde nur gelesen, nichts daraus ausgeführt.
- **Katalog:** `mihub-lung-cancer-pathway-data-elements`, Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu nicht eingecheckte Änderungen anderer Pakete in der Arbeitskopie (Stand 2026-11-28).
- **Ergänzt durch die Gegenprüfung:** Katalog-Branch `feat/screening-episode-preparation` (Pull Request #16, Commit `aa73e6b` vom 2026-10-15, nicht gemergt) mit 53 Entwürfen für eine Phase `screening`; dazu Issue #20 und Pull Request #77 des Pfad-Repos.
- **Zeilenangaben:** Zum Katalog gelten sie für `fda8c99`. Wo die Arbeitskopie vom 2026-11-28 abweicht, steht das dabei. Zeilenangaben zum Pfad-Repo gelten für den Tag `v0.6.3-rc.1`.
- **Zahlen:** Alle Zählungen stammen aus Skripten der Agenten (XML-Auswertung der `.bpmn`-Dateien, YAML-Auswertung der 112 Elemente). Die Skripte sind nicht archiviert. Die Zahlen lassen sich aus den genannten Ständen nachrechnen.
- **Gegenprüfung:** Am 2026-11-28 hat ein zweiter KI-Agent die Zahlen mit eigenen Skripten nachgerechnet und die externen Quellen erneut abgerufen. Was er geändert hat, steht im Abschnitt „Änderungen der Gegenprüfung“. Das ersetzt keine Prüfung durch eine Person.
- **Zuordnungen:** Zuordnungen von Datenelementen zu BPMN-Schritten in diesem Dokument sind Testergebnisse eines Agenten, keine klinisch geprüften Festlegungen.
- **Nichts geändert:** Für dieses Paket wurde im Katalog-Repo nichts angelegt, geändert oder gelöscht. Inhaltliche Änderungen brauchen die Zustimmung der Maintainer:in, datenelementweise (AGENTS.md Regel 1).

## 1 Befunde im Überblick

1. **Der Befund stimmt.** Kein Element verweist auf ein BPMN-Element. In den 112 YAMLs kommt weder „bpmn“ noch eine BPMN-ID vor. Der Prozessbezug steht nur als Freitext in `care_process.trigger` (105 verschiedene Texte bei 112 Elementen). Außerhalb des Bestands gibt es schon Verweise: Die 53 Entwürfe für eine Phase `screening` (Katalog-PR #16, nicht gemergt) nennen BPMN-IDs im Freitext (Abschnitt 3.1).
2. **Nur zwei der vier Katalog-Phasen haben ein eigenes BPMN-Modell.** `followup` ↔ `lung-cancer-aftercare-pathway`, `palliative` ↔ `lung-cancer-palliative-care-pathway` (Entwurf). Für `surveillance` gibt es auf keinem Branch ein Modell. Für `primarycare` gibt es kein Modell gleichen Zuschnitts; den hausärztlichen Weg vor der Diagnose beschreibt das Modell `initial-entry` (Abschnitt 2.3). Ohne eigenes Phasenmodell sind damit 58 von 112 Elementen (52 %).
3. **Umgekehrt haben acht der zehn BPMN-Modelle keine eigene Phase im Katalog** (übergreifend, Einstieg, Früherkennung, Diagnostik, Patientengespräch, Tumorboard, molekulares Tumorboard, Behandlung). Einzelne `primarycare`-Elemente betreffen diese Abschnitte trotzdem (Punkt 4).
4. **`primarycare` ist kein Pfadabschnitt, sondern ein Versorgungssetting.** Viele seiner 38 Elemente entstehen in anderen Abschnitten (z. B. `tnmStage` in der Diagnostik, `tumorBoardDecision` im Tumorboard). Im BPMN entspricht das am ehesten einer Rolle (Lane/Pool), nicht einem Modell.
5. **Das Wort „Surveillance“ meint in beiden Repos Verschiedenes.** Im Katalog: Verlaufskontrolle unter Systemtherapie. Im übergreifenden BPMN-Modell: Teil der Nachsorge nach Therapieende (Aufgabe „Nachsorge, Follow-up [LC SoS 10.3.2], Surveillance“).
6. **Eine Zuordnung nur zu Aufgaben (Tasks) reicht nicht.** Im Test mit 14 Elementen waren 8 eindeutig zuordenbar. Bei 3 davon ist das passende Ziel keine Aufgabe, sondern ein Datenobjekt (2) oder ein Gateway (1).
7. **BPMN-IDs sind vom Editor erzeugt und überleben eine Ummodellierung nicht.** Kleine Überarbeitungen erhalten sie (Früherkennung: 69 von 71 IDs über fünf Monate). Beim Neuaufbau des Nachsorge-Modells (v0.3.0 → v0.4.0) blieb 1 von 32 IDs erhalten. Eine weitere Ummodellierung aller Modelle ist angekündigt (Pfad-Repo Issue #49). Ein Beispiel aus dem Katalog-Projekt selbst: Von 38 BPMN-IDs, die die Screening-Entwürfe am 2026-10-15 zitierten, fehlt einen Monat später eine; acht tragen einen anderen Namen (Abschnitt 2.5).
8. **Empfehlung:** Sofort den Wortlaut in README und CITATION.cff korrigieren und eine Tabelle Phase ↔ BPMN-Modell aufnehmen (Option A, Aufwand S). Die Zuordnung auf Schritt-Ebene danach als eigene Zuordnungsdatei mit generierter Querverweis-Seite pilotieren (Option C), zuerst für das Nachsorge-Modell. Ein Feld im Element-YAML (Option B) wird als Quelle nicht empfohlen. Vorher ist zu klären, wie die Screening-Entwürfe (PR #16) ihre BPMN-Verweise führen sollen (Abschnitt 9, Frage 9).

## 2 Bestand im Pfad-Repo

### 2.1 Repo, Versionen, DOI

| Merkmal | Befund |
|---|---|
| Standard-Branch | `main` (geschützt). `dev` enthält dieselben zehn Modelldateien wie `main` (gleiche Blob-Hashes). |
| Branches | 18. Modelle liegen auf `main`/`dev` unter `models/`, auf älteren Branches im Wurzelverzeichnis mit altem Namensschema (`lung-cancer_<phase>-subpathway.bpmn` bzw. `.xml`). |
| Tags / Releases | 10 Tags, `v0.2.0-rc.1` bis `v0.6.3-rc.1` (2026-06-26 bis 2026-11-16). Alle GitHub-Releases sind Vorabversionen. Eine Version 1.0.0 gibt es nicht; sie ist der ersten bestandenen Abnahme vorbehalten. |
| DOI | Concept-DOI `10.5281/zenodo.20943916`. Zenodo führt 9 Versionen. Die neueste ist `v0.6.3-rc.1` mit Versions-DOI `10.5281/zenodo.24285012` (2026-11-16, Typ Dataset). Für `v0.2.0-rc.1` gibt es keinen Zenodo-Eintrag. |
| Lizenz | Modelle und SVGs: CC BY-SA 4.0 (seit v0.5.0-rc.1). Abnahme-Instrument und Dokumentation: CC BY 4.0. |
| Dateiformate | 10 `.bpmn` und 10 `.svg` unter `models/`. Keine DMN- und keine CMMN-Datei, auf keinem Branch. |
| Abnahme | Kein Modell hat den Abnahmetest bestanden. Zu jedem Modell ist ein Konformitäts-Issue offen (#78 bis #86, #89). |
| Regel für Agenten | Modelle sind für KI-Agenten schreibgeschützt; Änderungen nur durch Modellierer:innen. |

### 2.2 Die zehn Modelle auf `main` (Tag `v0.6.3-rc.1`)

| Modell (`models/lung-cancer-…-pathway.bpmn`) | Pools | Lanes | Aufgaben | Teilprozesse | Ereignisse | Gateways | Datenobjekte | Datenspeicher | Annotationen | Daten-Assoz. ein/aus | Nachrichtenflüsse | Qualitätsindikatoren |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `aftercare` (Nachsorge) | 1 | 2 | 12 | 0 | 5 | 13 | 11 | 6 | 12 | 8 / 11 | 0 | 0 |
| `palliative-care` (Palliativversorgung, Entwurf) | 1 | 3 | 26 | 3 | 16 | 18 | 0 | 0 | 21 | 0 / 0 | 0 | 0 |
| `overarching` (übergreifend) | 1 | 1 | 11 | 5 | 18 | 18 | 10 | 0 | 13 | 9 / 5 | 0 | 11 |
| `initial-entry` (Einstieg) | 3 | 0 | 23 | 0 | 19 | 16 | 11 | 0 | 15 | 5 / 6 | 15 | 0 |
| `screening` (Früherkennung) | 3 | 2 | 28 | 0 | 17 | 15 | 7 | 2 | 21 | 4 / 9 | 9 | 0 |
| `diagnostic` (Diagnostik/Staging) | 3 | 0 | 9 | 1 | 2 | 2 | 1 | 0 | 3 | 0 / 1 | 0 | 3 |
| `patient-consultation` (Patientengespräch) | 3 | 0 | 6 | 0 | 2 | 2 | 0 | 0 | 5 | 0 / 0 | 0 | 0 |
| `tumor-board` | 1 | 0 | 8 | 0 | 2 | 0 | 2 | 0 | 5 | 1 / 1 | 0 | 2 |
| `molecular-tumor-board` | 1 | 0 | 10 | 0 | 3 | 0 | 1 | 0 | 7 | 0 / 1 | 0 | 2 |
| `treatment` (Behandlung) | 1 | 0 | 5 | 0 | 2 | 2 | 1 | 0 | 3 | 5 / 0 | 0 | 16 |
| **Summe** | 18 | 8 | 138 | 9 | 86 | 86 | 44 | 8 | 105 | 32 / 34 | 24 | 34 |

Lesehilfe: „Datenobjekte“ zählt die sichtbaren Datenobjekt-Referenzen. „Ereignisse“ = Start-, Zwischen- und Endereignisse. Die vollständige Liste aller benannten Elemente mit ID steht in Anhang A.

Weitere Beobachtungen:

- **Teilprozesse:** Die fünf Teilprozesse des übergreifenden Modells sind Platzhalter ohne eigenen Ablauf. Sie verweisen über `cp:definitionCanonical` auf einen externen Modellierungs-Arbeitsbereich, nicht auf die Dateien in `models/`. Laut Modellübersicht des Pfad-Repos ist er anmeldepflichtig (nicht selbst geprüft). Nachsorge, Palliativversorgung, Früherkennung und Einstieg sind mit dem übergreifenden Modell gar nicht verknüpft. Call Activities gibt es nicht.
- **Rollen:** Die Lane des übergreifenden Modells heißt „TODO: Rollen abbilden“. Im Palliativ-Modell hat eine von drei Lanes keinen Namen. Die Pools „Hausärztliche Praxis“ und „Fachärztliche Praxis“ in `diagnostic` und `patient-consultation` sind leer (vier leere Prozesse).
- **Gateways:** 52 der 86 Gateways haben keinen Namen (alle 13 parallelen, alle 3 ereignisbasierten, 12 der 13 inklusiven, 24 der 57 exklusiven).
- **Dokumentation:** `bpmn:documentation` gibt es nur im Früherkennungs-Modell (17 Einträge, überwiegend Verweise auf die LuKrFrühErkV). Leitlinienbezüge stehen sonst in Textannotationen und in Elementnamen (z. B. „[LC SoS 1.2.3]“).
- **Erweiterungen:** `cp:` (BPMN4CP) mit Qualitätsindikatoren in fünf Modellen, `i18n:translation` in allen Modellen, Farbattribute. Die Annotations-Namensräume `mt:`, `term:`, `fhirmap:` und `synthea:` aus den Erweiterungs-Repos der Forschungsgruppe kommen in keinem Modell vor, auf keinem Branch.
- **Gruppen:** Drei Modelle gliedern sich mit BPMN-Gruppen. Nachsorge: „Terminierung Nachsorge“, „Durchführung Nachsorge“, „Verlaufsbeobachtung“, „Weiterführende Diagnostik oder Versorgung“. Übergreifend: „Screening“, „Aufnahme“, „Diagnostik“, „Behandlungsplanung“, „Behandlung“, „Entlassung“, „Nachsorge/ Follow-up/ Versorgung am Lebensende“. Gruppen sind rein grafisch; welches Element in welcher Gruppe liegt, ergibt sich nur aus den Koordinaten.

### 2.3 Modelle für die vier Katalog-Phasen

| Katalog-Phase | BPMN-Modell | Umfang des Modells | Granularität |
|---|---|---|---|
| `followup` (34 Elemente) | `lung-cancer-aftercare-pathway` | Start „Patient nach kurativer Therapie“ bis „Abschluss spezialfachärztliche Nachsorge und Übergang in ausschließlich primärärztliche Versorgung“ bzw. „Screening und Versorgung Langzeitüberlebender“ | 12 Aufgaben, 5 benannte Gateways, 11 Datenobjekte (Arztbrief, Nachsorgeplan, Medikationsplan, Überweisungen, Rezept, Laboranforderung, Termine), 6 Datenspeicher (Terminbuchungssystem 2×, ePA, KIM, eRezept, LIS). Eine Lane fasst „Hausarzt / Niedergelassene Pulmologen / Onkologen“ zusammen. |
| `palliative` (20 Elemente) | `lung-cancer-palliative-care-pathway` (Entwurf/WIP) | Start „Patient mit gesicherter Lungenkrebsdiagnose, palliativ/nicht-heilbar“ bis „Tod des Patienten“ bzw. „Hospiz, Pflegeeinrichtung, nach Hause oder Tod“ | 26 Aufgaben, 3 Teilprozesse („Palliativmedizinische Basisversorgung“, „Palliativmedizinische Beratung“, „Sterbephase“), 7 benannte Gateways, keine Datenobjekte. Das Modell enthält zwei sich überlagernde Beschreibungen: einen stationären Ablauf in einer Lane ohne Namen (15 Elemente, u. a. „Verbleibt auf Station“; vermutlich der importierte Ursprung) und eine leitlinienbasierte Fassung in den beiden benannten Lanes. „Sterbephase“ gibt es z. B. als Aufgabe (`Activity_143tnjo`) und als Teilprozess (`Activity_0tjmwl0`). |
| `surveillance` (20 Elemente) | keines | Am nächsten liegen die Aufgabe „Systemtherapie [LC SoS 6.1]“ (`Activity_1fc895b`) im Behandlungs-Modell und die Schleife um das Gateway „Ende der Therapie?“ (`Gateway_0dy45pb`) im übergreifenden Modell. Die Schleife läuft über die Aufgabe „Postoperatives/ therapeutisches/mitttherapeutisches TB/MTB“ (`Activity_0j2qg6r`) und den Ausgang „Behandlung fortführen / anpassen / ändern“ zurück zum Teilprozess „Behandlung“. Restaging, Ansprechen und Toxizität sind nirgends modelliert. | nur eine Aufgabe für die gesamte Systemtherapie |
| `primarycare` (38 Elemente) | keines mit gleichem Zuschnitt | Hausärztliche Anteile stecken in mehreren Modellen: Pool „Überweisende / Allgemeinmedizin / Pulmologie/ Niedergelassene“ in `initial-entry`, Lane „Nachsorger (Hausarzt / …)“ in `aftercare`, Lane „Primärbehandelnde (Hausarzt / Onkologe) …“ in `palliative-care`, Pool „Arbeitsmedizin / Allgemeinmedizin / Innere Medizin“ in `screening`. Der Teilpfad „allgemeine haus- und fachärztliche Routine“ aus Issue #20 ist als Ist-Modell umgesetzt: Es ist `lung-cancer-initial-entry-pathway` (Pull Request #77, gemergt 2026-09-04; ein Kommentar im Issue vom 2026-11-17 verlinkt die Datei). Das Issue ist offen, weil die Einbindung in den Gesamtpfad und der Soll-Teilpfad fehlen. `initial-entry` reicht von Symptom oder Zufallsbefund bis zur Überweisung in die Klinik. Die laufende hausärztliche Mitbetreuung nach der Diagnose ist nirgends modelliert. | `initial-entry`: 23 Aufgaben, davon 7 im hausärztlichen Pool |

Die Zuordnung `surveillance` → Behandlungsabschnitt ist eine Einordnung des Agenten und fachlich zu bestätigen.

Sichtung der Gegenprüfung für `primarycare` (ungeprüft, keine Festlegung): Mindestens sechs der 38 Elemente haben einen naheliegenden Anker in `initial-entry`.

| Element (`primarycare`) | Naheliegendes Ziel in `initial-entry`, Schreibweise „Name“ (`ID`) |
|---|---|
| `historyTakingPrimaryCare` | Aufgabe „Anamnese & körperl. Untersuchung durchführen“ (`Activity_1p2a6bi`) |
| `reasonForEncounter` | Startereignis „Anfrage von Patient:in mit Symptomen erhalten“ (`Event_06p0i5e`) |
| `laboratoryResultsReport` | Aufgabe „Basislabor veranlassen“ (`Activity_0k0i0gr`); Datenobjekt „Laborbefund“ (`DataObjectReference_0g575hh`) |
| `referralOrder` | Aufgabe „Befunde und Überweisung übermitteln“ (`Activity_1ty95ns`); Datenobjekt „Überweisung“ (`DataObjectReference_0994jjf`) |
| `diagnosticReportDocument` | Datenobjekte „Röntgenbefund“ (`DataObjectReference_01m5wx2`) und „CT Befund“ (`DataObjectReference_07c02km`) |
| `currentMedicationPlan` | Datenobjekt „Befunde (Anamnese, Labor, Radiologie, Medikationsplan)“ (`DataObjectReference_1d9xepu`) |

Die übrigen 32 Elemente wurden nicht einzeln gegen `initial-entry` geprüft. Viele beschreiben die Übergabe nach der Diagnose (z. B. `tnmStage`, `treatmentStatus`); das deckt `initial-entry` nicht ab.

### 2.4 Abweichende Modelle auf anderen Branches

| Branch (letzter Commit) | Inhalt | Bedeutung für den Katalog |
|---|---|---|
| `refinement/update-diagnostic-staging` (2026-09-10) | Stark erweitertes Diagnostik-Modell: 38 Aufgaben, 5 Lanes (Pathologie, Radiologie, Notaufnahme, Pneumologie, Thoraxchirurgie), 11 Datenobjekte, 9 Datenspeicher („KIS“ 6-mal, „Tumordokumentationssystem“ 3-mal). `main` hat 9 Aufgaben. | Künftiges Ziel für eine Phase „Diagnostik“. Noch nicht veröffentlicht. |
| `refinement/update-treatment-planning` (2026-09-28) | Neues Modell „Behandlungsplanung“ (Operabilitätsprüfung): 29 Aufgaben, 27 Gateways, 7 Datenobjekte. Nicht auf `main`. | Datenobjekte heißen hier wie einzelne Messwerte, z. B. „Präop. FEV1, Präop. TLCO“ und „VO2max“. Das ist die Granularität des Katalogs (`fev1PercentPredicted`, `dlcoPercentPredicted`). |
| `research/aftercare-architecture-archimate` (2026-03-25) | ArchiMate-Architekturmodell („Architekturmodell MiHUB“, Sicht Nachsorge) und ein Ist-Modell der Nachsorge mit Pool „Hausärztliche Praxis“. | Älterer Stand, nicht veröffentlicht. |
| `refinement/update-general-routine-care` (2026-04-07) | Kein eigenes Modell (gleicher Commit wie `refinement/update-clinical-study-participation`). | Der Branch gehört zum Thema von Issue #20. Umgesetzt wurde es später auf `main` als `initial-entry` (Abschnitt 2.3). |
| übrige Branches | Ältere Fassungen der Modelle von `main`. | keine |

Ein Modell für die Verlaufskontrolle unter Systemtherapie gibt es auf keinem Branch. Für die hausärztliche Versorgung gibt es kein Modell der laufenden Mitbetreuung; den hausärztlichen Einstieg modelliert `initial-entry` auf `main`.

### 2.5 Sind die Element-IDs stabil und sprechend?

**Sprechend: nein.** 367 der 371 Knoten (Aufgaben, Teilprozesse, Ereignisse, Gateways, Datenobjekte, Datenspeicher) tragen eine Editor-ID nach dem Muster `<Typ>_<7 Zeichen>` (z. B. `Activity_0nwl5wt`). Ausnahmen: `StartEvent_1` (in drei Dateien) und `DataObjectReference_bildbefund`. Auch das Typ-Präfix ist nicht verlässlich: Der Datenspeicher „ePA“ im Nachsorge-Modell hat die ID `DataObjectReference_0ii8njk`.

**Eindeutig nur innerhalb einer Datei.** Unter den Prozessen, Pools und Knoten kommen sechs IDs in mehreren Dateien vor: `Process_1` (7 Dateien), `StartEvent_1` (3), `Process_e2faa7c4-…`, `Activity_1azhtk5`, `Activity_1phtl9y` (Tumorboard und molekulares Tumorboard) und `Participant_10yfyq5`. Über alle Elemente mit ID gezählt (auch Sequenzflüsse, Annotationen, Kollaborationen und Diagramm-Elemente) sind es 20. Ein Verweis braucht deshalb immer Modelldatei **und** ID. Der Dateiname ist der stabilste Schlüssel: Das Namensschema ist per ADR-0004 festgelegt und wird in der CI geprüft.

**Stabil bei kleinen Änderungen, nicht bei Neuaufbau:**

| Vergleich | IDs alt | erhalten | entfernt | neu | umbenannt bei gleicher ID |
|---|--:|--:|--:|--:|--:|
| `screening` v0.2.0-rc.1 → v0.6.3-rc.1 | 71 | 69 (97 %) | 2 | 5 | 12 |
| `initial-entry` v0.4.0-rc.1 → v0.6.3-rc.1 | 65 | 65 (100 %) | 0 | 7 | 12 |
| `palliative-care` v0.3.0-rc.1 → v0.6.3-rc.1 | 67 | 67 (Datei unverändert) | 0 | 0 | 0 |
| `overarching` v0.2.0-rc.1 → v0.6.3-rc.1 | 64 | 64 (Datei unverändert) | 0 | 0 | 0 |
| `aftercare` v0.3.0-rc.1 → v0.4.0-rc.1 (Neuaufbau nach Workshop) | 32 | 1 (3 %) | 31 | 49 | 1 |

Gezählt wurden Aufgaben, Teilprozesse, Ereignisse, Gateways, Datenobjekte, Datenspeicher, Lanes und Pools. Im Nachsorge-Modell blieb nur die ID des Pools erhalten. Das Pfad-Repo vermerkt den Bruch selbst (Issue #49: frühere Gateway-IDs seien durch die Überarbeitung vom 2026-07-08 ersetzt).

**Praxistest aus dem Katalog-Projekt (ergänzt durch die Gegenprüfung).** Die 53 Screening-Entwürfe des Katalogs (PR #16, Stand 2026-10-15, siehe Abschnitt 3.1) zitieren 38 verschiedene BPMN-IDs des Früherkennungs-Modells. Abgleich mit dem Tag `v0.6.3-rc.1` vom 2026-11-16:

| Prüfung | Ergebnis |
|---|--:|
| zitierte IDs | 38 |
| im Tag `v0.6.0-rc.1` (2026-09-16) vorhanden | 38 |
| im Tag `v0.6.3-rc.1` vorhanden | 37 |
| weggefallen (seit `v0.6.1-rc.1`, 2026-11-12) | 1: `Activity_1fi5rrl` („Überweisung ausstellen“), zitiert vom Entwurf `ldctReferral` |
| vorhanden, aber mit geändertem Namen | 8, z. B. `Activity_0es6xoa`: „Klinische Abklärung anzeigen und Überweisung ausstellen“ → „Klinische Abklärung einleiten“ |

Die Entwürfe verweisen auf den Branch `dev`, nicht auf einen Tag. Die IDs stehen im Freitext; ein Prüfskript für sie gibt es nicht.

Folgen:

- Die **Bezeichnung** eines Schritts ändert sich öfter als seine ID (12 von 71 in der Früherkennung). Ein Verweis über den Namen wäre instabiler als einer über die ID.
- Eine **Ummodellierung aller Modelle** ist offen (Issue #49: 13 OR-Gateways ersetzen, Strukturfehler beheben, übergreifendes Modell zerlegen). Dabei werden IDs wegfallen. Für `aftercare` sind 10, für `palliative-care` 26 blockierende Befunde gemeldet (Issues #86, #85).
- Das Pfad-Repo zitiert Elemente selbst in der Form `"Name" (ID)` und hat dafür ein Werkzeug (`tools/element-names.mjs`). Diese Schreibweise sollte der Katalog übernehmen.

### 2.6 Verweisen die Modelle schon auf Daten?

Teilweise, aber nicht maschinenlesbar auf Ebene einzelner Datenelemente:

- **Datenobjekte und Datenspeicher** gibt es in 8 von 10 Modellen (44 und 8). Sie stehen für Dokumente und Systeme, z. B. „Arztbrief mit Vorbefunden (Papier)“, „Nachsorgeplan inkl. nächste Vorstellungszeitraum (PDF)“, „Medikationsplan (Papier/QR-Code, ePA/PDF)“, „ePA“, „KIM (TI)“, „LIS“, „PACS“. 66 Datenassoziationen verbinden sie mit Aufgaben und Teilprozessen.
- **Inhalte stehen als Freitext in Annotationen.** Beispiel Nachsorge, Annotation am Datenobjekt Nachsorgeplan: Inhalt seien Anamnese (inkl. Nebenwirkungen der Therapie), CT-Befunde, ggf. Laborergebnisse, Lungenfunktion, wünschenswert Impfungen und Lebensqualität. Beispiel Annotation an „Risikofaktoren erheben“: Raucherstatus mit Rauchdauer, Rauchstopp-Zeitpunkt, Pack-Years.
- **Keine strukturierte Datenbindung.** Es gibt keine `itemDefinition`, kein `structureRef`, keine Formulare, keine Call Activities, keine Zeitangaben an den Timer-Ereignissen. Die vorhandenen `bpmn:property`-Einträge sind Editor-Platzhalter.
- **Qualitätsindikatoren** (34, BPMN4CP) haben Namen und in 28 Fällen Zähler und Nenner als Text. Jeder verweist über `dataObjectRef` auf ein BPMN-Datenobjekt, keiner auf ein Datenelement des Katalogs.
- **Die Konventionen des Pfad-Repos** empfehlen für die technische Sicht, Datenobjekte mit dem Ressourcentyp zu benennen (z. B. „[Condition] Diagnose ICD-10“). Umgesetzt ist das in keinem Modell.
- **Verweis auf den Katalog:** Nur in der Dokumentation des Pfad-Repos (README Zeile 29; Synthea-Plan). Der Synthea-Plan nimmt an, dass `care_process.trigger` die Elemente mit den Schritten verknüpft (Zeilen 40, 95, 213). Das trifft nicht zu: `trigger` ist Freitext.

## 3 Prozesskontext im Katalog heute

Auswertung der 112 YAMLs (Arbeitskopie 2026-11-28):

| Feld | Befüllt | Art | Auffälligkeit |
|---|--:|---|---|
| `phase` | 112 | Enum, 4 Werte | `primarycare` 38, `followup` 34, `palliative` 20, `surveillance` 20 |
| `category` | 112 | Enum, 17 Werte | alle 17 genutzt; häufigste: `assessment` 17, `befund` 13, `versorgungsplanung` 10 |
| `care_process.trigger` | 112 | Freitext | 105 verschiedene Texte; mittlere Länge 98 Zeichen, längster 946 Zeichen |
| `care_process.frequency_pattern` | 112 | Freitext mit Projektvokabular | 40 verschiedene Werte; häufigste: `per-encounter` 30, `ad-hoc` 21 |
| `care_process.responsible_role` | 112 | Freitext | 61 verschiedene Werte; z. B. „Onkologe“ (7) neben „Onkolog:in“ (7) |
| `care_process.data_flows[]` | 54 Elemente, 140 Einträge | strukturiert (System, Rolle, Nutzungsart, Sektor) | sehr ungleich verteilt: `primarycare` 38 von 38, `followup` 13 von 34, `surveillance` 2 von 20, `palliative` 1 von 20 |
| Verweis auf BPMN | 0 | — | weder „bpmn“ noch eine BPMN-ID in einem der 112 YAMLs unter `elements/` (anders in den Screening-Entwürfen, Abschnitt 3.1) |

`data_flows` im Einzelnen: System `kis` 54, `pvs` 52, `epa` 16, `tumordokumentation` 7, `ris-pacs` 5, `lis-patho` 4, `forschung-dwh-diz` 1, `patientenportal` 1. Nutzungsart `read` 75, `capture` 53, `store` 7, `update` 3, übrige je 1. 12 verschiedene Rollen in `actor_role`.

Kategorien je Phase (Auszug): `stammdaten` (4) und `administrativ` (4) kommen nur in `primarycare` vor, `diagnose` zu 6 von 7 in `primarycare`, `bildgebung` zu 6 von 8 in `followup`, `assessment` zu 9 von 17 in `palliative`.

### 3.1 Schon vorhanden, aber nicht im Bestand: BPMN-Verweise in den Screening-Entwürfen (ergänzt durch die Gegenprüfung)

Im Katalog-Repo ist der Pull Request #16 offen (Branch `feat/screening-episode-preparation`, angelegt 2026-10-14, Commit `aa73e6b` vom 2026-10-15, gestapelt auf #15, nicht gemergt; Abruf über die GitHub-API am 2026-11-28). Er bereitet eine Phase `screening` vor. Der hier geprüfte Branch `feat/source-check-2026-11-25` enthält diese Dateien nicht.

| Merkmal | Befund |
|---|---|
| Matrix | `docs/screening/dossier.md`, Abschnitt 3 „Prozessschritt → Datenelement-Matrix“, entlang `lung-cancer-screening-pathway.bpmn`. Das Dossier nennt 57 verschiedene BPMN-IDs. |
| Entwürfe | 53 YAML-Entwürfe unter `docs/screening/entwuerfe/`. Alle 53 nennen einen „BPMN-Schritt“ mit ID. |
| Ort des Verweises | Freitext in `provenance.origin.description`. Ein Entwurf nennt zusätzlich eine ID in `evidence[].section`. |
| Bezugsstand | Branch `dev` des Pfad-Repos, kein Tag. |
| Zitierte IDs | 38 verschiedene in den Entwürfen: 24 Aufgaben, 7 Ereignisse, 5 Gateways, 1 Sequenzfluss, 1 Textannotation. |

Beispiel aus dem Entwurf `eligibilityCheckResult`: „BPMN-Schritt: G3 Zulässigkeit | Praxis: Gateway_1whuu15; nein → Teilnahme nicht möglich (Event_0rhy6wb)“.

Folgen für dieses Paket:

- Das Projekt ordnet Datenelemente also schon einzelnen Schritten zu. Das geschieht nur nicht in den 112 Elementen des Bestands und nicht maschinenlesbar.
- Ohne Entscheidung gibt es bald drei Formen nebeneinander: Freitext in `trigger` (Bestand), Freitext in `provenance.origin.description` (Screening-Entwürfe) und die hier vorgeschlagene Form. Die Entscheidung in Abschnitt 9 sollte die Screening-Entwürfe einschließen.
- Die Screening-Matrix ist ein Muster für die Querverweis-Seite aus Option C. Sie zeigt schon Lücken in beide Richtungen (Vermerk „im BPMN nicht modelliert“).

## 4 Passen Phase und Kategorie zur Struktur des Pfads?

### 4.1 Phase

| Prüfpunkt | Befund |
|---|---|
| **Name** | Keine Phase heißt wie ihr Modell. `followup` (Ordner `follow-up`) ↔ `aftercare` / „Nachsorge“. `palliative` ↔ `palliative-care`. README, Glossar, Methodik und Anleitung des Katalogs erklären den Modellnamen `aftercare` nicht. |
| **Umfang** | `followup` und `aftercare` decken sich (nach kurativer Therapie bis Übergang in die Hausarztversorgung). `palliative` und `palliative-care` decken sich im Start (nicht heilbare Erkrankung). |
| **Fehlende Modelle** | `surveillance`: kein Modell. `primarycare`: kein Modell gleichen Zuschnitts; der hausärztliche Einstieg steht in `initial-entry` (Abschnitt 2.3). Zusammen 58 Elemente ohne eigenes Phasenmodell. |
| **Fehlende Phasen** | Acht Modelle ohne Katalog-Phase. Das README des Katalogs nennt das für Früherkennung, Diagnostik/Staging und Primärtherapie bereits unter „Noch nicht abgedeckt“. Für die Früherkennung liegt eine Vorbereitung vor (PR #16, Abschnitt 3.1). |
| **Art der Kategorie** | Drei Phasenwerte bezeichnen Abschnitte des Krankheitsverlaufs. `primarycare` bezeichnet ein Versorgungssetting. Beispiel: `tnmStage`, `tumorHistology` und `tumorBoardDecision` stehen in `primarycare`, entstehen im Pfad aber in Diagnostik und Tumorboard. |
| **Begriff „Surveillance“** | Katalog: „Verlaufsbeobachtung / Surveillance (unter Systemtherapie)“. Übergreifendes BPMN-Modell: Aufgabe „Nachsorge, Follow-up [LC SoS 10.3.2], Surveillance“ (`Activity_1lzf9md`), sie folgt auf das Entlassungsgespräch nach Therapieende. Nachsorge-Modell: Gruppe „Verlaufsbeobachtung“ als Teil der Nachsorge. Der englische und der deutsche Name der Katalog-Phase bezeichnen im Pfad-Repo also Teile der Nachsorge. |
| **Aussage im README** | README Zeile 44 nennt „screening, treatment, follow-up, palliative, and primary care“ die „modellierten Phasen des AP3-Pfads“. Das ist ein Zitat aus dem Antrag. Im Pfad-Repo gibt es kein Modell mit dem Zuschnitt „primary care“ und keines für die Verlaufskontrolle unter Therapie. Hausärztliche Schritte stehen in `initial-entry` und `aftercare`. |

Schlussfolgerung: `phase` ist eine brauchbare Gliederung des Katalogs, aber kein verlässlicher Schlüssel zum BPMN-Modell. Der Bezug Phase ↔ Modell muss als Tabelle dokumentiert werden und die Lücken offen zeigen. Eine Umbenennung von Phasenwerten würde alle IDs der Phase brechen und ist dafür nicht nötig.

### 4.2 Kategorie

`category` beschreibt die **Art der Information** (Befund, Bildgebung, Assessment, Dokument …). Sie stammt aus der Excel-Erhebung der Nachsorge-Arbeitsgruppe und ist laut Schema eine Sortier- und Review-Hilfe. Sie bildet keine Prozessstruktur ab und passt zu keinem BPMN-Konstrukt, auch nicht zu den Gruppen der Modelle. Als Zuordnungsmerkmal zum Pfad taugt sie nicht.

Sie hilft aber vorherzusagen, an welcher Art von BPMN-Element ein Datenelement hängt:

| Kategorie (Beispiele) | Naheliegendes Ziel im BPMN |
|---|---|
| `dokument`, `versorgungsplanung` (Plan, Bericht) | Datenobjekt |
| `prozedur`, `bildgebung`, `assessment`, `befund` | Aufgabe |
| `diagnose`, `versorgungskontext` (Zustand, Stufe) | Gateway (Entscheidung) und die Aufgabe davor |
| `kontakt-visite` | Termin-Aufgabe, Timer-Ereignis |
| `stammdaten`, `administrativ` | meist kein Schritt modelliert |

### 4.3 Rolle und System

- **Rolle ↔ Lane:** Der Katalog nennt 61 verschiedene Rollentexte, das BPMN 8 Lanes und 18 Pools. Die Lanes sind gröber oder unfertig (eine Lane für drei Berufsgruppen, „TODO: Rollen abbilden“, eine Lane ohne Namen). Ein Abgleich lohnt erst, wenn beide Seiten ein gemeinsames Rollenvokabular haben.
- **System ↔ Datenspeicher:** Drei Datenspeicher haben ein Gegenstück im Enum `data_flows.system`: „ePA“ ↔ `epa`, „LIS“ ↔ `lis-patho`, „PACS“ ↔ `ris-pacs`. „KIM (TI)“, „eRezept (TI)“ und „Terminbuchungssystem“ haben keines (nur `other`). PVS und KIS, die im Katalog 106 von 140 Datenflüssen ausmachen, sind in den Modellen auf `main` keine Datenspeicher. Das noch nicht veröffentlichte Diagnostik-Modell (Abschnitt 2.4) hat Datenspeicher „KIS“ und „Tumordokumentationssystem“.
- **Frequenz ↔ Timer:** Die Timer-Ereignisse im BPMN (z. B. „Wartezeit Nachsorgeintervall“, „Warten bis zum nächsten Kontakt“) tragen keine maschinenlesbaren Zeitangaben. Die Intervalle stehen nur im Katalog (`frequency_pattern`, `followUpInterval`).

### 4.4 Granularität

| Phase | Elemente im Katalog | Aufgaben im Modell | Verhältnis |
|---|--:|--:|---|
| `followup` ↔ `aftercare` | 34 | 12 | Der Katalog ist feiner. Sechs Bildgebungs-Elemente fallen auf die eine Aufgabe „Bildgebung anfordern“. |
| `palliative` ↔ `palliative-care` | 20 | 26 (+3 Teilprozesse) | Das Modell ist feiner im Ablauf, hat aber keine Datenobjekte. Für die neun Assessment-Elemente kommen nur wenige Aufgaben in Frage, vor allem „Symptom- und Bedürfniserhebung“. |

Eine Zuordnung ist deshalb fast immer n:m: mehrere Elemente je Schritt, und manche Elemente an mehreren Schritten oder in mehreren Modellen.

## 5 Zuordnungstest mit 14 Elementen

Vorgehen: 14 Elemente aus allen vier Phasen gewählt (5 `followup`, 3 `palliative`, 2 `surveillance`, 4 `primarycare`). Je Element Definition, `trigger` und Rolle gelesen, dann per Stichwortsuche in Namen, Annotationen und Dokumentation aller zehn Modelle das beste Ziel gesucht. Bewertung durch den Agenten, nicht klinisch geprüft. Namen stehen hier ohne die Trennstriche, die der Editor für Zeilenumbrüche gesetzt hat; die Schreibweise im Modell zeigt Anhang A.

| # | Element (Phase) | Bestes Ziel im BPMN, Schreibweise „Name“ (`ID`) | Zieltyp | Ergebnis |
|--:|---|---|---|---|
| 1 | `followUpHistoryFinding` (followup) | `aftercare`: „Anamnese durchführen“ (`Activity_0nwl5wt`). Die Annotation dazu nennt Symptome, Komplikationen, Medikamentenanamnese, Komorbiditäten. | Aufgabe | eindeutig |
| 2 | `smokingStatus` (followup) | `aftercare`: „Risikofaktoren erheben“ (`Activity_1qz4zl1`, Annotation „Raucherstatus: …“). Genutzt im Gateway „Hohes Risiko vorhanden (z.B. aktiver Raucher)?“ (`Gateway_15vcx2u`). Raucherstatus bzw. Rauchanamnese kommt außerdem in Annotationen von `patient-consultation`, `initial-entry` und `screening` vor. | Aufgabe + Gateway | eindeutig; ein Element, vier Modelle |
| 3 | `structuredFollowUpPlan` (followup) | `aftercare`: Datenobjekt „Nachsorgeplan inkl. nächste Vorstellungszeitraum (PDF)“ (`DataObjectReference_0lz1gul`), Eingang von „Patient aufnehmen“ (`Activity_10xvgu6`). Erstellt wird der Plan im übergreifenden Modell: „Entlassungsgespräch [LC SoS 1.6.3]“ (`Activity_0sqh02u`) → „Nachsorgeplan“ (`DataObjectReference_11k7e2c`). | Datenobjekt | eindeutig; Erstellung liegt außerhalb des Phasenmodells |
| 4 | `ctThoraxScan` (followup) | `aftercare`: „Bildgebung anfordern“ (`Activity_07zq8po`). Modelliert ist nur die Anforderung, nicht Durchführung und Befund. Dieselbe Aufgabe wäre Ziel für fünf weitere Bildgebungs-Elemente. | Aufgabe | teilweise |
| 5 | `recurrenceOrSecondPrimary` (followup) | `aftercare`: Gateway „Rezidiv oder Neubildung vorhanden?“ (`Gateway_00xe8zn`). Eine Aufgabe, die das feststellt, gibt es nicht. | Gateway | eindeutig, nur als Entscheidungspunkt |
| 6 | `symptomAssessmentInstrument` (palliative) | `palliative-care`: „Symptom- und Bedürfniserhebung“ (`Activity_063e0pm`). | Aufgabe | eindeutig |
| 7 | `complexityLevel` (palliative) | `palliative-care`: „Komplexität einstufen“ (`Activity_1s9kslt`), danach Gateway „Komplexität der Gesamtsituation?“ (`Gateway_17axhj6`). | Aufgabe + Gateway | eindeutig |
| 8 | `painIntensityNrs` (palliative) | Drei Kandidaten: „Symptom- und Bedürfniserhebung“ (`Activity_063e0pm`), „Symptommanagement“ (`Activity_1w4tfno`, im Teilprozess „Palliativmedizinische Basisversorgung“), „symptomatische Linderung laut Leitlinie“ (`Activity_0xgj40h`, Lane ohne Namen). | Aufgabe | mehrdeutig |
| 9 | `recistResponse` (surveillance) | Kein Modell. Am nächsten: `treatment` „Systemtherapie [LC SoS 6.1]“ (`Activity_1fc895b`); `overarching` Aufgabe „Postoperatives/ therapeutisches/mitttherapeutisches TB/MTB“ (`Activity_0j2qg6r`) und Gateway „Ende der Therapie?“ (`Gateway_0dy45pb`). Restaging und Ansprechen sind nicht modelliert. | — | nur grob |
| 10 | `adverseEventCtcae` (surveillance) | Wie Nr. 9. Die Erfassung von Nebenwirkungen ist nicht modelliert. | — | nur grob |
| 11 | `currentMedicationPlan` (primarycare) | `aftercare`: Datenobjekt „Medikationsplan (Papier/QR-Code, ePA/PDF)“ (`DataObjectReference_0zgcm08`), Eingang von „Patient aufnehmen“ und „Anamnese durchführen“; Datenspeicher „ePA“. Zweiter Treffer in `initial-entry`: Datenobjekt „Befunde (Anamnese, Labor, Radiologie, Medikationsplan)“ (`DataObjectReference_1d9xepu`). | Datenobjekt | eindeutig, aber in Modellen anderer Phasen (zwei Treffer) |
| 12 | `tumorBoardDecision` (primarycare) | `tumor-board`: „Beschlussfassung und Protokollierung“ (`Activity_0k6eg9w`); Datenobjekt „Tumorboard-Protokoll inkl. interdisziplinärem Behandlungsplan …“ (`DataObjectReference_1h9sxia`). Dazu im übergreifenden Modell ein Datenobjekt „Tumorboard-Protokoll …“ (`DataObjectReference_0eekaxc`). | Aufgabe + Datenobjekt | eindeutig, aber im Modell einer anderen Phase |
| 13 | `patientName` (primarycare) | Kein Schritt. Allenfalls „Patient aufnehmen“ (`Activity_10xvgu6`). | — | nur grob |
| 14 | `workIncapacityCertificate` (primarycare) | Kein Treffer in zehn Modellen (Suche nach „arbeitsunfähig“, „AU-Besch“, „Krankschreib“). | — | kein Ziel |

**Ergebnis:**

- 8 von 14 eindeutig, 2 teilweise oder mehrdeutig, 3 nur grob, 1 ohne Ziel.
- Nach Phase: `followup` 4 von 5 eindeutig, `palliative` 2 von 3, `surveillance` 0 von 2, `primarycare` 2 von 4 (beide im Modell einer anderen Phase).
- Zieltypen der 8 eindeutigen Fälle: Aufgabe 5-mal, Gateway 3-mal, Datenobjekt 3-mal (Mehrfachnennung). Bei drei der acht ist das passende Ziel **keine** Aufgabe (Nr. 3, 5, 11). Nr. 5 hat gar keine Aufgabe. Bei Nr. 3 und 11 ließe sich ersatzweise die Aufgabe angeben, die das Dokument liest („Patient aufnehmen“); die Aussage „ist Inhalt dieses Dokuments“ ginge dabei verloren. Ein reines Feld „BPMN-Task“ bildet diese drei Fälle also nicht oder nur ungenau ab.
- 14 Elemente sind eine Stichprobe. Die Anteile lassen sich nicht auf alle 112 hochrechnen.

**Erste Sichtung für die ganze Phase `followup`** (alle 34 Elemente gegen die 12 Aufgaben, Datenobjekte, Gateways und Endereignisse des Nachsorge-Modells; Einschätzung des Agenten, ungeprüft): Für 22 Elemente gibt es einen naheliegenden Anker. 12 haben keine eigene Aufgabe: `pulmonaryFunctionTest`, `fev1PercentPredicted`, `dlcoPercentPredicted`, `bronchoscopyFollowUp`, `ctThoraxFinding`, `brainMriFinding`, `brainMetastasisRiskProfile`, `prophylacticCranialIrradiationStatus`, `distressThermometerScore`, `psychoOncologyReferral`, `rehabilitationAndSocialCounselling`, `rehabilitationMeasure`. Einige davon nennt das Modell nur als Inhalt des Nachsorgeplans in einer Annotation (CT-Befunde, Lungenfunktion). Umgekehrt hat die Aufgabe „Rezept ausstellen“ (`Activity_03jenrg`) kein `followup`-Element. Die Tabelle dazu steht in Anhang B. Solche Lücken in beide Richtungen sind der eigentliche Nutzen einer Querverweis-Seite: Sie zeigen dem Katalog fehlende Elemente und dem Pfad fehlende Schritte.

**Zeit:**

- Die Suchläufe des Agenten über alle zehn Modelle dauerten zusammen unter einer Minute (Angabe des ersten Agenten, nicht nachprüfbar).
- Die Arbeitszeit einer Person wurde nicht gemessen. Schätzung: 5 bis 10 Minuten je eindeutigem Element (YAML lesen, Modell öffnen, Annotation lesen, ID nachschlagen), 15 bis 30 Minuten je mehrdeutigem Element mit Rückfrage. Für die 54 Elemente mit eigenem Phasenmodell wären das grob 7 bis 14 Stunden (Annahme: etwa drei Viertel eindeutig), zuzüglich klinischer Prüfung. Die IDs stehen nicht im Diagrammbild, aber in den SVG-Dateien als Attribut `data-element-id` und im Eigenschaften-Bereich eines BPMN-Editors.

## 6 Woran soll ein Datenelement hängen?

| Mögliches Ziel | Im Pfad-Repo vorhanden | Eignung |
|---|---|---|
| **Modell** (= Abschnitt) | 10 Dateien, stabile Namen | Ja, als Mindestebene. Für 2 Phasen aus `phase` ableitbar. Für `primarycare`-Elemente je Element nötig, weil sie in fremden Modellen entstehen. |
| **Gruppe** im Modell | nur in 3 Modellen, rein grafisch | Nein. |
| **Teilprozess** | 9, davon 5 Platzhalter ohne Ablauf | Nur im Palliativ-Modell sinnvoll (3 inhaltliche Teilprozesse). Der neunte ist „Diagnosesicherung“ im Diagnostik-Modell, für das es keine Katalog-Phase gibt. |
| **Aufgabe** | 138 | Ja, Hauptziel für „wird erhoben bei“. |
| **Gateway** | 86, davon 34 benannt | Ja, für „geht in diese Entscheidung ein“. Wichtig für Entscheidungsunterstützung und Prototypen. Vorsicht: OR-Gateways werden ersetzt (Issue #49). |
| **Ereignis** | 86 | Selten: Timer ↔ Intervall-Elemente, Start-/Endereignis ↔ Ein- und Austrittskriterien. |
| **Datenobjekt / Datenspeicher** | 44 / 8, vor allem Nachsorge, Einstieg, Früherkennung, übergreifend | Ja, für „ist Inhalt von“. Das ist der kürzeste Weg, den Austausch zwischen Einrichtungen zu belegen. |
| **Nachrichtenfluss** | 24, nur Einstieg und Früherkennung | Später, wenn die Phase Früherkennung in den Katalog kommt. |
| **Lane / Pool** (Rolle) | 8 / 18, teils unfertig | Jetzt nein (siehe 4.3). |

Vorschlag für die Zuordnungslogik:

- **Ziel** ist ein beliebiges BPMN-Element, angegeben als Modelldatei + ID + Typ, bezogen auf einen festen Tag des Pfad-Repos.
- **Drei Beziehungsarten** genügen für den Anfang: `captured-at` (wird bei dieser Aufgabe oder diesem Ereignis erhoben), `decision-input` (geht in dieses Gateway ein), `contained-in` (ist Inhalt dieses Datenobjekts, Datenspeichers oder Nachrichtenflusses).
- **Mehrere Zuordnungen je Element** sind zulässig, auch über Modelle hinweg.
- **Kein Ziel** ist ein gültiges Ergebnis und wird ausdrücklich festgehalten („im Modell nicht abgebildet“).

Wie andere das lösen (Stand der Quellen 2026-11-28):

- **BPMN selbst** kennt Datenobjekte, Datenspeicher und Datenassoziationen. Aktuelle formale Version ist weiterhin BPMN 2.0.2 von Januar 2014; die OMG-Seite nennt keine neuere.
- **HL7 FHIR** beschreibt den Datenbedarf je Schritt in `PlanDefinition.action.input` und `.output`. In R4 sind das Listen vom Typ `DataRequirement`. R5 ergänzt je Eintrag einen Titel, der laut Spezifikation zum Beschriften von Datenflüssen in BPMN-Diagrammen gedacht ist. Veröffentlicht ist R5 (5.0.0, 2023-03-26); R6 liegt nur als Entwurf vor (6.0.0-ballot5, 2026-07-17), `PlanDefinition` in R6 wurde nicht geprüft. Das ist für den geplanten FHIR Implementation Guide des Pfads (Deliverable D3.2 laut README des Pfad-Repos) ein naheliegendes Zielformat. Eine Zuordnungsdatei nach Option C ließe sich dorthin überführen.
- **BPMN4CP** (Braun et al. 2014; überarbeitet 2016) ist die im Pfad-Repo genutzte Erweiterung für klinische Pfade. Der dort hinterlegte Deskriptor enthält nur Qualitätsindikatoren, `selectionBehavior` und `definitionCanonical`. Ob die veröffentlichte Erweiterung weitere Konzepte für Dokumente oder Daten vorsieht, wurde nicht geprüft.
- **Iglesias et al. 2022** (JMIR) vergleichen BPMN mit openEHR Task Planning. Ihre Tabelle 1 führt Datenintegration für BPMN als „N/A, uses UML“. Task Planning erreicht sie laut Artikel indirekt: Ein „capture data set“ (Formular) an der Aufgabe verweist auf Archetypen.
- **Beckmann et al. 2023** (Information) binden gespeicherte Patientendaten über das BPMN-Element `DataStoreReference` ein und transformieren zwischen BPMN und FHIR.
- **Erweiterungen der Forschungsgruppe:** Das öffentliche Repo `bpmn-extension-medical-terminology` annotiert Aufgaben, Datenobjekte, Ereignisse, Gateways und Nachrichtenflüsse mit Terminologie-Codes (`mt:`). Der Synthea-Plan des Pfad-Repos führt als offene Entscheidung, ob Codes im BPMN stehen oder aus dem Katalog bezogen werden, und empfiehlt den Katalog als Quelle mit Verweisen auf Element-IDs aus den Annotationen heraus. Das wäre die Gegenrichtung: Das BPMN zeigt auf den Katalog.

Nebenbefund zur Recherche-Pflicht: Das Schema nennt bei `care_process` „ISO 13940 ContSys“ ohne Jahr. Es gibt eine neue Ausgabe ISO 13940:2026. Der Katalog der estnischen Normungsstelle EVS führt sie als gültig ab 2026-08-03 und nennt ISO 13940:2015 als Vorgängerfassung. Die ISO-Seite selbst war nicht abrufbar (HTTP 403). Dass es die zweite Ausgabe ist und die Ausgabe 2015 zurückgezogen wurde, steht nur in Suchtreffern (**nicht bestätigt**). Bitte in Paket 3 aufnehmen.

## 7 Optionen

| | A · Tabelle Phase ↔ Modell und ehrlicher Wortlaut | B · Optionales Feld im Element-YAML | C · Eigene Zuordnungsdatei und generierte Querverweis-Seite | D · Verweis im BPMN auf Katalog-IDs |
|---|---|---|---|---|
| **Was** | README, phases-overview und Glossar bekommen eine Tabelle Ordner · Phasenwert · BPMN-Modell · Deckung. README und CITATION.cff sagen, dass es keine Zuordnung auf Schritt-Ebene gibt. | `care_process.pathway_refs[]` je Element: Modell, BPMN-ID, Typ, Beziehung, Modellversion. Unter `care_process` wäre ein neuer Schlüssel schon heute schema-gültig, weil das Schema dort zusätzliche Schlüssel nicht verbietet. Dokumentieren und prüfen lässt er sich erst mit einer Schemaänderung. | Eine Datei `mappings/pathway-links.yaml` mit Kopf (Pfad-Repo, Tag, Versions-DOI) und einer Zeile je Zuordnung. Daraus erzeugt: `docs/pathway-crossref.md` (Sicht je BPMN-Schritt und je Element, Lücken in beide Richtungen). | Modellierer:innen tragen Katalog-IDs als Annotation in die BPMN-Elemente ein (Erweiterung der Forschungsgruppe). |
| **Aufwand Erstellung** (Schätzung) | S: 1 bis 2 Stunden inkl. Audit-Eintrag und Glossar | M: 1 bis 2 Tage für Schema, `validate.py`, `build-catalog.py`; dazu der Inhalt (siehe Abschnitt 5: grob 7 bis 14 Stunden für 54 Elemente plus klinische Prüfung) | M: 1 bis 2 Tage für Dateiformat, Prüfskript und Generator; Inhalt wie B | L, im Pfad-Repo; setzt die Ummodellierung voraus |
| **Pflege, wenn sich das BPMN ändert** | Nur bei neuem oder umbenanntem Modell oder neuer Phase. Dateinamen sind per CI abgesichert. | Jede gebrochene ID heißt: ein Element-YAML ändern, mit Zustimmung je Element, Patch-Version des Elements, Eintrag in `provenance.history[]` und Audit-Log (Anleitung Abschnitt C). Ein Neuaufbau wie beim Nachsorge-Modell träfe alle 34 `followup`-Elemente auf einmal. | Tag im Dateikopf anheben, Prüfskript laufen lassen, gebrochene Zeilen in **einer** Datei korrigieren, ein Audit-Eintrag. Die Element-YAMLs und ihre Versionen bleiben unberührt. | Pflege liegt bei den Modellierer:innen. Der Katalog muss stabile Schlüssel garantieren. |
| **Nutzen** | Ehrliche Außendarstellung; Nutzer:innen finden das richtige Modell. Keine Antwort auf „an welchem Schritt?“. | Beantwortet „an welchem Schritt?“ direkt im Element. | Beantwortet dieselbe Frage, zusätzlich „welche Daten an diesem Schritt?“ und zeigt Lücken. Prüfbare Matrix für Publikation und Machbarkeit. | Ein Modell als Quelle für FHIR-PlanDefinition und Synthea. |
| **Risiko** | keines | Koppelt die Version eines Datenelements an die Version eines fremden Modells. Hoher Pflegeaufwand bis zur Ummodellierung. | Zweite Quelle neben den YAMLs (für eine andere Sache: die Beziehung). Braucht Zugriff auf die `.bpmn`-Dateien beim Prüfen. Weicht vom bisherigen Muster ab: Zuordnungen zu Standards stehen im Element (`standard_mappings`), und AGENTS.md nennt das YAML je Element als einzige Quelle. Die Regel müsste um die Zuordnungsdatei ergänzt werden. | Abhängig von AP3; nicht in der Hand dieses Repos. |

### Empfehlung

1. **Jetzt: Option A.** Sie behebt den Kern des Befunds, nämlich dass README und CITATION.cff mehr versprechen, als der Katalog einlöst. Wortlaut und Tabelle stehen in Abschnitt 8.
2. **Danach: Option C als Pilot für das Nachsorge-Modell**, nicht Option B. Gründe:
   - Eine Zuordnung ist eine Beziehung zwischen zwei Artefakten mit eigenen Versionen. Sie gehört nicht in die Definition des Datenelements.
   - Die BPMN-IDs brechen bei Ummodellierung (Abschnitt 2.5), und die Ummodellierung ist angekündigt. Mit Option C kostet das eine Datei, mit Option B Dutzende Elementänderungen mit Einzelzustimmung.
   - Die Querverweis-Seite liefert die Lückenanalyse in beide Richtungen. Das Pfad-Repo erwartet diese Rückkopplung (AP8: Datenelemente werden „in den Pfad rückgekoppelt“).
   - Wer die Zuordnung je Element in der CSV oder der Phasenübersicht sehen will, bekommt sie als generierte Spalte aus der Zuordnungsdatei.
3. **Reihenfolge im Piloten:** zuerst Aufgaben und Datenobjekte des Nachsorge-Modells (stabiler als die OR-Gateways, die ersetzt werden). Palliativ erst nach der Überarbeitung des Entwurfs (26 blockierende Befunde, doppelte Abläufe). `surveillance` und `primarycare` bekommen Einträge „im Modell nicht abgebildet“ oder Verweise in fremde Modelle.
4. **Vor dem Piloten mit AP3 klären:** (a) IDs bei Überarbeitungen möglichst erhalten statt Elemente neu anzulegen; (b) Hinweis im Pfad-Repo, dass IDs von außen referenziert werden; (c) auf welchen Tag sich die Zuordnung bezieht.
5. **Option D** langfristig mit AP3 abstimmen. Die Datei aus Option C kann dafür die Vorlage sein.
6. **Screening-Entwürfe einbeziehen** (ergänzt durch die Gegenprüfung). Die 53 Entwürfe in PR #16 führen BPMN-IDs im Freitext und beziehen sich auf den Branch `dev` (Abschnitt 3.1). Vor dem Merge festlegen, ob diese Verweise in die Zuordnungsdatei wandern. Sie wären ein zweiter Pilot mit vorhandenem Inhalt: 38 IDs, davon eine bereits gebrochen (Abschnitt 2.5).

### Skizze der Zuordnungsdatei (Option C, Vorschlag)

```yaml
# mappings/pathway-links.yaml — Vorschlag, noch nicht angelegt
pathway:
  repository: https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway
  version: v0.6.3-rc.1            # Git-Tag, auf den sich alle bpmn_id beziehen
  doi: 10.5281/zenodo.24285012    # Versions-DOI dieses Tags
links:
  - element: followUpHistoryFinding          # name des Elements (stabil), siehe Hinweis
    uuid: 403120e0-021e-56d9-b2b7-b1227c6d4d70
    phase: followup
    model: lung-cancer-aftercare-pathway     # Dateiname ohne Endung
    bpmn_id: Activity_0nwl5wt
    bpmn_type: task
    relation: captured-at                    # captured-at | decision-input | contained-in
    status: draft                            # draft | reviewed
  - element: workIncapacityCertificate
    phase: primarycare
    model: null                              # ausdrücklich: im Pfad nicht abgebildet
    status: draft
```

Hinweise dazu:

- **Schlüssel des Elements:** Die Anleitung nennt in der Arbeitskopie (Abschnitt C, noch nicht eingecheckt) `uuid` und `name` als stabile Schlüssel; die `id` enthält die Version. Die Zuordnungsdatei sollte deshalb `name` (lesbar) und `uuid` führen, nicht die `id`. Das hängt an der Entscheidung zu Paket 5.
- **Feld `phase` in der Skizze:** Es ist aus dem Element ableitbar und kann entfallen, damit keine zweite Angabe zu pflegen ist (Hinweis der Gegenprüfung).
- **Prüfskript:** liest die `.bpmn`-Dateien des angegebenen Tags aus einem lokalen Klon des Pfad-Repos (Pfad als Argument) und meldet fehlende IDs, geänderte Typen und geänderte Namen. Es schreibt nichts. Die `.bpmn`-Dateien werden nicht in den Katalog kopiert.
- **Bezeichnungen:** Die Namen der BPMN-Elemente stehen unter CC BY-SA 4.0, der Katalog unter CC BY 4.0. Die Lizenzentscheidung des Pfad-Repos (ADR-0005) stuft den Katalog als nicht betroffen ein, weil er keine Bearbeitung der Modelle sei. Wenn der Katalog Bezeichnungen systematisch übernimmt, ist diese Einschätzung neu zu prüfen. Vorsichtige Lösung: In der Zuordnungsdatei nur IDs führen; die Namen erst beim Generieren in die Querverweis-Seite holen und diese Seite mit einem Lizenzhinweis versehen. Das Nachsorge-Modell ist laut Herkunftstabelle des Pfad-Repos ein Original der Forschungsgruppe; das Palliativ-Modell geht auf eine fremde CC-BY-SA-Vorlage zurück. **Rechtlich nicht geprüft**, siehe Paket 7. Das gilt auch für Anhang A dieses Dokuments, falls es im Katalog-Repo abgelegt wird.
- **Regeln des Repos:** Neue Datei, Schemaänderung und jede Zuordnung brauchen Zustimmung (Regel 1). Jede Aktion gehört ins Audit-Log (Regel 3). Neue Begriffe gehören ins Glossar (Regel 5): BPMN, Aufgabe (Task), Gateway, Datenobjekt, Lane/Pool, „aftercare“. Eine generierte Querverweis-Seite gehört außerdem in die Liste der auto-generierten Dateien in AGENTS.md.

## 8 Minimaler erster Schritt: Wortlaut und Tabelle

### 8.1 README.md

Zeilenangaben für `fda8c99`. Der Wortlaut der zitierten Stellen ist in der Arbeitskopie vom 2026-11-28 unverändert.

**Zeile 3, zweiter Satz.** Heute: „Die Datenelemente operationalisieren den in `mihub-lung-cancer-pathway` (AP3) modellierten BPMN-Patientenpfad und werden in den Use-Case-Arbeitspaketen … erhoben“. Vorschlag (Link wie bisher):

> Die Datenelemente ergänzen den in `mihub-lung-cancer-pathway` (AP3) modellierten BPMN-Patientenpfad um die Datenseite und werden in den Use-Case-Arbeitspaketen … erhoben

**Zeile 28, Kasten „Reifegrad“, Ergänzung hinter „Noch nicht abgedeckt: …“:**

> **Noch nicht vorhanden:** eine Zuordnung der Datenelemente zu einzelnen Schritten des BPMN-Pfads. Der Bezug besteht bisher nur auf Ebene der Versorgungsphase, siehe [Bezug zum BPMN-Patientenpfad](#bezug-zum-bpmn-patientenpfad).

**Zeile 44.** „als eine der modellierten Phasen des AP3-Pfads“ ersetzen durch:

> als eine der im Antrag genannten Phasen des AP3-Pfads

**Zeile 46.** Heute: „… also welche klinischen Daten an den Aktivitäten und Übergängen des Pfads erhoben, ausgetauscht und sekundär genutzt werden. Beide Artefakte sind komplementär: Der BPMN-Pfad legt fest *wann und durch wen* etwas geschieht; die Datenelemente legen fest *was dabei dokumentiert wird*.“ Vorschlag:

> … also welche klinischen Daten in den Versorgungsphasen des Pfads erhoben, ausgetauscht und sekundär genutzt werden. Beide Artefakte sind komplementär: Der BPMN-Pfad beschreibt den Ablauf (*wann und durch wen*); die Datenelemente beschreiben die Inhalte (*was dokumentiert wird*). Die Datenelemente sind bisher einer Versorgungsphase zugeordnet, nicht einzelnen Aktivitäten, Entscheidungspunkten oder Datenobjekten der BPMN-Modelle.

**Zeile 262 (Arbeitskopie vom 2026-11-28: Zeile 266), Tabelle „Verwandte MiHUB-Artefakte“.** „strukturelle Klammer dieses Repositorys“ ersetzen durch:

> BPMN-Modelle der Patient Journey (AP3); Bezug auf Ebene der Versorgungsphase, siehe Abschnitt „Bezug zum BPMN-Patientenpfad“

**Neuer Abschnitt** (Platz: nach dem Absatz von Zeile 46; dieselbe Tabelle auch oben in `docs/phases-overview.md` und im Glossar, zusammen mit den Phasentabellen aus Paket 9, damit es nur eine Phasenreferenz gibt):

> ### Bezug zum BPMN-Patientenpfad
>
> Stand: Pfad-Repo `v0.6.3-rc.1` (DOI [10.5281/zenodo.24285012](https://doi.org/10.5281/zenodo.24285012)). Die Tabelle zeigt, welches BPMN-Modell zu welcher Phase des Katalogs gehört. Eine Zuordnung einzelner Datenelemente zu Schritten der Modelle gibt es noch nicht.
>
> | Phase im Katalog | Ordner · Phasenwert | Elemente | BPMN-Modell im Pfad-Repo (`models/…`) | Bezug |
> | --- | --- | --: | --- | --- |
> | Onkologische Nachsorge (kurativ behandelt) | `follow-up` · `followup` | 34 | `lung-cancer-aftercare-pathway.bpmn` („Nachsorge“) | Phase und Modell decken sich. |
> | Palliativversorgung | `palliative` · `palliative` | 20 | `lung-cancer-palliative-care-pathway.bpmn` (Entwurf) | Phase und Modell decken sich. |
> | Verlaufsbeobachtung unter Systemtherapie | `surveillance` · `surveillance` | 20 | kein eigenes Modell | Nächster Bezug: Abschnitt Behandlung (`lung-cancer-treatment-pathway.bpmn`, Aufgabe „Systemtherapie“). Die Verlaufskontrolle ist dort nicht modelliert. |
> | Hausärztliche Versorgung / sektorenübergreifende Basisdaten | `primary-care` · `primarycare` | 38 | kein Modell gleichen Zuschnitts | Versorgungssetting, kein Pfadabschnitt. Hausärztliche Schritte stehen in `lung-cancer-initial-entry-pathway.bpmn` (vor der Diagnose) und `lung-cancer-aftercare-pathway.bpmn` (Nachsorge). Viele Elemente entstehen in anderen Abschnitten (u. a. Diagnostik, Tumorboard). |
>
> Für acht BPMN-Modelle hat der Katalog keine eigene Phase: übergreifender Pfad, Einstieg, Früherkennung, Diagnostik, Patientengespräch, Tumorboard, molekulares Tumorboard, Behandlung. Einzelne Elemente der Phase `primarycare` gehören inhaltlich in diese Abschnitte (z. B. `tnmStage`, `tumorBoardDecision`).
>
> Achtung Begriff: „Surveillance“ steht im Katalog für die Verlaufskontrolle **unter** Systemtherapie. Im übergreifenden BPMN-Modell steht „Surveillance“ bei der Nachsorge **nach** Therapieende.

Hinweis: `docs/phases-overview.md` wird generiert. Die Tabelle dort kommt über die Phasenliste in `scripts/build-catalog.py`, nicht von Hand. Bei `fda8c99` ist das die Liste `phases` in `write_phases_overview()` (Zeile 156), in der Arbeitskopie vom 2026-11-28 die Konstante `PHASES` (Zeile 39).

Hinweise der Gegenprüfung zum Tabellenvorschlag: Die Zeile zu `surveillance` ist eine Einordnung der Agenten und vor der Übernahme fachlich zu bestätigen. Der Satz „Eine Zuordnung … gibt es noch nicht“ gilt für die 112 Elemente des Bestands; die Screening-Entwürfe (Abschnitt 3.1) sind davon nicht erfasst.

### 8.2 CITATION.cff

Die Datei ist in der Arbeitskopie vom 2026-11-28 unverändert gegenüber `fda8c99`.

**Zeilen 11 bis 14 (letzter Satz des `abstract`; er beginnt in Zeile 11 nach „(see DISCLAIMER.md).“).** Heute: „This catalog is a supplement/extension to the BPMN patient-pathway models in the sibling repository `mihub-lung-cancer-pathway` (AP3): the pathway models define when and by whom steps occur, these data elements define what is documented and exchanged at those steps.“ Vorschlag:

```yaml
  This catalog complements the BPMN patient-pathway models in the sibling repository
  `mihub-lung-cancer-pathway` (AP3): the pathway models describe the process (when and by
  whom), this catalog describes the data content per care phase. Data elements are assigned
  to care phases; they are not yet linked to individual BPMN activities, gateways or data
  objects.
```

**Zeile 66 (`references[0].notes`).** Vorschlag:

```yaml
    notes: "BPMN patient-pathway models (AP3). This catalog complements them at the level of care phases; no element-level links to BPMN steps exist yet."
```

**Zeile 62 (`references[0].type: software`).** Das Pfad-Repo bezeichnet sich selbst als `dataset`. Der Prüfbericht schlägt in Paket 8 vor, den Typ anzugleichen. Achtung: Im CFF-Schema 1.2.0 ist `dataset` nur auf oberster Ebene erlaubt. In `references` gibt es `data`, aber nicht `dataset`. Der passende Wert ist `type: data`.

Sobald eine Zuordnung nach Option C veröffentlicht ist, werden beide Stellen wieder geändert, mit dem Tag des Pfad-Repos, auf den sich die Zuordnung bezieht.

### 8.3 Pfad-Repo (nicht Teil dieses Repos)

Zwei Stellen dort versprechen dasselbe wie das README des Katalogs. Sie sollten per Issue gemeldet werden, zusammen mit einer Bitte (durch die Maintainer:in, nicht durch einen Agenten):

- `README.md` des Pfad-Repos, Zeile 29: die Datenelemente würden „an den Aktivitäten und Übergängen“ erhoben.
- `docs/synthea-dataset-generation-plan.md` Zeilen 40, 95, 213: `care_process.trigger` verknüpfe Elemente mit Schritten.
- Bitte an die Modellierer:innen: IDs bei Überarbeitungen erhalten (Abschnitt 7, Empfehlung Punkt 4).

## 9 Entscheidungen für die Maintainer:in

| # | Frage | Optionen | Empfehlung |
|--:|---|---|---|
| 1 | Wortlaut und Phasentabelle jetzt ändern? | a) jetzt, wie Abschnitt 8 · b) zusammen mit Paket 9 in einem Schritt · c) nicht | b), wenn Paket 9 zeitnah kommt, sonst a). In beiden Fällen nur **eine** Phasentabelle. |
| 2 | Wo liegt die Zuordnung auf Schritt-Ebene? | a) Feld im Element-YAML (Option B) · b) eigene Zuordnungsdatei mit generierter Seite (Option C) · c) nur im BPMN (Option D) · d) vorerst gar nicht | b). Dafür die Regel „einzige Quelle“ in AGENTS.md um die Zuordnungsdatei ergänzen. |
| 3 | Wann beginnen? | a) Pilot jetzt für das Nachsorge-Modell, festgelegt auf `v0.6.3-rc.1` · b) erst nach der Ummodellierung (Issue #49) · c) nicht | a), aber erst nach Absprache mit AP3 zur Erhaltung der IDs. Palliativ nach b). |
| 4 | Welche Ziele und Beziehungen? | a) nur Aufgaben · b) Aufgabe, Gateway, Datenobjekt/-speicher, Ereignis mit drei Beziehungsarten · c) zusätzlich Lanes/Rollen | b) |
| 5 | Umgang mit `primarycare` und `surveillance`? | a) Werte unverändert, Abweichung in der Tabelle erklären · b) Phasenwerte umbenennen (bricht IDs) · c) zusätzliches Merkmal „Setting“ einführen | a). Die Begriffsklärung zu „Surveillance“ gehört zusätzlich ins Glossar (Paket 9). |
| 6 | BPMN-Bezeichnungen (CC BY-SA 4.0) in den Katalog übernehmen? | a) nur IDs, Namen nur in der generierten Seite mit Lizenzhinweis · b) Namen auch in der Zuordnungsdatei · c) erst rechtlich klären | a), und die Frage in Paket 7 aufnehmen. |
| 7 | Issue im Pfad-Repo anlegen (Wortlaut, `care_process.trigger`, ID-Erhalt)? | a) ja · b) nein | a) |
| 8 | Erste Sichtung für `followup` (Abschnitt 5) als Startpunkt nutzen? | a) ja, als Entwurf zur datenelementweisen Prüfung · b) nein, Zuordnung von Grund auf mit Klinik und AP3 | a) |
| 9 | Was geschieht mit den BPMN-Verweisen der Screening-Entwürfe (Katalog-PR #16)? (ergänzt durch die Gegenprüfung) | a) Freitext in `provenance.origin.description` belassen · b) vor dem Merge in die gewählte Form überführen und an einen Tag binden · c) Verweise entfernen | b). Die Entwürfe verweisen heute auf `dev`; eine der 38 IDs ist schon gebrochen. |

## 10 Nicht bestätigt oder nicht geprüft

- **ISO 13940:2026:** Die Ausgabe ist über den Katalog der Normungsstelle EVS bestätigt (gültig ab 2026-08-03). Nicht bestätigt sind die Angaben „zweite Ausgabe“ und „ersetzt ISO 13940:2015“; die ISO-Seite war nicht abrufbar (HTTP 403).
- **FHIR R6:** `PlanDefinition` im Entwurf R6 nicht geprüft.
- **Anmeldepflicht des externen Modellierungs-Arbeitsbereichs:** Angabe aus `models/README.md` des Pfad-Repos, nicht selbst geprüft.
- **Zuordnung `primarycare` ↔ `initial-entry`** (Abschnitt 2.3): Sichtung der Gegenprüfung, sechs Beispiele, nicht klinisch geprüft; 32 Elemente nicht einzeln geprüft.
- **Dauer der Suchläufe** (Abschnitt 5): Angabe des ersten Agenten, nicht nachprüfbar.
- **BPMN 2.0.2 = ISO/IEC 19510:2013:** nicht geprüft; hier nicht verwendet.
- **BPMN4CP:** Inhalt der Veröffentlichungen nicht gelesen; nur Titel, Autoren, Fundstelle und DOI über Crossref bestätigt. Die Publikationsseite der Hochschule war nicht abrufbar.
- **Arbeitszeit einer Person** für die Zuordnung: Schätzung, nicht gemessen.
- **Einordnung von `surveillance`** in den Behandlungsabschnitt: Einschätzung des Agenten.
- **Alle Zuordnungen** in Abschnitt 5: Testergebnisse, nicht klinisch geprüft.
- **Lizenzfrage** zur Übernahme von BPMN-Bezeichnungen: nicht rechtlich geprüft.
- **Ob Editoren IDs beim Bearbeiten erhalten:** nur aus dem Versionsvergleich abgeleitet, nicht am Werkzeug getestet.
- **Das Erweiterungs-Repo für FHIR-Zuordnungen**, das der Synthea-Plan verlinkt, war am 2026-11-28 nicht öffentlich abrufbar und wurde nicht ausgewertet.

## 11 Quellen (Abruf jeweils 2026-11-28)

| Thema | Quelle |
|---|---|
| Pfad-Repo, Stand `v0.6.3-rc.1` | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/tree/v0.6.3-rc.1 |
| Modellübersicht, Herkunft, Verknüpfung der Teilpfade | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.6.3-rc.1/models/README.md |
| Namensschema der Modelle (ADR-0004) | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.6.3-rc.1/docs/decisions/0004-repo-structure-and-model-naming.md |
| Lizenzentscheidung (ADR-0005) | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.6.3-rc.1/docs/decisions/0005-licensing-of-derived-models.md |
| Konventionen, Abschnitt 6 Datenobjekte | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.6.3-rc.1/CONVENTIONS.md |
| Synthea-Plan (Annahme zu `care_process.trigger`) | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/blob/v0.6.3-rc.1/docs/synthea-dataset-generation-plan.md |
| Ummodellierung, ersetzte IDs | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/49 |
| Teilpfad haus- und fachärztliche Routine (Ist-Modell = `initial-entry`) | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/20 · https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/pull/77 |
| Screening-Entwürfe des Katalogs mit BPMN-Verweisen | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/pull/16 · https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/tree/feat/screening-episode-preparation/docs/screening |
| Befunde Nachsorge- und Palliativ-Modell | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/86 · https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway/issues/85 |
| Zenodo, alle Versionen | https://zenodo.org/api/records?q=conceptrecid:20943916&all_versions=true · https://doi.org/10.5281/zenodo.20943916 · https://doi.org/10.5281/zenodo.24285012 |
| BPMN, Versionen | https://www.omg.org/spec/BPMN/ |
| FHIR R4 PlanDefinition | https://hl7.org/fhir/R4/plandefinition-definitions.html |
| FHIR R5 PlanDefinition | https://hl7.org/fhir/R5/plandefinition-definitions.html |
| FHIR, veröffentlichte Versionen | https://hl7.org/fhir/package-list.json |
| CFF-Schema 1.2.0 (Typen in `references`) | https://github.com/citation-file-format/citation-file-format/blob/main/schema.json |
| BPMN4CP (2014) | https://doi.org/10.1109/BIBM.2014.6999261 |
| BPMN4CP Revised (2016) | https://doi.org/10.1109/HICSS.2016.407 |
| Iglesias et al. 2022, BPMN und openEHR Task Planning | https://doi.org/10.2196/29927 · Volltext: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9523526/fullTextXML |
| Beckmann et al. 2023, BPMN und FHIR | https://doi.org/10.3390/info14120649 |
| Terminologie-Erweiterung für BPMN | https://github.com/forschungsgruppe-digital-health/bpmn-extension-medical-terminology |
| ISO 13940:2026 (EVS-Katalog) | https://www.evs.ee/et/iso-13940-2026 |
| ISO 13940, ISO-Seite (nicht abrufbar, HTTP 403) | https://www.iso.org/standard/91284.html |

Katalog-Fundstellen (Commit `fda8c99`): `README.md` Zeilen 3, 13, 28, 44, 46, 56, 262 · `CITATION.cff` Zeilen 11–14, 62, 66 · `schemas/data-element.schema.json` Zeilen 47 (`phase`), 61 (`category`), 194–210 (`care_process`) · `docs/phases-overview.md` Zeilen 7, 48, 75, 102 (Überschriften der vier Phasen) · `docs/howto-add-element.md` Abschnitte C (Versionierung, ab Zeile 204) und D (neue Phase, ab Zeile 227).

Abweichend in der Arbeitskopie vom 2026-11-28: `README.md` Zeile 266 statt 262 · `docs/phases-overview.md` Zeilen 7, 50, 79, 108 · `docs/howto-add-element.md` Abschnitt C ab Zeile 206 (mit dem neuen Absatz zu den stabilen Schlüsseln `uuid` und `name`, Zeilen 224–229), Abschnitt D ab Zeile 236.

## Anhang A — Inventar der zehn Modelle (Tag `v0.6.3-rc.1`)

Erzeugt per Skript aus den `.bpmn`-Dateien. Gelistet sind alle benannten Aufgaben, Teilprozesse, Datenobjekte, Datenspeicher, Gateways und Ereignisse mit ID. Namen stehen wie im Modell, Zeilenumbrüche sind durch Leerzeichen ersetzt; Trennstriche aus dem Editor bleiben stehen. „Ort“ nennt Pool (P) und Lane (L) gemäß der Liste über jeder Tabelle; „in `…`“ heißt: liegt in diesem Teilprozess. Die Bezeichnungen stammen aus dem Pfad-Repo `forschungsgruppe-digital-health/mihub-lung-cancer-pathway`, Tag `v0.6.3-rc.1` (DOI [10.5281/zenodo.24285012](https://doi.org/10.5281/zenodo.24285012)), Lizenz CC BY-SA 4.0. Ob dieser Anhang im Katalog-Repo (CC BY 4.0) liegen darf, ist rechtlich nicht geprüft (Abschnitt 7, Hinweis „Bezeichnungen“; Paket 7).

### A.1 `models/lung-cancer-aftercare-pathway.bpmn`

- Pools: P1 = „Nachsorge (Ambulante Versorgung)“ (`Participant_08m8ex4` → Prozess `Process_1`)
- Lanes: L1 = „Nachsorger (Hausarzt / Niedergelassene Pulmologen / Onkologen)“ (`Lane_0jp9v0c`, 28 Elemente); L2 = „Patient“ (`Lane_0agggag`, 2 Elemente)
- Außerdem: 12 Textannotationen, 4 Gruppen, 38 Sequenzflüsse, 0 Nachrichtenflüsse, 8/11 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 0 `cp:qualityIndicator`, 81 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_1n9pq6v` | Ersten Nachsorge-termin vereinbaren | L2 |  |
| Aufgabe | `Activity_1cqoaw6` | Nachsorge-termin vereinbaren | L1 | ⟶ `DataObjectReference_0vwmu18`, `DataStoreReference_0yy3h2p` |
| Aufgabe | `Activity_10xvgu6` | Patient aufnehmen | L1 | ⟵ `DataObjectReference_1r16uao`, `DataObjectReference_0520907`, `DataObjectReference_0lz1gul`, `DataObjectReference_0zgcm08`, `DataObjectReference_0ii8njk`, `DataStoreReference_0chf8ks` |
| Aufgabe | `Activity_03jenrg` | Rezept ausstellen | L1 | ⟶ `DataObjectReference_0erevob`, `DataStoreReference_0snffl6` |
| Aufgabe | `Activity_07zq8po` | Bildgebung anfordern | L1 | ⟶ `DataObjectReference_0n5pk32` |
| Aufgabe | `Activity_1oo5nju` | Nachsorge-termin vereinbaren | L1 | ⟶ `DataObjectReference_0tn2oma`, `DataStoreReference_0tfbatd` |
| Aufgabe | `Activity_12dmwaz` | Labor- diagnostik anfordern | L1 | ⟶ `DataObjectReference_1oiae21`, `DataStoreReference_19ajse7` |
| Aufgabe | `Activity_1xmk697` | Weiterbe-handlung anordnen | L1 | ⟶ `DataObjectReference_00jrnyu`, `DataObjectReference_0af9xhl` |
| Aufgabe | `Activity_1u0e88d` | Lebensstil-beratung durchführen | L1 |  |
| Aufgabe | `Activity_1qz4zl1` | Risikofaktoren erheben | L1 |  |
| Aufgabe | `Activity_0m3qr65` | Körperliche Untersuchung durchführen | L1 |  |
| Aufgabe | `Activity_0nwl5wt` | Anamnese durchführen | L1 | ⟵ `DataObjectReference_0zgcm08`, `DataObjectReference_0520907` |
| Datenobjekt | `DataObjectReference_0vwmu18` | (Erster) Termin |  |  |
| Datenobjekt | `DataObjectReference_0520907` | Arztbrief mit Vorbefunden (Papier) |  |  |
| Datenobjekt | `DataObjectReference_0lz1gul` | Nachsorgeplan inkl. nächste Vorstellungs-zeitraum (PDF) |  |  |
| Datenobjekt | `DataObjectReference_1r16uao` | Überweisung (Papier) |  |  |
| Datenobjekt | `DataObjectReference_0zgcm08` | Medikationsplan (Papier/QR-Code, ePA/PDF) |  |  |
| Datenobjekt | `DataObjectReference_0erevob` | Rezept (Papier) |  |  |
| Datenobjekt | `DataObjectReference_0n5pk32` | Überweisung Radiologe/ Internist (Papier) |  |  |
| Datenobjekt | `DataObjectReference_1oiae21` | Labor-anforderung |  |  |
| Datenobjekt | `DataObjectReference_00jrnyu` | Überweisung oder Einweisung (Papier) |  |  |
| Datenobjekt | `DataObjectReference_0af9xhl` | Arztbrief inkl. Befunde Bildgebung (Papier) |  |  |
| Datenobjekt | `DataObjectReference_0tn2oma` | (Folge-) Termin |  |  |
| Datenspeicher | `DataStoreReference_0yy3h2p` | Terminbuch- ungssystem |  |  |
| Datenspeicher | `DataObjectReference_0ii8njk` | ePA |  |  |
| Datenspeicher | `DataStoreReference_0chf8ks` | KIM (TI) |  |  |
| Datenspeicher | `DataStoreReference_0snffl6` | eRezept (TI) |  |  |
| Datenspeicher | `DataStoreReference_19ajse7` | LIS |  |  |
| Datenspeicher | `DataStoreReference_0tfbatd` | Terminbuch-ungssystem |  |  |
| Gateway XOR | `Gateway_1wtdudc` | Patient bereits in Nachsorge aufgenommen? | L1 |  |
| Gateway XOR | `Gateway_0cyhyvt` | Weiter- behandlung (Rezidiv, Neubildung) notwendig? | L1 |  |
| Gateway XOR | `Gateway_00xe8zn` | Rezidiv oder Neubildung vorhanden? | L1 |  |
| Gateway XOR | `Gateway_15vcx2u` | Hohes Risiko vorhanden (z.B. aktiver Raucher)? | L1 |  |
| Gateway XOR | `Gateway_06y9iu2` | Aktuelle Dauer der Nachsorge? | L1 |  |
| Start | `Event_0tfriws` | Patient nach kurativer Therapie | L2 |  |
| Zwischenereignis (eintretend) | `Event_1lwreze` | Warten bis Nachsorgetermin | L1 | [timer] |
| Zwischenereignis (eintretend) | `Event_0q69do5` | Wartezeit Nachsorge-intervall | L1 | [timer] |
| Ende | `Event_0efrc83` | Abschluss spezialfachärztliche Nachsorge und Übergang in ausschließlich primärärztliche Versorgung | L1 |  |
| Ende | `Event_1evyaa3` | Screening und Versorgung Langzeitüberlebender | L1 |  |

Ohne Namen, nicht gelistet: 4× Gateway OR, 4× Gateway XOR.

### A.2 `models/lung-cancer-diagnostic-pathway.bpmn`

- Pools: P1 = „Staging“ (`Participant_10yfyq5` → Prozess `Process_1`); P2 = „Hausärztliche Praxis“ (`Participant_1ldw844` → Prozess `Process_0bdppus`); P3 = „Fachärztliche Praxis“ (`Participant_0whntbe` → Prozess `Process_1cffczp`)
- Lanes: keine
- Außerdem: 3 Textannotationen, 0 Gruppen, 8 Sequenzflüsse, 0 Nachrichtenflüsse, 0/1 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 3 `cp:qualityIndicator`, 51 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_10hbg7g` | Bildgebung | P1 |  |
| Aufgabe | `Activity_1tdn0dk` | Pathologie/ Molekularpathologie [LC SoS 8.1] | P1 | ⟶ `DataObjectReference_0nnzpd8` |
| Aufgabe | `Activity_11j60zy` | Mediastinales Staging (z.B. EBUS/EUS, Mediastinoskopie) | P1 / in `Activity_013emyo` |  |
| Aufgabe | `Activity_13fvkvl` | Bildgesteuerte Biopsie (Primärläsion, Metastasen) | P1 / in `Activity_013emyo` |  |
| Aufgabe | `Activity_137xg0a` | Bronchoskopie | P1 / in `Activity_013emyo` |  |
| Aufgabe | `Activity_0g38zlb` | Clinical TNM (cTNM)-Klassifikation und Staging | P1 |  |
| Aufgabe | `Activity_0u7tiem` | Vorbereitung | P1 |  |
| Aufgabe | `Activity_063n77a` | Anamnese | P1 |  |
| Aufgabe | `Activity_0dmkmqr` | Überweisung | P1 |  |
| Teilprozess | `Activity_013emyo` | Diagnosesicherung | P1 |  |
| Datenobjekt | `DataObjectReference_0nnzpd8` | Pathologiebefund | P1 |  |
| Start | `Event_1a8ka9t` | Beginn der Staging-Diagnostik | P1 |  |
| Ende | `Event_0sik5ks` | Ende der Staging-Diagnostik | P1 |  |

Ohne Namen, nicht gelistet: 2× Gateway AND.

### A.3 `models/lung-cancer-initial-entry-pathway.bpmn`

- Pools: P1 = „Überweisende / Allgemeinmedizin / Pulmologie/ Niedergelassene“ (`Participant_18lf0ly` → Prozess `Process_0decs29`); P2 = „Radiologie“ (`Participant_0q88qct` → Prozess `Process_118gy0y`); P3 = „Patient:in“ (`Participant_0dx5hyc` → Prozess `Process_1`)
- Lanes: keine
- Außerdem: 15 Textannotationen, 0 Gruppen, 59 Sequenzflüsse, 15 Nachrichtenflüsse, 5/6 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 0 `cp:qualityIndicator`, 113 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_1p2a6bi` | Anamnese & körperl. Untersuchung durchführen | P1 | ⟶ `DataObjectReference_0ixaunr` |
| Aufgabe | `Activity_0k0i0gr` | Basislabor veranlassen | P1 | ⟶ `DataObjectReference_0g575hh` |
| Aufgabe | `Activity_0wyhje1` | Röntgen-Thorax veranlassen | P1 |  |
| Aufgabe | `Activity_1ty9itk` | Abklärung des Rundherds veranlassen | P1 |  |
| Aufgabe | `Activity_1ty95ns` | Befunde und Überweisung übermitteln | P1 | ⟵ `DataObjectReference_1d9xepu`, `DataObjectReference_0994jjf` |
| Aufgabe | `Activity_05vaiqf` | Rückmeldung weiterleiten | P1 | ⟵ `DataObjectReference_1ks2p84` |
| Aufgabe | `Activity_1htndl9` | Befund / Rückmeldung mit Pat. besprechen | P1 |  |
| Aufgabe | `Activity_1sb446l` | Röntgen Thorax durchführen | P2 |  |
| Aufgabe | `Activity_1xo270x` | Rechtfertigende Indikation (§83 StrlSchG) stellen | P2 |  |
| Aufgabe | `Activity_05a73d3` | Befund erstellen | P2 | ⟶ `DataObjectReference_01m5wx2` |
| Aufgabe | `Activity_11tz00x` | CT durchführen Thorax + Oberbauch (EK 6.4) | P2 | ⟶ `DataObjectReference_07c02km` |
| Aufgabe | `Activity_1vxu103` | Rückmeldung "unauffällig" an Hausarzt übermitteln | P2 | ⟵ `DataObjectReference_140ry3g` |
| Aufgabe | `Activity_07tpu7l` | Pathologische Diagnose-sicherung festlegen (EK 6.37) | P2 |  |
| Aufgabe | `Activity_0cqhior` | Empfehlung Pneumologie / Zentrum ausstellen | P2 | ⟶ `DataObjectReference_0x7xzu2` |
| Aufgabe | `Activity_1flc187` | CT-Verlaufs-kontrollen (3/6-12 bzw. 18-24 Monate) veranlassen | P2 |  |
| Aufgabe | `Activity_1hgoagp` | Aus Kontrolle entlassen | P2 |  |
| Aufgabe | `Activity_0f6eqtv` | Rückmeldung "unauffällig" an Hausarzt übermitteln | P2 | ⟵ `DataObjectReference_1ynxhdl` |
| Aufgabe | `Activity_0067ntm` | Befund mit Pat. besprechen | P2 |  |
| Aufgabe | `Activity_1snw1y2` | Lungenrund-herd bewerten | P2 | ⟶ `DataObjectReference_0h686i5` |
| Aufgabe | `Activity_1j86qnm` | Notaufnahme aufsuchen | P3 |  |
| Aufgabe | `Activity_1ttprm0` | Überweisung in der Radiologie vorlegen | P3 |  |
| Aufgabe | `Activity_176a627` | Zufallsbefund beim Hausarzt vorstellen | P3 |  |
| Aufgabe | `Activity_0sa0zjr` | Hausärztliche Praxis kontaktieren | P3 |  |
| Datenobjekt | `DataObjectReference_0ixaunr` | Anamnesebogen | P1 |  |
| Datenobjekt | `DataObjectReference_0g575hh` | Laborbefund | P1 |  |
| Datenobjekt | `DataObjectReference_1d9xepu` | Befunde (Anamnese, Labor, Radiologie, Medikationsplan) | P1 |  |
| Datenobjekt | `DataObjectReference_0994jjf` | Überweisung | P1 |  |
| Datenobjekt | `DataObjectReference_1ks2p84` | Rückmeldung | P1 |  |
| Datenobjekt | `DataObjectReference_01m5wx2` | Röntgenbefund | P2 |  |
| Datenobjekt | `DataObjectReference_140ry3g` | Röntgenbefund | P2 |  |
| Datenobjekt | `DataObjectReference_07c02km` | CT Befund | P2 |  |
| Datenobjekt | `DataObjectReference_0x7xzu2` | Empfehlung | P2 |  |
| Datenobjekt | `DataObjectReference_1ynxhdl` | CT Befund | P2 |  |
| Datenobjekt | `DataObjectReference_0h686i5` | Rundherd-Bewertung /Risikoeinschätzung | P2 |  |
| Gateway XOR | `Gateway_1rj76cy` | Überweisung erforderlich und gewünscht? | P1 |  |
| Gateway XOR | `Gateway_0lawy3n` | Rundherd vorhanden | P2 |  |
| Gateway XOR | `Gateway_00o6f2o` | Auffälliger Befund? | P2 |  |
| Gateway XOR | `Gateway_03tc0de` | Rundherd vorhanden? | P2 |  |
| Gateway XOR | `Gateway_1volm8e` | Rundherdgröße/ Risiko? | P2 |  |
| Gateway XOR | `Gateway_0zozacf` | Wachstum? | P2 |  |
| Gateway XOR | `Gateway_157abif` | Allgemein-zustand erlaubt Abklärung (EK 6.31) / Patient wünscht weitere Abklärung? | P2 |  |
| Gateway XOR | `Gateway_1cs9nvr` | Notfall / akute Beschwerden? | P3 |  |
| Gateway XOR | `Gateway_13kpg07` | Pat. wünscht weitere Behandlung? | P3 |  |
| Start | `Event_06p0i5e` | Anfrage von Patient:in mit Symptomen erhalten | P1 | [message] |
| Start | `Event_05d77mb` | Zufallsbefund- Meldung erhalten | P1 | [message] |
| Start | `Event_1oidkac` | Rundherd als Zufallsbefund bei Bildgebung aus anderer Indikation erhalten | P2 | [message] |
| Start | `Event_0m6ynjc` | Überweisung erhalten | P2 | [message] |
| Start | `Event_1lj2wra` | Zufallsbefund erhalten | P3 | [message] |
| Start | `Event_064dlw4` | Symptome bemerkt | P3 |  |
| Zwischenereignis (eintretend) | `Event_18dhto9` | Befund / Rückmeldung erhalten | P1 | [message] |
| Zwischenereignis (eintretend) | `Event_19xgx92` | Überweisung erhalten | P3 | [message] |
| Zwischenereignis (eintretend) | `Event_0ymh30y` | Rückmeldung erhalten | P3 | [message] |
| Zwischenereignis (eintretend) | `Event_0asx17v` | Überweisung/ Empfehlung erhalten | P3 | [message] |
| Ende | `Event_1e2ie7t` | Abklärung abgeschlossen | P1 |  |
| Ende | `Event_0p8a4u4` | Keine Diagnostik AZ-bedingt gesendet / Patient lehnt Abklärung ab | P2 | [message] |
| Ende | `Event_10zfw8b` | Abklärung nicht erforderlich gesendet | P2 | [message] |
| Ende | `Event_01i1z7w` | Kontrolle beendet | P2 |  |
| Ende | `Event_0hpzrdv` | Abklärung abgeschlossen | P2 |  |
| Ende | `Event_159bo86` | Abklärung abgeschlossen | P2 |  |
| Ende | `Event_1iu3czl` | Empfehlung übermittelt | P2 |  |
| Ende | `Event_13vosun` | Ins klinische Setting / Lungenzentrum verwiesen | P3 |  |
| Ende | `Event_1xji28j` | Abklärung abgeschlossen/ Versorgung zu Hause (ggf. palliativ) | P3 |  |

Ohne Namen, nicht gelistet: 6× Gateway XOR, 1× Gateway ereignisbasiert.

### A.4 `models/lung-cancer-molecular-tumor-board-pathway.bpmn`

- Pools: P1 = „Molekulares Tumorboard (MTB)“ (`Participant_0phwomt` → Prozess `Process_e2faa7c4-7c7e-4408-82ce-89d081ca8a1b`)
- Lanes: keine
- Außerdem: 7 Textannotationen, 1 Gruppen, 8 Sequenzflüsse, 0 Nachrichtenflüsse, 0/1 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 2 `cp:qualityIndicator`, 60 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_1vtq62m` | (Erst-) Vorstellung im MTB (optional) |  |  |
| Aufgabe | `Activity_010pmlt` | Anforderung einer humangenetischen/molekularpathologischen Analyse |  |  |
| Aufgabe | `Activity_05w6tvq` | Bioinformatische Analyse und Aufbereitung |  |  |
| Aufgabe | `Activity_0n7syw4` | Aufbereitung der Befunde/Berichterstellung |  |  |
| Aufgabe | `Activity_1azhtk5` | Anmeldung des Patienten für das molekulare Tumorboard |  |  |
| Aufgabe | `Activity_1phtl9y` | (Wieder-) Vorstellung im MTB |  | ⟶ `DataObjectReference_0oer6b2` |
| Aufgabe | `Activity_1s1obtx` | Humangenetische Aufklärung |  |  |
| Aufgabe | `Activity_11na49y` | Vorbereitung des Patienten/ Falls |  |  |
| Aufgabe | `Activity_1tpwa8j` | Überweisung/ Übergang Zentren/ Niedergelassene |  |  |
| Aufgabe | `Activity_1kyvkmk` | Befundübermittlung |  |  |
| Datenobjekt | `DataObjectReference_0oer6b2` | Empfehlungen des MTB |  |  |
| Start | `StartEvent_1` | Bestimmte Patienten mit fortgeschrittenen Krebserkrankungen und Patienten mit besonderen genetischen Konstellationen |  |  |
| Zwischenereignis (eintretend) | `Event_0zr1wmc` | Genetische Befunde mit annotierten Varianten |  | [message] |
| Ende | `Event_0cokjfx` | Ende des MTB |  |  |

### A.5 `models/lung-cancer-overarching-pathway.bpmn`

- Pools: P1 = „Vorlage Patientenpfad für Lungenkrebs“ (`Participant_0d4pi4v` → Prozess `Process_1`)
- Lanes: L1 = „TODO: Rollen abbilden“ (`Lane_1coxctp`, 48 Elemente)
- Außerdem: 13 Textannotationen, 7 Gruppen, 58 Sequenzflüsse, 0 Nachrichtenflüsse, 9/5 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 11 `cp:qualityIndicator`, 252 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_08dp53e` | Entlassung | L1 |  |
| Aufgabe | `Activity_09q6006` | Screening (LDCT) | L1 |  |
| Aufgabe | `Activity_1kfbd29` | Patientengespräch (Diagnose-stellung) [LC SoS 2.1.4, 6.1.16] | L1 | ⟵ `DataObjectReference_1r8vt4f`, `DataObjectReference_0eekaxc`, `DataObjectReference_0o96tjc` ⟶ `DataObjectReference_1g4talc` |
| Aufgabe | `Activity_04dz2ib` | Supportive, psychosoziale oder frühe Integration in palliativmedizinische Versorgung | L1 | ⟵ `DataObjectReference_0b01e9a` |
| Aufgabe | `Activity_0d6f9vx` | Rehabilitation (optional) [LC SoS 1.5.3] | L1 |  |
| Aufgabe | `Activity_0j2qg6r` | Postoperatives/ therapeutisches/mitttherapeutisches TB/MTB | L1 |  |
| Aufgabe | `Activity_0sqh02u` | Entlassungsgespräch [LC SoS 1.6.3] | L1 | ⟶ `DataObjectReference_1ya4mlf`, `DataObjectReference_11k7e2c` |
| Aufgabe | `Activity_1lzf9md` | Nachsorge, Follow-up [LC SoS 10.3.2], Surveillance | L1 | ⟵ `DataObjectReference_07lhp7y`, `DataObjectReference_11k7e2c` |
| Aufgabe | `Activity_1o0prcl` | Ende des Follow-up-Gesprächs | L1 |  |
| Aufgabe | `Activity_1ssltri` | Versorgung am Lebensende / Best Supportive Care | L1 | ⟵ `DataObjectReference_1hmfh1b` |
| Aufgabe | `Activity_1bp1ni9` | Einschluss in Klinische Studie | L1 |  |
| Teilprozess | `Activity_1oagskd` | Tumorboard [LC SoS 1.2.3] | L1 | ⟶ `DataObjectReference_0eekaxc` |
| Teilprozess | `Activity_16oze6f` | Staging [LC SoS 2.2] | L1 |  |
| Teilprozess | `Activity_1rdfhgh` | Patientengespräch | L1 | ⟵ `DataObjectReference_0drbyvu` |
| Teilprozess | `Activity_1f73x26` | Molekulares Tumorboard [LC SoS 1.2.4] | L1 | ⟶ `DataObjectReference_1r8vt4f` |
| Teilprozess | `Activity_00jcqor` | Behandlung | L1 | ⟵ `DataObjectReference_1g4talc` |
| Datenobjekt | `DataObjectReference_0eekaxc` | Tumorboard-Protokoll [LC SoS 1.2.2.H], Teilnehmerliste [LC SoS 1.2.2.B], strukturierter Versorgungsplan für Patienten mit begrenzter Lebenserwartung [LC SoS 1.2.3.C] |  |  |
| Datenobjekt | `DataObjectReference_1r8vt4f` | Empfehlungen des MTB |  |  |
| Datenobjekt | `DataObjectReference_1g4talc` | Behandlungsplan |  |  |
| Datenobjekt | `DataObjectReference_0o96tjc` | Patienteninformationsmaterialien (z. B. zur Raucherentwöhnung) |  |  |
| Datenobjekt | `DataObjectReference_0drbyvu` | Patienteninformationsmaterialien (z. B. zur Raucherentwöhnung) |  |  |
| Datenobjekt | `DataObjectReference_07lhp7y` | Nationale Leitlinien zur Nachsorge bei Lungenkrebs |  |  |
| Datenobjekt | `DataObjectReference_0b01e9a` | Strukturierter Versorgungsplan [LC SoS 1.2.3.C] |  |  |
| Datenobjekt | `DataObjectReference_1hmfh1b` | Strukturierter Versorgungsplan [LC SoS 1.2.3.C] |  |  |
| Datenobjekt | `DataObjectReference_11k7e2c` | Nachsorgeplan |  |  |
| Datenobjekt | `DataObjectReference_1ya4mlf` | Entlassungsdokumentation [LC SoS 1.6.4] |  |  |
| Gateway XOR | `Gateway_15a3cdo` | Leitlinienbasierte Behandlungsoptionen ausgeschöpft? | L1 |  |
| Gateway XOR | `Gateway_010d40p` | Bildgebung erforderlich? | L1 |  |
| Gateway XOR | `Gateway_0gpo9ms` | Weitere Diagnostik erforderlich? | L1 |  |
| Gateway XOR | `Gateway_0dy45pb` | Ende der Therapie? | L1 |  |
| Gateway XOR | `Gateway_121hc5t` | Mit Nachsorge fortfahren? | L1 |  |
| Start | `Event_0ae2j6h` | Patient mit histologisch gesichertem Lungenkrebs | L1 |  |
| Start | `Event_0tdpt7a` | Patient mit Symptomen | L1 |  |
| Start | `Event_0lk7fnw` | Personen mit hohem Risiko für Lungenkrebs | L1 |  |
| Start | `Event_05n66xb` | Zeit bis zur Mitteilung der Diagnose: < 1 Woche [LC SoS 2.1.5] |  |  |
| Zwischenereignis (eintretend) | `Event_06iq4pa` | Wartezeit auf einen Termin < 2 Wochen, Notfallsprechstunde täglich möglich [LC SoS 2.1.3] | L1 | [timer] |
| Zwischenereignis (eintretend) | `Event_0bfbqw9` | Ende der Nachsorge | L1 | [timer] |
| Zwischenereignis (eintretend) | `Event_0wy6prt` | Verdacht auf Sekundärmetastasen ODER Rezidiv | L1 | [conditional] |
| Zwischenereignis (eintretend) | `Event_1884p82` | Zeit bis zur Mitteilung der Diagnose: < 1 Woche [LC SoS 2.1.5] |  | [timer] |
| Zwischenereignis (eintretend) | `Event_0t8i28j` | Zeit bis zur Mitteilung der Diagnose: < 1 Woche [LC SoS 2.1.5] |  | [timer] |
| Zwischenereignis (auslösend) | `Event_1m37doe` | Person mit positivem Lungenkrebs-Screeningbefund | L1 |  |
| Zwischenereignis (auslösend) | `Event_0prcubq` | Zeit bis zur Mitteilung der Diagnose: < 1 Woche [LC SoS 2.1.5] | L1 |  |
| Zwischenereignis (auslösend) | `Event_0ob48r7` | Überweisung an das molekulare Tumorboard | L1 |  |
| Zwischenereignis (auslösend) | `Event_0i29fxn` | Therapieentscheidung (Shared Decision Making) | L1 |  |
| Zwischenereignis (auslösend) | `Event_1e1jmpd` | Ende der Rehabilitation | L1 |  |
| Zwischenereignis (auslösend) | `Event_17wlt3t` | Ende der supportiven Versorgung | L1 |  |
| Zwischenereignis (auslösend) | `Event_0a4ewoa` | Ende der Therapie | L1 |  |
| Ende | `Event_1obsuyc` | Ende der Versorgung | L1 |  |

Ohne Namen, nicht gelistet: 10× Gateway XOR, 1× Start, 2× Gateway AND, 1× Gateway ereignisbasiert.

### A.6 `models/lung-cancer-palliative-care-pathway.bpmn`

- Pools: P1 = „Primärbehandelnde Einrichtungen“ (`Participant_0uio2ad` → Prozess `Process_1`)
- Lanes: L1 = „Primärbehandelnde (Hausarzt / Onkologe) mit palliativmedizinischer Grundausbildung, Zusatzqualifikation oder Hauptberufstätigkeit)“ (`Lane_08ibiar`, 18 Elemente); L2 = „Onkologe / Pneumologe“ (`Lane_0kc1xsd`, 6 Elemente); L3 = „ohne Namen“ (`Lane_0og0dqf`, 15 Elemente)
- Außerdem: 21 Textannotationen, 0 Gruppen, 71 Sequenzflüsse, 0 Nachrichtenflüsse, 0/0 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 0 `cp:qualityIndicator`, 63 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_0m7do34` | Konsil, Zweitmeinung, Screening | L3 |  |
| Aufgabe | `Activity_0r2vr4b` | Evaluation des Schweregrads | L3 |  |
| Aufgabe | `Activity_0b92egj` | kausale Therapie | L3 |  |
| Aufgabe | `Activity_0xgj40h` | sympto-matische Linderung laut Leitlinie | L3 |  |
| Aufgabe | `Activity_000j8qd` | Alternative Therapien laut Leitlinie | L3 |  |
| Aufgabe | `Activity_1524ffr` | Übergabe an SAPV, Hospitz,.. Entlassung | L3 |  |
| Aufgabe | `Activity_00a22ir` | Verbleibt auf Station | L3 |  |
| Aufgabe | `Activity_143tnjo` | Sterbephase | L3 |  |
| Aufgabe | `Activity_10yl8cq` | Start der palliativen Komplex-behandlung | L3 |  |
| Aufgabe | `Activity_16dcpgg` | Anbebot von Palliativ-beratung und -versorgung | L2 |  |
| Aufgabe | `Activity_063e0pm` | Symptom- und Bedürfnis- erhebung | L1 |  |
| Aufgabe | `Activity_1s9kslt` | Komplexität einstufen | L1 |  |
| Aufgabe | `Activity_1w4tfno` | Symptom-management | in `Activity_1pdo86s` |  |
| Aufgabe | `Activity_16z3mse` | Therapie-planung und -durchführung | in `Activity_1pdo86s` |  |
| Aufgabe | `Activity_0ee5z57` | Voraus-schauende Versorgungs-planung (ACP) | in `Activity_1pdo86s` |  |
| Aufgabe | `Activity_0p33whs` | Behandlungs-koordination | in `Activity_1pdo86s` |  |
| Aufgabe | `Activity_0opq8yz` | Partizipative Therapieziel-findung und -dokumentation | in `Activity_1pdo86s` |  |
| Aufgabe | `Activity_0lx1jnv` | Unterstützung der Primär-behandelnden | in `Activity_1fi72u5` |  |
| Aufgabe | `Activity_0kalheo` | Multiprofes-sionelle Fall-bewertung und -dokumentation | in `Activity_1fi72u5` |  |
| Aufgabe | `Activity_1f90xef` | Angebot externer Supervision | in `Activity_1fi72u5` |  |
| Aufgabe | `Activity_0s7p9sh` | Moderation einer differenzierten Therapieziel-findung | L1 |  |
| Aufgabe | `Activity_1up0hvk` | Diagnostizieren der Sterbephase | L1 |  |
| Aufgabe | `Activity_0haziaj` | Mitbegleitung in der Sterbephase | in `Activity_0tjmwl0` |  |
| Aufgabe | `Activity_0kb6pyj` | Rituale des Abschied-nehmens und Erinnerns | in `Activity_0tjmwl0` |  |
| Aufgabe | `Activity_1sfuou5` | Vermittlung von Trauer-begleitung | in `Activity_0tjmwl0` |  |
| Aufgabe | `Activity_1hlcylz` | Betreuung mit 24-Stunden-Bereitschaft | in `Activity_0tjmwl0` |  |
| Teilprozess | `Activity_1pdo86s` | Palliativmedizinische Basisversorgung | L1 |  |
| Teilprozess | `Activity_1fi72u5` | Palliativmedizinische Beratung | L1 |  |
| Teilprozess | `Activity_0tjmwl0` | Sterbephase | L1 |  |
| Gateway XOR | `Gateway_1u7tkwc` | kausale Therapie möglich? | L3 |  |
| Gateway XOR | `Gateway_1yti5bo` | Entlassung möglich? | L3 |  |
| Gateway XOR | `Gateway_1d40pgg` | Patient nimmt Angebot an? | L2 |  |
| Gateway XOR | `Gateway_1c13kir` | Einbeziehung APV und/oder SPV indiziert? | L1 |  |
| Gateway XOR | `Gateway_1digeuf` | Unterstützung der Primär-behandelnden notwendig? | L1 |  |
| Gateway XOR | `Gateway_1g9nffv` | Sterbephase eingetreten? | L1 |  |
| Gateway OR | `Gateway_17axhj6` | Komplexität der Gesamt-situation? | L1 |  |
| Start | `Event_1p7m63o` | Patient mit gesicherter Lungenkrebs-diagnose, palliativ/nicht-heilbar | L2 |  |
| Start | `Event_1nb0ueo` | Patient palliativ/nicht-helibar, beliebige Komplexitäts-einstufung | in `Activity_1pdo86s` |  |
| Start | `Event_13n65kq` | Primär-behandelnde mit Unterstützungs-bedarf | in `Activity_1fi72u5` |  |
| Zwischenereignis (eintretend) | `Event_194zc8s` | Innerhalb der ersten 2 Monate | L2 | [timer] |
| Zwischenereignis (eintretend) | `Event_0iasulb` | Re-Evaluation | L1 | [link] |
| Zwischenereignis (eintretend) | `Event_11tjyob` | Warten bis zum nächsten Kontakt | L2 | [timer] |
| Zwischenereignis (auslösend) | `Event_0ls3its` | Re-evaluation | L1 | [link] |
| Zwischenereignis (auslösend) | `Event_18omkx1` | Re-evaluation | L1 | [link] |
| Zwischenereignis (auslösend) | `Event_1hsljzi` | Re-Evaluation | L1 | [link] |
| Ende | `Event_14oxtwj` | Hospiz, Pflegeeinrichtung, nach Hause oder Tod | L3 |  |
| Ende | `Event_1bkbxdn` | Versorgungs-zyklus abgeschlossen | in `Activity_1pdo86s` |  |
| Ende | `Event_067mag1` | Kein Unterstützungs-bedarf | in `Activity_1fi72u5` |  |
| Ende | `Event_1ccabc5` | Tod des Patienten | L1 |  |

Ohne Namen, nicht gelistet: 2× Start, 3× Gateway AND, 2× Gateway XOR, 6× Gateway OR, 1× Ende.

### A.7 `models/lung-cancer-patient-consultation-pathway.bpmn`

- Pools: P1 = „Patientengespräch“ (`Participant_10yfyq5` → Prozess `Process_1`); P2 = „Hausärztliche Praxis“ (`Participant_0z1xlve` → Prozess `Process_168oe6g`); P3 = „Fachärztliche Praxis“ (`Participant_1yg7swr` → Prozess `Process_0emc66x`)
- Lanes: keine
- Außerdem: 5 Textannotationen, 0 Gruppen, 10 Sequenzflüsse, 0 Nachrichtenflüsse, 0/0 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 0 `cp:qualityIndicator`, 29 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_0qyawac` | Allgemeine Diagnostik | P1 |  |
| Aufgabe | `Activity_17aq5q2` | Anamnese | P1 |  |
| Aufgabe | `Activity_05dte7n` | Patienteninformation (insb. Raucherentwöhnung) [LC SoS 1.6.2] | P1 |  |
| Aufgabe | `Activity_0ra0q8s` | Laboruntersuchung | P1 |  |
| Aufgabe | `Activity_1pu2w4r` | Vorbereitung | P1 |  |
| Aufgabe | `Activity_0yi83ia` | Überweisung | P1 |  |
| Start | `Event_0wmvigt` | Termin für das Patientengespräch | P1 | [timer] |
| Ende | `Event_1mba99f` | Ende des Patientengesprächs | P1 |  |

Ohne Namen, nicht gelistet: 2× Gateway AND.

### A.8 `models/lung-cancer-screening-pathway.bpmn`

- Pools: P1 = „Versicherte / Zu untersuchende Person“ (`Participant_05x1big` → Prozess `Process_0zf2amb`); P2 = „Arbeitsmedizin / Allgemeinmedizin / Innere Medizin“ (`Participant_00hsnkf` → Prozess `Process_0eh0c9q`); P3 = „Radiologische Praxis / Klinik“ (`Participant_137upzq` → Prozess `Process_04zhnpp`)
- Lanes: L1 = „Erstbefunder (Radiologe)“ (`Lane_1nxn6lf`, 17 Elemente); L2 = „Zweitbefunder (Radiologe)“ (`Lane_140qs11`, 8 Elemente)
- Außerdem: 21 Textannotationen, 0 Gruppen, 63 Sequenzflüsse, 9 Nachrichtenflüsse, 4/9 Datenassoziationen (Eingang/Ausgang), 17 `documentation`, 0 `cp:qualityIndicator`, 134 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_00yhsqy` | Arztpraxis kontaktieren | P1 |  |
| Aufgabe | `Activity_0io1wvp` | Befundbericht besprechen und Entscheidung treffen | P1 |  |
| Aufgabe | `Activity_16eirv7` | Überweisung der Radiologie vorlegen | P1 | ⟵ `DataObjectReference_08mj50z` |
| Aufgabe | `Activity_0f2lkuk` | Über Rauchentwöhnungsprogramm aufklären | P2 |  |
| Aufgabe | `Activity_0ya2ob0` | Zulässigkeitsvoraussetzungen prüfen (§2) | P2 |  |
| Aufgabe | `Activity_0o694d5` | Versicherte Person zu LKS auffordern | P2 |  |
| Aufgabe | `Activity_0e82ewp` | Aufklärungsgespräch (§2 Abs.1 Nr.4) | P2 |  |
| Aufgabe | `Activity_0ben6cb` | Termin und Ergebnis dokumentieren | P2 |  |
| Aufgabe | `Activity_1ta6sej` | Rückmeldung mit Versichertem besprechen | P2 |  |
| Aufgabe | `Activity_17m122u` | Überweisung und Bericht übermitteln | P2 |  |
| Aufgabe | `Activity_1npn3bx` | Bericht erstellen (§2 Abs.1 Nr.3) | P2 | ⟶ `DataObjectReference_07wjx8v` |
| Aufgabe | `Activity_1w6kqds` | Einwilligung zur Befundübermittlung einholen | P2 |  |
| Aufgabe | `Activity_0pzxtmn` | Überweisung ausstellen | P2 | ⟶ `DataObjectReference_1lxykdr` |
| Aufgabe | `Activity_0mx6d87` | Zweitbefundung mit CAD-Software (§5 Abs.2) durchführen | P3 / L2 | ⟶ `DataStoreReference_0sls43b` |
| Aufgabe | `Activity_1ww2vbt` | Zweitbefundung ohne CAD (§5 Abs.2) durchführen | P3 / L2 | ⟵ `DataObjectReference_bildbefund` ⟶ `DataStoreReference_0sls43b` |
| Aufgabe | `Activity_1rsqdi6` | Zweitbefundung anordnen (§5 Abs.2) | P3 / L1 |  |
| Aufgabe | `Activity_1mvivag` | Erstbefundung mit CAD-Software (§5 Abs.1) durchführen | P3 / L1 | ⟶ `DataStoreReference_10mkbcy` |
| Aufgabe | `Activity_1tdikdp` | Erstbefundung ohne CAD-Software (§5 Abs.1) durchführen | P3 / L1 | ⟶ `DataStoreReference_10mkbcy` |
| Aufgabe | `Activity_12qrin2` | Niedrigdosis-CT durchführen (§4, §5) | P3 / L1 | ⟶ `DataStoreReference_10mkbcy`, `DataObjectReference_bildbefund` |
| Aufgabe | `Activity_1uptzny` | Aufklärung Niedrigdosis-CT durchführen | P3 / L1 |  |
| Aufgabe | `Activity_07i9gmj` | Empfehlung für (Zeitpunkt der) nächsten Untersuchung abgeben (§5 Abs.3) | P3 / L2 |  |
| Aufgabe | `Activity_0es6xoa` | Klinische Abklärung einleiten | P3 / L2 |  |
| Aufgabe | `Activity_14vmlwn` | Qualitätsdaten erheben und dokumentieren (§7) | P3 / L1 |  |
| Aufgabe | `Activity_12ef5s1` | Rückmeldung übermitteln | P3 / L1 | ⟵ `DataObjectReference_0l2c9b0` |
| Aufgabe | `Activity_0gyncma` | Gemeinsame Beurteilung vornehmen (§5 Abs.3) | P3 / L2 | ⟶ `DataObjectReference_0bn2m5b` |
| Aufgabe | `Activity_10riunt` | Gemeinsame Beurteilung vornehmen (§5 Abs.3) | P3 / L1 |  |
| Aufgabe | `Activity_0l9ecr6` | Rechtfertigende Indikation stellen und Voruntersuchung prüfen (§3 und §4 Abs.2) | P3 / L1 |  |
| Aufgabe | `Activity_1rd4qnc` | Bericht lesen und Zulässigkeit prüfen | P3 / L1 | ⟵ `DataObjectReference_0hhqu1h` |
| Datenobjekt | `DataObjectReference_08mj50z` | Überweisung | P1 |  |
| Datenobjekt | `DataObjectReference_07wjx8v` | Bericht gem. §2 Abs.1 Nr.3 PDF | P2 |  |
| Datenobjekt | `DataObjectReference_1lxykdr` | Überweisung | P2 |  |
| Datenobjekt | `DataObjectReference_bildbefund` | Bilddaten | P3 |  |
| Datenobjekt | `DataObjectReference_0l2c9b0` | Rückmeldung Radiologie | P3 |  |
| Datenobjekt | `DataObjectReference_0bn2m5b` | Beurteilung | P3 |  |
| Datenobjekt | `DataObjectReference_0hhqu1h` | Bericht gem. §2 Abs.1 Nr.3 PDF | P3 |  |
| Datenspeicher | `DataStoreReference_10mkbcy` | PACS | P3 |  |
| Datenspeicher | `DataStoreReference_0sls43b` | PACS | P3 |  |
| Gateway XOR | `Gateway_1dj77wn` | Behandlung fortsetzen | P1 |  |
| Gateway XOR | `Gateway_1whuu15` | Voraussetzungen erfüllt? | P2 |  |
| Gateway XOR | `Gateway_17aqk72` | Versicherte Person möchte teilnehmen? | P2 |  |
| Gateway XOR | `Gateway_0mk0bmb` | Kontroll- oder abklärungsbedürftiger Befund? | P3 / L1 |  |
| Gateway XOR | `Gateway_0jgpvd3` | Teilnahme durch Versicherte bestätigt? | P3 / L1 |  |
| Gateway XOR | `Gateway_0ofbhg1` | Anforderungen erfüllt? | P3 / L1 |  |
| Gateway XOR | `Gateway_1g1kn3s` | Zusammenführung Ergebnispfade | P3 / L1 |  |
| Gateway XOR | `Gateway_10udrva` | Befund kategorie? | P3 / L2 |  |
| Start | `Event_1hd295c` | Aus Eigeninitiative an LKS interessiert | P1 |  |
| Start | `Event_0qh7lu0` | Aufforderung zum LKS erhalten | P1 | [message] |
| Start | `Event_1d2c01e` | Anfrage erhalten | P2 | [message] |
| Start | `Event_1uilxb6` | Person mit Risikofaktoren identifiziert | P2 |  |
| Start | `Event_11h9bwq` | Überweisung erhalten | P3 / L1 | [message] |
| Zwischenereignis (eintretend) | `Event_1w13vdp` | Rückmeldung der Radiologie eingegangen | P1 | [message] |
| Zwischenereignis (eintretend) | `Event_1hwpffc` | Überweisung und Bericht eingegangen | P1 | [message] |
| Zwischenereignis (eintretend) | `Event_0i87qsx` | Rückmeldung erhalten | P1 | [message] |
| Zwischenereignis (eintretend) | `Event_13jgib0` | Rückmeldung der Radiologie eingegangen | P2 | [message] |
| Ende | `Event_1fjvvjs` | Screeningzyklus beendet (ggf. nach 12 Monaten wiederholen) | P1 |  |
| Ende | `Event_0nesy5q` | Überweisung zur weiteren Behandlung wird nachgegangen | P1 |  |
| Ende | `Event_11uljw2` | Keine Teilnahme | P1 |  |
| Ende | `Event_0rhy6wb` | Teilnahme nicht möglich | P2 | [message] |
| Ende | `Event_1u8i3oa` | Aufforderung versendet | P2 | [message] |
| Ende | `Event_0z2esy1` | Beratung abgeschlossen | P2 |  |
| Ende | `Event_0f7oq7d` | Keine Teilnahme (Entscheidung dokumentiert) | P2 | [message] |
| Ende | `Event_10ae0lt` | Screeningfall abgeschlossen | P3 / L1 |  |

Ohne Namen, nicht gelistet: 2× Gateway XOR, 1× Gateway ereignisbasiert, 4× Gateway AND.

### A.9 `models/lung-cancer-treatment-pathway.bpmn`

- Pools: P1 = „Behandlung“ (`Participant_07gxczs` → Prozess `Process_1`)
- Lanes: keine
- Außerdem: 3 Textannotationen, 0 Gruppen, 12 Sequenzflüsse, 0 Nachrichtenflüsse, 5/0 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 16 `cp:qualityIndicator`, 104 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_1vyn60u` | Versorgung am Lebensende / Best Supportive Care |  | ⟵ `DataObjectReference_0m7dszd` |
| Aufgabe | `Activity_1mvnvbc` | Sonstige Therapie |  | ⟵ `DataObjectReference_0m7dszd` |
| Aufgabe | `Activity_0vb4x4m` | Radio(chemo)therapie [LC SoS 6.1] |  | ⟵ `DataObjectReference_0m7dszd` |
| Aufgabe | `Activity_1fc895b` | Systemtherapie [LC SoS 6.1] |  | ⟵ `DataObjectReference_0m7dszd` |
| Aufgabe | `Activity_1tnk1np` | Chirurgie [LC SoS 5.1] |  | ⟵ `DataObjectReference_0m7dszd` |
| Datenobjekt | `DataObjectReference_0m7dszd` | Behandlungsplan |  |  |
| Start | `Event_0g57y3w` | Beginn der Behandlungsphase |  |  |
| Ende | `Event_1462a1h` | Ende der Behandlungsphase |  |  |

Ohne Namen, nicht gelistet: 2× Gateway OR.

### A.10 `models/lung-cancer-tumor-board-pathway.bpmn`

- Pools: P1 = „Tumorboard (TB)“ (`Participant_1qylwsq` → Prozess `Process_e2faa7c4-7c7e-4408-82ce-89d081ca8a1b`)
- Lanes: keine
- Außerdem: 5 Textannotationen, 0 Gruppen, 4 Sequenzflüsse, 0 Nachrichtenflüsse, 1/1 Datenassoziationen (Eingang/Ausgang), 0 `documentation`, 2 `cp:qualityIndicator`, 44 `i18n:translation`.

| Typ | ID | Name (wie im Modell) | Ort | Daten / Ereignistyp |
|---|---|---|---|---|
| Aufgabe | `Activity_1azhtk5` | Anmeldung des Patienten für das Tumorboard |  | ⟵ `DataObjectReference_1mlu0z0` |
| Aufgabe | `Activity_1e4jmjc` | Vorstellung im Tumorboard (Behandlungsplan) |  | ⟶ `DataObjectReference_1h9sxia` |
| Aufgabe | `Activity_1phtl9y` | Vorbereitung des Tumorboards [LC SoS 1.2.3.C] |  |  |
| Aufgabe | `Activity_0yme8s3` | Durchführung |  |  |
| Aufgabe | `Activity_0k6eg9w` | Beschlussfassung und Protokollierung |  |  |
| Aufgabe | `Activity_1gux0yr` | Angemeldete Patienten/ Fälle sichten |  |  |
| Aufgabe | `Activity_09vqotg` | PACS Bilder einlesen |  |  |
| Aufgabe | `Activity_07zzmzl` | Fachabteilungen einladen |  |  |
| Datenobjekt | `DataObjectReference_1mlu0z0` | Patienten- und Diagnostikdaten |  |  |
| Datenobjekt | `DataObjectReference_1h9sxia` | Tumorboard-Protokoll inkl. interdisziplinärem Behandlungsplan [LC SoS 1.2.3.F/H], Teilnehmerliste [LC SoS 1.2.3.B] |  |  |
| Start | `StartEvent_1` | Therapeutische oder diagnostische Fragestellung für den Patienten |  |  |
| Ende | `Event_1gjnvno` | Ende des Tumorboards |  |  |

## Anhang B — Erste Sichtung `followup` gegen das Nachsorge-Modell (Entwurf, ungeprüft)

Einschätzung des Agenten anhand von Bezeichnung, Definition und `trigger` der 34 Elemente und der Namen und Annotationen im Modell `lung-cancer-aftercare-pathway.bpmn` (Tag `v0.6.3-rc.1`). Keine klinische Prüfung, keine Festlegung. Jede Zeile braucht die Zustimmung der Maintainer:in je Datenelement, bevor sie übernommen wird.

| BPMN-Element | Typ | Naheliegende Elemente der Phase `followup` | Vorgeschlagene Beziehung |
|---|---|---|---|
| „Ersten Nachsorge-termin vereinbaren“ (`Activity_1n9pq6v`, Lane Patient) und „Nachsorge-termin vereinbaren“ (`Activity_1cqoaw6`); Datenobjekt „(Erster) Termin“ (`DataObjectReference_0vwmu18`) | Aufgabe, Datenobjekt | `firstFollowUpVisitDate` | `captured-at` |
| „Nachsorge-termin vereinbaren“ (`Activity_1oo5nju`); Datenobjekt „(Folge-) Termin“ (`DataObjectReference_0tn2oma`) | Aufgabe, Datenobjekt | `followUpVisitDate` | `captured-at` |
| „Wartezeit Nachsorge-intervall“ (`Event_0q69do5`) | Timer-Ereignis | `followUpInterval` | `captured-at` (Intervall steuert das Ereignis) |
| Datenobjekt „Nachsorgeplan inkl. nächste Vorstellungs-zeitraum (PDF)“ (`DataObjectReference_0lz1gul`) | Datenobjekt | `structuredFollowUpPlan`, `followUpInterval` | `contained-in` |
| Datenobjekt „Arztbrief mit Vorbefunden (Papier)“ (`DataObjectReference_0520907`) | Datenobjekt | `curativeTreatmentModality` | `contained-in` |
| „Anamnese durchführen“ (`Activity_0nwl5wt`) | Aufgabe | `followUpHistoryFinding`, `postTherapyComplication` | `captured-at` |
| „Körperliche Untersuchung durchführen“ (`Activity_0m3qr65`) | Aufgabe | `physicalExaminationFinding`, `ecogPerformanceStatus` (unsicher) | `captured-at` |
| „Risikofaktoren erheben“ (`Activity_1qz4zl1`); Gateway „Hohes Risiko vorhanden (z.B. aktiver Raucher)?“ (`Gateway_15vcx2u`) | Aufgabe, Gateway | `smokingStatus` | `captured-at`, `decision-input` |
| „Lebensstil-beratung durchführen“ (`Activity_1u0e88d`) | Aufgabe | `tobaccoCessationCounselling` | `captured-at` |
| „Labor- diagnostik anfordern“ (`Activity_12dmwaz`) | Aufgabe | `laboratoryTestFollowUp` | `captured-at` |
| „Bildgebung anfordern“ (`Activity_07zq8po`) | Aufgabe | `ctThoraxScan`, `chestXRayFollowUp`, `abdominalUltrasoundFollowUp`, `ctAbdomenFollowUp`, `brainMriHighRisk`, `petCtFollowUp` | `captured-at` (nur Anforderung modelliert) |
| Gateway „Rezidiv oder Neubildung vorhanden?“ (`Gateway_00xe8zn`) | Gateway | `recurrenceOrSecondPrimary` | `decision-input` |
| Gateway „Weiter- behandlung (Rezidiv, Neubildung) notwendig?“ (`Gateway_0cyhyvt`); „Weiterbe-handlung anordnen“ (`Activity_1xmk697`) | Gateway, Aufgabe | `curativeRecurrencePotential` | `decision-input` |
| Gateway „Aktuelle Dauer der Nachsorge?“ (`Gateway_06y9iu2`); Ende „Screening und Versorgung Langzeitüberlebender“ (`Event_1evyaa3`) | Gateway, Endereignis | `screeningProgramEnrolment` | `decision-input` |
| Ende „Abschluss spezialfachärztliche Nachsorge und Übergang in ausschließlich primärärztliche Versorgung“ (`Event_0efrc83`) | Endereignis | `survivorshipCarePlan` | `captured-at` |
| „Rezept ausstellen“ (`Activity_03jenrg`), „Patient aufnehmen“ (`Activity_10xvgu6`) | Aufgabe | kein `followup`-Element (für „Patient aufnehmen“ kommen `primarycare`-Elemente in Frage, z. B. `currentMedicationPlan`, `referralOrder`) | — |
| kein eigener Schritt im Modell | — | `pulmonaryFunctionTest`, `fev1PercentPredicted`, `dlcoPercentPredicted`, `bronchoscopyFollowUp`, `ctThoraxFinding`, `brainMriFinding`, `brainMetastasisRiskProfile`, `prophylacticCranialIrradiationStatus`, `distressThermometerScore`, `psychoOncologyReferral`, `rehabilitationAndSocialCounselling`, `rehabilitationMeasure` | „im Modell nicht abgebildet“ |

Zählung: 22 Elemente mit Anker, 12 ohne eigenen Schritt, zusammen 34.

## Änderungen der Gegenprüfung

Stand 2026-11-28. Ein zweiter KI-Agent hat das Dokument geprüft. Vorgehen: Modelle aller 18 Branches und 10 Tags über die GitHub-API abgerufen (24 verschiedene Modelldateien, Inhalte per Blob-Hash gegengeprüft), mit eigenen Skripten ausgezählt; die 112 YAMLs neu ausgewertet; alle externen Quellen neu abgerufen. Keine Person hat die Gegenprüfung geprüft.

**Unverändert bestätigt:**

- Alle Zahlen der Tabelle in 2.2, die fünf Zeilen zur ID-Stabilität in 2.5 und die Katalog-Auswertung in Abschnitt 3.
- Anhang A: 315 benannte Elemente stimmen in ID, Name, Typ, Ort und Datenassoziationen mit den Modelldateien überein.
- Zenodo (9 Versionen, DOIs, Typ, Lizenz), Crossref-Angaben der vier Publikationen, CFF-Schema, FHIR R4 und R5, OMG-Seite zu BPMN.
- Die zitierten Zeilen in README, CITATION.cff, Schema und Anleitung des Katalogs sowie in README, Synthea-Plan, REUSE.toml und ADR-0005 des Pfad-Repos.

**Korrigiert:**

| # | Stelle | Vorher | Jetzt | Beleg |
|--:|---|---|---|---|
| 1 | Abschnitt 1 Nr. 2; 2.3; 2.4; 4.1; 8.1 | Zu Issue #20 („allgemeine haus- und fachärztliche Routine“) gebe es keine Modelldatei; für `primarycare` gebe es auf keinem Branch ein Modell. | Der Ist-Teilpfad aus Issue #20 ist `lung-cancer-initial-entry-pathway` auf `main`. Für `primarycare` gibt es kein Modell gleichen Zuschnitts, aber hausärztliche Schritte in `initial-entry`. | Pfad-Repo Issue #20 (abgehakte Punkte, Kommentar vom 2026-11-17), Pull Request #77 |
| 2 | Abschnitt 1 Nr. 3; 8.1 | Acht Modelle hätten „keine Entsprechung im Katalog“; README-Vorschlag: der Katalog enthalte dafür „noch keine Datenelemente“. | Acht Modelle haben keine eigene Phase. Einzelne `primarycare`-Elemente gehören in diese Abschnitte. Der alte Satz widersprach Abschnitt 4.1. | Abschnitt 4.1; `tnmStage`, `tumorBoardDecision` |
| 3 | 2.5 | „Sechs IDs kommen in mehreren Dateien vor.“ | Sechs unter Prozessen, Pools und Knoten; 20 über alle Elemente mit ID. | eigene Auszählung |
| 4 | 5, Ergebnis | Drei der acht eindeutigen Fälle hingen an „keiner“ Aufgabe; ein Task-Feld würde sie „verlieren“. | Nur Nr. 5 hat gar keine Aufgabe. Nr. 3 und 11 hängen über Datenassoziationen an „Patient aufnehmen“; ein Task-Feld bildet sie ungenau ab. | Datenassoziationen im Nachsorge-Modell |
| 5 | 5, Nr. 2, 9, 11, 12 | — | Wortlaut zu Nr. 2 präzisiert (Annotationen; „Rauchanamnese“). Zweite Treffer bei Nr. 11 (`initial-entry`) und Nr. 12 (`overarching`) ergänzt. Bei Nr. 9 die Aufgabe `Activity_0j2qg6r` ergänzt. | Modelldateien |
| 6 | 2.6 | Qualitätsindikatoren hätten „keinen Verweis auf Datenelemente“. | Jeder verweist über `dataObjectRef` auf ein BPMN-Datenobjekt, keiner auf den Katalog. | `tools/moddle/bpmn4cp.json`, Modelldateien |
| 7 | 4.3 | PVS und KIS seien „im BPMN“ keine Datenspeicher. | Gilt für `main`. Das unveröffentlichte Diagnostik-Modell hat Datenspeicher „KIS“ und „Tumordokumentationssystem“. | Branch `refinement/update-diagnostic-staging` |
| 8 | 6; 10; 11 | ISO 13940:2026 „nicht bestätigt“. | Ausgabe über den EVS-Katalog bestätigt (gültig ab 2026-08-03). Nicht bestätigt bleiben „zweite Ausgabe“ und „ersetzt 2015“. | https://www.evs.ee/et/iso-13940-2026 |
| 9 | 6 | Iglesias et al.: BPMN „habe keine eingebaute Datenintegration“. | Wortlaut an den Artikel angepasst (Tabelle 1: „N/A, uses UML“; Task Planning „indirekt“ über „capture data set“). | Volltext über Europe PMC |
| 10 | 2.2 | Externer Arbeitsbereich „anmeldepflichtig“ als eigene Feststellung. | Als Angabe des Pfad-Repos gekennzeichnet, nicht selbst geprüft. | `models/README.md` |

**Ergänzt:**

- **Abschnitt 3.1 und Praxistest in 2.5:** Die 53 Screening-Entwürfe des Katalogs (PR #16) verweisen bereits per Freitext auf 38 BPMN-IDs. Im Tag `v0.6.3-rc.1` fehlt eine davon, acht tragen einen anderen Namen. Daraus folgen Empfehlung 6 und Entscheidung 9.
- **2.3:** sechs Beispiele für `primarycare`-Elemente mit Anker in `initial-entry` (ungeprüft).
- **7:** Bei Option B der Hinweis, dass `care_process` zusätzliche Schlüssel heute nicht verbietet. Bei Option C der Hinweis, dass sie vom Muster `standard_mappings` und von der Regel „einzige Quelle“ in AGENTS.md abweicht. Hinweis zum Feld `phase` in der Skizze.
- **6:** Stand der FHIR-Versionen (R5 veröffentlicht, R6 Entwurf).
- **8.1:** Hinweis, dass die Tabellenzeile zu `surveillance` vor der Übernahme fachlich zu bestätigen ist.

**Entfernt (widerlegt):**

- „Eine Modelldatei dazu gibt es nicht“ (zu Issue #20).
- „Der Name lässt ein Hausarzt-Modell erwarten; es existiert nicht“ (zum Branch `refinement/update-general-routine-care`).

**Als nicht nachprüfbar gekennzeichnet:** Dauer der Suchläufe (Abschnitt 5); Anmeldepflicht des externen Arbeitsbereichs (2.2).

**Offene Risiken:**

- Alle Zuordnungen (Abschnitt 5, Abschnitt 2.3, Anhang B) sind Einschätzungen von KI-Agenten. Die Anteile „8 von 14“ und „22 von 34“ hängen an diesen Einschätzungen.
- Die Einordnung von `surveillance` in den Behandlungsabschnitt und die Abgrenzung von `primarycare` gegen `initial-entry` braucht eine fachliche Entscheidung.
- Die Lizenzfrage zur Übernahme von BPMN-Bezeichnungen ist offen (Paket 7).
- Der Stand des Pfad-Repos ist der vom 2026-11-28. Die angekündigte Ummodellierung (Issue #49) ändert IDs und Zahlen.
- PR #16 ist nicht gemergt. Wird er vor einer Entscheidung gemergt, stehen BPMN-IDs im Freitext der Elemente.

## Aufbereitung für das Repo (2026-11-28)

Ein dritter KI-Agent hat das geprüfte Rechercheergebnis in diese Form gebracht. Aussagen zum Pfad, zu Standards oder zu Quellen kamen dabei nicht hinzu. Ergänzt sind nur Angaben zum Arbeitsstand, die im Repo geprüft wurden.

- **Neu vorangestellt:** die Kurzfassung mit Schritten, Entscheidungen und offenen Punkten sowie die Fragen an AP3. Die frühere Kurzfassung der Recherche steht jetzt als Abschnitt 1.
- **Aufwand der Schritte:** Die Einstufung S und M für die Schritte 1, 2, 5 und 6 folgt den Schätzungen in Abschnitt 5 und 7. Für die Schritte 3, 4 und 7 nennt die Recherche keine Zahl; die Einstufung dort ist eine grobe Einordnung der Aufbereitung.
- **Zeilenangaben auf `fda8c99` umgestellt.** Die Recherche zitierte die Arbeitskopie. Geändert: `README.md` 266 → 262; `docs/phases-overview.md` 50, 79, 108 → 48, 75, 102. Alle übrigen Zeilenangaben zum Katalog sind bei `fda8c99` gleich.
- **Im Repo nachgeprüft (Arbeitskopie 2026-11-28):**
  - Die Zahlen aus Abschnitt 3 stimmen: 112 Elemente, vier Phasen (38, 34, 20, 20), 17 Kategorien, 105 verschiedene Trigger-Texte, 40 Frequenzwerte, 61 Rollentexte, 54 Elemente mit 140 Datenflüssen, kein Verweis auf BPMN.
  - Die in Abschnitt 8.1 zitierten Stellen von `README.md` (bei `fda8c99` Zeilen 3, 28, 44, 46, 262) haben in der Arbeitskopie denselben Wortlaut; die letzte steht dort in Zeile 266. `CITATION.cff` ist unverändert.
  - `care_process` verbietet im Schema keine zusätzlichen Schlüssel.
  - Die `uuid` von `followUpHistoryFinding` in der Skizze stimmt.
  - `mappings/` und `docs/pathway-crossref.md` gibt es nicht.
  - Stichprobe an einem Klon des Pfad-Repos (Version `0.6.3-rc.1`, Commit `93c3925`): README Zeile 29, Synthea-Plan Zeilen 40, 95 und 213, fünf IDs des Nachsorge-Modells; `Activity_1fi5rrl` fehlt im Früherkennungs-Modell.
- **Nicht erneut geprüft:** die übrigen Zählungen zum Pfad-Repo, Anhang A im Einzelnen und alle externen Quellen. Dafür gilt die Gegenprüfung.
- **Entfernt:** Hinweise auf flüchtige Arbeitsdateien des Laufs. Geprüfte Inhalte wurden nicht gestrichen.
