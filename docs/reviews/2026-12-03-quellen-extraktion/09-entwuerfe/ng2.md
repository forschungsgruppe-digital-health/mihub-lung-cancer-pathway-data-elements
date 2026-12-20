# Quellen-Extraktion 09-ng2: zusätzliche Entwürfe nach der Gesamtprüfung – Erstdiagnose und Therapiebeginn (diagnostics, treatment)

- **Datum:** 2026-12-04
- **Auftrag:** Neue Entwürfe: jetzt entwerfen; Entscheidungen 2026-12-04
- **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft
- **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element
- **Ablage:** `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/<ordner>/<name>.yaml` (Ordner `diagnostics`, `treatment`)

## Überblick

Alle vier Elemente der Gruppe sind als Entwurf angelegt: zwei in Phase `diagnostics` (`presentingSymptom`, `ecogPerformanceStatusDiagnostics`) und zwei in Phase `treatment` (`socialServiceCounselling`, `palliativeNeedsAssessmentTreatment`). Grundlage sind die Kandidaten gleichen Namens in `kandidaten.json` (Batch 3, 2, 10 und 11) und der Abschnitt „Zusätzliche Entwürfe“ in `10-gesamtpruefung/01-entscheidungen.md` (Antworten ergaenzungen-24, -26, -22 und -5).

Drei Entwürfe sind G1-Fälle (je Phase ein eigenes Element; in `issues` steht „Gleiche Angabe in Phase <x>: <id> (G1)“):

- `ecogPerformanceStatusDiagnostics` zu `ecogPerformanceStatus` (followup) und `ecogPerformanceStatusSurveillance` (surveillance), beide im Bestand;
- `socialServiceCounselling` zu `rehabilitationAndSocialCounselling` (followup, Bestand);
- `palliativeNeedsAssessmentTreatment` zu `palliativeNeedsAssessment` (palliative; paralleler Entwurf aus derselben Entscheidung, geplante ID).

`presentingSymptom` ist kein G1-Fall: Die Angabe zum Zeitpunkt der Erstdiagnose gibt es in keiner anderen Phase; `reasonForEncounter` (primarycare) und `followUpHistoryFinding` (followup) sind verwandt. G2 gilt für keinen Entwurf. Eine Beziehung setzt nur `ecogPerformanceStatusDiagnostics` (`specializes` → `mihub.lung.followup.ecogPerformanceStatus.v0.1`, wie das Bestandselement `ecogPerformanceStatusSurveillance`); bei den anderen drei stehen die G1-Partner und die verwandten Entwürfe nur in `issues`.

Vorgehen je Element: Kandidat, Teilberichte (01, 02, 03, 04, 05, 07) und die Kopien der Bestandselemente unter `entwuerfe/ergaenzungen` gelesen. Codes am MII TermServ gesucht (`ValueSet/$expand`; SNOMED CT International 20260701, LOINC 2.83; für „Zufallsbefund“ zusätzlich die Germany Edition) und mit `CodeSystem/$lookup` geprüft (FSN, semantic tag, Status, Elternkonzept). Mapping-Ziele: oBDS-Pfade gegen `oBDS_v3.1.0.xsd` (14.10.2026); Canonical-URLs und Profile von MII KDS Onkologie 2026.0.3 (ECOG-Profil, Sozialdienst-Profil des Moduls Mamma) und MII Basis 2026.0.1 (Prozedur) gegen die Paketlisten geprüft und gelesen (Pattern, Pflicht-Slices, Bindungen); mCODE STU4 (4.0.0) für ECOG gelesen. Alle SNOMED-Codes stammen aus der International Edition.

Regeln aus den Entscheidungen:

- **Zitate:** `quote` nur mit dem wörtlichen Zitat aus `kandidaten.json`; 16 von 20 Fundstellen tragen ein Zitat. Ohne Zitat: S3-LL Palliativmedizin Empf. 5.1 und 5.2 (Zitatregel) sowie zwei Fundstellen, die aus Bestandselementen übernommen sind (Empf. 8.80 aus `ecogPerformanceStatus`, Statement 8.6 aus `symptomAssessmentInstrument`; Abrufdatum der Bestandsprüfung 2026-10-15, Wortlaut im Bestandselement). Keine Zitate aus ESMO, NICE, ERS, IASLC, ESCAT, EORTC oder ICHOM.
- **Höchstens 8 Fundstellen, Pflichtfundstellen zuerst:** `ecogPerformanceStatusDiagnostics` hat 8; weitere Indikatoren mit ECOG im Nenner (S3-LL QI 6, QI 12, QI 14; DKG-Kennzahl 22) stehen in `issues`.
- **Quellen außerhalb des Schema-Enums:** DKG-Datenblatt (Kennzahlenbogen J2.1), DKG-Erhebungsbogen (J2) und oBDS-Feldliste stehen als `andere`, der volle Name im Feld `version`.
- **Bindung:** `ecogPerformanceStatusDiagnostics` integer mit `required` wie die G1-Elemente (die Codings bezeichnen das Merkmal, der Wert ist 0–4); `presentingSymptom` und `socialServiceCounselling` `extensible`; `palliativeNeedsAssessmentTreatment` `preferred` (die Codings bezeichnen Erfassung und Instrument eines Datums; MIDOS 2 hat keinen Code). Kein Entwurf nutzt den Datentyp `code`.
- **Zeitspannen und Zählwerte:** DKG-Kennzahlen 6, 26 und 30 und die QI-Anteile sind abgeleitet und stehen nur als Hinweis in `issues` (Auswertungsschicht).
- **Sensible Angaben:** bei `socialServiceCounselling` (Inhalte der Beratung nicht erfassen) und `palliativeNeedsAssessmentTreatment` (psychische und spirituelle Belastungen) in `issues` vermerkt.
- **Version:** alle Entwürfe 0.1.0, ID `v0.1`, ein Eintrag in `history`. Priorität steht nicht im YAML.

