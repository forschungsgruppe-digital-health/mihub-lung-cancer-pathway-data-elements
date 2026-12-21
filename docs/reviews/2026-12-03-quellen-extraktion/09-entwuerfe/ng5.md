# Quellen-Extraktion 09-ng5: zusätzliche Entwürfe nach der Gesamtprüfung – Symptome und Verlauf (palliative, surveillance)

- **Datum:** 2026-12-04
- **Auftrag:** Neue Entwürfe: jetzt entwerfen; Entscheidungen 2026-12-04 (`10-gesamtpruefung/01-entscheidungen.md`, Abschnitt „Zusätzliche Entwürfe“; Fragen ergaenzungen-2, -6, -10 und -20)
- **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft
- **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element
- **Ablage:** `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/` und `.../neu/surveillance/`

## Überblick

Vier Entwürfe sind angelegt, zwei in Phase `palliative` und zwei in Phase `surveillance`. Name, Phase, Ordner und id folgen der Liste in `01-entscheidungen.md`; alle haben Version 0.1.0 (id-Suffix v0.1).

| name | Phase | Frage | Grundlage |
| --- | --- | --- | --- |
| `opioidTherapyStatus` | palliative | ergaenzungen-6 (a) | Kandidat opioidTherapyStatus (Batch 12, Teil 04 Nr. 28) |
| `dyspneaMeasurementContext` | palliative | ergaenzungen-20 (a) | Kandidat dyspneaIntensityNrs (Batch 15, Teil 04 Nr. 20), Teilangabe „Bezug der Messung“ |
| `palliativeCareOfferDate` | surveillance | ergaenzungen-2 (a) | Kandidat palliativeCareOfferDate (Batch 11; Teile 02 Nr. 52, 05 Nr. 64, 07 Nr. 35) |
| `performanceStatusLimitationCause` | surveillance | ergaenzungen-10 (a) | Kandidat performanceStatusLimitationCause (Batch 1, Teil 05 Nr. 32) |

Drei Entwürfe sind G2-Teilangaben eines Bestandselements und tragen `isPartOf`: `dyspneaMeasurementContext` → `dyspneaIntensityNrs` (v0.2), `palliativeCareOfferDate` → `earlyPalliativeReferral`, `performanceStatusLimitationCause` → `ecogPerformanceStatusSurveillance`. Die Ergänzungskopien dieser drei Bestandselemente unter `entwuerfe/ergaenzungen/` tragen bereits `hasPart` auf die neuen ids; die Ergänzungskopie `opioidDailyOmme` und der Entwurf `laxativeProphylaxisWithOpioid` verweisen per `dependsOn` auf `opioidTherapyStatus`. Diese Verweise lösen sich jetzt auf.

Angewandte Regeln:

- **R1 code-Bindung:** `performanceStatusLimitationCause` ist `code` mit Bindung `example` und projekt-lokalen Codes (kein Standardcode gefunden). `opioidTherapyStatus` und `dyspneaMeasurementContext` haben Code-Lücken (WHO-Stufe; 24-Stunden-Durchschnitt) und sind deshalb `CodeableConcept` mit `extensible`.
- **R5 Fundstellen:** Onkopedia SCLC Kap. 6.1.1.4.1.4 (Ursache vor der Erstlinie) steht nicht unter `evidence` von `performanceStatusLimitationCause`, sondern mit Fundort in `issues`, weil sie die Zeit vor Therapiebeginn betrifft (wie in `e1.md` für das Bestandselement). Die Fundstelle Kap. 9.2 Hintergrund (S3-LL Palliativmedizin, S. 160–161), in der Ergänzungskopie `dyspneaIntensityNrs` zurückgenommen, stützt hier den Inhalt des Elements und ist eingetragen.
- **R6 Zuschnitt:** WHO-Stufe und Applikationsweg sind Komponenten von `opioidTherapyStatus`; Zeitraum und Situation sind zwei Achsen in einem Element `dyspneaMeasurementContext`.
- **R7 Zitate:** nur bei `palliativeCareOfferDate` (S3-LL Lungenkarzinom, DKG-Erhebungsbogen, Onkopedia SCLC) und `performanceStatusLimitationCause` (Onkopedia SCLC), jeweils wörtlich aus `kandidaten.json`; kein `quote` bei S3-LL Palliativmedizin.
- **Muster:** Datum je Ereignis als `dateTime 0..*` (`palliativeCareOfferDate`); Wirkstoff je Eintrag, ohne Eintrag kein Opioid (wie `laxativeProphylaxisWithOpioid`); Teilangaben als `Observation.component` der Mess-Observation (wie `dyspneaEpisodes`).
- **Sensibel:** `palliativeCareOfferDate` (Kandidat als sensibel markiert) trägt den Hinweis zu Einwilligung und Zugriffsregeln.

