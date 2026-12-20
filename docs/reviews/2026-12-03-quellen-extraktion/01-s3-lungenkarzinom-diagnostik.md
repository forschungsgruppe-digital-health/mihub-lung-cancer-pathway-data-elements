# S3-Leitlinie Lungenkarzinom 5.1: Datenelement-Kandidaten aus Prävention, Früherkennung, Diagnostik, Pathologie, Staging und Qualitätsindikatoren

> **Momentaufnahme 2026-12-03 (datiert, unveränderlich).**
>
> **Auftrag der Maintainer:in (2026-12-03):** „Extrahiere aus folgenden Dokumenten die für die Lungenkrebsversorgung relevanten Datenelemente und überführe sie in den Katalog – recherchiere ggf. nach aktuellen Leitlinien und Informationsquellen, die zur Lungenkrebsversorgung hinzugezogen werden: S3-Leitlinie Lungenkrebs; S3-Leitlinie Palliativversorgung; Onkopedia kleinzelliges / nicht-kleinzelliges Lungenkarzinom; Lungenkrebsfrüherkennungsverordnung (und ähnliche Quellen); Krebsregister oder Krebsnetzwerke (Tumordokumentation); ggf. europäische oder internationale Quellen.“ Dieser Schritt findet und dokumentiert nur Kandidaten. Teilauftrag dieses Dokuments: aus der S3-Leitlinie Lungenkarzinom die Kapitel 3.7 (Risikofaktoren), 4 (Prävention), 5 (Früherkennung), 6 (Diagnostik, Staging, Pathologie, funktionelle Operabilität), 18 (Qualitätsindikatoren, mit den dort zitierten Empfehlungen 17.1 und 17.2) und die Anlagen 19.1 und 19.2 (Pathologie-Templates).
>
> **Quelle und Version:** S3-Leitlinie Prävention, Diagnostik, Therapie und Nachsorge des Lungenkarzinoms, Leitlinienprogramm Onkologie (AWMF, DKG, DKH), AWMF-Registernummer 020-007OL, **Langversion 5.1, Juli 2026** (PDF vom 17.07.2026, 691 Seiten). Die Seite des Leitlinienprogramms führt sie am 2026-12-03 als aktuelle Fassung; eine neuere Version oder Konsultationsfassung ist dort nicht angekündigt. Der Katalog zitiert dieselbe Version („5.1 (Juli 2026, AWMF 020-007OL)“), es gibt keine Abweichung. Die Detailseite des AWMF-Registers ließ sich nicht maschinell lesen.
>
> **Lesart:** Die Langversion wurde von der Website des Herausgebers geladen, in Text umgewandelt und in den genannten Kapiteln gelesen. Sie liegt nicht im Repo. Seitenangaben sind die gedruckten Seitenzahlen der Langversion 5.1. Alle Zitate aus der Leitlinie wurden maschinell gegen die Textfassung der angegebenen Seite geprüft.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Kandidaten, nicht fachlich geprüft, keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1). Im Repo wurden nur dieses Dokument und die gleichnamige JSON-Datei angelegt.
>
> **Gegenprüfung (2026-12-03):** Ein zweiter KI-Lauf hat Version, Zitate, Empfehlungsnummern, Grade, Standardziele und den Bezug zum Katalog unabhängig nachgeprüft und beide Dateien korrigiert. Was sich geändert hat, steht am Ende unter „Änderungen der Gegenprüfung“.

## Kurzfassung

- **Version:** Aktuell ist die Langversion 5.1 (Juli 2026). Der Katalog zitiert dieselbe Version; nichts ist nachzuziehen.
- **Gelesen:** 97 Empfehlungen und Statements der Kapitel 3 bis 6, die Empfehlungen 17.1 und 17.2, alle 15 Qualitätsindikatoren (Tab. 45; QI 4 ist gestrichen) und die beiden Pathologie-Templates (Tab. 46, 47).
- **Ergebnis:** 99 Kandidaten mit zusammen 171 geprüften Leitlinien-Zitaten und 2 Gesetzeszitaten (nach der Gegenprüfung; vorher 100 Kandidaten).
- **Bezug zum Katalog:** 43 neu; 28 ergänzen ein vorhandenes Element (22 Bestandselemente, 6 Screening-Entwürfe); 28 sind vorhanden (12 Bestandselemente, 16 Screening-Entwürfe).
- **Priorität:** A 61, B 30, C 8. Von den neuen Kandidaten haben 26 Priorität A.
- **Abschnitte:** diagnostik-staging 45, pathologie-molekular 22, frueherkennung 11, register-uebergreifend 5, tumorboard-therapieentscheidung 5, strahlentherapie 4, systemtherapie 4, supportiv 2, operation 1.
- **Sensibel:** 10 Kandidaten (Familien- und Arbeitsanamnese, Berufskrankheit, Tabakabhängigkeit, molekulare Tumordaten).
- **Größte Lücke:** Der Katalog hat kaum Elemente für die Zeit von der Erstdiagnostik bis zur Therapieentscheidung; vorhanden sind dafür nur zusammenfassende Elemente der Hausarzt-Phase (`cancerDiagnosis`, `tnmStage`, `tumorHistology`, `tumorBoardDecision`, `cancerTreatmentHistory`). Neu mit Priorität A sind vor allem: Arbeits- und Familienanamnese, Verdachtsanzeige einer Berufskrankheit, invasives Lymphknoten-Staging, Pleurapunktion, Fernmetastasen-Lokalisation, IIIA(N2)-Untergruppe, R-Klassifikation, Lymphknotenzahlen, Grading, Angaben zum Resektat, PD-L1 (TPS, IC-Score), molekularpathologische Untersuchung und ihr Ergebnis.
- **Qualitätsindikatoren:** 20 Kandidaten tragen eine Fundstelle in Tab. 45. Zur Berechnung der 15 QI braucht es je Fall: Erstdiagnose, Histologie, Stadium mit IIIA-Untergruppe, ECOG, Tumorkonferenz (Datum, Empfehlung), Staging-PET/CT, Molekularbefund, PD-L1, Resektion mit R-Status und Lymphknotendissektion, Systemtherapie (Regime, Beginn, Stellung), Strahlentherapie (Art, simultan/sequenziell, PCI) und das Ansprechen nach Radiochemotherapie.
- **Früherkennung:** Kapitel 5 ist durch die 53 Screening-Entwürfe abgedeckt; hier stehen nur Verweise. Kapitel 6.4 (Rundherd als Zufallsbefund) braucht dieselben Elemente außerhalb des Screenings.
- **TNM:** Die Leitlinie arbeitet mit der 9. Auflage (gültig ab Januar 2025), auch für das SCLC. Das Bestandselement `tnmStage` bündelt alles in einem Wert; für Tumorboard, QI und Register werden T, N, M, Zusätze und Auflage einzeln gebraucht.
- **Kapitel 6.7** (funktionelle Operabilität) ist „ausgesetzt 2026“. Die 11 Kandidaten mit Fundstellen daraus haben höchstens Priorität B.
- **Was dieser Teil der Quelle nicht hergibt:** Codes, Datentypen und Fristen für die Dokumentation; evidenzbasierte Vorgaben zu Wartezeiten (Kap. 6.1.1 verneint sie ausdrücklich); Therapie, Supportivtherapie, Rehabilitation, Nachsorge und Palliativversorgung (andere Teilaufträge). Strukturmerkmale (Ringversuche, Qualifikation der Befunder) und Kennzahlen je Einrichtung sind keine Kandidaten.
- **Auffälligkeiten in der Quelle:** QI 1 verlangt weniger Marker als Empf. 6.61; QI 6 nennt widersprüchliche Empfehlungsnummern; QI 14 enthält einen defekten Verweis; QI 10 und 13 nennen keine Referenz-Empfehlung; die IIIA(N2)-Untergruppen passen nicht zur 9. TNM-Auflage (Details bei den Kandidaten und unter „Offene Punkte“).

## Lesehilfe

- **Priorität:** A = starke Empfehlung („soll“), Zähler oder Nenner eines Qualitätsindikators, oder die Quelle verlangt die Angabe ausdrücklich (z. B. „ist zu dokumentieren“, „soll angegeben werden“, Pathologie-Template, gesetzliche Pflicht). B = Empfehlung „sollte“ oder Angabe aus dem Hintergrundtext ohne ausdrückliche Forderung. C = „kann“ oder nur erwähnt. Empfehlungen aus dem ausgesetzten Kapitel 6.7 sind höchstens B. Bei „vorhanden“ sagt die Priorität, wie verbindlich die Fundstelle ist.
- **Bezug zum Katalog:** „vorhanden“ = ein Bestandselement oder ein Screening-Entwurf (Branch `feat/screening-episode-preparation`, nicht gemergt) deckt den Inhalt ab; die Fundstelle wäre dort nur nachzutragen. Das gilt auch, wenn das Bestandselement in einer anderen Phase liegt (siehe Offene Punkte). „ergaenzt“ = das genannte Element müsste erweitert werden, meist weil es an eine andere Phase gebunden ist. „neu“ = kein passendes Element. Der Katalog hat keine Phase für Diagnostik, Pathologie und Tumorboard; die Zuordnung zu einer Phase ist offen.
- **Grad und Evidenzlevel** stehen in der Schreibweise der Fundstelle: in Empfehlungskästen Grad A/B/0 mit Evidenzlevel als Ziffer, „EK“ für Expertenkonsens, „ST“ für Statement; in der QI-Tabelle „EG A, LoE 1b“. „keine (Hintergrundtext)“ heißt: Die Aussage steht im Fließtext oder in einer Tabelle ohne Empfehlungsgrad.
- **Standardziele:** Die oBDS-Feldnummern stammen aus der Feldliste des Basisdatensatzes 2021 auf basisdatensatz.de (Abruf 2026-12-03). Die Gegenprüfung hat jede genannte Nummer dort wiedergefunden und geprüft, dass das XML-Schema 3.1.0 (Stand 14.10.2026) die zugehörigen Elemente führt; Feldnummern stehen im Schema selbst nicht. Alle genannten MII-Profile und -Extensions stehen im Release-Tag v2026.0.3 des Moduls Onkologie (in der Paket-Registry als „latest“ geführt; daneben gibt es einen Ballot 2027.0.0). Alle genannten mCODE-Profile stehen in der Artefaktliste der Version 4.0.0 (STU4, aktuelle Fassung). Ob ein Profil fachlich passt, ist nicht geprüft. Codes (SNOMED CT, LOINC, ICD-O) schlägt dieses Dokument nicht vor.
- **Sensibel** = über das allgemeine Schutzniveau von Gesundheitsdaten hinaus heikel: genetische Tumordaten, Angaben über Dritte (Verwandte, Arbeitgeber), Sucht, Sozialversicherungsverfahren.
- **Zitate** sind wörtlich; Auslassungen sind mit … markiert, Silbentrennungen am Zeilenende sind aufgelöst. Tippfehler der Quelle bleiben stehen.
- **Namen, Datentypen und Wertelisten** sind Vorschläge. Wo die Quelle keine Werte nennt, steht das dabei.

## Übersicht aller Kandidaten