## Elemente

### presentingSymptom

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Symptome bei Erstdiagnose (Initialsymptome) |
| ID | `mihub.lung.diagnostics.presentingSymptom.v0.1` |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/presentingSymptom.yaml` |
| Phase · Datentyp · Kardinalität | diagnostics · CodeableConcept · 0..* (Entität: alle Lungenkarzinome) |
| Codings | `loinc\|75325-1\|Symptom` (Observation.code)<br>`snomed-ct\|49727002\|Cough`<br>`snomed-ct\|262285001\|Weight decreased`<br>`snomed-ct\|267036007\|Dyspnea`<br>`snomed-ct\|29857009\|Chest pain`<br>`snomed-ct\|66857006\|Hemoptysis`<br>`snomed-ct\|12584003\|Bone pain`<br>`snomed-ct\|30760008\|Finger clubbing`<br>`snomed-ct\|386661006\|Fever`<br>`snomed-ct\|13791008\|Asthenia`<br>`snomed-ct\|84387000\|Asymptomatic` |
| Bindung | extensible · mapped („Zufallsbefund“ als `CodeableConcept.text`) |
| Mappings | fhir-r4-base: Observation (code = LOINC 75325-1; valueCodeableConcept; effectiveDateTime); je Symptom eine Observation<br>kein Feld im oBDS 3.1.0; kein Profil in MII KDS Onkologie 2026.0.3 oder mCODE STU4 |
| Fundstellen / Zitate | 3 / 3<br>S3-LL Lungenkarzinom 5.1: Kap. 6.1.1, Tab. 18 [Hintergrundtext, ohne Empfehlung]; S. 110 (n/a) – Zitat<br>Onkopedia NSCLC (Stand April 2025): Kap. 4 Klinisches Bild; Text vor Tabelle 1 und Tabelle 1, Druckfassung S. 11 (ohne Empfehlungsgrad) – Zitat<br>Onkopedia NSCLC (Stand April 2025): Kap. 4; Satz nach Tabelle 1 (Zufallsbefund), Druckfassung S. 11 (ohne Empfehlungsgrad) – Zitat |
| Pflichtgrundlage | keine (Hintergrundtexte ohne Empfehlung; Kandidat Priorität B) |
| Herkunft | Kandidat `presentingSymptom`, Batch 3; Frage ergaenzungen-24 (Fundstellen und die 9 Symptomcodes aus der Kopie `reasonForEncounter`) |
| Beziehungen | – (verwandt in `issues`: `reasonForEncounter`, `followUpHistoryFinding`; Entwürfe `initialClinicalEvaluation`, `paraneoplasticSyndrome`, `pretherapeuticWeightLoss`) |
| Offene Punkte | „Zufallsbefund“ ohne Code: lokaler Code oder Postkoordination bei der Freigabe; bis dahin Text<br>Werteliste nicht abschließend: weitere Symptome aus Onkopedia NSCLC Tabelle 1 abgleichen; ICD-10-GM (Kapitel XVIII) nicht ergänzt<br>`reasonForEncounter` behält die 9 Symptomcodes als Beispielwerte<br>Bezug zur zurückgestellten Früherkennung: Kandidaten `lungCancerDetectionMode` und `symptomAndLungCancerCareStatus`; ein in der Früherkennung entdecktes Karzinom ist kein Zufallsbefund im Sinne von Onkopedia NSCLC Kap. 4 |

### ecogPerformanceStatusDiagnostics

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | ECOG Performance Status bei Erstdiagnose |
| ID | `mihub.lung.diagnostics.ecogPerformanceStatusDiagnostics.v0.1` |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/diagnostics/ecogPerformanceStatusDiagnostics.yaml` |
| Phase · Datentyp · Kardinalität | diagnostics · integer (0–4) · 0..1 (Entität: NSCLC, SCLC) |
| Codings | `loinc\|89262-0\|ECOG Performance Status [Interpretation]`<br>`snomed-ct\|423740007\|ECOG performance status`<br>(Merkmal, Observation.code; Pattern im MII-Profil) |
| Bindung | required · mapped |
| Mappings | obds: `Diagnose/Allgemeiner_Leistungszustand` (1..1; 0–4, U oder Karnofsky 10 %–100 %; Feld 12.1)<br>fhir-mii-kds: Observation/`mii-pr-onko-allgemeiner-leistungszustand-ecog` (valueCodeableConcept.coding:obds 1..1, required 0–4, U; Integerwert n → Code „n“)<br>mcode: Observation/`mcode-ecog-performance-status` (valueInteger; Observation.code LOINC 89247-1 „ECOG Performance Status score“; interpretation required an LL529-9 „ECOG_Performance status“)<br>fhir-r4-base: Observation (valueInteger) |
| Datenflüsse | Krebsregister (transmit, Pflicht: oBDS-Diagnosemeldung); Tumordokumentation (capture, Pflicht: QI 2, QI 7, Kennzahl 26) |
| Fundstellen / Zitate | 8 / 7<br>S3-LL Lungenkarzinom 5.1: Kap. 18, Tab. 45, QI 2 (Nenner); S. 505 (A, LoE 1a) – Zitat<br>oBDS-Feldliste 2021: Feld 12.1 Allgemeiner Leistungszustand, Pflicht in der Diagnosemeldung [XML-Schema 3.1.0: 1..1]; Feldseite feld/189 (n/a) – Zitat<br>DKG-Datenblatt Lungenkrebszentren J2.1: Kennzahl 26 [Kennzahl (Zähler/Nenner)]; Tabellenblatt KB_Lunge (n/a) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 18, Tab. 45, QI 7 (modifiziert 2022; Nenner); S. 507 (EK) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 9.2, Statement 9.2 (SCLC); S. 410 (Statement, LoE 2) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.5.1, Empf. 8.34 (NSCLC Stadium III); S. 235 (EK) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.6.1, Empf. 8.80 (NSCLC Stadium IV, vor Einleitung der Therapie); S. 288 (EK) – ohne Zitat, aus dem Bestandselement übernommen<br>S3-LL Lungenkarzinom 5.1: Kap. 6.2, Hintergrund und Tab. 19 (ECOG/WHO 0–4); S. 113 (n/a) – Zitat |
| Pflichtgrundlage | S3-LL Lungenkarzinom QI 2 (Nenner); oBDS Feld 12.1 (Pflichtfeld der Diagnosemeldung, § 65c SGB V); DKG-Kennzahl 26; zusätzlich QI 7 (Nenner) |
| Herkunft | Kandidat `ecogPerformanceStatus`, Batch 2; Frage ergaenzungen-26 |
| Beziehungen | specializes → `mihub.lung.followup.ecogPerformanceStatus.v0.1` |
| Offene Punkte | Gleiche Angabe in Phase followup: `mihub.lung.followup.ecogPerformanceStatus.v0.1` (G1)<br>Gleiche Angabe in Phase surveillance: `mihub.lung.surveillance.ecogPerformanceStatusSurveillance.v0.1` (G1)<br>Datentyp integer wie die G1-Elemente; MII-Profil und oBDS erwarten Codes (0–4, U); „U“ hat kein Integer-Pendant. Zusammen mit dem offenen Punkt zum Datentyp in `ecogPerformanceStatus` entscheiden<br>LOINC-Antwortcodes der MII-ConceptMap falsch (siehe „Nicht gefunden / offen“)<br>Karnofsky-Index (oBDS 12.1 lässt ihn statt ECOG zu; eigene Profile in MII und mCODE; Kandidat `karnofskyPerformanceStatus` nicht entworfen)<br>Zeitpunkt: ein Wert je Erstdiagnose, maßgeblich vor Beginn der Ersttherapie; bei der Freigabe bestätigen<br>weitere Indikatoren mit ECOG im Nenner (QI 6, QI 12, QI 14; DKG-Kennzahl 22) nur in `issues`<br>Onkopedia NSCLC Kap. 5.6 und ICHOM nicht übernommen<br>verwandte Entwürfe: `geriatricAssessment`, `baselineLaboratoryPanel`, `pretherapeuticWeightLoss` (diagnostics), `platinumEligibility` (treatment) |

