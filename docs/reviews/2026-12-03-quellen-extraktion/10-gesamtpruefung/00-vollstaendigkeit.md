# Quellen-Extraktion 10-00: Vollständigkeitsprüfung – Kandidaten, Pflicht-Fundstellen, Zitate, Kennungen und Pfade

- **Datum:** 2026-12-04
- **Auftrag:** Nach Entwurf (`09-entwuerfe/`), Gruppen-Gegenprüfung und gruppenübergreifender Prüfung (`10-gesamtpruefung/r1.md`–`r5.md`, `ergaenzungen.md`) mit Zahlen belegen: (1) jeder Kandidat der Batches 1–15, 21 und 22 hat genau ein Ergebnis, die Batches 16–20 haben keine Entwürfe; (2) jede Fundstelle mit Dokumentationspflicht (`duty_basis`) steht im zugehörigen Entwurf bzw. in der Ergänzung oder der Bericht begründet, warum nicht; (3) jedes Zitat steht wörtlich in `kandidaten.json`, kein Zitat bei S3-LL Palliativmedizin, ESMO, NICE, ERS, IASLC, ESCAT, EORTC; (4) Entwurfsprüfung sauber, Kennungen eindeutig, Verweisziele vorhanden; (5) keine Personendaten, keine lokalen Pfade. Eindeutige Lücken in den Entwürfen beheben, sonst melden.
- **KI-Unterstützung:** Claude Code (Opus 5.5) als KI-Agent; alle Zählungen mit Skripten; nicht fachlich geprüft
- **Status:** Entwurf. Keine Aufnahme in `elements/` ohne Freigabe je Element durch die Maintainer:in.
- **Geändert:** nur dieser Bericht. Keine Datei unter `entwuerfe/`, keine anderen Berichte, nichts unter `elements/`, `catalog/` oder sonst unter `docs/`.
- **Grundlagen:** `kandidaten.json` (295 Kandidaten); `00-uebersicht.md`, Abschnitt „Entscheidungen der Maintainer:in (2026-12-04)“ (verbindlich); `09-entwuerfe/n1.md`–`n10.md`, `e1.md`, `e2.md`; `10-gesamtpruefung/r1.md`–`r5.md`, `ergaenzungen.md`; `entwuerfe/neu/` (161 Entwürfe), `entwuerfe/ergaenzungen/` (40 Kopien); `elements/` (112 Bestandselemente)

## Ergebnis in Kürze

- **Alle fünf Prüfpunkte erfüllt.** Keine Behebung nötig; keine Datei geändert.
- **Zuordnung:** 213 Kandidaten in den Batches 1–15, 21 und 22 (keiner mit Bezug „vorhanden“). Jeder hat genau ein Ergebnis: 161 neue Entwürfe (143 neue Kandidaten, 18 G2-Teilangaben), 49 Ergänzungen an 40 Kopien, 3 begründet nicht entworfen (Zeitspannen). Kein Entwurf ohne Kandidat, kein Entwurf und keine Ergänzung aus den Batches 16–20 (35 Kandidaten).
- **Pflicht:** 96 Kandidaten mit 176 Pflicht-Fundstellen. 167 stehen unter `evidence`, darunter alle 130 der 70 Kandidaten mit neuem Entwurf. 9 Fundstellen von 7 Kandidaten mit Ergänzung stehen nur im offenen Punkt der Kopie. Für alle 9 nennen `e1.md`, `e2.md` bzw. `ergaenzungen.md` den Grund. Keine fehlt.
- **Zitate:** 461 neue Zitate (415 in Entwürfen, 46 in Kopien). 459 sind zeichengleich mit `kandidaten.json`. 2 sind wortgleich mit ergänztem Auslassungszeichen „…“ (in `n3.md` begründet). 116 Fundstellen aus S3-LL Palliativmedizin, ESMO, NICE, ERS, IASLC, ESCAT, EORTC, alle ohne Zitat.
- **Kennungen:** `check_draft.py` 201/201 OK. 273 IDs, Namen und UUIDs (161 Entwürfe, 112 Bestand) sind eindeutig. Die 40 Kopien tragen ID, Namen und UUID ihres Originals. Alle 190 Verweisziele existieren.
- **Pfade, Personendaten:** keine Treffer in 201 YAML-Dateien, 18 Berichten und dem übrigen Ordner `2026-12-03-quellen-extraktion/`.
- **Offen (keine Behebung in Entwürfen möglich):** Die 9 Pflicht-Fundstellen in offenen Punkten warten auf die Entscheidungen E3, E6, E16, E19, E22 und E26 in `ergaenzungen.md`. Die Zählung in `00-uebersicht.md` nennt 162 neue Elemente, es sind 161. Die Elementtabellen in `e2.md` zeigen bei 8 Kopien den Stand vor der Gegenprüfung. Siehe „Lücken“.

