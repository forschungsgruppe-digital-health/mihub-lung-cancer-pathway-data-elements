# Quellen-Extraktion 09-ng4: zusätzliche Entwürfe nach der Gesamtprüfung – Palliativ: Psyche, Bedarf und Versorgungsstruktur (palliative)

- **Datum:** 2026-12-04
- **Auftrag:** Neue Entwürfe: jetzt entwerfen; Entscheidungen 2026-12-04 (`10-gesamtpruefung/01-entscheidungen.md`, Abschnitt „Zusätzliche Entwürfe“; Fragen ergaenzungen-4, -5, -9, -11, -19, -26)
- **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft
- **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element
- **Ablage:** `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/<name>.yaml`

## Überblick

Alle sechs beauftragten Elemente sind als Entwurf der Phase `palliative` angelegt (Version 0.1.0, ID `v0.1`). Grundlage sind:

- die Kandidaten in `kandidaten.json` (Batch 11: `palliativeNeedsAssessment`, `specialisedPalliativeCareService`, `healthCareProxyPerson`; Batch 13: `depressionScreeningTwoQuestions`, `anxietyHadsScore`, `spiritualCareDocumentation`);
- die Zeilen E4, E5, E9, E11, E19 und E26 in `10-gesamtpruefung/ergaenzungen.md`;
- die Kopien der Bestandselemente unter `entwuerfe/ergaenzungen/palliative/`: `phq9DepressionScore`, `anxietyHadsScore`, `spiritualNeedsAssessment`, `advanceDirectiveDocument`, `symptomAssessmentInstrument` und `palliativeCareTier`.

| Element | Kandidat | Frage | Pflichtgrundlage | sensibel |
| --- | --- | --- | --- | --- |
| `depressionScreening` | depressionScreeningTwoQuestions | ergaenzungen-9 (a) | keine (Priorität B) | ja |
| `anxietyScreening` | anxietyHadsScore | ergaenzungen-19 (a) | S3 Pall Empf. 17.4 | ja |
| `spiritualCareDocumentation` | spiritualCareDocumentation | ergaenzungen-4 (a) | S3 Pall Empf. 19.8 | ja |
| `healthCareProxyPerson` | healthCareProxyPerson | ergaenzungen-11 (a); Notfallplan (c) | keine (Priorität B) | ja |
| `palliativeNeedsAssessment` | palliativeNeedsAssessment | ergaenzungen-5 (a) | S3 Pall Empf. 5.1, QI 10, QI 4 (DKG-Kennzahl 30 über G1 in treatment) | nein (Kandidat); Hinweis für die psychische und spirituelle Dimension (Gegenprüfung) |
| `specialisedPalliativeCareService` | specialisedPalliativeCareService | ergaenzungen-26 (a) | S3 Pall QI 11 | nein |

### Angewandte Regeln aus den Entscheidungen

- **R1 Bindung:** Kein Element hat den Datentyp `code`.
  - Die CodeableConcept-Elemente sind `extensible`. Ausnahme ist `spiritualCareDocumentation`: Die Liste ist nur ein Beispiel, deshalb `example`.
  - `palliativeNeedsAssessment` hat den Datentyp `dateTime`. Der Code ist `preferred` gebunden, wie bei den anderen Zeitpunkt-Elementen.
  - `healthCareProxyPerson` hat den Datentyp `Reference`. Die Rolle ist `extensible` gebunden.
- **R5 Fundstellen ohne umgesetzte Angabe:**
  - Empf. 19.3 stützt die Wahrnehmung der Bedürfnisse. Diese Angabe gehört zu `spiritualNeedsAssessment`, deshalb steht die Fundstelle in `spiritualCareDocumentation` unter `issues`.
  - DKG-Kennzahl 30 gehört nach ergaenzungen-5 zum G1-Element in treatment. Sie steht in `palliativeNeedsAssessment` unter `issues`.
- **R6 Zuschnitt:** Folgende Angaben sind Komponenten im Element, keine eigenen Elemente:
  - Instrument, Score, Ausprägung und Kennzeichnung der Fremdeinschätzung (Screenings)
  - Inhalt, Seelsorgewunsch und Einverständnis (Spiritual Care)
  - Rolle und Erreichbarkeit (vertretende Person)
  - befragte Person und Ergebnis je Dimension (Bedürfnisse)
  - Beginn und Ende (Struktur der SPV)
- **R7 Zitatregel:** Die S3-LL Palliativmedizin erhält kein Zitat. Der einzige `quote` ist der DKG-Erhebungsbogen EB 9.1, wörtlich aus `kandidaten.json` übernommen.
- **R8 G1:**
  - `palliativeNeedsAssessment` trägt „Gleiche Angabe in Phase treatment: mihub.lung.treatment.palliativeNeedsAssessmentTreatment.v0.1 (G1)“. Der Entwurf in treatment liegt vor und verweist zurück. Seit der Gegenprüfung nutzen beide denselben Code 225343006; die FHIR-Abbildung und die Komponenten-Codes der Dimensionen gleicht der Integrationsschritt an.
  - Die übrigen Angaben gelten laut Quelle bei nicht heilbarer Krebserkrankung. Nach r4-10 werden G1-Elemente weiterer Phasen erst bei Bearbeitung der jeweiligen Phase angelegt (offener Punkt in den beiden Screenings).
- **R8 G2:** Die Gegenverweise in den Kopien der Bestandselemente prüft der Abschnitt „Nicht gefunden / offen“. Stand der Gegenprüfung: Alle vier Gegenverweise stehen in den Kopien.

  | Element | Beziehung | Ziel |
  | --- | --- | --- |
  | `depressionScreening` | `hasPart` | `phq9DepressionScore` |
  | `anxietyScreening` | `hasPart` | `anxietyHadsScore` |
  | `palliativeNeedsAssessment` | `hasPart` | `symptomAssessmentInstrument` |
  | `specialisedPalliativeCareService` | `isPartOf` | `palliativeCareTier` |