## Elemente

### opioidTherapyStatus

| Feld | Inhalt |
| --- | --- |
| id · Datei | `mihub.lung.palliative.opioidTherapyStatus.v0.1` · `entwuerfe/neu/palliative/opioidTherapyStatus.yaml` |
| Bezeichnung | Opioidtherapie (Wirkstoff, WHO-Stufe, Applikationsweg) |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* |
| Codings | Wirkstoff (Wert): `atc\|N02A\|OPIOIDS`<br>`atc\|N02AA01\|morphine`<br>`atc\|N02AA05\|oxycodone`<br>`atc\|N02AA03\|hydromorphone`<br>`atc\|N02AB03\|fentanyl`<br>`atc\|N02AE01\|buprenorphine`<br>`atc\|N07BC05\|levomethadone`<br>`atc\|N02AX02\|tramadol`<br>`atc\|N02AX51\|tilidine and naloxone`<br>Therapie als Ganzes: `snomed-ct\|726582005\|Opiate therapy`<br>Applikationsweg (Komponente): `snomed-ct\|26643006\|Oral route`<br>`snomed-ct\|127490009\|Gastrostomy route`<br>`snomed-ct\|127492001\|Nasogastric route`<br>`snomed-ct\|45890007\|Transdermal route`<br>`snomed-ct\|34206005\|Subcutaneous route`<br>`snomed-ct\|47625008\|Intravenous route`<br>`snomed-ct\|37161004\|Rectal route`<br>`snomed-ct\|72607000\|Intrathecal route`<br>`snomed-ct\|404820008\|Epidural route` |
| Bindung | extensible · mapped |
| Mappings | fhir-mii-kds: MII_PR_Medikation_MedicationStatement (2026.0.0) – `medication[x]:medicationCodeableConcept.coding:atcClassDe`, `dosage.route.coding:SNOMED`, `effective[x]`, `status`<br>fhir-r4-base: MedicationStatement<br>kein Ziel in oBDS 3.1.0, MII KDS Onkologie 2026.0.3; mCODE STU4 nicht zugeordnet (CancerRelatedMedication* betrifft die Krebsbehandlung) |
| Fundstellen / Zitate | 4 / 0<br>S3-LL Palliativmedizin 3.0: Kap. 24, Tab. 75, QI 3 Opiate und Laxantien, S. 639 (n/a)<br>S3-LL Palliativmedizin 3.0: Kap. 10.3, Empf. 10.3, S. 188 (B, LoE 1-)<br>S3-LL Palliativmedizin 3.0: Kap. 10.3, Empf. 10.4, S. 190 (A, LoE 1-)<br>S3-LL Palliativmedizin 3.0: Kap. 10.5, Empf. 10.10–10.19, S. 195–200 (Grade 0, A, B je Empfehlung; als n/a) |
| Pflichtgrundlage | S3-LL Palliativmedizin QI 3 (Nenner: Patient:innen in APV und SPV mit Opioidmedikation) |
| Beziehungen | keine eigenen; eingehend `dependsOn` von `laxativeProphylaxisWithOpioid` (Entwurf) und der Ergänzungskopie `opioidDailyOmme` |
| Offene Punkte | eigenes Element nur, wenn die Ableitung aus `currentMedicationPlan` bzw. MedicationStatements nicht reicht (ergaenzungen-6 a); QI 3 abgeleitet (Auswertungsschicht); kein Code für WHO-Stufe und den Status „erhält ein Opioid“, Zuordnung Wirkstoff → Stufe projektseitig; Levomethadon/Methadon unter ATC N07BC, nicht N02A; „kein Opioid“ bzw. „unbekannt“ ausdrücklich über `MedicationStatement.status` not-taken bzw. unknown (Gegenprüfung); Indikation (Schmerz, Atemnot) kein Inhalt; verwandt `opioidDailyOmme`, `breakthroughPain`, `painIntensityNrs` |