## Prüfumfang und Methode

| Prüfpunkt | Vorgehen |
| --- | --- |
| 1 Zuordnung | Kandidaten mit `batch` in 1–15, 21, 22 und Bezug ≠ „vorhanden …“ ausgewählt. Je Kandidat gesucht: Entwurf mit `name` = Kandidat, Nennung in der Zeile „Kandidaten“ eines Zielabschnitts von `e1.md`/`e2.md` und Zugehörigkeit zu den drei Zeitspannen. Gezählt, ob es genau ein Ergebnis gibt. Gegenprobe je Entwurf: `provenance.origin.description` nennt „Kandidat <name>, Batch <n>“, und Name und Batch stimmen. Bei Ergänzungen: Ziel = `existing` des Kandidaten, Kopie vorhanden, Kopie ≠ Original, Spur des Kandidaten in der Kopie (Name, Zitat oder Verweis auf Teil und Nr.). Batches 16–20: Namen, Ursprungstexte, Nennungen in e1/e2 und Zitate der Kopien geprüft. |
| 2 Pflicht | Jeder Eintrag in `duty_basis` in Quelle und Kennung zerlegt (QI, Empfehlung, Template-Tabelle, Kapitel, Kennzahl, EB-Kapitel, oBDS-Feld, Paragraf), z. B. „DKG Kennzahl 16 und 17“ → Datenblatt, Kennzahlen 16 und 17. In `section` und `locator` der Fundstellen des Ergebnisses gesucht; bei „(2027)“ nur Fundstellen der Vorschau, bei „(Hintergrund)“ nur Hintergrund- bzw. Erläuterungstext. Bei Kopien zählen auch Fundstellen des Originals. Nicht gefundene Einträge in `issues` und den Berichten gesucht. Alle 167 Treffer mit Abschnitt und Fundort ausgegeben und durchgesehen. |
| 3 Zitate | Jede Fundstelle der Entwürfe; bei Kopien nur Fundstellen, die das Original nicht hat. Zitat gegen alle `quote` in `kandidaten.json`: zeichengleich, mit normalisiertem Leerraum, als Teilstück, in Teilstücken um „…“. Quellen ohne Zitatrecht über `source` und `version` erkannt. Zusätzlich je Zitat geprüft, ob es am selben Fundort steht wie im Kandidaten. |
| 4 Kennungen | `check_draft.py` (Schema und Konsistenzregeln aus `scripts/validate.py`) über beide Ordner. `id`, `name` (auch ohne Groß-/Kleinschreibung) und `uuid` über Entwürfe und Bestand. Kopien gegen ihr Original. UUID-Format v4. ID-Muster `mihub.lung.<phase>.<name>.v0.1`. Jedes `related_elements.target` gegen die IDs von Entwürfen und Bestand. |
| 5 Pfade, Personendaten | Suche nach absoluten Pfaden in Benutzerordner (Users, home), temporäre Ordner (private, tmp, var folders), Tilde-Pfaden, file-URLs und Laufwerksbuchstaben; nach dem Namen der Git-Nutzer:in, E-Mail-Adressen, Telefonnummern, Anreden und Titeln vor Namen. Die Suchmuster stehen nicht wörtlich in diesem Bericht, damit er selbst sauber bleibt. Felder `reviewers`, `authors`, `git_commit` ausgewertet. |

## 1 Zuordnung der Kandidaten

| Menge | Anzahl |
| --- | --: |
| Kandidaten in `kandidaten.json` | 295 |
| davon „vorhanden“ ohne Batch (nichts zu tun) | 47 |
| davon zurückgestellt (Batches 16–20; Entscheidungen 2, 10, 12, 13) | 35 |
| **davon Batches 1–15, 21, 22 (alle ohne „vorhanden“)** | **213** |
| – Bezug „neu“ | 146 |
| – Bezug „ergänzt“ | 67 |