- **Muster:**
  - Die Screenings folgen `psychosocialDistressScreening` (ng3): Ergebnis 263654008 Abnormal / 17621005 Normal, Instrument als `Observation.method`.
  - Scores sind Komponenten mit `valueInteger`.
  - Zeitpunkte je Ereignis sind `dateTime` 0..*.
- **Mappings:**
  - `fhir-r4-base` ist immer enthalten.
  - Für MII KDS stehen nur Canonicals aus der Paketliste: MII_PR_Prozedur_Procedure und MII_PR_Fall_KontaktGesundheitseinrichtung, Basis 2026.0.1.
  - `kbv-mio` nutzt den Canonical aus `advanceDirectiveDocument`.
  - Das MII-KDS-Modul PRO steht nicht in der Paketliste. Es wird deshalb nur in `notes` genannt, wie in `phq9DepressionScore` und `anxietyHadsScore`.
  - Kein mCODE-Mapping (kein passendes Profil).
- **Web-Recherche:** Die Seite des Leitlinienprogramms Onkologie führt am 2026-12-04 Version 3 der S3-LL Palliativmedizin als aktuell. Eine neuere Fassung ist nicht angekündigt.

## Elemente

### depressionScreening

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Depressionsscreening – Instrument und Ergebnis |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/depressionScreening.yaml` |
| ID | `mihub.lung.palliative.depressionScreening.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* (Kategorie `assessment`) |
| Codings | `snomed-ct\|171207006\|Depression screening`<br>`snomed-ct\|450752004\|Whooley depression screen`<br>`snomed-ct\|273524006\|Hospital anxiety and depression scale`<br>`snomed-ct\|401320004\|HAD scale: depression score`<br>`loinc\|44261-6\|Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]`<br>`snomed-ct\|263654008\|Abnormal`<br>`snomed-ct\|17621005\|Normal` |
| Bindung | extensible · mapped |
| Mappings | fhir-r4-base: Observation. Inhalt:<br>• code 171207006<br>• valueCodeableConcept Abnormal/Normal<br>• method = Instrument<br>• component: HADS-D- bzw. PHQ-9-Score als valueInteger; Antworten des Zwei-Fragen-Tests als valueBoolean<br>• effectiveDateTime<br>• hasMember auf phq9DepressionScore<br>Kein oBDS-Feld, kein Profil in MII KDS oder mCODE STU4. PRO-Modul nur über die Teilangabe. |
| Fundstellen / Zitate | 4 / 0<br>S3-LL Palliativmedizin 3.0, Kap. 18.3.1:<br>• Empf. 18.2 (A, LoE 4; S. 450)<br>• Empf. 18.3 (B, LoE 1+; S. 450)<br>• Empf. 18.4 (0, LoE 4; S. 451)<br>• Hintergrund (S. 451–452) |
| Pflichtgrundlage | keine (Kandidat Priorität B; Empf. 18.2 verlangt die Prüfung, keine Dokumentation) |
| Beziehungen | hasPart → `mihub.lung.palliative.phq9DepressionScore.v0.1` |
| Offene Punkte | • sensibel (Einwilligung, Zugriffsregeln)<br>• Werte auffällig/unauffällig und die Auswertungsregel des Zwei-Fragen-Tests (mindestens ein Ja) sind ein Vorschlag; die Regel stammt aus der Literatur zum Instrument, nicht aus der Leitlinie<br>• keine Codes für die beiden Whooley-Fragen<br>• G1 erst bei Bearbeitung weiterer Phasen (r4-10)<br>• Abgrenzung zu `depressionDiagnosisSeverity` (dependsOn hierher), `mentalHealthStatus`, `standardizedAssessmentScore` und `psychosocialDistressScreening`<br>• Kap. 18.3.1 nennt den Zwei-Fragen-Test und die HADS, nicht den PHQ-9; der PHQ-9 steht wegen der Teilangabe `phq9DepressionScore` (Gegenprüfung)<br>• LOINC 73832-8 Adult depression screening assessment als mögliche zusätzliche coding nur in `value_set.notes` (Gegenprüfung) |