| Nr | Name | Bezeichnung | Abschnitt | Priorität | Bezug zum Katalog | Fundstelle | Grad |
|--:|---|---|---|:-:|---|---|---|
| 1 | `occupationalHistory` | Arbeitsanamnese (chronologisch-tabellarisch) | diagnostik-staging | A | neu | Kap. 3.7, Empf. 3.1, S. 42 | EK |
| 2 | `occupationalCarcinogenExposure` | Berufliche Exposition gegenüber Lungenkarzinogenen | diagnostik-staging | B | neu | Kap. 3.7.16, Tab. 10, S. 52 | keine (Hintergrundtext) |
| 3 | `occupationalDiseaseSuspicionReport` | Verdachtsanzeige einer Berufskrankheit | register-uebergreifend | A | neu | Kap. 4.3, Hintergrund, S. 69 | keine (Hintergrundtext; gesetzliche Pflicht) |
| 4 | `familyHistoryOfCancer` | Familienanamnese maligner Erkrankungen | diagnostik-staging | A | neu | Kap. 3.7, Empf. 3.1, S. 42 | EK |
| 5 | `smokingStatus` | Rauchstatus | register-uebergreifend | A | vorhanden `smokingStatus` | Kap. 4.2, Empf. 4.2, S. 61 | A / 1 |
| 6 | `packYears` | Packungsjahre (Raucheranamnese in der Diagnostik) | diagnostik-staging | B | ergaenzt `packYearsCalculated` (Screening-Entwurf) | Kap. 6.2, Hintergrund, S. 112 | keine (Hintergrundtext) |
| 7 | `tobaccoCessationCounselling` | Raucherentwöhnungsangebot | supportiv | A | vorhanden `tobaccoCessationCounselling` | Kap. 4.2, Empf. 4.3, S. 62 | A / 1 |
| 8 | `tobaccoDependenceSeverity` | Schweregrad der Tabakabhängigkeit (Fagerström-Test) | supportiv | C | ergaenzt `standardizedAssessmentScore` | Kap. 4.2.1, Hintergrund, S. 64 | keine (Hintergrundtext) |
| 9 | `eligibilityCheckResult` | Ergebnis der Zulässigkeitsprüfung (Alter, Raucheranamnese, Karenz) | frueherkennung | A | vorhanden `eligibilityCheckResult` (Screening-Entwurf) | Kap. 5.1.3, Statement 5.2, S. 75 | ST / 1 |
| 10 | `medicalSuitabilityProfile` | Medizinisches Eignungsprofil | frueherkennung | A | vorhanden `medicalSuitabilityProfile` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.4, S. 76 | EK |
| 11 | `eligibilityProfileReviewDueDate` | Fälligkeit der erneuten Prüfung des Eignungsprofils | frueherkennung | B | vorhanden `eligibilityProfileReviewDueDate` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.6, S. 77 | EK |
| 12 | `tobaccoCessationOfferScreening` | Angebot einer Tabakentwöhnung im Screening (Opt-out) | frueherkennung | A | vorhanden `tobaccoCessationOfferScreening` (Screening-Entwurf) | Kap. 4.2.2, Empf. 4.5, S. 65 | A / 1 |
| 13 | `screeningReadingEvent` | Befundungsvorgang der Niedrigdosis-CT (Erst-/Zweitbefund, ohne/mit CAD) | frueherkennung | A | vorhanden `screeningReadingEvent` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.8, S. 78 | EK |
| 14 | `lungRadsCategory` | Lung-RADS-Kategorie (V-Lung-RADS 2022) | frueherkennung | A | vorhanden `lungRadsCategory` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.9, S. 78 | EK |
| 15 | `clarificationReferral` | Überweisung zur Abklärung an eine spezialisierte Einrichtung | frueherkennung | A | vorhanden `clarificationReferral` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.11, S. 79 | EK |
| 16 | `screeningCaseConference` | Interdisziplinäre Fallkonferenz zum abklärungsbedürftigen Screening-Befund | frueherkennung | A | vorhanden `screeningCaseConference` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.12, S. 79 | EK |
| 17 | `screeningDataUseConsent` | Einwilligung in zentrale Speicherung, Registerabgleich und Forschung | frueherkennung | B | vorhanden `screeningDataUseConsent` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.13, S. 80 | EK |
| 18 | `workupOutcome` | Ergebnis der Abklärung eines abklärungsbedürftigen Befunds | frueherkennung | B | vorhanden `workupOutcome` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.13, S. 80 | EK |
| 19 | `ldctExamination` | Niedrigdosis-CT zur Früherkennung (mit Datum für Fristen) | frueherkennung | B | vorhanden `ldctExamination` (Screening-Entwurf) | Kap. 5.1.3, Empf. 5.13, S. 80 | EK |
| 20 | `presentingSymptom` | Symptome bei Erstdiagnose (Initialsymptome) | diagnostik-staging | B | ergaenzt `reasonForEncounter` | Kap. 6.1.1, Tab. 18, S. 110 | keine (Hintergrundtext) |
| 21 | `initialClinicalEvaluation` | Klinische Erstevaluation (Anamnese und körperliche Untersuchung) | diagnostik-staging | A | ergaenzt `physicalExaminationFinding` | Kap. 6.2, Empf. 6.1, S. 112 | EK |
| 22 | `paraneoplasticSyndrome` | Paraneoplastisches Syndrom | diagnostik-staging | B | neu | Kap. 6.2, Empf. 6.2, S. 112 | EK |
| 23 | `ecogPerformanceStatus` | ECOG Performance Status (bei Erstdiagnose) | register-uebergreifend | A | vorhanden `ecogPerformanceStatus` | Kap. 6.2, Hintergrund und Tab. 19, S. 113 | keine (Hintergrundtext) |
| 24 | `karnofskyPerformanceStatus` | Karnofsky-Index | register-uebergreifend | C | vorhanden `functionalStatus` | Kap. 6.2, Tab. 19, S. 114 | keine (Hintergrundtext) |
| 25 | `baselineLaboratoryPanel` | Basislabor bei Erstdiagnostik | diagnostik-staging | B | ergaenzt `laboratoryPanelSurveillance` | Kap. 6.2, Hintergrund, S. 113 | keine (Hintergrundtext) |
| 26 | `comorbidity` | Komorbiditäten (bei Diagnostik und Therapieplanung) | diagnostik-staging | B | vorhanden `comorbidity` | Kap. 6.2, Hintergrund, S. 112 | keine (Hintergrundtext) |
| 27 | `weightLossAtDiagnosis` | Gewichtsverlust vor Therapiebeginn | diagnostik-staging | C | ergaenzt `weightChangePercent` | Kap. 6.7.6.1, S. 188 | keine (Hintergrundtext) |
| 28 | `chestXRayAtDiagnosis` | Röntgen Thorax in zwei Ebenen (Erstdiagnostik) | diagnostik-staging | C | ergaenzt `chestXRayFollowUp` | Kap. 6.3.1, Empf. 6.3, S. 117 | 0 / 2 |
| 29 | `stagingCtThoraxAbdomen` | Staging-CT von Thorax und Abdomen mit Kontrastmittel | diagnostik-staging | A | ergaenzt `ctThoraxScan` | Kap. 6.3.1, Empf. 6.4, S. 117 | EK |
| 30 | `stagingBrainImaging` | MRT des Hirnschädels im Staging | diagnostik-staging | A | ergaenzt `brainMriHighRisk` | Kap. 6.3.2.1, Empf. 6.5, S. 121 | A / 2 |
| 31 | `stagingPetCt` | Ganzkörper-FDG-PET/CT zum Staging | diagnostik-staging | A | ergaenzt `petCtFollowUp` | Kap. 6.3.2.1, Empf. 6.6, S. 122 | A / 2 |
| 32 | `extrathoracicStagingAlternative` | Ersatzuntersuchung auf extrathorakale Metastasen | diagnostik-staging | A | neu | Kap. 6.3.2.1, Empf. 6.6, S. 122 | A / 2 |
| 33 | `chestMriLocalExtent` | MRT des Thorax zur lokalen Tumorausbreitung (Pancoast-Tumor) | diagnostik-staging | B | neu | Kap. 6.3.2.1, Empf. 6.10, S. 125 | EK |
| 34 | `somatostatinReceptorImaging` | Somatostatin-Rezeptor-Diagnostik bei neuroendokrinem Tumor | diagnostik-staging | C | neu | Kap. 6.3.2.1, Empf. 6.11, S. 125 | EK |
| 35 | `mediastinalLymphNodeImagingFinding` | Bildgebender Befund mediastinaler Lymphknoten | diagnostik-staging | A | neu | Kap. 6.3.2.3, Hintergrund, S. 126 | keine (Hintergrundtext) |
| 36 | `diagnosticReferenceLevelExceedance` | Begründung bei Überschreitung der diagnostischen Referenzwerte | diagnostik-staging | A | neu | Kap. 6.3.1, Hintergrund, S. 121 | keine (Hintergrundtext; gesetzliche Pflicht laut Quelle) |
| 37 | `justifyingIndication` | Rechtfertigende Indikation (§ 83 StrlSchG) | diagnostik-staging | B | vorhanden `justifyingIndication` (Screening-Entwurf) | Kap. 6.3.1, Hintergrund, S. 117 | keine (Hintergrundtext; gesetzliche Pflicht laut Quelle) |
| 38 | `diagnosticBronchoscopy` | Bronchoskopie zur Diagnosesicherung | diagnostik-staging | A | ergaenzt `bronchoscopyFollowUp` | Kap. 6.3.3.1, Empf. 6.14, S. 128 | EK |
| 39 | `tissueSamplingProcedure` | Verfahren der Gewebe- oder Zellgewinnung | diagnostik-staging | A | ergaenzt `invasiveWorkupProcedure` (Screening-Entwurf) | Kap. 6.3.3.1, Empf. 6.16, S. 128 | B / 2 |
| 40 | `mediastinalNodalStagingProcedure` | Pathologische Abklärung der mediastinalen Lymphknoten (invasives Staging) | diagnostik-staging | A | neu | Kap. 6.3.3.1, Empf. 6.18, S. 129 | A / 2 |
| 41 | `diagnosisConfirmationMethod` | Art der Diagnosesicherung (histologisch, zytologisch) | diagnostik-staging | B | neu | Kap. 6.3.3.2, Empf. 6.20, S. 130 | 0 / 2 |
| 42 | `pleuralEffusionWorkup` | Pleurapunktion mit Zytologie (Thorakozentese) | diagnostik-staging | A | neu | Kap. 6.3.3.4, Empf. 6.25, S. 133 | EK |
| 43 | `diagnosticProcedureComplication` | Komplikation der invasiven Diagnostik | diagnostik-staging | C | ergaenzt `invasiveWorkupProcedure` (Screening-Entwurf) | Kap. 6.3.3.1, Hintergrund, S. 130 | keine (Hintergrundtext) |
| 44 | `pulmonaryNoduleFinding` | Lungenrundherd (Einzelbefund), auch als Zufallsbefund | diagnostik-staging | A | vorhanden `pulmonaryNoduleFinding` (Screening-Entwurf) | Kap. 6.4, Empf. 6.29, S. 136 | A / 2 |
| 45 | `priorImagingComparison` | Vergleich mit Voraufnahmen | diagnostik-staging | A | ergaenzt `priorScreeningImagesAvailability` (Screening-Entwurf) | Kap. 6.4, Empf. 6.28, S. 136 | A / 2 |
| 46 | `noduleMalignancyProbability` | Malignitätswahrscheinlichkeit des Lungenrundherds | diagnostik-staging | A | vorhanden `noduleMalignancyProbability` (Screening-Entwurf) | Kap. 6.4, Empf. 6.29, S. 136 | A / 2 |
| 47 | `noduleSizeMeasurement` | Rundherdgröße (Durchmesser, Volumen) | diagnostik-staging | B | vorhanden `noduleSizeMeasurement` (Screening-Entwurf) | Kap. 6.4, Empf. 6.33, S. 137 | B / 2 |
| 48 | `noduleVolumeDoublingTime` | Volumenverdopplungszeit (VDT) des Rundherds | diagnostik-staging | B | vorhanden `noduleVolumeDoublingTime` (Screening-Entwurf) | Kap. 6.4, Empf. 6.36, S. 138 | B / 2 |
| 49 | `noduleFollowUpPlan` | CT-Verlaufskontrolle eines Lungenrundherds (Intervalle, Abschluss) | diagnostik-staging | B | ergaenzt `recommendedControlInterval` (Screening-Entwurf) | Kap. 6.4, Empf. 6.34, S. 138 | B / 2 |
| 50 | `noduleWorkupDecision` | Interdisziplinäre Entscheidung zur Abklärung eines Lungenrundherds | diagnostik-staging | B | ergaenzt `recommendedManagement` (Screening-Entwurf) | Kap. 6.4, Empf. 6.37, S. 139 | EK |
| 51 | `clinicalTnmClassification` | Klinische TNM-Klassifikation (cTNM) mit Zusätzen und Auflage | diagnostik-staging | A | ergaenzt `tnmStage` | Kap. 6.5.1, Empf. 6.45, S. 148 | EK |
| 52 | `pathologicalTnmClassification` | Pathologische TNM-Klassifikation (pTNM, ypTNM) | pathologie-molekular | A | ergaenzt `tnmStage` | Kap. 6.6.6, Empf. 6.52, S. 170 | EK |
| 53 | `stageIIIAN2Subgroup` | Untergruppe des Stadiums IIIA(N2) nach Robinson | diagnostik-staging | A | neu | Kap. 6.5.1.1.2, Tab. 23, S. 155 | keine (Hintergrundtext) |
| 54 | `distantMetastasisSite` | Lokalisation der Fernmetastasen | diagnostik-staging | A | neu | Kap. 6.5.1.1.4, Erläuterung zu Tab. 25, S. 159 | keine (Hintergrundtext) |
| 55 | `oligometastaticDiseaseStatus` | Oligometastasierung (ja/nein) | diagnostik-staging | B | neu | Kap. 6.3.2.1, Empf. 6.6, S. 122 | A / 2 |
| 56 | `residualTumorClassification` | Residualtumor-Klassifikation (R) | pathologie-molekular | A | neu | Kap. 6.6.7, Hintergrund zu Empf. 6.54, S. 171 | keine (Hintergrundtext) |
| 57 | `lymphovascularPerineuralInvasion` | Lymphgefäß-, Venen- und Perineuralinvasion (L, V, Pn) | pathologie-molekular | B | neu | Kap. 6.5.1, Hintergrund zu Empf. 6.45, S. 149 | keine (Hintergrundtext) |
| 58 | `examinedAndInvolvedLymphNodes` | Anzahl untersuchter und befallener Lymphknoten | pathologie-molekular | A | neu | Kap. 6.6.3, Hintergrund zu Empf. 6.48/6.49, S. 165 | keine (Hintergrundtext) |
| 59 | `tumorClonalityAnalysis` | Klonalitätsanalyse bei multiplen Lungentumoren | pathologie-molekular | B | neu | Kap. 6.6.6, Empf. 6.53, S. 170 | EK |
| 60 | `structuredPathologyReport` | Pathologiebericht Lungenkarzinom (Biopsie / Resektionspräparat) | pathologie-molekular | A | ergaenzt `diagnosticReportDocument` | Kap. 19.1, Einleitung zu Tab. 46 und 47, S. 514 | keine (Anlage, Template ohne Empfehlungsgrad) |
| 61 | `tumorHistology` | Histologie (WHO-Typisierung) | pathologie-molekular | A | vorhanden `tumorHistology` | Kap. 6.6.4, Empf. 6.50, S. 165 | EK |
| 62 | `pathologySpecimen` | Untersuchungsmaterial (Art, Größe, Lokalisation) | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.46, S. 162 | EK |
| 63 | `pathologicalTumorSize` | Tumorgröße am Präparat | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.46, S. 162 | EK |
| 64 | `tumorExtentAndPleuralInvasion` | Tumorausdehnung und Infiltration (Pleura, Thoraxwand, Nachbarstrukturen) | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.46, S. 162 | EK |
| 65 | `resectionMarginDistance` | Abstand des Tumors zu den Resektionsrändern | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.46, S. 162 | EK |
| 66 | `additionalTumorFoci` | Weitere Tumorherde im Resektat | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.46, S. 162 | EK |
| 67 | `nonNeoplasticLungFinding` | Veränderungen des tumorfreien Lungengewebes | pathologie-molekular | A | neu | Kap. 6.6.2, Empf. 6.47, S. 163 | EK |
| 68 | `histologicGrade` | Histopathologisches Grading | pathologie-molekular | A | neu | Kap. 6.6.8, Empf. 6.55, S. 172 | EK |
| 69 | `tumorRegressionGrade` | Regressionsgrading nach Junker | pathologie-molekular | B | neu | Kap. 6.6.9, Empf. 6.57, S. 173 | EK |
| 70 | `proliferationIndexKi67` | Proliferationsfraktion (Ki67/MiB1) bei neuroendokrinen Lungentumoren | pathologie-molekular | A | neu | Kap. 6.6.5, Empf. 6.51, S. 169 | EK |
| 71 | `pdl1TumorProportionScore` | PD-L1-Expression: Tumour Proportion Score (TPS) | pathologie-molekular | A | neu | Kap. 6.6.10, Empf. 6.60, S. 175 | EK |
| 72 | `pdl1ImmuneCellScore` | PD-L1-Expression: Immune Cell Score (IC-Score) | pathologie-molekular | A | neu | Kap. 6.6.10, Empf. 6.62, S. 176 | EK |
| 73 | `molecularPathologyTesting` | Molekularpathologische Untersuchung (Durchführung und Umfang) | pathologie-molekular | A | neu | Kap. 6.6.10, Empf. 6.61, S. 175 | EK |
| 74 | `driverAlterationFinding` | Ergebnis der Testung auf therapierelevante molekulare Veränderungen | pathologie-molekular | A | neu | Kap. 6.6.10, Empf. 6.58, S. 174 | EK |
| 75 | `tumorCellContent` | Tumorzellanteil der untersuchten Probe | pathologie-molekular | C | neu | Kap. 6.6.10, Empf. 6.63, S. 176 | EK |
| 76 | `liquidBiopsyAtDiagnosis` | Liquid Biopsy bei unzureichendem Gewebe (Erstdiagnostik) | pathologie-molekular | A | ergaenzt `molecularRetestingCtdna` | Kap. 6.6.10, Empf. 6.64, S. 177 | EK |
| 77 | `molecularRetestingCtdna` | Molekulares Retesting bei erworbener Resistenz | systemtherapie | B | vorhanden `molecularRetestingCtdna` | Kap. 6.6.10, Empf. 6.65, S. 177 | EK |
| 78 | `preoperativeFev1Absolute` | FEV1 postbronchodilatatorisch, Absolutwert (vor Therapie) | diagnostik-staging | B | ergaenzt `fev1PercentPredicted` | Kap. 6.7.2, Empf. 6.69, S. 181 | B (ausgesetzt 2026) / im Kasten nicht angegeben |
| 79 | `dlcoPercentPredicted` | DLCO/TLCO (% vom Soll) vor Therapie | diagnostik-staging | B | vorhanden `dlcoPercentPredicted` | Kap. 6.7.2.1, S. 181 | keine (Hintergrundtext) |
| 80 | `predictedPostoperativeLungFunction` | Prädiktive postoperative Lungenfunktion (ppoFEV1, ppoTLCO) | diagnostik-staging | B | neu | Kap. 6.7.2.3, Tab. 28, S. 183 | keine (Hintergrundtext) |
| 81 | `lungPerfusionScintigraphy` | Quantitative Lungenperfusionsszintigrafie | diagnostik-staging | B | neu | Kap. 6.7.2, Empf. 6.70, S. 181 | B (ausgesetzt 2026) / im Kasten nicht angegeben |
| 82 | `bloodGasAnalysisAtRest` | Blutgasanalyse und Sauerstoffsättigung in Ruhe | diagnostik-staging | B | neu | Kap. 6.7.2, Empf. 6.70, S. 181 | B (ausgesetzt 2026) / im Kasten nicht angegeben |
| 83 | `maximalOxygenUptake` | Maximale Sauerstoffaufnahme (VO2max, Spiroergometrie) | diagnostik-staging | B | neu | Kap. 6.7.4, Empf. 6.71, S. 184 | B (ausgesetzt 2026) / im Kasten nicht angegeben |
| 84 | `preoperativeCardiacAssessment` | Präoperative kardiovaskuläre Abklärung (EKG, Echokardiografie) | diagnostik-staging | B | neu | Kap. 6.7.5, Empf. 6.72, S. 185 | A (ausgesetzt 2026) / im Kasten nicht angegeben |
| 85 | `functionalOperability` | Funktionelle Operabilität (Gesamtbeurteilung) | tumorboard-therapieentscheidung | B | neu | Kap. 6.7, Abb. 11, S. 189 | keine (Hintergrundtext) |
| 86 | `geriatricAssessment` | Geriatrisches Screening und Basis-Assessment | diagnostik-staging | C | neu | Kap. 6.7.7, S. 189 | keine (Hintergrundtext) |
| 87 | `pretherapeuticTumorBoard` | Prätherapeutische Vorstellung in der Tumorkonferenz | tumorboard-therapieentscheidung | A | ergaenzt `tumorBoardDecision` | Kap. 17, Empf. 17.1, S. 501 | EK |
| 88 | `tumorBoardTherapyRecommendation` | Therapieempfehlung der Tumorkonferenz (kodiert) | tumorboard-therapieentscheidung | A | ergaenzt `tumorBoardDecision` | Kap. 18, Tab. 45, QI 11, S. 508 | EG A (QI-Tabelle) / LoE 1b |
| 89 | `guidelineDeviationReason` | Begründung einer leitlinienabweichenden Therapieentscheidung | tumorboard-therapieentscheidung | A | ergaenzt `tumorBoardDecision` | Kap. 17, Empf. 17.2, S. 501 | EK |
| 90 | `cancerDiagnosis` | Krebsdiagnose mit Datum der Erstdiagnose | register-uebergreifend | A | vorhanden `cancerDiagnosis` | Kap. 18, Tab. 45, QI 5, S. 506 | EK (QI-Tabelle) |
| 91 | `systemicTherapyRegimen` | Systemtherapie-Regime (Erstlinie für die Qualitätsindikatoren) | systemtherapie | A | vorhanden `systemicTherapyRegimen` | Kap. 18, Tab. 45, QI 14, S. 509 | EG A (QI-Tabelle) / LoE 1b |
| 92 | `systemicTherapyStartDate` | Beginn der Systemtherapie | systemtherapie | A | ergaenzt `systemicTherapyRegimen` | Kap. 18, Tab. 45, QI 2, S. 505 | EG A (QI-Tabelle) / LoE 1a |
| 93 | `systemicTherapySetting` | Stellung der Systemtherapie zur Lokaltherapie | systemtherapie | A | neu | Kap. 18, Tab. 45, QI 6, S. 506 | EG A (QI-Tabelle) / LoE 1a (8.25, 8.27, 8.41), LoE 1b (8.42) |
| 94 | `lungResectionProcedure` | Lungenresektion (Art, OPS-Kode, Datum, Lymphknotendissektion) | operation | A | ergaenzt `cancerTreatmentHistory` | Kap. 18, Tab. 45, QI 10, S. 508 | EK (QI-Tabelle) |
| 95 | `radiotherapyCourse` | Strahlentherapie (Art, Zielgebiet, Zeitraum, Dosis) | strahlentherapie | A | ergaenzt `cancerTreatmentHistory` | Kap. 18, Tab. 45, QI 11, S. 508 | EG A (QI-Tabelle) / LoE 1b |
| 96 | `chemoradiotherapyTiming` | Radiochemotherapie: simultan oder sequenziell | strahlentherapie | A | neu | Kap. 18, Tab. 45, QI 8, S. 507 | EG A (QI-Tabelle) / LoE 1b |
| 97 | `prophylacticCranialIrradiationStatus` | Prophylaktische Schädelbestrahlung (PCI) — Status | strahlentherapie | A | vorhanden `prophylacticCranialIrradiationStatus` | Kap. 18, Tab. 45, QI 15, S. 513 | EG A (QI-Tabelle) / LoE 1a |
| 98 | `responseAfterChemoradiotherapy` | Ansprechen nach Radiochemotherapie (Remission, kein Progress) | strahlentherapie | A | ergaenzt `recistResponse` | Kap. 18, Tab. 45, QI 13, S. 509 | EG A (QI-Tabelle) / LoE 1b |
| 99 | `curativeTreatmentModality` | Kurative Therapiemodalität (multimodales Konzept) | tumorboard-therapieentscheidung | A | vorhanden `curativeTreatmentModality` | Kap. 18, Tab. 45, QI 12, S. 508 | EG A (QI-Tabelle) / LoE 1a |

## Kandidaten im Einzelnen

### 1 `occupationalHistory` — Arbeitsanamnese (chronologisch-tabellarisch)

- **Definition:** Chronologische Aufstellung der beruflichen Tätigkeiten mit Zeitraum, Tätigkeitsbezeichnung, Art der Tätigkeit und Umgang mit bestimmten Arbeitsstoffen. Sie dient dazu, ein beruflich verursachtes Lungenkarzinom zu erkennen.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** text (strukturierbar als Liste von Tätigkeitsabschnitten)
- **Werte / Einheit:** Spalten nach Tab. 9: Jahr–Jahr; Tätigkeitsbezeichnung; Art der Tätigkeit; Umgang mit bestimmten Arbeitsstoffen; Bemerkungen/Besonderheiten
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 3.7, Empf. 3.1 (EK, Starker Konsens, modifiziert 2026), S. 42. Grad: EK; Evidenzlevel: n/a. „Bei jedem Patienten mit Lungenkarzinom sollen anamnestisch die Risikofaktoren (Rauchen, berufliche Noxen und Familienanamnese bezüglich maligner Erkrankungen) erfragt werden. Die Erhebung einer umfassenden Arbeitsanamnese ist erforderlich.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 3.7, Hintergrund und Tab. 9, S. 42. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Die Anamnese sollte chronologisch-tabellarisch erfolgen und kann sich an folgendem Muster orientieren“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Empf. 6.1 (EK, Starker Konsens, geprüft 2026), S. 112. Grad: EK; Evidenzlevel: n/a. „Bei Patienten mit vermutetem oder nachgewiesenem Lungenkarzinom soll eine sorgfältige klinische Evaluation inkl. Anamnese/Arbeitsanamnese und körperlicher Untersuchung durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Verwandt: socialSituation (primarycare) nennt nur die „berufliche Situation“. Sensibel, weil Arbeitgeber genannt werden und die Angaben Grundlage eines Berufskrankheiten-Verfahrens sein können.

### 2 `occupationalCarcinogenExposure` — Berufliche Exposition gegenüber Lungenkarzinogenen

- **Definition:** Angabe, ob und gegenüber welchem krebserzeugenden Arbeitsstoff die Person beruflich exponiert war, möglichst mit der zugehörigen Berufskrankheiten-Nummer.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Noxen mit BK-Nummer nach Tab. 10 (S. 52–59), z. B. „Silikotisches Narbenkarzinom“ (4101), kristallines Siliziumdioxid (4112), ionisierende Strahlung (2402), Arsen (1108), Chrom (1103), Nickel (4109); die Tabelle ist laut Quelle nicht abschließend
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 3.7.16, Tab. 10, S. 52. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Zusammenstellung derjenigen Noxen, die nach deutschem Berufskrankheitenrecht als Auslöser für Lungenkarzinome in Frage kommen, jeweils unter der entsprechenden Berufskrankheiten-Nummer subsumiert“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund, S. 112. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „sowie die berufliche Schadstoffexposition (z.B. Asbest, Arsenverbindungen, Chrom, Nickel etc.)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Könnte auch als Teil von occupationalHistory geführt werden (Spalte „Arbeitsstoffe“). Als eigenes kodiertes Element erleichtert es die Verdachtsanzeige. Die BK-Nummern für Asbest und PAK stehen in Kap. 3.7.7/3.7.8; sie wurden hier nicht einzeln geprüft.

### 3 `occupationalDiseaseSuspicionReport` — Verdachtsanzeige einer Berufskrankheit

- **Definition:** Angabe, ob und wann wegen des begründeten Verdachts auf ein beruflich verursachtes Lungenkarzinom eine Verdachtsanzeige erstattet wurde, mit BK-Nummer und Empfänger.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** dateTime (mit BK-Nummer und Empfänger)
- **Werte / Einheit:** Status: erstattet / nicht erforderlich / offen; Empfänger: Träger der gesetzlichen Unfallversicherung oder Staatlicher Gewerbearzt / Landesgewerbearzt
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.3, Hintergrund, S. 69. Grad: keine (Hintergrundtext; gesetzliche Pflicht); Evidenzlevel: n/a. „Bei begründetem Verdacht auf eine Berufskrankheit sind Ärzte und Ärztinnen verpflichtet, eine Verdachtsanzeige über eine Berufskrankheit an den Träger der Gesetzlichen Unfallversicherung (Berufsgenossenschaft, Unfallkasse) oder an den Staatlichen Gewerbearzt / Landesgewerbearzt zu übermitteln.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - SGB VII, § 202, geltende Fassung laut gesetze-im-internet.de am 2026-12-03: § 202 Anzeigepflicht von Ärzten bei Berufskrankheiten, § 202 Satz 1. Grad: Gesetz; Evidenzlevel: n/a. „Haben Ärzte oder Zahnärzte den begründeten Verdacht, daß bei Versicherten eine Berufskrankheit besteht, haben sie dies dem Unfallversicherungsträger oder der für den medizinischen Arbeitsschutz zuständigen Stelle … unverzüglich anzuzeigen.“ — <https://www.gesetze-im-internet.de/sgb_7/__202.html>, Abruf 2026-12-03
- **Hinweise:** Die Pflicht steht im Hintergrundtext der Leitlinie, nicht in einer Empfehlung. Die Gegenprüfung hat § 202 SGB VII im Wortlaut gelesen; das Zitat ist wörtlich. Das Gesetz nennt als Empfänger den Unfallversicherungsträger oder die für den medizinischen Arbeitsschutz zuständige Stelle.

### 4 `familyHistoryOfCancer` — Familienanamnese maligner Erkrankungen