| Ergebnis | Kandidaten | Dateien | Beleg |
| --- | --: | --: | --- |
| neuer Entwurf (Bezug „neu“) | 143 | 143 | `entwuerfe/neu/<ordner>/<name>.yaml`; Ursprungstext nennt Kandidat und Batch (143/143) |
| neuer Entwurf als G2-Teilangabe (Bezug „ergänzt“, Entscheidung 5) | 18 | 18 | `isPartOf` auf das Sammelelement des Kandidaten: 18/18 (`tumorBoardDecision` 8, `cancerTreatmentHistory` 4, `tnmStage` 2, `treatmentDecisionDocumentation` 2, `diagnosticReportDocument` 1, `systemicTherapyRegimen` 1) |
| Ergänzung an einer Kopie | 49 | 40 | `e1.md`: 25 Kandidaten, 20 Kopien; `e2.md`: 24 Kandidaten, 20 Kopien. Ziel = `existing` (49/49). Jede Kopie weicht vom Original ab (40/40). Spur in der Kopie: 49/49 (24 mit Kandidatennamen, 14 mit Zitat, 11 mit Verweis „Teil … Nr. …“ in neuer Fundstelle oder offenem Punkt) |
| begründet nicht entworfen | 3 | – | `timeFromDiagnosisToTreatment`, `hospitalDaysLastMonthOfLife`: Entscheidung 15 (`00-uebersicht.md`). `treatmentFreeInterval`: `n6.md` (reine Zeitspanne, Entscheidung 15; Hinweis in `systemicTherapyPeriod`). Alle drei ohne Pflicht. |
| **Summe** | **213** | | Kandidaten mit 0 Ergebnissen: 0; mit 2 oder mehr: 0 |

Gegenproben:

- **Entwürfe:** 161 Entwürfe, 161 verschiedene Kandidaten. Entwürfe ohne Kandidat in den Batches 1–15, 21, 22: 0.
- **Batches 16–20:** Entwürfe zu zurückgestellten Kandidaten: 0. Ursprungstext mit „Batch 16“ bis „Batch 20“: 0. Zurückgestellte Kandidaten in e1/e2: 0. Zitate in Kopien, die nur bei zurückgestellten Kandidaten stehen: 0. Die zurückgestellten Kandidaten mit Bezug „ergänzt“ zielen auf Screening-Entwürfe bzw. auf `rehabilitationMeasure`, `patientGoalsAndPreferences` und `tobaccoCessationCounselling`; für keines dieser Ziele gibt es eine Kopie.
- **G1 (Entscheidung 4):** 12 der 13 G1-Kandidaten sind entworfen, alle mit Hinweis auf das Element der anderen Phase. Der dreizehnte, `preoperativeLungFunction`, liegt in Batch 17 und ist zurückgestellt.

## 2 Pflicht-Fundstellen

| Ergebnis | Kandidaten mit Pflicht | Pflicht-Fundstellen | unter `evidence` | nur offener Punkt, begründet | fehlt |
| --- | --: | --: | --: | --: | --: |
| neuer Entwurf | 55 | 102 | 102 | 0 | 0 |
| neuer Entwurf (G2) | 15 | 28 | 28 | 0 | 0 |
| Ergänzung (Kopie) | 26 | 46 | 37 | 9 | 0 |
| **Summe** | **96** | **176** | **167** | **9** | **0** |

Die 9 Fundstellen, die nur im offenen Punkt der Kopie stehen:

| Kandidat (Priorität A) | Pflicht-Fundstelle | Kopie | Begründung | Zitiert in anderem Entwurf |
| --- | --- | --- | --- | --- |
| `ecogPerformanceStatus` | S3 LK QI 2 | `ecogPerformanceStatus` (followup) | `e2.md` „Nicht übernommen“ und Gegenprüfung: Zeitpunkt Erstdiagnose, nach G1 ein Element in `diagnostics`; `ergaenzungen.md` E26 | `systemicTherapyPeriod` |
| `ecogPerformanceStatus` | DKG-Kennzahl 26 | wie oben | wie oben | `chemoradiotherapySequence` |
| `postoperativeComplication` | DKG-Kennzahl 14 (30 Tage postoperativ verstorben) | `postTherapyComplication` (followup) | 30-Tage-Letalität ist abgeleitet (Entscheidung 15); `e2.md`; `ergaenzungen.md` E26 | keiner |
| `responseAfterChemoradiotherapy` | S3 LK QI 13 | `recistResponse` (surveillance) | `ergaenzungen.md`: Erweiterung des Anlasses zurückgenommen, Fundorte im offenen Punkt; E16 | `systemicTherapySetting`, `pdl1TumorProportionScore`, Kopie `systemicTherapyRegimen` |
| `responseAfterChemoradiotherapy` | S3 LK QI 15 | wie oben | wie oben | `radiotherapyCourse`, Kopie `prophylacticCranialIrradiationStatus` |
| `psychoOncologySupportInformation` | S3 PSO QI 1 | `psychoOncologyReferral` (followup) | `e1.md` „Übersprungen“: anderes Merkmal (Information statt Vermittlung); `ergaenzungen.md` E3 | keiner |
| `selfHelpGroupInformation` | S3 PSO QI 2 | `rehabilitationAndSocialCounselling` (followup) | Gegenprüfung in `e2.md`: Selbsthilfe nicht von der Definition gedeckt; `ergaenzungen.md` E22 | keiner |
| `opioidTherapyStatus` | S3 Pall QI 3 | `opioidDailyOmme` (palliative) | `e1.md` „Übersprungen“: betrifft Status und Stufe, nicht die Tagesdosis; `ergaenzungen.md` E6 | `laxativeProphylaxisWithOpioid` |
| `anxietyHadsScore` | S3 Pall Empf. 17.4 | `anxietyHadsScore` (palliative) | Gegenprüfung in `e2.md`: Fremdeinschätzung, dann kein HADS-A erhebbar; `ergaenzungen.md` E19 | keiner |

Die Begründungen folgen der Regel aus `e2.md` und `ergaenzungen.md` E25: Eine Fundstelle kommt nur dann ins Bestandselement, wenn sie das Element in seiner heutigen Definition und Phase stützt. Damit ist Prüfpunkt 2 erfüllt. Zur Vollständigkeit des Katalogs bleiben die Angaben dieser Kandidaten offen (siehe „Lücken“).

## 3 Zitate

| | Entwürfe | Kopien (nur neue Fundstellen) |
| --- | --: | --: |
| Fundstellen | 517 | 64 |
| davon mit Zitat | 415 | 46 |
| zeichengleich mit einem `quote` in `kandidaten.json` | 413 | 46 |
| wortgleich, mit ergänztem „…“ | 2 | 0 |
| nicht in `kandidaten.json` | 0 | 0 |
| Fundstellen aus S3-LL Palliativmedizin, ESMO, NICE, ERS, IASLC, ESCAT, EORTC | 100 | 16 |
| davon mit Zitat | 0 | 0 |

- **Die 2 Zitate mit „…“:** `diagnosisConfirmationMethod` (Empf. 6.20, „…“ am Ende) und `diagnosticReferenceLevelExceedance` (Kap. 6.3.1, „…“ am Anfang). Der Wortlaut steht vollständig in `kandidaten.json`. Das Zeichen markiert, dass die Quelle mitten im Satz endet bzw. beginnt; die Gegenprüfung in `n3.md` hat es so festgelegt. Belassen.
- **Fundort:** Alle 461 neuen Zitate stehen am selben Fundort wie im Kandidaten (Empfehlung, QI, Kennzahl, Feld, Kapitel oder gleicher Abschnitt). Ein Skripttreffer bei `dateOfDeath` (MII-Profil `mii-pr-onko-tod`) ist ein Fehlalarm: gleicher Fundort, anders formatiert.
- **Originale der Kopien:** Die 135 Fundstellen aus den Originalen sind unverändert und nicht Gegenstand dieser Prüfung.
- **ICHOM:** Die Zitatregel nimmt ICHOM nicht aus. Die Entwürfe zitieren ICHOM viermal (`placeOfDeath` 2, nach `r5.md`; `vitalStatus` 1; `treatmentRelatedDeath` 1). Die Kopien führen ICHOM ohne Zitat (nach `e2.md`). Das ist kein Verstoß, aber uneinheitlich; schon in `n9.md` und `ergaenzungen.md` vermerkt.

## 4 Entwurfsprüfung, Kennungen, Verweise

