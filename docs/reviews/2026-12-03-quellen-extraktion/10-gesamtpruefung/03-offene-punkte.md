# Quellen-Extraktion 10-03: Offene Punkte nach der Umsetzung – Entscheidungsliste

> **Datum:** 2026-12-04
>
> **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorlage für die Maintainer:in; keine Aufnahme ohne Freigabe je Element (AGENTS.md Regel 1).
>
> **Grundlage:** offene Punkte aus [`02-umsetzung.md`](02-umsetzung.md) (Abschnitt „Offen“ und Vollständigkeitsprüfung), den Teilberichten [`r1.md`](r1.md) bis [`r5.md`](r5.md), [`ergaenzungen.md`](ergaenzungen.md), [`../09-entwuerfe/ng1.md`](../09-entwuerfe/ng1.md) bis [`ng5.md`](../09-entwuerfe/ng5.md) und den Hinweisen „bei der Freigabe …“ in den Entwürfen. Es gelten die Grundsatzregeln aus [`01-entscheidungen.md`](01-entscheidungen.md) und R1–R10 des Umsetzungslaufs.

## So ist die Liste entstanden

1. Alle offenen Punkte wurden gesichtet und zusammengeführt. Jeder Punkt bekam eine Art: erledigt, Folgerung (keine Wahl nötig), Entscheidung, bestätigen, außerhalb der Entwürfe.
2. Die Folgerungen sind in den Entwürfen und Berichten umgesetzt (Abschnitt „Umgesetzte Folgerungen“).
3. Jede Empfehlung wurde in 12 Themenblöcken gegengeprüft: am Leitlinientext, an den FHIR-Paketen (MII KDS, mCODE, KBV), an der oBDS-XSD 3.1.0 und am MII TermServ. Ergebnis je Punkt: **gehalten**, **geändert** oder **falsch eingestuft**. In dieser Liste steht die Empfehlung nach der Gegenprüfung.

**Kürzel:** D = Entscheidung mit Optionen. F = Folgerung ohne Wahl, noch nicht umgesetzt. „R10“ heißt: Zusatz in der vorhandenen history-Notiz der Datei, kein zweiter Vermerk. Pfade beziehen sich auf den Ordner `docs/reviews/2026-12-03-quellen-extraktion/`.

## Zahlen

| Schritt | Anzahl |
|---|--:|
| Gesichtete Punkte | 298 |
| Zusammengeführte Punkte | 206 |
| davon erledigt | 28 |
| davon Folgerung | 24 |
| davon Entscheidung | 84 |
| davon bestätigen | 61 |
| davon außerhalb der Entwürfe | 9 |
| Umgesetzte Folgerungen | 24 von 24 (dazu 5 Berichtigungen aus der Gegenprüfung) |

**Gegenprüfung der Empfehlungen** (146 Punkte: 84 Entscheidungen, 61 Bestätigungen, 1 Folgerung):

| Art | geprüft | gehalten | geändert | falsch eingestuft |
|---|--:|--:|--:|--:|
| Entscheidung | 84 | 48 | 34 | 2 (beide sind Folgerungen) |
| bestätigen | 61 | 54 | 4 | 3 (2 Folgerungen, 1 Entscheidung) |
| Folgerung | 1 | 1 | 0 | 0 |
| **Summe** | **146** | **103** | **38** | **5** |

**Aufteilung in dieser Liste** (Summe 206):

| Abschnitt | Anzahl | Herkunft |
|---|--:|---|
| Entscheidungen D1–D86 | 86 | 82 Entscheidungen; 1 umgestufte Bestätigung (D3); 3 Bestätigungen, bei denen die Gegenprüfung eine Wahl ergab (D72, D81, D86) |
| Noch nicht umgesetzte Folgerungen F1–F5 | 5 | 4 falsch eingestufte Punkte; 1 Bestätigung mit berichtigter Annahme (F5) |
| Bei der Freigabe zu bestätigen | 54 | |
| Umgesetzte Folgerungen | 24 | |
| Außerhalb der Entwürfe | 9 | dazu 5 weitere Hinweise aus der Gegenprüfung |
| Erledigt | 28 | |

## Entscheidungen

Vier Themen. Innerhalb eines Themas stehen abhängige Punkte hintereinander. Wichtige Reihenfolgen:

- D5 (Umbenennung) vor D6 und F3, weil deren Texte die neuen Namen nennen.
- D1 (Grundsatz lokale Codes) vor D73 und F4.
- D19 hängt mit D4 zusammen (Kardinalität von `pdl1TumorProportionScore`).
- D28 (Phasengrenze der Regime) beeinflusst D30 und die Bestätigungen zu den Kopien.
- Umbenennungen und Verschiebungen (D5, D27, D30) ändern die id nach R9. Danach die Tabelle „Geänderte ids“ in `02-umsetzung.md` nachführen.

### Thema 1: Grundsätze, Diagnostik, Pathologie und TNM (D1–D24)

#### D1 – Komponenten ohne Standardcode (`komponenten-ohne-standardcode`)

- **Gegenprüfung:** geändert (vorher a).
- **Elemente:** `suicidalityAssessment`, `psychiatricConsultation`, `deathRattle`, `depressionScreening` (Whooley-Fragen), `palliativeNeedsAssessmentTreatment` (MIDOS 2); als Grundsatz auch D73 und F4.
- **Frage:** Wie werden Komponenten ohne Standardcode in gemappten Elementen festgelegt? Betroffen sind die Stufen der Suizidalität, die Anlässe des psychiatrischen Konsils, „belastend“ bei Rasselatmung, die beiden Whooley-Fragen und MIDOS 2.
- **Optionen:** a) projekt-lokale Codes, nur in `value_set.notes` und im Mapping; b) Näherungen (PHQ-2-Items, 394685004, midos-midos2) oder nachkoordinierte Ausdrücke; c) im Katalog nur Text, Codes erst in der FHIR-Umsetzung in einem projekteigenen CodeSystem mit URL.
- **Empfehlung:** c). Die Werte stehen schon vollständig in `value_set.notes` bzw. `instruction_de`. Für MIDOS 2 nur den vorhandenen Platzhalter MIDOS2 aus `symptomAssessmentInstrument` nennen, keinen neuen Code. Die Hinweise „lokale Codes bei der Freigabe festlegen“ bzw. „Code offen“ in `suicidalityAssessment`, `psychiatricConsultation` und `deathRattle` umformulieren. Nicht betroffen sind Elemente, die nach R1 schon `code` mit example, lokalen Codes und `no-standard-found` führen (z. B. `performanceStatusLimitationCause`, `prophylacticCranialIrradiationStatus`).
- **Begründung:** Das Schema erlaubt `local-no-standard-binding` nur zusammen mit `no-standard-found`, und Codes nur in `value_set.notes` wären ein verstecktes Pseudo-CodeSystem, das weder `verify-terminology.py` noch `check-duplicates.py` sieht.

#### D2 – Form der Prüfeinträge in den Kopien (`pruefeintraege-einheitliche-form`)

- **Gegenprüfung:** gehalten.
- **Elemente:** alle 40 ursprünglichen Kopien unter `entwuerfe/ergaenzungen/`.
- **Frage:** Die Kopien haben je einen Sammeleintrag in `provenance.verification`. Entwürfe und Bestand führen je Prüfung einen eigenen Eintrag. Welche Form gilt?
- **Optionen:** a) Sammeleintrag nach Prüfart aufteilen; b) belassen; c) Entwürfe auf einen Sammeleintrag umstellen.
- **Empfehlung:** a). Je Kopie zwei Einträge: Terminologie-Prüfung (Umfang `value_set.codings`) und Fundstellen/Zitate (Umfang `evidence.guideline_references`). Das Ergebnis wörtlich aus dem Sammeltext übernehmen; die Beschreibung der Änderung bleibt in `history`.
- **Begründung:** Es ändert sich nur die Form, nicht Inhalt, Version oder id.

#### D3 – Zugriffskonzept für sensible Angaben (`sensible-angaben-zugriff`)

- **Gegenprüfung:** falsch eingestuft (war „bestätigen“).
- **Elemente:** 16 Entwürfe mit dem Hinweis „… vor der Aufnahme festlegen/klären“: `driverAlterationFinding`, `familyHistoryOfCancer`, `genomicNetworkEnrolment`, `molecularActionabilityTier`, `molecularPathologyTesting`, `occupationalCarcinogenExposure`, `occupationalDiseaseSuspicionReport`, `occupationalHistory`, `tumorClonalityAnalysis`, `decisionMakingCapacity`, `illnessDisclosureStatus`, `malignantWoundAssessment`, `preferredPlaceOfCareAndDeath`, `prognosisEstimate`, `treatmentLimitation`, `molecularTumorBoardPresentation`; dazu `00-uebersicht.md`.
- **Frage:** Müssen Einwilligung bzw. Rechtsgrundlage und Zugriffsregeln geklärt sein, bevor Entwürfe mit sensiblen Angaben aufgenommen werden?
- **Optionen:** a) Nein: Aufnahme als Author Draft mit Hinweis in `issues`, Zugriffskonzept vor der produktiven Nutzung; Wortlaut der 16 Hinweise und der Übersicht jetzt angleichen. b) Wie a), Wortlaut erst je Element bei der Freigabe angleichen. c) Ja: Zugriffskonzept vor der Aufnahme (so steht es bisher in `00-uebersicht.md`, in ng4 und in den 16 Entwürfen).
- **Empfehlung:** a). In den 16 Entwürfen „vor der Aufnahme“ durch „vor der produktiven Nutzung“ ersetzen (R10). In `00-uebersicht.md` zwei Stellen entsprechend fassen (Batch 13; Offene Punkte „Zugriffskonzept für die 77 sensiblen Kandidaten“). Den Hinweis in `molecularTumorBoardPresentation` behalten, obwohl der Kandidat nicht als sensibel markiert ist.
- **Begründung:** `docs/methodology.md` löst den Zugriffsschutz in der Architektur, der Katalog ist Author Draft, und der Bestand enthält mit `wishToDie` schon ein sensibles Element mit offenem Zugriffskonzept; bloßes Bestätigen ließe aber den Widerspruch zu 16 Entwürfen und zur Übersicht stehen.

#### D4 – Kardinalität je Operation, Präparat oder Aufklärung (`kardinalitaet-je-operation`)

- **Gegenprüfung:** geändert (auf `tumorCellContent` ausgedehnt).
- **Elemente:** `additionalTumorFoci`, `lymphNodeDissectionExtent`, `tumorRegressionGrade`, `spreadThroughAirSpaces`, `surgeryUrgency`, `secondOpinionInformation`, `histologicGrade`, `tumorCellContent`.
- **Frage:** Diese Entwürfe beziehen sich auf eine Operation, ein Präparat oder eine Aufklärung und haben 0..1. Ihre Sammelelemente und gleichartige Befunde haben 0..*. Gilt die Lesart „0..* je Patient:in“ (R4) auch hier?
- **Optionen:** a) Lesart je Patient:in: alle acht auf 0..*; b) Lesart je Ereignis: 0..1 bleibt, GLOSSARY §21 mit zwei Lesarten; c) unverändert, Lesart offen.
- **Empfehlung:** a) für alle acht. Je ein Hinweis „Lesart der Kardinalität je Operation/Präparat/Aufklärung: GLOSSARY §21, eigene Freigabe offen“ und R10. `pdl1TumorProportionScore` folgt aus D19.
- **Begründung:** Nur diese acht per-procedure- bzw. per-specimen-Entwürfe haben 0..1; Geschwister und Bestand haben 0..*, und der Schritt von 0..1 auf 0..* bricht nichts.

#### D5 – Umbenennung der Ergebnis-Elemente (`ergebnis-elemente-umbenennung`)

- **Gegenprüfung:** geändert (andere Namen).
- **Elemente:** `mediastinalNodalStagingProcedure`, `pleuralEffusionWorkup`.
- **Frage:** Beide Entwürfe führen nur noch ein Ergebnis (je Lymphknotenstation bzw. zytologisch), ihre Namen klingen aber nach dem Verfahren. Umbenennen (neue id nach R9)?
- **Optionen:** a) beide umbenennen nach der Namensgebung des Katalogs für Befunde: `mediastinalLymphNodePathologyFinding` und `pleuralFluidCytologyFinding`; a') beide umbenennen mit „…Result“ (`mediastinalNodalStagingResult`, `pleuralFluidCytologyResult`); b) Namen behalten; c) nur `mediastinalNodalStagingProcedure` umbenennen.
- **Empfehlung:** a). Ablauf nach R9 wie bei `histologicGrade`: Datei, `name` und id neu; uuid und „Kandidat …“ in `origin.description` bleiben; Satz mit der alten id im letzten history-Eintrag. Verweise nachziehen: `related_elements` in `stageIIIAN2Subgroup` und `mediastinalNodalDiseasePattern`; Text in `tissueSamplingProcedure`, `mediastinalLymphNodeImagingFinding`, `metastasisPathologicalConfirmation`, `malignantPleuralEffusion` und `interventionalSymptomProcedure`; „Geänderte ids“ und „Offen“ in `02-umsetzung.md`. Vor D6 und F3 umsetzen.
- **Begründung:** Im Katalog heißen 8 Befund-Elemente „…Finding“, darunter das Schwester-Element `mediastinalLymphNodeImagingFinding`; keines endet auf „…Result“.

#### D6 – Mediastinalbefall nicht doppelt erfassen (`metastase-mediastinum-doppelt`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `metastasisPathologicalConfirmation`, `mediastinalNodalStagingProcedure` (nach D5 umbenannt).
- **Frage:** `metastasisPathologicalConfirmation` erfasst laut Definition auch den mediastinalen Lymphknotenbefall bei Oligometastasierung. Das Ergebnis je Station führt aber das Ergebnis-Element. Wird derselbe Befund doppelt erfasst?
- **Optionen:** a) auf die solitäre Fernmetastase beschränken, Mediastinalbefall nur im Ergebnis-Element; b) unverändert mit Regel; c) Element streichen.
- **Empfehlung:** a). Label, Definition, `instruction_de` und `constraints_de` anpassen, `bodySite` (Lymphknotenstation) im Mapping streichen. Die ESMO-Fundstelle zur Oligometastasierung ohne `quote` (R7) unter `evidence` des Ergebnis-Elements führen (R5). Nach D5 umsetzen.
- **Begründung:** Mediastinaler Lymphknotenbefall ist eine N- und keine M-Kategorie, und nach r3-1 b) liegt das Ergebnis je Station im Ergebnis-Element.

#### D7 – OPS-Kombinationen nach den Deutschen Kodierrichtlinien (`ops-kombinationen-dkr`)

- **Gegenprüfung:** gehalten (Kode für EUS festgelegt).
- **Elemente:** `tissueSamplingProcedure`, `mediastinalNodalStagingProcedure`.
- **Frage:** Die OPS-Kombinationen für EBUS-TBNA, EUS-FNA und Thorakoskopie/Mediastinoskopie sowie die Regel „1-844 nur einmal je Aufenthalt“ sind nicht gegen die DKR geprüft. Wie geht es weiter?
- **Optionen:** a) Prüfergebnis eintragen und den Endoskopie-Kode ergänzen, vor der Freigabe vom Medizincontrolling bestätigen lassen; b) nur das Prüfergebnis eintragen; c) Kombinationen streichen, nur den Leitkode nennen.
- **Empfehlung:** a). EBUS-TBNA = 1-620.- + 1-426.3 + 3-05f. EUS-FNA = 1-630.- (bzw. 1-631.-, wenn bis in den Magen gespiegelt wird) + 1-426.3 + 3-051. Mediastinoskopie bzw. Thorakoskopie = 1-691.1 bzw. 1-691.0 + 1-586.3. Prüfergebnis in `value_set.notes` und `issues` von `tissueSamplingProcedure`; in `mediastinalNodalStagingProcedure.issues[0]` den Zusatz „Deutsche Kodierrichtlinien nicht geprüft“ ersetzen. Kommen 1-630/1-631 als Codings hinzu, `verify-terminology.py` laufen lassen. Die Übertragung aus KDE-149 vor der Freigabe vom Medizincontrolling bzw. einer Kodierfachkraft bestätigen lassen.
- **Begründung:** Nach DKR 2026 (P001, P005 Tab. 1, Anhang C KDE-149) wird eine endosonographisch gesteuerte Punktion mit Endoskopie-, Biopsie- und Endosonographie-Kode verschlüsselt, und OPS 2026 hat keinen eigenen Kode für die endosonographische Biopsie mediastinaler Lymphknoten.

#### D8 – Zweck „Staging“ in der mCODE-Abbildung (`zweck-staging-mcode`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `tissueSamplingProcedure`.
- **Frage:** Der Zweck „Staging“ ist mit 373825000 codiert. Die vorgeschlagene mCODE-Extension ProcedureIntent bindet extensible an ein ValueSet, das nur 261004008 Diagnostic intent enthält. Wie codieren?
- **Optionen:** a) nur 373825000 (nicht konform); b) 261004008 mit zusätzlichem Coding 373825000; c) nur 261004008 (Staging nicht mehr unterscheidbar).
- **Empfehlung:** b). Dient ein Eingriff beiden Zwecken, zwei Zweck-Angaben führen (zwei Instanzen der Extension; im mCODE-Profil CancerRelatedSurgicalProcedure ist sie nur 0..1). `value_set.notes`, den mCODE-Hinweis und den issues-Eintrag zu 373825000 entsprechend fassen.
- **Begründung:** Bei extensible muss ein passender Code aus dem ValueSet stehen, und 261004008 subsumiert 373825000 (TermServ), sodass b) konform ist und Staging unterscheidbar bleibt.

#### D9 – Observation.code des Pleurapunktats (`pleurapunktat-observation-code`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `pleuralEffusionWorkup` (nach D5 umbenannt).
- **Frage:** Welcher Code bezeichnet die Ergebnis-Observation? LOINC 47523-6 „Cytology report of Body fluid Cyto stain“ bezeichnet den Bericht.
- **Optionen:** a) LOINC 55602-7 „Microscopic observation [Identifier] in Pleural fluid by Cyto stain“ mit den Werten 167973009 | 309309002, 47523-6 „Cytology report of Body fluid Cyto stain“ bleibt Berichtscode; b) 47523-6 auch als Observation.code; c) offen lassen.
- **Empfehlung:** a). Danach `verify-terminology.py`; `value_set.notes`, Mapping-Pfad und issues-Eintrag „Codes offen“ anpassen.
- **Begründung:** 55602-7 „Microscopic observation [Identifier] in Pleural fluid by Cyto stain“ ist in LOINC 2.83 aktiv (Klasse CYTO, Pleural fluid, nominale Skala) und passt zu den SNOMED-Befundwerten; b) führte Bericht und Einzelbefund unter demselben Code.