### socialServiceCounselling

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Beratung durch den Sozialdienst (ab Diagnose) |
| ID | `mihub.lung.treatment.socialServiceCounselling.v0.1` |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/socialServiceCounselling.yaml` |
| Phase · Datentyp · Kardinalität | treatment · dateTime · 0..* (Entität: alle Lungenkarzinome) |
| Codings | `snomed-ct\|2658000\|Social service interview of patient`<br>`snomed-ct\|185283008\|Seen by social worker`<br>`snomed-ct\|308440001\|Referral to social worker`<br>`snomed-ct\|306238000\|Referral to Social Services`<br>`snomed-ct\|183959009\|Social services help declined` |
| Bindung | extensible · mapped |
| Mappings | obds: `{Diagnose\|OP\|ST\|SYST\|Verlauf}/Modul_Allgemein/Sozialdienstkontakt` (Datum_N_Typ: Datum oder „N“, 0..1 je Meldung; Felder 25.1–25.3)<br>fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (MII Basis 2026.0.1; coding:sct 2658000; performed[x] Pflicht)<br>fhir-r4-base: Procedure (status completed \| not-done; encounter stationär oder ambulant); Vermittlung als ServiceRequest (308440001) |
| Datenflüsse | Tumordokumentation (capture, Pflicht: Kennzahl 6, EB 1.5.2); Krebsregister (transmit, optional: oBDS Sozialdienstkontakt) |
| Fundstellen / Zitate | 4 / 4<br>DKG-Datenblatt Lungenkrebszentren J2.1: Kennzahl 6 [Kennzahl (Zähler/Nenner)]; Tabellenblatt KB_Lunge (n/a) – Zitat<br>DKG-Erhebungsbogen Lungenkrebszentren J2: Kap. 1.5.2 Sozialarbeit – Angebot und Zugang [Anforderung]; EB 1.5.2 (n/a) – Zitat<br>oBDS-Feldliste 2021: Feld 25.1 Kontakt Art [XML-Schema 3.1.0: 0..1]; Feldseite feld/336 (n/a) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 8.6.1, Empf. 8.77 (Stadium IV); S. 287 (EK) – Zitat |
| Pflichtgrundlage | DKG-Kennzahl 6 (Datenblatt J2.1, derzeit ohne Sollvorgabe); DKG-Erhebungsbogen 1.5.2 |
| Herkunft | Kandidat `socialServiceCounselling`, Batch 10; Frage ergaenzungen-22 |
| Beziehungen | – (G1-Partner und Abgrenzungen in `issues`) |
| Offene Punkte | Gleiche Angabe in Phase followup: `mihub.lung.followup.rehabilitationAndSocialCounselling.v0.1` (G1)<br>Kennzahl 6 abgeleitet (Nenner Primärfälle und Patient:innen mit neu aufgetretenem Rezidiv oder Fernmetastasen)<br>Beratungen schon in der Diagnostik gehören nach ergaenzungen-22 in dieses Element; kein eigenes Element der Phase diagnostics<br>oBDS: nur ein Datum je Meldung; welches Datum gemeldet wird, bei der Freigabe festlegen<br>Abgrenzung zu `psychosocialCounsellingOffer` (followup, Entwurf), `subjectivePsychosocialSupportNeed` (treatment, Entwurf), `socialSituation` (primarycare), `oncologicalBaselineScreening` (treatment, Entwurf; hasPart erst nach Freigabe, r4-4)<br>S3-LL Kap. 7.3.2 (Aufklärung über sozialrechtliche Unterstützung) nicht übernommen<br>Inhalte der Beratung (soziale und finanzielle Lage) nicht in diesem Element erfassen |

### palliativeNeedsAssessmentTreatment

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Erfassung von Symptomen und Bedürfnissen ab Stadium IV (Therapiephase) |
| ID | `mihub.lung.treatment.palliativeNeedsAssessmentTreatment.v0.1` |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/treatment/palliativeNeedsAssessmentTreatment.yaml` |
| Phase · Datentyp · Kardinalität | treatment · dateTime · 0..* (Entität: alle Lungenkarzinome) |
| Codings | `snomed-ct\|225343006\|Assessment of needs` (Observation.code)<br>`snomed-ct\|718975008\|Integrated Palliative care Outcome Scale Patient Version (1 week recall period)`<br>`snomed-ct\|718973001\|Integrated Palliative care Outcome Scale Patient Version (3 day recall period)`<br>(Instrument, Observation.method) |
| Bindung | preferred · mapped |
| Mappings | fhir-r4-base: Observation (code 225343006; effectiveDateTime; method = Instrument; component = Dimension und Ergebnis; derivedFrom → QuestionnaireResponse des Instruments)<br>kein Feld im oBDS 3.1.0; kein Profil in MII KDS Onkologie 2026.0.3 oder mCODE STU4 |
| Datenflüsse | Tumordokumentation (capture, Pflicht: Kennzahl 30; im oBDS kein Feld) |
| Fundstellen / Zitate | 5 / 2<br>DKG-Datenblatt Lungenkrebszentren J2.1: Kennzahl 30 [Kennzahl (Zähler/Nenner); ohne Sollvorgabe]; Tabellenblatt KB_Lunge (n/a) – Zitat<br>DKG-Erhebungsbogen Lungenkrebszentren J2: Kap. 9.1 Palliativversorgung [Anforderung]; EB 9.1 (n/a) – Zitat<br>S3-LL Palliativmedizin 3.0: Kap. 5.2, Empf. 5.1; S. 52 (EK) – ohne Zitat (Zitatregel)<br>S3-LL Palliativmedizin 3.0: Kap. 5.2, Empf. 5.2; S. 52 (EK) – ohne Zitat (Zitatregel)<br>S3-LL Lungenkarzinom 5.1: Kap. 8.2, Statement 8.6; S. 203 (EK) – ohne Zitat, aus dem Bestandselement `symptomAssessmentInstrument` übernommen |
| Pflichtgrundlage | DKG-Kennzahl 30 (Datenblatt J2.1, ohne Sollvorgabe); zusätzlich S3-LL Palliativmedizin Empf. 5.1 (gilt auch für das G1-Element) |
| Herkunft | Kandidat `palliativeNeedsAssessment`, Batch 11; Frage ergaenzungen-5 |
| Beziehungen | – (G1-Partner und Abgrenzungen in `issues`) |
| Offene Punkte | Gleiche Angabe in Phase palliative: `mihub.lung.palliative.palliativeNeedsAssessment.v0.1` (G1; paralleler Entwurf)<br>Kennzahl 30 abgeleitet: Nenner Primärfälle Stadium IV und Patient:innen mit neu aufgetretenem Rezidiv und/oder Fernmetastasen (Stadium aus `tnmStage`); nur MIDOS oder IPOS erfüllen den Zähler<br>MIDOS 2 ohne Standardcode (siehe „Nicht gefunden / offen“)<br>S3-LL Palliativmedizin QI 10 und QI 4 im G1-Element der Phase palliative; ob QI 10 auch die Therapiephase erfasst, bei der Freigabe klären<br>Instrument als Komponente des Elements (Zuschnitt); in der Phase palliative ist `symptomAssessmentInstrument` die Teilangabe des G1-Elements<br>Abgrenzung zu `oncologicalBaselineScreening` (treatment, Entwurf; hasPart erst nach Freigabe, r4-4), `palliativeCareInTreatmentPlanning` (treatment, Entwurf), `earlyPalliativeReferral` (surveillance, Bestand)<br>Ergebniswerte je Dimension offen<br>psychische und spirituelle Belastungen schutzbedürftig: Einwilligung und Zugriffsregeln klären |