| Prüfung | Ergebnis |
| --- | --- |
| `check_draft.py` über `entwuerfe/neu` und `entwuerfe/ergaenzungen` | 201/201 OK (161 + 40), 0 Fehler |
| `id` über 161 Entwürfe und 112 Bestandselemente | 273 Werte, 0 doppelt |
| `name` (auch ohne Groß-/Kleinschreibung) | 273 Werte, 0 doppelt |
| `uuid` | 273 Werte, 0 doppelt; 161/161 Entwürfe im Format UUID v4 |
| ID-Muster der Entwürfe `mihub.lung.<phase>.<name>.v0.1` | 161/161 |
| Kopien: `id`, `name`, `uuid` gleich dem Original unter `elements/` | 40/40; keine Kollision mit einem Entwurf |
| `related_elements` in Entwürfen und Kopien | 190 Verweise (`dependsOn` 112, `isPartOf` 47, `hasPart` 20, `specializes` 7, `generalizes` 4); 98 auf Entwürfe, 92 auf den Bestand; fehlende Ziele 0; Selbstverweise 0 |
| Zählangaben in `provenance.verification` („N Fundstellen, davon M mit wörtlichem Zitat“) | 161/161 Entwürfe stimmen mit den Fundstellen und Zitaten überein |

## 5 Personendaten und lokale Pfade

| Suche | Entwürfe und Kopien (201 YAML) | Berichte `09-entwuerfe/` (12) und `10-gesamtpruefung/` (6) | übriger Ordner |
| --- | --: | --: | --: |
| absolute Pfade in Benutzer- oder temporäre Ordner, Tilde-Pfade, file-URLs | 0 | 0 | 0 |
| Laufwerksbuchstaben | 0 | 0 | 0 |
| Name der Git-Nutzer:in | 0 | 0 | 0 |
| E-Mail-Adressen, Telefonnummern | 0 | 0 | – |
| Anrede oder Titel vor Namen | 0 | 0 | – |

- **Autor:innen:** Namen erscheinen nur als Autor:innen zitierter Publikationen (z. B. Mak et al., Klein et al., Travis et al., Robinson et al.).
- **Felder:** `reviewers: []` und `git_commit: ''` in allen 201 Dateien. `authors` nennt nur Konsortium oder Erhebungsweg.
- **Befehlszeile in `n6.md`:** `.venv/bin/python` ist ein Pfad relativ zum Repository, kein Pfad auf dem Rechner.
- **Telefon:** Das Wort steht nur in der Definition von `coTreatingProviderContact` (Bestand).

## Weitere Stichproben zu den Entscheidungen

| Entscheidung | Ergebnis |
| --- | --- |
| 5 (G2 mit `isPartOf`) | 18/18 |
| 4 (G1-Hinweis) | 12/12 entworfene G1-Kandidaten |
| 14 (Registerprozess, Landesrecht) | Hinweis „Meldeanlässe nach Landesrecht; geprüft nur Sachsen“ in `cancerRegistryNotification`, `cancerRegistryPatientInformation`, `certifiedCentreCare`, `causeOfDeath`, `dateOfDeath`, `clinicalTrialParticipation` |
| 16 (DKG-Vorschau 2027) | 8 Fundstellen aus Erhebungsbogen K1 bzw. Datenblatt K1.1, alle als Vorschau gekennzeichnet |
| 15 (Zeitspannen) | 3 Kandidaten nicht entworfen (siehe Prüfpunkt 1). `treatmentFreeInterval` steht als Hinweis in `systemicTherapyPeriod`, DKG-Kennzahl 4 in `tumorBoardPresentation`. `hospitalDaysLastMonthOfLife` steht in keinem Entwurf (Priorität C, nur ICHOM). Die Begründung steht in Entscheidung 15. |

## Lücken

Keine Lücke betrifft die fünf Prüfpunkte. Keine ist in den Entwürfen behebbar: Jede braucht eine Entscheidung der Maintainer:in oder betrifft einen Bericht.

