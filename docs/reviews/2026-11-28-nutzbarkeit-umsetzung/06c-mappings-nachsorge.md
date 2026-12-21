# Mappings der Nachsorge und MII-Versionsangaben aller Phasen — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Mappings prüfen und angeben“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

> **Nachtrag 2026-12-03:** Die Maintainer:in hat alle in der Freigabe-Tabelle mit „ja“ empfohlenen Einträge freigegeben; sie stehen jetzt in den Elementen (`docs/audit-log.md` §17.6). Die mit „nein“ markierten Einträge sind nicht übernommen. Der Text darunter beschreibt den Stand vor der Übernahme. Die Kurzfassung zählt `M-14` und `M-15` noch als empfohlen (53 / 3); beide sind durch `S18` und `S28` ersetzt und stehen in der Tabelle auf „nein“. Übernommen sind 51 der 56 Änderungen.

## 1. Kurzfassung

- **Geprüft:** alle 34 Elemente in `elements/follow-up/` (49 Mapping-Einträge in 28 Elementen), dazu die 15 MII-Mappings ohne Version in allen Phasen und 8 Mappings aus `elements/primary-care/` als Stichprobe.
- **Ergebnis:** Die Prüfung fand kein inhaltlich falsches Nachsorge-Mapping. Canonical-URLs, Pfade und Versionen stimmen mit den am 2026-11-28 veröffentlichten Paketen überein. Es fehlen Ziele, Versionsangaben und Formangaben.
- **Vorschlag:** 56 Einzeländerungen in 39 Dateien: 25 neue Einträge (17 Elemente), 16 ersetzte Einträge, 15 ergänzte Hinweise. 53 sind zur Übernahme empfohlen, 3 nicht.

| Gruppe | Änderungen | empfohlen | nicht empfohlen |
| --- | --- | --- | --- |
| `formale-korrektur` | 16 | 16 | 0 |
| `versionsangabe` | 15 | 15 | 0 |
| `spezifisches-ziel` | 12 | 12 | 0 |
| `generisch-kein-standard` | 4 | 4 | 0 |
| `naeherung` | 6 | 5 | 1 |
| `international` | 3 | 1 | 2 |
| Summe | 56 | 53 | 3 |

- **Nicht empfohlen:** Y-11 und Y-27 (mCODE, geringer Zusatznutzen) und Y-19c (oBDS 17.1 als Näherung, erst nach Rückfrage bei der Tumordokumentation).
- **Kein nationales Standardziel** gibt es für 6 Nachsorge-Elemente (Abschnitt 6). Alle 6 Elemente, die heute kein Mapping haben, bekommen mindestens einen Eintrag (zusammen 13).
- **Versionen:** Die 15 MII-Mappings ohne Version zeigen alle auf Basismodule. Richtig ist `kerndatensatz.base` 2026.0.1 (14 Einträge) und `kerndatensatz.laborbefund` 2026.0.3 (1 Eintrag).
- **Zähler nach Übernahme aller Änderungen:** Mapping-Einträge 153 → 178 (nur Empfohlenes: 175), Elemente mit Mapping 81 → 87, MII-Einträge 72 → 86, Einträge ohne `profile_or_url` 28 → 21.
- **FDPG:** Heute trifft bei 8 von 34 Nachsorge-Elementen ein MII-Mapping ein Kriterium der Kohortenselektion. Mit den Vorschlägen wären es bis zu 17 (Abschnitt 9).
- **Zu entscheiden:** 12 Fragen (E1–E12, Abschnitt 11). 11 Änderungen hängen an keiner dieser Fragen.
- **Überschneidung:** M-14 und M-15 betreffen dieselben Einträge wie der Vorschlag zum Teilpaket Surveillance. Dort nur einen der beiden Texte übernehmen (Abschnitt 13).
- **Technische Prüfung:** Alle 56 Änderungen sind per Skript gegen `schemas/data-element.schema.json` und gegen den heutigen Stand der YAML-Dateien geprüft (0 Fehler). Im Repo wurde nichts geändert.

## 2. Zustimmungstabelle

Eine Zeile je Änderung, sortiert nach Element. Elemente ohne Zusatz liegen in `elements/follow-up/`.

- **ID:** `Y-nn` = YAML-Baustein für das Nachsorge-Element Nr. nn (alphabetisch), mit `a`–`d` bei mehreren Einträgen. `T-nn` = kleine Textänderung am Nachsorge-Element Nr. nn. `M-nn` = Versionsangabe für das MII-Mapping Nr. nn aus Abschnitt 8. `Z-nn` = Zusatzhinweis zum selben Eintrag.
- **Gruppe:** `formale-korrektur` = vorhandener Eintrag war unvollständig. `versionsangabe` = fehlende Version ergänzt. `spezifisches-ziel` = Profil oder Feld, das den Inhalt des Elements trägt. `generisch-kein-standard` = FHIR-R4-Basisressource, weil ein nationales Ziel fehlt (bei Y-12b: weil ein Code für das Instrument fehlt). `naeherung` = das Ziel deckt nur einen Teil ab oder erfasst etwas Verwandtes. `international` = mCODE. Die Gruppen sind bei der Aufbereitung vergeben worden, nicht in der Recherche.
- **Empfehlung:** „ja“ = jetzt übernehmen, „nein“ = warten oder nicht übernehmen. In Klammern die Entscheidung aus Abschnitt 11, von der die Änderung abhängt.
- **Sicherheit:** wie sicher das Ziel in der genannten Version existiert und fachlich passt. Nennt die Recherche zwei Werte (Profil und Passung), steht hier der niedrigere.