### anxietyScreening

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Angst-Screening – Instrument und Ergebnis |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/anxietyScreening.yaml` |
| ID | `mihub.lung.palliative.anxietyScreening.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* (Kategorie `assessment`) |
| Codings | `snomed-ct\|710841007\|Assessment of anxiety`<br>`snomed-ct\|1365853008\|Generalized Anxiety Disorder 2 item scale`<br>`snomed-ct\|1365837005\|Generalized Anxiety Disorder 2 item score`<br>`snomed-ct\|273524006\|Hospital anxiety and depression scale`<br>`snomed-ct\|401319005\|HAD scale: anxiety score`<br>`snomed-ct\|718975008\|Integrated Palliative care Outcome Scale Patient Version (1 week recall period)`<br>`snomed-ct\|718973001\|Integrated Palliative care Outcome Scale Patient Version (3 day recall period)`<br>`snomed-ct\|405051006\|Level of anxiety`<br>`snomed-ct\|263654008\|Abnormal`<br>`snomed-ct\|17621005\|Normal`<br>`snomed-ct\|260413007\|None`<br>`snomed-ct\|255604002\|Mild`<br>`snomed-ct\|6736007\|Moderate severity`<br>`snomed-ct\|24484000\|Severe` |
| Bindung | extensible · mapped. Die Staff-Versionen des IPOS (718967002, 718971004) für die Fremdeinschätzung stehen nur in `value_set.notes`. |
| Mappings | fhir-r4-base: Observation. Inhalt:<br>• code 710841007<br>• valueCodeableConcept Abnormal/Normal<br>• method = Instrument<br>• component: Score als valueInteger; Ausprägung 405051006 als valueCodeableConcept<br>• performer: Patient:in oder Team, kennzeichnet die Fremdeinschätzung<br>• hasMember auf anxietyHadsScore<br>Kein oBDS-Feld, kein Profil in MII KDS oder mCODE STU4. |
| Fundstellen / Zitate | 4 / 0<br>S3-LL Palliativmedizin 3.0, Kap. 17.2:<br>• Empf. 17.4 (EK; S. 408)<br>• Empf. 17.1 (EK; S. 408)<br>• Empf. 17.2 (0, LoE 3; S. 408)<br>• Hintergrund mit Tab. 48–50 (S. 411–412) |
| Pflichtgrundlage | S3 Pall Empf. 17.4 (laut `kandidaten.json`: Team erfasst das Ausmaß der Angst; keine ausdrückliche Dokumentationspflicht) |
| Beziehungen | hasPart → `mihub.lung.palliative.anxietyHadsScore.v0.2` |
| Offene Punkte | • sensibel<br>• Werte auffällig/unauffällig und Zuordnung der MIDOS-Stufen (Tab. 49) zu SNOMED-CT-Schweregraden als Vorschlag<br>• MIDOS 2 ohne Standardcode<br>• Die Fremdeinschätzung (Empf. 17.4) ist hier geführt. Damit wäre der offene Punkt in der Kopie `anxietyHadsScore` beantwortet; bei der Freigabe bestätigen.<br>• HADS in der Sterbephase in der Regel nicht einsetzbar (Kap. 21.4.5)<br>• G1 erst bei Bearbeitung (r4-10) |

### spiritualCareDocumentation

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Spirituelle Begleitung – Bedürfnisse, Gespräche und Interventionen |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/spiritualCareDocumentation.yaml` |
| ID | `mihub.lung.palliative.spiritualCareDocumentation.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* (Kategorie `prozedur`) |
| Codings | `snomed-ct\|385988005\|Spiritual care`<br>`snomed-ct\|386444001\|Spiritual support`<br>`snomed-ct\|105405003\|Pastoral care`<br>`snomed-ct\|105393000\|Counseling by chaplain`<br>`snomed-ct\|710909002\|Referral to religious service`<br>`snomed-ct\|105570005\|Spiritual need of patient` |
| Bindung | example · mapped. Inhalt der Bedürfnisse als Freitext-Komponente; Einverständnis als Komponente. |
| Mappings | fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (Basis 2026.0.1). Die fünf Prozedur-Codes sind in procedures-sct enthalten.<br>fhir-r4-base: Procedure. Inhalt:<br>• note = Inhalt<br>• Bedürfnisse alternativ als Observation 105570005<br>• Einverständnis als Consent |
| Fundstellen / Zitate | 2 / 0<br>S3-LL Palliativmedizin 3.0:<br>• Empf. 19.8 (EK; Kap. 19.5, S. 499)<br>• Empf. 19.6 (EK; Kap. 19.4, S. 497) |
| Pflichtgrundlage | S3 Pall Empf. 19.8 |
| Beziehungen | dependsOn → `mihub.lung.palliative.spiritualNeedsAssessment.v0.2` |
| Offene Punkte | • Art. 9 DSGVO: nur mit Einverständnis; Weitergabe im Team im Rechte- und Consent-Konzept regeln<br>• Empf. 19.3 (B, LoE 3; S. 491) nach R5 nur unter `issues` (stützt `spiritualNeedsAssessment`)<br>• Werteliste ist ein Vorschlag; Instrumente 2Q-SAM, SpNQ und SPIR ohne Code |

### healthCareProxyPerson

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Vertretende Person (Vorsorgebevollmächtigte:r / rechtliche:r Betreuer:in) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/healthCareProxyPerson.yaml` |
| ID | `mihub.lung.palliative.healthCareProxyPerson.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · Reference · 0..* (Kategorie `administrativ`) |
| Codings | `snomed-ct\|54056000\|Trustee`<br>`snomed-ct\|58626002\|Legal guardian` |
| Bindung | extensible · mapped. Die Rolle steht in `relationship` bzw. in `actor.role`. HL7 v3-RoleCode HPOWATT, POWATT und GUARD stehen nur in `value_set.notes`. |
| Mappings | kbv-mio: Consent/KBV_PR_MIO_ULB_Consent_Statement. Inhalt:<br>• `provision.actor.role` mit Pattern 54056000<br>• `actor.reference`<br>• Verweisziele und Betreuer-Rolle bei der Übernahme prüfen<br>fhir-r4-base: RelatedPerson (relationship, name, telecom, period) |
| Fundstellen / Zitate | 3 / 0<br>S3-LL Palliativmedizin 3.0:<br>• Empf. 6.12 (EK; Kap. 6.5, S. 113)<br>• Empf. 6.14 (A, LoE 1; Kap. 6.5, S. 114)<br>• Empf. 8.9 (EK; Kap. 8.4, S. 152) |
| Pflichtgrundlage | keine (Kandidat Priorität B) |
| Beziehungen | dependsOn → `mihub.lung.palliative.advanceDirectiveDocument.v0.1` |
| Offene Punkte | • Daten Dritter und sensibel<br>• Notfallplan zurückgestellt (ergaenzungen-11 c)<br>• Ehegatten-Notvertretung (§ 1358 BGB) nennt die Quelle nicht; Rollenliste bei der Freigabe prüfen<br>• Abgrenzung zu `advanceDirectiveDocument`, `decisionMakingCapacity`, `consentToInvolveRelatives` und `advanceCarePlanning` |