## Nicht gefunden / offen

| Thema | Ergebnis der Suche | betroffen |
| --- | --- | --- |
| Zufallsbefund (Entdeckung bei Bildgebung aus anderer Indikation) | Kein passendes Konzept: Suche „incidental“, „incidental finding“, „incidentally“, „discovered“, „found by chance“ in SNOMED CT International 20260701 und „Zufallsbefund“ in der Germany Edition ohne Treffer. 261087003 „Incidental“ ist ein qualifier value und nur als Näherung in `value_set.notes` genannt. Bis zur Festlegung `CodeableConcept.text`. | `presentingSymptom` |
| Weitere Initialsymptome | Die 9 Codes decken S3-LL Tab. 18 ab; Onkopedia NSCLC Tabelle 1 ist nicht einzeln abgeglichen. ICD-10-GM-Symptomcodes (Kapitel XVIII) nicht ergänzt, wie bei `reasonForEncounter`. | `presentingSymptom` |
| LOINC-Antwortcodes ECOG in der MII-ConceptMap | Die ConceptMap `mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc` (MII KDS Onkologie 2026.0.3) bildet 0–4 auf LA9622-2, LA9623-0, LA9624-8, LA9625-5, LA9626-3 ab. Keiner dieser Codes ist in LOINC 2.83 vorhanden (`$lookup`: not-found). Die gültigen Codes der Antwortliste LL529-9 „ECOG_Performance status“ sind LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ (am Server geprüft; LA9627-6 „Dead“ wird nicht als Messwert erfasst). Die falschen Codes stehen auch in den Bestandselementen `ecogPerformanceStatus` (followup) und `ecogPerformanceStatusSurveillance` (surveillance) und in deren Kopien unter `entwuerfe/ergaenzungen`; dort nicht geändert (außerhalb des Auftrags). Vorschlag: bei der Freigabe korrigieren und der MII melden. | `ecogPerformanceStatusDiagnostics`; Hinweis für `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance` |
| ECOG „U“ (unbekannt) | Datentyp integer hat kein Pendant für „U“, das MII-Profil (required 0–4, U) und das oBDS-Pflichtfeld verlangen. Nur beim Export abbildbar. | `ecogPerformanceStatusDiagnostics` |
| Karnofsky-Index bei Erstdiagnose | Im oBDS gleichwertig zulässig; eigene Profile in MII und mCODE. Kandidat `karnofskyPerformanceStatus` (Priorität C) nicht entworfen. | `ecogPerformanceStatusDiagnostics` |
| Sozialdienst: kein Kontakt, Inhalt der Beratung | Für „kein Kontakt“ (oBDS „N“) kein Code; abbildbar über `Procedure.status = not-done`. Inhalte (z. B. 171001002 „Counseling about benefits“) nur als `Procedure.reasonCode`. 410311006 „Social work/counseling education, guidance, and counseling“ ist inaktiv und wurde verworfen. Das MII-Profil Sozialdienst (Pattern 306238000) gilt nur im Modul Mamma; verwendet ist das Basisprofil Prozedur. | `socialServiceCounselling` |
| MIDOS 2 | Weder SNOMED CT noch LOINC führen MIDOS 2; 451021004 „Edmonton Symptom Assessment System“ bezeichnet das Original. Möglich: projekt-lokaler Platzhalter `MIDOS2` (wie in `symptomAssessmentInstrument`) oder der Katalogcode `midos-midos2` des MII-Moduls PRO (Paket in diesem Lauf nicht geprüft). | `palliativeNeedsAssessmentTreatment` |
| Dimensionen der Bedarfserhebung | Vorschlag für `Observation.component.code` nur in `value_set.notes`: körperlich 409060008, psychisch 371585000, sozial 1085651000000100 (International Edition, Elternkonzept 225343006), spirituell 105408001. Für den Informationsbedarf kein Code gefunden. Die Quellen nennen keine Wertebereiche für das Ergebnis je Dimension. | `palliativeNeedsAssessmentTreatment` |
| Profil für Bedarfserhebung und Initialsymptome | Kein Profil in MII KDS Onkologie 2026.0.3 oder mCODE STU4 (4.0.0); daher nur FHIR-R4-Basis. | `presentingSymptom`, `palliativeNeedsAssessmentTreatment` |