#### D10 – Entlastungspunktion der Pleura (`entlastungspunktion-pleura`)

- **Gegenprüfung:** gehalten (Begründung geändert, zwei Zusätze).
- **Elemente:** `interventionalSymptomProcedure`, `tissueSamplingProcedure`, `pleuralEffusionWorkup`.
- **Frage:** Die therapeutische Entlastungspunktion der Pleura (OPS 8-152.1) erfasst kein Element. Lücke schließen?
- **Optionen:** a) in `interventionalSymptomProcedure` aufnehmen (SNOMED 238354008, OPS 8-152.1, Hinweis DKR P005); b) Lücke in `issues` vermerken; c) für die nächste Quellenrunde vormerken.
- **Empfehlung:** a). Definition und `instruction_de` ergänzen. Grundlage ist Empf. 8.78 (schon Fundstelle des Elements). S3-LL 5.1 Tab. 41 (S. 475, Zeile Pleuraerguss) steht nicht in `kandidaten.json`; sie kommt als Fundort in `issues` oder nach einem Nachtrag in `kandidaten.json` (R7) als Fundstelle. Die Ausschlüsse in `tissueSamplingProcedure` und `pleuralEffusionWorkup` verweisen dann auf `interventionalSymptomProcedure`. Bei der Freigabe klären: diagnostische und therapeutische Punktion in einer Sitzung (Vorschlag: Verfahren in `tissueSamplingProcedure`, Entlastung hier) und ob die passagere Thoraxdrainage (OPS 8-144.0, 8-144.2) hierher gehört.
- **Begründung:** Die Entlastungspunktion ist die häufigste lokale Maßnahme beim Erguss, zwei Entwürfe schließen sie ausdrücklich aus, und die Definition von `interventionalSymptomProcedure` deckt sie ab.

#### D11 – „Zufallsbefund“ als Leitsymptom (`presentingsymptom-zufallsbefund`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `presentingSymptom`.
- **Frage:** Wie wird „Zufallsbefund“ codiert? Ein passendes SNOMED-Konzept gibt es nicht.
- **Optionen:** a) als Text belassen; b) projekt-lokaler Code; c) Postkoordination mit 261087003 Incidental.
- **Empfehlung:** a). Bei der Wiedervorlage der Früherkennung zusammen mit `lungCancerDetectionMode` entscheiden, ob „Zufallsbefund“ dorthin wandert und hier entfällt.
- **Begründung:** „Zufallsbefund“ beschreibt den Entdeckungsweg, kein Symptom, und ein lokaler Code neben 11 Standardcodes widerspräche der Schema-Regel.

#### D12 – Werteliste der Leitsymptome (`presentingsymptom-werteliste`)

- **Gegenprüfung:** geändert (12 statt 6 Codes).
- **Elemente:** `presentingSymptom`.
- **Frage:** Die Werteliste enthält die 9 Symptome aus S3-LL Tab. 18 und „asymptomatisch“. Sollen die übrigen Symptome aus Onkopedia NSCLC Tab. 1 und ICD-10-GM-Symptomcodes dazukommen?
- **Optionen:** a) alle 12 fehlenden Symptome aus Onkopedia Tab. 1 als SNOMED-Codes, ohne ICD-10-GM; a') nur 6 Codes (ursprüngliche Empfehlung); b) bei den 9 Codes bleiben; c) zusätzlich ICD-10-GM Kapitel XVIII.
- **Empfehlung:** a). Heiserkeit 50219008, Dysphagie 40739000, Stridor 70407001, Armschwäche 713512009, blutig tingiertes Sputum 6686005, Kopfschmerz 25064002, Schwindel 404640003, neurologische Ausfälle 264552009, Verwirrtheit 286933003, Krampfanfälle 91175000, Ikterus 18165001, Nachtschweiß 42984000. Mit Verweis ausgenommen: obere Einflussstauung, Horner-Syndrom und supraklavikuläre Lymphknotenschwellung (`initialClinicalEvaluation`) sowie paraneoplastische Syndrome (`paraneoplasticSyndrome`). Danach `verify-terminology.py`; `value_set.notes`, die Zählung in `provenance.verification` und `issues[2]` anpassen.
- **Begründung:** Die ursprüngliche Empfehlung kündigte alle fehlenden Symptome aus Tab. 1 an, nannte aber nur 6; alle 12 Codes sind in SNOMED CT 20260701 aktiv.

#### D13 – Berufliche Exposition: eigenes Element oder Komponente (`berufliche-exposition-zuschnitt`)

- **Gegenprüfung:** geändert (vorher a).
- **Elemente:** `occupationalCarcinogenExposure`, `occupationalHistory`, `occupationalDiseaseSuspicionReport`.
- **Frage:** Bleibt `occupationalCarcinogenExposure` ein eigenes Element? Nach R6 gibt es ein eigenes Element nur für ein Register- oder Indikatorfeld.
- **Optionen:** a) eigenes Element als ausdrückliche Ausnahme von R6 (Empf. 3.1 nennt berufliche Noxen neben Rauchen und Familienanamnese als Risikofaktor); b) Komponente „Arbeitsstoff (Noxe)“ von `occupationalHistory`, das je Tätigkeitsabschnitt strukturiert wird; c) Komponente von `occupationalDiseaseSuspicionReport`.
- **Empfehlung:** b). Mitgehen: die 14 Substanzcodes, die BK-Zuordnung nach Tab. 10 als Text, die Fundstellen (Tab. 10, Kap. 6.2, Onkopedia Kap. 2.4) und die offenen Hinweise zu Codes. `occupationalHistory` wird je Tätigkeitsabschnitt geführt (effectivePeriod; Komponenten Tätigkeit, Branche, Arbeitsstoffe); damit ist dort der Punkt „Struktur offen“ entschieden. Die BK-Nummer bleibt in `occupationalDiseaseSuspicionReport`. `occupationalCarcinogenExposure` bei der Freigabe als „aufgegangen in occupationalHistory“ markieren.
- **Begründung:** Kein Register- oder Indikatorfeld braucht die Noxe einzeln (oBDS 3.1.0, QI und DKG-Kennzahlen ohne Treffer), und der Formtext F 6000 (geprüft nur Fassung 07/17, nicht 04/24) fragt Einwirkungen zusammen mit Tätigkeit und Dauer ab, also den Inhalt von `occupationalHistory`.

#### D14 – QI 8 und QI 15 beim SCLC-Ausbreitungsstadium (`sclc-extent-qi`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `sclcDiseaseExtent`, `clinicalTnmClassification`.
- **Frage:** Die Definition nennt die Nenner von QI 8 und QI 15, unter `evidence` fehlen sie. Ergänzen oder streichen?
- **Optionen:** a) QI 8 und QI 15 unter `evidence`, Priorität B → A; b) QI-Satz streichen, Hinweis auf Ableitung aus cTNM, Priorität bleibt B.
- **Empfehlung:** b). `issues[2]` („vor Aufnahme zu ergänzen“) ersetzen: QI 8 und QI 15 legen ihre Nenner über TNM fest (T3-4 N0-1 bzw. T1-4 N2-3 M0; „Limited disease“ nur als Klammerzusatz) und sind aus `clinicalTnmClassification` ableitbar.
- **Begründung:** Am Text der S3-LL 5.1 geprüft (Tab. 45, S. 507 und S. 513); mit a) hinge am Element eine Pflicht, die an der TNM-Klassifikation hängt.

#### D15 – Datentyp der ECOG-Elemente (`ecog-datentyp-unbekannt`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `ecogPerformanceStatusDiagnostics`, Kopien `ecogPerformanceStatus` und `ecogPerformanceStatusSurveillance`.
- **Frage:** Alle drei führen eine Ganzzahl 0–4. oBDS-Feld 12.1 und das MII-Profil erwarten 0–4 und „U“. Welcher Datentyp?
- **Optionen:** a) Ganzzahl mit Exportregel; b) alle drei CodeableConcept required (für die zwei Bestandselemente brechend); c) nur das Diagnostik-Element auf Codes.
- **Empfehlung:** a). Exportregel: Wert n → Code „n“; kein Wert erhoben → „U“ (oBDS) bzw. U der MII-Werteliste. Die offenen Punkte zum Datentyp in allen drei Dateien durch diese Regel ersetzen.
- **Begründung:** Der oBDS-Typ ist eine Aufzählung von Zeichenketten, die die Regel eindeutig erzeugt, ein Umstieg wäre für den Bestand brechend, und bei G1 müssen alle drei gleich modelliert sein.

#### D16 – Onkopedia NSCLC Kap. 5.6 beim ECOG der Erstdiagnose (`ecog-onkopedia-kap-5-6`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `ecogPerformanceStatusDiagnostics`.
- **Frage:** Kap. 5.6 steht nur in `issues`, weil der Entwurf schon 8 Fundstellen hat. Soll es eine Hintergrund-Fundstelle ersetzen?
- **Optionen:** a) belassen; b) statt S3-LL Kap. 6.2 mit Tab. 19; c) statt Empf. 8.34.
- **Empfehlung:** a).
- **Begründung:** Kap. 5.6 beschreibt nur die Praxis ohne Empfehlungsgrad und ist im G1-Element `ecogPerformanceStatus` schon mit Zitat belegt; Tab. 19 definiert die Skala, auf die sich der Wert bezieht.

#### D17 – Fundstelle für das Biopsiematerial (`pathologySpecimen-fundstelle`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `pathologySpecimen`; `kandidaten.json`.
- **Frage:** Nach der Beschränkung auf Biopsie und Zytologie ist die einzige Fundstelle die Einleitung zu Kap. 19.1. Reicht das für Priorität A?
- **Optionen:** a) Zeile „Makroskopie“ der Tab. 46 nachextrahieren und als Fundstelle führen, A bleibt; b) mit der Einleitung freigeben; c) Element zurückstellen.
- **Empfehlung:** a). Zuerst in `kandidaten.json` beim Kandidaten `pathologySpecimen` nachtragen (R7): S3-LL Lungenkarzinom 5.1, Kap. 19.1, Tab. 46 (Stand 03/2025), Zeile „Makroskopie“, S. 514, Zitat „Anzahl, Größe und Lokalisation der Bioptate“; `duty_basis` um „S3 LK Template Tab. 46“ ergänzen. Danach im Entwurf unter `evidence` führen, den Prüfhinweis in `issues[3]` streichen, Fundstellenzahl in `provenance.verification` 1 → 2, R10.
- **Begründung:** Tab. 46 (Biopsie-Template) führt genau diese Angabe, und die Prioritätsregel zählt die Templates Tab. 46/47 als Pflicht.

#### D18 – Grading an Biopsie und Zytologie (`grading-biopsie`)

- **Gegenprüfung:** gehalten (der Integrationsschritt hatte b empfohlen).
- **Elemente:** `histologicGrade`, `structuredPathologyReport`, neuer Entwurf `histologicGradeDiagnostics`.
- **Frage:** Seit `histologicGrade` in treatment liegt und nur das Resektat betrifft, erfasst kein Element das Grading an Biopsie oder Zytologie. Eigenes Element in diagnostics?
- **Optionen:** a) G1-Element `histologicGradeDiagnostics` als Teil von `structuredPathologyReport`, Grundlage oBDS Feld 6.6; b) kein Element; c) `histologicGrade` wieder für beide Phasen.
- **Empfehlung:** a). `isPartOf structuredPathologyReport` mit `hasPart` zurück. Die Feldfundstelle oBDS 3.1.0 Feld 6.6 zuerst in `kandidaten.json` nachtragen (R7). Werte wie `histologicGrade`, einschließlich GX und „nicht zutreffend“. Hinweis: Tab. 46 nennt kein Grading, und das WHO-Grading am Biopsat ist nur eingeschränkt möglich (GX zulässig). Empf. 6.55 ist nicht die Grundlage (nur Resektat). In `histologicGrade.issues[0]` den G1-Satz setzen und `structuredPathologyReport.issues[5]` anpassen.
- **Begründung:** Im oBDS 3.1.0 ist Grading in jeder gemeldeten Histologie Pflicht (1..1), auch nach Biopsie, sodass für alle per Biopsie gesicherten Fälle sonst ein Element für ein Pflichtfeld fehlt.

#### D19 – PD-L1 und molekulare Befunde am Resektat (`biomarker-am-resektat`)

- **Gegenprüfung:** geändert (Kardinalität ergänzt).
- **Elemente:** `resectionPathologyReport`, `driverAlterationFinding`, `pdl1TumorProportionScore`, `structuredPathologyReport`.
- **Frage:** Werden PD-L1 und molekulare Befunde am Resektat (Stadium IB–IIIA) Teile von `resectionPathologyReport`?
- **Optionen:** a) `hasPart` auf die beiden diagnostics-Entwürfe, `isPartOf` zurück, dazu `pdl1TumorProportionScore` auf 0..*; b) G1-Elemente in treatment; c) nur Hinweis.
- **Empfehlung:** a), vollständig. `hasPart` auf `mihub.lung.diagnostics.driverAlterationFinding.v0.1` und `mihub.lung.diagnostics.pdl1TumorProportionScore.v0.1`, dort je ein zweites `isPartOf` zurück. `pdl1TumorProportionScore` von 0..1 auf 0..* (Lesart je Patient:in), Auslöser um „nach Tumorresektion im Stadium IB–IIIA (S3-LL Tab. 47)“ ergänzen, `frequency_pattern` per-specimen. Offene Hinweise in beiden Berichten schließen. `molecularPathologyTesting` bleibt ohne Teil-Beziehung.
- **Begründung:** Tab. 47 (S. 517) nennt EGFR/ALK und PD-L1 nach Resektion im Stadium IB–IIIA, Tab. 46 PD-L1 schon an der Biopsie; mit 0..1 wäre der zweite PD-L1-Wert nicht erfassbar.

#### D20 – R-Klassifikation im Resektat-Bericht (`resektatbericht-r-klassifikation`)

- **Gegenprüfung:** geändert (ergänzt).
- **Elemente:** `resectionPathologyReport`, `residualTumorClassification`, `lymphovascularPerineuralInvasion`.
- **Frage:** Werden R-Klassifikation und L/V/Pn Teile des Resektat-Berichts?
- **Optionen:** a) R-Klassifikation als Teil, L/V/Pn bleiben Teil von pTNM; dazu `dependsOn lungResectionProcedure` und Hinweis zur Gesamtbeurteilung; b) beide direkt als Teile; c) keine Verknüpfung.
- **Empfehlung:** a). `residualTumorClassification` bekommt `isPartOf mihub.lung.treatment.resectionPathologyReport.v0.1`, der Bericht `hasPart` zurück. Die `dependsOn` auf `resectionMarginDistance` und `lymphNodeDissectionExtent` bleiben; neu `dependsOn mihub.lung.treatment.lungResectionProcedure.v0.1`. In `issues`: Teil des Berichts ist die lokale R-Klassifikation (Tab. 47; oBDS Pathologie/Lokale_Beurteilung_Residualstatus); Gesamtbeurteilung (oBDS 10.2, nur OP-Meldung) und R2 (Angabe der Operateur:in) kommen aus der Operation. Offenen Punkt im Bericht schließen.
- **Begründung:** Im oBDS gibt es lokale und Gesamtbeurteilung nur in der OP-Meldung, in der Pathologiemeldung nur die lokale, sodass ein reines `isPartOf` auf den Pathologiebericht das Element nur teilweise abbildet.

#### D21 – STAS und ESCAT (`nur-internationale-grundlage`)

- **Gegenprüfung:** geändert (vorher b).
- **Elemente:** `spreadThroughAirSpaces`, `molecularActionabilityTier`, `resectionPathologyReport`; `kandidaten.json`.
- **Frage:** Werden STAS und die ESCAT-Stufe aufgenommen, obwohl sie sich nur auf internationale Quellen zu stützen schienen?
- **Optionen:** a) STAS aufnehmen (Priorität B, Teil von `resectionPathologyReport`) mit der deutschen Fundstelle S3-LL 5.1 Kap. 8.3.2, ESCAT zurückstellen; b) beide zurückstellen; c) STAS nur als Komponente des Berichts, ESCAT zurückstellen.
- **Empfehlung:** a). Die Fundstelle S3-LL Lungenkarzinom 5.1, Kap. 8.3.2, Hintergrund, S. 217 zuerst wörtlich in `kandidaten.json` nachtragen (R7), dann unter `evidence` vor ESMO und IASLC führen; `hasPart` im Bericht bleibt. `molecularActionabilityTier` zurückstellen und in der Freigabe markieren: keine deutsche Quelle, und die Wahl der ESCAT-Fassung braucht eine eigene Zustimmung (AGENTS.md Regel 2).
- **Begründung:** Die S3-LL 5.1 nennt STAS als Parameter für die Entscheidung über eine sublobäre Resektion (der Hinweis in `spreadThroughAirSpaces.issues[0]` ist schon berichtigt), für ESCAT fehlt dagegen jede deutsche Quelle.

#### D22 – m-Symbol in cTNM und pTNM (`tnm-m-symbol`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `pathologicalTnmClassification`, `clinicalTnmClassification`.
- **Frage:** R2 nennt als Zusätze nur y, r und a. cTNM führt zusätzlich das m-Symbol (LOINC 42030-7 „Multiple tumors reported as single primary Cancer“, oBDS 8.10), pTNM nicht. Wie einheitlich modellieren?
- **Optionen:** a) in beiden führen; b) in beiden streichen; c) unverändert.
- **Empfehlung:** a). In pTNM: Coding LOINC 42030-7 „Multiple tumors reported as single primary Cancer“; `definition_de` „… a (Autopsie) und m (multiple Tumoren)“; `instruction_de` „bei multiplen Primärtumoren mit m“; oBDS-Pfad m_Symbol (8.10); im MII-Mapping `hasMember` um `mii-pr-onko-tnm-m-symbol` erweitern. In beiden Elementen die Werteliste `https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/ValueSet/mii-vs-onko-tnm-m-symbol` ((m), (2)–(10)) in `value_set.notes` nennen; optional Hinweis, dass das oBDS-Muster weitere Varianten zulässt. Danach `verify-terminology.py`, R10. Die Kurzfassung von R2 auf „Zusätze (y, r, a, m)“ klarstellen.
- **Begründung:** Im oBDS 3.1.0 nutzen cTNM und pTNM denselben `TNM_Typ` mit `m_Symbol`, und MII 2026.0.3 führt das m-Symbol in der TNM-Klammer; c) bräche die gleiche Modellierung.