### palliativeNeedsAssessment

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Erfassung der Bedürfnisse und Belastungen (mehrdimensional) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/palliativeNeedsAssessment.yaml` |
| ID | `mihub.lung.palliative.palliativeNeedsAssessment.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · dateTime · 0..* (Kategorie `assessment`) |
| Codings | `snomed-ct\|225343006\|Assessment of needs` (Gegenprüfung; vorher 710824005)<br>`ops\|1-773\|Multidimensionales palliativmedizinisches Screening und Minimalassessment`<br>`ops\|1-774\|Standardisiertes palliativmedizinisches Basisassessment (PBA)` |
| Bindung | preferred · mapped. Ergebnis je Dimension, Instrument und befragte Person als Komponenten. 710824005 (Code des Sammelelements `oncologicalBaselineScreening`), die IPOS-Assessment-Codes 718904006 und 718899007 und die Dimensions-Codes des G1-Elements stehen nur in `value_set.notes`. |
| Mappings | fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure. Inhalt:<br>• coding:ops 1-773, 1-774<br>• coding:sct 225343006<br>• performedDateTime<br>fhir-r4-base: QuestionnaireResponse (authored, questionnaire, item, source). Summen als Observation mit derivedFrom. |
| Fundstellen / Zitate | 5 / 1<br>S3-LL Palliativmedizin 3.0:<br>• Empf. 5.1 (EK; Kap. 5.2, S. 52)<br>• QI 10 (Tab. 75, S. 641)<br>• QI 4 (Tab. 75, S. 639)<br>• Empf. 5.2 (EK; S. 52)<br>DKG-Erhebungsbogen J2: EB 9.1 – Zitat |
| Pflichtgrundlage | S3 Pall Empf. 5.1, QI 10, QI 4. DKG-Kennzahl 30 gehört zum G1-Element in treatment. |
| Beziehungen | hasPart → `mihub.lung.palliative.symptomAssessmentInstrument.v0.1` |
| Offene Punkte | • „Gleiche Angabe in Phase treatment: mihub.lung.treatment.palliativeNeedsAssessmentTreatment.v0.1 (G1)“. Kennzahl 30 steht dort; ob Erfassungen bei neuem Rezidiv im Verlauf hier zählen, bei der Freigabe klären.<br>• G1-Abgleich: gleicher Code 225343006; FHIR-Abbildung (hier MII-Prozedur und QuestionnaireResponse, dort Observation) und Dimensions-Codes bei der Integration angleichen (Gegenprüfung)<br>• psychische und spirituelle Ergebnisse schutzbedürftig: Einwilligung und Zugriffsregeln (Gegenprüfung)<br>• QI 4, QI 10 und Kennzahl 30 abgeleitet (Auswertungsschicht; QI 4 braucht `dateOfDeath`)<br>• Zeitpunkt mit Uhrzeit (72-Stunden-Fenster QI 4)<br>• Dimensionen ohne Codes<br>• Abgrenzung zu `oncologicalBaselineScreening`, `distressThermometerScore`, den Screenings, `spiritualNeedsAssessment`, `socialSituation`, `caregiverBurden` und `complexityLevel` |