1. **Pflichtangaben ohne eigenes Element:** 7 Kandidaten mit Priorität A haben 9 Pflicht-Fundstellen, die nur als offener Punkt in einer Kopie stehen. Ihre Angabe trägt bisher kein Element:
   - ECOG bei Erstdiagnose (`ecogPerformanceStatus`: QI 2, Kennzahl 26)
   - Ansprechen nach definitiver Radiochemotherapie (`responseAfterChemoradiotherapy`: QI 13, QI 15)
   - Information über psychoonkologische Angebote (`psychoOncologySupportInformation`: PSO QI 1)
   - Information über Selbsthilfe (`selfHelpGroupInformation`: PSO QI 2)
   - Opioidtherapie-Status (`opioidTherapyStatus`: Pall QI 3)
   - Fremdeinschätzung der Angst (`anxietyHadsScore`: Pall Empf. 17.4)
   - 30-Tage-Letalität (`postoperativeComplication`: Kennzahl 14; nach Entscheidung 15 abgeleitet)

   PSO QI 1, PSO QI 2 und Kennzahl 14 zitiert kein Entwurf. Entscheidung über E3, E6, E16, E19, E22 und E26 in `ergaenzungen.md`; bei Option (a) neue Entwürfe anlegen.
2. **Zählung in `00-uebersicht.md`:** Abschnitt „Umfang nach den Entscheidungen“ nennt 162 neue Elemente (144 Kandidaten plus 18 G2). Es sind 161 (143 plus 18), weil `treatmentFreeInterval` als Zeitspanne nicht entworfen ist (`n6.md`). Bei der Freigabe anpassen.
3. **`e2.md`, Elementtabellen:** Die Zeilen „Ergänzt“ zeigen bei 8 Kopien den Stand vor der Gegenprüfung:
   - `anxietyHadsScore`: Empf. 17.4, Kap. 17.2
   - `rehabilitationAndSocialCounselling`: PSO QI 2, Empf. 4.7, Code 698631004
   - `ecogPerformanceStatus`: Statement 9.2
   - außerdem `adverseEventCtcae`, `laboratoryPanelSurveillance`, `postTherapyComplication`, `smokingStatus`, `curativeTreatmentModality`

   Maßgeblich sind die Tabelle „Änderungen der Gegenprüfung“ in `e2.md` und `ergaenzungen.md`; die Kopien entsprechen ihnen. Für `e1.md` (`recistResponse`) steht derselbe Hinweis schon in `ergaenzungen.md`.

## Behebungen

Keine. Alle fünf Prüfpunkte waren ohne Änderung erfüllt. Keine Codes geändert, daher kein neuer Lauf von `scripts/verify-terminology.py`. Letzter Stand laut den vorliegenden Läufen: Entwürfe OK 870, LOCAL 57; Kopien OK 166, LOCAL 8, UNVERIFIABLE 5 (MedDRA und ICF wie im Bestand).

## Prüfläufe

| Lauf | Ergebnis |
| --- | --- |
| `check_draft.py` über beide Ordner | 201/201 OK |
| Zuordnungsskript (Kandidaten ↔ Entwürfe, Kopien, e1/e2) | 213/213 genau ein Ergebnis; 161/161 Entwürfe mit passendem Kandidaten und Batch; 0 zu Batches 16–20 |
| Pflicht-Abgleich (`duty_basis` ↔ Fundstellen) | 176 Einträge: 167 unter `evidence`, 9 im offenen Punkt (begründet), 0 fehlend |
| Zitat-Abgleich gegen `kandidaten.json` | 461/461 wörtlich (459 zeichengleich, 2 mit „…“); 0 Zitate bei S3 Pall, ESMO, NICE, ERS, IASLC, ESCAT, EORTC |
| Kennungen und Verweise | 0 Doppelungen in 273 IDs, Namen, UUIDs; 40/40 Kopien wie das Original; 190/190 Verweisziele vorhanden |
| Pfad- und Personendatensuche | 0 Treffer |

## Hinweise für die Übernahme

- Die offenen Entscheidungen aus `ergaenzungen.md` (E1–E26) und den Berichten `r1.md`–`r5.md` bleiben unverändert; dieser Bericht fügt keine neue Entscheidungsfrage hinzu.
- Einheitliche Regel für ICHOM-Zitate festlegen (Entwürfe mit Zitat, Kopien ohne).
- Nach jeder Entscheidung, die neue Entwürfe erzeugt (Lücke 1), diese Prüfung wiederholen. Prüfpunkt 2 sollte dann 176/176 unter `evidence` ergeben, abzüglich der Fundstellen, die nach Entscheidung 15 als abgeleitet gelten.