Nicht entworfen: keiner.

## Prüfläufe

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 4 Entwürfe | 21 Codings, Zusammenfassung OK=21 (keine LOCAL, NOT-FOUND, INACTIVE, ERROR, UNKNOWN-SYSTEM); Exit-Code 0; Anzeigetexte im Entwurf und am Server in allen 21 Fällen gleich (eigener Abgleich der JSON-Ausgabe) |
| `CodeSystem/$lookup` der Codes, die nur in `value_set.notes` oder `issues` genannt sind | SNOMED CT 20260701 aktiv: 1371267004, 1371266008, 171001002, 718967002, 718971004, 451021004, 409060008, 371585000, 1085651000000100, 105408001, 261087003 (qualifier value); inaktiv und als inaktiv vermerkt: 410311006. LOINC 2.83 vorhanden: LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“; nicht vorhanden: LA9622-2, LA9623-0, LA9624-8, LA9625-5, LA9626-3 |
| `check_draft.py` (Prüfwerkzeug des Laufs; Schema und Konsistenzregeln von `scripts/validate.py`) über die 4 Entwürfe | 4/4 OK, 0 Fehler |
| `check_draft.py` über alle Entwürfe unter `entwuerfe/neu` (Stand bei Abschluss dieses Laufs) | 149/174 OK; alle 25 Fehler sind Beziehungsziele anderer Entwürfe auf geplante IDs paralleler Entwürfe (`systemicTherapyRegimenTreatment` 13, `resectionPathologyReport` 10, `adverseEventCtcaeTreatment` 1, `depressionScreening` 1); keiner betrifft die Entwürfe dieser Gruppe |
| Zitate | 16 von 20 Fundstellen mit `quote`, alle wörtlich aus `kandidaten.json` (eigener Abgleich: jedes Zitat ist mit einem Zitat in `kandidaten.json` identisch), alle unter 600 Zeichen (längstes 231); keine Zitate aus S3-LL Palliativmedizin, ESMO, NICE, ERS, IASLC, ESCAT oder EORTC |
| Mapping-Ziele | oBDS-Pfade gegen `oBDS_v3.1.0.xsd`; MII-URLs in den Paketlisten (Onkologie 2026.0.3, Basis 2026.0.1); mCODE über `http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-ecog-performance-status`; FHIR-R4-Basis über `http://hl7.org/fhir/StructureDefinition/<Ressource>` |
| Personendaten und lokale Pfade | in den 4 Entwürfen und in diesem Bericht keine |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (KI-Agent, Haltung: Fehler finden). Geprüft wurden alle 4 Entwürfe:

- **Codings:** jedes Coding und jeder in `value_set.notes` oder `issues` genannte Code mit `CodeSystem/$lookup` am MII TermServ (FSN, semantic tag, Elternkonzepte, Status); Alternativen per `ValueSet/$expand` (eigene Suche nach „incidental“, „incidentally“, „incidental finding“, „chance finding“, „Lung cancer detected“, „found on imaging“); die Unterbegriffe von `2658000` per `isa`. Mit `ValueSet/$validate-code`: `2658000` ist in `procedures-sct` (MII Prozedur) enthalten, `LA9622-7` „Fully active, able to carry on all pre-disease performance without restriction“ in LOINC LL529-9 „ECOG_Performance status“.
- **Fundstellen:** jede Fundstelle gegen `kandidaten.json` (Quelle, Fassung, Abschnitt, Fundort, Grad, Evidenzlevel, URL, Abruf, Zitat). Die beiden aus dem Bestand übernommenen Fundstellen wurden gegen das Bestandselement geprüft (Empf. 8.80 gegen `ecogPerformanceStatus`, Statement 8.6 gegen `symptomAssessmentInstrument`).
- **Mappings:** jedes Mapping gegen die Canonical-Liste der Pakete und gegen diese Profile und Ressourcen:
  - MII-Profil ECOG: Pattern `423740007` bzw. `89262-0` „ECOG Performance Status [Interpretation]“; `value[x]` nur CodeableConcept, `coding:obds` 1..1 required.
  - MII Prozedur: `coding:sct` required an `procedures-sct`, `performed[x]` 1..1.
  - mCODE ECOG: `code` `89247-1` „ECOG Performance Status score“, `valueInteger`, `interpretation` required an LL529-9 „ECOG_Performance status“.
  - MII-ConceptMap ECOG–LOINC: Befund der Entwurfs-Agent:in bestätigt; `LA9622-2` und `LA9626-3` gibt es in LOINC 2.83 nicht.
  - XSD `oBDS_v3.1.0.xsd`: `Diagnose/Allgemeiner_Leistungszustand` 1..1 mit 0–4, U und 10 %–100 %; `Modul_Allgemein/Sozialdienstkontakt` (`Datum_N_Typ`, 0..1) in Diagnose, OP, ST, SYST und Verlauf.
- **Entscheidungen und Regeln:** ergaenzungen-5, -22, -24 und -26 sowie die Grundsatzregeln R1–R10.
- **Dubletten:** `scripts/check-duplicates.py` gegen den Bestand meldet nur die G1-Partner und `functionalStatus`. Der eigene Vergleich mit den übrigen 182 neuen Entwürfen (Codes und Wortähnlichkeit) ergab keine Dublette.

Die Tabellen in den Abschnitten oben zeigen den Stand vor der Gegenprüfung. Maßgeblich sind die YAML-Dateien und die folgende Tabelle. `provenance.history` bleibt unverändert, weil es sich um die Erstfassung dieses Laufs handelt (wie bei den Gegenprüfungen n1–n10).