### specialisedPalliativeCareService

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Struktur der spezialisierten Palliativversorgung (in Anspruch genommen) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/palliative/specialisedPalliativeCareService.yaml` |
| ID | `mihub.lung.palliative.specialisedPalliativeCareService.v0.1` |
| Phase · Datentyp · Kardinalität | palliative · CodeableConcept · 0..* (Kategorie `mitbetreuung`) |
| Codings | `snomed-ct\|395669003\|Specialist palliative care treatment`<br>`snomed-ct\|395670002\|Specialist palliative care treatment - inpatient`<br>`snomed-ct\|395694002\|Specialist palliative care treatment - daycare`<br>`snomed-ct\|395695001\|Specialist palliative care treatment - outpatient`<br>`snomed-ct\|395086005\|Community specialist palliative care`<br>`snomed-ct\|385763009\|Hospice care`<br>`ops\|8-98e\|Spezialisierte stationäre palliativmedizinische Komplexbehandlung`<br>`ops\|8-98h\|Spezialisierte palliativmedizinische Komplexbehandlung durch einen Palliativdienst` |
| Bindung | extensible · mapped. Beginn und Ende als Komponente. Zuordnung je Struktur in `value_set.notes`:<br>• Palliativstation: 395670002 + 8-98e<br>• Palliativdienst: 395670002 + 8-98h<br>• Tagesklinik: 395694002<br>• Hospiz: 385763009<br>• SAPV: 395086005<br>• Palliativambulanz: 395695001 |
| Mappings | fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (ops und sct, performedPeriod). 395086005 ist nicht in procedures-sct.<br>fhir-mii-kds: Encounter/MII_PR_Fall_KontaktGesundheitseinrichtung (ErweiterterFachabteilungsschluessel 3752 Palliativmedizin, period).<br>fhir-r4-base: EpisodeOfCare (type, period, managingOrganization; alle Strukturen). |
| Fundstellen / Zitate | 2 / 0<br>S3-LL Palliativmedizin 3.0:<br>• QI 11 (Tab. 75, S. 641–642)<br>• Empf. 5.7 (A, LoE 3; Kap. 5.4.3, S. 60) |
| Pflichtgrundlage | S3 Pall QI 11 |
| Beziehungen | isPartOf → `mihub.lung.palliative.palliativeCareTier.v0.1` |
| Offene Punkte | • G2-Gegenverweis `hasPart` steht in der Kopie `palliativeCareTier` (parallel gesetzt; Stand der Gegenprüfung)<br>• QI 11 abgeleitet (braucht `dateOfDeath`)<br>• SNOMED-CT-Codes sind Näherungen (Palliativdienst und SAPV ohne deckungsgleichen Code)<br>• Abgrenzung zu `ongoingSupportiveServices`, `earlyPalliativeReferral`, `hospiceVolunteerSupport` und `placeOfDeath` |

## Nicht gefunden / offen

| Punkt | Ergebnis | Element |
| --- | --- | --- |
| Gegenverweis G2 `isPartOf` | In den Kopien von `phq9DepressionScore`, `anxietyHadsScore` und `symptomAssessmentInstrument` unter `entwuerfe/ergaenzungen/palliative/` bereits gesetzt. Es ist nichts zu tun. | `depressionScreening`, `anxietyScreening`, `palliativeNeedsAssessment` |
| Gegenverweis G2 `hasPart` | Erledigt (Gegenprüfung): Die Kopie von `palliativeCareTier` trägt inzwischen `hasPart` → `specialisedPalliativeCareService.v0.1` neben `dependsOn` → `complexityLevel` (parallel zur Erstfassung gesetzt). | `specialisedPalliativeCareService` |
| Offener Punkt Fremdeinschätzung | In der Kopie von `anxietyHadsScore` ist offen, ob die Fremdeinschätzung dort oder in einem eigenen Element geführt wird. `anxietyScreening` führt sie als Ausprägung mit Kennzeichnung über `performer`. Bei der Freigabe bestätigen. | `anxietyScreening` |
| Whooley-Fragen | Kein Code für die beiden Fragen (je ja/nein, letzter Monat). LOINC 44255-8 „Feeling down, depressed, or hopeless in last 2 weeks“ und PHQ-2 (55757-9 „Patient Health Questionnaire 2 item (PHQ-2) [Reported]“, 55758-7 „Patient Health Questionnaire 2 item (PHQ-2) total score [Reported]“) fragen nach der Häufigkeit in 2 Wochen. | `depressionScreening` |
| GAD-2-Gesamtscore in LOINC | Nicht vorhanden. Die Suche nach 70273-2 und 70272-4 ergab NOT-FOUND. Die GAD-2-Fragen gibt es nur als Items des GAD-7 (69725-0 „Feeling nervous, anxious or on edge in last 2 weeks“, 68509-9 „Not able to stop or control worrying in the last 2 weeks“). In SNOMED CT 1365837005 und 1365853008 übernommen. | `anxietyScreening` |
| MIDOS 2 | Kein SNOMED-CT- und kein LOINC-Konzept; lokaler Platzhalter wie in `symptomAssessmentInstrument` | `anxietyScreening`, `palliativeNeedsAssessment` |
| Instrumente der Spiritual Care | 2Q-SAM, SpNQ-10/-20 und SPIR haben keinen Code | `spiritualCareDocumentation` |
| Seelsorge-Überweisung und -Besuch | 1303151002 (Referral to pastoral care provider) und 1303149001 (Pastoral visit) sind aktiv. In der Fassung von procedures-sct am MII TermServ fehlen sie; 710909002 ist enthalten und wurde stattdessen gewählt. | `spiritualCareDocumentation` |
| Rolle Bevollmächtigte:r / Betreuer:in in FHIR R4 | `relatedperson-relationshiptype` (4.0.1) enthält HPOWATT, POWATT und GUARD nicht. Sie gibt es nur im CodeSystem v3-RoleCode; das Kürzel `hl7-v3` des Katalogs steht für v3-ActCode. Deshalb stehen sie nur in `notes`; SNOMED 54056000 und 58626002 sind übernommen. | `healthCareProxyPerson` |
| Ehegatten-Notvertretung | § 1358 BGB nennt die Quelle nicht. Rollenliste bei der Freigabe prüfen. | `healthCareProxyPerson` |
| Notfallplan | Kandidat `emergencyPlanDocument` zurückgestellt (ergaenzungen-11 c), nicht entworfen | – |
| Dimensionen der Bedürfnisse | Kein Code für die Dimensionen physisch, psychisch, sozial, spirituell und Informationsbedarf. Die Ergebnisse folgen den Items des Instruments. | `palliativeNeedsAssessment` |
| Palliativdienst, deutsche SAPV | Kein deckungsgleicher SNOMED-CT-Code. Inaktive Varianten wurden verworfen (u. a. 105402000, 395586002, 393100003). 395086005 ist qualifier value und nicht in procedures-sct. Für SAPV und Hospiz gibt es keinen OPS-Kode. | `specialisedPalliativeCareService` |
| Codes aus `09-entwuerfe/e2.md` | 309939001 Palliative care department (environment) und 310073009 Palliative care service (nicht spezialisiert) nicht übernommen | `specialisedPalliativeCareService` |
| Fachabteilung Palliativmedizin | 3752 nur im erweiterten Fachabteilungsschlüssel (Version 1.5.4), nicht im Basisschlüssel | `specialisedPalliativeCareService` |
| Seitenangabe QI 11 in `dateOfDeath` | Der Entwurf `dateOfDeath` nennt QI 11 mit „S. 641“. Die Kandidaten-Prüfung hat das auf S. 641–642 korrigiert. Hier nur gemeldet, nicht geändert (nicht Teil dieses Auftrags). | – |
| Glossar | Kandidaten für `GLOSSARY.md` (Ergänzung nach Freigabe, per Rückfrage): GAD-2, Zwei-Fragen-Test nach Whooley, Palliativdienst, Spiritual Care, 2Q-SAM, SpNQ, SPIR, Vorsorgebevollmächtigte:r / rechtliche:r Betreuer:in, palliativmedizinische Tagesklinik, stationäres Hospiz, PBA (OPS 1-774), § 1358 BGB | alle |
| G1 für weitere Phasen | Depressions- und Angst-Screening gelten bei nicht heilbarer Krebserkrankung, nicht nur palliativ. Nach r4-10 werden sie erst bei Bearbeitung der Phase angelegt. | `depressionScreening`, `anxietyScreening` |

## Prüfläufe

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 6 Entwürfe | 40 Codings, Zusammenfassung OK=40 (keine NOT-FOUND, INACTIVE, ERROR oder UNKNOWN-SYSTEM). Die Anzeigetexte im Entwurf und am Server sind in allen 40 Fällen gleich (Abgleich der JSON-Ausgabe). Terminologien: SNOMED CT International 20260701, LOINC 2.83, OPS 2026. |
| `CodeSystem/$lookup` je Code | FSN, semantic tag und Status geprüft. Verworfene inaktive oder nicht gebundene Codes stehen in `value_set.notes` bzw. oben. |
| `ValueSet/$validate-code` gegen MII procedures-sct | **Enthalten:** 171207006, 710841007, 385988005, 386444001, 105405003, 105393000, 710909002, 710824005, 225343006, 395669003, 395670002, 395694002, 395695001, 385763009<br>**Nicht enthalten:** 395086005 (in `notes` vermerkt), 1303151002, 1303149001 (Gegenprüfung bestätigt) |
| `ValueSet/$validate-code` gegen mii-vs-prozedur-ops (2025.0.1) | 1-773, 1-774, 8-98e, 8-98h enthalten |
| `CodeSystem/$validate-code` Fachabteilungsschluessel-erweitert | 3752 gültig |
| `check_draft.py` über die 6 Entwürfe | 6/6 OK, 0 Fehler |
| `check_draft.py` über `entwuerfe/neu` (Stand dieses Laufs, 186 Dateien) | 185 OK. Die einzige Meldung betrifft `preferredPlaceOfCareAndDeath.yaml` (Datei einer anderen Gruppe): Sie verweist auf die geplante ID `mihub.lung.palliative.advanceCarePlanning.v0.2` (Kopie unter `entwuerfe/ergaenzungen`, Bestand v0.1). Sonst gibt es keine Meldung. |
| Verweisziele dieser Entwürfe | Alle sechs Ziele sind IDs von Bestandselementen. `anxietyHadsScore` v0.2 und `spiritualNeedsAssessment` v0.2 entsprechen dem Bestand. |
| Canonical-URLs der Mappings | Der Abschnitt „Mappings“ unter „Angewandte Regeln“ beschreibt die Quellen der Canonicals. Für FHIR R4 Basis wird `http://hl7.org/fhir/StructureDefinition/<Ressource>` genutzt. |
| Zitate | 1 von 20 Fundstellen mit `quote` (DKG EB 9.1). Das Zitat ist wörtlich aus `kandidaten.json` übernommen und 189 Zeichen lang. Keine Zitate aus der S3-LL Palliativmedizin (R7). |
| Fundstellen je Element | Höchstens 8 je Element. Pflichtfundstellen stehen vorn. Version, Seite, Grad und LoE stammen aus `kandidaten.json` (Prüfvermerke vom 2026-12-04). |
| Version der S3-LL Palliativmedizin | Version 3 weiterhin aktuell (Seite des Leitlinienprogramms Onkologie, 2026-12-04) |
| Lokale Pfade, Personendaten | In den 6 Entwürfen und in diesem Bericht keine |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (KI-Agent, Haltung: Fehler finden). Geprüft je Element: Auftrag nach `10-gesamtpruefung/01-entscheidungen.md` (Phase, Name, ID, Pflichtgrundlage; Fragen ergaenzungen-4, -5, -9, -11, -19, -26 mit allen Optionen und Empfehlungen), alle 40 Codings und die in `value_set.notes` genannten Komponenten- und verworfenen Codes mit `CodeSystem/$lookup` am MII TermServ (FSN, semantic tag, Elternkonzept, Status), Suche nach genaueren Codes (u. a. „power of attorney“, „health care proxy“, „guardian“, „specialist palliative“, „palliative care team“, „palliative care consultation“, „hospice“, „community palliative“, „palliative care service“, „depression screening“, „anxiety screening“; LOINC „GAD-2“, „PHQ-2“, „depression screening“), Zugehörigkeit zu `procedures-sct` und `mii-vs-prozedur-ops` (`$validate-code`), Fachabteilungsschlüssel 3752 (erweitert gültig, Basisschlüssel nicht), v3-RoleCode HPOWATT/POWATT/GUARD und das FHIR-ValueSet `relatedperson-relationshiptype` (ohne Vertretungs-Codes), Canonicals gegen die Paketliste und die Slices der MII-Profile Prozedur und Fall, alle 20 Fundstellen gegen `kandidaten.json` (Quelle, Fassung, Abschnitt, Fundort, Grad, Evidenzlevel, URL, Abrufdatum; Zitat zeichengleich) und die Empfehlungskästen, QI-Zeilen und Hintergrundtexte gegen die Langversion 3.0 der S3-LL Palliativmedizin (Empf. 5.1, 5.2, 5.7, 6.12, 6.14, 8.9, 17.4, 18.2–18.5, 19.3, 19.6, 19.8; QI 4, 10, 11; Kap. 17.2 einschließlich Tab. 48–50 und der Verlaufsintervalle des GAD-2; Kap. 18.3.1; Kap. 21.4.5), Regeln R1 bis R10, G1/G2 gegen die Kopien unter `entwuerfe/ergaenzungen` und den G1-Entwurf `palliativeNeedsAssessmentTreatment`, Dubletten gegen Bestand und alle Entwürfe (`scripts/check-duplicates.py` und eigener Abgleich von Codings und Wortähnlichkeit). Web-Recherche: Die Seite des Leitlinienprogramms Onkologie führt am 2026-12-04 weiter Version 3.0 der S3-LL Palliativmedizin; keine neue Fassung angekündigt.