- **Definition:** Angabe, ob bei Verwandten bösartige Erkrankungen bekannt sind, insbesondere ein Lungenkarzinom bei Verwandten ersten Grades, mit Verwandtschaftsgrad und Tumorart.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** ja / nein / unbekannt; Verwandtschaftsgrad; Tumorart; Anzahl betroffener Verwandter ersten Grades
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 3.7, Empf. 3.1 (EK, Starker Konsens, modifiziert 2026), S. 42. Grad: EK; Evidenzlevel: n/a. „Bei jedem Patienten mit Lungenkarzinom sollen anamnestisch die Risikofaktoren (Rauchen, berufliche Noxen und Familienanamnese bezüglich maligner Erkrankungen) erfragt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 3.7.17, S. 60. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Eine positive Familienanamnese für das Lungenkarzinom ist ein Risikofaktor für das Auftreten eines Lungenkarzinoms.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Sensibel, weil Angaben über Dritte (Verwandte) erfasst werden. Im Screening-Dossier wurde die Familienanamnese für Inkrement 1 zurückgestellt.

### 5 `smokingStatus` — Rauchstatus

- **Definition:** Konsum von Tabak- und E-Zigaretten sowie verwandter Produkte, regelmäßig erfragt und dokumentiert.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `smokingStatus`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.2, Empf. 4.2 (A, Starker Konsens, modifiziert 2026), S. 61. Grad: A; Evidenzlevel: 1. „Bei Patienten mit Lungenkarzinom soll der Konsum von Tabak- und E-Zigaretten sowie verwandter Produkte regelmäßig erfragt und dokumentiert werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement liegt in der Phase followup. Die Empfehlung gilt ab der Diagnose in allen Abschnitten. Für die Früherkennung gibt es den Screening-Entwurf smokingStatusScreening.

### 6 `packYears` — Packungsjahre (Raucheranamnese in der Diagnostik)