| Element | Feld | vorher | nachher | Grund |
| --- | --- | --- | --- | --- |
| `socialServiceCounselling` | `value_set.codings` | 5 Codes, darunter `185283008` Seen by social worker (finding) und `306238000` Referral to Social Services | 3 Codes: `2658000` Beratung, `308440001` Vermittlung, `183959009` abgelehnt | `185283008` bezeichnet denselben Kontakt wie `2658000`: Ein Ereignis wäre doppelt codierbar, und die Kennzahl 6 müsste beide Codes zählen. `306238000` ist laut Entwurf selbst die Überweisung (Pattern des Mamma-Profils) und überschneidet sich mit `308440001`. Beide Codes stehen jetzt mit Grund in `value_set.notes`. |
| `socialServiceCounselling` | `value_set.notes` | „Unterbegriffe 1371267004 persönlich und 1371266008 aus der Ferne“ | `1371266008` Remote social service interview ist als eigenes Konzept genannt, nicht als Unterbegriff von `2658000` (Eltern `185316007` Indirect encounter, `410606002` Social service procedure). Hinweis: bei der Auswertung der Kennzahl 6 einschließen. | `$expand isa/2658000` liefert nur `2658000` und `1371267004`. Die Aussage im Entwurf war falsch, und eine Abfrage über die Unterbegriffe von `2658000` würde die Beratung aus der Ferne übersehen. |
| `socialServiceCounselling` | `evidence.guideline_references`, `issues` | S3-LL Lungenkarzinom Empf. 8.77 mit Zitat unter `evidence` (4 Fundstellen) | Empf. 8.77 steht mit Fundort in `issues`, zusammen mit Kap. 7.3.2 (3 Fundstellen) | Grundsatzregel „Fundstellen ohne umgesetzte Angabe“: Empf. 8.77 verlangt, die Möglichkeiten der Sozialberatung anzusprechen (Aufklärung). Das Element erfasst aber die Beratung durch den Sozialdienst. Kap. 7.3.2 hatte der Entwurf mit derselben Begründung schon ausgelassen. |
| `socialServiceCounselling` | `provenance.verification` | 5 Codes; 4 Fundstellen mit Zitat; Berichte 07, 03, ng2 | 3 Codes; 3 Fundstellen mit Zitat; Berichte 07, ng2 | Folge der Änderungen oben |
| `palliativeNeedsAssessmentTreatment` | `definition_de` | ohne Angehörige; „mit einem validierten Instrument (MIDOS 2 oder IPOS)“ | „von Patient:in und Angehörigen … mit einem validierten mehrdimensionalen Instrument (z. B. MIDOS 2 oder IPOS)“ | Der Kandidat, die zitierten Empf. 5.1 und 5.2 und das G1-Element `palliativeNeedsAssessment` nennen die Angehörigen und validierte Instrumente allgemein. Die Beschränkung auf MIDOS und IPOS gilt nur für die Kennzahl 30 (steht in `instruction_de` und `issues`). Die alte Definition widersprach dem offenen Punkt zu ESAS und Distress-Thermometer. |
| `palliativeNeedsAssessmentTreatment` | `iso13972_metadata.type` | `evaluation` | `observation` | wie im G1-Element `palliativeNeedsAssessment` und im Bestandselement `symptomAssessmentInstrument` |
| `palliativeNeedsAssessmentTreatment` | `issues` | – | neuer Punkt „G1-Abgleich offen“ | Die gleiche Angabe ist in zwei Phasen verschieden codiert und abgebildet: im G1-Element `710824005`, OPS 1-773/1-774 und MII-Prozedur, hier `225343006` und Observation. `710824005` ist in der Phase treatment schon der Code von `oncologicalBaselineScreening`. Ohne Abgleich lassen sich die beiden Elemente nicht gemeinsam auswerten. |
| `ecogPerformanceStatusDiagnostics` | `issues` (LOINC-Antwortcodes) | „Die offenen Punkte von ecogPerformanceStatus übernehmen die Codes der ConceptMap“ | die Mapping-Hinweise von `ecogPerformanceStatus` und `ecogPerformanceStatusSurveillance` sowie ein offener Punkt von `ecogPerformanceStatus` | Die falschen Codes stehen auch in den MII-Mapping-Hinweisen beider Bestandselemente, nicht nur im offenen Punkt. |
| `ecogPerformanceStatusDiagnostics` | `issues` (Verwandt) | nur Entwürfe | zusätzlich `functionalStatus` (palliative, Bestand; gleiche Codings `89262-0` „ECOG Performance Status [Interpretation]“ und `423740007`) | `check-duplicates.py` meldet die Überschneidung der Codings. Laut Kandidat ist ECOG im Bestand dreifach vorhanden, einmal davon in `functionalStatus`. |

Ohne Änderung bestätigt:

- **Codes:**
  - Alle 19 verbleibenden Codings sind aktiv (SNOMED CT International 20260701, LOINC 2.83).
  - Die semantic tags passen zur Rolle im Entwurf: Symptome als finding, `30760008` als disorder (vermerkt), `84387000` Asymptomatic (finding), `423740007` (observable entity), `2658000` und `308440001` (procedure), `183959009` (situation), `225343006` (procedure), IPOS als assessment scale.
  - Die Codes, die nur in den Notizen stehen, sind ebenfalls aktiv; `410311006` ist inaktiv, wie im Entwurf vermerkt.
  - Für „Zufallsbefund“ gibt es auch nach der eigenen Suche keinen passenden Code. Treffer waren nur `261087003` (qualifier value) und organspezifische Incidentalome.
- **Fundstellen:** Alle 15 Zitate stehen wörtlich in `kandidaten.json` (QI 7 aus `stageIIIAN2Subgroup`, Empf. 8.34 aus `baselineLaboratoryPanel`). Es gibt keine Zitate aus der S3-LL Palliativmedizin, aus ESMO, NICE, ERS, IASLC, ESCAT oder EORTC. Grade und Fundorte stimmen mit dem Kandidaten bzw. dem Bestand überein. Die Pflichtgrundlage ist vollständig belegt und steht jeweils zuerst:
  - `ecogPerformanceStatusDiagnostics`: QI 2, oBDS 12.1, Kennzahl 26;
  - `socialServiceCounselling`: Kennzahl 6, EB 1.5.2;
  - `palliativeNeedsAssessmentTreatment`: Kennzahl 30.
  - Pall QI 10 und QI 4 stehen bei `palliativeNeedsAssessmentTreatment` zu Recht in `issues`, weil sie zur Phase palliative gehören.