### dyspneaMeasurementContext

| Feld | Inhalt |
| --- | --- |
| id · Datei | `mihub.lung.palliative.dyspneaMeasurementContext.v0.1` · `entwuerfe/neu/palliative/dyspneaMeasurementContext.yaml` |
| Bezeichnung | Bezug der Atemnot-Messung (Zeitraum, Situation) |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* (je Messung höchstens ein Wert je Achse) |
| Codings | Zeitraum: `snomed-ct\|15240007\|Current`<br>Situation: `snomed-ct\|263678003\|At rest`<br>`snomed-ct\|309604004\|During exercise` (Näherung für „bei Belastung“) |
| Bindung | extensible · mapped |
| Mappings | fhir-r4-base: Observation – `Observation.component` in der Observation von `dyspneaIntensityNrs`, Zeitpunkt aus `Observation.effective[x]`<br>kein Ziel in oBDS 3.1.0, MII KDS Onkologie 2026.0.3, mCODE STU4 |
| Fundstellen / Zitate | 2 / 0<br>S3-LL Palliativmedizin 3.0: Kap. 24, Tab. 75, QI 1 Reduktion Atemnot, S. 638 (n/a)<br>S3-LL Palliativmedizin 3.0: Kap. 9.2 Erfassung, Hintergrund und Tab. 9, S. 160–161 (Zeitraum und Situation: S. 161; n/a) |
| Pflichtgrundlage | S3-LL Palliativmedizin QI 1 (Vergleich der Messungen innerhalb von 48 Stunden braucht den Bezug) |
| Beziehungen | `isPartOf` `mihub.lung.palliative.dyspneaIntensityNrs.v0.2` (Gegenverweis `hasPart` in der Ergänzungskopie vorhanden) |
| Offene Punkte | Code für „Durchschnitt der letzten 24 Stunden“ fehlt (nur nachkoordiniert: 373098007 + 123027009); component.code ohne Standardcode; QI 1 abgeleitet, Schwellen für mittel/stark fehlen in der Quelle; weitere Skalen (kategorial, VAS, Borg) zurückgestellt (ergaenzungen-20 c); verwandt `dyspneaEpisodes`, `dyspneaProxyAssessment` |

### palliativeCareOfferDate