#### D23 – a-Symbol in pTNM (`ptnm-a-symbol-definition`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `pathologicalTnmClassification`.
- **Frage:** Der Zusatz a (Autopsie) passt nicht zur Phase treatment; die Definition sagt deshalb „in der Regel am Resektionspräparat“. Wie verfahren?
- **Optionen:** a) Zusatz a und „in der Regel“ behalten, Hinweis in `issues`; b) zurück auf „am Resektionspräparat“; c) Zusatz a streichen.
- **Empfehlung:** a). Hinweis in `issues` mit drei Punkten: Die Klassifikation nach Autopsie liegt außerhalb der Phase treatment, des Auslösers und von `resectionPathologyReport`. Der Zusatz bleibt nach R2 (oBDS a_Symbol 8.5; MII LOINC 101660-9 „Cancer staging during autopsy“, SNOMED 421426001). „In der Regel“, weil pTNM auch an einer Biopsie (z. B. pM1 an einer Metastase) und rpTNM am Rezidivgewebe vergeben werden kann.
- **Begründung:** R2 nennt die Zusätze für cTNM und pTNM gleich; b) widerspräche dem eigenen a-Symbol, c) der Regel der Maintainer:in.

#### D24 – Werte für L, V und Pn (`lvpn-werte-mii`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `lymphovascularPerineuralInvasion`.
- **Frage:** L, V und Pn führen SNOMED-Werte im Element (`code`, required); pTNM bezieht seine Werte aus MII-Wertelisten. Gleich behandeln?
- **Optionen:** a) wie pTNM; b) unverändert.
- **Empfehlung:** a). `datatype` CodeableConcept mit extensible (R1). In `value_set.codings` nur 395715009, 371493002, 371513001. `value_set.notes` nennt `mii-vs-onko-tnm-l-kategorie-werte`, `-v-kategorie-werte`, `-pn-kategorie-werte` und das CodeSystem `https://www.uicc.org/resources/tnm`. Die 10 entfernten SNOMED-Wertcodes in `issues`, mit dem Hinweis, dass die MII-ConceptMaps sie als „unmatched“ führen. Die Mappings für V und Pn bekommen wie L den Zusatz Observation.method (TNM-Version). Der LV-Hinweis bleibt. R10, `verify-terminology.py`.
- **Begründung:** Die MII-Profile für L, V und Pn binden den Wert required an UICC-Codes, und die SNOMED-Werte haben keine von der MII gestützte Äquivalenz.

### Thema 2: Therapie, Nebenwirkungen und Verlauf unter Therapie (D25–D53)

#### D25 – Operabilität nach neoadjuvanter Therapie (`postinduction-operabilitaet`)

- **Gegenprüfung:** geändert (ergänzt).
- **Elemente:** `postInductionRestaging`, `operabilityAssessment`.
- **Frage:** `operabilityAssessment` ist Teil von zwei Sammelelementen (`tumorBoardDecision` und `postInductionRestaging`). Soll das so bleiben?
- **Optionen:** a) beide Teilbeziehungen behalten; b) in `postInductionRestaging` `hasPart` durch `dependsOn operabilityAssessment` ersetzen, `isPartOf postInductionRestaging` streichen; c) Beziehung ganz streichen.
- **Empfehlung:** b), mit Zusätzen. `definition_de` von `postInductionRestaging` verweist für die erneute Prüfung der funktionellen Operabilität (Empf. 8.31) auf `operabilityAssessment`. In `operabilityAssessment` Empf. 8.31 als Fundstelle ergänzen (Kap. 8.5.1, S. 234, EK, Zitat wortgleich aus `kandidaten.json`), in `instruction_de` neben Empf. 8.24 nennen, Prüfeintrag 7 → 8 Fundstellen. Dort den Hinweis zu `isPartOf postInductionRestaging` streichen; `isPartOf tumorBoardDecision` bleibt. R10 in beiden Dateien. Die Richtung von `dependsOn` nicht umkehren.
- **Begründung:** Nach Empf. 8.26 legt das Tumorboard die Operabilität fest, und ohne die neue Fundstelle stünde Empf. 8.31, die CT und Operabilitätsprüfung in einem Satz verlangt, nur noch im CT-Element.

#### D26 – oBDS 19.2 „Abweichung auf Wunsch der Patient:in“ (`obds-19-2-ableitung`)

- **Gegenprüfung:** geändert (Regel vervollständigt).
- **Elemente:** `tumorBoardRecommendationDeviation`, `tumorBoardGuidelineDeviation`.
- **Frage:** Feld 19.2 (J/N/U) hat kein eigenes Element; es wird aus `tumorBoardRecommendationDeviation` abgeleitet. `tumorBoardGuidelineDeviation` bildet es „nur teilweise“ ab. Aus welchem Element wird das Feld befüllt?
- **Optionen:** a) nur aus `tumorBoardRecommendationDeviation`, mit vollständiger Regel; das 19.2-Mapping in `tumorBoardGuidelineDeviation` streichen; b) beide Mappings unverändert; c) eigenes Element.
- **Empfehlung:** a). Regel in `value_set.notes`: J bei „ja“ mit Grund 15635006; N bei „nein“ oder „ja“ mit anderem Grund; U bei „unbekannt“, bei „ja“ ohne Grund und wenn zur gemeldeten Therapieempfehlung kein Eintrag vorliegt. Soll der Normalfall N sein, muss `instruction_de` je gemeldeter Empfehlung einen Eintrag „nein“ verlangen; das bei der Freigabe festlegen. In `tumorBoardGuidelineDeviation` den oBDS-Eintrag 19.2 und den MII-Pfad `CarePlan.activity:obds.detail.statusReason` streichen (`CarePlan.note` bleibt), „kein Ziel in oBDS 3.1.0“ in den Notizen festhalten, den letzten Satz der `value_set.notes` berichtigen. Freigabe-Hinweis schließen, R10 in beiden Dateien.
- **Begründung:** Feld 19.2 und das MII-Element statusReason betreffen die Abweichung von der Konferenzempfehlung, nicht von der Leitlinie, und im XSD 3.1.0 ist das Feld je gemeldeter Therapieempfehlung Pflicht, sodass der Fall „kein Eintrag“ eine Regel braucht.

#### D27 – Umbenennung in `centreCaseStatus` (`zentrumsfall-umbenennung`)

- **Gegenprüfung:** gehalten (der Integrationsschritt hatte b empfohlen).
- **Elemente:** `certifiedCentreCare`, `clinicalTrialParticipation`.
- **Frage:** Soll `certifiedCentreCare` in `centreCaseStatus` umbenannt werden?
- **Optionen:** a) umbenennen (neue id `mihub.lung.treatment.centreCaseStatus.v0.1`); b) Namen behalten, nur das Label zuschneiden; c) unverändert.
- **Empfehlung:** a). Datei, `name` und id neu; uuid und „Kandidat certifiedCentreCare“ in `origin.description` bleiben (R9). `label_de` und `definition_de` auf den Zentrumsfall-Status nach oBDS 2.1 zuschneiden, die Einrichtung als Komponente (Empf. 8.76 bleibt deren Fundstelle). Hinweis „Umbenennung zu entscheiden“ schließen, Text zu DKG-Kennzahl 7 in `clinicalTrialParticipation.issues` anpassen, history-Satz nach R9, „Geänderte ids“ und „Offen“ in `02-umsetzung.md`.
- **Begründung:** Der Wert ist nur oBDS Zertifizierung_Typ (Grundlage der DKG-Kennzahl 1a), und der Name legt ein Ja/Nein „im Zentrum behandelt“ nahe, das das Element nicht erfasst.

#### D28 – Phasengrenze der Systemtherapie-Regime (`regime-phasengrenze`)

- **Gegenprüfung:** geändert (nur mit vollständiger Umsetzung).
- **Elemente:** `systemicTherapyRegimenTreatment`, Kopie `systemicTherapyRegimen`.
- **Frage:** Wo endet die palliative Erstlinie (und die Erhaltung im Stadium IV) in treatment, wo beginnt surveillance? Sonst steht dasselbe Regime in beiden G1-Elementen.
- **Optionen:** a) jedes Regime einmal, in der Phase seines Beginns, vollständig umgesetzt (Kopie eingrenzen, Fundstellen nach R5, Version 0.2.0/id v0.2, eigene Freigabe); b) Grenze bei der ersten Verlaufsbeurteilung: Kopie behält ihre Definition, nur Auslöser präzisieren, Zählregel „begonnene Therapien nur aus dem treatment-Element“; c) palliative Erstlinie ganz in surveillance.
- **Empfehlung:** a), aber nur vollständig. (1) In der Kopie `definition_de` und `care_process.trigger` auf Regime eingrenzen, die nach der Therapiephase beginnen (Folgelinien, Rezidivtherapie und deren Erhaltung). (2) Fundstellen zu Erstlinie und Konsolidierung nach R5 mit Fundort in `issues`: QI 3, 13, 14, 16, KN 28 (2026/2027), Empf. 9.19 und 8.98, Onkopedia SCLC 6.1.1.2.1 und 6.1.1.4.1.6; Empf. 9.20 vorher prüfen. (3) Bedeutungsänderung eines veröffentlichten Elements: 0.2.0/v0.2; Verweise auf `systemicTherapyRegimen.v0.1` nachziehen (`therapyLineNumber`, `postInductionEvaluationDate`, `currentMedicationPlan`, `cancerTreatmentHistory`, Entwürfe `thromboembolismProphylaxis` und `systemicTherapyRegimenTreatment`). Satz in `constraints_de` beider Elemente, offenen Punkt im Entwurf schließen. Ohne brechende Änderung bleibt nur b).
- **Begründung:** Definition, Auslöser und fast alle am 2026-12-04 ergänzten Fundstellen der Kopie betreffen Regime, die nach a) im treatment-Element stehen, sodass ein Satz in `constraints_de` allein einen Widerspruch hinterließe.

#### D29 – Systemtherapie kurativ ohne Operation (`setting-kurativ-ohne-operation`)

- **Gegenprüfung:** geändert (vorher b).
- **Elemente:** `systemicTherapySetting`, `systemicTherapyRegimenTreatment`.
- **Frage:** Es fehlt ein Wert für die Chemotherapie einer definitiven Radiochemotherapie (kurativ ohne Bezug zur Operation; oBDS Stellung_OP O).
- **Optionen:** a) 373808002 ergänzen; b) Exportregel ohne Wert (nur Stellung O; Intention aus `treatmentIntent`, dann im MII-Mapping nennen); b') wie b), dazu 363676003 streichen und die Intention ganz aus `treatmentIntent`.
- **Empfehlung:** a). 373808002 Curative - procedure intent als Wert „kurativ ohne Bezug zur Operation“, Gegenstück zum vorhandenen 363676003. Export: Stellung_OP O und Intention K. Definition und Hinweis um die Chemotherapie der definitiven Radiochemotherapie erweitern. Im MII-Mapping das ValueSet auf den Canonical `…/ValueSet/mii-vs-systemische-therapie-stellungzurop` berichtigen. Offenen Punkt in `systemicTherapyRegimenTreatment` schließen, `verify-terminology.py`.
- **Begründung:** Das MII-Profil verlangt die Intention (1..1), das Mapping holt sie aus diesem Element, und die MII-ConceptMap bildet K gleichwertig auf 373808002 ab; b) lieferte nur Stellung O und müsste die Intention aus dem primarycare-Element `treatmentIntent` holen.

#### D30 – Phase der Thromboembolieprophylaxe (`thromboembolie-phase-verweise`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `thromboembolismProphylaxis`, `systemicTherapyRegimen`, `systemicTherapyRegimenTreatment`.
- **Frage:** Das Element liegt in surveillance und hängt an beiden Regime-Elementen. Auslöser ist der Beginn einer zielgerichteten Therapie, meist in der Erstlinie. Bleiben Phase und Verweise so?
- **Optionen:** in surveillance mit beiden `dependsOn`; nach treatment verschieben (neue id); in surveillance nur mit `dependsOn` auf das surveillance-Regime.
- **Empfehlung:** Nach treatment verschieben: id `mihub.lung.treatment.thromboembolismProphylaxis.v0.1` (R9; origin behält den Kandidatennamen; uuid wie bei `histologicGrade`), Datei nach `entwuerfe/neu/treatment/`, nur `dependsOn systemicTherapyRegimenTreatment`, den Hinweis zum surveillance-Regime streichen, R10, Ordnerzahlen und den Satz in `02-umsetzung.md` anpassen. Zusätzlich: `constraints_de` auf `adverseEventCtcaeTreatment` statt `adverseEventCtcae` umstellen; Auslöser als „Nachweis einer ROS1-Fusion bei der Therapieplanung bzw. vor Beginn von Amivantamab + Lazertinib“ fassen; `dependsOn driverAlterationFinding` prüfen. Ein G1-Gegenstück für spätere Linien erst bei Bedarf (r4-10).
- **Begründung:** Die Phase treatment umfasst laut Schema die Supportivtherapie, und Empf. 8.140 knüpft das Risiko bei ROS1 an die Fusion, nicht an die zielgerichtete Therapie.

#### D31 – Radiotherapie ohne Chemotherapie (`radiochemo-ohne-chemotherapie`)

- **Gegenprüfung:** gehalten (ein Hinweis für die Freigabe sprach für einen lokalen Code).
- **Elemente:** `chemoradiotherapySequence`.
- **Frage:** Der Wert „ohne Chemotherapie“ (alleinige Strahlentherapie) hat keinen Code. Wie abbilden?
- **Optionen:** Text ohne Code; lokaler Code; 1287742003 Radiotherapy; Wert streichen und ableiten.
- **Empfehlung:** Text ohne Code mit festem Wortlaut `CodeableConcept.text` „ohne Chemotherapie (alleinige Strahlentherapie)“ in `instruction_de` und `value_set.notes`. In `value_set.notes` den Satzteil „bis ein lokaler Code oder die Ableitung festgelegt ist“ durch diese Festlegung ersetzen. Im oBDS-Mapping: Der Textwert wird wie 1148692008 auf RCN abgebildet. R10.
- **Begründung:** R1 sieht für Code-Lücken CodeableConcept mit extensible vor, ein lokaler Code verlangte im gemappten Element den falschen Status `no-standard-found`, und 1287742003 umfasst auch die Radiochemotherapie.

#### D32 – Abschluss der lokalen Therapie (`local-therapy-end`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `localTherapyCompletionDate`, `systemicTherapyPeriod`, `systemicTherapySetting`.
- **Frage:** Zählt eine adjuvante Systemtherapie oder Konsolidierung (z. B. Durvalumab) zum Abschlussdatum? Davon hängen die Nachsorgefristen ab.
- **Optionen:** a) nur die lokale bzw. lokal ablative Therapie; b) Ende der gesamten Primärtherapie; c) beide Daten getrennt.
- **Empfehlung:** a). (1) In `definition_de` bzw. `constraints_de`: adjuvante Systemtherapie und Konsolidierung zählen nicht; ihr Ende steht in `systemicTherapyPeriod`, die Stellung in `systemicTherapySetting`; ein Intervallbeginn nach Empf. 16.7 wird dort abgeleitet (Auswertungsschicht, Entscheidung 15). (2) `label_de` und `instruction_de` auf die lokalen Therapien eingrenzen: Operation, Bestrahlung einschließlich PCI, Radiochemotherapie. (3) Bei Radiochemotherapie gilt der letzte Bestrahlungstag (Empf. 16.5). (4) `issues[3]` schließen, R10.
- **Begründung:** Empf. 16.4 und 16.5 knüpfen die Vorstellung binnen 8 Wochen an den Abschluss der lokalen Therapie bzw. der Strahlentherapie, während Label und Anleitung bisher von „multimodaler“ Therapie sprechen.

#### D33 – Lokal ablative Therapie beim SCLC (`lokalablativ-sclc-fundstelle`)

- **Gegenprüfung:** geändert (Zitat und weitere Fundstellen).
- **Elemente:** `localAblativeTherapyOfMetastases`.
- **Frage:** Gilt das Element auch für das SCLC? Die bisher einzige SCLC-Fundstelle steht als ausgeschlossener Fall in `issues`.
- **Optionen:** a) `tumor_entity` auf NSCLC beschränken; b) SCLC behalten, mit Fundstellen.
- **Empfehlung:** b), mit drei Fundstellen. (1) S3-LL 5.1 Statement 9.30, Kap. 9.6.3.2, S. 444, EK, mit Zitat des ersten Satzes (steht wörtlich in `kandidaten.json`, Kandidat `brainMetastasisStatus`). (2) Onkopedia SCLC (Stand August 2026) Kap. 8.4.2, Sätze 4 und 5, Druckfassung S. 39, ohne Zitat. (3) Onkopedia SCLC Kap. 6.1.2.2, erster Absatz, Sätze 1–2, S. 28, ohne Zitat. Im letzten `issues`-Punkt nur den Prüfsatz streichen; der Hinweis auf die verschobene Fundstelle zur Ganzhirnbestrahlung bleibt. `provenance.verification` auf 7 Fundstellen, davon 5 mit Zitat; R10.
- **Begründung:** Statement 9.30 belegt die Bestrahlung einzelner Hirnmetastasen beim SCLC und Kap. 6.1.2.2 die Resektion einer solitären Nebennierenmetastase, also gerade die Operation, wegen der das Element nach r4-5 bleibt.

#### D34 – Verfahrenscode bei Bestrahlung von Metastasen (`lokalablativ-verfahrenscode-bestrahlung`)

- **Gegenprüfung:** geändert (vorher Option 2).
- **Elemente:** `localAblativeTherapyOfMetastases`, `radiotherapyTechnique`, `radiotherapyCourse`.
- **Frage:** Soll das Element bei Bestrahlung weiter eigene Verfahrenscodes führen (395096001, 115959002), obwohl die Technik in `radiotherapyTechnique` steht?
- **Optionen:** 1) Codes behalten, Konsistenzregel; 2) bei Bestrahlung nur Anlass und Verweis, Strahlentherapie-Codes streichen; 3) allgemeiner Wert „Bestrahlung“ 1287742003.
- **Empfehlung:** 3). Werteliste: Resektion 703467000, Bestrahlung 1287742003, sonstige Ablation 716009005. Technik nur in `radiotherapyTechnique`; Zielgebiet, Beginn und Ende nur in `radiotherapyCourse` (`dependsOn`). `definition_de`, `instruction_de`, `value_set.notes` und das fhir-r4-base-Mapping anpassen, `provenance.verification` auf 3 Codes, `verify-terminology.py`, R10.
- **Begründung:** Mit Option 2 hätte das Element bei der häufigsten lokal ablativen Therapie (SBRT) keinen Wert, obwohl Procedure.code 1..1 ist; 1287742003 ist aktiv, umfasst beide Codes und wird im Bestand schon genutzt.