| Element | Feld | vorher | nachher | Grund |
| --- | --- | --- | --- | --- |
| `palliativeNeedsAssessment` | `value_set.codings`, `value_set.notes`, `standard_mappings[0]` (Pfad, Hinweise) | 710824005 Assessment of health and social care needs als Code der Erfassung, 225343006 nur als Alternative | 225343006 Assessment of needs; 710824005 in `notes` mit Grund verworfen | 710824005 ist `Observation.code` des Sammelelements `oncologicalBaselineScreening` (treatment); das G1-Element `palliativeNeedsAssessmentTreatment` nutzt deshalb 225343006. G1 verlangt dieselbe Angabe mit demselben Code. 225343006 ist aktiv (procedure) und in `procedures-sct` enthalten. |
| `palliativeNeedsAssessment` | `value_set.notes` | „für die Dimensionen selbst kein Code“ | kein Beobachtungscode; die Komponenten-Codes des G1-Elements (409060008, 371585000, 1085651000000100, 105408001) genannt, nicht übernommen | Das G1-Element schlägt Codes vor; 371585000 und 105408001 sind Hauptcodes von `psychoOncologicalDiagnosticInterview` bzw. `spiritualNeedsAssessment`. Entscheidung beim G1-Abgleich. |
| `palliativeNeedsAssessment` | `issues[0]` | G1-Hinweis ohne Abgleich | zusätzlich: G1-Abgleich (gleicher Code; Abbildung MII-Prozedur/QuestionnaireResponse gegen Observation und Dimensions-Codes bei der Integration angleichen) | Der G1-Entwurf vermerkt die Abweichung, dieser Entwurf nicht. |
| `palliativeNeedsAssessment` | `issues[1]` (neu) | kein Hinweis auf Schutzbedarf | Hinweis: psychische und spirituelle Ergebnisse schutzbedürftig; Einwilligung und Zugriffsregeln | Das Element hält Ergebnisse je Dimension, darunter psychische und spirituelle; das G1-Element trägt denselben Hinweis. |
| `specialisedPalliativeCareService` | `issues[0]` (G2) | „Der Gegenverweis hasPart fehlt noch in der Kopie palliativeCareTier … bei der Übernahme ergänzen“ | Der Gegenverweis steht in der Kopie | Die Kopie trägt `hasPart` → `specialisedPalliativeCareService.v0.1` (parallel gesetzt); die Aussage war überholt. |
| `depressionScreening` | `value_set.notes` | „einen instrumentenneutralen Beobachtungscode … gibt es in SNOMED CT nicht“ | zusätzlich: LOINC 73832-8 Adult depression screening assessment (Imp, Ord) als mögliche zusätzliche coding, nicht in der Werteliste | Ein instrumentenneutraler Ergebnis-Code existiert in LOINC 2.83 (aktiv); nicht aufgenommen, weil er aus der US-Qualitätsmessung stammt und das Angst-Screening kein Gegenstück hat. |
| `depressionScreening` | `issues` (neu, nach dem Punkt zu den Werten) | PHQ-9 als Beispiel-Instrument ohne Hinweis | Hinweis: Kap. 18.3.1 nennt Zwei-Fragen-Test und HADS, nicht den PHQ-9; der PHQ-9 steht wegen der Teilangabe `phq9DepressionScore` | Langversion S. 451–452 und Kandidat bestätigen das; die Definition nennt den PHQ-9 ohne Quellenbezug. |
| Bericht | Überblick (sensibel), „Angewandte Regeln“ (G1, G2), Tabellen „Elemente“ und „Nicht gefunden / offen“, „Prüfläufe“ | G2-Gegenverweis `palliativeCareTier` offen; Code 710824005 | Gegenverweis erledigt; Code 225343006; G1-Abgleich und Schutzbedarf vermerkt | Folge der Änderungen oben |