| Feld | Inhalt |
| --- | --- |
| id · Datei | `mihub.lung.surveillance.palliativeCareOfferDate.v0.1` · `entwuerfe/neu/surveillance/palliativeCareOfferDate.yaml` |
| Bezeichnung | Datum des Angebots der Palliativversorgung |
| Phase · Datentyp · Kardinalität | surveillance · dateTime · 0..* |
| Codings | `snomed-ct\|103735009\|Palliative care` (Gegenstand, wie `earlyPalliativeReferral`)<br>`snomed-ct\|306237005\|Referral to palliative care service` (Angebot als Überweisung) |
| Bindung | preferred · mapped |
| Mappings | fhir-r4-base: ServiceRequest – `code`, `authoredOn` (Datum des Angebots), `status`, `reasonReference` → Observation (`incurableDiseaseStatus`)<br>fhir-r4-base: Communication – `topic`, `sent`, `recipient`, `reasonReference` → Observation (`incurableDiseaseStatus`) (Angebot im Gespräch)<br>kein Feld in oBDS 3.1.0, MII KDS Onkologie 2026.0.3, mCODE STU4 |
| Fundstellen / Zitate | 4 / 4<br>S3-LL Lungenkarzinom 5.1: Kap. 8.2, Empf. 8.3, S. 202 (B, LoE 3) – Zitat<br>DKG-Erhebungsbogen J2: Kap. 9.1, EB 9.1 („sollte“; als `andere`, n/a) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.2, Empf. 8.2, S. 202 (A, LoE 3) – Zitat<br>Onkopedia SCLC (Stand August 2026): Kap. 8.4, erster Absatz, Druckfassung S. 39 (n/a) – Zitat |
| Pflichtgrundlage | keine (Empf. 8.3 Grad B; EB 9.1 „sollte“; Priorität B) |
| Beziehungen | `isPartOf` `mihub.lung.surveillance.earlyPalliativeReferral.v0.1` (Gegenverweis `hasPart` in der Ergänzungskopie vorhanden); `dependsOn` `mihub.lung.palliative.incurableDiseaseStatus.v0.1` (Entwurf) |
| Offene Punkte | Frist von 2 Monaten abgeleitet (Auswertungsschicht); kein Code für „Palliativversorgung angeboten“; Antwort der Patient:in (angenommen, abgelehnt) als Komponente offen; Zeitpunkt oft in der Therapieplanung (Phase treatment), Phase surveillance laut Zuweisung; ESMO/ERS 2023 nur als Hinweis; sensibel: Einwilligung und Zugriffsregeln |

### performanceStatusLimitationCause

| Feld | Inhalt |
| --- | --- |
| id · Datei | `mihub.lung.surveillance.performanceStatusLimitationCause.v0.1` · `entwuerfe/neu/surveillance/performanceStatusLimitationCause.yaml` |
| Bezeichnung | Ursache des eingeschränkten Allgemeinzustands (ECOG) |
| Phase · Datentyp · Kardinalität | surveillance · code · 0..* |
| Codings | `local-no-standard-binding\|tumor-related\|tumorbedingt (krankheitsbedingt)`<br>`local-no-standard-binding\|comorbidity-related\|durch Begleiterkrankungen bedingt`<br>`local-no-standard-binding\|both\|tumorbedingt und durch Begleiterkrankungen`<br>`local-no-standard-binding\|unclear\|unklar` |
| Bindung | example · no-standard-found |
| Mappings | fhir-mii-kds: MII_PR_Onko_Allgemeiner_Leistungszustand_ECOG (2026.0.3) – kein Feld; `Observation.component` (im Profil nicht eingeschränkt)<br>fhir-r4-base: Observation – `component` in der ECOG-Observation; Verweis auf die verursachende Erkrankung nur über eine Erweiterung<br>kein Feld in oBDS 3.1.0 und mCODE STU4 (nur der Wert) |
| Fundstellen / Zitate | 1 / 1<br>Onkopedia SCLC (Stand August 2026): Kap. 6.1.2.2 Systemischer Progress – Zweitlinientherapie, Absatz zur disseminierten Progression, Druckfassung S. 29 (n/a) – Zitat |
| Pflichtgrundlage | keine (Onkopedia, Priorität B) |
| Beziehungen | `isPartOf` `mihub.lung.surveillance.ecogPerformanceStatusSurveillance.v0.1` (Gegenverweis `hasPart` in der Ergänzungskopie vorhanden) |
| Offene Punkte | kein Standardcode (Ursache in SNOMED CT nur nachkoordiniert über 42752001 Due to); „beides“ und „unklar“ sind Vorschläge; therapiebedingte Einschränkung (Toxizität) nicht in der Quelle, als Wert offen; Schwelle ECOG ≥ 2 ist ein Vorschlag; Onkopedia SCLC Kap. 6.1.1.4.1.4 (Erstlinie bei PS 2, S. 24) betrifft die Zeit vor Therapiebeginn, nur in `issues` (G1-Hinweis auf `ecogPerformanceStatusDiagnostics`); Quelle nur SCLC, Übertragung auf NSCLC offen |