#### D35 – Prüfung der palliativen Bestrahlung (`palliative-bestrahlung-pruefung`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `palliativeRadiotherapyIndicationReview`, `radiotherapyCourse`.
- **Frage:** Wird der Entwurf aufgenommen? Empf. 9.32 verlangt die Prüfung, nicht deren Dokumentation.
- **Optionen:** a) wie entworfen (treatment); b) in surveillance (neue id); c) nicht aufnehmen, Fundstelle in `radiotherapyCourse.issues`.
- **Empfehlung:** c). Empf. 9.32 (S3-LL 5.1, Kap. 9.6.3.4, S. 446, EK) nach R5 mit Fundort in `issues` von `radiotherapyCourse`. Im Entwurf vermerken, dass er nicht zur Aufnahme empfohlen ist, und ihn in die Liste der nicht empfohlenen Entwürfe aufnehmen. Wird er doch aufgenommen: b) mit id `mihub.lung.surveillance.palliativeRadiotherapyIndicationReview.v0.1` und getrennter Werteliste (708538000/428119001 als Wert, 1344958001 nur als Gegenstand).
- **Begründung:** Es gibt keine Dokumentationspflicht und kein Feld in QI, oBDS, MII oder DKG, und eine durchgeführte Bestrahlung steht ohnehin in `radiotherapyCourse`.

#### D36 – Emetogene Risikogruppe (`emetogenes-risiko-erfassen-ableiten`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `emetogenicRiskLevel`, `systemicTherapyRegimenTreatment`.
- **Frage:** Wird die Risikogruppe erfasst oder aus dem Regime abgeleitet?
- **Optionen:** erfassen; ableiten und das Element nicht aufnehmen.
- **Empfehlung:** Erfassen. `issues[0]`: erfasst; Vorbelegung aus dem Regime nach Tab. 16 (parenteral, S. 122) und Tab. 17 (oral, S. 124) der S3-LL Supportive Therapie 2.1 möglich. R10.
- **Begründung:** `systemicTherapyRegimenTreatment` führt nur ATC und kennt weder Applikationsweg noch Dosis, die die Risikogruppe bestimmen (z. B. Vinorelbin i. v. minimal, oral hoch/moderat; Carboplatin ab AUC ≥ 4).

#### D37 – CTCAE-Grad in der Therapiephase (`ue-grad-eigenes-element`)

- **Gegenprüfung:** geändert (Werte „keine“ und „unbekannt“ ergänzt).
- **Elemente:** `adverseEventCtcaeTreatment`, `adverseEventCtcaeGrade`.
- **Frage:** Eigenes Grad-Element in treatment oder Komponente des Ereignisses?
- **Optionen:** a) Komponente, ergänzt um K und U je Therapie; b) eigenes Element; c) Bestandselement anhängen.
- **Empfehlung:** a). Die Grad-Komponente um K keine (260413007 None) und U unbekannt (261665006 Unknown) erweitern. `instruction_de`: Je Therapie (suspectEntity) werden entweder die Ereignisse oder eine Angabe mit Grad K bzw. U erfasst; der Höchstgrad ≤ 2 wird je Meldung abgeleitet. Danach `issues[1]` schließen: oBDS 15.1 (Grad_maximal2_oder_unbekannt) und KN 29 werden aus der Komponente abgeleitet.
- **Begründung:** Im oBDS 3.1.0 ist der Nebenwirkungsblock in jeder Therapiemeldung Pflicht (Höchstgrad K/1/2/U oder Einzelereignisse), und ein Element mit Grad 1–5 kann „keine“ und „unbekannt“ nicht unterscheiden.

#### D38 – Terminologie der Ereignisart (`ue-meddra-fuehrend`)

- **Gegenprüfung:** geändert (keine MedDRA-Pflicht).
- **Elemente:** `adverseEventCtcaeTreatment`, `extravasationEvent`.
- **Frage:** Welche Terminologie trägt die Art des Ereignisses? Der Entwurf mischt 2 MedDRA- und 4 SNOMED-Codes; MedDRA ist am MII TermServ nicht prüfbar.
- **Optionen:** a) MedDRA führend, wo ein CTCAE-Begriff passt, sonst Text; SNOMED nur zusätzlich im Katalog; b) SNOMED führend; c) Mischung ohne Vorgabe.
- **Empfehlung:** a), mit Regel: Hat das Ereignis einen CTCAE-Begriff, trägt es dessen MedDRA-Code; sonst Text (CTCAE „Other, specify“; oBDS Art/Bezeichnung; MII `AdverseEvent.event.text`). SNOMED-Codes bleiben zusätzliche Codings im Katalog, sind in MII 2026.0.3 aber in `event.coding` nicht übertragbar. MedDRA-Codes für Esophagitis und Infusion site extravasation erst aufnehmen, wenn sie aus der NCI-Termliste CTCAE v5.0/v6.0 (Tabellenfassung mit MedDRA-Codes) geprüft sind; dann denselben Code in `extravasationEvent`. „Jedes Ereignis trägt einen MedDRA-Code“ nicht als Pflicht formulieren.
- **Begründung:** CTCAE-Begriffe sind MedDRA-Begriffe und MII bindet `event.coding` required an MedDRA, `event.text` ist aber zulässig (Beispiel im MII-Paket).

#### D39 – Immunvermittelte Nebenwirkungen in der Therapiephase (`ue-abgrenzung-immunvermittelt`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `adverseEventCtcaeTreatment`, `immuneRelatedAdverseEvent`.
- **Frage:** Wo stehen immunvermittelte Nebenwirkungen unter Immuntherapie der Therapiephase (Durvalumab-Konsolidierung, adjuvante oder perioperative Immuntherapie)?
- **Optionen:** a) in `adverseEventCtcaeTreatment`, `immuneRelatedAdverseEvent` bleibt surveillance; b) eigenes Element; c) `immuneRelatedAdverseEvent` phasenübergreifend.
- **Empfehlung:** a). In `constraints_de`: „Immunvermittelte Ereignisse unter Immuntherapie der Therapiephase hier erfassen; immuneRelatedAdverseEvent gilt in surveillance.“ `issues[6]` schließen.
- **Begründung:** Der oBDS kennt keine Kennzeichnung „immunvermittelt“, MII nutzt dasselbe AdverseEvent-Profil, und r4-6 sieht in treatment ein Element für unerwünschte Ereignisse vor.

#### D40 – Kategorie der Ereignis-Elemente (`kategorie-ereignisse`)

- **Gegenprüfung:** gehalten (Begründung geändert).
- **Elemente:** `extravasationEvent`, `adverseEventCtcaeTreatment`, `postoperativeComplication`.
- **Frage:** `adverseEventCtcaeTreatment` hat `befund`, seine Spezialisierung `extravasationEvent` `diagnose`. Angleichen?
- **Optionen:** a) `extravasationEvent` auf `befund`; b) beide auf `diagnose`; c) unverändert.
- **Empfehlung:** a). `postoperativeComplication` bleibt `diagnose`.
- **Begründung:** Alle CTCAE-Ereignis-Elemente stehen auf `befund` (`adverseEventCtcae`, `immuneRelatedAdverseEvent`, `adverseEventCtcaeTreatment`, Bestand `postTherapyComplication`); eine Regel „Kategorie wie das allgemeine Element“ gibt es im Bestand dagegen nicht.

#### D41 – Postoperative Komplikationen und Komplikationen der Nachsorge (`postop-abgrenzung-posttherapy`)

- **Gegenprüfung:** gehalten (präzisiert).
- **Elemente:** Kopie `postTherapyComplication`, `postoperativeComplication`.
- **Frage:** Beide führen oBDS 13.5, KN 15 und die Codes 233801001 und 1366730005. Wo bleiben sie?
- **Optionen:** a) perioperative Ergänzungen aus der Kopie zurücknehmen, 30-Tage-Satz, ICHOM-Abstract; b) beide behalten mit 30-Tage-Grenze; c) Fundstellen in `issues`, Codes behalten; d) unverändert.
- **Empfehlung:** a). In der Kopie die Fundstellen oBDS 13.5 und KN 15, die Codes 233801001 und 1366730005 und den Satz in `value_set.notes` zurücknehmen. In `constraints_de`: „Komplikationen bis 30 Tage nach einer Operation erfasst postoperativeComplication (treatment).“ Die ICHOM-Fundstelle auf den Abstract beschränken, mit dem Zitat „complications during or within 6 months of treatment“ (steht in `kandidaten.json`). Die Bestand-Mappings oBDS 13.5/MII Procedure.complication bleiben. Im Entwurf `issues[1]` schließen. Festhalten, dass KN 15 nur aus `postoperativeComplication` gezählt wird.
- **Begründung:** KN 15 und Feld 13.5 hängen an der Operation (G1, ergaenzungen-26), die 30-Tage-Grenze folgt S3-LL Kap. 8.3.2, und späte Fisteln bleiben über extensible kodierbar.

#### D42 – Clavien-Dindo-Grad in FHIR (`postop-clavien-dindo-abbildung`)

- **Gegenprüfung:** geändert (Muster präzisiert).
- **Elemente:** `postoperativeComplication`.
- **Frage:** Wo steht der Clavien-Dindo-Grad in FHIR? Der oBDS für die Lunge und `mii-pr-onko-operation` haben kein Feld.
- **Optionen:** a) eigene Observation; b) Condition.severity; c) projekteigene Extension.
- **Empfehlung:** a), nach dem Muster von `mii-pr-onko-prostate-clavien-dindo` (KDS Onkologie 2026.0.3): Observation.code 789279006, method 789278003, valueCodeableConcept 1367519000 … 1367527009; `focus` auf die Operation (`mii-pr-onko-operation`) und die Diagnose, zusätzlich auf die Komplikation; kein `partOf`. Im MII-Mapping notieren: kein Feld für die Lunge, Prostata-Profil als Vorlage. Offenen Punkt schließen.
- **Begründung:** MII führt für die Prostata ein Clavien-Dindo-Profil mit denselben SNOMED-Codes, in dem der Bezug zur Operation in `focus` steht, nicht in `partOf`.

#### D43 – CT-Thorax nach Radiochemotherapie (`response-rct-ctthorax`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `responseAfterChemoradiotherapy`, Bestand `ctThoraxFinding`, Kopie `recistResponse`.
- **Frage:** Welches Element hält beim NSCLC III den CT-Thorax-Befund nach definitiver Radiochemotherapie vor Durvalumab (Empf. 16.6)?
- **Optionen:** 1) nur `responseAfterChemoradiotherapy`, `ctThoraxFinding` erst nach Abschluss der gesamten Therapie; 2) beide, mit Ableitung; 3) NSCLC III aus dem Entwurf streichen.
- **Empfehlung:** 1). `ctThoraxScan` behält die Untersuchung. Satz in `constraints_de` ergänzen; `issues[1]` und den Punkt in der Kopie `recistResponse` als entschieden fassen. Den Hinweis im Bestand `ctThoraxFinding` (Auslöser „nach jedem CT Thorax in der Nachsorge“) bei dessen nächster Version eigens freigeben (siehe Außerhalb).
- **Begründung:** `ctThoraxFinding` ist ein Nachsorgebefund ohne Remissionswerte, QI 13 und QI 15 brauchen Ansprechwerte, und die Beurteilung liegt vor der Konsolidierung in der Phase treatment.

#### D44 – Werteliste des Ansprechens nach Radiochemotherapie (`ansprechen-werteliste`)

- **Gegenprüfung:** geändert (vorher a).
- **Elemente:** `responseAfterChemoradiotherapy`, Kopie `recistResponse`.
- **Frage:** Der Entwurf nutzt wie `recistResponse` SNOMED-Zustandsbefunde, die MII-ConceptMap bildet die oBDS-Werte auf andere Codes ab. Welche Werteliste gilt?
- **Optionen:** d) SNOMED-Ziele der MII-ConceptMap; a) MII-CodeSystem V/T/K/P/U (erst nach Erweiterung von `scripts/_codesystems.py` und der Schema-Beschreibung, eigene Freigabe); b) Zustandsbefunde belassen; c) LOINC-Antwortliste LL4721-8 „Complete|Partial|Stable|Progressive|Not assessed“.
- **Empfehlung:** d). In `responseAfterChemoradiotherapy` die fünf Codings ersetzen: V 550991000124107, T 551001000124108, K 260388006, P 419835002, U 385432009 (je gleichwertig in `mii-cm-onko-verlauf-gesamtbeurteilung-sct`). Datentyp `code` mit required bleibt; MII- und oBDS-Mapping werden 1:1. `verify-terminology.py`, `issues[3]` anpassen. `recistResponse` (v0.2, RECIST 1.1) gesondert entscheiden und nicht im Zug der G1-Angleichung umcodieren.
- **Begründung:** Die MII-Codes V/T/K/P/U kennt `scripts/_codesystems.py` nicht, während die ConceptMap-Ziele in SNOMED CT 20260701 aktiv sind und dieselbe Bedeutung tragen.

#### D45 – Wert „neoadjuvant“ in der kurativen Modalität (`curativetreatmentmodality-neoadjuvant`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `curativeTreatmentModality`, `systemicTherapySetting`.
- **Frage:** Bekommt `curativeTreatmentModality` einen eigenen Wert „neoadjuvante Therapie“ (400001000004103)?
- **Optionen:** kein eigener Wert; Wert aufnehmen.
- **Empfehlung:** Kein eigener Wert. QI 12 in der Auswertungsschicht aus `systemicTherapySetting`, `lungResectionProcedure` und `chemoradiotherapySequence` ableiten. In `issues[1]` den Satz „Falls das Element selbst einen Wert bekommen soll …“ durch die Entscheidung ersetzen.
- **Begründung:** Das Element steuert die Nachsorgetermine nach Modalität (Onkopedia NSCLC Tab. 12), während die Stellung der Systemtherapie eine andere Achse ist und nach G1 in treatment liegt.

#### D46 – Entscheidungsgrundlage der PCI (`pci-entscheidungsgrundlage`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `prophylacticCranialIrradiationStatus`.
- **Frage:** Wird die Entscheidungsgrundlage für oder gegen eine prophylaktische Schädelbestrahlung (Empf. 9.37) erfasst?
- **Optionen:** kein eigenes Element, lokaler Status „PCI nicht indiziert“ mit Grund; eigenes Element `neurocognitiveStatusBeforePci`; zurückstellen.
- **Empfehlung:** Kein eigenes Element. Lokalen Code `not-indicated` „PCI nicht indiziert“ unter der bestehenden example-Bindung ergänzen (das Element ist `no-standard-found`). Den Grund über `Procedure.statusReason` angeben: keine Remission bzw. kein Ansprechen, Allgemeinzustand, kognitive Einschränkung oder zerebrovaskuläre Risikofaktoren; `statusReason` (0..1) trägt nur einen Hauptgrund. `issues[0]` und `issues[2]` schließen, den Hinweis zur Schutzbedürftigkeit kognitiver Angaben behalten.
- **Begründung:** Ohne diesen Status würden nicht indizierte Fälle als leitlinienabweichend gezählt (QI 15, KN 27), und ein weiterer Code ist für die unveröffentlichte Version nicht brechend.

#### D47 – Erstdiagnose oder Rezidiv (`cancerdiagnosis-erstdiagnose-rezidiv`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `cancerDiagnosis`, `recurrenceOrSecondPrimary`.
- **Frage:** Braucht `cancerDiagnosis` ein Merkmal „Erstdiagnose/Rezidiv“ für die Nenner der Qualitätsindikatoren?
- **Optionen:** kein Merkmal; Komponente; eigenes Element.
- **Empfehlung:** Kein Merkmal. Erstdiagnose = Primärtumor-Diagnose mit Feststellungsdatum (oBDS 5.6); Rezidiv über `recurrenceOrSecondPrimary` bzw. oBDS 17.2 Y. `instruction_de`: „Rezidiv nicht als neue Diagnose erfassen“; `issues[1]` als entschieden fassen.
- **Begründung:** In oBDS und MII Onkologie ist die Diagnose der Primärtumor und das Rezidiv ein Verlaufsereignis, sodass ein Merkmal das Rezidiv doppelt hielte.

#### D48 – Ausgangsbefunde vor Immuncheckpoint-Inhibitoren (`ici-ausgangsbefund`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `laboratoryPanelSurveillance`; Kandidat `immunotherapyBaselineAssessment`.
- **Frage:** Werden die Ausgangsbefunde nach Empf. 13.1 (Tab. 98) als eigenes Element der Phase treatment erfasst?
- **Optionen:** zurückstellen und mit dem ICI-Monitoring entscheiden; jetzt eigenes Element; verwerfen.
- **Empfehlung:** Zurückstellen und zusammen mit dem ICI-Monitoring (Empf. 13.3, Tab. 99) als ein Element der Phase treatment entscheiden. Den offenen Punkt in `laboratoryPanelSurveillance` mit „Zurückgestellt (Freigabe <Datum>) …“ abschließen.
- **Begründung:** Der Kandidat hat Priorität B ohne Dokumentationspflicht (Empf. 13.1: B), und die Parameterlisten von Tab. 98 und 99 überlappen.

#### D49 – EORTC QLQ-LC29 (`qlq-lc29`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `qolEortcQlqC30`; Kandidat `lungCancerQualityOfLifeLc29`.
- **Frage:** Wird QLQ-LC29 als eigenes Element `qolEortcQlqLc29` aufgenommen?
- **Optionen:** eigenes Element (surveillance); zurückstellen; verwerfen.
- **Empfehlung:** Zurückstellen; den offenen Punkt in `qolEortcQlqC30` mit „Zurückgestellt (Freigabe <Datum>)“ abschließen.
- **Begründung:** Es gibt nur internationale Quellen (nach Entscheidung 16 keine Pflicht), die Priorität ist B, und Lizenz, Auslöser und Frequenz des QLQ-C30 selbst sind noch offen.

#### D50 – Werte der Ursache eines eingeschränkten ECOG (`ecog-ursache-werte`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `performanceStatusLimitationCause`.
- **Frage:** Welche Werte hat das Element? Die Quelle nennt nur „tumorbedingt“ und „durch Begleiterkrankungen“.
- **Optionen:** wie entworfen (mit „beides“ und „unklar“); tumorbedingt, Begleiterkrankungen, therapiebedingt, unklar; nur die zwei Werte der Quelle.
- **Empfehlung:** tumorbedingt, durch Begleiterkrankungen, therapiebedingt, unklar. „beides“ entfällt; mehrere Ursachen als mehrere Einträge zum selben ECOG-Wert. Bindung example mit lokalen Codes. `instruction_de` anpassen (nennt noch „beides“), „therapiebedingt“ in `value_set.notes` als Vorschlag kennzeichnen.
- **Begründung:** Unter Systemtherapie ist Toxizität eine häufige dritte Ursache, die ohne eigenen Wert falsch zugeordnet würde.