`provenance.history` bleibt unverändert: Die Entwürfe sind Erstfassungen dieses Laufs („Erstfassung … nach der Gesamtprüfung“), die Gegenprüfung gehört zur Erstfassung; ein Zusatz nach R10 würde doppeln. Versionen, IDs und `uuid` unverändert. Die Anzahl der Codings je Element bleibt gleich (palliativeNeedsAssessment: 3), die Prüfvermerke in `provenance.verification` stimmen weiter.

Unverändert bestätigt:
- **Auftrag:** Phase `palliative`, Ordner, Dateinamen und IDs wie in `01-entscheidungen.md`. Pflichtgrundlagen wie im Kandidaten: Empf. 17.4 (`anxietyScreening`), Empf. 19.8 (`spiritualCareDocumentation`), Empf. 5.1, QI 10, QI 4 (`palliativeNeedsAssessment`), QI 11 (`specialisedPalliativeCareService`); `depressionScreening` und `healthCareProxyPerson` ohne Pflicht (Priorität B). Notfallplan zurückgestellt (ergaenzungen-11 c).
- **Fundstellen:** Alle 20 Fundstellen stimmen mit `kandidaten.json` überein. Abweichungen sind nur schemabedingt (Grad `n/a` statt „Qualitätsindikator“, „Hintergrundtext“ oder „Anforderung“, die Art steht in eckigen Klammern im Abschnitt). Pflicht-Fundstellen stehen vorn, höchstens 5 je Element. Das einzige Zitat (DKG EB 9.1) ist zeichengleich; keine Zitate aus der S3-LL Palliativmedizin (R7). R5 ist eingehalten: Empf. 19.3 und DKG-Kennzahl 30 stehen mit Fundort unter `issues`. Die Verlaufsintervalle des GAD-2 in `anxietyScreening` (stationär mindestens wöchentlich, ambulant alle 6–8 Wochen) und die HADS-Aussage zur Sterbephase (Kap. 21.4.5) stehen so in der Langversion (S. 411, S. 553 ff.).
- **Codes:** Alle 40 Codings aktiv, Anzeigetext wie am Server (SNOMED CT International 20260701, LOINC 2.83, OPS 2026). FSN und semantic tag passen zur Rolle: procedure für die Screenings und die Erfassung (171207006, 710841007, 225343006, 710909002); assessment scale für die Instrumente (450752004, 273524006, 1365853008, 718975008, 718973001); observable entity für Score- und Komponenten-Codes (401320004, 401319005, 1365837005, 405051006, 105570005); qualifier value für Ergebnisse und Ausprägungen (263654008, 17621005, 260413007, 255604002, 6736007, 24484000, 395086005); regime/therapy für Begleitung und SPV-Strukturen (385988005, 386444001, 105405003, 105393000, 395669003 bis 395695001, 385763009); person für die Rollen (54056000, 58626002). Kein genauerer Code für Palliativdienst, deutsche SAPV, Whooley-Fragen, GAD-2-Gesamtscore in LOINC, MIDOS 2 oder die Instrumente der Spiritual Care gefunden (713281006 Consultation for palliative care und 444933003 Home hospice service geprüft, nicht spezifisch für SPV). R1 erfüllt (kein Datentyp `code`).
- **Mappings:** Canonicals `MII_PR_Prozedur_Procedure` und `MII_PR_Fall_KontaktGesundheitseinrichtung` in der Paketliste (MII Basis 2026.0.1), Slices `coding:ops`/`coding:sct` (required) und `ErweiterterFachabteilungsschluessel` (required) wie beschrieben. Den KBV-Canonical (Überleitungsbogen) übernimmt `healthCareProxyPerson` aus dem Bestandselement `advanceDirectiveDocument`; die KBV-Pakete stehen nicht in der Paketliste. Jedes Element hat `fhir-r4-base`.
- **G1/G2:** Gegenverweise `isPartOf` in den Kopien `phq9DepressionScore`, `anxietyHadsScore`, `symptomAssessmentInstrument` und `hasPart` in `palliativeCareTier` gesetzt; `depressionDiagnosisSeverity` trägt `dependsOn` → `depressionScreening`. Kein weiterer G1-Fall: `mentalHealthStatus` und `standardizedAssessmentScore` (primarycare) halten eine klinische Einschätzung bzw. einen Score, kein Screening-Ergebnis.
- **Dubletten:** `scripts/check-duplicates.py` meldet NAH-DUBLETTE nur zu den gewollten Teilangaben (`phq9DepressionScore`, `anxietyHadsScore`, `symptomAssessmentInstrument`) und zu `adverseEventCtcaeGrade` (gemeinsame Schweregrad-Codes, keine Überschneidung). Der eigene Abgleich gegen alle Entwürfe zeigt nur gemeinsame Instrument-Codes (HADS 273524006 in beiden Screenings und in `psychosocialDistressScreening`; IPOS in `anxietyScreening` und `palliativeNeedsAssessmentTreatment`) und die G1-Paarung.
- **Sensible Angaben:** Hinweise in den vier als sensibel markierten Kandidaten; jetzt auch in `palliativeNeedsAssessment`. Keine Personendaten, keine lokalen Pfade.