- **Definition:** Kumulativer Zigarettenkonsum in Packungsjahren. 20 Zigaretten pro Tag über ein Jahr entsprechen einem Packungsjahr.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Einheit: Packungsjahre
- **Bezug zum Katalog:** ergaenzt `packYearsCalculated` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund, S. 112. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Zu erfragen sind außerdem die Rauchgewohnheiten (Bestimmung der sog. Packungsjahre; Konsum von 20 Zigaretten pro Tag für 1 Jahr entspricht 1 Packungsjahr“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Der Screening-Entwurf packYearsCalculated rechnet jahrweise nach § 1 Abs. 2 LuKrFrühErkV mit Unterbrechungsregel und nur für Zigaretten. Kap. 6.2 nennt nur die einfache Formel. Gegenprüfung: deshalb „ergaenzt“ statt „vorhanden“. Zu klären: ein Element mit zwei Rechenwegen oder zwei Elemente. Im Bestand nennt smokingStatus Packungsjahre nur im Mapping als Komponente eines Ballot-Profils, nicht als eigenes Element.

### 7 `tobaccoCessationCounselling` — Raucherentwöhnungsangebot

- **Definition:** Strukturierte Beratung rauchender Patient:innen, Vermittlung an ein professionelles Entwöhnungsangebot und Angebot einer medikamentösen Therapie.
- **Abschnitt:** supportiv · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `tobaccoCessationCounselling`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.2, Empf. 4.3 (A, Starker Konsens, modifiziert 2026), S. 62. Grad: A; Evidenzlevel: 1. „Rauchende Patienten mit Lungenkarzinom sollen strukturiert (z.B. nach ABC-Schema) beraten und an ein professionelles Angebot zur Tabakentwöhnung vermittelt werden (z.B. Tabakentwöhnungskurse, Telefonberatung oder DiGA).“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.2, Empf. 4.4 (A, Starker Konsens, modifiziert 2026), S. 62. Grad: A; Evidenzlevel: 1. „Allen rauchenden Patienten mit Lungenkarzinom soll eine pharmakologische Therapie (z.B. eine Nikotinersatztherapie oder Vareniclin) angeboten werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement (followup) deckt Beratung, Vermittlung und Pharmakotherapie bereits ab. Die Empfehlungen gelten ab der Diagnose, nicht erst in der Nachsorge.

### 8 `tobaccoDependenceSeverity` — Schweregrad der Tabakabhängigkeit (Fagerström-Test)

- **Definition:** Punktwert des Fagerström-Tests. Ab 6 Punkten liegt laut Leitlinie eine schwere Tabakabhängigkeit vor; das ist eine Voraussetzung für die Erstattung der Entwöhnungsmedikamente.
- **Abschnitt:** supportiv · **Priorität:** C · **Sensibel:** ja
- **Datentyp:** integer
- **Werte / Einheit:** Punktwert; Schwelle ≥ 6 Punkte (der Wertebereich des Tests steht nicht in der Quelle)
- **Bezug zum Katalog:** ergaenzt `standardizedAssessmentScore`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.2.1, Hintergrund, S. 64. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Ferner müssen die Abhängigkeitskriterien nach ICD-10 erfüllt sein und eine schwere Tabakabhängigkeit (mindestens 6 Punkte im Fagerström-Test) oder ein fortgesetzter Konsum trotz Tabak-assoziierter chronischer Lungen- oder Herzerkrankung vorliegen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Nur als Erstattungsvoraussetzung genannt, keine Empfehlung. Das Bestandselement standardizedAssessmentScore (primarycare) erfasst Score-Ergebnisse mit Angabe des Instruments; der Fagerström-Wert wäre dort ein weiteres Instrument. Gegenprüfung: deshalb „ergaenzt“ statt „neu“. tobaccoCessationCounselling nennt die Schwelle von 6 Punkten bereits als Text. Im Screening-Dossier wurde der gleichartige Kandidat nicotineDependenceScore verworfen.

### 9 `eligibilityCheckResult` — Ergebnis der Zulässigkeitsprüfung (Alter, Raucheranamnese, Karenz)

- **Definition:** Ergebnis der Prüfung, ob die Person die Kriterien für die Früherkennung mit Niedrigdosis-CT erfüllt: Alter, Dauer und Menge des Zigarettenkonsums, Zeit seit dem Rauchstopp.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Kriterien laut Statement 5.2: Alter 50 bis höchstens 75 Jahre; ≥ 15 Zigaretten/Tag für mindestens 25 Jahre oder ≥ 10 Zigaretten/Tag für mindestens 30 Jahre; Karenz < 10 Jahre
- **Bezug zum Katalog:** vorhanden `eligibilityCheckResult` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Statement 5.2 (ST, Starker Konsens, geprüft 2026), S. 75. Grad: ST; Evidenzlevel: 1. „ein Alter zwischen 50 und höchstens 75 Jahren … einer Raucheranamnese von ≥ 15 Zigaretten/Tag für mindestens 25 Jahre oder ≥ 10 Zigaretten pro Tag für mindestens 30 Jahre“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die Fußnote zu 5.2 verweist auf die gesetzlichen Zulässigkeitsvoraussetzungen der LuKrFrühErkV (25 Jahre und 15 Packungsjahre). Zugehörige Entwürfe: cigarettesPerDayInPeriod, creditableSmokingDurationYears, packYearsCalculated, smokingInterruptionPeriod.

### 10 `medicalSuitabilityProfile` — Medizinisches Eignungsprofil

- **Definition:** Ärztliche Einschätzung, ob die Person für eine kurativ gemeinte Lungenkrebsbehandlung geeignet ist, erhoben aus Anamnese und bekannten Vorerkrankungen.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** geeignet / nicht geeignet; Hinweis bei Alter ≥ 70 Jahre oder hoher Komorbiditätslast
- **Bezug zum Katalog:** vorhanden `medicalSuitabilityProfile` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.4 (EK, Starker Konsens, geprüft 2026), S. 76. Grad: EK; Evidenzlevel: n/a. „Die Erfassung des Lungenkrebs-Risikos und des medizinischen Eignungsprofils bei potenziellen Teilnehmern einer Niedrigdosis-CT-Lungenkrebs-Früherkennungsmaßnahme sollte niederschwellig (z. B. auch telemedizinisch) auf der Basis der Anamnese und schon bekannter Vorerkrankungen erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.5 (EK, Starker Konsens, geprüft 2026), S. 76. Grad: EK; Evidenzlevel: n/a. „sollten die qualifizierten Ärzte bei der Eignungsprüfung Personen mit einem höheren Lebensalter (Alter ≥70 Jahre) und/oder einer hohen Komorbiditätslast auf das erhöhte Risiko durch Überdiagnosen und Übertherapien hinweisen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die Erfassung ist laut Empf. 5.4 nach § 2 und § 6 Abs. 3 LuKrFrühErkV gesetzlich verbindlich.

### 11 `eligibilityProfileReviewDueDate` — Fälligkeit der erneuten Prüfung des Eignungsprofils

- **Definition:** Termin, zu dem das medizinische Eignungsprofil nach der ersten Niedrigdosis-CT erneut zu prüfen ist.
- **Abschnitt:** frueherkennung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** date
- **Werte / Einheit:** bis 70 Jahre alle 5 Jahre; 70 bis 75 Jahre mindestens alle 3 Jahre; vorgezogen bei neuer hoher Komorbiditätslast
- **Bezug zum Katalog:** vorhanden `eligibilityProfileReviewDueDate` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.6 (EK, Starker Konsens, geprüft 2026), S. 77. Grad: EK; Evidenzlevel: n/a. „bis zu einem Alter von 70 Jahren alle 5 Jahre sowie im Alter von 70 bis 75 Jahren mindestens alle 3 Jahre eine erneute Überprüfung des medizinischen Eignungsprofils“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 12 `tobaccoCessationOfferScreening` — Angebot einer Tabakentwöhnung im Screening (Opt-out)

- **Definition:** Angabe, dass rauchenden Screening-Teilnehmenden eine Tabakentwöhnung mit Beratung und medikamentöser Unterstützung angeboten wurde, und wie sie reagiert haben.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** angeboten: ja/nein; Reaktion: angenommen / abgelehnt (Opt-out) / später
- **Bezug zum Katalog:** vorhanden `tobaccoCessationOfferScreening` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 4.2.2, Empf. 4.5 (A, Starker Konsens, neu 2026), S. 65. Grad: A; Evidenzlevel: 1. „Rauchenden, die sich einem Lungenkarzinom-Screening unterziehen, soll eine Tabakentwöhnung mit Beratung (z.B. ABC-Ansatz) und pharmakologischer Unterstützung angeboten werden (opt out Ansatz).“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.7 (A, Starker Konsens, geprüft 2026), S. 77. Grad: A; Evidenzlevel: 1. „Rauchenden Patientinnen und Patienten, die sich einem Screening auf Lungenkarzinom unterziehen, soll eine Tabakentwöhnung mit psychosozialer und medikamentöser Unterstützung angeboten werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 13 `screeningReadingEvent` — Befundungsvorgang der Niedrigdosis-CT (Erst-/Zweitbefund, ohne/mit CAD)

- **Definition:** Je Befundungsschritt: Rolle (Erst- oder Zweitbefunder), Befundung ohne und anschließend mit Software zur computerassistierten Detektion, Zeitpunkt und Software.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Reference
- **Werte / Einheit:** Rolle: Erstbefunder / Zweitbefunder; Modus: ohne CAD / mit CAD
- **Bezug zum Katalog:** vorhanden `screeningReadingEvent` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.8 (EK, Starker Konsens, geprüft 2026), S. 78. Grad: EK; Evidenzlevel: n/a. „soll die LDCT-Befundung durch einen Erstbefunder sowie bei kontroll- und abklärungsbedürftigen Befunden zusätzlich und unabhängig vom Erstbefunder durch einen Zweitbefunder erfolgen, jeweils zunächst ohne und anschließend unter Nutzung einer Software zur computerassistierten Detektion“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Zugehörige Entwürfe: secondReadingRequest, cadAnalysisReport, readerAssessmentCategory.

### 14 `lungRadsCategory` — Lung-RADS-Kategorie (V-Lung-RADS 2022)

- **Definition:** Einstufung des Niedrigdosis-CT-Befunds nach der modifizierten Lung-RADS-Klassifikation 2022 mit Volumenverdopplungszeit.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Lung-RADS 0, 1, 2, 3, 4A, 4A (PET), 4B, 4X; daraus: unvollständig / negativ / kontrollbedürftig / abklärungsbedürftig
- **Bezug zum Katalog:** vorhanden `lungRadsCategory` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.9 (EK, Starker Konsens, geprüft 2026), S. 78. Grad: EK; Evidenzlevel: n/a. „soll in Deutschland einheitlich die modifizierte Lung-RADS Klassifikation von 2022 mit integrierter Volumenverdopplungszeit (V-Lung-RADS 2022) verwendet werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die Folgerungen aus der Kategorie (Kontrolle nach 12, 6 oder 3 Monaten, Abklärung) liegen in den Entwürfen recommendedManagement, recommendedControlInterval und screeningResultCategory.

### 15 `clarificationReferral` — Überweisung zur Abklärung an eine spezialisierte Einrichtung

- **Definition:** Einleitung der Abklärung eines abklärungsbedürftigen Screening-Befunds in einer auf Lungenkrebs spezialisierten Einrichtung.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Reference
- **Werte / Einheit:** Datum; Zieleinrichtung
- **Bezug zum Katalog:** vorhanden `clarificationReferral` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.11 (EK, Starker Konsens, geprüft 2026), S. 79. Grad: EK; Evidenzlevel: n/a. „soll zeitnah in einer auf die Untersuchung und Behandlung von Lungenkrebs spezialisierten Einrichtung“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 16 `screeningCaseConference` — Interdisziplinäre Fallkonferenz zum abklärungsbedürftigen Screening-Befund

- **Definition:** Datum und Ergebnis der Fallvorstellung im thorax-onkologischen Tumorboard: weitere Bildgebung und Verfahren der Diagnosesicherung.
- **Abschnitt:** frueherkennung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** string
- **Werte / Einheit:** Datum; Entscheidung: weitere Bildgebung (z. B. FDG-PET/CT) / Bronchoskopie mit transbronchialer Biopsie / CT-gesteuerte transthorakale Biopsie / minimal-invasive Resektion
- **Bezug zum Katalog:** vorhanden `screeningCaseConference` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.12 (EK, Starker Konsens, geprüft 2026), S. 79. Grad: EK; Evidenzlevel: n/a. „in einem Thorax-Onkologischen Tumorboard einer auf die Untersuchung und Behandlung von Lungenkrebs spezialisierten Einrichtung entschieden werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.9 (EK, Starker Konsens, geprüft 2026), S. 78. Grad: EK; Evidenzlevel: n/a. „mit initialer Fallvorstellung in einer interdisziplinären Fallkonferenz“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 17 `screeningDataUseConsent` — Einwilligung in zentrale Speicherung, Registerabgleich und Forschung

- **Definition:** Einwilligung der Teilnehmenden in die zentrale Speicherung der Screening- und Behandlungsdaten, in Abgleiche mit Melde- und Krebsregistern und in die Nutzung für Forschung.
- **Abschnitt:** frueherkennung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** string
- **Werte / Einheit:** je Zweck: erteilt / nicht erteilt / widerrufen
- **Bezug zum Katalog:** vorhanden `screeningDataUseConsent` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.13 (EK, Starker Konsens, geprüft 2026), S. 80. Grad: EK; Evidenzlevel: n/a. „Hierzu sollte eine Einwilligung der Teilnehmer für … eine zentrale Speicherung der im Rahmen des Lungenkrebs-Screenings und nachfolgender Behandlungen erhobenen Daten, … Abgleiche mit Einwohnermeldeämtern und Krebsregistern“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 18 `workupOutcome` — Ergebnis der Abklärung eines abklärungsbedürftigen Befunds

- **Definition:** Endgültiges Ergebnis der Abklärung: maligner oder benigner Befund, bei Malignom Stadium und histologischer Subtyp.
- **Abschnitt:** frueherkennung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** maligne / benigne; UICC-Stadium I–IV; Subtyp: Adenokarzinom, Plattenepithelkarzinom, andere NSCLC, SCLC, andere Malignome
- **Bezug zum Katalog:** vorhanden `workupOutcome` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.13 (EK, Starker Konsens, geprüft 2026), S. 80. Grad: EK; Evidenzlevel: n/a. „Anteil der Patienten mit einem malignen Befund an allen endoskopisch oder CT-gesteuert bioptierten Patienten“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die Leitlinie nennt die Erfassung „wünschenswert“ und meint Kennzahlen je Screening-Einheit; das Element liefert die Einzelwerte dafür. Verwandt: invasiveWorkupProcedure.

### 19 `ldctExamination` — Niedrigdosis-CT zur Früherkennung (mit Datum für Fristen)

- **Definition:** Durchgeführte Niedrigdosis-CT mit Datum. Zusammen mit dem Datum des endgültigen Befunds und der Fallkonferenz ergibt sich daraus die Dauer der Abläufe.
- **Abschnitt:** frueherkennung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** string
- **Werte / Einheit:** Datum der Niedrigdosis-CT; Datum des endgültigen Befunds; Datum der interdisziplinären Fallkonferenz
- **Bezug zum Katalog:** vorhanden `ldctExamination` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 5.1.3, Empf. 5.13 (EK, Starker Konsens, geprüft 2026), S. 80. Grad: EK; Evidenzlevel: n/a. „Zeitintervall von Datum der Niedrigdosis-CT bis Datum des endgültigen Niedrigdosis-CT-Befundes aller Teilnehmer in der Screeningeinheit pro Kalenderjahr“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die zwei Zeitintervalle sind laut Leitlinie „wünschenswert“. Die nötigen Daten stehen in ldctExamination, screeningResultCategory bzw. structuredScreeningReport und screeningCaseConference.

### 20 `presentingSymptom` — Symptome bei Erstdiagnose (Initialsymptome)

- **Definition:** Bei der Erstvorstellung vorhandene Symptome und klinische Zeichen oder die Angabe „asymptomatisch“.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Tab. 18: Husten, Gewichtsverlust, Luftnot, Brustschmerzen, Hämoptyse, Knochenschmerzen, Fingerendteilveränderungen (Clubbing), Fieber, Schwächegefühl; zusätzlich: asymptomatisch
- **Bezug zum Katalog:** ergaenzt `reasonForEncounter`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.1.1, Tab. 18, S. 110. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Folgende Symptome und klinische Zeichen treten initial beim Lungenkarzinom auf“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** reasonForEncounter (primarycare) erfasst den Beratungsanlass in der Hausarztpraxis nach der Erkrankung. Hier geht es um die Symptome vor der Diagnose. Verwandt: Screening-Entwurf symptomAndLungCancerCareStatus.

### 21 `initialClinicalEvaluation` — Klinische Erstevaluation (Anamnese und körperliche Untersuchung)

- **Definition:** Durchführung und Befund der klinischen Evaluation bei vermutetem oder nachgewiesenem Lungenkarzinom: Anamnese einschließlich Arbeitsanamnese und körperliche Untersuchung mit Schwerpunkt Thoraxorgane und Lymphknotenstationen.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime (mit Befund als CodeableConcept)
- **Werte / Einheit:** Befunde z. B. Lymphknotenstatus, obere Einflussstauung, Horner-Syndrom; oder unauffällig
- **Bezug zum Katalog:** ergaenzt `physicalExaminationFinding`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Empf. 6.1 (EK, Starker Konsens, geprüft 2026), S. 112. Grad: EK; Evidenzlevel: n/a. „Bei Patienten mit vermutetem oder nachgewiesenem Lungenkarzinom soll eine sorgfältige klinische Evaluation inkl. Anamnese/Arbeitsanamnese und körperlicher Untersuchung durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund, S. 113. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Die physikalische Untersuchung beinhaltet neben einer allgemeinen internistischen Untersuchung schwerpunktmäßig die Beurteilung der thorakalen Organe und die verschiedenen Lymphknotenstationen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** physicalExaminationFinding und followUpHistoryFinding sind an den Nachsorgetermin gebunden, historyTakingPrimaryCare an die Hausarztpraxis. Zu entscheiden: bestehende Elemente phasenübergreifend öffnen oder ein Element für die Erstdiagnostik anlegen.

### 22 `paraneoplasticSyndrome` — Paraneoplastisches Syndrom

- **Definition:** Vorliegen und Art eines paraneoplastischen Syndroms, zum Beispiel SIADH, Cushing-Syndrom, Hyperkalzämie oder Lambert-Eaton-Syndrom.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Gruppen nach Tab. 20: endokrin, hämatologisch, neurologisch, dermatologisch, skelettal, renal, metabolisch, kollagenose-vaskulitisch
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Empf. 6.2 (EK, Starker Konsens, geprüft 2026), S. 112. Grad: EK; Evidenzlevel: n/a. „Ein Patient mit Lungenkarzinom und einem paraneoplastischen Syndrom soll aufgrund der Symptome nicht von einem potenziell kurativem Therapieansatz ausgeschlossen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund und Tab. 20, S. 115. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Bei ca. 10 % der Patienten mit Lungenkarzinom treten entsprechende Veränderungen auf“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Empfehlung verlangt keine Dokumentation; sie setzt aber voraus, dass das Syndrom erkannt und in der Therapieentscheidung berücksichtigt wird.

### 23 `ecogPerformanceStatus` — ECOG Performance Status (bei Erstdiagnose)

- **Definition:** Allgemeinzustand nach ECOG/WHO (0–4) zum Zeitpunkt der Erstdiagnose bzw. vor Therapiebeginn.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** integer
- **Werte / Einheit:** 0–4 (Tab. 19)
- **Bezug zum Katalog:** vorhanden `ecogPerformanceStatus`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 12.1 Allgemeiner Leistungszustand; MII KDS Onkologie 2026.0.3: mii-pr-onko-allgemeiner-leistungszustand-ecog; mCODE 4.0.0: mcode-ecog-performance-status
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund und Tab. 19, S. 113. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Der Allgemeinzustand eines Patienten und seine Leistungsfähigkeit kann anhand des Karnofsky-Index und des ECOG/WHO Performance Status quantifiziert werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 2 (Nenner), S. 505. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Alle Patienten mit Erstdiagnose eines NSCLC Stadium IV, typischer aktivierender EGFR-Mutation (del 19, L858R) und ECOG 0-2“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Der ECOG-Wert steht im Nenner von QI 2, 6, 7, 12 und 14. Die QI brauchen den Wert bei Erstdiagnose. Das Bestandselement liegt in followup (dazu ecogPerformanceStatusSurveillance); der Zeitpunkt „Erstdiagnose“ ist dort nicht vorgesehen.

### 24 `karnofskyPerformanceStatus` — Karnofsky-Index

- **Definition:** Allgemeinzustand nach Karnofsky in Prozent.
- **Abschnitt:** register-uebergreifend · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** integer
- **Werte / Einheit:** 10 %–100 % in Zehnerschritten (Tab. 19)
- **Bezug zum Katalog:** vorhanden `functionalStatus`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 12.1 Allgemeiner Leistungszustand; MII KDS Onkologie 2026.0.3: mii-pr-onko-allgemeiner-leistungszustand-karnofsky; mCODE 4.0.0: mcode-karnofsky-performance-status
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Tab. 19, S. 114. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Allgemeinzustand und Leistungsfähigkeit eines Patienten“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** functionalStatus (palliative) nennt den Karnofsky-Index bereits mit Verweis auf Tab. 19. Die Leitlinie stellt ihn als Alternative zum ECOG dar.

### 25 `baselineLaboratoryPanel` — Basislabor bei Erstdiagnostik

- **Definition:** Laboruntersuchungen der Basisdiagnostik: Blutbild mit Differenzialblutbild, Elektrolyte, Leber- und Nierenparameter, Gerinnungswerte.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Panel/Parameter; Einzelwerte mit Einheit je Parameter
- **Bezug zum Katalog:** ergaenzt `laboratoryPanelSurveillance`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund, S. 113. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Die Basislaboruntersuchungen umfassen das Blutbild inkl. Differenzialblutbild, die Elektrolyte, die Leber- und Nierenparameter und die Gerinnungswerte.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Verwandt auch laboratoryTestFollowUp. Die routinemäßige Bestimmung von Tumormarkern (CEA, NSE, CYFRA 21-1) empfiehlt die Leitlinie nicht (S. 113).

### 26 `comorbidity` — Komorbiditäten (bei Diagnostik und Therapieplanung)

- **Definition:** Begleiterkrankungen, die bei der Diagnostik und der Therapieentscheidung zu berücksichtigen sind.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement (ICD-10-GM)
- **Bezug zum Katalog:** vorhanden `comorbidity`
- **Standardziele (geprüft):** mCODE 4.0.0: mcode-comorbidities
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.2, Hintergrund, S. 112. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Neben der eigentlichen Krankheitsvorgeschichte sind Begleiterkrankungen und die Familienanamnese zu berücksichtigen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.1, Empf. 6.67 (B, Konsens, ausgesetzt 2026), S. 180. Grad: B (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „Bei Patienten im höheren Lebensalter (>70 Jahre) sollte eine besonders sorgfältige Diagnostik und klinische Bewertung von Komorbiditäten erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement liegt in primarycare. Kap. 6.7 ist ausgesetzt.

### 27 `weightLossAtDiagnosis` — Gewichtsverlust vor Therapiebeginn

- **Definition:** Ungewollter Gewichtsverlust vor der Diagnose in Prozent des Körpergewichts mit Zeitraum.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** Prozent; Zeitraum in Wochen; in der Quelle als relevant genannt: mehr als 10 % in 6 bis 8 Wochen
- **Bezug zum Katalog:** ergaenzt `weightChangePercent`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.6.1 (Kapitel ausgesetzt 2026), S. 188. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Ein Gewichtsverlust von mehr als 10 % innerhalb von 6 bis 8 Wochen wird oftmals als klinisch und prognostisch relevant angegeben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** weightChangePercent (surveillance) misst gegenüber dem Therapiebeginn. Hier liegt der Bezugszeitraum vor der Diagnose.

### 28 `chestXRayAtDiagnosis` — Röntgen Thorax in zwei Ebenen (Erstdiagnostik)

- **Definition:** Datum der Röntgenuntersuchung der Thoraxorgane (posterior-anterior und seitlich) als erstes bildgebendes Verfahren.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Befund im Befundbericht
- **Bezug zum Katalog:** ergaenzt `chestXRayFollowUp`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.1, Empf. 6.3 (0, Starker Konsens, geprüft 2026), S. 117. Grad: 0; Evidenzlevel: 2. „Die Röntgenuntersuchung der Thoraxorgane (Strahlengang posterior-anterior und seitlich) kann als initiales radiologisches Verfahren eingesetzt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** chestXRayFollowUp ist an die Nachsorge gebunden.

### 29 `stagingCtThoraxAbdomen` — Staging-CT von Thorax und Abdomen mit Kontrastmittel

- **Definition:** Datum der volldiagnostischen CT von Thorax und Abdomen (Oberbauch und Becken) mit Kontrastmittel bei Verdacht auf oder Nachweis eines Lungenkarzinoms mit Therapieoption.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Untersuchungsregion; Kontrastmittel ja/nein; ggf. als Teil einer PET-CT
- **Bezug zum Katalog:** ergaenzt `ctThoraxScan`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.1, Empf. 6.4 (EK, Starker Konsens, geprüft 2026), S. 117. Grad: EK; Evidenzlevel: n/a. „Bei Patienten mit Verdacht auf ein Lungenkarzinom und absehbarer Therapieoption soll eine CT-Untersuchung der Thoraxorgane durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.5 (A, Starker Konsens, geprüft 2026), S. 121. Grad: A; Evidenzlevel: 2. „Volldiagnostisches CT des Thorax und Abdomen (Oberbauch und Becken) mit Kontrastmittel, ggfs. im Rahmen eines PET-CT“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** ctThoraxScan und ctAbdomenFollowUp sind an die Nachsorge gebunden. Der Hintergrundtext fordert eine Schichtdicke von höchstens 2 mm (S. 118).

### 30 `stagingBrainImaging` — MRT des Hirnschädels im Staging

- **Definition:** Datum der MRT des Hirnschädels im Staging; bei Kontraindikation ersatzweise CT des Hirnschädels mit Kontrastmittel.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Verfahren: MRT / CT mit Kontrastmittel
- **Bezug zum Katalog:** ergaenzt `brainMriHighRisk`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.5 (A, Starker Konsens, geprüft 2026), S. 121. Grad: A; Evidenzlevel: 2. „MRT des Hirnschädels, bei Kontraindikation gegen MRT ersatzweise CT des Hirnschädels mit Kontrastmittel“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Bestehend: brainMriHighRisk (Nachsorge), brainMriUnderTherapy (Surveillance), Befund in brainMriFinding. Die Untersuchung im Erststaging fehlt.

### 31 `stagingPetCt` — Ganzkörper-FDG-PET/CT zum Staging

- **Definition:** Angabe, ob und wann zum Staging eine Ganzkörper-FDG-PET/CT durchgeführt wurde; bei Nichtdurchführung der Grund.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** durchgeführt ja/nein; Datum; Grund bei Nichtdurchführung (z. B. diabetische Stoffwechsellage)
- **Bezug zum Katalog:** ergaenzt `petCtFollowUp`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.6 (A, Starker Konsens, geprüft 2026), S. 122. Grad: A; Evidenzlevel: 2. „Bei vermutetem oder nachgewiesenem nicht-kleinzelligen Lungenkarzinom und bestehender Therapieoption im klinischen Stadium IB–IIIB und im oligometastasierten Stadium IV soll zum Staging eine Ganzkörper-FDG-PET/CT erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 9 (neu 2022; Zähler), S. 507. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 2a. „Patienten des Nenners mit Ganzkörper-FDG-PET/CT zum Staging“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.8 (B, Starker Konsens, geprüft 2026), S. 124. Grad: B; Evidenzlevel: 2. „Bei nachgewiesenem kleinzelligem Lungenkarzinom sollte eine FDG-PET/CT zur Bestimmung des Tumorstadiums einschließlich der Detektion von Fernmetastasen eingesetzt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** petCtFollowUp ist an die Nachsorge gebunden. QI 9 zählt die PET/CT im klinischen Stadium IB–IIIB. Der Evidenzlevel steht im Empfehlungskasten als „2“, in der QI-Tabelle als „LoE 2a“. Weitere Empfehlungen: 6.7 (Stadium IA, kann), 6.9 (SCLC M1, kann).

### 32 `extrathoracicStagingAlternative` — Ersatzuntersuchung auf extrathorakale Metastasen

- **Definition:** Untersuchung auf extrathorakale Metastasen, wenn eine FDG-PET nicht möglich ist: Ganzkörper-MRT oder Knochenszintigrafie mit CT oder Sonografie des Abdomens.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Ganzkörper-MRT / Knochenszintigrafie + CT Abdomen / Knochenszintigrafie + Sonografie Abdomen; Datum
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.6 (A, Starker Konsens, geprüft 2026), S. 122. Grad: A; Evidenzlevel: 2. „ist eine Untersuchung auf extrathorakale Metastasen entweder mittels Ganzkörper-MRT oder Knochenszintigrafie plus CT Abdomen oder Knochenszintigrafie plus Sonografie Abdomen indiziert“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Verwandt: abdominalUltrasoundFollowUp und ctAbdomenFollowUp (Nachsorge). Gegenprüfung: Priorität A statt B, weil der Satz im Kasten einer Empfehlung mit Grad A steht („ist … indiziert“).

### 33 `chestMriLocalExtent` — MRT des Thorax zur lokalen Tumorausbreitung (Pancoast-Tumor)

- **Definition:** Datum und Durchführung einer MRT zur Beurteilung der lokalen Tumorausbreitung bei Sulcus-superior-Tumor mit kurativer Behandlungsabsicht.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Befund im Befundbericht
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.10 (EK, Starker Konsens, geprüft 2026), S. 125. Grad: EK; Evidenzlevel: n/a. „Bei einem Sulcus-superior-Tumor (Pancoast-Tumor) und kurativer Behandlungsintention sollte die MRT zur Beurteilung der lokalen Tumorausbreitung eingesetzt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03

### 34 `somatostatinReceptorImaging` — Somatostatin-Rezeptor-Diagnostik bei neuroendokrinem Tumor

- **Definition:** Datum und Durchführung einer nuklearmedizinischen Somatostatin-Rezeptor-Diagnostik bei gut differenziertem neuroendokrinem Tumor der Lunge.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Befund im Befundbericht
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.11 (EK, Starker Konsens, geprüft 2026), S. 125. Grad: EK; Evidenzlevel: n/a. „Bei einem nachgewiesenen gut differenzierten, neuroendokrinen Tumor der Lunge kann zur Klärung der Behandlungsoptionen eine nuklearmedizinische Somatostatin-Rezeptor-Diagnostik erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Seltene Konstellation.

### 35 `mediastinalLymphNodeImagingFinding` — Bildgebender Befund mediastinaler Lymphknoten

- **Definition:** Je auffälligem Lymphknoten: Station, Durchmesser in der kurzen Achse und Anreicherung in der PET. Der Befund löst die pathologische Abklärung aus.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Lymphknotenstation (Tab. 24); kurze Achse in mm (Schwelle > 10 mm); PET: malignitätssuspekte Anreicherung ja/nein
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.3, Hintergrund, S. 126. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Nichtsdestotrotz sind vergrößerte Lymphknoten in den Befundberichten zu erwähnen und ihre Lokalisation gemäß UICC“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.17 (EK, Starker Konsens, geprüft 2026), S. 129. Grad: EK; Evidenzlevel: n/a. „soll bei mediastinalen Lymphknotenvergrößerung in der CT (kurze Achse >10 mm) oder malignitätssuspekter Traceranreicherung in mediastinalen Lymphknoten in der PET eine pathologische Evaluation des mediastinalen Lymphknotenstatus erfolgen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Priorität A, weil der Hintergrundtext die Angabe im Befundbericht ausdrücklich verlangt. Die Stationsbezeichnung folgt der IASLC-Lymphknotenkarte (Tab. 24, Abb. 9).

### 36 `diagnosticReferenceLevelExceedance` — Begründung bei Überschreitung der diagnostischen Referenzwerte

- **Definition:** Dokumentierter Grund, wenn bei einer Röntgen- oder CT-Untersuchung der diagnostische Referenzwert des Bundesamts für Strahlenschutz überschritten wurde.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** text
- **Werte / Einheit:** Grund als Freitext; Bezugswerte laut Quelle z. B. CT-Thorax: CTDIvol maximal 10 mGy, DLP maximal 350 mGy·cm
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.1, Hintergrund (Strahlenbelastung), S. 121. Grad: keine (Hintergrundtext; gesetzliche Pflicht laut Quelle); Evidenzlevel: n/a. „Überschreitung der DRW ist der Grund dafür zu dokumentieren (§85 Abs. 1a StrlSchG)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - StrlSchG, § 85, geltende Fassung laut gesetze-im-internet.de am 2026-12-03: § 85 Aufzeichnungs-, Aufbewahrungs- und behördliche Mitteilungspflichten von Daten und Bilddokumenten bei der Anwendung am Menschen; Verordnungsermächtigung, § 85 Abs. 1a. Grad: Gesetz; Evidenzlevel: n/a. „Der Strahlenschutzverantwortliche hat dafür zu sorgen, dass eine Überschreitung diagnostischer Referenzwerte sowie die Gründe für diese Überschreitung aufgezeichnet werden.“ — <https://www.gesetze-im-internet.de/strlschg/__85.html>, Abruf 2026-12-03
- **Hinweise:** Die Pflicht trifft den Strahlenschutzverantwortlichen und betrifft die Aufzeichnungen der Radiologie; ob sie in den Pfad-Katalog gehört, ist zu entscheiden. Die Gegenprüfung hat § 85 Abs. 1a StrlSchG im Wortlaut gelesen; die Leitlinie gibt ihn zutreffend wieder. Verwandt: Screening-Entwürfe ctdiVol und ldctAcquisitionParameters (Dosiswerte der Niedrigdosis-CT). Gegenprüfung: „neu“ statt „ergaenzt ctdiVol“, weil ein Dosiswert keine Begründung trägt.

### 37 `justifyingIndication` — Rechtfertigende Indikation (§ 83 StrlSchG)

- **Definition:** Feststellung der rechtfertigenden Indikation durch eine fachkundige Ärzt:in vor einer Untersuchung mit ionisierender Strahlung.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** string
- **Werte / Einheit:** Zeitpunkt; Person
- **Bezug zum Katalog:** vorhanden `justifyingIndication` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.1, Hintergrund, S. 117. Grad: keine (Hintergrundtext; gesetzliche Pflicht laut Quelle); Evidenzlevel: n/a. „wenn ein im Strahlenschutz entsprechend fachkundiger Arzt vor der Untersuchung die rechtfertigende Indikation für den Einsatz ionisierender Strahlung nach § 83 des Strahlenschutzgesetzes (StrlSchG) gestellt hat“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf, dort auf die Niedrigdosis-CT zugeschnitten. Die Leitlinie nennt die Pflicht für alle Untersuchungen mit ionisierender Strahlung.

### 38 `diagnosticBronchoscopy` — Bronchoskopie zur Diagnosesicherung

- **Definition:** Datum der diagnostischen Bronchoskopie mit Art der Probenentnahme. Vor der Bronchoskopie soll eine aktuelle CT des Thorax vorliegen.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; Probenentnahme: Zange, Bürste, Nadel, Katheter; Durchleuchtung oder Navigation ja/nein
- **Bezug zum Katalog:** ergaenzt `bronchoscopyFollowUp`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.14 (EK, Starker Konsens, geprüft 2026), S. 128. Grad: EK; Evidenzlevel: n/a. „Die Bronchoskopie (BRSK) stellt die wichtigste Methode zur Diagnosesicherung dar. Zur Bronchoskopie soll eine aktuelle CT-Untersuchung der Thoraxorgane vorliegen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.15 (A, Starker Konsens, geprüft 2026), S. 128. Grad: A; Evidenzlevel: 2. „Bei einem zentralen Tumor soll die BRSK mit verschiedenen Methoden der Probenentnahme als primäre Methode der Diagnosesicherung durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** bronchoscopyFollowUp ist an die Nachsorge gebunden. Abgrenzung: tissueSamplingProcedure beschreibt die Probenentnahme mit jedem Verfahren, dieser Kandidat die Untersuchung Bronchoskopie. Soll es nur ein Verfahrens-Element geben, geht dieser Kandidat darin auf.

### 39 `tissueSamplingProcedure` — Verfahren der Gewebe- oder Zellgewinnung

- **Definition:** Art, Datum und Entnahmeort der Probenentnahme zur Diagnosesicherung, auch aus Lymphknoten oder metastasenverdächtigen Herden.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Verfahren: bronchoskopische Biopsie, EBUS-TBNA, EUS-FNA, CT- oder ultraschallgesteuerte transthorakale Lungenbiopsie (TTLB), Thorakoskopie, Mediastinoskopie, VATS, chirurgische Biopsie; Entnahmeort: Primärtumor / Lymphknoten / Metastase
- **Bezug zum Katalog:** ergaenzt `invasiveWorkupProcedure` (Screening-Entwurf)
- **Standardziele (geprüft):** MII KDS Onkologie 2026.0.3: mii-pr-onko-specimen (Profilname geprüft, Passung nicht)
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.16 (B, Starker Konsens, geprüft 2026), S. 128. Grad: B; Evidenzlevel: 2. „Bei einem peripheren Lungentumor ≥ 2 cm Durchmesser sollten die TTLB oder die BRSK mit verschiedenen Methoden der Probenentnahme unter radiologischer Kontrolle, wie z.B. Röntgendurchleuchtung, durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.4, Empf. 6.23 (EK, Starker Konsens, geprüft 2026), S. 133. Grad: EK; Evidenzlevel: n/a. „Bei einem nicht pleuraständigen peripheren Lungentumor soll im Falle einer negativen bronchoskopischen Biopsie die CT-gesteuerte TTLB erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.4, Empf. 6.13 (EK, Starker Konsens, geprüft 2026), S. 127. Grad: EK; Evidenzlevel: n/a. „Im Falle eines metastasenverdächtigen Befundes in einem bildgebenden Verfahren soll dieser histologisch gesichert werden und das Staging komplettiert werden, bevor Patienten von einer potenziell kurativen Behandlung ausgeschlossen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf invasiveWorkupProcedure beschreibt dieselben Maßnahmen nach einem Screening-Befund (Datentyp string). Weitere Empfehlungen: 6.22, 6.24, 6.27. Überschneidung mit diagnosticBronchoscopy (Bronchoskopie als Untersuchung) und mediastinalNodalStagingProcedure (Lymphknoten-Staging mit Ergebnis je Station). Vor der Aufnahme ist zu entscheiden, ob ein Verfahrens-Element genügt.

### 40 `mediastinalNodalStagingProcedure` — Pathologische Abklärung der mediastinalen Lymphknoten (invasives Staging)

- **Definition:** Verfahren, untersuchte Lymphknotenstationen und Ergebnis der pathologischen Abklärung des mediastinalen Lymphknotenstatus.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Verfahren: EBUS-TBNA, EUS-FNA, Kombination, Mediastinoskopie, VATS; je Station: positiv / negativ / nicht repräsentativ
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.18 (A, Starker Konsens, geprüft 2026), S. 129. Grad: A; Evidenzlevel: 2. „Zur pathologischen Evaluation des mediastinalen Lymphknotenstatus sollen als Methoden der ersten Wahl endoskopische Untersuchungsverfahren mit Ultraschall-gesteuerter Probenentnahme“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Empf. 6.19 (EK, Konsens, geprüft 2026), S. 129. Grad: EK; Evidenzlevel: n/a. „soll eine Mediastinoskopie, eine VATS oder ein anderes geeignetes chirurgisches Verfahren durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Auslöser ist der bildgebende Befund (Empf. 6.17). Das Ergebnis geht in die klinische N-Kategorie ein (S. 150: Lymphknotenbiopsie ohne Untersuchung des Primärtumors entspricht einer klinischen Klassifikation). Die Verfahren überschneiden sich mit tissueSamplingProcedure; eigenständig ist hier das Ergebnis je Lymphknotenstation.

### 41 `diagnosisConfirmationMethod` — Art der Diagnosesicherung (histologisch, zytologisch)

- **Definition:** Angabe, auf welcher Grundlage die Tumordiagnose gesichert wurde: Histologie, Zytologie oder nur klinisch.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** histologisch / zytologisch / klinisch (ohne mikroskopische Bestätigung)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 5.7 Primärtumor Diagnosesicherung
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.2, Empf. 6.20 (0, Starker Konsens, geprüft 2026), S. 130. Grad: 0; Evidenzlevel: 2. „Die zytologische Diagnose eines nicht-kleinzelligen Lungenkarzinoms (z.B. Bronchoskopie, Nadelpunktionsverfahren) kann für das therapeutische Management“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45 (Grundregeln der TNM-Klassifikation), S. 149. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Alle Fälle sollen mikroskopisch bestätigt sein.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Empf. 6.20 endet auf S. 131: Die zytologische Diagnose wird akzeptiert, wenn die vollständige molekulare Analytik möglich ist. Empf. 6.21 (EK) verlangt bei untypischem Verlauf eines zytologisch diagnostizierten SCLC eine Biopsie.

### 42 `pleuralEffusionWorkup` — Pleurapunktion mit Zytologie (Thorakozentese)

- **Definition:** Durchführung, Datum und zytologisches Ergebnis der Pleurapunktion bei Pleuraerguss; bei negativer Zytologie Angabe, ob eine Thorakoskopie folgte.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Punktion ja/nein; Datum; Zytologie: maligne / nicht maligne; Anzahl der Punktionen; Thorakoskopie ja/nein
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.4, Empf. 6.25 (EK, Konsens, geprüft 2026), S. 133. Grad: EK; Evidenzlevel: n/a. „Bei Vorliegen eines Pleuraergusses soll eine Thorakozentese (Pleurapunktion) zur ätiologischen Abklärung durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.4, Empf. 6.26 (EK, Starker Konsens, geprüft 2026), S. 133. Grad: EK; Evidenzlevel: n/a. „Im Falle einer höchstens zweimaligen negativen zytologischen Untersuchung des Pleurapunktats sollte eine Thorakoskopie durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Ergebnis entscheidet über M1a (maligner Pleuraerguss, Tab. 25).

### 43 `diagnosticProcedureComplication` — Komplikation der invasiven Diagnostik

- **Definition:** Komplikation nach Bronchoskopie oder Punktion, zum Beispiel Pneumothorax oder Blutung.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** z. B. Pneumothorax, Hämorrhagie; keine
- **Bezug zum Katalog:** ergaenzt `invasiveWorkupProcedure` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.3.1, Hintergrund, S. 130. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Die Hauptkomplikationen, insbesondere bei peripheren Läsionen, sind Pneumothorax mit einer Häufigkeit von 1-4 % und leichte Hämorrhagien“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf invasiveWorkupProcedure führt Komplikationen bereits mit. Die Leitlinie nennt nur Häufigkeiten, keine Dokumentationspflicht.

### 44 `pulmonaryNoduleFinding` — Lungenrundherd (Einzelbefund), auch als Zufallsbefund

- **Definition:** Befund je Lungenrundherd mit Größe, Lokalisation und Radiomorphologie; außerhalb der Früherkennung als Zufallsbefund.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Reference
- **Werte / Einheit:** solide / subsolide; Größe; Lokalisation; Radiomorphologie
- **Bezug zum Katalog:** vorhanden `pulmonaryNoduleFinding` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.29 (A, Starker Konsens, geprüft 2026), S. 136. Grad: A; Evidenzlevel: 2. „Dazu sollen folgende Parameter berücksichtigt werden: Alter, Raucherstatus, bekannte Malignom-Erkrankung, sowie Größe, Lokalisation und Radiomorphologie des Rundherdes.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf, dort nur für Screening-Befunde beschrieben. Kap. 6.4 gilt für Rundherde außerhalb eines Früherkennungsprogramms; der Geltungsbereich des Entwurfs wäre zu erweitern.

### 45 `priorImagingComparison` — Vergleich mit Voraufnahmen

- **Definition:** Angabe, ob ein neu aufgetretener Lungenrundherd mit früheren Röntgen- und CT-Untersuchungen verglichen wurde, und das Ergebnis.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Voraufnahmen vorhanden ja/nein; Ergebnis: neu / unverändert / größer / kleiner
- **Bezug zum Katalog:** ergaenzt `priorScreeningImagesAvailability` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.28 (A, Starker Konsens, geprüft 2026), S. 136. Grad: A; Evidenzlevel: 2. „Bei jedem Patienten mit einem oder mehreren neu aufgetretenen, isolierten Lungenrundherd(en) soll ein Vergleich mit früher durchgeführten Röntgen- und CT-Untersuchungen durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf priorScreeningImagesAvailability erfasst nur, ob Voraufnahmen der Früherkennung vorliegen.

### 46 `noduleMalignancyProbability` — Malignitätswahrscheinlichkeit des Lungenrundherds

- **Definition:** Geschätzte Wahrscheinlichkeit in Prozent, dass der Rundherd bösartig ist, mit dem verwendeten Rechenmodell.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Prozent; Modell: z. B. Mayo-Clinic, Herder, Brock; Schwellen in der Quelle: > 10 %, ≥ 10 %, ≥ 70 %
- **Bezug zum Katalog:** vorhanden `noduleMalignancyProbability` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.29 (A, Starker Konsens, geprüft 2026), S. 136. Grad: A; Evidenzlevel: 2. „Bei jedem Patienten mit neu aufgetretenem, isoliertem Lungenrundherd < 3cm Durchmesser soll die Wahrscheinlichkeit für Malignität des Lungenherdes abgeschätzt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.30 (0, Starker Konsens, geprüft 2026), S. 136. Grad: 0; Evidenzlevel: 3. „kann auf ein validiertes Online-Wahrscheinlichkeits-Rechenmodell (z.B Mayo-Clinic, Herder, Brock) zurückgegriffen werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Schwellenwerte stehen in Empf. 6.41 (> 10 %, PET-CT anbieten), 6.42 (≥ 10 %, pathologische Klärung) und 6.43 (≥ 70 %, direkte Resektion möglich). Empf. 6.38 (A, Evidenzlevel 2, S. 139) verlangt die Abschätzung auch bei persistierendem subsolidem Rundherd.

### 47 `noduleSizeMeasurement` — Rundherdgröße (Durchmesser, Volumen)

- **Definition:** Durchmesser in Millimetern oder Volumen in Kubikmillimetern; bei subsoliden Herden auch die solide Komponente.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** mm bzw. mm³; Schwellen in der Quelle: < 5 mm (< 80 mm³), 5 bis < 8 mm (80 bis < 300 mm³), > 8 mm (≥ 250 mm³)
- **Bezug zum Katalog:** vorhanden `noduleSizeMeasurement` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.33 (B, Starker Konsens, geprüft 2026), S. 137. Grad: B; Evidenzlevel: 2. „sollten CT-Verlaufskontrollen durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf. Die Volumenschwellen der Empfehlungen 6.33 (< 300 mm³) und 6.42 (≥ 250 mm³) passen nicht nahtlos zusammen; so steht es in der Quelle.

### 48 `noduleVolumeDoublingTime` — Volumenverdopplungszeit (VDT) des Rundherds

- **Definition:** Volumenverdopplungszeit in Tagen aus mindestens zwei Messungen.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Tage; Schwellen in der Quelle: VDT < 400 Tage (pathologische Klärung), VDT > 600 Tage (Ende der Kontrollen möglich)
- **Bezug zum Katalog:** vorhanden `noduleVolumeDoublingTime` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.36 (B, Starker Konsens, geprüft 2026), S. 138. Grad: B; Evidenzlevel: 2. „Im Falle einer radiologisch dokumentierten Größenprogredienz (VDT < 400 Tage) eines isolierten Lungenrundherdes sollte eine definitive pathologische Klärung angestrebt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.35 (0, Starker Konsens, geprüft 2026), S. 138. Grad: 0; Evidenzlevel: 2. „wenn die Volumenzunahme des Rundherdes <25% in einem Jahr beträgt, oder die Volumen-Verdoppelungszeit (VDT) > 600 Tage beträgt“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf.

### 49 `noduleFollowUpPlan` — CT-Verlaufskontrolle eines Lungenrundherds (Intervalle, Abschluss)

- **Definition:** Geplante und durchgeführte CT-Kontrollen eines Rundherds mit Intervall und der Entscheidung, die Kontrollen zu beenden.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Kontrolle nach 3, 6–12 und 18–24 Monaten; subsolide Herde über 3–5 Jahre; Status: laufend / beendet / keine Kontrolle
- **Bezug zum Katalog:** ergaenzt `recommendedControlInterval` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.34 (B, Starker Konsens, geprüft 2026), S. 138. Grad: B; Evidenzlevel: 2. „sollten nach 3, 6-12 und 18-24 Monaten durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.39 (B, Starker Konsens, geprüft 2026), S. 139. Grad: B; Evidenzlevel: 3, 3. „sollten CT-Verlaufskontrollen über eine Dauer von 3-5 Jahren durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwurf recommendedControlInterval gibt das Intervall in Monaten bei kontrollbedürftigem Screening-Befund an. Empf. 6.32 nennt Fälle ohne Kontrolle, Empf. 6.35 das Ende der Kontrollen.

### 50 `noduleWorkupDecision` — Interdisziplinäre Entscheidung zur Abklärung eines Lungenrundherds

- **Definition:** Entscheidung über das Verfahren zur pathologischen Sicherung eines Rundherds oder über eine Behandlung ohne vorherige Biopsie, mit den beteiligten Fachrichtungen.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Bronchoskopie mit transbronchialer Biopsie / CT-gesteuerte transthorakale Biopsie / minimal-invasive Resektion / direkte Resektion / stereotaktische Strahlentherapie ohne Biopsie / Verlaufskontrolle
- **Bezug zum Katalog:** ergaenzt `recommendedManagement` (Screening-Entwurf)
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.37 (EK, Starker Konsens, geprüft 2026), S. 139. Grad: EK; Evidenzlevel: n/a. „sollte interdisziplinär (Pneumologie, Radiologie, Thoraxchirurgie) entschieden werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.4, Empf. 6.43 (EK, Starker Konsens, geprüft 2026), S. 141. Grad: EK; Evidenzlevel: n/a. „kann ohne vorangegangene Biopsie direkt eine chirurgische Resektion mit intraoperativer Schnellschnittdiagnostik und ggf. kurativer chirurgischer Erweiterung angeboten werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Screening-Entwürfe recommendedManagement und screeningCaseConference decken das für Screening-Befunde ab. Empf. 6.44 erlaubt bei nicht operablen Patient:innen unter Bedingungen die Strahlentherapie ohne Biopsie.

### 51 `clinicalTnmClassification` — Klinische TNM-Klassifikation (cTNM) mit Zusätzen und Auflage

- **Definition:** Prätherapeutische T-, N- und M-Kategorie nach der gültigen TNM-Klassifikation mit den Zusätzen y (nach neoadjuvanter Therapie), r (Rezidiv), a (Autopsie) und m (multiple Tumoren) sowie der verwendeten Auflage.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept (je T, N, M, Zusatz, Auflage)
- **Werte / Einheit:** T: Tx, T0, Tis, T1mi, T1a, T1b, T1c, T2a, T2b, T3, T4 (Tab. 21); N: Nx, N0, N1, N2a, N2b, N3 (Tab. 22); M: M0, M1a, M1b, M1c1, M1c2 (Tab. 25); Stadium 0 bis IVB (Tab. 26); Auflage: 9, gültig ab Januar 2025
- **Bezug zum Katalog:** ergaenzt `tnmStage`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 8.1 TNM Datum, 8.2 TNM Version, 8.3 y-Symbol, 8.4 r-Symbol, 8.5 a-Symbol, 8.6–8.8 c/p-Präfix, 8.9 T-Kategorie, 8.10 m-Symbol, 8.11 N-Kategorie, 8.12 M-Kategorie, 8.17 UICC Stadium; MII KDS Onkologie 2026.0.3: mii-pr-onko-tnm-klassifikation, mii-pr-onko-tnm-t-kategorie, mii-pr-onko-tnm-n-kategorie, mii-pr-onko-tnm-m-kategorie, mii-pr-onko-tnm-y-symbol, mii-pr-onko-tnm-r-symbol, mii-pr-onko-tnm-a-symbol, mii-pr-onko-tnm-m-symbol; mCODE 4.0.0: mcode-tnm-stage-group, mcode-tnm-primary-tumor-category, mcode-tnm-regional-nodes-category, mcode-tnm-distant-metastases-category
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Empf. 6.45 (EK, Starker Konsens, geprüft 2026), S. 148. Grad: EK; Evidenzlevel: n/a. „Die Diagnose Lungenkarzinom soll immer mit einer exakten TNM-Klassifikation begleitet werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5, Einleitung, S. 147. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Eine Stadieneinteilung soll zur prognostischen Abschätzung, zur Therapieplanung und aus Gründen der Qualitätssicherung bei allen Patienten erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45 (Grundregeln), S. 150. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „TNM-Klassifikation und Stadien müssen, einmal festgesetzt, in den medizinischen Aufzeichnungen unverändert bleiben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** tnmStage (primarycare) bündelt T, N, M, Präfixe, Stadiengruppe und Auflage in einem CodeableConcept; ein offener Punkt im Element schlägt bereits Teilelemente vor. Für Tumorboard, Qualitätsindikatoren und Register werden die Kategorien einzeln gebraucht. Die 9. Auflage gilt laut Leitlinie auch für SCLC.

### 52 `pathologicalTnmClassification` — Pathologische TNM-Klassifikation (pTNM, ypTNM)

- **Definition:** Postoperative T-, N- und M-Kategorie am Resektionspräparat nach der gültigen TNM-Klassifikation; nach neoadjuvanter Therapie mit dem Zusatz y.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept (je pT, pN, pM, Zusatz, Auflage)
- **Werte / Einheit:** wie cTNM mit Präfix p bzw. yp; pN mit Zahl befallener/untersuchter Lymphknoten, z. B. pN1 (3/26); Zusatz (mi) bei Mikrometastasen
- **Bezug zum Katalog:** ergaenzt `tnmStage`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 8.1–8.12, 8.17 (wie cTNM, mit c/p-Präfix); MII KDS Onkologie 2026.0.3: mii-pr-onko-tnm-klassifikation, mii-ex-onko-tnm-cp-praefix; mCODE 4.0.0: mcode-tnm-stage-group
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.6, Empf. 6.52 (EK, Starker Konsens, geprüft 2026), S. 170. Grad: EK; Evidenzlevel: n/a. „Das pathologisch-anatomische Staging soll nach den Definitionen der jeweils gültigen TNM-Klassifikation vorgenommen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 516. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „TNM-Klassifikation 9. Auflage“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Siehe clinicalTnmClassification. Laut S. 150 wird pTNM für die Indikation zur adjuvanten Therapie verwendet.

### 53 `stageIIIAN2Subgroup` — Untergruppe des Stadiums IIIA(N2) nach Robinson

- **Definition:** Einteilung des Stadiums IIIA mit N2-Befall danach, wann und in welchem Ausmaß die mediastinalen Lymphknotenmetastasen nachgewiesen wurden.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** III A1, III A2, III A3, III A4 (Tab. 23)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1.1.2, Tab. 23, S. 155. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Klassifikation von Untergruppen des Stadiums IIIA(N2)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 12 (neu 2022; Nenner), S. 508. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Alle Patienten mit Erstdiagnose NSCLC Stad IIIA3 ECOG 0-1“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 7 (modifiziert 2022; Nenner), S. 507. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Alle Patienten mit Erstdiagnose NSCLC Stadium IIIA4, IIIB oder IIIC und ECOG 0/1“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Untergruppe steht im Nenner von QI 6 (IIIA1/A2), QI 7 (IIIA4) und QI 12 (IIIA3). In der 9. TNM-Auflage liegt T1 N2a im Stadium IIB (Tab. 26); wie die Untergruppen dazu passen, sagt die Quelle nicht.

### 54 `distantMetastasisSite` — Lokalisation der Fernmetastasen

- **Definition:** Alle Lokalisationen der Fernmetastasen mit der Angabe, ob je Lokalisation eine oder mehrere Metastasen vorliegen.
- **Abschnitt:** diagnostik-staging · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** PUL, OSS, HEP, BRA, LYM, MAR, PLE, PER, ADR, SKI, OTH; je Lokalisation: solitär / multipel
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 11.1 Lokalisation von Fernmetastase(n), 11.2 Datum der diagnostischen Sicherung von Fernmetastasen; MII KDS Onkologie 2026.0.3: mii-pr-onko-fernmetastasen; mCODE 4.0.0: mcode-secondary-cancer-condition
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1.1.4, Erläuterung zu Tab. 25, S. 159. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „ist es wichtig, alle Lokalisationen der Fernmetastasierung zu dokumentieren und anzugeben, ob nur eine einzige Lokalisation oder multiple Lokalisationen befallen sind“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45, S. 148. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „M: beschreibt den Fernmetastasen-Status“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Nötig, um M1b, M1c1 und M1c2 zu unterscheiden. Die Kürzel stehen auf S. 148. Im Bestand bildet brainMriFinding Hirnmetastasen auf das Fernmetastasen-Profil ab; recurrenceOrSecondPrimary verweist für die Lokalisation neuer Fernmetastasen in der Nachsorge ebenfalls auf dieses Profil. Ein Element für die Lokalisation bei Erstdiagnose fehlt. Das oBDS-XML-Schema 3.1.0 führt dieselben Kürzel und zusätzlich den Wert GEN (Gegenprüfung).

### 55 `oligometastaticDiseaseStatus` — Oligometastasierung (ja/nein)

- **Definition:** Angabe, ob im Stadium IV eine Oligometastasierung vorliegt.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** boolean
- **Werte / Einheit:** ja / nein
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.2.1, Empf. 6.6 (A, Starker Konsens, geprüft 2026), S. 122. Grad: A; Evidenzlevel: 2. „im klinischen Stadium IB–IIIB und im oligometastasierten Stadium IV soll zum Staging eine Ganzkörper-FDG-PET/CT erfolgen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Kriterien der Oligometastasierung stehen in den Therapiekapiteln, die nicht zu diesem Teilauftrag gehören. Die Angabe steuert die PET/CT-Indikation (Empf. 6.6) und den Nachsorgeplan (Empf. 16.1).

### 56 `residualTumorClassification` — Residualtumor-Klassifikation (R)

- **Definition:** Angabe, ob nach der Behandlung, in der Regel nach der Operation, Resttumor vorliegt.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** R0, R0(un), R1, R1(is), R1(cy+), R2, RX
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 10.1 Beurteilung des lokalen Residualstatus nach Abschluss der Operation, 10.2 Gesamtbeurteilung des Residualstatus; MII KDS Onkologie 2026.0.3: mii-pr-onko-residualstatus
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.7, Hintergrund zu Empf. 6.54, S. 171. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Anhand der gewonnenen Resultate ist zusammenfassend die R-Klassifikation anzugeben“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.7, Empf. 6.54 (EK, Starker Konsens, geprüft 2026), S. 171. Grad: EK; Evidenzlevel: n/a. „Bei der Beurteilung von Resektionspräparaten sollen standardmäßig die Resektionsränder histologisch untersucht werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45 (R-Klassifikation), S. 152. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „ist ebenfalls eine R1-Resektion zu dokumentieren. Diese Dokumentation ist vom Operateur vorzunehmen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 10 (neu 2022; Nenner), S. 508. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „kurativer Tumorresektion (anatomische Lungenresektion [OPS-Code 5-323 – 5-328] und R0-Resektion)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** R0-Resektion steht im Nenner von QI 6 und QI 10. R2 braucht die Angabe der Operateur:in (S. 171). Die Schreibweise schwankt in der Quelle zwischen R1(cy+) und R1(cyt+). Das oBDS-XML-Schema 3.1.0 kennt R0, R1, R2, R1(is), R1(cy+), RX und U; R0(un) führt es nicht (Gegenprüfung).

### 57 `lymphovascularPerineuralInvasion` — Lymphgefäß-, Venen- und Perineuralinvasion (L, V, Pn)

- **Definition:** Zusatzangaben zur TNM-Klassifikation: Invasion von Lymphgefäßen, Venen und Perineuralscheiden.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code (je L, V, Pn)
- **Werte / Einheit:** LX, L0, L1; VX, V0, V1, V2; PnX, Pn0, Pn1
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 8.13 TNM L-Kategorie, 8.14 TNM V-Kategorie, 8.15 TNM Pn-Kategorie; MII KDS Onkologie 2026.0.3: mii-pr-onko-tnm-l-kategorie, mii-pr-onko-tnm-v-kategorie, mii-pr-onko-tnm-pn-kategorie
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45, S. 149. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Pn: perineurale Invasion (PnX, Pn0, Pn1)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.5.1, Hintergrund zu Empf. 6.45 (T-Klassifikation), S. 150. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „kann separat als Pn1 dokumentiert werden, da diese Invasion ein unabhängiger prognostischer Faktor sein kann“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Glossar des Repos führt zusätzlich LV (lymphvaskuläre Invasion) als oBDS-Feld ab XML-Schema 3.1.0; die Leitlinie nennt LV nicht.

### 58 `examinedAndInvolvedLymphNodes` — Anzahl untersuchter und befallener Lymphknoten

- **Definition:** Anzahl der entnommenen bzw. untersuchten und der befallenen Lymphknoten, getrennt nach intrapulmonal, hilär und mediastinal, mit Bezeichnung der mediastinalen Stationen.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** integer (je Gruppe: untersucht, befallen)
- **Werte / Einheit:** Anzahl; Gruppen: intrapulmonal, hilär, mediastinal; Stationen nach der IASLC-Lymphknotenkarte (Tab. 24)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 6.7 Anzahl der untersuchten Lymphknoten, 6.8 Anzahl der befallenen Lymphknoten; MII KDS Onkologie 2026.0.3: mii-pr-onko-anzahl-untersuchte-lymphknoten, mii-pr-onko-anzahl-befallene-lymphknoten
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.3, Hintergrund zu Empf. 6.48/6.49, S. 165. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Die Anzahl der befallenen und der untersuchten Lymphknoten soll – soweit möglich – angegeben werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 516. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „Angabe (getrennt nach intrapulmonal, hilär und mediastinal; Bezeichnung mediastinaler LK-Stationen nach klinischen Angaben)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die UICC empfiehlt laut S. 154 mindestens 6 entfernte Lymphknoten bzw. Stationen für pN0. Empf. 6.48 regelt die Aufarbeitung (vollständige Einbettung, mindestens 2 Schnittstufen).

### 59 `tumorClonalityAnalysis` — Klonalitätsanalyse bei multiplen Lungentumoren

- **Definition:** Ergebnis des histologischen, immunhistochemischen und molekularen Vergleichs mehrerer Lungentumoren: getrennte Primärtumoren oder Metastasen eines Tumors.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** durchgeführt ja/nein; Ergebnis: getrennte Primärtumoren / intrapulmonale Metastasierung / nicht entscheidbar
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.6, Empf. 6.53 (EK, Starker Konsens, geprüft 2026), S. 170. Grad: EK; Evidenzlevel: n/a. „Bei multiplen Lungentumoren sollte zur Klärung der Frage einer kurativen lokalen Therapie eine Analyse zur Klonalität durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Sensibel wegen der molekularen Tumordaten.

### 60 `structuredPathologyReport` — Pathologiebericht Lungenkarzinom (Biopsie / Resektionspräparat)

- **Definition:** Pathologiebefund mit den Angaben der Leitlinien-Templates: klinische Angaben, Makroskopie, Mikroskopie, Beurteilung und Ergebnisse zu molekularen Therapiezielen.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Reference
- **Werte / Einheit:** Art: Biopsie (Tab. 46) / Resektionspräparat (Tab. 47); Abschnitte: Klinische Angaben/Fragestellung, Makroskopie, Mikroskopie, Beurteilung
- **Bezug zum Katalog:** ergaenzt `diagnosticReportDocument`
- **Standardziele (geprüft):** MII KDS Onkologie 2026.0.3: mii-pr-onko-befund (Profilname geprüft, Passung nicht)
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.1, Einleitung zu Tab. 46 und 47 (Stand 03/2025), S. 514. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „Die nachfolgenden Tabellen fassen zusammen, welche Angaben in einem Pathologiebericht enthalten sein sollen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Hintergrund zu Empf. 6.46/6.47, S. 164. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Ein Template für die Pathologiebefunde von Biopsie und Resektionspräparat kann den Anlagen Kapitel 19.1 und Kapitel 19.2 entnommen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** diagnosticReportDocument (primarycare) führt den Histologiebefund als Dokument aus hausärztlicher Sicht. Die Templates verweisen für die Ausprägungen auf den Basisdatensatz der Krebsregister. Die Einzelangaben stehen als eigene Kandidaten in dieser Liste.

### 61 `tumorHistology` — Histologie (WHO-Typisierung)

- **Definition:** Histologischer Tumortyp nach der gültigen WHO-Klassifikation, an Resektat, Biopsie oder zytologischem Präparat bestimmt.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement (ICD-O-3-Morphologie); Tab. 27 nennt die Tumortypen der WHO-Klassifikation, 5. Auflage 2021
- **Bezug zum Katalog:** vorhanden `tumorHistology`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 6.3 Morphologie-Code, 6.4 Morphologie ICD-O/Blue Book Version; MII KDS Onkologie 2026.0.3: mii-pr-onko-histologie-icdo3; mCODE 4.0.0: mcode-histologic-behavior-and-type
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.4, Empf. 6.50 (EK, Starker Konsens, geprüft 2026), S. 165. Grad: EK; Evidenzlevel: n/a. „Die histologische Typisierung von Lungentumoren an Resektionspräparaten wie auch anhand kleiner Biopsien und zytologischer Präparate soll nach den Kriterien der jeweils gültigen WHO-Klassifikation vorgenommen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement liegt in primarycare. Laut S. 169 soll „NSCLC-NOS“ so selten wie möglich verwendet werden; die Templates verlangen zusätzlich den ICD-O-3-Code.

### 62 `pathologySpecimen` — Untersuchungsmaterial (Art, Größe, Lokalisation)

- **Definition:** Art des untersuchten Materials und seine Kennzeichen: bei Biopsien Anzahl, Größe und Lokalisation, bei Resektaten Art und Größe des Präparats.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Biopsie: Anzahl, Größe in mm, Lokalisation laut Einsender; Resektat: z. B. Pneumonektomie, Lobektomie, Segmentresektion, Größe in 3 Dimensionen in mm; zytologisches Präparat
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** MII KDS Onkologie 2026.0.3: mii-pr-onko-specimen; mCODE 4.0.0: mcode-human-specimen
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „Art und Größe des Präparates (z. B. Pneumonektomie, Lobektomie, Segmentresektion)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 515. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „Angabe Größe Präparat in 3 Dimensionen in mm“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03

### 63 `pathologicalTumorSize` — Tumorgröße am Präparat

- **Definition:** Größter Tumordurchmesser am Resektionspräparat in Millimetern und, falls abweichend, der größte invasive Durchmesser.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** mm; größter Durchmesser; größter invasiver Durchmesser
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** MII KDS Onkologie 2026.0.3: mii-pr-onko-tumorgroesse; mCODE 4.0.0: mcode-tumor-size
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „sollen die folgenden Parameter erfasst werden: … Tumorlokalisation, … Tumorgröße/Tumorausdehnung“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 515. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „größter invasiver Durchmesser in mm“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Für die T-Kategorie zählt laut S. 150 die invasive Komponente. Die Tumorlokalisation im Resektat (zentral, subpleural, Segment) kann als Zusatz zu tumorLocalisation geführt werden.

### 64 `tumorExtentAndPleuralInvasion` — Tumorausdehnung und Infiltration (Pleura, Thoraxwand, Nachbarstrukturen)

- **Definition:** Beziehung des Tumors zur Pleura visceralis und zur Thoraxwand sowie die Infiltration miterfasster Strukturen.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** infiltrierte Strukturen: Pleura visceralis, Pleura parietalis, Thoraxwand, Mediastinum, Perikard; makroskopisch / mikroskopisch
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „Beziehung des Tumors zur Pleura visceralis/Thoraxwand“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Hintergrund zu Empf. 6.46/6.47, S. 163. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Bei der histologischen Untersuchung ist auch die für die TNM-Klassifikation relevante Beziehung des Tumors zur Pleura visceralis zu erfassen (EvG-Färbung erforderlich).“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Angabe bestimmt die T-Kategorie mit.

### 65 `resectionMarginDistance` — Abstand des Tumors zu den Resektionsrändern

- **Definition:** Kleinster Abstand des Tumors zu den Resektionsrändern in Millimetern, vor allem zum Bronchusresektionsrand, und Angabe einer Infiltration des Rands.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** mm; Rand: Bronchus, Gefäß, ggf. Perikard, Mediastinum, Thoraxwand; Infiltration ja/nein
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „Beziehung/Abstand des Tumors zu den Resektionsrändern, insbesondere zum Bronchusresektionsrand“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 515. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „Angabe Abstand zu Resektionsrändern in mm“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Grundlage der R-Klassifikation (residualTumorClassification).

### 66 `additionalTumorFoci` — Weitere Tumorherde im Resektat

- **Definition:** Angabe, ob im Resektionspräparat weitere Tumorherde vorhanden sind, mit Anzahl und Beschreibung.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** boolean (mit Anzahl)
- **Werte / Einheit:** ja / nein; Anzahl; makroskopische Beschreibung
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „Erfassung ggf. vorhandener weiterer Tumorherde“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.2, Tab. 47 (Stand 03/2025), S. 515. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „sind weitere Tumorherde vorhanden? J/N?“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Weitere Herde beeinflussen die T- bzw. M-Kategorie; bei multiplen Tumoren folgt die Klonalitätsanalyse (tumorClonalityAnalysis).

### 67 `nonNeoplasticLungFinding` — Veränderungen des tumorfreien Lungengewebes

- **Definition:** Tumorbedingte und tumorunabhängige Veränderungen des tumorfreien Lungengewebes im Resektat, zum Beispiel Lungenfibrose oder Retentionspneumonie.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** z. B. Lungenfibrose, obstruktive Pneumonie; keine
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.47 (EK, Starker Konsens, geprüft 2026), S. 163. Grad: EK; Evidenzlevel: n/a. „Das tumorfreie Lungengewebe soll hinsichtlich der Frage tumorbedingter und tumorunabhängiger Veränderungen histologisch untersucht werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.2, Empf. 6.46 (EK, Starker Konsens, geprüft 2026), S. 162. Grad: EK; Evidenzlevel: n/a. „Veränderungen des tumorfreien Lungengewebes“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das asservierte tumorfreie Gewebe eignet sich laut S. 164 auch für Lungenstaubanalysen; das berührt die Berufskrankheiten-Abklärung.

### 68 `histologicGrade` — Histopathologisches Grading

- **Definition:** Differenzierungsgrad des Tumors. Bei resezierten Adenokarzinomen der Lunge nach der WHO-Klassifikation 2021.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** G1 gut, G2 mäßig, G3 schlecht differenziert (Adenokarzinom: Wachstumsmuster und Anteil eines High-grade-Musters mit Grenze bei 20 %); TNM-Symbole zusätzlich GX, G4; bei sarkomatoiden und neuroendokrinen Tumoren nicht gesondert anzugeben
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 6.6 Grading; MII KDS Onkologie 2026.0.3: mii-pr-onko-grading; mCODE 4.0.0: mcode-histologic-grade
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.8, Empf. 6.55 (EK, Starker Konsens, geprüft 2026), S. 172. Grad: EK; Evidenzlevel: n/a. „Bei der Beurteilung von Resektionspräparaten pulmonaler Adenokarzinome soll der Differenzierungsgrad (Grading) gemäß den Empfehlungen der aktuellen WHO-Klassifikation (5. Auflage, 2021) angegeben werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.8, Empf. 6.56 (EK, Konsens, geprüft 2026), S. 172. Grad: EK; Evidenzlevel: n/a. „Bei diesen Tumoren soll daher ein histopathologisches Grading nicht gesondert angegeben werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Für Plattenepithel- und adenosquamöse Karzinome nennt die Quelle ein dreistufiges System bei unzureichender Datenlage (S. 172).

### 69 `tumorRegressionGrade` — Regressionsgrading nach Junker

- **Definition:** Ausmaß der therapiebedingten Tumorregression im Resektat nach vorausgegangener Radio- und/oder Chemotherapie.
- **Abschnitt:** pathologie-molekular · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** RG I, RG IIa (mindestens 10 % vitaler Resttumor), RG IIb (weniger als 10 %), RG III (komplette Regression)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.9, Empf. 6.57 (EK, Starker Konsens, geprüft 2026), S. 173. Grad: EK; Evidenzlevel: n/a. „Nach vorausgegangener Radio- und/oder Chemotherapie sollte im Resektat das Ausmaß der therapieinduzierten Tumorregression mikroskopisch ermittelt und entsprechend dem Regressionsgrading nach Junker angegeben werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.9, Hintergrund zu Empf. 6.57, S. 174. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „komplette therapieinduzierte Tumorregression ohne Nachweis vitalen Tumorgewebes im Bereich des Primärtumors und der regionären Lymphknoten“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Tab. 47 nennt „RG I-III“. Aus RG IIb und RG III ergeben sich laut S. 173 die Studienendpunkte MPR und pCR.

### 70 `proliferationIndexKi67` — Proliferationsfraktion (Ki67/MiB1) bei neuroendokrinen Lungentumoren

- **Definition:** Immunhistochemisch bestimmter Anteil proliferierender Tumorzellen in Prozent bei neuroendokrinen Lungentumoren.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** Prozent
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.5, Empf. 6.51 (EK, Konsens, geprüft 2026), S. 169. Grad: EK; Evidenzlevel: n/a. „soll die Diagnose immunhistochemisch bestätigt und die Proliferationsfraktion des Tumorgewebes immunhistochemisch bestimmt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.5, Hintergrund zu Empf. 6.51, S. 169. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „die Proliferationsfraktion des Tumorgewebes immunhistochemisch zu bestimmen (Ki67, MiB1) und in dem Befundbericht anzugeben“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Betrifft typisches und atypisches Karzinoid, kleinzelliges und großzelliges neuroendokrines Karzinom. Die WHO unterscheidet Karzinoide nach Mitosen pro 2 mm², nicht nach Ki67 (S. 169).

### 71 `pdl1TumorProportionScore` — PD-L1-Expression: Tumour Proportion Score (TPS)

- **Definition:** Anteil der Tumorzellen mit membranöser PD-L1-Färbung in Prozent, immunhistochemisch bestimmt.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** 0–100 %; in der Quelle verwendete Schwellen: ≥ 1 %, < 50 %, ≥ 50 %
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** mCODE 4.0.0: mcode-tumor-marker-test (Profilname geprüft, Eignung für PD-L1 nicht)
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.60 (EK, Starker Konsens, geprüft 2026), S. 175. Grad: EK; Evidenzlevel: n/a. „Das Ergebnis ist als Prozentsatz membranös positiver Tumorzellen (Tumour Proportion Score, TPS) anzugeben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.62 (EK, Starker Konsens, geprüft 2026), S. 176. Grad: EK; Evidenzlevel: n/a. „In den Gewebeproben von Therapie-naiven Patienten im Stadium IV soll parallel zu den molekularpathologischen Untersuchungen eine immunhistochemische Untersuchung auf PD-L1-Expression durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 13 (neu 2022; Nenner), S. 509. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Alle Patienten nach definitiver Radiochemotherapie ohne Progress und mit PD-L1-Expression von ≥ 1% auf Tumorzellen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Gefordert für NSCLC im Stadium IB–III (Empf. 6.60) und im Stadium IV vor Erstlinientherapie (Empf. 6.62). Im Bestand kommt PD-L1 nur in Texten von systemicTherapyRegimen und immuneRelatedAdverseEvent vor. Im geprüften MII-Onkologie-Release 2026.0.3 gibt es kein eigenes PD-L1-Profil.

### 72 `pdl1ImmuneCellScore` — PD-L1-Expression: Immune Cell Score (IC-Score)

- **Definition:** Flächenanteil PD-L1-positiver Immunzellen in Prozent, bei Tumoren im Stadium IV zusätzlich zum TPS anzugeben.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** 0–100 %; in der Quelle verwendete Schwelle: > 10 % auf Immunzellen
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.62 (EK, Starker Konsens, geprüft 2026), S. 176. Grad: EK; Evidenzlevel: n/a. „und als Prozentsatz positiver Immunzellen (Immun Cell Score, IC-Score) anzugeben“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Hintergrund (Testung auf PD-L1-Expression), S. 178. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „ist seine Angabe bei zytologischen Präparaten und vielen EBUS-TBNA-Präparaten allerdings nicht möglich“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Ein Wert „nicht bestimmbar“ ist nötig (zytologisches Material).

### 73 `molecularPathologyTesting` — Molekularpathologische Untersuchung (Durchführung und Umfang)

- **Definition:** Angabe, ob, wann, an welchem Material und mit welcher Methode molekularpathologisch untersucht wurde und welche Zielstrukturen der Test abdeckt.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Zielstrukturen im Stadium IV: EGFR (Exone 18–21), BRAF V600, ALK, ROS1, RET, NTRK1–3, KRAS (v. a. G12C), MET-Exon-14-Skipping, NRG1, HER2/ERBB2 (Exone 8, 18–21); Stadium IB–IIIA: EGFR Exone 19 und 21, ALK (bei Tumoren ≥ 4 cm); nicht resezierbares Stadium III: EGFR Exone 19 und 21, ALK, ROS1; Material: Gewebe / Zytologie / Plasma; Methode: z. B. Sequenzierung, FISH, Immunhistochemie; Datum des Materialeingangs und Datum des Befunds (Empf. 6.63: definitive Diagnose innerhalb von 10 Arbeitstagen)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.61 (EK, Starker Konsens, geprüft 2026), S. 175. Grad: EK; Evidenzlevel: n/a. „von allen NSCLC im Stadium IV sollen molekularpathologische Untersuchungen hinsichtlich aller therapeutisch relevanten molekularen Veränderungen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 1 (modifiziert 2022; Zähler), S. 504. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Pat. im Nenner mit Untersuchung von mind. EGFR-Mutationen in den Exonen 18-21 und BRAF V600-Mutationen und ALK-Fusionen und ROS1-Fusionen und RET-Fusionen und NTRK1-3 Fusionen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 10 (neu 2022; Zähler), S. 508. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Patienten des Nenners mit Testung auf EGFR-Mutationen in den Exonen 19 und 21“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.59 (EK, Starker Konsens, geprüft 2026), S. 174. Grad: EK; Evidenzlevel: n/a. „Bei allen nicht resezierbaren NSCLC im Stadium III sollen anhand des zur Verfügung stehenden Tumorgewebes/der Tumorzellen molekularpathologische Untersuchungen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.63 (EK, Starker Konsens, geprüft 2026), S. 176. Grad: EK; Evidenzlevel: n/a. „Bei den molekularpathologischen Untersuchungen soll eine Methodik eingesetzt werden, die innerhalb von 10 Arbeitstagen zu einer definitiven Diagnose kommt“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** QI 1 zählt sechs Zielstrukturen, Empf. 6.61 nennt zehn als Mindestanforderung. Im Bestand gibt es nur die erneute Testung bei Progress (molecularRetestingCtdna). Sensibel wegen der genetischen Tumordaten. Die Gegenprüfung hat den Kandidaten molecularReportTurnaround (Dauer bis zum Befund) gestrichen: Die Dauer ist ein Rechenwert aus Eingangs- und Befunddatum und kein eigenes Datenelement. Die Fundstelle Empf. 6.63 steht jetzt hier.

### 74 `driverAlterationFinding` — Ergebnis der Testung auf therapierelevante molekulare Veränderungen

- **Definition:** Je Zielstruktur das Ergebnis der Testung und die genaue Veränderung, zum Beispiel EGFR-Exon-19-Deletion, EGFR L858R, ALK-Fusion oder KRAS G12C.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept (Gen, Veränderung, Ergebnis)
- **Werte / Einheit:** Ergebnis: nachgewiesen / nicht nachgewiesen / nicht auswertbar; Gen und Veränderung wie in molecularPathologyTesting; für QI 2: typische aktivierende EGFR-Mutation (del 19, L858R)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 23.1 Genetische Variante Name, 23.2 Genetische Variante Ausprägung; MII KDS Onkologie 2026.0.3: mii-pr-onko-genetische-variante; mCODE 4.0.0: mcode-genomic-variant
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.58 (EK, Starker Konsens, geprüft 2026), S. 174. Grad: EK; Evidenzlevel: n/a. „Eine Testung auf EGFR-Mutationen in den Exonen 19 und 21 und ALK-Fusionen soll anhand des zur Verfügung stehenden Tumorgewebes/der Tumorzellen bei NSCLC in frühen Tumorstadien (IB – IIIA, hinsichtlich ALK bei Tumoren ≥ 4 cm) vorgenommen werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 3 (modifiziert 2022; Nenner), S. 505. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Alle Patienten mit Erstdiagnose NSCLC Stadium IV, ALK pos.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 19.1, Tab. 46 (Stand 03/2025), S. 514. Grad: keine (Anlage, Template ohne Empfehlungsgrad); Evidenzlevel: n/a. „Molekularpathologische Untersuchungen: Mindestens: von allen NSCLC Stadium IV vor Erstlinientherapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Ergebnisse stehen im Nenner von QI 2 (EGFR del 19, L858R) und QI 3 (ALK positiv). molecularResistanceFinding (surveillance) hat dieselbe Struktur für den Zeitpunkt der Resistenz. Zu entscheiden: ein Element für beide Zeitpunkte oder zwei.

### 75 `tumorCellContent` — Tumorzellanteil der untersuchten Probe

- **Definition:** Anteil der Tumorzellen im Material, an dem molekularpathologisch untersucht wurde, in Prozent.
- **Abschnitt:** pathologie-molekular · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** Prozent; die Methodik soll Mutationen ab 10 % Tumoranteil nachweisen
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.63 (EK, Starker Konsens, geprüft 2026), S. 176. Grad: EK; Evidenzlevel: n/a. „und die sensitiv genug ist, um Mutationen auch in Geweben mit nur 10 % Tumoranteil nachweisen zu können“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Die Quelle verlangt die Angabe im Befund nicht ausdrücklich.

### 76 `liquidBiopsyAtDiagnosis` — Liquid Biopsy bei unzureichendem Gewebe (Erstdiagnostik)

- **Definition:** Angabe, ob wegen unzureichenden Gewebes eine molekulare Analyse an Plasma-DNA durchgeführt wurde, mit Datum.
- **Abschnitt:** pathologie-molekular · **Priorität:** A · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** durchgeführt ja/nein; Datum; Grund: Gewebe nicht ausreichend, erneute Biopsie nicht vertretbar
- **Bezug zum Katalog:** ergaenzt `molecularRetestingCtdna`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.64 (EK, Starker Konsens, geprüft 2026), S. 177. Grad: EK; Evidenzlevel: n/a. „Bei nicht ausreichendem Gewebe für eine molekulare Diagnostik, und wenn eine erneute Biopsie nicht mit vertretbarem Risiko durchgeführt werden kann, soll eine Liquid Biopsy durchgeführt werden, vorausgesetzt eine histologische/zytologische Diagnosesicherung ist gegeben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** molecularRetestingCtdna (surveillance) beschreibt die Liquid Biopsy nur bei Progress unter zielgerichteter Therapie.

### 77 `molecularRetestingCtdna` — Molekulares Retesting bei erworbener Resistenz

- **Definition:** Gewinnung von Tumorzellmaterial und Testung auf Resistenzmechanismen bei erworbener Resistenz unter zielgerichteter Therapie, ergänzend per Liquid Biopsy.
- **Abschnitt:** systemtherapie · **Priorität:** B · **Sensibel:** ja
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `molecularRetestingCtdna`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.65 (EK, Starker Konsens, geprüft 2026), S. 177. Grad: EK; Evidenzlevel: n/a. „Bei akquirierter EGFR-TKI-Resistenz sowie akquirierter Resistenz nach ALK-, ROS1- oder RET-Inhibitor-Therapie sollte eine Gewinnung von Tumorzellmaterial zur umfassenden Testung auf Resistenzmechanismen durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.6.10, Empf. 6.66 (EK, Konsens, geprüft 2026), S. 177. Grad: EK; Evidenzlevel: n/a. „sollte ergänzend eine Liquid Biopsy zur Bestimmung von Resistenzmechanismen durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Ergebnis liegt im Bestandselement molecularResistanceFinding.

### 78 `preoperativeFev1Absolute` — FEV1 postbronchodilatatorisch, Absolutwert (vor Therapie)

- **Definition:** Nach Bronchodilatation gemessenes FEV1 in Litern vor einer geplanten Lungenresektion.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Liter; Schwellen in der Quelle: > 1,5 l (Lobektomie), > 2,0 l (Pneumonektomie)
- **Bezug zum Katalog:** ergaenzt `fev1PercentPredicted`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2, Empf. 6.69 (B, Konsens, ausgesetzt 2026), S. 181. Grad: B (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „Bei einer geplanten Lobektomie sollte bei einem postbronchodilatatorischen FEV1 >1,5 l und einer Diffusionskapazität (TLCO) >60 % des Sollwertes“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2.1 (Kapitel ausgesetzt 2026), S. 181. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Daher werden die Werte des FEV1 als Absolutwerte angegeben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** fev1PercentPredicted (followup) führt nur den Prozentwert vom Soll. Kap. 6.7 ist wegen Überarbeitung ausgesetzt; die Schwellen können sich ändern.

### 79 `dlcoPercentPredicted` — DLCO/TLCO (% vom Soll) vor Therapie

- **Definition:** Diffusionskapazität für Kohlenmonoxid in Prozent des Sollwerts vor einer geplanten Lungenresektion.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** decimal
- **Werte / Einheit:** Prozent vom Soll; Schwelle in der Quelle: > 60 %
- **Bezug zum Katalog:** vorhanden `dlcoPercentPredicted`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2.1 (Kapitel ausgesetzt 2026), S. 181. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „soll eine präoperative Lungenfunktionsprüfung primär die Bestimmung der TLCO beinhalten“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement liegt in followup und ist als Ergebnis der Nachsorge-Lungenfunktion beschrieben.

### 80 `predictedPostoperativeLungFunction` — Prädiktive postoperative Lungenfunktion (ppoFEV1, ppoTLCO)

- **Definition:** Aus präoperativer Lungenfunktion und Perfusionsanteil berechnete, nach der Resektion zu erwartende FEV1 und Diffusionskapazität.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** ppoFEV1 in Litern und % Soll; ppoTLCO in % Soll; untere Grenzen in der Quelle: > 800 ml bzw. > 30 % Soll
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2.3, Tab. 28 (Kapitel ausgesetzt 2026), S. 183. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Das kalkulierte postoperative FEV1 wird in Litern angegeben.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2.4 (Kapitel ausgesetzt 2026), S. 184. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Für das postoperative FEV1 wird ein Wert von größer 800 ml bzw. über 30 % Soll als untere Grenze empfohlen“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Kap. 6.7 ist ausgesetzt.

### 81 `lungPerfusionScintigraphy` — Quantitative Lungenperfusionsszintigrafie

- **Definition:** Datum der Untersuchung und Anteil der Perfusion des zu entfernenden oder zu bestrahlenden Lungenabschnitts an der Gesamtperfusion.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** Perfusionsanteil in Prozent; Datum
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2, Empf. 6.70 (B, Konsens, ausgesetzt 2026), S. 181. Grad: B (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „sollten eine Ganzkörperplethysmographie, eine Blutgasanalyse in Ruhe, eine quantitative Lungenperfusionsszintigrafie und eine Spiroergometrie durchgeführt werden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.3.1, Hintergrund (Lungenperfusionsszintigraphie), S. 120. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „liefert den regionalen Anteil der Perfusion des zu resezierenden oder zu bestrahlenden Anteils an der Gesamtperfusion“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Kap. 6.7 ist ausgesetzt. Eingangsgröße für predictedPostoperativeLungFunction.

### 82 `bloodGasAnalysisAtRest` — Blutgasanalyse und Sauerstoffsättigung in Ruhe

- **Definition:** Arterielle Blutgase und Sauerstoffsättigung in Ruhe vor einer geplanten Lungenresektion.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** PaO2 und PaCO2 in mmHg; SaO2 in %; in der Quelle genannt: SaO2 unter 90 % in Ruhe als Risikohinweis
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.2, Empf. 6.70 (B, Konsens, ausgesetzt 2026), S. 181. Grad: B (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „sollten eine Ganzkörperplethysmographie, eine Blutgasanalyse in Ruhe“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.3 (Kapitel ausgesetzt 2026), S. 184. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „eine Sauerstoffsättigung (SaO2) unter 90 % in Ruhe“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Kap. 6.7 ist ausgesetzt.

### 83 `maximalOxygenUptake` — Maximale Sauerstoffaufnahme (VO2max, Spiroergometrie)

- **Definition:** In der Spiroergometrie gemessene maximale Sauerstoffaufnahme zur Abschätzung des Operationsrisikos.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** Quantity
- **Werte / Einheit:** ml/kg/min und % Soll; Schwellen in der Quelle: > 20, > 15, < 15, < 10 ml/kg/min
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.4, Empf. 6.71 (B, Konsens, ausgesetzt 2026), S. 184. Grad: B (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „Zur Beurteilung des Operationsrisikos im Zusammenhang mit einer Lungenresektion sollte die Spiroergometrie als standardisierter Belastungstest eingesetzt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.4 (Kapitel ausgesetzt 2026), S. 185. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Als Risikoindikator dient die maximale Sauerstoffaufnahme (VO2max).“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Kap. 6.7 ist ausgesetzt.

### 84 `preoperativeCardiacAssessment` — Präoperative kardiovaskuläre Abklärung (EKG, Echokardiografie)

- **Definition:** Durchführung und Ergebnis von EKG und, bei Auffälligkeiten, Echokardiografie vor einer geplanten Lungenresektion, mit Einstufung des kardiovaskulären Risikos.
- **Abschnitt:** diagnostik-staging · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** EKG ja/nein mit Datum; Echokardiografie ja/nein; Risiko nach Tab. 29: hoch / mittel / gering
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.5, Empf. 6.72 (A, Konsens, ausgesetzt 2026), S. 185. Grad: A (ausgesetzt 2026); Evidenzlevel: im Kasten nicht angegeben. „Vor einer geplanten Lungenresektion soll ein EKG aufgezeichnet werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Wegen der Aussetzung des Kapitels trotz Grad A nur Priorität B. Empf. 6.73 und 6.74 regeln die Abklärung nach Myokardinfarkt und bei Karotisstenose.

### 85 `functionalOperability` — Funktionelle Operabilität (Gesamtbeurteilung)

- **Definition:** Zusammenfassende Beurteilung, bis zu welchem Resektionsausmaß die Person funktionell operabel ist, mit Risikostufe.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** B · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** operabel bis Pneumonektomie / bis Lobektomie / funktionell inoperabel; Risiko: normal / mittel / hoch bzw. sehr hoch (Stufen aus Kap. 6.7.4)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7, Abb. 11 (Kapitel ausgesetzt 2026), S. 189. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Algorithmus zur Beurteilung der Operabilität für lungenresezierende Eingriffe“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 11 (neu 2022; Titel), S. 508. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Stereotaktische Strahlentherapie bei allgemein oder funktionell inoperablen Patienten NSCLC I/IIA“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** tumorBoardDecision (primarycare) nennt „Therapiebarkeit“ nur als Freitext. Der Nenner von QI 11 stützt sich auf die Tumorkonferenz-Empfehlung gegen eine Resektion, nicht auf dieses Element.

### 86 `geriatricAssessment` — Geriatrisches Screening und Basis-Assessment

- **Definition:** Angabe, ob bei Hinweisen auf ein Alterssyndrom ein geriatrisches Screening oder Basis-Assessment durchgeführt wurde, mit Ergebnis.
- **Abschnitt:** diagnostik-staging · **Priorität:** C · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** durchgeführt ja/nein; Instrument und Ergebnis (in der Quelle nicht benannt)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 6.7.7 (Kapitel ausgesetzt 2026), S. 189. Grad: keine (Hintergrundtext); Evidenzlevel: n/a. „Bei Hinweisen auf das Vorliegen eines Alterssyndroms (Intelligenzabbau, Immobilität, Instabilität, Inkontinenz und Impairment) besteht die Indikation für ein geriatrisches Screening - und Basis-Assessment“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Kap. 6.7 ist ausgesetzt. Die Leitlinie nennt kein Instrument. Sobald ein Instrument feststeht, wäre der Wert ein Fall für das Bestandselement standardizedAssessmentScore.

### 87 `pretherapeuticTumorBoard` — Prätherapeutische Vorstellung in der Tumorkonferenz

- **Definition:** Datum und Zeitpunkt (vor Therapiebeginn) der Vorstellung im thorax-onkologischen Tumorboard mit den beteiligten Fachdisziplinen.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime (mit Typ und Teilnehmenden)
- **Werte / Einheit:** Typ (nicht aus der Leitlinie; Werte des oBDS-XML-Schemas 3.1.0): praeth, postop, postth, ther; Disziplinen laut QI 5: Onkologie, Pneumologie, Strahlentherapie, Thoraxchirurgie, Radiologie, Nuklearmedizin, lokalisationsbezogene Fachdisziplinen
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 18.1 Tumorkonferenz Therapieplanung Datum, 18.2 Tumorkonferenz Therapieplanung Typ; MII KDS Onkologie 2026.0.3: mii-pr-onko-tumorkonferenz
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 17, Empf. 17.1 (EK, Starker Konsens, geprüft 2026), S. 501. Grad: EK; Evidenzlevel: n/a. „Jeder neu diagnostizierte Patient mit Lungenkarzinom soll in einem Thorax-Onkologischen Tumorboard vorgestellt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 5 (modifiziert 2022; Zähler), S. 506. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Patienten im Nenner, die prätherapeutisch in der interdisziplinären Tumorkonferenz vorgestellt wurden“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** tumorBoardDecision (primarycare, Datentyp text) beschreibt den Beschluss. Sein Mapping nennt oBDS 18.1/18.2 und mii-pr-onko-tumorkonferenz bereits, und ein offener Punkt im Element schlägt kodierte Teilelemente vor (Konferenztyp, Empfehlungstyp, Abweichung). QI 5 braucht Datum und Zeitpunkt der Vorstellung als auswertbare Angabe.

### 88 `tumorBoardTherapyRecommendation` — Therapieempfehlung der Tumorkonferenz (kodiert)

- **Definition:** Kodierte Empfehlung der Tumorkonferenz zur Behandlung, einschließlich der Empfehlung gegen eine Resektion.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** z. B. Resektion, stereotaktische Strahlentherapie, definitive Radiochemotherapie, neoadjuvante Therapie mit Operation, Systemtherapie, supportive Therapie; Zusatz: Empfehlung gegen Resektion
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 19.1 Tumorkonferenz Therapieempfehlung Typ; MII KDS Onkologie 2026.0.3: mii-pr-onko-therapieempfehlung-operation, mii-pr-onko-therapieempfehlung-medikation, mii-pr-onko-therapieempfehlung-kombinationstherapie
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 11 (neu 2022; Nenner), S. 508. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Alle Patienten mit Erstdiagnose NSCLC Stad I/IIA mit Tumorkonferenz-Empfehlung gegen eine Resektion“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Der Freitext in tumorBoardDecision reicht für die Berechnung von QI 11 nicht aus; das Mapping des Bestandselements nennt oBDS 19.1 bereits. Die Werteliste ist ein Vorschlag aus den QI; die Leitlinie gibt keine Liste vor. Das oBDS-XML-Schema 3.1.0 führt als Empfehlungstypen CH, HO, IM, ZS, SZ, CI, CZ, CIZ, IZ, WW, AS, WS, OP, ST, SO und KW; einen Wert „gegen Resektion“ gibt es dort nicht (Gegenprüfung).

### 89 `guidelineDeviationReason` — Begründung einer leitlinienabweichenden Therapieentscheidung

- **Definition:** Im Tumorboardprotokoll dokumentierte Begründung, wenn die Therapieentscheidung von den gültigen Leitlinien abweicht.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** text
- **Werte / Einheit:** Abweichung ja/nein; Begründung als Freitext
- **Bezug zum Katalog:** ergaenzt `tumorBoardDecision`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 19.2 Tumorkonferenz/Therapieempfehlung Therapieabweichung auf Wunsch des Patienten (deckt nur einen Grund ab)
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 17, Empf. 17.2 (EK, Starker Konsens, geprüft 2026), S. 501. Grad: EK; Evidenzlevel: n/a. „Abweichende Therapieentscheidungen sollen im Tumorboardprotokoll begründet und dokumentiert werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Mapping des Bestandselements tumorBoardDecision nennt oBDS 19.2 bereits. Das Feld erfasst nur die Abweichung auf Wunsch der Patient:in (J, N, U laut oBDS-XML-Schema 3.1.0), keine Begründung (Gegenprüfung).

### 90 `cancerDiagnosis` — Krebsdiagnose mit Datum der Erstdiagnose

- **Definition:** Tumordiagnose mit Diagnosedatum. Die Qualitätsindikatoren beziehen sich auf Patient:innen mit Erstdiagnose.
- **Abschnitt:** register-uebergreifend · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement (ICD-10-GM C34.x, Diagnosedatum); zusätzlich Merkmal Erstdiagnose / Rezidiv
- **Bezug zum Katalog:** vorhanden `cancerDiagnosis`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 5.1 Primärtumor Tumordiagnose ICD Code, 5.6 Primärtumor Diagnosedatum; MII KDS Onkologie 2026.0.3: mii-pr-onko-diagnose-primaertumor; mCODE 4.0.0: mcode-primary-cancer-condition
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 5 (modifiziert 2022; Nenner), S. 506. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Alle Patienten mit Erstdiagnose Lungenkarzinom“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Fast alle QI-Nenner beginnen mit „Erstdiagnose“. Das Bestandselement liegt in primarycare.

### 91 `systemicTherapyRegimen` — Systemtherapie-Regime (Erstlinie für die Qualitätsindikatoren)

- **Definition:** Substanzen bzw. Substanzklasse der Systemtherapie, für die Qualitätsindikatoren in der Erstlinie.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** für die QI: EGFR-TKI (QI 2); ZNS-wirksamer ALK-spezifischer TKI (QI 3); (Chemo-)Immuntherapie (QI 14); Platin/Etoposid mit PD-L1-Antikörper Atezolizumab oder Durvalumab (QI 16)
- **Bezug zum Katalog:** vorhanden `systemicTherapyRegimen`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 16.4 Systemische Therapie Protokoll, 16.6 Systemische Therapie Substanz; MII KDS Onkologie 2026.0.3: mii-pr-onko-systemische-therapie, mii-pr-onko-systemische-therapie-medikation; mCODE 4.0.0: mcode-cancer-related-medication-request
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 14 (modifiziert 2023; Zähler), S. 509. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Patienten des Nenners mit (Chemo)-Immuntherapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 3 (modifiziert 2022; Zähler), S. 505. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Patienten im Nenner mit Beginn ZNS-wirksamer ALK-spezifischer TKI-Therapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 16 (neu 2022; Zähler), S. 513. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Patienten des Nenners mit Kombination mit PD-L1-Antikörper-Therapie (Atezolizumab oder Durvalumab)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement (surveillance) beschreibt das „aktuelle“ Regime. Die QI brauchen das Regime der Erstlinie bei Therapiebeginn; dazu gehört therapyLineNumber (vorhanden). In QI 14 steht bei der ersten Referenz-Empfehlung ein defekter Verweis („8.72[BROKEN_LINK …“).

### 92 `systemicTherapyStartDate` — Beginn der Systemtherapie

- **Definition:** Datum des Beginns einer Systemtherapie je Therapielinie.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** dateTime
- **Werte / Einheit:** Datum; für QI 6: Beginn innerhalb von 60 Tagen nach Resektion
- **Bezug zum Katalog:** ergaenzt `systemicTherapyRegimen`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Feld 16.5 Systemische Therapie Beginn; MII KDS Onkologie 2026.0.3: mii-pr-onko-systemische-therapie
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 2 (modifiziert 2022; Zähler), S. 505. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Patienten im Nenner mit Beginn einer Erstlinientherapie mit EGFR-TKI“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 6 (geprüft 2022; Referenz-Empfehlung 8.42), S. 506. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Die Chemotherapie soll nach Abschluss der Wundheilung innerhalb von 60 Tagen nach Resektion erfolgen.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Im Bestand gibt es kein eigenes Element für den Therapiebeginn. Das Mapping von cancerTreatmentHistory (primarycare) nennt den Beginn (oBDS 16.5) bereits; ein offener Punkt dort hält fest, dass der Datentyp CodeableConcept den Zeitraum nicht trägt (Gegenprüfung). Die Therapiekapitel selbst gehören nicht zu diesem Teilauftrag; die Fundstelle ist die QI-Tabelle.

### 93 `systemicTherapySetting` — Stellung der Systemtherapie zur Lokaltherapie

- **Definition:** Einordnung der Systemtherapie im Behandlungskonzept: neoadjuvant, adjuvant, Konsolidierung bzw. Erhaltung nach Radiochemotherapie oder palliativ.
- **Abschnitt:** systemtherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** neoadjuvant / adjuvant / Konsolidierung bzw. Erhaltung nach definitiver Radiochemotherapie / palliativ (Erstlinie, Folgelinie)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 16.1 Intention der systemischen Therapie, 16.2 Systemische Therapie Stellung zu operativer Therapie; MII KDS Onkologie 2026.0.3: mii-ex-onko-systemische-therapie-stellungzurop, mii-ex-onko-systemische-therapie-intention
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 6 (geprüft 2022; Zähler), S. 506. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a (8.25, 8.27, 8.41), LoE 1b (8.42). „Patienten im Nenner mit einer adjuvanten Chemotherapie mit Cisplatin-basierter Kombination“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 13 (neu 2022; Zähler), S. 509. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Patienten des Nenners mit begonnener Durvalumab-Therapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Verwandt: treatmentIntent (kurativ/palliativ). In QI 6 nennt die Spalte „Referenz-Empfehlung“ 8.20 und 8.42, die Spalte „Evidenzgrundlage“ 8.25, 8.27, 8.41 und 8.42. QI 13 nennt keine Referenz-Empfehlung.

### 94 `lungResectionProcedure` — Lungenresektion (Art, OPS-Kode, Datum, Lymphknotendissektion)

- **Definition:** Durchgeführte Lungenresektion mit Verfahren, OPS-Kode, Datum und der Angabe, ob eine systematische Lymphknotendissektion erfolgte.
- **Abschnitt:** operation · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** anatomische Lungenresektion: OPS 5-323 bis 5-328; Lymphknotendissektion ja/nein; Datum
- **Bezug zum Katalog:** ergaenzt `cancerTreatmentHistory`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 13.1 Intention der Operation, 13.2 OP Datum, 13.3 OPS; MII KDS Onkologie 2026.0.3: mii-pr-onko-operation; mCODE 4.0.0: mcode-cancer-related-surgical-procedure
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 10 (neu 2022; Nenner), S. 508. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Alle Patienten mit Erstdiagnose NSCLC IB–IIIA u. kurativer Tumorresektion (anatomische Lungenresektion [OPS-Code 5-323 – 5-328] und R0-Resektion)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 6 (geprüft 2022; Nenner), S. 506. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a (8.25, 8.27, 8.41), LoE 1b (8.42). „IIIA1/A2, ECOG 0/1, R0-Resektion und Lymphknotendissektion“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** cancerTreatmentHistory (primarycare) führt die Operation als Therapieart; sein Mapping nennt OP-Datum und OPS (oBDS 13.2, 13.3) und das Profil mii-pr-onko-operation bereits. curativeTreatmentModality (followup) führt die OPS-Kodes 5-323, 5-324 und 5-327 als Werte. Es fehlen die Lymphknotendissektion und ein Datentyp, der Datum und Kode trägt. Gegenprüfung: deshalb „ergaenzt“ statt „neu“. Die Operationskapitel gehören nicht zu diesem Teilauftrag; die Fundstelle ist die QI-Tabelle.

### 95 `radiotherapyCourse` — Strahlentherapie (Art, Zielgebiet, Zeitraum, Dosis)

- **Definition:** Durchgeführte Strahlentherapie mit Art, Zielgebiet, Beginn, Ende, Gesamtdosis und Einzeldosis.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** Art: stereotaktisch / definitiv / im Rahmen einer Radiochemotherapie / prophylaktische Schädelbestrahlung; Dosis in Gy (für die prophylaktische Schädelbestrahlung nennt die Quelle 25 Gy in 2,5-Gy- bzw. 30 Gy in 2-Gy-Einzeldosen)
- **Bezug zum Katalog:** ergaenzt `cancerTreatmentHistory`
- **Standardziele (geprüft):** oBDS-Feldliste 2021: Felder 14.1 Intention der Strahlentherapie, 14.3 Strahlentherapie Zielgebiet, 14.5 Strahlentherapie Beginn, 14.6 Strahlentherapie Ende, 14.9 Strahlentherapie Gesamtdosis (Dosis), 14.10 Strahlentherapie Einzeldosis pro Tag (Dosis); MII KDS Onkologie 2026.0.3: mii-pr-onko-strahlentherapie, mii-pr-onko-strahlentherapie-bestrahlung-strahlentherapie; mCODE 4.0.0: mcode-radiotherapy-course-summary
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 11 (neu 2022; Zähler), S. 508. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Patienten des Nenners mit stereotaktischer Strahlentherapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 15 (neu 2022; Referenz-Empfehlung 9.17), S. 513. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Bevorzugt soll eine GHD bis 25 Gy in Einzeldosen von 2,5 Gy oder 30 Gy in Einzeldosen von 2 Gy täglich eingesetzt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** cancerTreatmentHistory (primarycare) führt die Strahlentherapie als Therapieart; sein Mapping nennt Zielgebiet, Beginn und Ende (oBDS 14.3, 14.5, 14.6) und das Profil mii-pr-onko-strahlentherapie bereits. Es fehlen die Art (z. B. stereotaktisch) und die Dosis. Daneben gibt es prophylacticCranialIrradiationStatus und die zusammenfassende curativeTreatmentModality. Gegenprüfung: deshalb „ergaenzt“ statt „neu“. Die Strahlentherapiekapitel gehören nicht zu diesem Teilauftrag; die Fundstelle ist die QI-Tabelle.

### 96 `chemoradiotherapyTiming` — Radiochemotherapie: simultan oder sequenziell

- **Definition:** Angabe, ob Chemotherapie und Strahlentherapie gleichzeitig oder nacheinander gegeben wurden, mit den Substanzen.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** simultan / sequenziell; Substanzen (für QI 8: Cisplatin/Etoposid)
- **Bezug zum Katalog:** neu
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 8 (modifiziert 2022; Zähler), S. 507. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Pat. im Nenner mit simultaner Radiochemotherapie (Cisplatin/Etoposid)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 7 (modifiziert 2022; Referenz-Empfehlung 8.63), S. 507. Grad: EK (QI-Tabelle); Evidenzlevel: n/a. „Die Chemotherapie soll bei definitiver Radiochemotherapie simultan und nur bei medizinischer Kontraindikation allein sequentiell durchgeführt werden.“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** QI 7 zählt jede Radiochemotherapie im Stadium IIIA4/IIIB/IIIC, QI 8 nur die simultane beim SCLC. Der Titel von QI 8 nennt „Limited disease“, das Qualitätsziel „SCLC Stadium IIB-IIIC, ECOG 0/1“.

### 97 `prophylacticCranialIrradiationStatus` — Prophylaktische Schädelbestrahlung (PCI) — Status

- **Definition:** Angabe, ob nach Ende der Chemo-Strahlentherapie eine prophylaktische Schädelbestrahlung durchgeführt wurde.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement
- **Bezug zum Katalog:** vorhanden `prophylacticCranialIrradiationStatus`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 15 (neu 2022; Zähler), S. 513. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Patienten des Nenners mit prophylaktischer Schädelbestrahlung nach Ende Chemo-Strahlentherapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement liegt in followup.

### 98 `responseAfterChemoradiotherapy` — Ansprechen nach Radiochemotherapie (Remission, kein Progress)

- **Definition:** Beurteilung nach Abschluss der Radiochemotherapie: Remission bzw. kein Progress. Voraussetzung für Konsolidierungstherapie und prophylaktische Schädelbestrahlung.
- **Abschnitt:** strahlentherapie · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** code
- **Werte / Einheit:** Remission / kein Progress / Progress
- **Bezug zum Katalog:** ergaenzt `recistResponse`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 13 (neu 2022; Nenner), S. 509. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1b. „Alle Patienten nach definitiver Radiochemotherapie ohne Progress“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 15 (neu 2022; Nenner), S. 513. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „und Remission nach Chemo-Strahlentherapie“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** recistResponse (surveillance) beschreibt das Ansprechen unter Systemtherapie nach RECIST 1.1. Verwandt: postInductionEvaluationDate und Empf. 16.6 (CT-Thorax vor Durvalumab, bereits im Bestand zitiert). Die QI nennen kein Kriteriensystem.

### 99 `curativeTreatmentModality` — Kurative Therapiemodalität (multimodales Konzept)

- **Definition:** Durchgeführtes kurativ gemeintes Behandlungskonzept, zum Beispiel definitive Radiochemotherapie oder neoadjuvante Therapie mit Operation.
- **Abschnitt:** tumorboard-therapieentscheidung · **Priorität:** A · **Sensibel:** nein
- **Datentyp:** CodeableConcept
- **Werte / Einheit:** wie im Bestandselement; für QI 12: definitive Radiochemotherapie / neoadjuvante Therapie + OP
- **Bezug zum Katalog:** vorhanden `curativeTreatmentModality`
- **Standardziele (geprüft):** keine geprüft
- **Fundstellen:**
  - S3-LL Lungenkarzinom, 5.1 (Juli 2026, AWMF 020-007OL): Kap. 18, Tab. 45, QI 12 (neu 2022; Zähler), S. 508. Grad: EG A (QI-Tabelle); Evidenzlevel: LoE 1a. „Patienten des Nenners mit multimodaler Therapie (definitive Radiochemotherapie oder neoadjuvante Therapie + OP)“ — <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>, Abruf 2026-12-03
- **Hinweise:** Das Bestandselement (followup) ist als Eingangsgröße des Nachsorgeplans beschrieben. Für QI 12 lässt sich der Wert auch aus den Einzeltherapien ableiten.

## Offene Punkte

1. **Phase:** Für Diagnostik, Staging, Pathologie, Tumorboard und Lokaltherapie gibt es im Katalog keine Phase. Vor einer Aufnahme ist zu entscheiden, ob neue Phasen entstehen oder bestehende Elemente phasenübergreifend geöffnet werden (betrifft alle 28 „ergaenzt“-Kandidaten und die „vorhanden“-Kandidaten, deren Bestandselement in einer anderen Phase liegt, z. B. `ecogPerformanceStatus`, `smokingStatus`, `comorbidity`, `dlcoPercentPredicted`, `cancerDiagnosis`).
2. **Screening-Entwürfe:** 22 Kandidaten verweisen auf Entwürfe des nicht gemergten Branches. Für Rundherde außerhalb der Früherkennung (Kap. 6.4) müsste der Geltungsbereich von sieben Entwürfen erweitert werden (Kandidaten 44 bis 50).
3. **Qualitätsindikatoren:** Die Kandidaten aus Kap. 18 berühren Therapiekapitel, die andere Teilaufträge bearbeiten (Operation, Strahlentherapie, Systemtherapie). Dubletten mit deren Kandidaten sind zu erwarten und vor der Aufnahme abzugleichen.
4. **Unstimmigkeiten in der Quelle:** QI 1 zählt sechs Zielstrukturen, Empf. 6.61 verlangt zehn. In QI 6 weichen die Empfehlungsnummern der beiden Spalten voneinander ab (8.20/8.42 gegenüber 8.25/8.27/8.41/8.42). QI 14 enthält einen defekten Verweis. QI 10 und QI 13 nennen keine Referenz-Empfehlung. Die IIIA(N2)-Untergruppen (Tab. 23) sind nicht an die Stadiengruppen der 9. TNM-Auflage angepasst. Der Evidenzlevel von Empf. 6.6 steht im Kasten als „2“, in der QI-Tabelle als „LoE 2a“.
5. **Kapitel 6.7** (funktionelle Operabilität) ist ausgesetzt. Die 11 Kandidaten mit Fundstellen daraus sollten erst nach der angekündigten Aktualisierung aufgenommen oder bis dahin als vorläufig markiert werden.
6. **Standardziele:** Feldnummern, Schema-Elemente und Profilnamen sind bestätigt (siehe Lesehilfe). Offen ist die fachliche Passung der MII- und mCODE-Profile. Für PD-L1, Regressionsgrad und Ki67 gibt es im MII-Modul Onkologie 2026.0.3 kein eigenes Profil.
7. **Audit-Log und Glossar:** Dieser Schritt hat `docs/audit-log.md` und `GLOSSARY.md` nicht angefasst. Der Eintrag zum Lauf und neue Begriffe (z. B. TPS, IC-Score, Regressionsgrading nach Junker, EBUS-TBNA, TTLB) sind bei einer Aufnahme nachzutragen.
8. **Nicht gelesen:** der Leitlinienreport 5.0 (Herleitung der QI) und die Evidenz- und Methodenberichte. § 85 StrlSchG und § 202 SGB VII hat die Gegenprüfung im Wortlaut gelesen. Eine Kurzversion zur Version 5 führt die Seite des Herausgebers nicht.
9. **Überschneidungen in dieser Liste:** `diagnosticBronchoscopy`, `tissueSamplingProcedure` und `mediastinalNodalStagingProcedure` beschreiben teils dieselben Eingriffe. Vor der Aufnahme ist zu entscheiden, ob ein Verfahrens-Element mit Werteliste genügt (wie im Screening-Entwurf `invasiveWorkupProcedure`) oder ob je Verfahren ein Element entsteht (wie im Bestand der Nachsorge).
10. **Version im AWMF-Register:** Die Detailseite des Registers ließ sich auch in der Gegenprüfung nicht maschinell lesen. Version 5.1 (Juli 2026) ist über die Seite des Herausgebers und das Titelblatt der Langversion belegt.

## Geprüfte Quellen (Abruf 2026-12-03)

- Leitlinienprogramm Onkologie, Seite zur Leitlinie: <https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom>
- Langversion 5.1 (PDF): <https://www.leitlinienprogramm-onkologie.de/fileadmin/user_upload/Downloads/Leitlinien/Lungenkarzinom/Version_5/S3_LL_Lungenkarzinom_Langversion_5.1.pdf>
- AWMF-Leitlinienregister, Eintrag 020-007OL (nicht maschinell lesbar): <https://register.awmf.org/de/leitlinien/detail/020-007OL>
- Onkologischer Basisdatensatz, Feldliste: <https://www.basisdatensatz.de/basisdatensatz>
- Onkologischer Basisdatensatz, XML-Schema 3.1.0 vom 14.10.2026 (Gegenprüfung): <https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd>
- MII Kerndatensatz-Modul Onkologie, Release-Tag v2026.0.3: <https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie>
- MII Kerndatensatz-Modul Onkologie, Versionsliste der Paket-Registry (Gegenprüfung): <https://packages.fhir.org/de.medizininformatikinitiative.kerndatensatz.onkologie>
- mCODE 4.0.0 (STU4), Artefaktliste: <https://hl7.org/fhir/us/mcode/artifacts.html> und <https://hl7.org/fhir/us/mcode/STU4/artifacts.html>
- SGB VII § 202: <https://www.gesetze-im-internet.de/sgb_7/__202.html>
- StrlSchG § 85 (Gegenprüfung): <https://www.gesetze-im-internet.de/strlschg/__85.html>

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-03 durch einen zweiten KI-Lauf (Claude Code, Fable 5.2). Keine Person hat das Ergebnis bisher geprüft.

**Was geprüft wurde**

- **Version:** Die Langversion wurde neu von der Seite des Herausgebers geladen. Titelblatt: „Version 5.1 - Juli 2026“, AWMF-Registernummer 020-007OL, 691 Seiten, PDF vom 17.07.2026. Die Seite des Herausgebers kündigt keine neuere Fassung an. Der Katalog zitiert dieselbe Version.
- **Zitate:** Alle 171 Leitlinien-Zitate stehen wörtlich auf der angegebenen Seite. Bei 9 Zitaten war dafür eine Silbentrennung oder ein Zeilenumbruch der Textfassung aufzulösen. Kein Zitat ist länger als 300 Zeichen.
- **Empfehlungen:** Nummer, Empfehlungsgrad, Evidenzlevel, Konsensstärke und Bearbeitungsstand („geprüft“, „modifiziert“, „neu“, „ausgesetzt 2026“) wurden für jede Fundstelle mit dem Empfehlungskasten verglichen. Es gab keine Abweichung. Dasselbe gilt für die 30 Fundstellen aus der QI-Tabelle (Tab. 45) und für die Kapitelnummern.
- **Wertelisten und Hinweise:** Stichproben (TNM-Kategorien, R-Klassifikation, Metastasen-Kürzel, Regressionsgrade, Lung-RADS-Kategorien, Schwellenwerte, BK-Nummern) stehen so in der Quelle.
- **Standardziele:** oBDS-Feldnummern, MII-Profile und mCODE-Profile sind bestätigt (siehe Lesehilfe).
- **Gesetze:** § 202 SGB VII und § 85 Abs. 1a StrlSchG wurden im Wortlaut gelesen.
- **Bezug zum Katalog:** Die genannten Bestandselemente und Screening-Entwürfe wurden geöffnet; für jeden „neu“-Kandidaten wurde im Bestand und in den 53 Entwürfen nach gleichen Inhalten gesucht.

**Was geändert wurde**

| Kandidat | Änderung | Grund |
|---|---|---|
| `molecularReportTurnaround` (vorher Nr. 75) | gestrichen | Die Dauer bis zum Befund ist ein Rechenwert aus zwei Daten, kein eigenes Datenelement. Die Fundstelle Empf. 6.63 steht jetzt bei `molecularPathologyTesting`. Die früheren Nummern 76 bis 100 sind jetzt 75 bis 99. |
| `packYears` (6) | „vorhanden“ → „ergaenzt `packYearsCalculated`“ | Der Entwurf rechnet nach der Verordnung und nur für Zigaretten; die einfache Formel der Leitlinie deckt er nicht ab. |
| `tobaccoDependenceSeverity` (8) | „neu“ → „ergaenzt `standardizedAssessmentScore`“ | Der Bestand hat ein allgemeines Score-Element mit Angabe des Instruments. |
| `extrathoracicStagingAlternative` (32) | Priorität B → A | Der Satz steht im Kasten der Empfehlung 6.6 mit Grad A. |
| `diagnosticReferenceLevelExceedance` (36) | „ergaenzt `ctdiVol`“ → „neu“; Fundstelle § 85 Abs. 1a StrlSchG ergänzt | Ein Dosiswert trägt keine Begründung. Der Gesetzestext bestätigt die Angabe der Leitlinie. |
| `occupationalDiseaseSuspicionReport` (3) | Gesetzeszitat verlängert, Hinweis korrigiert | § 202 SGB VII ist jetzt im Wortlaut geprüft. |
| `lungResectionProcedure` (94), `radiotherapyCourse` (95) | „neu“ → „ergaenzt `cancerTreatmentHistory`“ | Das Bestandselement führt Operation und Strahlentherapie bereits und bildet Datum, OPS, Zielgebiet, Beginn und Ende auf den oBDS ab. Es fehlen Lymphknotendissektion, Art und Dosis. |
| `radiotherapyCourse` (95) | oBDS-Feldnamen ausgeschrieben | Wortlaut der Feldliste. |
| `systemicTherapyRegimen` (91) | oBDS-Felder 16.4 und 16.6 ergänzt | In der Feldliste bestätigt. |
| `systemicTherapyStartDate` (92) | Hinweis korrigiert | Das Mapping von `cancerTreatmentHistory` nennt den Therapiebeginn (oBDS 16.5) bereits. |
| `distantMetastasisSite` (54) | Hinweis korrigiert | `recurrenceOrSecondPrimary` verweist für neue Fernmetastasen bereits auf das Fernmetastasen-Profil. |
| `pretherapeuticTumorBoard` (87), `tumorBoardTherapyRecommendation` (88), `guidelineDeviationReason` (89) | Werte und Hinweise ergänzt | `tumorBoardDecision` bildet oBDS 18.1, 18.2, 19.1 und 19.2 bereits ab; die Werte des oBDS-XML-Schemas 3.1.0 sind genannt. |
| `molecularPathologyTesting` (73) | Fundstelle Empf. 6.63 und Datumsangaben ergänzt | Übernahme aus dem gestrichenen Kandidaten. |
| `diagnosticBronchoscopy` (38), `tissueSamplingProcedure` (39), `mediastinalNodalStagingProcedure` (40) | Abgrenzung in den Hinweisen | Die drei Kandidaten überschneiden sich; die Entscheidung steht unter „Offene Punkte“. |
| `noduleMalignancyProbability` (46), `residualTumorClassification` (56), `geriatricAssessment` (86) | Hinweise ergänzt | Empf. 6.38; Werte des oBDS-XML-Schemas; Verweis auf `standardizedAssessmentScore`. |

**Was nicht bestätigt werden konnte**

- Die Detailseite des AWMF-Registers war nicht maschinell lesbar. Die Version ist über den Herausgeber und das Titelblatt belegt.
- Die fachliche Passung der MII- und mCODE-Profile ist nicht geprüft; bestätigt sind nur Namen und Versionen.

Erfundene Zitate, Empfehlungsnummern, Seiten, Grade, Feldnummern oder Profilnamen hat die Gegenprüfung nicht gefunden.