#### D51 – Schwelle für die Ursache (`ecog-ursache-schwelle`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `performanceStatusLimitationCause`, `ecogPerformanceStatusSurveillance`.
- **Frage:** Ab welchem ECOG-Wert wird die Ursache erfasst?
- **Optionen:** ECOG ≥ 2; ECOG ≥ 3; ECOG ≥ 1.
- **Empfehlung:** ECOG ≥ 2. „Vorschlag“ in `constraints_de` und `issues[3]` durch die Fundstellen ersetzen (S3-LL 5.1 S. 309, S. 339, S. 436).
- **Begründung:** S3-LL 5.1 Kap. 8.6.2.3 und 8.6.3.3 verlangen bei ECOG 2, reversible Tumorsymptome von allgemeinen Einschränkungen zu unterscheiden.

#### D52 – Ursache des ECOG auch beim NSCLC (`ecog-ursache-nsclc`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `performanceStatusLimitationCause`.
- **Frage:** Gilt das Element nur für das SCLC oder auch für das NSCLC?
- **Optionen:** nur SCLC; NSCLC und SCLC mit Fundstellen aus der S3-LL.
- **Empfehlung:** NSCLC und SCLC. S3-LL 5.1 Kap. 8.6.2.3 (S. 309), 8.6.3.3 (S. 339) und 9.6.2 (S. 436) als Fundstellen; Definition und `issues[5]` anpassen. Festhalten, dass diese Stellen hier die Entscheidung unter laufender Therapie oder vor einer Folgelinie stützen (vgl. D53).
- **Begründung:** Die Stellen betreffen die Indikation palliativer Systemtherapie beim NSCLC mit ECOG 2 und stehen so in der Textfassung.

#### D53 – Ursache des ECOG vor der Ersttherapie (`ecog-ursache-vor-erstlinie`)

- **Gegenprüfung:** geändert (Zeitpunkt der Entscheidung).
- **Elemente:** `ecogPerformanceStatusDiagnostics`, `performanceStatusLimitationCause`.
- **Frage:** Die Ursache eines eingeschränkten ECOG vor Beginn der Ersttherapie hält kein Element.
- **Optionen:** a) G1-Element jetzt anlegen; b) offener Punkt jetzt, Entscheidung bei der Freigabe von `ecogPerformanceStatusDiagnostics`; c) nur Hinweis in `performanceStatusLimitationCause`.
- **Empfehlung:** b). Die Fundstelle (Onkopedia SCLC Kap. 6.1.1.4.1.4, S. 24; S3-LL 5.1 Kap. 8.6.2.3/8.6.3.3) jetzt als offenen Punkt in `ecogPerformanceStatusDiagnostics` eintragen (R5), aus `performanceStatusLimitationCause` darauf verweisen. Über ein G1-Element (`isPartOf ecogPerformanceStatusDiagnostics`) bei dessen Freigabe entscheiden.
- **Begründung:** r4-10 verschiebt G1-Elemente bis zur Bearbeitung der Phase, und die Phase diagnostics wird gerade bearbeitet.

### Thema 3: Psychoonkologie, psychosoziale Versorgung und Sozialdienst (D54–D62)

#### D54 – Psychoonkologie auch in der Phase treatment (`g1-psychoonkologie-treatment`)

- **Gegenprüfung:** geändert (vorher Option 2).
- **Elemente:** `psychosocialDistressScreening`, `oncologicalBaselineScreening`; die fünf Psychoonkologie-Entwürfe in followup.
- **Frage:** Sollen jetzt G1-Elemente in treatment entstehen (KN 5 zählt das Screening der Primärfälle), oder gilt r4-10?
- **Optionen:** 1) wie r4-10 für alle fünf; 2) nur das Belastungsscreening jetzt in treatment; 3) alle fünf jetzt.
- **Empfehlung:** 1). Jetzt kein G1-Element. In `oncologicalBaselineScreening.issues[2]` den Satzteil „eines zum Belastungsscreening in treatment ist nicht entschieden“ durch einen Verweis auf r4-10 ersetzen (wie bei `malnutritionScreening`), R10. Die Lücke bei KN 5 bleibt offener Punkt in `psychosocialDistressScreening.issues[2]` und kommt bei der Bearbeitung von diagnostics und treatment zuerst dran. Will die Maintainer:in jetzt ein Element: Option 2.
- **Begründung:** Die Maintainer:in hat r4-10 auf `malnutritionScreening`, eine Dimension desselben Sammelelements, angewandt und bei ergaenzungen-1 followup gewählt, sodass Option 2 zwei Dimensionen desselben Sammelelements verschieden behandelte.

#### D55 – Psychoonkologische Basis- und Verlaufsdokumentation (`psychoonkologische-dokumentation`)

- **Gegenprüfung:** geändert (vorher b).
- **Elemente:** Kopie `psychoOncologyContact`, `psychoOncologicalDiagnosticInterview`; Kandidat `psychoOncologyCareDocumentation`.
- **Frage:** Der Kandidat (Priorität A, S3-LL Psychoonkologie Kap. 12.2.4) ist weder entschieden noch entworfen. Wie werden die Kernmerkmale erfasst?
- **Optionen:** a) eigener Entwurf; b) Komponenten in `psychoOncologyContact`; c) zurückstellen, Kap. 12.2.4 nach R5 in `issues`.
- **Empfehlung:** c). Den Kandidaten zurückstellen. Die Fundstelle S3-LL Psychoonkologie 2.1, Kap. 12.2.4 (S. 166) nach R5 mit Fundort in `issues` von `psychoOncologyContact` verschieben, `issues[0]` entsprechend fassen. b) nur, wenn die Maintainer:in die einrichtungsinterne Leistungsdokumentation ausdrücklich im Katalog will, und dann nicht im primarycare-Element.
- **Begründung:** Kap. 12.2.4 steht im Kapitel Qualitätssicherung und meint die Leistungsdokumentation des psychoonkologischen Dienstes; kein QI, keine Kennzahl und kein oBDS-Feld braucht die Merkmale, und vier von sieben stehen schon in anderen Elementen.

#### D56 – Angebots-Empfehlungen beim durchgeführten Gespräch (`psychoonkologie-kontakt-fundstellen-r5`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `psychoOncologyContact`, `psychosocialCounsellingOffer`.
- **Frage:** Bleiben Empf. 7.6 und Empf. 8.2 unter `evidence` eines Elements für durchgeführte Gespräche, obwohl beide ein Angebot verlangen?
- **Optionen:** Empf. 8.2 nach R5 in `issues`, Empf. 7.6 bleibt; beide belassen; beide verschieben.
- **Empfehlung:** Option 1. Fundort: S3-LL Psychoonkologie 2.1, Kap. 8.1, Empf. 8.2, S. 59.
- **Begründung:** Empf. 8.2 ist die Referenz von QI 6 („angeboten oder vermittelt“), und das Angebot führt `psychosocialCounsellingOffer`.

#### D57 – Datum und durchführende Stelle psychoonkologischer Gespräche (`psychoonkologie-kontakt-datum-stelle`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `psychoOncologyContact`.
- **Frage:** Wie werden Datum und durchführende Stelle erfasst?
- **Optionen:** Datum aus performed[x], Stelle als optionale Komponente; nur Datum; eigene Elemente.
- **Empfehlung:** Option 1: Datum aus `Procedure.performed[x]`, Stelle als optionale Komponente (`Procedure.performer` mit Rolle). fhir-r4-base-Pfad ergänzen, Komponente in `definition_de` nennen, `issues[0]` als entschieden fassen. Der Sozialdienst gehört nicht hierher.
- **Begründung:** Das folgt der Zuschnittsregel R6, und das oBDS-Mapping (25.3) nutzt das Datum schon.

#### D58 – oBDS-Feld Psychoonkologiekontakt (`obds-psychoonkologiekontakt`)

- **Gegenprüfung:** geändert (Bezug je Meldung, kein pauschales „N“).
- **Elemente:** `psychoOncologicalDiagnosticInterview`, Kopien `psychoOncologyContact` und `psychoOncologyReferral`.
- **Frage:** Woraus wird das oBDS-Feld Modul_Allgemein/Psychoonkologiekontakt (je Meldung ein Datum oder „N“) befüllt?
- **Optionen:** Export aus dem frühesten Kontakt beider Elemente, sonst „N“; nur `psychoOncologyContact`; je Meldung das Element der Phase.
- **Empfehlung:** Exportregel je Meldung, gleich wie in D62: Gemeldet wird das Datum des ersten durchgeführten psychoonkologischen Kontakts seit dem Anlass dieser Meldung, aus beiden Elementen (Status durchgeführt). „N“ nur, wenn ausdrücklich dokumentiert ist, dass kein Kontakt stattfand; sonst das Feld weglassen (0..1). Eine Vermittlung zählt nicht (Hinweis in `psychoOncologyReferral`). Die Regel in die Mapping-Notizen beider Elemente aufnehmen.
- **Begründung:** Ohne Bezug zum Anlass erhielte jede Meldung dasselbe erste Datum, und „sonst N“ machte aus fehlender Dokumentation die Aussage „kein Kontakt“.

#### D59 – „vermittelt“: Beratungsangebot oder Vermittlung (`vermittelt-beratung-vs-referral`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `psychosocialCounsellingOffer`, Kopie `psychoOncologyReferral`.
- **Frage:** Der Status „vermittelt“ (306225008) überschneidet sich mit der Vermittlung an eine Krebsberatungsstelle. Wie abgrenzen?
- **Optionen:** „vermittelt“ streichen; Definition von `psychoOncologyReferral` begrenzen (Bedeutungsänderung im Bestand); über den Anlass abgrenzen.
- **Empfehlung:** Über den Anlass abgrenzen: Angebot oder Vermittlung einer Beratung bei keiner oder geringer Belastung in `psychosocialCounsellingOffer`, Vermittlung nach festgestelltem Unterstützungs- oder Behandlungsbedarf in `psychoOncologyReferral`. Je ein Satz im Entwurf und in der Kopie, dort mit Zusatz in der vorhandenen history-Notiz.
- **Begründung:** Empf. 8.2 richtet „angeboten oder vermittelt“ an Patient:innen mit keiner oder geringer Belastung, Empf. 8.3 an subsyndromal belastete, und ohne „vermittelt“ fehlte dem QI-6-Zähler ein Teil.

#### D60 – Selbsthilfe-Information und Angehörigenunterstützung (`selbsthilfe-vs-angehoerigenunterstuetzung`)

- **Gegenprüfung:** geändert (neue Option).
- **Elemente:** `selfHelpGroupInformation` (followup), `caregiverSupportOffer` (palliative).
- **Frage:** Die Information von Angehörigen über Selbsthilfe kann in beiden Elementen stehen. Wie abgrenzen?
- **Optionen:** 1) nach Phase und Quelle (neu); 2) nach der Handlung (bisherige Empfehlung); 3) nach der Empfänger:in; 4) unverändert.
- **Empfehlung:** 1). In `caregiverSupportOffer.issues`: „Abgrenzung: selfHelpGroupInformation (followup) erfasst die Information von Patient:in und Angehörigen über die Krebs-Selbsthilfe (S3-LL Psychoonkologie Empf. 4.7, QI 2). In der Phase palliative steht die Information Angehöriger über Selbsthilfegruppen hier (Empf. 7.9). Entsteht ein G1-Element von selfHelpGroupInformation für palliative (r4-10), dann dort die Krebs-Selbsthilfe und hier Vermittlung und (psycho-)edukative Unterstützung führen.“ Dazu R10. In `selfHelpGroupInformation.issues[2]` den letzten Satz präzisieren (Empf. 7.9 S3-LL Palliativmedizin: Information Angehöriger über Unterstützungsangebote einschließlich Selbsthilfegruppen und deren Vermittlung).
- **Begründung:** Empf. 7.9 der S3-LL Palliativmedizin nennt Selbsthilfegruppen als erstes Beispiel der Angehörigen-Angebote, und `selfHelpGroupInformation` gibt es nur in followup, sodass die Abgrenzung nach der Handlung in palliative eine Lücke ließe.

#### D61 – Sozialdienst in zwei Phasen angleichen (`sozialdienst-g1-angleichen`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `socialServiceCounselling`, Kopie `rehabilitationAndSocialCounselling`.
- **Frage:** Die G1-Partner unterscheiden sich in Datentyp, Codes und Umfang; gemeinsam ist nur 308440001. Wie angleichen?
- **Optionen:** a) G1 bestätigen, 2658000 in der Kopie ergänzen; b) nur als verwandt führen; c) Kopie auf das Modell des Entwurfs umstellen (brechend).
- **Empfehlung:** a). In der Kopie 2658000 ergänzen, die Zuordnung in `issues` vermerken, R10, `verify-terminology.py`. Im Entwurf den G1-Punkt als bestätigt kennzeichnen.
- **Begründung:** 2658000 ist ein Unterbegriff von 410606002 (TermServ), die Ergänzung ist unter extensible nicht brechend, und KN 6 braucht über beide Phasen denselben Code.

#### D62 – Datum für das oBDS-Feld Sozialdienstkontakt (`sozialdienst-obds-datum`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `socialServiceCounselling`.
- **Frage:** Der oBDS kennt je Meldung nur ein Datum oder „N“; das Element erfasst jede Beratung. Welches Datum wird gemeldet?
- **Optionen:** a) erste Beratung seit dem Anlass der Meldung; b) letzte Beratung vor dem Meldedatum; c) nichts melden.
- **Empfehlung:** a). „N“ nur bei ausdrücklich festgestelltem fehlendem Kontakt, sonst das Feld weglassen. Die Regel in den oBDS-Mapping-Notizen und in `instruction_de` festhalten; für den Psychoonkologiekontakt gilt dieselbe Regel (D58).
- **Begründung:** Das Feld (Datum_N_Typ, 0..1) hängt im Modul_Allgemein an jeder Meldung, und die Regel entspricht der Zählweise von KN 6.

### Thema 4: Palliativversorgung (D63–D86)

#### D63 – ACP angeboten, noch nicht entschieden (`acp-angebot-ohne-entscheidung`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** Kopie `advanceCarePlanning` (v0.2).
- **Frage:** Wie wird erfasst, dass vorausschauende Versorgungsplanung angeboten wurde, die Patient:in aber noch nicht entschieden hat?
- **Optionen:** 713604005 als fünfter Statuswert; kein Wert; lokaler Code „angeboten“ (erneut brechend).
- **Empfehlung:** 713604005 „Education about advance care planning“ als fünften Statuswert („über ACP informiert, Angebot erfolgt“). In `value_set.notes` die Abgrenzung zu 713662007 (inhaltliches Gespräch geführt) festhalten. `verify-terminology.py`.
- **Begründung:** S3-LL Palliativmedizin Empf. 6.11 und S3-LL Lungenkarzinom Empf. 7.7 verlangen das Angebot, und 713604005 ist aktiv, liegt unter 71388002 Procedure und passt damit zur required-Bindung der unveröffentlichten v0.2.

#### D64 – Ablehnung von ACP in FHIR (`acp-ablehnung-abbildung`)

- **Gegenprüfung:** gehalten.
- **Elemente:** Kopie `advanceCarePlanning`.
- **Frage:** Wie wird abgebildet, dass die Patient:in ACP oder das Gespräch abgelehnt hat (713615000, 714747005)?
- **Optionen:** Procedure mit status not-done und statusReason; eigene Observation.
- **Empfehlung:** Option 1 bestätigen: Procedure 713603004 bzw. 713662007, status not-done, statusReason 713615000 bzw. 714747005, performed[x] mit dem Datum der Ablehnung. Den offenen Punkt „Repräsentation im Mapping …“ schließen.
- **Begründung:** Im MII-Prozedur-Profil ist statusReason nicht eingeschränkt, die Situationscodes gehören nicht in Procedure.code, und der Status bleibt in einer Ressourcenart.

#### D65 – Notfallplan bzw. Notfallbogen (`notfallplan-emergencyPlanDocument`)

- **Gegenprüfung:** geändert (vorher a).
- **Elemente:** `treatmentLimitation`, Kopie `advanceDirectiveDocument`, `healthCareProxyPerson`, `decisionMakingCapacity`.
- **Frage:** Wie wird der Notfallbogen bei der Freigabe von `treatmentLimitation` abgebildet? Derzeit widersprechen sich die Texte.
- **Optionen:** a) Dokumenttyp in `advanceDirectiveDocument` (brechend 0.2.0/v0.2; Code außerhalb der MII-Dokument- und KBV-ValueSets); b) eigenes Element `emergencyPlanDocument` (Code offen); c) weiter zurückstellen, jetzt nur den Satz in `treatmentLimitation.constraints_de` berichtigen.
- **Empfehlung:** c) jetzt: den Satz berichtigen (Notfallbogen nicht in `advanceDirectiveDocument`). Die Zurückstellung nach ergaenzungen-11 c bleibt. Bei der Freigabe von `treatmentLimitation` zwischen a) und b) entscheiden, mit Klärung von Dokumenttyp-Code und Version.
- **Begründung:** 735324008 Treatment escalation plan ist kein Nachfahre von 229059009 Report und fehlt im KBV-ValueSet der Erklärungstypen, und die Erweiterung der Definition eines veröffentlichten Elements wäre brechend mit nachzuziehenden Verweisen.

#### D66 – Notvertretung durch Ehegatt:innen (`vertretung-ehegatten-1358`)

- **Gegenprüfung:** geändert (vorher a).
- **Elemente:** `healthCareProxyPerson`.
- **Frage:** Soll die Notvertretung nach § 1358 BGB aufgenommen werden? Die Leitlinie nennt sie nicht.
- **Optionen:** (a) Rolle Ehegatt:in mit Komponente Rechtsgrundlage, period (höchstens 6 Monate), Datum der ärztlichen Bestätigung und angepasstem `constraints_de` (nur mit ausdrücklicher Zustimmung zur Rechtsquelle); (b) bei den zwei Rollen bleiben, § 1358 BGB als Hinweis; (c) Rollenliste offen über extensible.
- **Empfehlung:** (b). Bei 54056000 Trustee und 58626002 Legal guardian bleiben; § 1358 BGB weiter nur als Hinweis in `issues[3]`.
- **Begründung:** Neue Grundlagen kommen nur nach Zustimmung hinzu (AGENTS.md Regel 2), 127848009 Spouse bezeichnet die familiäre Beziehung statt der Vertretungsbefugnis, und `constraints_de` schließt kraft Gesetzes vertretende Ehegatt:innen bisher aus.