Prüfläufe nach den Korrekturen: `scripts/verify-terminology.py` über die 6 Entwürfe: 40 Codings, OK=40, keine Abweichung im Anzeigetext, Exit-Code 0. `check_draft.py`: 6/6 OK; über `entwuerfe/neu` 185/186 OK (einzige Meldung in `preferredPlaceOfCareAndDeath`, andere Gruppe, Ziel `advanceCarePlanning.v0.2` nur als Kopie unter `entwuerfe/ergaenzungen`); `entwuerfe/neu` und `entwuerfe/ergaenzungen` zusammen 228/228 OK.

## Offen nach der Gegenprüfung

- **G1-Abgleich `palliativeNeedsAssessment` ↔ `palliativeNeedsAssessmentTreatment` (andere Gruppe):** Code jetzt gleich (225343006). Unterschiedlich bleiben die FHIR-Abbildung (hier MII-Prozedur mit OPS 1-773/1-774 und QuestionnaireResponse, dort Observation mit Komponenten), die Komponenten-Codes der Dimensionen (dort 409060008, 371585000, 1085651000000100, 105408001, hier keine) und `tumor_entity` (hier NSCLC/SCLC, dort `lung_cancer_any`). Im Integrationsschritt angleichen.
- **QI 10 in der Therapiephase:** Der Nenner (nicht heilbare Krebserkrankung in APV und SPV) kann Patient:innen der Phase treatment einschließen; das G1-Element führt QI 10 nur unter `issues`. Bei der Freigabe klären, ob QI 10 auch dort Fundstelle ist.
- **`specialisedPalliativeCareService`:** Palliativstation und Palliativdienst haben denselben SNOMED-CT-Code (395670002) und unterscheiden sich nur über OPS 8-98e bzw. 8-98h; SAPV über den qualifier value 395086005 (nicht in `procedures-sct`). Für Auswertungen nach QI 11 ohne OPS (z. B. außerhalb der Abrechnung) reicht das nicht; ein lokaler Code je Struktur wäre bei der Freigabe zu entscheiden.
- **Seitenangabe QI 11 in `dateOfDeath`** (andere Gruppe): weiter „S. 641“; laut Kandidaten-Prüfung und Langversion S. 641–642. Nicht geändert.
- **Fremdeinschätzung der Angst** (`anxietyScreening` ↔ Kopie `anxietyHadsScore`) und **Rollenliste der Vertretung** (§ 1358 BGB) bleiben wie im Abschnitt „Nicht gefunden / offen“ zur Freigabe.
- **Glossar:** Kandidaten wie oben; zusätzlich OPS 8-98e/8-98h (Komplexbehandlung Palliativstation bzw. Palliativdienst) bei der Übernahme mit Rückfrage prüfen.