## Nicht gefunden / offen

| Thema | Ergebnis der Suche | betroffen |
| --- | --- | --- |
| WHO-Stufe der Opioide (schwach, stark) | Kein Konzept (Suche „weak opioid“, „strong opioid“, „analgesic ladder“); als Komponente ohne Code, aus dem Wirkstoff ableitbar | `opioidTherapyStatus` |
| Status „erhält ein Opioid“ | Kein Befundkonzept (Suche „on opioid“, „taking opioid“, „opioid medication“, „current use opi“); 726582005 Opiate therapy (procedure) bezeichnet die Therapie als Ganzes, sein Unterbegriff 719416003 betrifft Atemnot | `opioidTherapyStatus` |
| Rückenmarksnaher Applikationsweg | Kein Sammelkonzept (Suche „neuraxial route“); intrathekal 72607000 und epidural 404820008 einzeln | `opioidTherapyStatus` |
| Enteral über Sonde (Gegenprüfung) | Kein passendes Sammelkonzept: 417985001 Enteral route beginnt laut Definition im Darm und schließt über 448492006 Intracolonic route den rektalen Weg ein; 372454008 Gastroenteral route reicht bis zum Rektum. Einzeln 127490009 Gastrostomy route (PEG) und 127492001 Nasogastric route | `opioidTherapyStatus` |
| Weitere Opioide | N02AA55 Oxycodon und Naloxon, N02AX06 Tapentadol und N07BC02 Methadon am Server vorhanden (ATC 2026), nur in `value_set.notes` genannt | `opioidTherapyStatus` |
| Durchschnitt der letzten 24 Stunden | Kein vorkoordiniertes Konzept (Suche „past 24“, „last 24“, „average“); nur 373098007 Mean - numeric estimation technique mit 123027009 24 hours | `dyspneaMeasurementContext` |
| „bei Belastung“ | Kein Qualifier für exertion; 309604004 During exercise als Näherung. 161941007 Dyspnea at rest und 60845006 Dyspnea on exertion sind Befunde, keine Bezüge. LOINC „At rest“ nur als Instrument-Antwort LA32617-5 | `dyspneaMeasurementContext` |
| Palliativversorgung angeboten | Kein Konzept (Suche „palliative care offered“, „offered palliative“, „palliative care discussion“, „referral to palliative“, „palliative care declined“); 410527000 Offered nur als Qualifier | `palliativeCareOfferDate` |
| Ursache eines eingeschränkten Leistungsstatus | Kein Konzept (Suche „tumor“, „comorbid“, „disease related“ unter den Qualifiern, „performance status“, „functional status due to“); nur nachkoordiniert über 42752001 Due to (z. B. mit 363346000 Malignant neoplastic disease) | `performanceStatusLimitationCause` |
| Versionen der Quellen | aus `kandidaten.json` und den Teilberichten 02, 04, 05 und 07 übernommen (S3-LL Lungenkarzinom 5.1, S3-LL Palliativmedizin 3.0, Onkopedia SCLC Stand August 2026, DKG-Erhebungsbogen J2); Leitlinientexte nicht erneut gelesen, keine erneute Web-Recherche in diesem Schritt | alle |
| Glossar | „WHO-Stufenschema“ (Stufe II schwache, Stufe III starke Opioide) steht noch nicht in `GLOSSARY.md`; Aufnahme bei der Freigabe prüfen | `opioidTherapyStatus` |