#### D67 – Einwilligungsfähigkeit und Vertretung (`decisionMakingCapacity-dependsOn-healthCareProxyPerson`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `decisionMakingCapacity`, `healthCareProxyPerson`.
- **Frage:** Bekommt `decisionMakingCapacity` eine Beziehung `dependsOn` auf `healthCareProxyPerson`?
- **Optionen:** a) `dependsOn` setzen; b) nur Textverweis.
- **Empfehlung:** a). `related_elements`: `dependsOn mihub.lung.palliative.healthCareProxyPerson.v0.1`; den Verwandt-Hinweis in `issues[2]` kürzen.
- **Begründung:** `value_set.notes` und `instruction_de` sehen bei fehlender Einwilligungsfähigkeit einen Verweis auf die Vertretung vor, und das Ziel existiert als Entwurf.

#### D68 – Schutzhinweis für Teilangaben der Therapieentscheidung (`goalofcare-sensibel`)

- **Gegenprüfung:** geändert (zweites Element, anderer Wortlaut).
- **Elemente:** `goalOfCare`, `artificialNutritionHydration`, Kopie `treatmentDecisionDocumentation`.
- **Frage:** Sollen die Teilangaben den Hinweis zu Einwilligung und Zugriff erhalten, obwohl die Kandidaten nicht als sensibel markiert sind?
- **Optionen:** a) Hinweis in `goalOfCare` und `artificialNutritionHydration`, ohne „als sensibel markiert“; b) ohne Hinweis.
- **Empfehlung:** a). Wortlaut: „Schutzbedürftige Angabe als Teilangabe von treatmentDecisionDocumentation (Kandidat nicht als sensibel markiert; Schutz wie beim Sammelelement): Einwilligung und Zugriffsregeln (Rechte- und Consent-Konzept) vor der Nutzung festlegen; die Auswertung von QI 9 darf dadurch nicht verhindert werden.“
- **Begründung:** Beide Entwürfe sind Teilangaben von `treatmentDecisionDocumentation` und halten Inhalte der Sterbephase fest, die `docs/methodology.md` als sensibel nennt; der Satz der Kopie („als sensibel markiert“) stimmt für sie nicht.

#### D69 – Späterer Verzicht auf tumorspezifische Therapie (`reasonForNoAnticancerTreatment-spaeterer-verzicht`)

- **Gegenprüfung:** geändert (andere Verweise).
- **Elemente:** `goalOfCare`, `reasonForNoAnticancerTreatment`, Kopie `treatmentDecisionDocumentation`.
- **Frage:** Wo wird ein späterer Verzicht nach Vortherapien erfasst, z. B. Best Supportive Care nach der zweiten Linie?
- **Optionen:** a) ENCR-Definition belassen, späterer Verzicht über `goalOfCare` und `treatmentDecisionDocumentation`, oBDS KW und V nur ergänzend; b) `reasonForNoAnticancerTreatment` auf jeden Zeitpunkt ausweiten; c) eigenes Element.
- **Empfehlung:** a). In `reasonForNoAnticancerTreatment.constraints_de`: „nur ohne jede vorherige tumorspezifische Behandlung; späterer Verzicht siehe goalOfCare und treatmentDecisionDocumentation“. Der spätere Verzicht steht in `goalOfCare` (Ziel 225353007 mit Datum, 0..*) und `treatmentDecisionDocumentation`; oBDS KW (`tumorBoardTherapyRecommendation`) und Ende_Grund V (`systemicTherapyEndReason`) sind nur ergänzende Teilquellen. Den offenen Punkt in `goalOfCare` neu fassen: „Grund eines späteren Verzichts nur bei Ablehnung (V) kodiert; keine Fundstelle verlangt ihn.“
- **Begründung:** KW hat in `tumorBoardTherapyRecommendation` keinen Wert unter den Codings und gilt nur bei einer Tumorkonferenz, und V erfasst nur die Ablehnung durch die Patient:in.

#### D70 – Observation.code der Suizidalität (`suizidalitaet-observation-code`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `suicidalityAssessment`.
- **Frage:** Welcher Code steht als Observation.code der Befund-Observation?
- **Optionen:** a) 225337009 Suicide risk assessment; b) LOINC je Frage (94037-9 „Suicidal ideation“, 94034-6 „Suicidal intent“, 94035-3 „Suicide plan“); c) 3161000175102 Suicide risk.
- **Empfehlung:** a). `standard_mappings[0].path` und `value_set.notes` entsprechend fassen.
- **Begründung:** 225337009 steht schon in der Werteliste und ist ein Unterbegriff von 386053000 Evaluation procedure, und eine Sammelgröße für Gedanken, Absicht und Plan gibt es in SNOMED CT nicht.

#### D71 – Nicht tumorbedingte Ursachen der Atemnot (`atemnot-ursache-nicht-tumorbedingt`)

- **Gegenprüfung:** geändert (`constraints_de` ergänzt).
- **Elemente:** `dyspneaTreatableCause`, `superiorVenaCavaSyndrome`, `hemoptysis`.
- **Frage:** Eine nicht tumorbedingte obere Einflussstauung und nicht tumorbedingte Hämoptysen haben keinen Code mehr; die beiden Befund-Elemente erfassen nur tumorbedingte Fälle. Wie erfassen?
- **Optionen:** a) unverändert; b) Klarstellung in `value_set.notes` und `instruction_de`; c) Befund-Elemente auf alle Ursachen erweitern.
- **Empfehlung:** b), mit Anpassung von `constraints_de`. In `value_set.notes` und `instruction_de`: nicht tumorbedingte Einflussstauung mit 63363004 und nicht tumorbedingte Hämoptysen mit 66857006 hier codieren (nicht unter codings). `constraints_de`: „Befunde mit eigenem Element werden nur verknüpft, soweit das Element sie erfasst (tumorbedingte obere Einflussstauung, Hämoptysen als Tumorkomplikation); nicht tumorbedingte Einflussstauung (63363004) bzw. Hämoptysen (66857006) hier erfassen.“ Den Satz in `issues[1]` („4 Codes entfernt“) ergänzen.
- **Begründung:** S3-LL Palliativmedizin Tab. 10 nennt beide Ursachen ohne Bezug auf den Tumor, und ohne Anpassung schickte `constraints_de` die Erfassenden weiter pauschal an die Befund-Elemente.

#### D72 – Verknüpfung von Ursache und Atemnot (`atemnot-ursache-duedto`)

- **Gegenprüfung:** geändert (war „bestätigen“).
- **Elemente:** `dyspneaTreatableCause`, Kopie `dyspneaIntensityNrs`.
- **Frage:** Die Verknüpfung über die Extension condition-dueTo ist ein Vorschlag. Wie wird die behandelbare Ursache mit der Atemnot verknüpft?
- **Optionen:** a) über `Condition.evidence` an der Ursachen-Condition (evidence.code 267036007 Dyspnea, evidence.detail → Observation aus `dyspneaIntensityNrs`); b) condition-dueTo wie vorgeschlagen (setzt eine Atemnot-Condition voraus).
- **Empfehlung:** a); condition-dueTo nur, wenn die Atemnot selbst als Condition geführt wird. Die Einschränkung von 60046008 (nur nicht maligne oder ungeklärte Ergüsse) bestätigen. Vorerst keine Dateiänderung.
- **Begründung:** Der Katalog führt die Atemnot als Observation (`dyspneaIntensityNrs`), nicht als Condition, und die Geschwister-Entwürfe verknüpfen Symptome über `Condition.evidence`.

#### D73 – Bezug der Atemnot-Messung (`atemnot-bezug-codes`)

- **Gegenprüfung:** geändert (vorher lokale Codes).
- **Elemente:** `dyspneaMeasurementContext`, Kopie `dyspneaIntensityNrs`.
- **Frage:** Für den 24-Stunden-Durchschnitt und die beiden `component.code` (Zeitraum, Situation) gibt es keinen Code; „bei Belastung“ ist nur mit 309604004 angenähert. Wie festlegen?
- **Optionen:** so lassen (Text, 309604004 als Näherung), Codes in der FHIR-Umsetzung; projekt-lokale Codes nur in `value_set.notes` und im Mapping; nachkoordinierter SNOMED-Ausdruck.
- **Empfehlung:** So lassen: 24-Stunden-Durchschnitt und beide `component.code` nur als festen Text, 309604004 als dokumentierte Näherung, CodeableConcept mit extensible. Codes in der FHIR-Umsetzung im projekteigenen CodeSystem vergeben (Regel wie D1). `issues[2]` umformulieren.
- **Begründung:** Lokale Codes nur in notes und Mapping wären ein verstecktes Pseudo-CodeSystem und blieben ungeprüft; maschinell auswertbar für QI 1 wird der Bezug erst in der FHIR-Umsetzung.

#### D74 – Werteliste der Schmerzlokalisation (`pain-localisation-werteliste`)

- **Gegenprüfung:** geändert (andere Wurzel).
- **Elemente:** `painLocalisation`.
- **Frage:** Welche Werteliste der Körperregionen gilt? 123037004 Body structure steht nur als Platzhalter.
- **Optionen:** a) Nachfahren von 442083009 Anatomical or acquired body structure; a') Nachfahren von 123037004 wie im MII-ValueSet; b) eigene grobe Liste; c) offen lassen.
- **Empfehlung:** a). In `value_set.codings` 123037004 durch 442083009 ersetzen oder 123037004 nur in `value_set.notes` als Wurzel des MII-ValueSets nennen.
- **Begründung:** Unter 123037004 liegt auch 49755003 Morphologically abnormal structure, also keine Körperregion, während die Nachfahren von 442083009 für das MII-Element Condition.bodySite gültig bleiben.

#### D75 – Palliative Bedarfserhebung in zwei Phasen: Abbildung (`palliativ-g1-abbildung`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `palliativeNeedsAssessmentTreatment`, `palliativeNeedsAssessment`.
- **Frage:** Die G1-Partner bilden verschieden ab (Observation ohne Profil gegenüber MII-Prozedur mit OPS und QuestionnaireResponse), und `tumor_entity` weicht ab. Wie angleichen?
- **Optionen:** a) das Therapie-Element an das Palliativ-Element angleichen; b) umgekehrt; c) je Phase belassen.
- **Empfehlung:** a). MII-Prozedur mit 225343006 und OPS 1-773/1-774, Ergebnisse über die QuestionnaireResponse des Instruments; `tumor_entity` in beiden `lung_cancer_any`.
- **Begründung:** MII Prozedur bindet SNOMED- und OPS-Codes required, und bei G1 braucht eine gemeinsame Auswertung gleiche Codes und gleiche Abbildung.

#### D76 – Dimensionen und Ergebnis der Bedarfserhebung (`palliativ-dimensionen-ergebnis`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `palliativeNeedsAssessmentTreatment`, `palliativeNeedsAssessment`.
- **Frage:** Wie werden die fünf Dimensionen und ihr Ergebnis abgebildet?
- **Optionen:** a) keine eigenen Codes, Ergebnis aus dem Instrument; b) Assessment-Codes als `component.code`; c) projekt-lokale Codes.
- **Empfehlung:** a). Im Therapie-Element den Vorschlag in `value_set.notes` und `component` im Mapping-Pfad streichen; die offenen Punkte durch den Verweis auf das Instrument ersetzen (QuestionnaireResponse; Summen als Observation mit derivedFrom).
- **Begründung:** MIDOS 2 und IPOS legen Items und Werte selbst fest, und 371585000 und 105408001 sind Hauptcodes anderer Elemente, die als Komponenten-Codes Abfragen mehrdeutig machten.

#### D77 – Kennzeichnung von MIDOS 2 (`midos2-kennzeichnung`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `palliativeNeedsAssessmentTreatment`.
- **Frage:** Wie wird MIDOS 2 als Instrument gekennzeichnet (kein SNOMED- oder LOINC-Code)?
- **Optionen:** a) kein Coding, Kennzeichnung über `QuestionnaireResponse.questionnaire` (mii-qst-pro-midos-midos2); b) lokaler Code MIDOS2 als Coding; c) Katalogcode midos-midos2 als Coding.
- **Empfehlung:** a). Vor dem Eintrag gegen das MII-PRO-Paket prüfen (in diesem Lauf nicht vorhanden).
- **Begründung:** Ein lokales Coding würde das Element mit IPOS-Standardcodes auf example herabstufen; `symptomAssessmentInstrument` führt MIDOS2 zwar als lokales Coding (pending-mapping), bildet das Instrument aber ebenfalls über den Fragebogen ab.

#### D78 – Zählung der Indikatoren über beide Phasen (`indikatoren-zaehlung-ueber-g1`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `palliativeNeedsAssessment`, `palliativeNeedsAssessmentTreatment`.
- **Frage:** Welche der beiden Elemente zählen für KN 30 und QI 10?
- **Optionen:** (a) über beide Elemente; (b) strikt je Phase; (c) wie (a), QI 10 im Therapie-Element nur in `issues`.
- **Empfehlung:** KN 30 über beide Elemente. QI 10 aus der Therapiephase nur bei Versorgungsstufe APV oder SPV (`palliativeCareTier`). QI 10 bleibt Fundstelle nur im Palliativ-Element. Die issues-Sätze beider Elemente durch diese Zählregel ersetzen.
- **Begründung:** Der Nenner von QI 10 (Tab. 75, S. 641) umfasst nicht heilbare Krebserkrankungen in APV und SPV, und PBP ist in `palliativeCareTier` eine eigene Stufe.

#### D79 – Strukturen der spezialisierten Palliativversorgung (`spv-struktur-codes`)

- **Gegenprüfung:** gehalten (ergänzt).
- **Elemente:** `specialisedPalliativeCareService`.
- **Frage:** Braucht das Element einen eigenen Code je Struktur (Palliativstation und -dienst nur über OPS unterscheidbar, kein OPS für SAPV und Hospiz)?
- **Optionen:** (a) Werteliste belassen, Hinweis zu QI 11; (b) lokale Codes für die sechs Strukturen; (c) Struktur ableiten.
- **Empfehlung:** (a). In `value_set.notes`: QI 11 zählt jede genannte Struktur gleich. Klarstellen, dass 385763009 Hospice care hier nur das stationäre Hospiz meint; der ambulante Hospizdienst gehört zu `hospiceVolunteerSupport`.
- **Begründung:** Der Zähler von QI 11 ist eine einzige Zahl über alle Strukturen, und lokale Codes verlangten den falschen Status `no-standard-found`, weil 4 der 6 Strukturen Standardcodes haben.

#### D80 – Antwort auf das Palliativangebot (`palliativangebot-antwort`)

- **Gegenprüfung:** gehalten (Begründung und Umsetzung geändert).
- **Elemente:** `palliativeCareOfferDate`, Kopie `earlyPalliativeReferral`.
- **Frage:** Soll neben dem Datum des Angebots auch die Antwort der Patient:in erfasst werden?
- **Optionen:** 1) nur das Datum (dann `instruction_de` und `issues[4]` trotzdem berichtigen); 2) Komponente „Antwort der Patient:in“ mit 443390004 Declined; 3) „angenommen“ und „abgelehnt“.
- **Empfehlung:** 2), in `issues` als Vorschlag gekennzeichnet (nicht aus der Quelle). (1) In `instruction_de` den Satz „Ob die Anbindung zustande kam, steht in earlyPalliativeReferral“ und in `issues[4]` den entsprechenden Satz berichtigen: Eine Annahme zeigt sich höchstens an einer Überweisung (306237005) oder an `specialisedPalliativeCareService`. (2) 443390004 in `value_set.codings`, in `value_set.notes` als Komponentenwert erklären. (3) `standard_mappings` um fhir-r4-base Procedure ergänzen (code 103735009, status not-done, statusReason 443390004). (4) `verify-terminology.py` und Entwurfsprüfung.
- **Begründung:** `earlyPalliativeReferral` ist laut Mapping schon bei einem dokumentierten Angebot wahr, sodass sich die Annahme daraus nicht ableiten lässt, und der Weg über Procedure not-done ist in `psychosocialCounsellingOffer` schon genutzt.

#### D81 – Statuswerte der Angebots-Entwürfe (`angebot-statuswerte`)

- **Gegenprüfung:** geändert (war „bestätigen“).
- **Elemente:** `caregiverSupportOffer`, `hospiceVolunteerSupport`.
- **Frage:** Gelten die ergänzten Statuswerte (410527000 Offered, 410530007 Not offered, 443390004 Declined; bei `hospiceVolunteerSupport` zusätzlich 385645004 Accepted) und die Kardinalität 0..*?
- **Optionen:** a) als Vorschlag bestätigen und vor der Freigabe drei Lücken schließen; b) als Vorschlag bestätigen ohne Änderung.
- **Empfehlung:** a). (1) `caregiverSupportOffer`: den Status als eigene Komponente neben die Unterstützungsart stellen (R6), nicht in dieselbe Werteliste. (2) Beide: ein FHIR-Ziel für den Status ergänzen; abgelehnt und nicht angeboten als Procedure status not-done mit statusReason, angeboten als ServiceRequest mit authoredOn, angenommen über ServiceRequest.status active bzw. EpisodeOfCare. (3) Bindung angleichen: Status-Komponente extensible; die Unterstützungsart bei `caregiverSupportOffer` nur dann example, wenn die Liste Beispiele der Quelle bleibt.
- **Begründung:** Die Codings eines CodeableConcept sind gleichbedeutende Kodierungen, sodass Art und Status nicht zugleich darin stehen können, und Procedure.status bzw. ServiceRequest.status nehmen Offered, Declined oder Accepted nicht auf.

#### D82 – Opioidtherapie als eigenes Element (`opioid-eigenes-element`)

- **Gegenprüfung:** gehalten (Begründung berichtigt).
- **Elemente:** `opioidTherapyStatus`, `currentMedicationPlan`, `laxativeProphylaxisWithOpioid`, Kopie `opioidDailyOmme`.
- **Frage:** Wird `opioidTherapyStatus` aufgenommen, oder reicht die Ableitung aus dem Medikationsplan?
- **Optionen:** eigenes Element; kein Element, Ableitung aus `currentMedicationPlan`.
- **Empfehlung:** Eigenes Element. In `issues[0]` „bei der Freigabe bestätigen“ durch die Entscheidung ersetzen. In `issues[1]` den Nenner von QI 3 vollständig angeben: Patient:innen mit der Diagnose „nicht heilbare Krebserkrankung“ (APV und SPV) mit Opiatmedikation (Tab. 75, S. 639); dafür braucht es auch `incurableDiseaseStatus` und `palliativeCareTier`. Denselben unvollständigen Nenner in `laxativeProphylaxisWithOpioid.issues` berichtigen.
- **Begründung:** `currentMedicationPlan` ist eine einzige Referenz (1..1) auf den ganzen Plan, der Entwurf übernimmt die Opioide aus den MedicationStatements ohne Doppelerfassung, und ein anderes Opioid-Element gibt es nicht.