- **Mappings und Struktur:** Die MII-, mCODE- und FHIR-R4-Canonicals sind in der Paketliste vorhanden. `specializes` → `ecogPerformanceStatus` folgt dem Bestandselement `ecogPerformanceStatusSurveillance`. Die G1-Hinweise haben den vorgegebenen Wortlaut. Bei `socialServiceCounselling` und `palliativeNeedsAssessmentTreatment` stehen Hinweise zu sensiblen Angaben. Kein Entwurf nutzt den Datentyp `code` (R1).
- **Abgrenzungen:** `presentingSymptom` ist zu Recht kein G1-Fall. Der Zuschnitt gegenüber `initialClinicalEvaluation`, `paraneoplasticSyndrome` und `pretherapeuticWeightLoss` ist stimmig. Gemeinsame Codes mit anderen Entwürfen gibt es nur bei `dyspneaProxyAssessment` und `hemoptysis` (palliative, anderer Zweck).

Prüfläufe nach der Gegenprüfung:

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 4 Entwürfe | 19 Codings, Zusammenfassung OK=19; keine LOCAL, NOT-FOUND, INACTIVE, ERROR oder UNKNOWN-SYSTEM; Exit-Code 0; Anzeigetexte in allen 19 Fällen wie vom Server (Abgleich der JSON-Ausgabe) |
| `check_draft.py` über die 4 Entwürfe | 4/4 OK |
| `check_draft.py` über `entwuerfe/neu` (186 Dateien, Stand dieser Prüfung) | 185/186 OK. Der einzige Fehler liegt in `palliative/preferredPlaceOfCareAndDeath.yaml` (andere Gruppe): Das Ziel `mihub.lung.palliative.advanceCarePlanning.v0.2` ist die Kopie unter `entwuerfe/ergaenzungen`. Zusammen mit `entwuerfe/ergaenzungen` geprüft: 228/228 OK. |
| Zitate | 15 von 19 Fundstellen mit `quote`, alle wörtlich aus `kandidaten.json` |
| Personendaten und lokale Pfade | in den 4 Entwürfen und in diesem Bericht keine |

## Offen nach der Gegenprüfung

- **G1 `palliativeNeedsAssessmentTreatment` ↔ `palliativeNeedsAssessment`:** Die beiden Elemente weichen voneinander ab:
  - Codes: hier `225343006`, dort `710824005` sowie OPS 1-773 und 1-774;
  - Abbildung: hier Observation, dort MII-Prozedur und QuestionnaireResponse;
  - Instrument: hier als Komponente, dort als Teilangabe `symptomAssessmentInstrument`;
  - `tumor_entity`: hier `lung_cancer_any`, dort NSCLC und SCLC.

  Bei der Integration angleichen. Dabei beachten: `710824005` ist in der Phase treatment schon der Code des Sammelelements `oncologicalBaselineScreening`. Vorschlag: In beiden Elementen OPS 1-773/1-774 und einen gemeinsamen SNOMED-Code führen, der sich vom Code des Sammelelements unterscheidet.
- **G1 `socialServiceCounselling` ↔ `rehabilitationAndSocialCounselling` (Bestand):** Datentyp und Codes unterscheiden sich:
  - Datentyp: hier dateTime, dort CodeableConcept;
  - Codes: hier `2658000`, dort `171001002`, `410606002`, KDL `AM190203` und `308440001` (gemeinsam ist nur `308440001`);
  - Umfang: Die Bestandsdefinition ist breiter (Rehabilitation, sozialrechtliche Ansprüche).

  Die Zuordnung G1 folgt der Entscheidung ergaenzungen-22. Bei der Freigabe bestätigen, ob „gleiche Angabe“ zutrifft oder ob die Elemente nur verwandt sind.
- **LOINC-Antwortcodes ECOG:** Die MII-ConceptMap und die Mapping-Hinweise bzw. offenen Punkte der Bestandselemente `ecogPerformanceStatus` und `ecogPerformanceStatusSurveillance` (auch in deren Kopien) nennen nicht existierende Codes. Den Bestand nach Freigabe korrigieren und die MII informieren. Das liegt außerhalb dieses Auftrags.
- **Onkopedia NSCLC Kap. 5.6:** Die Stelle steht im Diagnose-Kapitel. Sie wird im Bestandselement `ecogPerformanceStatus` zitiert, und die Kopie `ecogPerformanceStatusSurveillance` nennt sie als Beleg für ECOG bei Erstdiagnose. Im Entwurf steht sie wegen der Höchstzahl von 8 Fundstellen und der Zitatregel nur in `issues`. Bei der Freigabe entscheiden, ob sie eine der Hintergrund-Fundstellen (Tab. 19 oder Empf. 8.34) ersetzt.
- **Offene Punkte aus der Entwurfsfassung, unverändert:**
  - ECOG: „U“ ohne Integer-Pendant, Karnofsky, Zeitpunkt;
  - `presentingSymptom`: Code für „Zufallsbefund“, Abgleich mit Onkopedia NSCLC Tab. 1, ICD-10-GM;
  - `palliativeNeedsAssessmentTreatment`: Code für MIDOS 2, Ergebniswerte je Dimension, Geltungsbereich von QI 10;
  - `socialServiceCounselling`: welches Datum an das oBDS gemeldet wird.