Nicht entworfen: keiner.

## Prüfläufe

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 4 Entwürfe | 28 Codings (nach der Gegenprüfung; vorher 27): OK=24, LOCAL=4 (projekt-lokale Codes von `performanceStatusLimitationCause`); keine NOT-FOUND, INACTIVE, ERROR. Anzeigetexte vom Server übernommen (ATC-DE 2026, SNOMED CT International 20260701) |
| Zusätzliche `$lookup`-Prüfung | ATC-Beispiele auch in ATC-DE 2018 und 2025 vorhanden (Bindung von `mii-vs-medikation-atc`); in `value_set.notes` genannte Codes aktiv: N02AA55, N02AX06, N07BC02, 719416003, 373098007, 123027009, 161941007, 60845006, 410527000, 42752001, 363346000, LOINC LA32617-5 „At rest“ |
| Entwurfs-Prüfskript (Schema, `scripts/validate.py`-Konsistenz, Beziehungsziele) über die 4 Entwürfe | 4/4 OK; alle Beziehungsziele vorhanden (`dyspneaIntensityNrs` v0.2, `earlyPalliativeReferral`, `ecogPerformanceStatusSurveillance` im Katalog; `incurableDiseaseStatus` als Entwurf) |
| Entwurfs-Prüfskript über alle Entwürfe unter `entwuerfe/neu` | 179/180 OK; die eine Meldung (`depressionDiagnosisSeverity` → geplante id `depressionScreening`) betrifft einen Entwurf einer anderen Gruppe, der noch fehlt. Die bisher gemeldeten Ziele `opioidTherapyStatus` (aus `laxativeProphylaxisWithOpioid`) und `palliativeCareOfferDate` lösen sich auf |
| Entwurfs-Prüfskript über `entwuerfe/ergaenzungen` und `entwuerfe/neu` gemeinsam | die `hasPart`-Verweise der Ergänzungskopien `dyspneaIntensityNrs`, `earlyPalliativeReferral`, `ecogPerformanceStatusSurveillance` und der `dependsOn`-Verweis von `opioidDailyOmme` lösen sich auf; offene Meldungen nur zu geplanten ids anderer Gruppen (`depressionScreening`, `anxietyScreening`, `palliativeNeedsAssessment`) |
| Canonical-URLs der Mappings | MII_PR_Medikation_MedicationStatement (Medikation 2026.0.0) und MII_PR_Onko_Allgemeiner_Leistungszustand_ECOG (Onkologie 2026.0.3) in der Paketliste; Slices und Bindungen aus den Paketen gelesen (`coding:atcClassDe` required, `effective[x]` 1..1, `dosage.route.coding:SNOMED` ohne Bindung, ECOG-Profil ohne Einschränkung von `component`); FHIR-R4-Basis über `http://hl7.org/fhir/StructureDefinition/<Ressource>` |
| Zitate | 5 Zitate in 11 Fundstellen; jedes Zitat zeichengleich in `kandidaten.json` (maschinell abgeglichen); kein Zitat aus der S3-LL Palliativmedizin |
| Lokale Pfade, Personendaten | keine in den 4 Entwürfen und in diesem Bericht |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (KI-Agent, Haltung: Fehler finden). Geprüft je Element: Auftrag laut `01-entscheidungen.md` und den Fragen ergaenzungen-2, -6, -10 und -20; alle 11 Fundstellen maschinell gegen `kandidaten.json` (Quelle, Version, Abschnitt, Fundort, Grad, Evidenzlevel, URL, Abrufdatum, Zitat); jedes Coding mit `CodeSystem/$lookup` (FSN, semantic tag, Elternkonzepte) und Suche nach genaueren Codes am MII TermServ; ATC-Codes zusätzlich in ATC-DE 2018 und 2025 und per `$validate-code` gegen `mii-vs-medikation-atc`; Canonicals gegen die Paketliste, Slices und Bindungen aus den MII-Paketen; Ressourcen-Pfade gegen FHIR R4; Regeln R1–R10; Dubletten gegen Bestand und alle Entwürfe. Die Fundstellen stimmen (Abweichungen nur schemabedingt, z. B. Grad `n/a` statt „Qualitätsindikator“, und erläuternde Zusätze im Abschnitt); die 5 Zitate sind zeichengleich. Geändert wurden ein Applikationsweg-Code, die Status-Angabe der Opioidtherapie und ein Mapping-Pfad.