#### D83 – WHO-Stufe der Opioide (`opioid-who-stufe`)

- **Gegenprüfung:** gehalten (Inhalt der Tabelle berichtigt).
- **Elemente:** `opioidTherapyStatus`.
- **Frage:** Wie wird die WHO-Stufe bestimmt? Es gibt keinen Standardcode.
- **Optionen:** feste Zuordnung Wirkstoff → Stufe in `value_set.notes` (abgeleitet); Komponente mit lokalen Codes; WHO-Stufe streichen.
- **Empfehlung:** Feste Zuordnung in `value_set.notes`; die Stufe ist eine abgeleitete Angabe ohne eigenes Feld (nicht „Komponente“). Stufe II: Tramadol N02AX02, Tilidin/Naloxon N02AX51 (Tab. 15, S. 189), Dihydrocodein N02AA08 (S. 189), Codein N02AA59 bzw. N02AJ06 (S. 188–189; laut S. 190 nicht als Stufe-II-Mittel einsetzen). Stufe III: Morphin, Oxycodon (auch N02AA55), Hydromorphon (S. 190; Empf. 10.5), Levomethadon (Empf. 10.6), Methadon (S. 193), Fentanyl, Buprenorphin (Empf. 10.10). Tapentadol N02AX06 → Stufe III ausdrücklich als projektseitige Festlegung kennzeichnen. Hinweis auf Tab. 15: Morphin ≤ 30, Oxycodon ≤ 20 und Hydromorphon ≤ 4 mg/d wirken wie Stufe II, die Einstufung bleibt III; eine Auswertung nach Dosis ist aus `opioidDailyOmme` ableitbar. `issues[2]`: offen bleibt nur Tapentadol.
- **Begründung:** QI 3 braucht die Stufe nicht, eine eigene Erfassung würde doppeln, und die Leitlinie ordnet Tapentadol keiner Stufe zu.

#### D84 – Codearten unter einer Bindung (`opioid-codearten-bindung`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `opioidTherapyStatus`, `illnessDisclosureStatus`, `fatigueIntensity`, `constipationAssessment`, `malignantWoundAssessment`.
- **Frage:** Unter einer Bindung stehen Wirkstoffe, eine Prozedur und Applikationswege; die Rolle steht nur in `value_set.notes`. Beibehalten oder trennen?
- **Optionen:** beibehalten, Rollen in `value_set.notes`; nur ATC in den Codings; Schema um eine Rolle je Coding erweitern.
- **Empfehlung:** Beibehalten, Rollen in `value_set.notes`; in den vier anderen Entwürfen nichts ändern. Eine Rolle je Coding im Schema höchstens später katalogweit mit eigener Freigabe.
- **Begründung:** `value_set.codings` sind laut Schema beispielhafte Codings ohne ValueSet-Ressource, gemischte Codearten mit erklärter Rolle gibt es schon im Bestand (`currentMedicationPlan`), und so prüft `verify-terminology.py` die Wegcodes weiter mit (41/41 OK).

#### D85 – EDQM-Codes für den Applikationsweg (`opioid-edqm-applikationsweg`)

- **Gegenprüfung:** gehalten.
- **Elemente:** `opioidTherapyStatus`.
- **Frage:** Sollen die Applikationswege auch als EDQM Standard Terms angegeben werden?
- **Optionen:** EDQM neben SNOMED in `value_set.notes` und im MII-Mapping; EDQM als Codings (Kürzel `edqm` in `scripts/_codesystems.py`, eigene Freigabe); nur SNOMED.
- **Empfehlung:** Option 1. Pfad: `MedicationStatement.dosage.route.coding:EDQM (bevorzugt) und coding:SNOMED`. Codes: oral 20053000, Sonde (PEG, Magensonde) 20013500, transdermal 20070000, subkutan 20066000, intravenös 20045000, rektal 20061000, intrathekal 20042000, epidural 20009000.
- **Begründung:** Das MII-Profil Medikation 2026.0.0 bindet den EDQM-Slice preferred an die IPS-Werteliste, alle 8 Codes sind dort am MII TermServ gültig, und `scripts/_codesystems.py` kennt `edqm` nicht.

#### D86 – Welche Opioide zählen für QI 3 (`opioid-methadon-atc`)

- **Gegenprüfung:** geändert (war „bestätigen“).
- **Elemente:** `opioidTherapyStatus`.
- **Frage:** Zählen für QI 3 auch Substitutionsopioide (Buprenorphin N07BC01/N07BC51, Diamorphin N07BC06) und antitussive Opioide (z. B. Codein R05DA04)?
- **Optionen:** a) nein: N02A sowie Methadon N07BC02 und Levomethadon N07BC05 (Stand `constraints_de`); b) ja: `constraints_de` entsprechend erweitern.
- **Empfehlung:** Keine Empfehlung; fachliche Wahl bei der Freigabe. In jedem Fall festhalten: Die Abfrage läuft über N02A und die einzelnen Opioide aus N07BC, nicht über die ganze Gruppe N07BC (sie enthält Lofexidin N07BC04, kein Opioid). `value_set.notes` und `issues[3]` bleiben.
- **Begründung:** QI 3 zählt jedes Opioid unabhängig von der Indikation, die Grenze zu Substitutions- und Hustenmitteln ist aber nicht festgelegt.

## Noch nicht umgesetzte Folgerungen

Diese Punkte brauchen keine Wahl, aber eine Freigabe, bevor sie in die Entwürfe kommen.

| Nr. | Punkt | Element | Änderung |
|---|---|---|---|
| F1 | `robinson-tnm9` | `stageIIIAN2Subgroup` | In `issues[0]` den Satz „Vor Aufnahme klären, ob die QI auf N2a/N2b umgestellt werden …“ ersetzen durch: „Ob die QI auf N2a/N2b umgestellt werden, entscheidet die Leitliniengruppe; bei der nächsten Fassung der S3-LL und beim finalen DKG-Datenblatt 2027 prüfen (Entscheidung 9 a). In TNM 9 liegt T1 N2a im Stadium IIB (Tab. 26).“ R10. Grund: Entscheidung 9 a) nimmt das Element auf; der bisherige Satz widerspricht ihr. |
| F2 | `tnm-wertelisten-luecken` | `clinicalTnmClassification` | In `issues` den Hinweis wie in pTNM ergänzen: „Werte offen: Tis (AIS) und Tis (SCIS) stehen nicht in der MII-Werteliste der T-Kategorie 2026.0.3 (nur Tis).“ R10. pTNM bleibt unverändert. Die Meldung an die MII steht unter „Außerhalb“; pM0 nicht als Lücke melden (nach UICC keine gültige Kategorie). |
| F3 | `fundstellen-empf-6-18-6-25` | `tissueSamplingProcedure` | Empf. 6.18 und 6.25 bleiben in Verfahrens- und Ergebnis-Elementen (R5). Den Satz „… ob sie bei den Ergebnis-Elementen zusätzlich stehen bleiben, bei der Integration abgleichen“ ersetzen durch: „Fundstellen Empf. 6.18 und 6.19 (aus mediastinalNodalStagingProcedure) und Empf. 6.25 (aus pleuralEffusionWorkup) hier für das Verfahren übernommen. Empf. 6.18 steht zusätzlich bei <Ergebnis-Element je Station> (pathologische Evaluation, Ergebnis je Station), Empf. 6.25 bei <Zytologie-Element> (ätiologische Abklärung, zytologisches Ergebnis).“ Namen nach D5 einsetzen; vorhandene Klammer „Folgerungen aus der Gesamtprüfung (…)“ erweitern (R10). |
| F4 | `tod-therapiebedingt-fragecode` | `treatmentRelatedDeath` | Folgt aus r3-3 a): Frage „Tod therapiebedingt?“ als Komponente der Observation, Antworten 373066001 \| 373067005 \| 261665006; der Fragecode nicht in `value_set.codings`. Die Form folgt D1: bei D1 c) im Katalog nur Text, Code erst in der FHIR-Umsetzung; bei D1 a) lokaler Code `treatment-related-death-attribution` in `value_set.notes` und im fhir-r4-base-Pfad (`Observation.component.code`). In `issues` („Codes offen“) die erneute Suche ohne Treffer (LOINC und SNOMED, 2026-12-05) nennen. |
| F5 | `ue-ctcae-version` | Kopien `adverseEventCtcae`, `adverseEventCtcaeGrade` | Die Annahme „MII 2026.0.3 kennt keine CTCAE-Version“ war falsch; in `adverseEventCtcaeTreatment` ist sie berichtigt. In den beiden Kopien meint der Satz „in 2026.0.3 noch nicht enthalten“ nur die Extension: `AdverseEvent.event.coding.version` (CTCAE-Version, oBDS 15.3) ergänzen. Grad 2 bleibt 6736007, wie im Zwilling `adverseEventCtcaeGrade`. |

## Bei der Freigabe zu bestätigen

Je Punkt ein Satz. Keine Dateiänderung nötig, außer wo eine Bedingung genannt ist.

| Element(e) | Punkt | Zu bestätigen |
|---|---|---|
| `advanceCarePlanning` | `acp-v02-gemeinsam-freigeben` | v0.2 nur zusammen mit den Kopien `advanceDirectiveDocument`, `treatmentDecisionDocumentation`, `treatmentIntent`, `patientGoalsAndPreferences` und dem Entwurf `preferredPlaceOfCareAndDeath` freigeben. |
| Kopien mit Verweis auf Entwürfe | `freigabe-vorbehalt-entwurfsverweise` | Zuerst über den Entwurf, dann über die Kopie entscheiden; bei Ablehnung Satz und Beziehung in der Kopie entfernen (20 Kopien, 23 Entwürfe). |
| Kopien mit reinen Ergänzungen (z. B. `curativeTreatmentModality`) | `kopien-ergaenzungen-bestaetigen` | Je Kopie bestätigen; kein weiterer Versionssprung nötig, außer bei Bedeutungsänderung nach D28 oder D65. |
| `psychoOncologyContact` | `psychoonc-contact-mapping` | Das oBDS-Mapping an erster Stelle ist unbedenklich; kein Skript liest das erste Mapping als primäres Ziel. |
| `ecogPerformanceStatusDiagnostics` | `ecog-karnofsky` | Bei Erstdiagnose nur ECOG; der Karnofsky-Index fehlt in dieser Phase. |
| `ecogPerformanceStatusDiagnostics` | `ecog-zeitpunkt` | Ein ECOG-Wert je Erstdiagnose, erhoben vor Beginn der Ersttherapie. |
| `systemicTherapyRegimenTreatment` | `regime-chemo-rct` | Die Chemotherapie der definitiven Radiochemotherapie gehört in dieses Element; `issues[2]` bleibt bis dahin offen. |
| `systemicTherapyRegimenTreatment` | `regime-kennzahlen` | QI 3, 13, 14, 16 und KN 28 gehören in die Auswertungsschicht; bei D28 a) stehen die Erstlinien-Fundstellen nur noch im Entwurf. |
| `responseAfterChemoradiotherapy` | `ansprechen-abgrenzung` | Abgrenzung zu `postInductionRestaging`, `currentTumorStatus` und `postInductionEvaluationDate` ohne Beziehung. |
| `responseAfterChemoradiotherapy` | `ansprechen-qi-fundstellen` | Nenner von QI 13 und QI 15 in der Auswertungsschicht; nicht übernommene Fundstellen in `issues[5]`; `issues[3]` nach D44 anpassen. |
| `postoperativeComplication` | `postop-kennzahlen-tod` | KN 14 aus Operations- und Sterbedatum, KN 15 aus den Werten; Clavien-Dindo V und `treatmentRelatedDeath` verweisen aufeinander. |
| `postoperativeComplication` | `postop-codes-naeherung` | 1366730005 bleibt Näherung für die Bronchusstumpfinsuffizienz, eindeutig über das oBDS-Kürzel. |
| `postoperativeComplication` | `postop-zeitbezug-ichom` | Das Element folgt der 30-Tage-Definition der S3-LL; der 6-Monats-Bezug von ICHOM steht in `issues[6]`. |
| `socialServiceCounselling` | `sozialdienst-modellierung` | Beratungen während der Diagnostik hier, „kein Kontakt“ als not-done, Basisprofil Prozedur, keine Beratungsinhalte. |
| `presentingSymptom` | `presentingsymptom-verwandt` | Nur verwandt mit `reasonForEncounter` und `followUpHistoryFinding`; kein G1-Gegenstück, keine Beziehung. |
| `oligometastaticDiseaseStatus` | `omd-metachron` | 255215002 Asynchronous als gekennzeichnete Näherung für „metachron“. |
| `hivCoinfectionMonitoring` | `hiv-verweis-risikofaktoren` | `dependsOn riskFactorAndAlert` erst nach Freigabe der Ergänzung; bei Ablehnung den Hinweis umformulieren („Voraussetzung HIV-Infektion im Katalog nicht erfasst“), nicht streichen. |
| `diagnosticReferenceLevelExceedance`, `somatostatinReceptorImaging`, `bodySurfaceArea`, `remissionPressureAssessment`, `biologicallyEffectiveDose` | `nicht-zur-aufnahme` | In der Freigabeliste als „nicht zur Aufnahme empfohlen“ markieren (r3-7, r4-7, r4-8, r4-9); bei Zustimmung zu D13, D21 und D35 kommen `occupationalCarcinogenExposure`, `molecularActionabilityTier` und `palliativeRadiotherapyIndicationReview` hinzu. |
| `cancerRegistryNotification`, `cancerRegistryPatientInformation` | `register-landesrecht` | Aufnahme mit Hinweis auf sächsisches Landesrecht; vor Einsatz in anderen Ländern deren Krebsregistergesetze prüfen. |
| `resectionPathologyReport` | `resektatbericht-loinc` | Allgemeiner LOINC 11529-5 „Surgical pathology study“, weil LOINC 2.83 für die Lunge nur einen Biopsie-Bericht kennt. |
| `resectionSpecimen` | `resektat-praeparat-werte` | Vier Resektionsarten, Lymphknotendissektat 399649002 und Größe in drei Dimensionen als Komponente. |
| `lymphNodeDissectionExtent` | `lnd-teil-der-resektion` | Nur als Teil einer Resektion; invasive Staging-Eingriffe erfasst `tissueSamplingProcedure`. |
| `specimenAdequacyForBiomarkerTesting` | `specimen-adequacy-grundlage` | Empf. 6.64 und Onkopedia NSCLC Kap. 5.3.3.2 tragen das Element; Priorität B. |
| `resectabilityClassification` u. a. | `codeluecken-text` | Werte ohne Standardcode als Text in CodeableConcept mit extensible; Codes nur bei Bedarf und nach der Regel aus D1. |
| `surgeryUrgency` | `surgery-urgency` | Priorität C und `dependsOn lungResectionProcedure`, Grundlage MII-Extension (oBDS 13.6 noch nicht in Kraft); Kardinalität nach D4. |
| `operabilityAssessment` | `operabilitaet-kap-6-7` | Die Fundstelle Kap. 6.7 (ausgesetzt) bleibt mit Hinweis; nach D25 kann der Hinweis „tragend sind Empf. 8.26 und 8.31“ dazukommen. |
| `radiotherapyCourse` | `strahlenserie-haspart-bed` | `hasPart biologicallyEffectiveDose` entfernen, wenn dieser Entwurf abgelehnt wird. |
| `emetogenicRiskLevel`, `febrileNeutropeniaRiskClass` | `risikoklassen-ereigniscode` | Der Code des vorhergesagten Ereignisses bleibt in der Werteliste; `value_set.notes` erklärt seine Rolle. |
| `treatmentRelatedDeath` | `tod-therapiebedingt-obds-20-2` | Ein therapiebedingter Tod zählt in `causeOfDeath` als tumorbedingt (J); dieses Element ergänzt Ursache und Bezugsbehandlung. |
| `vitalStatus` | `vitalstatus-mii-codes` | Die sieben MII-Werte über uri ohne Codings; die Versionsdifferenz zwischen TermServ und Paket ändert nichts. |
| `oncologicalBaselineScreening` | `basisscreening-verknuepfung` | hasPart/isPartOf erst nach Freigabe von Sammel- und Dimensions-Element (r4-4); der Dimensions-Code ist schon angeglichen. |
| `oncologicalBaselineScreening` | `baseline-screening-2027` | Die Vorschau EB 1.2.13 (2027) genügt nach Entscheidung 16 a); die finale Fassung erneut prüfen. |
| `psychosocialDistressScreening` | `codes-offen` | Cut-offs nach Tab. 8 der S3-LL Psychoonkologie (Distress-Thermometer 0–4 unauffällig, 5–10 auffällig) und für die anderen Instrumente bestätigen; Instrument ohne Code als Text (Regel D1). |
| `psychosocialDistressScreening`, `depressionScreening` | `phq9-darstellung` | Der PHQ-9 ist im Mapping einheitlich (method 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“, Score 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“); katalogweit festlegen, ob Score-Codes in codings oder notes stehen. |
| `psychoOncologySupportInformation` | `empf-877-kontext` | Empf. 8.77 und Kap. 7.3.2 bleiben ergänzende Fundstellen. |
| `psychoOncologySupportInformation`, `selfHelpGroupInformation` | `zeitpunkt-erstvorstellung` | Den Zeitpunkt „Erstvorstellung in der Nachsorge“ als Vorschlag bestätigen oder streichen. |
| `dyspneaMeasurementContext` | `atemnot-weitere-skalen` | Kategoriale Skala, VAS und modifizierte Borg-Skala sind zurückgestellt (ergaenzungen-20 c). |
| `depressionScreening`, `anxietyScreening` | `screening-werte-und-instrumente` | Ergebniswerte, Zwei-Fragen-Regel, Zuordnung der MIDOS-Stufen und PHQ-9 nur über `phq9DepressionScore`. |
| `depressionScreening`, `anxietyScreening` | `g1-weitere-phasen-r4-10` | Elemente für weitere Phasen erst, wenn die Phase bearbeitet wird. |
| Entwürfe aus ng4 (z. B. `depressionScreening`) | `abgrenzung-verwandte-elemente-ng4` | Als verwandt bestätigen; einzige Nah-Dublette ist die gewollte Teilangabe `phq9DepressionScore`. |
| u. a. `constipationAssessment` | `zuschnitt-komponenten` | Teilangaben wie Stuhlfrequenz, CAM-Ergebnis, Empfänger:in, Instrument oder Akuität bleiben Komponenten (R6). |
| `decisionMakingCapacity` u. a. | `statement-einstufung` | Konsensbasierte Statements als EK, evidenzbasierte als „Statement“ mit Evidenzlevel. |
| `palliativeSedation`, `icdDeactivation`, `lastTumorSpecificTherapyDate` | `snomed-codes-mii-prozedur` | 440341000146104, 1371279004 und 61371000210101 bleiben; neu prüfen, wenn MII Prozedur die SNOMED-Version wechselt. |
| `icdDeactivation` | `icd-deactivation-vorbedingung` | Ein implantierter ICD (443325000) ist Vorbedingung, kein Wert. |
| `placeOfDeath` | `place-of-death-werte` | Die Ortscodes passen (42665001 Pflegeheim, 264362003 Zuhause). |
| `palliativeCareOfferDate` | `palliativangebot-phase` | Phase surveillance; ein G1-Element in treatment erst bei Bearbeitung dieser Phase. |
| `palliativeCareOfferDate` | `palliativangebot-esmo-ers` | ESMO und ERS 2023 nur als Hinweis in `issues`. |
| `spiritualCareDocumentation` | `spiritual-werteliste-codes` | 710909002 bleibt; Wechsel auf 1303151002 bzw. 1303149001 erst, wenn das MII-ValueSet für Prozeduren sie enthält. |
| `opioidTherapyStatus` | `opioid-indikation` | Die Indikation ist nicht Inhalt des Elements; bei Bedarf `MedicationStatement.reasonCode`. |
| `opioidDailyOmme` | `opioiddailyomme-dependson` | `dependsOn opioidTherapyStatus` bestätigen; bei Ablehnung von `opioidTherapyStatus` streichen. |
| `opioidTherapyStatus` | `leitlinientext-stichprobe` | Die Textfassung der S3-LL Palliativmedizin bestätigt Empf. 10.3, 10.4, 10.10–10.19, QI 3 und Kap. 9.2; Onkopedia nicht erneut gelesen. |
| u. a. `ecogPerformanceStatusDiagnostics` | `abgeleitete-kennzahlen` | KN 6, 22, 30 und die QI-Anteile stehen nur als Hinweis; abgeleitet wird in der Auswertungsschicht. |
| `ecogPerformanceStatusDiagnostics`, `palliativeNeedsAssessmentTreatment` | `fundstellen-ohne-zitat` | Fundstellen ohne Zitat, weil kein Zitat in `kandidaten.json` steht (R7); ICHOM ist dort keine Pflichtgrundlage. |
| alle zusätzlichen Entwürfe | `dubletten-vollstaendigkeit` | Keine echte Dublette, 69/69 Fragen umgesetzt; einzige Pflichtfundstelle ohne `evidence` ist KN 14; `psychoOncologyCareDocumentation` siehe D55. |