| ID | Element | Gruppe | Ziel in einem Satz | Empfehlung übernehmen ja/nein | Sicherheit | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| T-01 | `abdominalUltrasoundFollowUp` | `formale-korrektur` | Sonografie Abdomen → MII Bildgebung: Hinweis ergänzt, dass die Bildgebungsprozedur Procedure.basedOn 1..* verlangt | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| M-04 | `acuteIntercurrentIllness` (`primary-care`) | `versionsangabe` | Akute Erkrankung → MII Diagnose: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| M-05 | `birthYear` (`primary-care`) | `versionsangabe` | Geburtsjahr → MII Person: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Y-03a | `brainMriFinding` | `spezifisches-ziel` | Schädel-MRT-Befund → MII Onkologie Verlauf, Komponente Fernmetastasen_Verlauf (FHIR-Gegenstück zu oBDS 17.5) | ja (E3) | mittel | [Q7](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources) |
| Y-03b | `brainMriFinding` | `spezifisches-ziel` | Neue Hirnmetastase → MII Onkologie Fernmetastasen, Lokalisation BRA mit Datum (FHIR-Gegenstück zu oBDS 11.1/11.2) | ja (E3) | mittel | [Q7](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources) |
| Y-04a | `brainMriHighRisk` | `spezifisches-ziel` | Schädel-MRT bei Hochrisiko → MII Bildgebung, ImagingStudy.started (Modalität MR) | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| Y-04b | `brainMriHighRisk` | `spezifisches-ziel` | Schädel-MRT bei Hochrisiko → MII Prozedur mit OPS 3-800 bzw. 3-820 und Datum | ja (E2) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-05 | `bronchoscopyFollowUp` | `versionsangabe` | Bronchoskopie → MII Prozedur: Version (Basis 2026.0.1), Kode-Pfad und Hinweise ergänzt; Canonical unverändert | ja (E1) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| M-06 | `cancerDiagnosis` (`primary-care`) | `versionsangabe` | Krebsdiagnose → MII Diagnose: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| T-06 | `chestXRayFollowUp` | `formale-korrektur` | Röntgen Thorax → MII Bildgebung: Hinweis ergänzt, dass die Bildgebungsprozedur Procedure.basedOn 1..* verlangt | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| M-07 | `comorbidity` (`primary-care`) | `versionsangabe` | Komorbiditäten → MII Diagnose: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| T-07 | `ctAbdomenFollowUp` | `formale-korrektur` | CT Abdomen → MII Bildgebung: Hinweis ergänzt, dass die Bildgebungsprozedur Procedure.basedOn 1..* verlangt | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| Y-07 | `ctAbdomenFollowUp` | `spezifisches-ziel` | CT Abdomen → MII Prozedur mit OPS 3-207 bzw. 3-225 und Datum | ja (E2) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-08 | `ctThoraxFinding` | `spezifisches-ziel` | CT-Thorax-Befund → MII Onkologie Verlauf: Gesamtbeurteilung und drei Komponenten (FHIR-Gegenstück zu oBDS 17.1–17.5) | ja (E3) | hoch | [Q7](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources) |
| T-09 | `ctThoraxScan` | `formale-korrektur` | CT Thorax → MII Bildgebung: Hinweis ergänzt, dass die Bildgebungsprozedur Procedure.basedOn 1..* verlangt | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| Y-09 | `ctThoraxScan` | `spezifisches-ziel` | CT Thorax → MII Prozedur mit OPS 3-202 bzw. 3-222 und Datum | ja (E2) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-11 | `curativeTreatmentModality` | `international` | Kurative Therapiemodalität → mCODE-Prozedurprofile mit Erweiterung treatmentIntent (kurativ); geringer Zusatznutzen | nein (E6) | mittel | [Q17](https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-cancer-related-surgical-procedure.html) |
| Y-12a | `distressThermometerScore` | `spezifisches-ziel` | Distress-Thermometer → MII PRO Score-Instanz, Wert als valueQuantity {score}; Code für das Instrument fehlt | ja (E7) | mittel | [Q11](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/tree/v2026.7.0/fsh-generated/resources) |
| Y-12b | `distressThermometerScore` | `generisch-kein-standard` | Distress-Thermometer → FHIR R4 Observation.valueInteger (0–10) als Übergang, mit lokalem Code | ja (E7) | mittel | [Q18](https://hl7.org/fhir/R4/observation.html) |
| Y-14 | `ecogPerformanceStatus` | `international` | ECOG → mCODE ECOGPerformanceStatus, valueInteger; Code dort LOINC 89247-1 „ECOG Performance Status score“ statt 89262-0 „ECOG Performance Status [Interpretation]“ | ja (E6) | hoch | [Q17](https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-ecog-performance-status.html) |
| Y-16 | `firstFollowUpVisitDate` | `formale-korrektur` | Erstvorstellung Nachsorge → FHIR R4 Encounter.period.start: Canonical-URL und Version ergänzt | ja (E9) | hoch | [Q18](https://hl7.org/fhir/R4/encounter.html) |
| T-17 | `followUpHistoryFinding` | `formale-korrektur` | Nachsorge-Anamnese → FHIR R4: resource nur noch „Observation“ statt drei Ressourcen; Pfad und Hinweise unverändert | ja | hoch | [Q18](https://hl7.org/fhir/R4/observation.html) |
| Y-18 | `followUpInterval` | `generisch-kein-standard` | Nachsorgeintervall → FHIR R4 CarePlan.activity.detail.scheduledTiming; kein nationales Ziel vorhanden | ja | mittel | [Q18](https://hl7.org/fhir/R4/careplan.html) |
| Y-19a | `followUpVisitDate` | `versionsangabe` | Nachsorgetermin → MII Fall, Encounter.period.start: Version (Basis 2026.0.1) und Hinweise ergänzt | ja (E1) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-19b | `followUpVisitDate` | `formale-korrektur` | Nachsorgetermin → FHIR R4 Encounter.period.start: Canonical-URL und Version ergänzt | ja (E9) | hoch | [Q18](https://hl7.org/fhir/R4/encounter.html) |
| Y-19c | `followUpVisitDate` | `naeherung` | Nachsorgetermin → oBDS 17.1 Untersuchungsdatum Verlauf; nur Näherung, erst nach Rückfrage | nein (E8) | mittel | [Q14](https://basisdatensatz.de/feld/219/untersuchungsdatum-verlauf) |
| Y-20 | `laboratoryTestFollowUp` | `versionsangabe` | Laborparameter → MII Laborbefund (ObservationLab): Version 2026.0.3, Datumspfad und Hinweise ergänzt | ja (E1) | hoch | [Q5](https://github.com/medizininformatik-initiative/kerndatensatzmodul-labor/tree/2026.0.3) |
| M-08 | `lastPracticeContactDate` (`primary-care`) | `versionsangabe` | Letzter Praxiskontakt → MII Fall: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| M-09 | `patientContactMasterData` (`primary-care`) | `versionsangabe` | Kontakt- und Adressangaben → MII Person: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Z-09 | `patientContactMasterData` (`primary-care`) | `formale-korrektur` | Kontaktangaben → MII Person: Hinweis, dass telecom und communication im Profil nicht ausgeprägt sind | ja (E10) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| M-10 | `patientName` (`primary-care`) | `versionsangabe` | Name der Patient:in → MII Person: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| T-21 | `petCtFollowUp` | `formale-korrektur` | PET-CT → MII Bildgebung: Hinweis ergänzt, dass die Bildgebungsprozedur Procedure.basedOn 1..* verlangt | ja | hoch | [Q9](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources) |
| Y-21 | `petCtFollowUp` | `spezifisches-ziel` | PET-CT → MII Prozedur mit OPS 3-752 und Datum | ja (E2) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| M-14 | `postInductionEvaluationDate` (`surveillance`) | `versionsangabe` | Basisevaluation nach Induktion → MII Fall: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | nein (ersetzt durch S18 bzw. S28 im Teilpaket Surveillance) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Y-23a | `postTherapyComplication` | `naeherung` | Therapiefolge → oBDS 13.5 OP-Komplikationen und 15 Nebenwirkungen; nur teilweise abbildbar | ja (E4) | mittel | [Q14](https://basisdatensatz.de/feld/194/op-komplikationen) |
| Y-23b | `postTherapyComplication` | `naeherung` | OP-Komplikation → MII Onkologie Operation, Procedure.complication (FHIR-Gegenstück zu oBDS 13.5) | ja (E4) | mittel | [Q7](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources) |
| Y-23c | `postTherapyComplication` | `naeherung` | Folge von Strahlen- oder Systemtherapie → MII Onkologie Nebenwirkung (AdverseEvent: MedDRA, CTCAE-Grad) | ja (E4) | mittel | [Q7](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources) |
| Y-23d | `postTherapyComplication` | `spezifisches-ziel` | Therapiefolge als Diagnose → MII Diagnose, Condition.code (ICD-10-GM bzw. SNOMED) | ja (E4) | mittel | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-25a | `psychoOncologyReferral` | `naeherung` | Psychoonkologische Anbindung → oBDS 25 Kontakt Art PS; erfasst den Kontakt, nicht die Vermittlung | ja (E5) | mittel | [Q14](https://basisdatensatz.de/feld/336/kontakt-art) |
| Y-25b | `psychoOncologyReferral` | `generisch-kein-standard` | Psychoonkologische Anbindung → FHIR R4 ServiceRequest (SNOMED 309625004); kein allgemeines MII-Profil | ja | mittel | [Q18](https://hl7.org/fhir/R4/servicerequest.html) |
| Y-26 | `pulmonaryFunctionTest` | `spezifisches-ziel` | Lungenfunktionsprüfung → MII Prozedur (OPS 1-710/1-711 bzw. SNOMED 23426006); stabiles Ziel neben dem Ballot | ja (E2) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| M-11 | `reasonForEncounter` (`primary-care`) | `versionsangabe` | Beratungsanlass → MII Fall: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Z-11 | `reasonForEncounter` (`primary-care`) | `formale-korrektur` | Beratungsanlass → MII Fall: Hinweis, dass Encounter.reasonCode im Profil nicht ausgeprägt ist | ja (E10) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-27 | `recurrenceOrSecondPrimary` | `international` | Rezidiv oder Zweittumor → mCODE PrimaryCancerCondition (clinicalStatus recurrence); geringer Zusatznutzen | nein (E6) | mittel | [Q17](https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-primary-cancer-condition.html) |
| Y-28a | `rehabilitationAndSocialCounselling` | `naeherung` | Reha- und Sozialberatung → oBDS 25 Kontakt Art S (Sozialdienst); erfasst nur den Kontakt | ja (E5) | mittel | [Q14](https://basisdatensatz.de/feld/336/kontakt-art) |
| Y-28b | `rehabilitationAndSocialCounselling` | `formale-korrektur` | Reha- und Sozialberatung → FHIR R4 Procedure: URL ergänzt, eine Ressource; ServiceRequest steht in den Hinweisen | ja (E9) | mittel | [Q18](https://hl7.org/fhir/R4/procedure.html) |
| Y-29 | `rehabilitationMeasure` | `formale-korrektur` | Reha-Maßnahme → FHIR R4 ServiceRequest (beantragt) bzw. Procedure (durchgeführt): URL und Pfade ergänzt | ja (E9) | mittel | [Q18](https://hl7.org/fhir/R4/servicerequest.html) |
| M-12 | `responsiblePrimaryCarePhysician` (`primary-care`) | `versionsangabe` | Zuständige Hausarztpraxis → MII Person: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Z-12 | `responsiblePrimaryCarePhysician` (`primary-care`) | `formale-korrektur` | Hausarztpraxis → MII Person: Hinweis, dass Patient.generalPractitioner im Profil nicht ausgeprägt ist | ja (E10) | hoch | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-30 | `screeningProgramEnrolment` | `formale-korrektur` | Früherkennungsprogramm → FHIR R4 CarePlan.period.start: URL ergänzt, eine Ressource; kein Standardziel | ja (E9) | mittel | [Q18](https://hl7.org/fhir/R4/careplan.html) |
| Y-32 | `structuredFollowUpPlan` | `formale-korrektur` | Nachsorgeplan vorhanden → FHIR R4 CarePlan: URL ergänzt, Weg zum Wert statt Festwert im Pfad | ja (E9) | mittel | [Q18](https://hl7.org/fhir/R4/careplan.html) |
| M-15 | `surveillanceVisit` (`surveillance`) | `versionsangabe` | Verlaufskontroll-Visite → MII Fall: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | nein (ersetzt durch S18 bzw. S28 im Teilpaket Surveillance) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |
| Y-33 | `survivorshipCarePlan` | `formale-korrektur` | Survivorship Care Plan → FHIR R4 DocumentReference.type (LOINC 74156-1 „Oncology Plan of Care and Summary Note“): URL und Version ergänzt | ja (E9) | hoch | [Q25](https://hl7.org/fhir/R4/documentreference.html) |
| Y-34a | `tobaccoCessationCounselling` | `spezifisches-ziel` | Raucherentwöhnungsangebot → MII Prozedur mit SNOMED-Code und Datum | ja | mittel | [Q2](https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh) |
| Y-34b | `tobaccoCessationCounselling` | `generisch-kein-standard` | Raucherentwöhnungsangebot → FHIR R4 Procedure.code; Vermittlung als ServiceRequest, Arznei als MedicationRequest | ja | mittel | [Q18](https://hl7.org/fhir/R4/procedure.html) |
| M-13 | `treatmentSideEffectOrComplication` (`primary-care`) | `versionsangabe` | Nebenwirkung als Diagnose → MII Diagnose: Versionsangabe ergänzt (Paket kerndatensatz.base 2026.0.1) | ja (E1) | hoch | [Q1](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base) |

## 3. Vorgehen und Versionsstand der Standards

Gelesen wurden `schemas/data-element.schema.json` (Definition `standard_mappings`: Felder `standard`, `profile_or_url`, `resource`, `path`, `notes`; weitere Felder sind nicht erlaubt) und als Stilvorlage `elements/surveillance/recistResponse.yaml` und `elements/follow-up/smokingStatus.yaml`. Die Version steht nach Hausstil am Anfang von `notes`.

Jedes Profil und jedes Feld in den Vorschlägen wurde am 2026-11-28 in der genannten Version geöffnet: MII-Profile als StructureDefinition oder FSH-Quelle im Release-Tag des jeweiligen GitHub-Repos, Paketversionen in der Simplifier-Paketliste, oBDS in Feldliste und XSD, mCODE und FHIR R4 auf den Spezifikationsseiten. Die Quellen stehen mit Schlüssel in Abschnitt 14.

| Standard | im Katalog genannt | veröffentlicht am 2026-11-28 | Befund | Quelle |
| --- | --- | --- | --- | --- |
| MII KDS Basis (Person, Fall, Diagnose, Prozedur) | 2026.0.1 bzw. ohne Angabe | `latest` 2026.0.1 (Release 2026-07-22); Ballot 2027.0.0-ballot | aktuell | Q1, Q2 |
| MII KDS Onkologie | 2026.0.3 | `latest` 2026.0.3 (GitHub-Release 2026-03-29); Ballot 2027.0.0-ballot.1 | aktuell | Q6, Q7 |
| MII KDS Bildgebung | 2026.0.0 | `latest` 2026.0.0; Ballot 2027.0.0-ballot.1 | aktuell | Q8, Q9 |
| MII KDS Laborbefund | ohne Angabe bzw. 2026.0.3 | `latest` 2026.0.3 (Tag vom 2026-06-11); Ballot 2027.0.0-ballot | aktuell | Q4, Q5 |
| MII KDS Dokument | 2026.0.1 | `latest` 2026.0.1; Ballot 2027.0.0-ballot.2 | aktuell | Q12 |
| MII KDS PRO | 2026.7.0 | `latest` 2026.7.0; Ballot 2027.0.0-ballot.2 | aktuell | Q10, Q11 |
| MII KDS Lungenfunktion | 2027.0.0-ballot.1 | nur Ballot-Versionen, kein `latest` | weiter nur Ballot | Q12, Q13 |
| MII KDS Symptom | 2027.0.0-ballot | 2024.0.0-alpha1, 2024.0.0-ballot, 2027.0.0-ballot; kein `latest` | weiter nur Ballot | Q12, Q13 |
| MII KDS Kardiologie | 2027.0.0-ballot | 2026.0.0-alpha.1 bis .3, 2027.0.0-ballot; kein `latest` | weiter nur Ballot | Q12, Q13 |
| oBDS | 3.1.0 (XSD vom 14.10.2026) | XSD-Kopf „3.1.0 vom 14.10.2026“; höchster Wert der Aufzählung `Schema_Version` ist 3.1.0 | aktuell | Q15 |
| HL7 mCODE | STU4 (4.0.0) | 4.0.0 vom 2025-02-16 ist die aktuelle Fassung; kein STU5 in der Paketliste | aktuell | Q17 |
| gematik ISiK | 6.0.0 (Basismodul 4.0.3) | `latest` 6.0.0 bzw. 4.0.3 | aktuell | Q20 |
| KBV MIO Patientenkurzakte | 1.0.0 | `latest` 1.0.0 | aktuell | Q21 |
| HL7 FHIR | R4 (4.0.1) | — | unverändert | Q18 |

Grenzen der Prüfung:

- Das XSD von oBDS 3.1.0 hat die Recherche über einen Seitenabruf in drei Teilen gelesen. Vier Typen (`Modul_Allgemein_Typ`, `Datum_N_Typ`, `Komplikationen`, `Komplikation_ICD_Typ`) wurden zusätzlich in einer Kopie von oBDS 3.0.4 auf GitHub zeilengenau nachgelesen (Q16). Die Gegenprüfung hat die Datei 3.1.0 direkt gelesen (6192 Zeilen, Q15): `Nebenwirkung_Typ` ab Zeile 979, `Modul_Allgemein_Typ` 1215–1221, `Datum_N_Typ` 2134–2139, `OP_Typ` ab 4398 (darin `Komplikationen`), `Komplikation_ICD_Typ` 4925–4936, `Verlauf_Typ` 5760–6020. Die Angaben sind in beiden Fassungen gleich.
- Die SNOMED-Hierarchie wurde nicht am MII-Terminologieserver geprüft. Wo ein MII-Profil ein SNOMED-ValueSet verlangt, steht das im Vorschlag. Die Gegenprüfung hat die Prozedur-Codes der Bausteine am öffentlichen HL7-Server tx.fhir.org geprüft (Abschnitt 12, Q24).
- Kein Zugriff auf Standortdaten. „Standardziel vorhanden“ heißt nicht „Daten am Standort vorhanden“.
- Nicht geprüft: OPS- und ICD-Jahresversionen, LOINC- und SNOMED-Releases. Das betrifft Codings, nicht Mappings. Ausnahme: OPS 9-501 (Abschnitt 12).
- Die Gegenprüfung hat die Profile aus Abschnitt 7 Nr. 7 nachgelesen, nicht jeden der 49 vorhandenen Einträge.

## 4. Ergebnis je Element (Nachsorge)

Spalte „Vorschlag“: `=` unverändert lassen · `+` neuer Eintrag · `~` vorhandenen Eintrag ändern. In Klammern die ID aus Abschnitt 2. Von den 34 Elementen bleiben 7 unverändert.

| Element | heute | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| abdominalUltrasoundFollowUp | MII Bildgebung 2026.0.0 (`ImagingStudy.started`) | `~` Hinweis zu `basedOn` (T-01) | MII Bildgebung 2026.0.0 | Q8, Q9 | hoch | Eintrag stimmt. oBDS hat kein Feld für Bildgebung (Feldliste Abschnitte 1–25, Q14). Das Element führt keinen OPS-Kode, deshalb kein OPS-Mapping. |
| brainMetastasisRiskProfile | FHIR R4 `RiskAssessment` | `=`, kein Standardziel | FHIR R4 4.0.1 | Q14, Q7, Q17 | mittel | oBDS: kein Feld. MII Onkologie 2026.0.3: kein Risikoprofil. mCODE STU4: `CancerRiskAssessment` ist ein abstraktes Elternprofil, Kindprofile gibt es nur für ALL und Rhabdomyosarkom. |
| brainMriFinding | MII Bildgebung 2026.0.0; oBDS 17.5, 11.1 | `+` 2 Einträge MII Onkologie (Y-03a, Y-03b) | MII Onkologie 2026.0.3 | Q7 | hoch (Profil), mittel (Passung) | Das oBDS-Mapping hat bisher kein FHIR-Gegenstück. `mii-pr-onko-verlauf` und `mii-pr-onko-fernmetastasen` sind diese Gegenstücke. Beide haben ein FDPG-Kriterium. |
| brainMriHighRisk | — | `+` MII Bildgebung (Y-04a), `+` MII Prozedur (Y-04b) | Bildgebung 2026.0.0; Basis 2026.0.1 | Q9, Q2 | hoch | Wie die Schwester-Elemente (`ctThoraxScan`). Über OPS 3-800/3-820 zusätzlich als Prozedur abbildbar. |
| bronchoscopyFollowUp | MII Prozedur, ohne Version, ohne `notes` | `~` Version und `notes` (Y-05) | Basis 2026.0.1 | Q1, Q2 | hoch | Canonical stimmt. oBDS: kein Feld für diagnostische Bronchoskopie. |
| chestXRayFollowUp | MII Bildgebung 2026.0.0 | `~` Hinweis zu `basedOn` (T-06) | MII Bildgebung 2026.0.0 | Q8, Q9 | hoch | Eintrag stimmt. Das Element führt keinen OPS-Kode. |
| ctAbdomenFollowUp | MII Bildgebung 2026.0.0 | `+` MII Prozedur (Y-07), `~` Hinweis zu `basedOn` (T-07) | Basis 2026.0.1 | Q2, Q9 | hoch | OPS 3-207/3-225 stehen im `value_set`. Stabiles Ziel ohne DICOM-Studie. |
| ctThoraxFinding | MII Bildgebung 2026.0.0; oBDS 17.1–17.5; mCODE STU4 | `+` MII Onkologie Verlauf (Y-08) | MII Onkologie 2026.0.3 | Q7 | hoch | Das FHIR-Gegenstück zum vorhandenen oBDS-Eintrag fehlt. FDPG-Kriterium „Verlauf“ vorhanden. |
| ctThoraxScan | MII Bildgebung 2026.0.0 | `+` MII Prozedur (Y-09), `~` Hinweis zu `basedOn` (T-09) | Basis 2026.0.1 | Q2, Q9 | hoch | OPS 3-202/3-222 stehen im `value_set`. |
| curativeRecurrencePotential | FHIR R4 `Observation`; oBDS 18/19 (teilweise); MII Onkologie Tumorkonferenz | `=` | MII Onkologie 2026.0.3 | Q7, Q14 | hoch | Alle drei Einträge geprüft, stimmig. Für den kurativen Anspruch selbst gibt es kein Standardfeld; das steht schon in den `notes`. |
| curativeTreatmentModality | oBDS 13/14/16; MII Onkologie Operation, Strahlentherapie, Systemische Therapie | optional `+` mCODE (Y-11), nicht empfohlen | mCODE STU4 (4.0.0) | Q17 | hoch (Profil), mittel (Nutzen) | Nationale Einträge stimmen. FDPG: Operation und Systemtherapie sind Kriterien, die Intention (kurativ) ist kein abfragbares Attribut (Abschnitt 9). |
| distressThermometerScore | — | `+` MII PRO Score-Instanz (Y-12a), `+` FHIR R4 (Y-12b) | MII PRO 2026.7.0; FHIR R4 | Q10, Q11, Q18 | mittel | Profil vorhanden, aber kein Code für das Instrument: weder im MII-Score-Katalog noch im MII-Fragebogenkatalog (Q11). LOINC und SNOMED haben laut `value_set.notes` ebenfalls keinen (Gegenprobe per Textsuche auf tx.fhir.org: 0 Treffer, Q24). oBDS: kein Feld. |
| dlcoPercentPredicted | MII Lungenfunktion 2027.0.0-ballot.1; FHIR R4 | `=` | Ballot | Q12, Q13 | hoch | Weiter nur Ballot. Bei stabilem Release erneut prüfen. |
| ecogPerformanceStatus | oBDS 12.1; MII Onkologie ECOG | `+` mCODE ECOG (Y-14) | mCODE STU4 (4.0.0) | Q17 | hoch | mCODE erlaubt `valueInteger`, das passt zum Datentyp. mCODE legt LOINC 89247-1 „ECOG Performance Status score“ fest, das Element führt 89262-0 „ECOG Performance Status [Interpretation]“. |
| fev1PercentPredicted | MII Lungenfunktion 2027.0.0-ballot.1; FHIR R4 | `=` | Ballot | Q12, Q13 | hoch | Wie `dlcoPercentPredicted`. |
| firstFollowUpVisitDate | MII Fall (Basis 2026.0.1); FHIR R4 ohne URL | `~` FHIR-R4-Eintrag (Y-16) | FHIR R4 4.0.1 | Q2, Q18 | hoch | Der MII-Eintrag stimmt und hat die Version. FDPG: Das Kriterium „Fall“ kennt den Kontakttyp „Nachsorge“ nicht (Abschnitt 9). |
| followUpHistoryFinding | MII Symptom 2027.0.0-ballot; FHIR R4 | `~` `resource` des R4-Eintrags (T-17) | Ballot; FHIR R4 | Q12, Q13, Q18 | hoch | Weiter nur Ballot. `resource` des R4-Eintrags nennt drei Ressourcen (Abschnitt 7 Nr. 3). |
| followUpInterval | — | `+` FHIR R4 `CarePlan` mit `Timing` (Y-18), kein nationales Ziel | FHIR R4 4.0.1 | Q18, Q14, Q7 | mittel | oBDS, MII Onkologie und mCODE haben kein Feld für das Intervall. Die lokalen Raster-Codes sind nicht 1:1 abbildbar. |
| followUpVisitDate | MII Fall ohne Version; FHIR R4 ohne URL | `~` beide Einträge (Y-19a, Y-19b); optional `+` oBDS 17.1 (Y-19c), nicht empfohlen | Basis 2026.0.1; oBDS 3.1.0 | Q1, Q2, Q14, Q15 | hoch (MII), mittel (oBDS) | oBDS 17.1 ist nur eine Näherung (Datum der Untersuchung zur Einschätzung des Tumorstatus). |
| laboratoryTestFollowUp | MII Labor `ObservationLab`, ohne Version | `~` Version und `notes` (Y-20) | Laborbefund 2026.0.3 | Q4, Q5 | hoch | Canonical stimmt. FDPG-Kriterium „Laboruntersuchung“ vorhanden. |
| petCtFollowUp | MII Bildgebung 2026.0.0 | `+` MII Prozedur (Y-21), `~` Hinweis zu `basedOn` (T-21) | Basis 2026.0.1 | Q2, Q9 | hoch | OPS 3-752 steht im `value_set`. |
| physicalExaminationFinding | FHIR R4 `Observation` | `=`, kein Standardziel | FHIR R4 4.0.1 | Q13, Q14 | mittel | Kein eigenes Profil in oBDS, MII oder mCODE. MII Symptom (`finding-observation`, Ballot) wäre formal möglich, ist aber auf Symptome zugeschnitten. Nicht empfohlen. |
| postTherapyComplication | — | `+` oBDS 13.5/15 (Y-23a), `+` MII Onkologie Operation (Y-23b), `+` MII Onkologie Nebenwirkung (Y-23c), `+` MII Diagnose (Y-23d) | oBDS 3.1.0; Onkologie 2026.0.3; Basis 2026.0.1 | Q14, Q15, Q16, Q7, Q2 | mittel | Nur teilweise abbildbar. oBDS und MII ordnen Komplikationen der Therapie zu; die Verlaufsmeldung hat kein Feld dafür. oBDS lässt als ICD-Komplikation nur Kodes mit E, G, I, K, M, R, T zu, also nicht J70.x. |
| prophylacticCranialIrradiationStatus | oBDS 14; MII Onkologie Strahlentherapie | `=` | MII Onkologie 2026.0.3 | Q7 | hoch | Beide Einträge geprüft, stimmig (Zielgebiets-ValueSet, Intention K/P/S/X/O). |
| psychoOncologyReferral | — | `+` oBDS 25, Kontakt PS (Y-25a), `+` FHIR R4 `ServiceRequest` (Y-25b) | oBDS 3.1.0; FHIR R4 | Q14, Q15, Q16, Q18 | mittel | oBDS erfasst den Kontakt, nicht die Vermittlung. MII Onkologie hat dafür kein allgemeines Profil. |
| pulmonaryFunctionTest | MII Lungenfunktion 2027.0.0-ballot.1; FHIR R4 `Procedure` | `+` MII Prozedur (Y-26) | Basis 2026.0.1 | Q2, Q13 | hoch | Stabiles Ziel neben dem Ballot. Die Ballot-Profile leiten vom MII-Prozedur-Profil ab. OPS 1-710/1-711 stehen im `value_set`. |
| recurrenceOrSecondPrimary | MII Onkologie Primärtumor und Verlauf; oBDS 17/5; KBV MIO PKA 1.0.0 | optional `+` mCODE (Y-27), nicht empfohlen | mCODE STU4 (4.0.0) | Q17 | mittel | Nationale Einträge stimmen. mCODE nur für internationale Anschlussfähigkeit. |
| rehabilitationAndSocialCounselling | FHIR R4, ohne URL, `resource` „Procedure / ServiceRequest“ | `+` oBDS 25, Kontakt S (Y-28a), `~` FHIR R4 (Y-28b) | oBDS 3.1.0; FHIR R4 | Q14, Q15, Q16, Q18 | mittel | oBDS deckt nur den Sozialdienstkontakt ab. MII Onkologie kennt den Sozialdienst nur im Organmodul Mamma. |
| rehabilitationMeasure | FHIR R4, ohne URL | `~` FHIR R4 (Y-29), kein nationales Ziel | FHIR R4 4.0.1 | Q14, Q16, Q7, Q18 | mittel | „Reha“ kommt in oBDS-XSD und MII Onkologie nicht vor. |
| screeningProgramEnrolment | FHIR R4, ohne URL, `resource` „CarePlan / Encounter“ | `~` FHIR R4 (Y-30), kein Standardziel | FHIR R4 4.0.1 | Q18, Q23 | mittel | Die Krebsfrüherkennungs-Richtlinie des G-BA (§ 44 KFE-RL) verlangt die Dokumentation in der Patientenakte und Quartalsberichte mit drei Summenzahlen an die Kassenärztliche Vereinigung. Einen Datensatz je Person mit Einschlussdatum definiert sie nicht (Q23). |
| smokingStatus | MII Kardiologie 2027.0.0-ballot; ISiK 6.0.0 | `=` | Ballot; ISiK 6.0.0 | Q12, Q13, Q20 | hoch | Beide Einträge stimmen. oBDS: kein Feld zum Rauchen (Feldliste; XSD 3.0.4 ohne Treffer für „Rauch“). mCODE STU4: kein eigenes Raucherprofil. |
| structuredFollowUpPlan | FHIR R4 `CarePlan`, ohne URL | `~` FHIR R4 (Y-32), kein nationales Ziel | FHIR R4 4.0.1 | Q18, Q7 | mittel | `path` nennt heute einen Festwert (`intent='plan'`), nicht den Weg zum Wert. |
| survivorshipCarePlan | MII Dokument 2026.0.1; FHIR R4 ohne URL | `~` FHIR R4 (Y-33) | FHIR R4 4.0.1 | Q12, Q18, Q25 | hoch | Der MII-Eintrag stimmt. Denkbar wäre zusätzlich ePA MHD wie bei `dischargeOrVisitReport`. Dafür fehlt die Festlegung von Klassen- und Typcode, deshalb gibt es keinen Baustein. |
| tobaccoCessationCounselling | — | `+` MII Prozedur mit SNOMED (Y-34a), `+` FHIR R4 (Y-34b) | Basis 2026.0.1; FHIR R4 | Q2, Q18, Q22 | mittel | oBDS und MII Onkologie haben kein Feld. Für die stationäre multimodale Tabakentwöhnung gibt es OPS 9-501 (Q22; in OPS 2026 und OPS 2027 enthalten). Der Kode steht nicht im `value_set`. |

## 5. YAML-Bausteine

Alle Bausteine folgen dem Schema (`standard`, `profile_or_url`, `resource`, `path`, `notes`). Sie sind als Listeneinträge geschrieben. Die Überschrift nennt, was mit dem Baustein geschieht. `[0]`, `[1]` ist die Position des vorhandenen Eintrags in `standard_mappings`, gezählt ab 0.

Bei Elementen ohne Mapping kommt der Schlüssel `standard_mappings:` neu hinzu, wie in den übrigen Elementen direkt nach `value_set` (vor `constraints_de`, `instruction_de` bzw. `care_process`).

Für alle Einträge auf das MII-Prozedur-Profil gilt: Wird die Prozedur per OPS kodiert, verlangt die Invariante `proc-mii-1` (Schwere „error“) zusätzlich eine SNOMED-kodierte `Procedure.category`. Die Invariante `sct-ops-1` verlangt mindestens ein OPS- oder SNOMED-Coding in `code` (Q2). Der Hinweis auf `category` steht in den `notes` von Y-04b, Y-05, Y-07, Y-09, Y-21 und Y-26.

### Y-03a, Y-03b `brainMriFinding` — 2 Einträge anhängen (nach dem oBDS-Eintrag)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-verlauf
  resource: Observation
  path: 'Observation.component:Fernmetastasen_Verlauf.valueCodeableConcept (K, T, P, N, R, F, U, X); Datum in Observation.effectiveDateTime; Observation.focus → Primärtumor-Condition'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Verlauf); FHIR-Gegenstück zu oBDS 17.5. component:Fernmetastasen_Verlauf 0..1, component.code Pattern SNOMED 399608002, value[x] REQUIRED mii-vs-onko-verlauf-fernmetastasen (K keine Fernmetastasen nachweisbar, R neu aufgetretene Fernmetastase(n) bzw. Metastasenrezidiv, T Residuen, P Progress, N No Change, F fraglicher Befund, U unbekannt, X fehlende Angabe). Die Komponente beurteilt alle Fernmetastasen, nicht nur das ZNS. Observation.focus 1..1 → mii-pr-onko-diagnose-primaertumor. Zuordnung der Befundkategorien wie beim oBDS-Eintrag (siehe offene Punkte).'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-fernmetastasen
  resource: Observation
  path: 'Observation.valueCodeableConcept = BRA (Hirn); Observation.effectiveDateTime (Datum der diagnostischen Sicherung)'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Fernmetastasen); FHIR-Gegenstück zu oBDS 11.1/11.2, nur für neu nachgewiesene Hirnmetastasen. Observation.code Pattern SNOMED 385421009; value[x] 1..1 (CodeableConcept), coding REQUIRED mii-vs-onko-fernmetastasen (CodeSystem https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/CodeSystem/mii-cs-onko-fernmetastasen, u. a. BRA Hirn); effective[x] 1..1 (dateTime).'
```

### Y-04a, Y-04b `brainMriHighRisk` — neuer Schlüssel `standard_mappings:` mit 2 Einträgen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsstudie
  resource: ImagingStudy
  path: ImagingStudy.started
  notes: 'MII KDS Bildgebung 2026.0.0 (MII_PR_Bildgebung_Bildgebungsstudie); wie ctThoraxScan. Modalität über ImagingStudy.modality bzw. ImagingStudy.series.modality (REQUIRED DICOM CID 33), hier MR. Das Profil beschreibt eine DICOM-Studie; ohne DICOM-Studie alternativ Procedure https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsprozedur mit Procedure.performed[x] (code.coding:sct REQUIRED an Nachfahren von 363679005 Imaging; Procedure.basedOn 1..* → mii-pr-bildgebung-anforderung-bildgebung) oder das generische MII-Prozedur-Profil (eigener Eintrag).'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code.coding:ops (OPS 3-800 bzw. 3-820); Procedure.performed[x]'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). Ziel für die Untersuchung als OPS-kodierte Prozedur, unabhängig von einer DICOM-Studie. code 1..1, coding:ops REQUIRED mii-vs-prozedur-ops; bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1); performed[x] 1..1 (dateTime oder Period).'
```

### Y-05 `bronchoscopyFollowUp` — Eintrag [0] ersetzen (Canonical unverändert)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.performed[x] (performedDateTime); Procedure.code.coding:ops (OPS 1-620) bzw. :sct (SNOMED 10847001)'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). performed[x] 1..1 (dateTime oder Period); code 1..1 mit coding:ops (REQUIRED mii-vs-prozedur-ops) bzw. coding:sct (REQUIRED, Nachfahren von 71388002 Procedure). Bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1).'
```

### Y-07 `ctAbdomenFollowUp` — 1 Eintrag anhängen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code.coding:ops (OPS 3-207 bzw. 3-225); Procedure.performed[x]'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). Ziel für die Untersuchung als OPS-kodierte Prozedur, unabhängig von einer DICOM-Studie; mii-pr-bildgebung-bildgebungsprozedur leitet von diesem Profil ab. code 1..1, coding:ops REQUIRED mii-vs-prozedur-ops; bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1); performed[x] 1..1 (dateTime oder Period).'
```

### Y-08 `ctThoraxFinding` — 1 Eintrag einfügen (nach dem oBDS-Eintrag, vor mCODE)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-verlauf
  resource: Observation
  path: 'Observation.valueCodeableConcept (Gesamtbeurteilung); Observation.component:Tumor_Verlauf, :Lymphknoten_Verlauf und :Fernmetastasen_Verlauf (valueCodeableConcept); Datum in Observation.effectiveDateTime; Observation.focus → Primärtumor-Condition'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Verlauf); FHIR-Gegenstück zu oBDS 17.1–17.5. Observation.code Pattern SNOMED 396432002; value[x] extensible mii-vs-onko-verlauf-gesamtbeurteilung (V, T, K, P, D, B, R, Y, U, X); Komponenten je 0..1, REQUIRED mii-vs-onko-verlauf-primaertumor, mii-vs-onko-verlauf-lymphknoten bzw. mii-vs-onko-verlauf-fernmetastasen (K, T, P, N, R, F, U, X); focus 1..1. Die Werte sind oBDS-Codes; die SNOMED-Codes des Elements nur als zusätzliche Codings der Gesamtbeurteilung. Ein Zweitkarzinom ist kein Verlaufsstatus, sondern eine eigene Diagnose (mii-pr-onko-diagnose-primaertumor).'
```

### Y-09 `ctThoraxScan` — 1 Eintrag anhängen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code.coding:ops (OPS 3-202 bzw. 3-222); Procedure.performed[x]'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). Ziel für die Untersuchung als OPS-kodierte Prozedur, unabhängig von einer DICOM-Studie; mii-pr-bildgebung-bildgebungsprozedur leitet von diesem Profil ab. code 1..1, coding:ops REQUIRED mii-vs-prozedur-ops; bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1); performed[x] 1..1 (dateTime oder Period).'
```

### Y-11 `curativeTreatmentModality` — optional, 1 Eintrag anhängen (international, nicht empfohlen)

```yaml
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-cancer-related-surgical-procedure
  resource: Procedure (Profile CancerRelatedSurgicalProcedure bzw. RadiotherapyCourseSummary)
  path: 'Procedure.code; Procedure.extension:treatmentIntent (http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-procedure-intent) = SNOMED 373808002'
  notes: 'mCODE STU4 (4.0.0). Operation: CancerRelatedSurgicalProcedure (code 1..1, extensible mcode-cancer-related-surgical-procedure-vs). Strahlentherapie: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-radiotherapy-course-summary (code Pattern SNOMED 1217123003, performed[x] Period). Die Intention steht in beiden Profilen in der Erweiterung treatmentIntent (0..1, extensible mcode-procedure-intent-vs; 373808002 Curative - procedure intent ist enthalten). Für die Systemtherapie ist dieselbe Erweiterung laut Kontextdefinition auch an MedicationRequest und MedicationAdministration zulässig (Profile mcode-cancer-related-medication-request bzw. -administration).'
```

### Y-12a, Y-12b `distressThermometerScore` — neuer Schlüssel `standard_mappings:` mit 2 Einträgen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-score-instance
  resource: Observation
  path: 'Observation.valueQuantity ({score}); Observation.code; Observation.derivedFrom → QuestionnaireResponse'
  notes: 'MII KDS PRO 2026.7.0 (stabil), generische Score-Instanz; wie qualityOfLifeScore. value[x] erlaubt nur Quantity, CodeableConcept oder string, kein integer; der Wert 0–10 kommt daher als valueQuantity mit UCUM {score}. Für das Distress-Thermometer gibt es weder im MII-Score-Katalog (mii-cs-pro-score-catalogue) noch im MII-Fragebogenkatalog (mii-cs-pro-questionnaire-catalogue) einen Code; Observation.code braucht bis dahin einen lokalen Code (siehe value_set.notes). Antworten als QuestionnaireResponse nach https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-questionnaire-response (Basis SDC), verknüpft über derivedFrom.'
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.valueInteger (0–10)
  notes: 'FHIR R4 (4.0.1), ohne Profil; Übergangs-Mapping. Observation.code lokal (kein LOINC- oder SNOMED-Code, siehe value_set.notes); Antworten optional als QuestionnaireResponse über Observation.derivedFrom.'
```

### Y-14 `ecogPerformanceStatus` — 1 Eintrag anhängen (international)

```yaml
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-ecog-performance-status
  resource: Observation (Profil ECOGPerformanceStatus)
  path: 'Observation.valueInteger; Observation.code = LOINC 89247-1 „ECOG Performance Status score“ (fix)'
  notes: 'mCODE STU4 (4.0.0). value[x] ist auf integer eingeschränkt und passt damit zum Datentyp des Elements. Observation.code ist fest LOINC 89247-1 „ECOG Performance Status score“; das Element führt LOINC 89262-0 „ECOG Performance Status [Interpretation]“ (wie das MII-Profil). Bei einem Export nach mCODE ist der Code umzusetzen.'
```

### Y-16 `firstFollowUpVisitDate` — FHIR-R4-Eintrag [1] ersetzen

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Encounter
  resource: Encounter
  path: Encounter.period.start
  notes: 'FHIR R4 (4.0.1), ohne Profil. Kontakttyp SNOMED 390906007 in Encounter.type (example-gebunden).'
```

### Y-18 `followUpInterval` — neuer Schlüssel `standard_mappings:` mit 1 Eintrag

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/CarePlan
  resource: CarePlan
  path: 'CarePlan.activity.detail.scheduledTiming (Timing.repeat: frequency, period, periodUnit, boundsPeriod)'
  notes: 'FHIR R4 (4.0.1), ohne Profil. Kein nationales Ziel: oBDS 3.1.0, MII KDS Onkologie 2026.0.3 und mCODE STU4 haben kein Feld für das Nachsorgeintervall. activity.detail.scheduled[x] (0..1) erlaubt Timing, Period oder string. Je Phase des Rasters eine activity, z. B. alle 3 Monate in Jahr 1–2: frequency 1, period 3, periodUnit mo, boundsPeriod über Jahr 1–2. Die lokalen Raster-Codes sind damit nicht 1:1 abbildbar (siehe offener Punkt zur Granularität).'
```

### Y-19a, Y-19b, Y-19c `followUpVisitDate` — Einträge [0] und [1] ersetzen; dritter Eintrag optional (nicht empfohlen)

Der erste Listeneintrag ist Y-19a (ersetzt [0]), der zweite Y-19b (ersetzt [1]), der dritte Y-19c (neu).

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-fall/StructureDefinition/KontaktGesundheitseinrichtung
  resource: Encounter
  path: Encounter.period.start
  notes: 'MII KDS Fall, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion fall 2025.0.1). Encounter.period 0..1 MS, period.start MS; Encounter.class REQUIRED http://fhir.de/ValueSet/EncounterClassDE; der Kontakttyp (SNOMED 185389009 bzw. 390906007) passt in Encounter.type (offenes Slicing neben Kontaktebene und KontaktArt). Wie firstFollowUpVisitDate.'
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Encounter
  resource: Encounter
  path: Encounter.period.start
  notes: 'FHIR R4 (4.0.1), ohne Profil.'
# optional, national → vor den beiden FHIR-Einträgen einfügen
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 17 Verlauf
  path: '17.1 Untersuchungsdatum Verlauf (Verlauf/Untersuchungsdatum_Verlauf)'
  notes: 'Nur näherungsweise: 17.1 ist das Datum der letzten Untersuchung, die zur Einschätzung des Tumorstatus geführt hat, nicht das Datum jedes Nachsorgetermins. Pflichtfeld der Verlaufsmeldung (Verlauf_Typ; Meldeanlass statusaenderung oder statusmeldung). Ob jeder Nachsorgetermin eine Verlaufsmeldung auslöst, ist nicht geprüft. Feldseite 17.1: https://basisdatensatz.de/feld/219/untersuchungsdatum-verlauf. Feldnummern nach der oBDS-Feldliste, XML-Namen nach https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd. FHIR-Gegenstück: Observation.effectiveDateTime in https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-verlauf (MII KDS Onkologie 2026.0.3).'
```

### Y-20 `laboratoryTestFollowUp` — Eintrag [0] ersetzen (Canonical unverändert)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-labor/StructureDefinition/ObservationLab
  resource: Observation (ObservationLab)
  path: 'Observation.code; Datum in Observation.effectiveDateTime'
  notes: 'MII KDS Laborbefund 2026.0.3 (MII_PR_Labor_Laboruntersuchung; stabil). Observation.code MS, preferred an das IPS-ValueSet der Laborbeobachtungen gebunden (LOINC, aktive Codes der Laborklasse, CLASSTYPE 1); category 1..* mit LOINC 26436-6 „Laboratory studies (set)“ und observation-category laboratory; effective[x] 1..1 (dateTime); value[x] Quantity, CodeableConcept, Range oder Ratio. Zusammenfassender Bericht: https://www.medizininformatik-initiative.de/fhir/core/modul-labor/StructureDefinition/DiagnosticReportLab (siehe laboratoryResultsReport).'
```

### Y-21 `petCtFollowUp` — 1 Eintrag anhängen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code.coding:ops (OPS 3-752); Procedure.performed[x]'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). Ziel für die Untersuchung als OPS-kodierte Prozedur, unabhängig von einer DICOM-Studie; mii-pr-bildgebung-bildgebungsprozedur leitet von diesem Profil ab. code 1..1, coding:ops REQUIRED mii-vs-prozedur-ops; bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1); performed[x] 1..1 (dateTime oder Period).'
```

### Y-23a bis Y-23d `postTherapyComplication` — neuer Schlüssel `standard_mappings:` mit 4 Einträgen

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 13 OP (13.5 OP Komplikationen); 15 Nebenwirkungen von Strahlentherapie oder systemischer Therapie
  path: 'OP/Komplikationen/Menge_Komplikation/Komplikation (Kuerzel bzw. ICD mit Code und Version; 13.5); ST/Nebenwirkungen bzw. SYST/Nebenwirkungen (Nebenwirkung_Typ; 15.1 Grad, 15.2 Art, 15.3 Version)'
  notes: 'Nur teilweise abbildbar. OP: Komplikationsschlüssel oder ICD-10-Kode; das XSD lässt nur ICD-Kodes mit den Anfangsbuchstaben E, G, I, K, M, R oder T zu, J70.x also nicht; ohne Komplikation Komplikation_nein_oder_unbekannt (N, U). Strahlen- und Systemtherapie: Einzelereignisse nur ab CTCAE-Grad 3 (Art als MedDRA_Code oder Bezeichnung), Grad 1–2 nur als Maximalgrad je Therapie (Grad_maximal2_oder_unbekannt; die XSD-Annotation nennt dort akute Nebenwirkungen bis zum 90. Tag nach Bestrahlungsbeginn). Die Angaben gehören zur OP-, ST- bzw. SYST-Meldung; die Verlaufsmeldung (Verlauf_Typ) hat kein Feld für Komplikationen oder Nebenwirkungen, Spätfolgen aus der Nachsorge sind dort nicht meldbar. Feldseite 13.5: https://basisdatensatz.de/feld/194/op-komplikationen. Feldnummern nach der oBDS-Feldliste, XML-Namen nach https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-operation
  resource: Procedure
  path: 'Procedure.complication:compl_obds bzw. Procedure.complication:compl_icd10'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Operation); FHIR-Gegenstück zu oBDS 13.5, nur für OP-Komplikationen. compl_obds 0..* REQUIRED mii-vs-onko-operation-komplikation (oBDS-Komplikationsschlüssel), compl_icd10 0..* REQUIRED http://fhir.de/ValueSet/bfarm/icd-10-gm. Die Komplikation hängt an der Operation, nicht am Nachsorgetermin.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-nebenwirkung-adverse-event
  resource: AdverseEvent
  path: 'AdverseEvent.event.coding:meddra (Art); AdverseEvent.seriousness (CTCAE-Grad); AdverseEvent.suspectEntity.instance → auslösende Therapie'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Nebenwirkung_Adverse_Event); FHIR-Gegenstück zu oBDS 15.1–15.3, für Folgen von Strahlen- und Systemtherapie. event 1..1, event.coding REQUIRED mii-vs-onko-nebenwirkung-art (MedDRA, System https://www.meddra.org); seriousness 1..1 REQUIRED mii-vs-onko-nebenwirkung-ctcae-grad; suspectEntity 1..*. Die SNOMED- und ICD-10-GM-Codes des Elements sind in event.coding nicht zulässig (allenfalls event.text). Der CTCAE-Grad ist im Profil Pflicht, das Element erfasst ihn nicht. Vergleiche adverseEventCtcae und adverseEventCtcaeGrade (Surveillance).'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/StructureDefinition/Diagnose
  resource: Condition
  path: 'Condition.code.coding:icd10-gm (z. B. J70.0, J70.1, T66) bzw. :sct (z. B. 84004001); Condition.recordedDate; Condition.onset[x]'
  notes: 'MII KDS Diagnose, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion diagnose 2025.0.1); wie das übergeordnete Element treatmentSideEffectOrComplication. code 1..1 mit den Slices icd10-gm, alpha-id, sct und orphanet (je REQUIRED-ValueSet); recordedDate 1..1; onset[x] dateTime, Period oder Age. Die auslösende Therapie ist im Profil nicht abgebildet; es kennt nur extension:ReferenzPrimaerdiagnose (condition-related, 0..1) als Verweis auf eine andere Diagnose.'
```

### Y-25a, Y-25b `psychoOncologyReferral` — neuer Schlüssel `standard_mappings:` mit 2 Einträgen

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: '25 Zusätzliche Kontakte (XSD: Modul_Allgemein)'
  path: '25.1 Kontakt Art = PS (psychoonkologische Beratung), 25.2 Kontakt Status (J, N), 25.3 Kontakt Datum; XSD: Modul_Allgemein/Psychoonkologiekontakt (Datum oder N)'
  notes: 'Nur näherungsweise: oBDS erfasst den erfolgten Kontakt zur psychoonkologischen Beratung (Datum) bzw. „nein, kein Kontakt“, nicht die Vermittlung. Modul_Allgemein ist optional und hängt an Diagnose-, OP-, ST-, SYST- und Verlaufsmeldung. Feldseite 25.1: https://basisdatensatz.de/feld/336/kontakt-art. Feldnummern nach der oBDS-Feldliste, XML-Namen nach https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd; die Zuordnung der Feldnummern 25.1–25.3 zu den XML-Elementen steht auf den Feldseiten nicht und ist aus dem Inhalt abgeleitet.'
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/ServiceRequest
  resource: ServiceRequest
  path: 'ServiceRequest.code = SNOMED 309625004; ServiceRequest.authoredOn; ServiceRequest.status; „ja“ = Ressource vorhanden'
  notes: 'FHIR R4 (4.0.1), ohne Profil. MII KDS Onkologie 2026.0.3 hat kein allgemeines Profil für zusätzliche Kontakte (nur das organspezifische mii-pr-onko-mamma-sozialdienst). Der boolesche Wert ergibt sich aus der Existenz einer Vermittlung; ein ausdrückliches „nein“ ist so nicht darstellbar (alternativ Observation.valueBoolean). Der durchgeführte Kontakt als Procedure, vgl. psychoOncologyContact (Hausarzt-Phase).'
```

### Y-26 `pulmonaryFunctionTest` — 1 Eintrag einfügen (nach dem Ballot-Eintrag)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.performed[x]; Procedure.code.coding:ops (OPS 1-710, 1-711) bzw. :sct (SNOMED 23426006)'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). Stabiles nationales Ziel, solange das Modul Lungenfunktion nur als Ballot vorliegt; die Ballot-Profile mii-pr-lungenfunktion-spirometrie-messung, -diffusion-messung und -bodyplethysmographie-messung leiten von diesem Profil ab. performed[x] 1..1 (dateTime oder Period); code 1..1, coding:ops REQUIRED mii-vs-prozedur-ops; bei OPS-Kodierung zusätzlich Procedure.category mit SNOMED-Coding (Invariante proc-mii-1).'
```

### Y-27 `recurrenceOrSecondPrimary` — optional, 1 Eintrag anhängen (international, nicht empfohlen)

```yaml
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-primary-cancer-condition
  resource: Condition (Profile PrimaryCancerCondition bzw. SecondaryCancerCondition)
  path: 'Rezidiv: Condition.clinicalStatus = recurrence; Zweitkarzinom: eigene PrimaryCancerCondition (Condition.code); Fernmetastasen: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-secondary-cancer-condition'
  notes: 'mCODE STU4 (4.0.0). PrimaryCancerCondition: clinicalStatus 0..1 REQUIRED http://hl7.org/fhir/ValueSet/condition-clinical (active, recurrence, relapse, inactive, remission, resolved); code 1..1 extensible mcode-primary-cancer-disorder-vs. Den Verlaufsstatus zusätzlich über CancerDiseaseStatus (siehe ctThoraxFinding).'
```

### Y-28a, Y-28b `rehabilitationAndSocialCounselling` — oBDS-Eintrag voranstellen (Y-28a), FHIR-R4-Eintrag [0] ersetzen (Y-28b)

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: '25 Zusätzliche Kontakte (XSD: Modul_Allgemein)'
  path: '25.1 Kontakt Art = S (Sozialdienst), 25.2 Kontakt Status (J, N), 25.3 Kontakt Datum; XSD: Modul_Allgemein/Sozialdienstkontakt (Datum oder N)'
  notes: 'Nur teilweise abbildbar: oBDS erfasst den Kontakt zum Sozialdienst (Datum bzw. „nein, kein Kontakt“), nicht den Inhalt der Beratung (Rehabilitation, sozialrechtliche Ansprüche). Modul_Allgemein ist optional und hängt an Diagnose-, OP-, ST-, SYST- und Verlaufsmeldung. Feldseite 25.1: https://basisdatensatz.de/feld/336/kontakt-art. Feldnummern nach der oBDS-Feldliste, XML-Namen nach https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd; die Zuordnung der Feldnummern 25.1–25.3 zu den XML-Elementen steht auf den Feldseiten nicht und ist aus dem Inhalt abgeleitet.'
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code (Beratung, z. B. SNOMED 171001002); Procedure.performed[x]; die Vermittlung an den Sozialdienst (SNOMED 308440001) als ServiceRequest.code'
  notes: 'FHIR R4 (4.0.1), ohne Profil; zweite Ressource http://hl7.org/fhir/StructureDefinition/ServiceRequest. MII KDS Onkologie 2026.0.3 kennt den Sozialdienstkontakt nur im Organmodul Mamma (mii-pr-onko-mamma-sozialdienst, Procedure.code Pattern SNOMED 306238000), ein allgemeines Profil fehlt.'
```

### Y-29 `rehabilitationMeasure` — Eintrag [0] ersetzen

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/ServiceRequest
  resource: ServiceRequest
  path: 'beantragt bzw. empfohlen: ServiceRequest.code (z. B. SNOMED 307374004), ServiceRequest.status, ServiceRequest.authoredOn; durchgeführt: Procedure.code (z. B. SNOMED 52052004, 413743008, 15081005), Procedure.status, Procedure.performed[x]'
  notes: 'FHIR R4 (4.0.1), ohne Profil; zweite Ressource http://hl7.org/fhir/StructureDefinition/Procedure. Kein nationales Ziel gefunden: oBDS 3.1.0 (Feldliste, XSD) und MII KDS Onkologie 2026.0.3 haben kein Feld für Rehabilitationsmaßnahmen. Setting und Klinik-Schwerpunkt sind so nicht abgebildet (siehe offener Punkt).'
```

### Y-30 `screeningProgramEnrolment` — Eintrag [0] ersetzen

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/CarePlan
  resource: CarePlan
  path: 'CarePlan.period.start (Einschlussdatum); CarePlan.status'
  notes: 'FHIR R4 (4.0.1), ohne Profil. Kein Standardziel gefunden (oBDS 3.1.0, MII KDS Onkologie 2026.0.3, mCODE STU4). Die Krebsfrüherkennungs-Richtlinie des G-BA (§ 44 KFE-RL, Beschluss vom 2025-06-18, BAnz AT 04.09.2025 B3) verlangt die Dokumentation in der Patientenakte und Quartalsberichte mit Summenzahlen an die Kassenärztliche Vereinigung, keinen Datensatz je Person. Alternative für die Programmteilnahme: EpisodeOfCare (http://hl7.org/fhir/StructureDefinition/EpisodeOfCare) mit period.start und status.'
```

### Y-32 `structuredFollowUpPlan` — Eintrag [0] ersetzen

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/CarePlan
  resource: CarePlan
  path: '„ja“ = CarePlan mit intent = plan und category = SNOMED 736252007 vorhanden; Erstellungsdatum in CarePlan.created'
  notes: 'FHIR R4 (4.0.1), ohne Profil. Kein nationales Ziel: oBDS 3.1.0 hat kein Feld für einen Nachsorgeplan; MII_PR_Onko_Tumorkonferenz (CarePlan, MII KDS Onkologie 2026.0.3) beschreibt die Therapieplanung der Tumorkonferenz, nicht den Nachsorgeplan. Der boolesche Wert ergibt sich aus der Existenz der Ressource; ein ausdrückliches „nein“ ist so nicht darstellbar (alternativ Observation.valueBoolean).'
```

### Y-33 `survivorshipCarePlan` — FHIR-R4-Eintrag [1] ersetzen

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/DocumentReference
  resource: DocumentReference
  path: 'DocumentReference.type (LOINC 74156-1 „Oncology Plan of Care and Summary Note“); DocumentReference.content.attachment'
  notes: 'FHIR R4 (4.0.1), ohne Profil.'
```

### Y-34a, Y-34b `tobaccoCessationCounselling` — neuer Schlüssel `standard_mappings:` mit 2 Einträgen

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code.coding:sct (z. B. SNOMED 710081004, 225323000, 771155005); Procedure.performed[x]'
  notes: 'MII KDS Prozedur, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion prozedur 2025.0.1). code 1..1; coding:sct REQUIRED an Nachfahren von 71388002 Procedure (alle sieben Codes des Elements sind laut $subsumes auf tx.fhir.org, Stand 2026-11-28, Nachfahren von 71388002; am MII TermServ noch nicht geprüft); performed[x] 1..1 (dateTime oder Period).'
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Procedure
  resource: Procedure
  path: 'Procedure.code; die Vermittlung (SNOMED 395700008) als ServiceRequest.code; Pharmakotherapie (Nikotinersatz, Vareniclin) als MedicationRequest'
  notes: 'FHIR R4 (4.0.1), ohne Profil. oBDS 3.1.0 und MII KDS Onkologie 2026.0.3 haben kein Feld für Tabakentwöhnung.'
```

### T-01, T-06, T-07, T-09, T-21 — Hinweis zu `Procedure.basedOn` in fünf Bildgebungs-Elementen (Eintrag [0])

Betroffen: `abdominalUltrasoundFollowUp` (T-01), `chestXRayFollowUp` (T-06), `ctAbdomenFollowUp` (T-07), `ctThoraxScan` (T-09), `petCtFollowUp` (T-21). Die `notes` dieser fünf Einträge enden heute gleich. Vor der schließenden Klammer am Ende kommt ein Halbsatz dazu. Der Rest des Eintrags bleibt, wie er ist.

```text
heute:  … mit Procedure.performed[x] (1..1; code.coding:sct REQUIRED an Nachfahren von 363679005 Imaging, dazu coding:ops und coding:loinc).
neu:    … mit Procedure.performed[x] (1..1; code.coding:sct REQUIRED an Nachfahren von 363679005 Imaging, dazu coding:ops und coding:loinc; Procedure.basedOn 1..* → mii-pr-bildgebung-anforderung-bildgebung).
```

### T-17 `followUpHistoryFinding` — FHIR-R4-Eintrag [1]: nur `resource` ändern

```yaml
# heute
  resource: Observation / Condition / Encounter
# neu
  resource: Observation
```

`profile_or_url`, `path` und `notes` bleiben unverändert. Die beiden anderen Ressourcen stehen schon in `path`.

### M-04 bis M-15, Z-09, Z-11, Z-12 — Versionsangaben und Zusatzhinweise

Die Texte stehen in Abschnitt 8.

### Ohne Baustein: ISiK als Ziel für Primärsysteme

Für Piloten am Krankenhausinformationssystem wäre gematik ISiK ein weiteres nationales Ziel. Im Paket `de.gematik.isik` 6.0.0 gibt es die Profile `ISiKProzedur` (`https://gematik.de/fhir/isik/StructureDefinition/ISiKProzedur`) und `ISiKKontaktGesundheitseinrichtung` (`https://gematik.de/fhir/isik/StructureDefinition/ISiKKontaktGesundheitseinrichtung`) sowie das schon genutzte `ISiKRaucherStatus` (Q20). Die Simplifier-Profilliste zeigt beim Abruf ohne Browser nur einen Teil der Profile. Die Gegenprüfung hat beide Profile im Quellstand `v.6.0.0` des gematik-Repos gefunden (Version 6.0.0, Basis jeweils die FHIR-Basisressource). Sie kämen für alle Elemente mit Prozedur- oder Kontakt-Mapping in Frage (z. B. `bronchoscopyFollowUp`, `ctThoraxScan`, `followUpVisitDate`). Der Inhalt dieser beiden Profile wurde nicht gelesen, deshalb gibt es keine Bausteine. Ob ISiK durchgängig ergänzt wird, ist eine eigene Entscheidung (E11).

## 6. Kein Standard vorhanden

Geprüft wurden jeweils: oBDS-Feldliste und XSD 3.1.0 (Q14, Q15), die Profilliste von MII Onkologie 2026.0.3 (Q7), die weiteren MII-Module aus Abschnitt 3 und mCODE STU4 (Artefaktliste, Q17). ISiK wurde nur auf das Vorhandensein der Profile für Prozedur, Kontakt und Raucherstatus geprüft. KBV-Basisprofile wurden nicht geprüft.

- **brainMetastasisRiskProfile:** kein Feld und kein Profil für eine leitlinienbasierte Risikogruppe der ZNS-Metastasierung. Das mCODE-Profil `CancerRiskAssessment` ist abstrakt und hat nur Kindprofile für ALL und Rhabdomyosarkom. Es bleibt bei FHIR R4 `RiskAssessment`.
- **followUpInterval:** kein Standard kodiert Nachsorgeraster. Es bleibt bei FHIR R4 (`Timing`, Y-18). Die lokalen Codes brauchen ein eigenes ValueSet oder die Umstellung auf `Timing` (offener Punkt im Element).
- **structuredFollowUpPlan:** kein nationales Feld für „Nachsorgeplan vorhanden“. Der MII-`CarePlan` der Tumorkonferenz beschreibt etwas anderes.
- **screeningProgramEnrolment:** kein Standardziel. Die Lungenkrebsfrüherkennung mit Niedrigdosis-CT ist seit 2026-04-01 GKV-Leistung. § 44 KFE-RL (G-BA-Beschluss vom 2025-06-18) regelt die Dokumentation: Der Erstbefunder dokumentiert in der Patientenakte und meldet der Kassenärztlichen Vereinigung je Quartal drei Summenzahlen (untersuchte Personen, kontrollbedürftige Befunde, abklärungsbedürftige Befunde). Ein Datensatz je Person mit Einschlussdatum ist nicht vorgesehen. Nach § 46 Abs. 2 will der G-BA bis Ende 2028 die Voraussetzungen für ein Monitoring schaffen (Q23). Ein technisches Format der Quartalsberichte wurde nicht gesucht (**nicht geprüft**).
- **rehabilitationMeasure:** kein Feld in oBDS und MII Onkologie. Ein FHIR-Profil für Reha-Antrag oder Reha-Bericht wurde nicht gesucht (**nicht geprüft**).
- **physicalExaminationFinding:** kein eigenes Profil für Befunde der körperlichen Untersuchung. Es bleibt bei FHIR R4 `Observation`.
- **Teilweise ohne Ziel:** `curativeRecurrencePotential` (kein Feld für den kurativen Anspruch), `distressThermometerScore` (Profil vorhanden, Code für das Instrument fehlt), `psychoOncologyReferral` und `rehabilitationAndSocialCounselling` (oBDS kennt nur den Kontakt), `postTherapyComplication` (Spätfolgen aus der Nachsorge ohne oBDS-Feld).

## 7. Vorhandene Nachsorge-Mappings: Auffälligkeiten

Falsche Canonical-URLs, falsche Pfade oder veraltete Versionen wurden nicht gefunden. Es bleiben Lücken in der Form:

1. **Drei MII-Mappings ohne Version und ohne `notes`:** `bronchoscopyFollowUp.yaml:32`, `followUpVisitDate.yaml:36`, `laboratoryTestFollowUp.yaml:31`. Ersatztexte: Y-05, Y-19a, Y-20.
2. **Sieben FHIR-R4-Einträge ohne `profile_or_url`:** `firstFollowUpVisitDate.yaml:31`, `followUpVisitDate.yaml:39`, `rehabilitationAndSocialCounselling.yaml:33`, `rehabilitationMeasure.yaml:38`, `screeningProgramEnrolment.yaml:19`, `structuredFollowUpPlan.yaml:27`, `survivorshipCarePlan.yaml:37`. Ersatztexte: Y-16, Y-19b, Y-28b, Y-29, Y-30, Y-32, Y-33.
3. **Sammelangaben in `resource`** (nicht maschinell nutzbar): `followUpHistoryFinding` („Observation / Condition / Encounter“), `rehabilitationAndSocialCounselling` („Procedure / ServiceRequest“), `rehabilitationMeasure` („ServiceRequest / Procedure“), `screeningProgramEnrolment` („CarePlan / Encounter“). Die Bausteine nennen je eine Ressource und führen die zweite in `notes`. Für `followUpHistoryFinding` gilt T-17: `resource: Observation`, der Rest steht schon in `path`.
4. **Bildgebungsprozedur:** Die `notes` der fünf Bildgebungs-Elemente (`abdominalUltrasoundFollowUp`, `chestXRayFollowUp`, `ctAbdomenFollowUp`, `ctThoraxScan`, `petCtFollowUp`) nennen `mii-pr-bildgebung-bildgebungsprozedur` als Alternative ohne DICOM-Studie. Es fehlt der Hinweis, dass dort `Procedure.basedOn` 1..* Pflicht ist (Verweis auf `mii-pr-bildgebung-anforderung-bildgebung`, Q9). Ergänzung: T-01, T-06, T-07, T-09, T-21.
5. **`structuredFollowUpPlan`:** `path` ist „CarePlan.intent='plan'“. Das ist ein Festwert, kein Pfad zum booleschen Wert (Y-32).
6. **Fünf Ballot-Mappings** (`dlcoPercentPredicted`, `fev1PercentPredicted`, `pulmonaryFunctionTest`, `followUpHistoryFinding`, `smokingStatus`) sind richtig als Ballot gekennzeichnet. Für keines der drei Module gibt es am 2026-11-28 ein stabiles Release. Die Profile existieren in den genannten Ballot-Tags (Q13).
7. **Geprüft und stimmig** (Stichworte): `mii-pr-onko-verlauf` (Komponenten, Bindungen, `focus` 1..1), `mii-pr-onko-diagnose-primaertumor` (`Feststellungsdatum` 1.., `occurredFollowing`), `mii-pr-onko-tumorkonferenz` (`category` 1..1, `activity:obds.detail.code` 1.., `statusReason`), `mii-pr-onko-operation`, `-strahlentherapie`, `-systemische-therapie` (`extension:Intention` 1..1), `mii-pr-onko-strahlentherapie-bestrahlung-strahlentherapie` (`bodySite` extensible `mii-vs-strahlentherapie-zielgebiet`), `mii-pr-onko-allgemeiner-leistungszustand-ecog` (Codes 423740007 und 89262-0 „ECOG Performance Status [Interpretation]“, `coding:obds` 1..1), `mii-pr-bildgebung-radiologischer-befund` (`imagingStudy` 1.., `conclusionCode`-Slices), MII Fall (Basis 2026.0.1), MII Dokument 2026.0.1, mCODE `CancerDiseaseStatus`, KBV MIO PKA (Profilname im Paket 1.0.0 vorhanden). Die Gegenprüfung hat diese Punkte in den StructureDefinitions der genannten Versionen nachgelesen und bestätigt; bei KBV MIO PKA nur den Profilnamen.

Die Zeilenangaben unter Nr. 1 zeigen auf `profile_or_url` des Eintrags, die unter Nr. 2 auf die Zeile `- standard: fhir-r4-base`.

## 8. Alle Phasen: 15 MII-Mappings ohne Version

Zählung per Skript über alle `standard_mappings` mit `standard: fhir-mii-kds`: 72 Einträge, davon 15 ohne Versionsangabe in `notes`. Alle 15 haben gar kein `notes`-Feld. Alle 15 stehen in ihrem Element an Position [0].

Die Basismodule Person, Fall, Diagnose und Prozedur erscheinen seit 2026 gemeinsam im Paket `de.medizininformatikinitiative.kerndatensatz.base`. Die Canonical-URLs der Profile sind gleich geblieben (`…/fhir/core/modul-<modul>/StructureDefinition/…`). Die Einzelpakete enden bei 2025.0.1 (Q1, Q2, Q3).

| Nr. | ID | Datei:Zeile (unter `elements/`) | Profil (Canonical-Ende) | Pfad heute | Richtige Version | Zusatzbefund |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Y-05 | `follow-up/bronchoscopyFollowUp.yaml:32` | `modul-prozedur/…/Procedure` | `Procedure.performedDateTime` | Basis 2026.0.1 | Pfad stimmt (`performed[x]` 1..1). |
| 2 | Y-19a | `follow-up/followUpVisitDate.yaml:36` | `modul-fall/…/KontaktGesundheitseinrichtung` | `Encounter.period.start` | Basis 2026.0.1 | `period.start` MS. |
| 3 | Y-20 | `follow-up/laboratoryTestFollowUp.yaml:31` | `modul-labor/…/ObservationLab` | `Observation.code` | Laborbefund 2026.0.3 | — |
| 4 | M-04 | `primary-care/acuteIntercurrentIllness.yaml:28` | `modul-diagnose/…/Diagnose` | (kein Pfad) | Basis 2026.0.1 | `path` fehlt; passend wäre `Condition.code`. |
| 5 | M-05 | `primary-care/birthYear.yaml:28` | `modul-person/…/Patient` | `Patient.birthDate` (Präzision Jahr) | Basis 2026.0.1 | `birthDate` MS. |
| 6 | M-06 | `primary-care/cancerDiagnosis.yaml:36` | `modul-diagnose/…/Diagnose` | `Condition.code` | Basis 2026.0.1 | `code` 1..1. |
| 7 | M-07 | `primary-care/comorbidity.yaml:33` | `modul-diagnose/…/Diagnose` | `Condition.code` (ICD-10-GM) | Basis 2026.0.1 | Slice `icd10-gm` vorhanden. |
| 8 | M-08 | `primary-care/lastPracticeContactDate.yaml:17` | `modul-fall/…/KontaktGesundheitseinrichtung` | `Encounter.period.end` | Basis 2026.0.1 | `period.end` MS. |
| 9 | M-09, Z-09 | `primary-care/patientContactMasterData.yaml:34` | `modul-person/…/Patient` | `Patient.address / Patient.telecom / Patient.communication.language` | Basis 2026.0.1 | Nur `address` ist im Profil ausgeprägt (Slices Strassenanschrift, Postfach). `telecom` und `communication` kommen in der Profilquelle nicht vor. |
| 10 | M-10 | `primary-care/patientName.yaml:25` | `modul-person/…/Patient` | `Patient.name` | Basis 2026.0.1 | `name` MS, Slices `name` und `geburtsname`. |
| 11 | M-11, Z-11 | `primary-care/reasonForEncounter.yaml:36` | `modul-fall/…/KontaktGesundheitseinrichtung` | `Encounter.reasonCode` | Basis 2026.0.1 | `reasonCode` kommt in der Profilquelle nicht vor. Ausgeprägt sind `extension:Aufnahmegrund` (0..1 MS) und `diagnosis` (MS). |
| 12 | M-12, Z-12 | `primary-care/responsiblePrimaryCarePhysician.yaml:22` | `modul-person/…/Patient` | `Patient.generalPractitioner` | Basis 2026.0.1 | `generalPractitioner` kommt in der Profilquelle nicht vor. |
| 13 | M-13 | `primary-care/treatmentSideEffectOrComplication.yaml:43` | `modul-diagnose/…/Diagnose` | (kein Pfad) | Basis 2026.0.1 | `path` fehlt; passend wäre `Condition.code`. |
| 14 | M-14 | `surveillance/postInductionEvaluationDate.yaml:24` | `modul-fall/…/KontaktGesundheitseinrichtung` | `Encounter.period.start` | Basis 2026.0.1 | `period.start` MS. Überschneidung mit dem Teilpaket Surveillance (Abschnitt 13). |
| 15 | M-15 | `surveillance/surveillanceVisit.yaml:31` | `modul-fall/…/KontaktGesundheitseinrichtung` | `Encounter.period.start` | Basis 2026.0.1 | `period.start` MS. Überschneidung mit dem Teilpaket Surveillance (Abschnitt 13). |

„Kommt in der Profilquelle nicht vor“ heißt: Das Element ist im FHIR-Basistyp erlaubt und vom MII-Profil nicht verboten, aber dort weder als Must-Support markiert noch näher bestimmt. Ein Standort muss es nicht liefern. Das Mapping ist formal richtig, aber schwächer als die übrigen.

Der fehlende `path` bei Nr. 4 und Nr. 13 ist ein Befund ohne eigene Änderung in der Zustimmungstabelle. M-04 und M-13 ergänzen nur die Version.

**Texte für M-04 bis M-15** (neues Feld `notes`, nach Hausstil wie in `firstFollowUpVisitDate.yaml`):

```yaml
# Fall: M-08, M-11, M-14, M-15
  notes: 'MII KDS Fall, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion fall 2025.0.1).'
# Diagnose: M-04, M-06, M-07, M-13
  notes: 'MII KDS Diagnose, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion diagnose 2025.0.1).'
# Person: M-05, M-09, M-10, M-12
  notes: 'MII KDS Person, seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base (2026.0.1; letzte Einzelversion person 2025.0.1).'
```

Die Texte für Prozedur (Nr. 1) und Labor (Nr. 3) stehen in Y-05 und Y-20.

**Zusatzhinweise Z-09, Z-11, Z-12** (Entscheidung E10; werden mit einem Leerzeichen an die Versionsangabe angehängt):

```text
Z-09: Patient.telecom und Patient.communication sind im MII-Profil nicht ausgeprägt (kein Must-Support); Pfade aus dem FHIR-Basistyp. Ausgeprägt ist nur Patient.address (Slices Strassenanschrift, Postfach).
Z-11: Encounter.reasonCode ist im MII-Profil nicht ausgeprägt (kein Must-Support); Pfad aus dem FHIR-Basistyp. Ausgeprägt sind extension:Aufnahmegrund (0..1 MS) und Encounter.diagnosis (MS).
Z-12: Patient.generalPractitioner ist im MII-Profil nicht ausgeprägt (kein Must-Support); Pfad aus dem FHIR-Basistyp.
```

Die Recherche schlägt für alle drei denselben Satz vor: „Das Element ist im MII-Profil nicht ausgeprägt (kein Must-Support); Pfad aus dem FHIR-Basistyp.“ Bei der Aufbereitung wurde er je Element genauer gefasst, weil bei Nr. 9 nur zwei der drei Pfade betroffen sind. Die Tatsachen stammen aus der Tabelle oben.

Hinweis zum Paketnamen Labor: Simplifier führt das Paket als `de.medizininformatikinitiative.kerndatensatz.laborbefund` (Q4). Die Datei `package.json` im GitHub-Tag 2026.0.3 nennt `de.medizininformatikinitiative.kerndatensatz.labor` (Q5). Maßgeblich für die Installation ist der Name in der Paketregistratur.

## 9. FDPG-Abfragbarkeit

Das FDPG erzeugt seine Suchkriterien mit dem `fhir-ontology-generator`. Die jüngste reguläre Version ist v5.2.1 vom 2026-11-12. v5.2.2 vom 2026-11-17 ist auf GitHub als Vorabversion („Pre-release“) markiert; die Nutzbarkeitsprüfung vom 2026-11-27 nennt sie als Release. Die Modullisten beider Versionen sind gleich (Q19).

Die **Kohortenselektion** (Machbarkeitsanfrage) hat 11 Module. Jedes ist an eine feste Paketversion gebunden (`required_packages.json` je Modul, Tag v5.2.2):

| Modul | Paket und Version |
| --- | --- |
| Person | `kerndatensatz.person` 2025.0.0-alpha4 |
| Fall | `kerndatensatz.fall` 2025.0.0-alpha4 |
| Diagnose | `kerndatensatz.diagnose` 2025.0.0-alpha2 |
| Prozedur | `kerndatensatz.prozedur` 2025.0.0-alpha2 |
| Labor | `kerndatensatz.laborbefund` 2025.0.0-alpha1 |
| Medikation | `kerndatensatz.medikation` 2025.0.0-alpha5 |
| Onkologie | `kerndatensatz.onkologie` 2025.1.0 |
| Molgen | `kerndatensatz.molgen` 2026.0.4 |
| Bioprobe | `kerndatensatz.biobank` 2025.0.0 |
| Einwilligung | `kerndatensatz.consent` 1.0.7 |
| ICU | `kerndatensatz.icu` 2025.0.1 |

Die **Datenselektion und -extraktion** (für Datenausleitungen nach der Kohortenbildung) kennt mehr Module: zusätzlich Bildgebung 2025.0.2, Pathologie 2025.0.2, Mikrobiologie 2025.0.1, Studie 2025.0.0, MTB 2025.0.0-ballot und Symptom 2024.0.0-ballot (`data_selection_extraction/required-packages.json`). Lungenfunktion, Kardiologie, Dokument, PRO und Soziodemographie stehen in keiner der beiden Listen.

Was das für die Onkologie-Mappings des Katalogs heißt:

- Der Katalog verweist auf MII Onkologie 2026.0.3, die FDPG-Ontologie baut auf 2025.1.0. Die Canonical-URLs tragen keine Version. Die FDPG-Kriterien setzen auf dieselben Basisprofile auf (z. B. `…/modul-prozedur/StructureDefinition/Procedure`). Ob sich ValueSets zwischen 2025.1.0 und 2026.0.3 geändert haben, wurde **nicht geprüft**. Das Tag 2025.1.0 liegt im GitHub-Repo des Moduls nicht vor.
- Das Onkologie-Modul ordnet 34 Profile Kriterien zu (`profile_to_query_meta_data_resolver_mapping.json`), darunter Primärdiagnose, Verlauf, Fernmetastasen, ECOG, Karnofsky, Operation, Systemtherapie, Bestrahlung, Tumorkonferenz, Nebenwirkung, TNM, Residualstatus, Tod.
- Abfragbar ist jeweils nur, was das Kriterium als Code, Wert oder Attribut führt:

| Kriterium | abfragbar | nicht abfragbar (Beispiele) |
| --- | --- | --- |
| Verlauf | `Observation.code`, Gesamtbeurteilung (`value`), ICD-10 der Tumordiagnose, Datum | Komponenten Primärtumor, Lymphknoten, Fernmetastasen (z. B. R = Lokalrezidiv) |
| Fernmetastasen | Lokalisation (`value`, z. B. BRA), ICD-10 der Tumordiagnose, Datum | — |
| ECOG | Wert (`value.coding`), Datum | — |
| Operation | OPS- oder SNOMED-Kode, ICD-10 der Tumordiagnose, Datum | Intention (kurativ, palliativ), Komplikationen |
| Systemtherapie | Kode, ICD-10 der Tumordiagnose, Zeitraum | Intention |
| Tumorkonferenz | Typ der Konferenz (`category`), ICD-10 der Tumordiagnose | Therapieempfehlung |
| Nebenwirkung | CTCAE-Grad (`seriousness`) | Art der Nebenwirkung (MedDRA) |
| Fall (Basismodul) | Kontaktklasse, Status, Fachabteilung, Kontaktebene, Kontaktart, Zeitraum | Kontakttyp „Nachsorge“ (SNOMED in `Encounter.type`) |
| Prozedur (Basismodul) | OPS-Kode, SNOMED-Kode, Prozedurenkategorie (SNOMED in `category`), Datum | — |
| Laboruntersuchung | LOINC-Kode, Interpretation, Datum (Wertfilter nicht geprüft) | — |

- Für das Kursprofil `mii-pr-onko-strahlentherapie` steht im Resolver-Mapping kein Eintrag, nur für die beiden Bestrahlungsprofile. Im Modulordner liegen zwar eine Datei `StrahlentherapieQueryingMetaData.json` (Kode über `Procedure.code.coding:ops`) und ein FDPG-Profil mit dem Namen `MII_PR_Onko_Strahlentherapie_neu`. Das Resolver-Mapping nennt aber keines von beiden. Ob das Portal ein Kriterium „Strahlentherapie“ zeigt, ist **nicht bestätigt**.
- Nachzählung im Katalog (Zuordnung über die Canonical-URL): 36 der 72 MII-Einträge treffen ein Kriterium der Kohortenselektion (Gegenprüfung: gleiche Zahl, verteilt auf 31 Elemente). 2 weitere zeigen auf das Modul Molgen (`variante`, `therapeutische-implikation`). Das Resolver-Mapping dieses Moduls kennt nur `MII_PR_MolGen_MolekulargenetischerBefundbericht`. Ob die beiden Profile über den Befundbericht abfragbar sind, wurde nicht geprüft. Die Nutzbarkeitsprüfung vom 2026-11-27 nennt 37 Einträge und 32 Elemente.
- **Nachsorge:** 22 von 34 Elementen haben ein MII-Mapping, bei 8 trifft es ein Kriterium: `bronchoscopyFollowUp`, `curativeRecurrencePotential`, `curativeTreatmentModality`, `ecogPerformanceStatus`, `firstFollowUpVisitDate`, `followUpVisitDate`, `laboratoryTestFollowUp`, `recurrenceOrSecondPrimary`. Mit den Vorschlägen kämen bis zu 9 dazu: `brainMriFinding`, `brainMriHighRisk`, `ctAbdomenFollowUp`, `ctThoraxFinding`, `ctThoraxScan`, `petCtFollowUp`, `postTherapyComplication`, `pulmonaryFunctionTest`, `tobaccoCessationCounselling`. Zusammen 17 von 34.
- „Kriterium vorhanden“ heißt nicht „Daten vorhanden“. Ob ein Standort z. B. Bildgebung als OPS-Prozedur oder Beratungen als SNOMED-Prozedur liefert, weiß der Katalog nicht.

Empfehlung: FDPG-Angaben nicht in die `notes` der Elemente schreiben, sondern als datierten Abgleich mit Ontologie-Version führen. Die Bausteine in Abschnitt 5 enthalten deshalb keine FDPG-Aussagen.

## 10. Stichprobe `elements/primary-care/` (8 Mappings)

| Element [Index] | Mapping | geprüft gegen | Ergebnis |
| --- | --- | --- | --- |
| patientName [0] | MII Person `Patient.name` | Profilquelle Basis 2026.0.1 (Q2) | Richtig. `name` MS mit Slices `name` und `geburtsname`. Version fehlt (M-10). |
| responsiblePrimaryCarePhysician [0] | MII Person `Patient.generalPractitioner` | Profilquelle Basis 2026.0.1 (Q2) | Formal richtig, aber schwach: `generalPractitioner` ist im Profil nicht ausgeprägt. Version fehlt (M-12, Z-12). |
| reasonForEncounter [0] | MII Fall `Encounter.reasonCode` | Profilquelle Basis 2026.0.1 (Q2) | Formal richtig, aber schwach: `reasonCode` ist im Profil nicht ausgeprägt; das Profil führt `extension:Aufnahmegrund` und `diagnosis`. Version fehlt (M-11, Z-11). |
| cancerDiagnosis [2] | KBV MIO PKA `KBV_PR_MIO_NFD_Condition` | Paketliste und Profilliste `kbv.mio.patientenkurzakte` 1.0.0 (Q21) | Profilname im Paket vorhanden, 1.0.0 ist die aktuelle Version. Die Slice-Angaben im `path` wurden nicht nachgelesen (**nicht bestätigt**). |
| currentMedicationPlan [0] | gematik ePA `emp-medication-request`, `de.gematik.epa.medication` 1.3.5 | Paketliste und Profilliste (Q20) | Richtig. Profil „eMP MedicationRequest“ im Paket vorhanden; 1.3.5 ist `latest` (daneben 1.4.0-ballot.1). |
| treatmentIntent [1] | mCODE `mcode-procedure-intent` | Erweiterungs- und ValueSet-Seite STU4 (Q17) | Richtig. Der Kontext umfasst Procedure, MedicationRequest, MedicationAdministration, ServiceRequest; 373808002 und 363676003 stehen im ValueSet. |
| tnmStage [1] | mCODE `mcode-tnm-stage-group` | Profilseite STU4 (Q17) | Richtig. Version 4.0.0; `code` und `value[x]` je preferred gebunden. |
| laboratoryResultsReport [0] | MII Labor `DiagnosticReportLab` | StructureDefinition Laborbefund 2026.0.3 (Q5) | Richtig. Slice `loinc-labReport` mit Pattern LOINC 11502-2 „Laboratory report“, `result` 1..*. |

Ergebnis der Stichprobe: 6 von 8 ohne Einwand, 2 formal richtig mit schwacher Bindung an das Profil. Kein Mapping ist falsch.

## 11. Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung | betrifft |
| --- | --- | --- | --- | --- |
| E1 | 15 MII-Mappings ohne Version: jetzt ergänzen? | (a) Version sofort als Text in `notes` (Abschnitt 8) · (b) erst mit neuen Schemafeldern `package`/`version` | (a). Kleiner Aufwand, kein Eingriff ins Schema. Die Schemafelder bleiben ein eigenes Thema. | Y-05, Y-19a, Y-20, M-04 bis M-15 |
| E2 | Untersuchungen mit OPS-Kode zusätzlich auf MII Prozedur abbilden (`brainMriHighRisk`, `ctAbdomenFollowUp`, `ctThoraxScan`, `petCtFollowUp`, `pulmonaryFunctionTest`)? | (a) alle fünf · (b) nur die zwei ohne stabiles Ziel (`brainMriHighRisk`, `pulmonaryFunctionTest`) · (c) nein | (a). Stabiles Profil, gleiche Begründung für alle fünf. Zu beachten: Bei OPS-Kodierung ist `Procedure.category` mit SNOMED-Coding Pflicht (`proc-mii-1`). | Y-04b, Y-07, Y-09, Y-21, Y-26 |
| E3 | FHIR-Gegenstücke zu vorhandenen oBDS-Einträgen ergänzen (`brainMriFinding`, `ctThoraxFinding`)? | (a) ja · (b) nein | (a). | Y-03a, Y-03b, Y-08 |
| E4 | `postTherapyComplication`: welche Ziele? | (a) alle vier Einträge mit Kennzeichnung „teilweise“ · (b) nur MII Diagnose · (c) erst Wertebereich und Ursachenzuordnung klären | (a), zusammen mit dem offenen Punkt zur Therapiezuordnung. | Y-23a bis Y-23d |
| E5 | oBDS-Feld 25 (Sozialdienst- bzw. Psychoonkologiekontakt) als Näherung aufnehmen (`psychoOncologyReferral`, `rehabilitationAndSocialCounselling`)? | (a) ja, mit Hinweis „Kontakt, nicht Vermittlung“ · (b) nein | (a). | Y-25a, Y-28a |
| E6 | Internationale mCODE-Einträge ergänzen? | (a) nur `ecogPerformanceStatus` · (b) zusätzlich `curativeTreatmentModality` und `recurrenceOrSecondPrimary` · (c) keine | (a). Die beiden anderen bringen wenig Zusatznutzen. | Y-14 (ja); Y-11, Y-27 (nein) |
| E7 | `distressThermometerScore`: MII-PRO-Score-Instanz aufnehmen, obwohl ein Code für das Instrument fehlt? | (a) ja, mit lokalem Code · (b) nur FHIR R4 · (c) abwarten | (a). Das Profil ist stabil; der fehlende Code ist als offener Punkt schon erfasst. | Y-12a, Y-12b |
| E8 | `followUpVisitDate`: oBDS 17.1 als Näherung aufnehmen? | (a) ja, als „näherungsweise“ gekennzeichnet · (b) erst nach Rückfrage bei der Tumordokumentation · (c) nein | (b). Ob Nachsorgetermine regelhaft als Verlaufsmeldung erscheinen, ist nicht belegt. | Y-19c (nein) |
| E9 | FHIR-R4-Einträge bereinigen (URL ergänzen, eine Ressource je Eintrag; 7 Einträge)? | (a) ja, wie in den Bausteinen (zweite Ressource in `path` und `notes`) · (b) ja, aber je Ressource ein eigener Eintrag (betrifft Y-28b, Y-29 und Y-34b) · (c) nein | (a). Variante (b) ist für Maschinen sauberer, weil `path` dann nur Elemente der genannten Ressource enthält; sie bringt bis zu 4 Einträge mehr. | Y-16, Y-19b, Y-28b, Y-29, Y-30, Y-32, Y-33 |
| E10 | Hausarzt-Mappings auf im MII-Profil nicht ausgeprägte Elemente (`Patient.generalPractitioner`, `Patient.telecom`, `Patient.communication`, `Encounter.reasonCode`): wie führen? | (a) als `fhir-mii-kds` belassen und in `notes` kennzeichnen · (b) auf `fhir-r4-base` umstellen | (a). Das Profil verbietet die Elemente nicht; der Hinweis verhindert falsche Erwartungen. | Z-09, Z-11, Z-12 |
| E11 | ISiK (`ISiKProzedur`, `ISiKKontaktGesundheitseinrichtung`) durchgängig als weiteres nationales Ziel ergänzen? | (a) jetzt nicht, eigener Durchgang mit Profilprüfung · (b) sofort für alle Prozedur- und Kontakt-Elemente · (c) gar nicht | (a). Die Profile existieren, ihr Inhalt ist noch nicht gegen die Elemente geprüft. | keine Änderung |
| E12 | Glossar (AGENTS.md Regel 5): Kürzel aus den neuen `notes` aufnehmen (UCUM, SDC, IPS)? | (a) ja, zusammen mit Y-12a bzw. Y-20 · (b) Kürzel in den `notes` ausschreiben · (c) nein | (a). | `GLOSSARY.md` |

Ohne eigene Entscheidungsfrage: Y-04a, Y-18, Y-25b, Y-34a, Y-34b sowie die Textänderungen T-01, T-06, T-07, T-09, T-17, T-21. Die Recherche schlägt sie ohne Vorbehalt vor. T-17 folgt derselben Linie wie E9 (eine Ressource je Eintrag), ist dort aber nicht mitgezählt.

Für E9 (b) und E10 (b) gibt es keine ausgearbeiteten Bausteine.

## 12. Offene Punkte und Risiken

- **SNOMED-Hierarchie:** Die Recherche hat nicht geprüft, ob die SNOMED-Codes der Elemente `tobaccoCessationCounselling`, `bronchoscopyFollowUp` und `pulmonaryFunctionTest` Nachfahren von 71388002 (Procedure) sind. Die Gegenprüfung hat das am öffentlichen HL7-Terminologieserver tx.fhir.org geprüft (`$subsumes`, 2026-11-28; der Server meldet bei `$expand` SNOMED CT International 20260701). Ergebnis „subsumes“ für alle sieben Codes von `tobaccoCessationCounselling` (710081004, 225323000, 702388001, 151159008, 719591006, 771155005, 395700008), für 10847001 und für 23426006. Kontrolle mit dem Befundcode 84004001: „not-subsumed“. Die Prüfung am MII-Terminologieserver steht aus (Q24).
- **oBDS-Feld 25:** Die Zuordnung der Feldnummern 25.1–25.3 zu `Modul_Allgemein/Sozialdienstkontakt` und `/Psychoonkologiekontakt` ist aus dem Inhalt abgeleitet. Die Feldseiten nennen keinen XML-Namen (Y-25a, Y-28a).
- **oBDS 17.1:** Ob jeder Nachsorgetermin eine Verlaufsmeldung auslöst, ist nicht geprüft (Y-19c).
- **OPS 9-501:** Titel bestätigt. Der Kode steht in OPS 2026 (Seitenstand 2025-10-17) und in OPS 2027 (Seitenstand 2026-10-16) des BfArM (Q22). Er steht nicht im `value_set` von `tobaccoCessationCounselling`.
- **Distress-Thermometer:** Dass es keinen LOINC- oder SNOMED-Code gibt, stammt aus `value_set.notes`. Gegenprobe der Gegenprüfung: Textsuche „distress thermometer“ auf tx.fhir.org in LOINC 2.83 und in SNOMED CT International 20260701, jeweils 0 Treffer (Q24). Eine Textsuche schließt anders benannte Konzepte nicht aus.
- **`postTherapyComplication`:** Das Element ist nur teilweise abbildbar. oBDS und MII Onkologie hängen Komplikationen an die Therapie, nicht an den Nachsorgetermin. Im Profil für Nebenwirkungen ist der CTCAE-Grad Pflicht; das Element erfasst ihn nicht. Das MII-Diagnose-Profil bildet die auslösende Therapie nicht ab (Y-23a bis Y-23d).
- **KBV MIO PKA:** Die Slice-Angaben im `path` von `cancerDiagnosis` wurden nicht nachgelesen (**nicht bestätigt**).
- **KFE-RL:** Ein technisches Format der Quartalsberichte nach § 44 wurde nicht gesucht (**nicht geprüft**).
- **FDPG:** Ob das Portal ein Kriterium „Strahlentherapie“ zeigt und ob die beiden Molgen-Profile abfragbar sind, ist **nicht bestätigt** (Abschnitt 9).
- **Nicht betrachtet:** KBV-Basisprofile. Bei ISiK ist nur geprüft, dass die Profile für Prozedur und Kontakt in 6.0.0 existieren, nicht ihr Inhalt. Palliativ- und Surveillance-Elemente gehören zu anderen Teilpaketen; hier sind nur ihre MII-Versionsangaben behandelt.
- **Ballot-Module:** Lungenfunktion, Symptom und Kardiologie liegen weiter nur als Ballot vor. Bei einem stabilen Release sind die fünf Einträge aus Abschnitt 7 Nr. 6 neu zu prüfen.
- **Gruppen und Sicherheit:** Die Gruppen der Zustimmungstabelle und die Zusammenfassung zweier Sicherheitswerte zu einem sind bei der Aufbereitung entstanden. Sie sind eine Lesehilfe, kein Prüfergebnis.
- **Keine fachliche Prüfung:** Recherche, Gegenprüfung und Aufbereitung stammen von KI-Agenten. Die klinische Passung der Ziele hat keine Person beurteilt.

## 13. Hinweise zur Umsetzung

Nichts davon ist umgesetzt. Bei einer Freigabe ist Folgendes zu beachten.

**Reihenfolge und Positionen**

- Die Positionen `[0]`, `[1]` gelten für den Stand der Dateien am 2026-11-28. Zuerst ersetzen und Hinweise ergänzen, dann neue Einträge aufnehmen. So bleiben die Positionen gültig.
- Ein ergänzter Hinweis wird mit einem Leerzeichen an vorhandene `notes` angehängt. Fehlt `notes`, entsteht das Feld neu. Z-09, Z-11 und Z-12 kommen nach der Versionsangabe (M-09, M-11, M-12).
- Katalog-Konvention: nationale Ziele vor internationalen. Vier neue Einträge gehören deshalb nicht ans Ende:

| ID | Element | Position des neuen Eintrags |
| --- | --- | --- |
| Y-08 | ctThoraxFinding | nach dem oBDS-Eintrag [1], vor dem mCODE-Eintrag [2] |
| Y-19c | followUpVisitDate | vor den beiden FHIR-Einträgen (an den Anfang) |
| Y-26 | pulmonaryFunctionTest | nach dem Ballot-Eintrag [0], vor dem FHIR-R4-Eintrag [1] |
| Y-28a | rehabilitationAndSocialCounselling | vor dem FHIR-R4-Eintrag [0] (an den Anfang) |

**Überschneidung mit dem Teilpaket Surveillance**

- M-14 (`postInductionEvaluationDate`) und M-15 (`surveillanceVisit`) ergänzen nur die Versionsangabe. Der Vorschlag zum Teilpaket Surveillance ersetzt dieselben beiden Einträge durch einen ausführlicheren Text, der die Version ebenfalls nennt. Wird jener übernommen, entfallen M-14 und M-15. Beides zusammen würde die Version doppelt nennen.
- Derselbe Vorschlag legt (Stand der Aufbereitung) für diese beiden Elemente je einen neuen FHIR-R4-Eintrag ohne `profile_or_url` an, nach dem Muster von `followUpVisitDate`. Dieses Muster wird hier mit Y-19b berichtigt (E9). Beides sollte gleich entschieden werden.

**Folgepflichten (AGENTS.md Regeln 3 bis 5)**

- **Audit und Version:** je übernommener Änderung ein Eintrag in `docs/audit-log.md`. Nach `docs/howto-add-element.md` §C (Zeile 213) sind Änderungen an Standard-Mappings nicht brechend: Patch-Sprung, ID unverändert. Elemente, die noch in keinem Release standen, bleiben bei 0.1.0.
- **Zähler:** Mit allen 25 neuen Einträgen steigt die Zahl der Mapping-Einträge von 153 auf 178 (ohne Y-11, Y-19c und Y-27: 175), die Zahl der Elemente mit Mapping von 81 auf 87 und die Zahl der MII-Einträge von 72 auf 86. Die Zahl der Mappings ohne `profile_or_url` sinkt von 28 auf 21. Die Zahl der verschiedenen Mapping-Ziele mit Profil oder URL steigt nach der Zählweise von `catalog/statistics.md` von 56 auf 64 (nur Empfohlenes: 62). Die Zahlen sind bei der Aufbereitung in einer Simulation im Arbeitsspeicher nachgerechnet.
- **Wo die Zähler stehen:** Im Stand `fda8c99` steht die Zahl 153 nur in einem datierten Bericht (`docs/reviews/2026-10-14-zweitpruefung.md:95`), der nicht fortgeschrieben wird. Im Arbeitsstand vom 2026-11-28 liegt zusätzlich die neue, noch nicht versionierte Sicht `catalog/statistics.md` mit diesen Zählern (Zeilen 11–15). Die generierten Sichten sind nach jeder Übernahme neu zu erzeugen. Das Skript dafür schreibt und wurde hier nicht ausgeführt.
- **Glossar:** `GLOSSARY.md` enthält die Kürzel UCUM, SDC und IPS nicht (Suche am 2026-11-28). Sie kommen in den `notes` von Y-12a und Y-20 vor; UCUM und SDC stehen auch schon in vorhandenen Elementen (E12).
- **Offene Punkte der Elemente:** Mehrere `notes` verweisen auf „offene Punkte“ des Elements (Y-03a, Y-18, Y-29). Diese Punkte stehen schon in den Elementen und bleiben offen.

## 14. Quellen

Abruf aller Quellen: 2026-11-28.

| Schlüssel | Quelle | URL |
| --- | --- | --- |
| Q1 | Simplifier-Paketliste MII Basis | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base |
| Q2 | MII Basis, Tag v2026.0.1: Profile (`MII_PR_Prozedur_Procedure.fsh`, `MII_PR_Fall_KontaktGesundheitseinrichtung.fsh`, `MII_PR_Diagnose_Condition.fsh`, `MII_PR_Person_Patient.fsh`), Versionsregel `rulesets/version.fsh`, ValueSets, Invarianten (`invariants/proc-mii-1.fsh`, `invariants/sct-ops-1.fsh`) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1/input/fsh |
| Q3 | Simplifier-Paketlisten der Einzelmodule | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.prozedur · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.fall · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.person · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.diagnose |
| Q4 | Simplifier-Paketliste MII Laborbefund | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.laborbefund |
| Q5 | MII Labor, Tag 2026.0.3: `MII_PR_Labor_Laboruntersuchung.fsh`, `StructureDefinition-mii-pr-labor-laborbefund.json`, `package.json` | https://github.com/medizininformatik-initiative/kerndatensatzmodul-labor/tree/2026.0.3 |
| Q6 | Simplifier-Paketliste MII Onkologie | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie |
| Q7 | MII Onkologie, Tag v2026.0.3: StructureDefinitions, ValueSets, CodeSystems (`mii-pr-onko-verlauf`, `-fernmetastasen`, `-operation`, `-nebenwirkung-adverse-event`, `-tumorkonferenz`, `-strahlentherapie`, `-systemische-therapie`, `-diagnose-primaertumor`, `-allgemeiner-leistungszustand-ecog`, `-mamma-sozialdienst`) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources · Release-Liste: https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/releases |
| Q8 | Simplifier-Paketliste MII Bildgebung | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.bildgebung |
| Q9 | MII Bildgebung, Tag v2026.0.0: `mii-pr-bildgebung-bildgebungsstudie`, `-bildgebungsprozedur`, `-radiologischer-befund`, ValueSet `mii-vs-bildgebung-imaging-procedure-code-sct` | https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/tree/v2026.0.0/fsh-generated/resources |
| Q10 | Simplifier-Paketliste MII PRO | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.pros |
| Q11 | MII PRO, Tag v2026.7.0: `mii-pr-pro-score-instance`, `mii-pr-pro-questionnaire-response`, `mii-cs-pro-score-catalogue`, `mii-cs-pro-questionnaire-catalogue` | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/tree/v2026.7.0/fsh-generated/resources |
| Q12 | Simplifier-Paketlisten Lungenfunktion, Symptom, Kardiologie, Dokument | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.lungenfunktion · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.symptom · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.kardiologie · https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.dokument |
| Q13 | Ballot-Tags: Lungenfunktion v2027.0.0-ballot.1, Kardiologie v2027.0.0-ballot, Symptom v2027.0.0-ballot | https://github.com/medizininformatik-initiative/kerndatensatz-lungenfunktion/tree/v2027.0.0-ballot.1 · https://github.com/medizininformatik-initiative/kerndatensatz-kardiologie/tree/v2027.0.0-ballot · https://github.com/medizininformatik-initiative/kerndatensatzmodul-symptome/tree/v2027.0.0-ballot |
| Q14 | oBDS-Feldliste und Feldseiten 13.5, 17.1, 25.1, 25.2, 25.3 | https://basisdatensatz.de/basisdatensatz · https://basisdatensatz.de/feld/194/op-komplikationen · https://basisdatensatz.de/feld/219/untersuchungsdatum-verlauf · https://basisdatensatz.de/feld/336/kontakt-art · https://basisdatensatz.de/feld/337/kontakt-status · https://basisdatensatz.de/feld/338/kontakt-datum |
| Q15 | oBDS-XSD 3.1.0 (die Adresse ohne `www` leitet auf die Adresse mit `www` um) | https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd · https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd |
| Q16 | oBDS-XSD 3.0.4, Kopie in einem GitHub-Projekt (Zeilen 1047–1053, 1945–1950, 4186 ff., 4626–4642) | https://github.com/bzkf/obds2-to-obds3/blob/master/lib/src/main/resources/schema/oBDS_v3.0.4.xsd |
| Q17 | mCODE STU4: Paketliste, Artefaktliste, Profile und Erweiterung | https://hl7.org/fhir/us/mcode/package-list.json · https://hl7.org/fhir/us/mcode/artifacts.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-ecog-performance-status.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-cancer-related-surgical-procedure.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-radiotherapy-course-summary.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-procedure-intent.html · https://hl7.org/fhir/us/mcode/ValueSet-mcode-procedure-intent-vs.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-primary-cancer-condition.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-cancer-risk-assessment.html · https://hl7.org/fhir/us/mcode/StructureDefinition-mcode-tnm-stage-group.html |
| Q18 | FHIR R4 (4.0.1): CarePlan, ServiceRequest, Procedure, EpisodeOfCare, Observation, Encounter, Datentyp Timing | https://hl7.org/fhir/R4/careplan.html · https://hl7.org/fhir/R4/servicerequest.html · https://hl7.org/fhir/R4/procedure.html · https://hl7.org/fhir/R4/episodeofcare.html · https://hl7.org/fhir/R4/observation.html · https://hl7.org/fhir/R4/encounter.html · https://hl7.org/fhir/R4/datatypes.html#Timing |
| Q19 | FDPG `fhir-ontology-generator`: Releases; Module der Kohortenselektion und Datenselektion im Tag v5.2.2 (je Modul `required_packages.json`, `profile_to_query_meta_data_resolver_mapping.json`, Ordner `QueryingMetaData`) | https://github.com/medizininformatik-initiative/fhir-ontology-generator/releases · https://github.com/medizininformatik-initiative/fhir-ontology-generator/tree/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules · https://github.com/medizininformatik-initiative/fhir-ontology-generator/tree/v5.2.2/projects/fdpg-ontology/input/data_selection_extraction |
| Q20 | gematik-Paketlisten ISiK (mit Profilliste 6.0.0), ISiK-Quellstand `v.6.0.0` auf GitHub, ISiK-Basismodul, ePA Medication (mit Profilliste 1.3.5), ePA MHD | https://packages.simplifier.net/de.gematik.isik · https://simplifier.net/packages/de.gematik.isik/6.0.0/~files?category=Profile · https://github.com/gematik/spec-ISiK-Basismodul/tree/v.6.0.0/Resources/fsh-generated/resources · https://packages.simplifier.net/de.gematik.isik-basismodul · https://packages.simplifier.net/de.gematik.epa.medication · https://simplifier.net/packages/de.gematik.epa.medication/1.3.5/~files?category=Profile · https://packages.simplifier.net/de.gematik.epa.mhd |
| Q21 | KBV MIO Patientenkurzakte: Paketliste und Profilliste 1.0.0 | https://packages.simplifier.net/kbv.mio.patientenkurzakte · https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/~files?category=Profile |
| Q22 | OPS 9-501: Kodesuche des Bundesportals (ohne OPS-Jahr); BfArM, OPS Version 2026 und OPS Version 2027, Block 9-50...9-51 | https://gesund.bund.de/ops-code-suche/9-501 · https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2026/block-9-50...9-51.htm · https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-9-50...9-51.htm |
| Q23 | Lungenkrebsfrüherkennung: G-BA-Beschluss vom 2025-06-18 zur Änderung der KFE-RL (BAnz AT 04.09.2025 B3; §§ 44 und 46), G-BA-Themenseite, KBV-Themenseite (GKV-Leistung seit 2026-04-01), GOP-Übersicht einer Kassenärztlichen Vereinigung (GOP 01871 und 01872 mit „Dokumentation nach § 44 KFE-RL“) | https://www.g-ba.de/beschluesse/7301/ · https://www.g-ba.de/downloads/39-261-7301/2025-06-18_KFE-RL_Einf-Lungenkrebsfrueherkennung-Niedrigdosis-CT-Raucher_BAnz.pdf · https://www.g-ba.de/themen/methodenbewertung/erwachsene/krebsfrueherkennung/lungenkrebs-screening/ · https://www.kbv.de/praxis/patientenversorgung/praevention/lungenkrebs-screening · https://www.kvb.de/fileadmin/kvb/Mitglieder/Abrechnung/KVB-Uebersicht-EBM-Leistungen-Frueherkennung-Lungenkrebs.pdf |
| Q24 | HL7-Terminologieserver tx.fhir.org (FHIR R4): `CodeSystem/$subsumes` für SNOMED CT, `ValueSet/$expand` mit Textfilter für SNOMED CT und LOINC | https://tx.fhir.org/r4 |
| Q25 | FHIR R4 (4.0.1): DocumentReference. Bei der Aufbereitung als Beleg für Y-33 ergänzt; die Recherche führt diese Seite nicht in Q18. Geprüft ist nur, dass die Seite erreichbar ist. | https://hl7.org/fhir/R4/documentreference.html |

## 15. Prüfweg

**Recherche und Entwurf** (KI-Sub-Agent, 2026-11-28): Bestand gelesen, Standards in den genannten Versionen geöffnet, Bausteine geschrieben.

**Gegenprüfung** (zweiter KI-Sub-Agent, 2026-11-28): Alle gelisteten Aussagen und die weiteren externen Angaben wurden neu an den Quellen gelesen: Paketregistratur (JSON), Release-Tags der GitHub-Repos (FSH und StructureDefinitions), oBDS-XSD 3.1.0 als Datei, oBDS-Feldseiten, mCODE STU4 und FHIR R4 (StructureDefinitions als JSON), FDPG-Ontologie v5.2.2. Die Repo-Zahlen wurden mit einem eigenen Skript nachgezählt. Die 35 YAML-Einträge der 24 Bausteine wurden gegen `schemas/data-element.schema.json` validiert (0 Fehler). Widerlegt wurde keine Aussage. Geändert wurde Folgendes:

| Nr. | Stelle | Änderung | Grund |
| --- | --- | --- | --- |
| 1 | Kurzfassung | „10 Elemente bleiben unverändert“ ersetzt: Für 3 davon gibt es einen Textvorschlag. | Abschnitt 7 Nr. 3 und 4 schlägt für `abdominalUltrasoundFollowUp`, `chestXRayFollowUp` und `followUpHistoryFinding` Textänderungen vor (hier T-01, T-06, T-17). |
| 2 | Kurzfassung | „Kein vorhandenes Nachsorge-Mapping ist inhaltlich falsch“ abgeschwächt zu „Die Prüfung fand kein …“. | Die Aussage ist ein Prüfergebnis, kein Beweis. Nachgelesen wurden die Profile aus Abschnitt 7 Nr. 7, nicht jeder der 49 Einträge. |
| 3 | Bausteine zum MII-Prozedur-Profil, Abschnitt 8, E2 | Hinweis ergänzt: Bei OPS-Kodierung verlangt das Profil eine SNOMED-kodierte `Procedure.category` (Invariante `proc-mii-1`). | Fehlte im Entwurf. Quelle: `input/fsh/invariants/proc-mii-1.fsh` und `MII_PR_Prozedur_Procedure.fsh` im Tag v2026.0.1 (Q2). |
| 4 | Abschnitt 5 (Einleitung) | Einfügeort von `standard_mappings:` berichtigt: direkt nach `value_set`. | `distressThermometerScore` hat `constraints_de`, `tobaccoCessationCounselling` hat `instruction_de` zwischen `value_set` und `care_process`. |
| 5 | Abschnitte 4 und 6, Y-30, Q23 | `screeningProgramEnrolment`: „nicht auffindbar“ ersetzt durch die Regelung in § 44 und § 46 KFE-RL. | Der G-BA-Beschluss vom 2025-06-18 (BAnz AT 04.09.2025 B3) regelt die Dokumentation: Patientenakte und Quartalsberichte mit Summenzahlen. Das Ergebnis „kein Standardziel“ bleibt. |
| 6 | Abschnitte 4 und 12, Q22 | OPS 9-501: „OPS-Jahr nicht angegeben“ ersetzt durch „in OPS 2026 und OPS 2027 enthalten“. | BfArM-Seiten der OPS-Versionen 2026 und 2027 gelesen. |
| 7 | Abschnitte 3 und 12, Y-34a, Q24 | SNOMED-Hierarchie: offene Frage beantwortet (tx.fhir.org, `$subsumes`). | Alle neun Prozedur-Codes sind Nachfahren von 71388002. Die Prüfung am MII-Terminologieserver bleibt offen. |
| 8 | Abschnitte 4 und 12, Q24 | Distress-Thermometer: Gegenprobe per Textsuche in LOINC 2.83 und SNOMED CT International 20260701 ergänzt (0 Treffer). | Vorher nur aus `value_set.notes` übernommen. |
| 9 | Abschnitt 3, Q7 | Release-Datum MII Onkologie 2026.0.3 ergänzt (2026-03-29). | Im Entwurf als „nicht ablesbar“ geführt. |
| 10 | Abschnitt 3, Q15 | oBDS-XSD 3.1.0: Zeilenangaben der Datei ergänzt; Hinweis auf die Umleitung der Adresse. | Die Gegenprüfung hat die Datei direkt gelesen. |
| 11 | Y-23a | Zusatz: Die XSD-Annotation zu `Grad_maximal2_oder_unbekannt` nennt akute Nebenwirkungen bis zum 90. Tag nach Bestrahlungsbeginn. | Stützt die Aussage, dass Spätfolgen so nicht meldbar sind (XSD 3.1.0, Zeile 984). |
| 12 | Abschnitt 5 (ISiK), Q20 | Beleg ergänzt: `ISiKProzedur` und `ISiKKontaktGesundheitseinrichtung` im Quellstand `v.6.0.0` des gematik-Repos. | Die Simplifier-Profilliste zeigte beim Abruf ohne Browser nur einen Teil der Profile. |
| 13 | Abschnitt 9 | Ergänzt: Kriterium „Prozedurenkategorie“; Datei `StrahlentherapieQueryingMetaData.json` ohne Eintrag im Resolver-Mapping; Resolver-Mapping des Moduls Molgen; 31 Elemente mit Treffer. | Eigene Durchsicht des Tags v5.2.2. Die Zahlen 36 von 72 und 8 von 34 sind bestätigt. |
| 14 | Abschnitte 11 und 13 | Folgepflichten nach AGENTS.md Regeln 3 bis 5 ergänzt (Audit und Versionsregel, Zähler, Glossar); Variante „ein Eintrag je Ressource“ bei E9; neue Entscheidung E12. | Der Entwurf nannte nur Regel 1 und Regel 3. In Y-28b, Y-29 und Y-34b nennt `path` Elemente aus mehr als einer Ressource. |

Nicht bestätigen konnte die Gegenprüfung: die Slice-Angaben im KBV-MIO-Profil (`cancerDiagnosis`), die Anzeige eines Kriteriums „Strahlentherapie“ im FDPG-Portal und die Abfragbarkeit der beiden Molgen-Profile. Diese Punkte sind im Text als „nicht bestätigt“ gekennzeichnet.

**Aufbereitung für das Repo** (KI-Sub-Agent, 2026-11-28). Externe Quellen wurden dabei nicht neu gelesen. Neu ist:

- Jede Änderung hat eine eigene ID, eine Gruppe und genau einen Wert für die Sicherheit (Abschnitt 2).
- Die Textvorschläge aus Abschnitt 7 Nr. 3 und 4 sind als eigene Änderungen ausgearbeitet (T-01, T-06, T-07, T-09, T-17, T-21). Die zwölf Versionsangaben außerhalb der Nachsorge und die drei Zusatzhinweise sind einzeln geführt (M-04 bis M-15, Z-09, Z-11, Z-12). Der Wortlaut der Zusatzhinweise ist je Element genauer gefasst (Abschnitt 8).
- Per Skript geprüft, ohne Schreibzugriff auf das Repo: Jede Datei existiert. Jeder genannte Eintrag steht an der genannten Position und hat denselben Standard und, wo heute schon eine steht, dieselbe Canonical-URL. Jeder neue oder geänderte Eintrag ist gültig nach der Definition von `standard_mappings` im Schema. Kein neuer Eintrag doppelt einen vorhandenen. Eine Simulation im Arbeitsspeicher mit allen 56 Änderungen ergibt für alle 112 Elemente keine Schemafehler.
- Bei vier ersetzten Einträgen wird `resource` von einer Sammelangabe auf eine Ressource verkürzt (Y-28b, Y-29, Y-30, T-17). Das ist gewollt (Abschnitt 7 Nr. 3).
- Nachgezählt am Arbeitsstand: 112 Elemente, 153 Mapping-Einträge, 81 Elemente mit Mapping, 72 MII-Einträge, 15 davon ohne Version, 28 Einträge ohne `profile_or_url`. Die 22 Zeilenangaben in den Abschnitten 7 und 8 stimmen im Stand `fda8c99` und im Arbeitsstand überein. Die Zeile 213 in `docs/howto-add-element.md` gilt für `fda8c99`; im Arbeitsstand ist es Zeile 215.
- Quelle Q25 ergänzt. Die Überschneidung mit dem Teilpaket Surveillance ist vermerkt (Abschnitt 13).
- Kein Vorschlag der Recherche wurde bei der Aufbereitung gestrichen.