| Element | Feld | vorher | nachher | Grund |
| --- | --- | --- | --- | --- |
| opioidTherapyStatus | value_set.codings | `417985001` Enteral route | `127490009` Gastrostomy route, `127492001` Nasogastric route | 417985001 beginnt laut Definition im Darm und subsumiert über 448492006 Intracolonic route den rektalen Weg 37161004, der als eigener Wert gelistet ist; „enteral über Sonde“ (PEG, Magensonde) liegt unter 445768003 Intragastric route |
| opioidTherapyStatus | value_set.notes, provenance.verification | „enteral über Sonde 417985001“; 18 Codes | neue Codes und Begründung, warum 417985001 nicht gelistet ist; 19 Codes | Folgeänderung |
| opioidTherapyStatus | value_set.notes, instruction_de, standard_mappings (fhir-mii-kds) notes | nur „ohne Eintrag kein Opioid“ | zusätzlich „kein Opioid“ bzw. „unbekannt“ ausdrücklich als Eintrag N02A mit `MedicationStatement.status` not-taken bzw. unknown; für den Nenner von QI 3 zählen laufende Einträge (status active) | Muster Status ja/nein/unbekannt; sonst sind „kein Opioid“ und „nicht erfasst“ nicht zu unterscheiden |
| palliativeCareOfferDate | standard_mappings (fhir-r4-base, Communication) path, notes | `Communication.reasonCode (103735009)` | `Communication.topic (103735009)`, dazu `Communication.reasonReference -> Observation (incurableDiseaseStatus)` | reasonCode ist in FHIR R4 die Indikation der Mitteilung; der Gegenstand des Angebots gehört in topic, der Anlass wie beim ServiceRequest in reasonReference |
| palliativeCareOfferDate | issues | Antwort der Patient:in (angenommen, abgelehnt) offen | dazu Verweis auf das Muster der Angebots-Entwürfe (z. B. nutritionalCounsellingOffer: 410527000, 443390004, 410530007) | einheitliches Muster für die spätere Entscheidung |
| dyspneaMeasurementContext | – | – | keine Änderung | Codes geprüft: 15240007 Current (qualifier value, unter 410512000 Current or specified time), 263678003 At rest und 309604004 During exercise (beide unter 703763000 Precondition value); kein Qualifier für „exertion“, kein Konzept für den 24-Stunden-Durchschnitt; R1 (CodeableConcept, extensible) erfüllt |
| performanceStatusLimitationCause | – | – | keine Änderung | kein Standardcode (erneute Suche „performance status due“, „tumour related“, „disease related“, „comorbid“; LOINC „performance status reason“); R1 (code, example, lokale Codes) erfüllt; Kap. 6.1.1.4.1.4 nach R5 zu Recht nur in `issues` |
| ng5.md | Elementtabelle (Codings, Mappings, offene Punkte), „Nicht gefunden / offen“, Prüfläufe | alte Codings und Zähler | neue Codings, 28 Codings | Bericht an die Entwürfe angeglichen |

`provenance.history` blieb unverändert: Die Änderungen gehören zur Erstfassung derselben Runde (wie bei der Gegenprüfung zu n8).