## Umgesetzte Folgerungen

Alle 24 Folgerungen sind umgesetzt. Pfade relativ zu `entwuerfe/`, Berichte relativ zum Prüfordner. In jeder geänderten Entwurfsdatei steht der Zusatz „2026-12-04: Folgerungen aus der Gesamtprüfung (…)“ genau einmal (R10).

| Punkt | Dateien | Änderung |
|---|---|---|
| `pathologySpecimen-wortlaut-uebernahme` | `neu/diagnostics/pathologySpecimen.yaml` | Resektat-Codes und Fundstellen Empf. 6.46/Tab. 47 in `value_set.notes` und `issues[2]` als „in resectionSpecimen übernommen“ nachgeführt. |
| `pathologyspecimen-mcode-notiz` | `neu/diagnostics/pathologySpecimen.yaml` | mCODE-Notiz wortgleich wie in `resectionSpecimen`: v2-0487 hat nur allgemeine Typen; ein passender v2-0487-Code gehört ins CodeableConcept, der SNOMED-Code zusätzlich. |
| `histologicGrade-obds-meldeweg` | `neu/treatment/histologicGrade.yaml` | oBDS-Mapping: Pathologie- und OP-Meldung zuerst, Diagnosemeldung nur bei Erstdiagnose am Resektat. |
| `resektatbericht-fundstellen-pdl1` | `neu/treatment/resectionPathologyReport.yaml` | `issues[3]`: „molekular: QI 10, Empf. 6.58; PD-L1: Empf. 8.49 vor adjuvanter Immuntherapie“, wie in `structuredPathologyReport`. |
| `onkopedia-sclc-mediastinoskopie` | `neu/diagnostics/tissueSamplingProcedure.yaml`, `neu/diagnostics/mediastinalNodalStagingProcedure.yaml` | Onkopedia SCLC Tab. 2, Stufe 4, Zeile „Mediastinoskopie“ (S. 11) als Fundstelle ohne umgesetzte Angabe in `issues` (R5); veralteten Abgleich-Satz in `mediastinalNodalStagingProcedure.issues[2]` ersetzt. |
| `robinson-dependsOn-tnmStage` | `neu/diagnostics/stageIIIAN2Subgroup.yaml` | `dependsOn mihub.lung.primarycare.tnmStage.v0.1` ergänzt, weil das Stadium IIIA nach R2 nur dort steht. |
| `tnm-auflage-mii-hinweise` | `neu/treatment/pathologicalTnmClassification.yaml` | Auflage als Wert aus `mii-vs-onko-tnm-version`, SNOMED 1386333000 nur als Beispiel; Hinweis zur Auflagen-Werteliste wie in cTNM; Codings unverändert (14). |
| `offlabel-osimertinib` | `neu/treatment/offLabelUse.yaml` | Fundstelle Onkopedia NSCLC Kap. 6.1.4.4 aus `evidence` in `issues` verschoben (Osimertinib nach Radiochemotherapie seit Dezember 2024 in der EU zugelassen); Komponente „Antrag auf Kostenübernahme“ als Vorschlag gekennzeichnet; Prüfeintrag 5 → 4 Fundstellen. |
| `radiotherapycourse-anlass` | `neu/treatment/radiotherapyCourse.yaml` | Anlass der Bestrahlung über `Procedure.reasonReference` im MII- und FHIR-R4-Mapping; Satz in `instruction_de` (r3-4). |
| `paravasat-15-dokumentationspunkte` | `neu/treatment/extravasationEvent.yaml` | Alle 15 Dokumentationspunkte der Empf. 12.20 (S. 624) in `instruction_de`; `issues[0]`: mit der Quelle abgeglichen. |
| `dimensionscode-basisscreening` | `neu/treatment/oncologicalBaselineScreening.yaml`, `neu/follow-up/psychosocialDistressScreening.yaml` | Dimensions-Code „psychosoziale Belastungen“ in `value_set.notes` auf 58351000087105 angeglichen; Hinweis im Dimensions-Element nachgeführt. |
| `qi11-seite-dateofdeath` | `neu/palliative/dateOfDeath.yaml` | Seitenangabe der Fundstelle QI 11 auf S. 641–642. |
| `acp-history-zusammenfuehren` | `ergaenzungen/palliative/advanceCarePlanning.yaml`, `10-gesamtpruefung/ergaenzungen.md` | Unveröffentlichten history-Eintrag 0.1.1 in 0.2.0 zusammengeführt; Version 0.2.0 und id v0.2 unverändert; Bericht um „Folgerungen aus der Gesamtprüfung“ ergänzt. |
| `spiritualneeds-mapping-notiz` | `ergaenzungen/palliative/spiritualNeedsAssessment.yaml` | „analog advanceCarePlanning“ aus der Mapping-Notiz gestrichen, Regel wörtlich unverändert; offenen Punkt entfernt. |
| `dyspnea-proxy-verweis` | `ergaenzungen/palliative/dyspneaIntensityNrs.yaml` | `constraints_de` verweist für die Fremdeinschätzung auf den Entwurf `dyspneaProxyAssessment` (gilt nur bei dessen Freigabe). |
| `angst-fremdeinschaetzung` | `ergaenzungen/palliative/anxietyHadsScore.yaml`, `neu/palliative/anxietyScreening.yaml` | Fremdeinschätzung der Angst (Empf. 17.4) als im Entwurf `anxietyScreening` beantwortet gefasst (ergaenzungen-19 a); „Bei der Freigabe bestätigen“ gestrichen. |
| `vertretung-fhir-rolle-kbv` | `neu/palliative/healthCareProxyPerson.yaml` | KBV-Mapping mit geprüftem Profilstand: provision.actor 1..*, Rolle 54056000 Trustee als Muster, Ziel `KBV_PR_MIO_ULB_RelatedPerson_Contact_Person`. |
| `g1-gegenhinweis-kopien` | `ergaenzungen/palliative/treatmentDecisionDocumentation.yaml`, `ergaenzungen/surveillance/laboratoryPanelSurveillance.yaml`, `ergaenzungen/surveillance/ecogPerformanceStatusSurveillance.yaml` | G1-Satz zu `sharedDecisionDocumentation`, `baselineLaboratoryPanel` bzw. `followup.ecogPerformanceStatus` ergänzt. |
| `ecog-loinc-antwortcodes` | `ergaenzungen/follow-up/ecogPerformanceStatus.yaml`, `ergaenzungen/surveillance/ecogPerformanceStatusSurveillance.yaml`, `neu/diagnostics/ecogPerformanceStatusDiagnostics.yaml` | Richtige LOINC-Antwortcodes LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“ (Liste LL529-9 „ECOG_Performance status“) in den Mapping-Notizen der Kopien; der Entwurf verweist auf die Berichtigung. |
| `kopie-adverseeventctcae-vorgemerkt` | `ergaenzungen/surveillance/adverseEventCtcae.yaml` | „Für diesen Entwurf vorgemerkt“ ersetzt durch „Übernommen in adverseEventCtcaeTreatment: …“ (Fundstellen, Codes, oBDS-Pfad geprüft). |
| `regime-therapieart-protokoll` | `ergaenzungen/surveillance/systemicTherapyRegimen.yaml`, `neu/treatment/systemicTherapyRegimenTreatment.yaml` | Therapieart (oBDS 16.3) und Protokoll (oBDS 16.4) als Komponenten wie im G1-Zwilling; offen bleibt nur die Verknüpfung der Intention. |
| `abgrenzungen-dokumentiert` | `ergaenzungen/follow-up/rehabilitationAndSocialCounselling.yaml` | Satz „Abgrenzung … klären“ geschlossen: Reha und Sozialrecht hier, Beratungsangebot in `psychosocialCounsellingOffer`, durchgeführte Beratung in `psychoOncologyContact`. |
| `r4-bericht-zaehler` | `10-gesamtpruefung/r4.md` | „33 Dateien geändert, 7 unverändert“; `biologicallyEffectiveDose` aus der Liste der unveränderten genommen; abhängige Stellen angepasst. |
| `bericht-socialservice-geplant` | `09-entwuerfe/ng3.md` | „(geplant, treatment)“ ersetzt durch „(treatment, Entwurf)“. |

**Berichtigungen aus der Gegenprüfung** (2026-12-05; Codes, Versionen und ids unverändert):

- `ergaenzungen/surveillance/systemicTherapyRegimen.yaml`: Den MII-Mapping-Pfad an die Komponenten angeglichen (Therapieart über `Procedure.code.coding:systemische_therapie_art`, Protokoll über `Procedure.usedCode`); Notiz und history-Notiz angepasst; `ergaenzungen.md` nachgeführt.
- `neu/diagnostics/tissueSamplingProcedure.yaml`, `issues[5]`: Stufe 4 „Feststellung der intrathorakalen Tumorausbreitung“ genannt, damit der Eintrag nicht der Fundstelle Stufe 2 widerspricht.
- `neu/treatment/spreadThroughAirSpaces.yaml`, `issues[0]`: STAS steht in S3-LL 5.1 Kap. 8.3.2, S. 217 (noch nicht in `kandidaten.json`); history-Zusatz.
- `neu/treatment/adverseEventCtcaeTreatment.yaml` (`issues[4]`, `issues[5]`, MII-Pfad, history) und `neu/treatment/extravasationEvent.yaml` (`value_set.notes`, history): CTCAE-Version über `AdverseEvent.event.coding.version` (oBDS 15.3); ohne MedDRA-Code bleibt nur Text.
- `10-gesamtpruefung/r4.md`: „6 Punkte offen“ zu „5 Punkte“ berichtigt.

## Außerhalb der Entwürfe

Jeder Punkt braucht eine eigene Freigabe.

1. **Audit-Log** (`audit-log-18`): `docs/audit-log.md` §18 anlegen (AGENTS.md Regel 3: Element-ID, Änderungstyp, Quelle, Begründung, Datum). Alle Entwürfe und Kopien verweisen darauf.
2. **Glossar §21** (`glossar-21-kardinalitaet`): Lesart der Kardinalität „0..* je Patient:in“ für Linien und Serien festhalten (21 Entwürfe verweisen darauf; nach D4 weitere 8).
3. **Glossar, neue Begriffe** (`glossar-neue-begriffe`, AGENTS.md Regel 5): r- und a-Symbol (nach D22 auch m), WHO-Stufenschema, EDQM, OPS 8-98e/8-98h, ACP-Status, GAD-2, Whooley-Test, Clavien-Dindo, ICHOM, per-specimen, SPV, DN4, painDETECT; ACP-Code 713600000 → 713603004.
4. **Bestandselemente ohne Kopie** (`bestand-gegenverweise-ohne-kopie`): bei Übernahme eines Entwurfs `hasPart` bzw. den G1-Satz im Bestandselement ergänzen (nicht brechend, Patch-Version): `tumorBoardDecision` (8 Entwürfe), `cancerTreatmentHistory` (4), `tnmStage` (2), `diagnosticReportDocument` (2) und 14 G1-Hinweise. Dazu `ctThoraxFinding`: Hinweis zum Auslöser nach D43 bei dessen nächster Version.
5. **Release-Notizen** (`acp-release-zaehler`): bei Übernahme von `advanceCarePlanning` v0.2 die Zähler in `docs/releases/v0.2.0-rc.1.md` anpassen (16 → 17 mit 0.2.0, 35 → 34 mit 0.1.1), die neue id nennen und die 4 Bestandselemente umstellen, die noch auf v0.1 verweisen.
6. **Meldung an die MII, ECOG** (`ecog-conceptmap-mii-meldung`): Die Maintainer:in meldet den Fehler in `mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc` (2026.0.3); richtig sind LA9622-7 „Fully active, able to carry on all pre-disease performance without restriction“, LA9623-5 „Restricted in physically strenuous activity but ambulatory and able to carry out work of a light or sedentary nature, e.g., light house work, office work“, LA9624-3 „Ambulatory and capable of all selfcare but unable to carry out any work activities. Up and about more than 50% of waking hours“, LA9625-0 „Capable of only limited selfcare, confined to bed or chair more than 50% of waking hours“, LA9626-8 „Completely disabled. Cannot carry on any selfcare. Totally confined to bed or chair“.
7. **SAPV im Bestand** (`sapv-code-bestand`): bei der nächsten Bearbeitung von `ongoingSupportiveServices` 395086005 für die SAPV ergänzen oder 1148679005 ausdrücklich als allgemeine SPV kennzeichnen.
8. **Prozentwerte im Bestand** (`bestand-prozent-quantity`): `dlcoPercentPredicted`, `fev1PercentPredicted`, `weightChangePercent` auf Quantity mit `%` (R3); brechend nach howto §C (0.2.0, id v0.2), Verweise nachziehen.
9. **Stammdaten-Lücke** (`anamnese-stammdaten-luecke`): bei Übernahme von `familyHistoryOfCancer` und `occupationalHistory` den offenen Punkt „Fachliche Lücke“ in `patientContactMasterData` durch Verweise auf die neuen Elemente ersetzen.

**Weitere Hinweise aus der Gegenprüfung:**

10. **Meldung an die MII, TNM:** M1c1/M1c2 und Tis (AIS)/Tis (SCIS) fehlen in den Wertelisten 2026.0.3 (F2); pM0 nicht melden.
11. **`kandidaten.json`** (im Prüfordner, kein Entwurf): Nachträge nach R7 bei Zustimmung zu D17 (Tab. 46), D18 (oBDS Feld 6.6), D21 (S3-LL Kap. 8.3.2) und gegebenenfalls D10 (Tab. 41).
12. **Bestand mit Verweis auf `systemicTherapyRegimen.v0.1`** (`therapyLineNumber`, `postInductionEvaluationDate`, `currentMedicationPlan`, `cancerTreatmentHistory`): bei D28 a) umstellen.
13. **Berichte im Prüfordner:** `00-uebersicht.md` bei D3 a) an zwei Stellen; Kurzfassung von R2 in `01-entscheidungen.md` bei D22 a); „Geänderte ids“ und „Offen“ in `02-umsetzung.md` bei D5, D27 und D30.
14. **Skripte und Schema:** `scripts/_codesystems.py` und die Schema-Beschreibung nur bei D44 Option a) bzw. D85 Option 2 (beide nicht empfohlen).

## Erledigt

28 Punkte, im aktuellen Dateistand nachgeprüft: `resektat-sammelelement`, `ptnm-ctnm-zusaetze-abgleich`, `resektat-material-codes-uebernommen`, `ptnm-nach-r2`, `mnsp-codehinweis-veraltet`, `g1-ziele-gegenverweise`, `r5-geplante-ziele-aufgeloest`, `causeOfDeath-treatmentRelatedDeath-abgleich`, `verification-fundstellenzahl-aktualisiert`, `g2-haspart-in-kopien`, `laxans-dependson-opioidtherapie`, `g1-g2-gegenverweise-ng1`, `ue-polyneuropathie`, `g1-hinweise-beidseitig`, `g2-distress-gegenverweis`, `selbsthilfe-kopie-reha`, `g2-gegenverweise-ng4`, `spiritual-empf-19-3-fundstelle`, `opioid-dependson-aufgeloest`, `atemnot-fundstelle-kap92`, `integrationsschritt-behebungen`, `zaehler-02-aktuell`, `postinduction-g1-zeile`, `metastasis-confirmation`, `vital-status-werteliste`, `last-therapy-phase`, `kopien-entscheidungen-umgesetzt`, `acp-v02-gemeinsam-uebernehmen`.

## Prüflauf

Entwurfsprüfung (Schema und Konsistenzregeln von `scripts/validate.py`) über `entwuerfe/neu` und `entwuerfe/ergaenzungen` zusammen nach Abschluss dieser Liste: **228/228 OK** (186 Entwürfe, 42 Kopien). Diese Liste ändert keine Entwurfsdatei.