Dubletten: `scripts/check-duplicates.py` stuft `opioidTherapyStatus` gegen `opioidDailyOmme` (gemeinsam ATC N02A) und `palliativeCareOfferDate` gegen `earlyPalliativeReferral` (gemeinsam 103735009) als NAH-DUBLETTE ein. Beide sind gewollt: die Tagesdosis hängt per `dependsOn` am Opioid-Element, das Datum ist die G2-Teilangabe des Sammelelements. Gegen alle Entwürfe: `palliativeCareInTreatmentPlanning` (treatment, Prüfung der Option in der Behandlungsplanung), `ecogPerformanceStatusDiagnostics` (nur der ECOG-Wert), `dyspneaEpisodes` und `dyspneaProxyAssessment` erfassen andere Angaben. Keine echte Überschneidung.

Prüfläufe nach der Gegenprüfung: `scripts/verify-terminology.py` über die 4 Entwürfe: 28 Codings, OK=24, LOCAL=4, keine NOT-FOUND, INACTIVE oder ERROR. `check_draft.py` über `entwuerfe/neu`: 185/186 OK; die eine Meldung betrifft `preferredPlaceOfCareAndDeath` (andere Gruppe, Ziel `advanceCarePlanning` v0.2 nur in den Ergänzungskopien). Über `entwuerfe/neu` und `entwuerfe/ergaenzungen` gemeinsam: 228/228 OK. Keine lokalen Pfade oder Personendaten in den 4 Entwürfen und in diesem Bericht.

## Offen nach der Gegenprüfung

- `opioidTherapyStatus`: In `value_set.codings` stehen unter einer `extensible`-Bindung verschiedene Arten von Codes: ATC-Wirkstoffe als Wert, 726582005 als Prozedur und die Applikationswege als Komponente. Die Zuordnung steht nur in `value_set.notes`; fachlich zu prüfen (wie bei n8).
- `opioidTherapyStatus`: Die Zuordnung Wirkstoff → WHO-Stufe ist nur für die Beispiele angegeben. Tapentadol (N02AX06), Codein und Dihydrocodein (N02AA59, N02AA08) sind keiner Stufe zugeordnet; den Leitlinientext dafür hat diese Prüfung nicht erneut gelesen.
- `opioidTherapyStatus`: Die Applikationswege sind nur als SNOMED CT angegeben. Das MII-Profil hat zusätzlich den Slice `coding:EDQM` (preferred, IPS medicine-route-of-administration); EDQM-Codes sind nicht ergänzt.
- `opioidTherapyStatus`: Bei der Freigabe ist zu entscheiden, ob es ein eigenes Element gibt oder die Ableitung aus dem Medikationsplan reicht (ergaenzungen-6).
- `dyspneaMeasurementContext`: 309604004 During exercise bleibt eine Näherung für „bei Belastung“, denn Alltagsbelastung ist kein Training. Für den 24-Stunden-Durchschnitt und für `component.code` gibt es keinen Standardcode.
- `palliativeCareOfferDate`: Offen sind die Antwort der Patient:in und die Phase (treatment oder surveillance).
- `performanceStatusLimitationCause`: Offen sind „therapiebedingt“ als Wert, die Schwelle ECOG ≥ 2 und die Übertragung auf das NSCLC. `tumor_entity` ist nur SCLC, das Sammelelement gilt für NSCLC und SCLC. Für die Ursache vor der Erstlinie (Onkopedia SCLC Kap. 6.1.1.4.1.4) gibt es in diagnostics kein Element.
- `GLOSSARY.md`: „WHO-Stufenschema“ und „EDQM“ fehlen. Nach der Glossar-Pflicht erst nach Rückfrage aufnehmen; nicht in diesem Lauf, weil die Datei außerhalb des Review-Ordners liegt.
- Die Leitlinientexte wurden nicht erneut gelesen. Die Fundstellen sind gegen `kandidaten.json` geprüft (11 von 11 stimmen, 5 Zitate zeichengleich).
