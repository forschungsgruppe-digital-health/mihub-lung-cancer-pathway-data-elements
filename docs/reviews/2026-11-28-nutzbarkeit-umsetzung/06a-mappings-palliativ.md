# Standard-Mappings der Palliativ-Elemente (Paket 6a) — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Mappings prüfen und angeben“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

> **Nachtrag 2026-12-03:** Die Maintainer:in hat alle in der Freigabe-Tabelle mit „ja“ empfohlenen Einträge freigegeben; sie stehen jetzt in den Elementen (`docs/audit-log.md` §17.6). Die mit „nein“ markierten Einträge sind nicht übernommen. Der Text darunter beschreibt den Stand vor der Übernahme.

## Kurzfassung

- **Umfang:** alle 20 Elemente in `elements/palliative/`. Heute haben 5 davon Mappings (zusammen 10 Einträge), 15 haben keines.
- **Vorschlag:** 42 Vorschläge (V01–V42) mit 43 Einträgen; V40 besteht aus zwei Einträgen (V40a, V40b). 40 Einträge kommen neu hinzu, 3 ersetzen unvollständige `fhir-r4-base`-Einträge.
- **Empfohlen:** 35 Einträge (34 Vorschläge). **Nicht empfohlen:** 8 Einträge: 5 Register-Einträge (das Register ist seit 2023 außer Betrieb) und 3 bedingte Einträge (V10, V31, V42).
- **Wirkung:** Mit den empfohlenen Einträgen hat jedes der 20 Elemente mindestens ein Mapping (42 Einträge statt 10).
- **Spezifisches Ziel** gibt es für 4 der 15 bisher unbelegten Elemente: `functionalStatus`, `painIntensityNrs`, `phq9DepressionScore` und `symptomAssessmentInstrument` (nur MIDOS2).
- **Nur ein generisches Ziel** gibt es für 11 Elemente. Kein geprüfter Standard führt das Merkmal selbst (Abschnitt 4).
- **Bestehende Mappings:** Die 7 Einträge mit Profil-URL stimmen mit den veröffentlichten Paketen überein. Alle 4 MII-Mappings nennen die Paketversion. Eine fehlende Versionsangabe gibt es im Ordner nicht.
- **Neue Funde:** KBV-Basisprofil für Schmerzskalen-Scores (V24), PHQ-9-Profil im MII-Modul PRO (V32), MIDOS2-Fragebogen im MII-Modul PRO (V37).
- **Entscheidungen:** 11 Fragen (E1–E11) in Abschnitt 5. Kleinster sinnvoller erster Schritt: E7 und die Einträge mit spezifischem Ziel (V02, V15–V20, V24, V32, V37).
- **Formale Prüfung** der 43 Einträge am Arbeitsstand vom 2026-11-28 (Abschnitt 7.4): Kein Eintrag musste korrigiert oder gestrichen werden.

| Gruppe | Einträge | empfohlen | nicht empfohlen |
| --- | --- | --- | --- |
| `formale-korrektur` | 4 | 4 | 0 |
| `versionsangabe` | 0 | 0 | 0 |
| `spezifisches-ziel` | 8 | 8 | 0 |
| `generisch-kein-standard` | 22 | 20 | 2 |
| `naeherung` | 1 | 0 | 1 |
| `register` | 5 | 0 | 5 |
| `ballot` | 0 | 0 | 0 |
| `international` | 3 | 3 | 0 |
| **Summe** | **43** | **35** | **8** |

## Tabelle zur Freigabe

Jede Zeile ist ein Eintrag in `standard_mappings` eines Elements. Die Tabelle ist nach Element sortiert. Der vollständige Eintrag steht in Abschnitt 3 unter derselben ID. Die Spalte „Empfehlung“ gibt die Empfehlung dieses Berichts wieder. Sie ersetzt nicht die Freigabe.

| ID | Element | Gruppe | Ziel in einem Satz | Empfehlung übernehmen | Sicherheit | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| V01 | advanceCarePlanning | `register` | ACP (ja/nein) → Register-Kerndatensatz Item 1.11, Ausprägung „ACP“ (Entwurf V6, 2019; Register seit 2023 außer Betrieb) | nein | niedrig | [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) |
| V02 | advanceDirectiveDocument | `spezifisches-ziel` | Vorhandene Verfügung/Vollmacht → KBV PIO Überleitungsbogen 1.0.0, Consent_Statement (policyRule, Ablageort) | ja | hoch | [PIO Überleitungsbogen, Consent_Statement](https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805178) |
| V03 | advanceDirectiveDocument | `formale-korrektur` | Ersetzt den unvollständigen FHIR-R4-Eintrag: Dokumentverweis → DocumentReference (type, content.attachment) | ja | hoch | [FHIR R4 DocumentReference](https://hl7.org/fhir/R4/documentreference.html) |
| V04 | advanceDirectiveDocument | `international` | Verfügungsdokument → HL7 IPS 2.0.1, Composition-Abschnitt Advance Directives (LOINC 42348-3 „Advance Healthcare Directives“) | ja | mittel | [IPS 2.0.1, Composition](http://hl7.org/fhir/uv/ips/StructureDefinition-Composition-uv-ips.json) |
| V05 | advanceDirectiveDocument | `register` | Verfügung/Vollmacht/Betreuung → Register-Kerndatensatz Item 1.11 (Entwurf V6, 2019; Register seit 2023 außer Betrieb) | nein | niedrig | [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) |
| V06 | anxietyHadsScore | `generisch-kein-standard` | HADS-Angstscore → MII KDS PRO 2026.7.0, generische Score-Instanz (valueQuantity {score}); kein HADS-Profil | ja | mittel | [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh) |
| V07 | anxietyHadsScore | `generisch-kein-standard` | HADS-Angstscore → FHIR R4 Observation (SNOMED 401319005, valueInteger 0–21, category survey) | ja | hoch | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V08 | caregiverBurden | `generisch-kein-standard` | Belastungsinstrument → FHIR R4 Observation.method bzw. QuestionnaireResponse.questionnaire; kein Standard-Ziel | ja | niedrig | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V09 | caregiverBurdenScore | `generisch-kein-standard` | Belastungsscore der Angehörigen → FHIR R4 Observation mit focus → RelatedPerson; Code bleibt offen | ja | mittel | [FHIR R4 Observation.focus](https://hl7.org/fhir/R4/observation-definitions.html) |
| V10 | caregiverBurdenScore | `generisch-kein-standard` | Belastungsscore der Angehörigen → MII KDS PRO 2026.7.0, generische Score-Instanz; ohne veröffentlichten Code | nein | niedrig | [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh) |
| V11 | complexityLevel | `generisch-kein-standard` | Komplexitätsstufe → FHIR R4 Observation.valueCodeableConcept (low/medium/high); kein Standard-Ziel | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V12 | dyingPhaseDiagnosed | `generisch-kein-standard` | Festgestellte Sterbephase → FHIR R4 Observation (SNOMED 399069006, valueBoolean, Zeitpunkt); kein Standard-Ziel | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V13 | dyspneaIntensityNrs | `generisch-kein-standard` | Atemnot-NRS 0–10 → FHIR R4 Observation.valueInteger; Code offen, kein spezifisches Profil | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V14 | dyspneaIntensityNrs | `register` | Atemnot-NRS → Register-Kerndatensatz Item 1.15 „Luftnot“, vierstufig (Register seit 2023 außer Betrieb) | nein | niedrig | [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) |
| V15 | functionalStatus | `spezifisches-ziel` | ECOG/Karnofsky → oBDS 3.1.0, Feld 12.1 Allgemeiner Leistungszustand (Diagnose- und Verlaufsmeldung) | ja | hoch | [oBDS-XSD 3.1.0](https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd) |
| V16 | functionalStatus | `spezifisches-ziel` | ECOG → MII KDS Onkologie 2026.0.3, Profil Allgemeiner Leistungszustand ECOG (valueCodeableConcept, oBDS-Codes) | ja | hoch | [MII Onkologie, Profil ECOG](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-ecog.json) |
| V17 | functionalStatus | `spezifisches-ziel` | Karnofsky-Index → MII KDS Onkologie 2026.0.3, Profil Allgemeiner Leistungszustand Karnofsky | ja | hoch | [MII Onkologie, Profil Karnofsky](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-karnofsky.json) |
| V18 | functionalStatus | `spezifisches-ziel` | Barthel-Index → KBV PIO Überleitungsbogen 1.0.0, Observation_Total_Barthel_Index (verlangt alle 10 Einzelitems) | ja | hoch | [PIO Überleitungsbogen, Total_Barthel_Index](https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805248) |
| V19 | functionalStatus | `international` | ECOG → mCODE STU4, ECOG Performance Status (valueInteger; LOINC 89247-1 „ECOG Performance Status score“ statt 89262-0 „ECOG Performance Status [Interpretation]“ im Element) | ja | hoch | [mCODE STU4, ECOG](http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html) |
| V20 | functionalStatus | `international` | Karnofsky-Index → mCODE STU4, Karnofsky Performance Status (valueInteger, LOINC 89243-0 „Karnofsky Performance Status score“) | ja | hoch | [mCODE STU4, Karnofsky](http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-karnofsky-performance-status.html) |
| V21 | functionalStatus | `register` | ECOG → Register-Kerndatensatz Item 1.8 Funktionsstatus, fünf Textkategorien (Register seit 2023 außer Betrieb) | nein | niedrig | [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) |
| V22 | functionalStatus | `generisch-kein-standard` | AKPS und ADL-Index nach Katz → FHIR R4 Observation als Auffangziel; für beide gibt es kein Profil | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V23 | illnessPhase | `generisch-kein-standard` | Krankheitsphase → FHIR R4 Observation.valueCodeableConcept (stable … dying); kein Standard-Ziel | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V24 | painIntensityNrs | `spezifisches-ziel` | Schmerz-NRS → KBV-Basisprofile 1.10.0, Observation_Pain_Scale_Score (SNOMED 1284857008, valueQuantity) | ja | hoch | [KBV-Basisprofile, Pain_Scale_Score](https://simplifier.net/packages/kbv.basis/1.10.0/files/3943172) |
| V25 | painIntensityNrs | `generisch-kein-standard` | Schmerz-NRS (nur Selbsteinschätzung) → MII KDS PRO 2026.7.0, generische Score-Instanz; kein eigenes NRS-Profil | ja | mittel | [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh) |
| V26 | painIntensityNrs | `generisch-kein-standard` | Schmerz-NRS → FHIR R4 Observation (LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“, valueInteger 0–10; performer trennt Selbst und Fremd) | ja | hoch | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V27 | painIntensityNrs | `register` | Schmerz-NRS → Register-Kerndatensatz Item 1.12 „Schmerzen“, vierstufig (Register seit 2023 außer Betrieb) | nein | niedrig | [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) |
| V28 | painType | `generisch-kein-standard` | Schmerztyp → MII KDS Diagnose 2026.0.1, SNOMED-Slice (247398009 bzw. 735644008); kein eigenes Profil | ja | mittel | [MII Diagnose, Profil](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Diagnose_Condition.fsh) |
| V29 | painType | `generisch-kein-standard` | Schmerztyp → FHIR R4 Condition.code; kein spezifisches Profil oder Feld | ja | mittel | [FHIR R4 Condition](https://hl7.org/fhir/R4/condition.html) |
| V30 | palliativeCareTier | `generisch-kein-standard` | Versorgungsstufe → FHIR R4 Observation.valueCodeableConcept (PBP/APV/SPV); kein Standard-Ziel | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V31 | palliativeCareTier | `naeherung` | Versorgungsstufe → OPS 8-98e, 8-98h, 8-982 über MII KDS Prozedur 2026.0.1; nur Näherung, kein Wert-Mapping | nein | niedrig | [OPS 2027, 8-97 bis 8-98](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm) |
| V32 | phq9DepressionScore | `spezifisches-ziel` | PHQ-9-Summenscore → MII KDS PRO 2026.7.0, Profil mii-pr-pro-observation-phq-9 (LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“, valueQuantity) | ja | hoch | [MII PRO, Profil PHQ-9](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/definitions/phq-9/mii-pr-pro-observation-phq-9.fsh) |
| V33 | phq9DepressionScore | `generisch-kein-standard` | PHQ-9-Summenscore → FHIR R4 Observation (LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“, valueInteger 0–27, category survey) | ja | hoch | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V34 | qualityOfLifeScore | `formale-korrektur` | Ersetzt den überholten FHIR-R4-Eintrag: Lebensqualitätsscore → Observation.valueQuantity statt valueInteger | ja | hoch | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V35 | spiritualNeedsAssessment | `generisch-kein-standard` | Spirituelles Assessment → MII KDS Prozedur 2026.0.1, SNOMED-Slice (105408001); kein eigenes Profil | ja | mittel | [MII Prozedur, Profil](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh) |
| V36 | spiritualNeedsAssessment | `generisch-kein-standard` | Spirituelles Assessment → FHIR R4 Procedure (code, status, performed[x]); kein spezifisches Profil | ja | mittel | [FHIR R4 Procedure](https://hl7.org/fhir/R4/procedure.html) |
| V37 | symptomAssessmentInstrument | `spezifisches-ziel` | Symptominstrument → MII KDS PRO 2026.7.0, QuestionnaireResponse.questionnaire; MII-Fragebogen nur für MIDOS2 | ja | mittel | [MII PRO, Fragebogen MIDOS2](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-midos-midos2.json) |
| V38 | symptomAssessmentInstrument | `generisch-kein-standard` | Symptominstrument → ISiK 6.0.0, ISiKFormularDaten (generischer Formular-Container, keine Palliativ-Instrumente) | ja | niedrig | [ISiK 6.0.0, ISiKFormularDaten](https://github.com/gematik/spec-ISiK-Basismodul/blob/v.6.0.0/Resources/fsh-generated/resources/StructureDefinition-ISiKFormularDaten.json) |
| V39 | symptomAssessmentInstrument | `generisch-kein-standard` | Symptominstrument → FHIR R4 QuestionnaireResponse.questionnaire bzw. Observation.method | ja | mittel | [FHIR R4 QuestionnaireResponse](https://hl7.org/fhir/R4/questionnaireresponse.profile.json) |
| V40a | treatmentDecisionDocumentation | `formale-korrektur` | Ersetzt den unvollständigen FHIR-R4-Eintrag: Ergebnisdokument → DocumentReference (type, content.attachment) | ja | hoch | [FHIR R4 DocumentReference](https://hl7.org/fhir/R4/documentreference.html) |
| V40b | treatmentDecisionDocumentation | `formale-korrektur` | Zweiter Teil von V40: Therapieziel und Maßnahmen strukturiert → FHIR R4 CarePlan (goal, activity) | ja | hoch | [FHIR R4 CarePlan](https://hl7.org/fhir/R4/careplan.html) |
| V41 | wishToDie | `generisch-kein-standard` | Todeswunsch → FHIR R4 Observation (SNOMED 225876004, valueBoolean, meta.security); kein Standard-Ziel | ja | mittel | [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) |
| V42 | wishToDie | `generisch-kein-standard` | Todeswunsch → MII KDS Diagnose 2026.0.1, SNOMED-Slice (225876004); formal zulässig, Zugriffskonzept offen | nein | niedrig | [MII Diagnose, ValueSet SNOMED](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Diagnose_DiagnoseCodes_SNOMED.fsh) |

**Gruppen:**

- `formale-korrektur`: ersetzt oder vervollständigt einen bestehenden, unvollständigen oder überholten Eintrag.
- `versionsangabe`: ergänzt eine fehlende Version. Im Palliativ-Ordner gibt es keinen solchen Fall.
- `spezifisches-ziel`: Profil oder Feld, das genau dieses Merkmal meint.
- `generisch-kein-standard`: generisches Ziel (FHIR R4 oder ein allgemeines MII- bzw. ISiK-Profil). Ein eigenes Profil oder Feld für das Merkmal gibt es nicht. In diese Gruppe fallen auch die generischen Einträge der Elemente, die zusätzlich ein spezifisches Ziel haben (V22, V25, V26, V33, V38, V39).
- `naeherung`: Näherung aus Routinedaten, kein Wert-Mapping.
- `register`: Kerndatensatz des Nationalen Hospiz- und Palliativregisters.
- `ballot`: Profil, das nur als Ballot vorliegt. Für die Palliativ-Elemente wird keines vorgeschlagen (E11).
- `international`: internationales Ziel (mCODE, IPS).

**Sicherheit:** hoch = Ziel existiert in der genannten Version, am 2026-11-28 gelesen, und meint dasselbe Merkmal. mittel = Ziel existiert, passt aber nur generisch oder braucht eine Umrechnung oder eine Modellierungsentscheidung. niedrig = Näherung, verlustbehaftet, ohne veröffentlichten Code oder Ziel außer Betrieb.

## 1 Umfang, Vorgehen und geprüfte Standards

Geprüft wurden alle 20 Elemente des Ordners `elements/palliative/`. Anlass sind zwei Befunde der Nutzbarkeitsprüfung vom 2026-11-27 (Paket 6): „31 Elemente haben gar kein Standard-Mapping, darunter 15 der 20 Palliativ-Elemente“ und „Versionen der Standards … fehlen bei 15 MII-Mappings“.

Grundlage der Einträge ist die Definition in `schemas/data-element.schema.json:138–185`: Pflichtfeld `standard` mit 18 zulässigen Werten, dazu `profile_or_url`, `resource`, `path` und `notes`. Weitere Felder sind nicht erlaubt. Der Stil folgt dem Bestand (`elements/surveillance/recistResponse.yaml:39–87`, `elements/follow-up/smokingStatus.yaml:58–77`): Version und Bindungen stehen in `notes`, nationale Ziele stehen zuerst.

Jede Profil-URL wurde am 2026-11-28 in der genannten Paketversion geöffnet (GitHub-Tag des Herausgebers oder Paketdatei bei Simplifier). SNOMED- und LOINC-Angaben wurden am öffentlichen HL7-Terminologieserver `tx.fhir.org` nachgeschlagen (SNOMED CT International 20260701, LOINC 2.83), nicht am MII TermServ. Was nicht bestätigt werden konnte, steht in Abschnitt 6.

| Standard | Geprüfte Version | Neuere Version vorhanden? | Was geprüft wurde | Beleg (Abruf 2026-11-28) |
| --- | --- | --- | --- | --- |
| MII KDS PRO (Paket `de.medizininformatikinitiative.kerndatensatz.pros`) | 2026.7.0 (Release 2026-09-02) | nur Ballot 2027.0.0-ballot.2 (2026-11-16) | alle Profile, Score-Katalog (47 Codes), Fragebogenkatalog (26 Codes), HADS, PHQ-9, MIDOS2 | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.pros · https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/tree/v2026.7.0 |
| MII KDS Onkologie | 2026.0.3 | nur Ballot 2027.0.0-ballot.1 | Liste aller Profile; ECOG, Karnofsky | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie · https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3 |
| MII KDS Basismodule (Person, Fall, Diagnose, Prozedur) | base 2026.0.1 | nur Ballot 2027.0.0-ballot | Prozedur (OPS- und SNOMED-Slice), Diagnose (SNOMED-Slice), Fall (Fachabteilung) | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base · https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1 |
| MII KDS Symptom | 2027.0.0-ballot (2026-09-11) | kein stabiles Release (davor nur 2024.0.0-ballot vom 2023-11-17) | beide Profile (`mii-pr-symptom-observation`, `mii-pr-symptom-condition`; die Canonicals enden auf `finding-observation` und `finding-condition`) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-symptome/tree/v2027.0.0-ballot |
| MII KDS Dokument | 2026.0.1 | nur Ballot 2027.0.0-ballot.2 | bestehendes Mapping | https://simplifier.net/packages/de.medizininformatikinitiative.kerndatensatz.dokument/2026.0.1/files/3347649 |
| oBDS | XML-Schema 3.1.0 (veröffentlicht 2026-10-14) | nein | Volltextsuche im XSD nach Palliativ, Schmerz, Symptom, Lebensqualität, Patientenverfügung, Leistungszustand, Kontakt | https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd · https://basisdatensatz.de/xml-schnittstelle |
| gematik ISiK | Stufe 6, `de.gematik.isik` 6.0.0 | nein | Liste aller 178 StructureDefinitions am Tag `v.6.0.0` | https://github.com/gematik/spec-ISiK-Basismodul/tree/v.6.0.0/Resources/fsh-generated/resources |
| KBV-Basisprofile (`kbv.basis`) | 1.10.0 (Profildatum 2026-10-15) | nein | Liste aller 44 Profile | https://simplifier.net/packages/kbv.basis/1.10.0 |
| KBV PIO Überleitungsbogen | 1.0.0 | nein | Liste aller 91 Profile; Pain, Assessment_Free, Total_Barthel_Index, Consent_Statement | https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0 |
| KBV MIO Patientenkurzakte | 1.0.0 | nein | bestehendes Mapping (DPE) | https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/files/611133 |
| gematik ePA MHD | 1.1.3 | nur Ballot 1.2.0-ballot.1 | bestehendes Mapping | https://simplifier.net/packages/de.gematik.epa.mhd/1.1.3/files/3681586 |
| HL7 mCODE | STU4, 4.0.0 (2025-02-16) | nein (nur CI-Build) | Artefaktliste; ECOG, Karnofsky | http://hl7.org/fhir/us/mcode/package-list.json · http://hl7.org/fhir/us/mcode/STU4/artifacts.html |
| HL7 IPS | 2.0.1 (2026-06-19) | nein | Composition, Abschnitte Advance Directives und Functional Status | http://hl7.org/fhir/uv/ips/package-list.json · http://hl7.org/fhir/uv/ips/StructureDefinition-Composition-uv-ips.json |
| HL7 SDC | 4.0.0 (STU 4, 2026-03-24) | — | nur Versionsstand; MII PRO 2026.7.0 hängt noch an SDC 3.0.0 | http://hl7.org/fhir/uv/sdc/package-list.json · https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/sushi-config.yaml |
| FHIR R4 Core | 4.0.1 | — | Observation, QuestionnaireResponse | https://hl7.org/fhir/R4/observation.profile.json · https://hl7.org/fhir/R4/questionnaireresponse.profile.json |
| OPS | 2027 (Stand 2026-10-16); die Geltung ab 2027-01-01 ist an der Quelle nicht bestätigt; die Kodes stehen auch im OPS 2026 (Stand 2025-10-17) | — | 1-773, 1-774, 8-982, 8-98e, 8-98h | https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-1-70...1-79.htm · https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm |
| Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz | „Entwurf V6 vom 01.09.2019“ in der Informationsbroschüre vom 2019-10-01 | **Register außer Betrieb.** Die DGP hat den Betrieb im Juli 2023 bis auf Weiteres eingestellt (Datenlieferung bis 2023-09-30) und entwickelt ein neues Register. Eine neuere Fassung des Datensatzes wurde nicht gefunden. Die Register-Website hat ein seit 2024-03-18 abgelaufenes TLS-Zertifikat. Die PBA-Seite der DGP verlinkt weiter die ältere Fassung „Version 18.7.2011“ (ohne Item-Nummern, ohne Ausprägung ACP, ohne NRS-Schwellen). | Items 1.1–1.38 | https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf · https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister |
| HOPE (Hospiz- und Palliativ-Erfassung) | **nicht geprüft** | — | — | — |

Nicht systematisch geprüft: openEHR CKM, OMOP CDM, CDISC, DICOM, HL7 v2 und die MII-Module Labor, Bildgebung und Molekulargenetik. Für openEHR und OMOP hat das Schema eigene `standard`-Werte (`openehr-archetype`, `omop-cdm`); eine Stichprobe zu openEHR steht in Abschnitt 6. Ein eigenes MII-Modul für Palliativversorgung gibt es nicht (Liste der Repositorien der MII: https://github.com/orgs/medizininformatik-initiative/repositories).

## 2 Bestehende Mappings: Prüfergebnis

| Element | Eintrag (Datei:Zeile) | Befund | Beleg |
| --- | --- | --- | --- |
| advanceCarePlanning | `fhir-mii-kds` Prozedur (`advanceCarePlanning.yaml:22–32`) | **Stimmt.** Canonical, `performed[x] 1..` und REQUIRED-Bindung des SNOMED-Slice an `procedures-sct` (Nachfahren von 71388002) stehen so im Profil. 713603004 ist laut `tx.fhir.org` „Advance care planning (procedure)“ und wird von 71388002 subsumiert. Die Version (Basismodul 2026.0.1) ist genannt und aktuell. | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh |
| advanceCarePlanning | offener Punkt „Mapping fhir-r4-base: Consent.scope=…“ (`advanceCarePlanning.yaml:152`) | **Veraltet.** Der Punkt kritisiert einen `fhir-r4-base`-Eintrag, den es in `standard_mappings` nicht mehr gibt. Text kürzen oder schließen. | `elements/palliative/advanceCarePlanning.yaml:21–32`, `:152` |
| advanceDirectiveDocument | `kbv-mio` DPE Consent (`advanceDirectiveDocument.yaml:31–44`) | **Stimmt.** scope `adr`, category LOINC 59284-0 „Consent Document“, `policyRule` REQUIRED an `KBV_VS_MIO_DPE_Declaration_Type` (371538006, 186065003, 772790007), `sourceReference.reference` max 0, Extension Ablageort: alles so in 1.0.0. | https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/files/611133 · https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/files/611098 |
| advanceDirectiveDocument | `fhir-mii-kds` Dokument (`:45–57`) | **Stimmt.** Slices KDL/LNC/SCT/XDS je 0..1 mit REQUIRED-Bindung; 2026.0.1 ist das aktuelle stabile Paket. | https://simplifier.net/packages/de.medizininformatikinitiative.kerndatensatz.dokument/2026.0.1/files/3347649 |
| advanceDirectiveDocument | `fhir-r4-base` (`:58–60`) | **Unvollständig.** Ohne `profile_or_url`, ohne `notes`, ohne FHIR-Version. Ersatz: V03. | — |
| opioidDailyOmme | `fhir-r4-base` Observation (`opioidDailyOmme.yaml:23–36`) | **Stimmt.** Die Extension `workflow-supportingInfo` hat in R4 den Kontext Observation; `derivedFrom` erlaubt keine Medikationsressourcen. Kein Änderungsvorschlag. | https://hl7.org/fhir/R4/extension-workflow-supportinginfo.html · https://hl7.org/fhir/R4/observation.profile.json |
| qualityOfLifeScore | `fhir-mii-kds` Score-Instanz (`qualityOfLifeScore.yaml:35–46`) | **Stimmt.** `value[x]` nur Quantity, CodeableConcept oder string; Katalogcode `eortc-qlq-c30-ql` und ObservationDefinition mit `{score}` und 2 Nachkommastellen sind vorhanden; kein Code für QLQ-C15-PAL. 2026.7.0 ist aktuell. | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh |
| qualityOfLifeScore | `fhir-r4-base` (`:47–49`) | **Überholt und unvollständig.** Der Pfad `Observation.valueInteger` widerspricht dem MII-Eintrag und dem eigenen offenen Punkt (`:199`: EORTC-Werte sind meist nicht ganzzahlig). `resource` nennt zwei Ressourcen als Freitext. Ersatz: V34. | `elements/palliative/qualityOfLifeScore.yaml:47–49`, `:199` |
| treatmentDecisionDocumentation | `fhir-r4-base` (`treatmentDecisionDocumentation.yaml:30–32`) | **Unvollständig.** `resource: CarePlan / DocumentReference` ist Freitext mit zwei Ressourcen, ohne URL und Version. Der Eintrag steht zudem vor den nationalen Einträgen (Konvention: national zuerst). Ersatz: V40a und V40b. | — |
| treatmentDecisionDocumentation | `gematik-epa-fhir` MHD (`:33–42`) | **Stimmt.** `type` und `category` 1..1, `coding` REQUIRED an `epa-xds-type-code-vs` bzw. `epa-xds-class-code-vs`; 1.1.3 ist aktuell. Die Zuordnung „ePA 3.1.3“ wurde nicht geprüft. | https://simplifier.net/packages/de.gematik.epa.mhd/1.1.3/files/3681586 |
| treatmentDecisionDocumentation | `fhir-mii-kds` Dokument (`:43–55`) | **Stimmt.** Wie bei advanceDirectiveDocument. | https://simplifier.net/packages/de.medizininformatikinitiative.kerndatensatz.dokument/2026.0.1/files/3347649 |

**MII-Mappings ohne Version im Palliativ-Ordner: keine.** Die vier `fhir-mii-kds`-Einträge nennen 2026.0.1 (Prozedur, Dokument zweimal) bzw. 2026.7.0 (PRO). Ohne Versionsangabe sind nur die drei unvollständigen `fhir-r4-base`-Einträge.

**Einordnung:** Ein `fhir-r4-base`-Eintrag ohne `profile_or_url` ist kein Schemafehler (Pflicht ist nur `standard`) und im Katalog die Regel: 28 von 38 solchen Einträgen haben keine URL (follow-up 7, palliative 3, primary-care 15, surveillance 3; Auszählung über `elements/**/*.yaml`). Ob sie vervollständigt werden, ist eine katalogweite Stilfrage (E7). Inhaltlich falsch ist nur der Pfad `Observation.valueInteger` bei `qualityOfLifeScore`.

## 3 Befunde und Einträge je Element

Je Element stehen zuerst die Befunde, dann die Einträge im Wortlaut. Jeder YAML-Block ist ein einzelner Eintrag der Liste `standard_mappings`. „anhängen“ heißt: neuer Eintrag am Ende der Liste. „ersetzt“ heißt: Der genannte bestehende Eintrag wird durch den Block ersetzt. Zur Reihenfolge der Einträge siehe Abschnitt 7.2.

### 3.1 advanceCarePlanning

- **Heute:** 1 Eintrag (`fhir-mii-kds` Prozedur). Er stimmt und bleibt unverändert.
- **Kein weiteres Ziel** in oBDS 3.1.0, ISiK 6.0.0 und mCODE STU4. KBV PKA und PIO kennen nur die Verfügung, nicht den Prozess.
- **V01 (zurückgestellt):** Der Kerndatensatz des Registers ist der einzige gefundene Datensatz mit der Ausprägung „ACP“. Das Register ist seit 2023 außer Betrieb. Die ältere Fassung von 2011 kennt die Ausprägung nicht.
- **Nebenbefund außerhalb der Mappings:** Der offene Punkt `advanceCarePlanning.yaml:152` beschreibt ein Mapping, das es nicht mehr gibt (Abschnitt 2, E7).

**V01 · anhängen** · Gruppe `register` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E4

Belege: [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) (S. 12) · [DGP-Projektseite zum Register](https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister)

```yaml
- standard: other
  profile_or_url: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
  resource: Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz Grundmodul
  path: 1.11 Absprache / Vorausverfügung, Ausprägung „ACP“
  notes: 'Gemeinsamer Datensatz für Palliativ- und Hospizpatienten, Entwurf V6 vom 01.09.2019 (Anlage 1 der
    Informationsbroschüre vom 01.10.2019, S. 12). Das Register ist seit 2023 außer Betrieb (DGP: Betrieb
    im Juli 2023 bis auf Weiteres eingestellt, Datenlieferung bis 30.09.2023, neues Register in Entwicklung;
    https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister); der Eintrag beschreibt nur den Datensatz.
    Antwortkategorien: Patientenverfügung | Vollmacht | Betreuung | ACP. Zwei Angaben je Versorgungsabschnitt:
    vor Beginn bereits vorhanden, im Verlauf erstellt. true = Ausprägung ACP angegeben; ein angebotenes,
    aber abgelehntes ACP ist nicht abbildbar. Die ältere Fassung des Datensatzes (Version 18.7.2011)
    kennt die Ausprägung ACP nicht.'
```

### 3.2 advanceDirectiveDocument

- **Heute:** 3 Einträge. `kbv-mio` DPE und `fhir-mii-kds` Dokument stimmen und bleiben. Der `fhir-r4-base`-Eintrag (`:58–60`) ist unvollständig.
- **V02:** Der PIO Überleitungsbogen führt die Erklärung nach demselben Muster wie die Patientenkurzakte, mit denselben drei SNOMED-Codes. Das Ziel ist für die Pflege-Überleitung relevant.
- **V03:** nur Vervollständigung (URL, Version, Pfad zum Anhang).
- **V04:** Der Abschnittscode im IPS ist LOINC 42348-3 „Advance Healthcare Directives“, also der LOINC-Code des Elements. Das erklärt nicht, warum 42348-3 in `c80-doc-typecodes` fehlt (offener Punkt `:167`): LOINC führt den Code selbst als Dokument-Code (Scale Doc, Klasse DOC.ONTOLOGY).
- **V05 (zurückgestellt):** Register-Item 1.11 mit den Kategorien Patientenverfügung, Vollmacht, Betreuung, ACP.
- **Zielreihenfolge:** `kbv-mio` DPE (besteht), `kbv-mio` PIO (V02), `fhir-mii-kds` (besteht), `fhir-r4-base` (V03), `other` IPS (V04).

**V02 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: –

Belege: [PIO Überleitungsbogen, Consent_Statement](https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805178) · [PIO Überleitungsbogen, ValueSet](https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805342)

```yaml
- standard: kbv-mio
  profile_or_url: https://fhir.kbv.de/StructureDefinition/KBV_PR_MIO_ULB_Consent_Statement
  resource: Consent
  path: Consent.policyRule (Art der Erklärung); Consent.source[x]:sourceReference.display + Extension ablageort;
    Consent.provision.actor (bevollmächtigte Person)
  notes: 'KBV PIO Überleitungsbogen 1.0.0 (kbv.mio.ueberleitungsbogen). Gleiches Muster wie in der Patientenkurzakte:
    scope Pattern adr, category Pattern LOINC 59284-0 „Consent Document“, policyRule REQUIRED an https://fhir.kbv.de/ValueSet/KBV_VS_MIO_ULB_Health_Care_Proxy_Type
    (SNOMED 371538006 Advance directive report, 186065003 Power of attorney medical report, 772790007 Organ
    donor card). Einen Dokumentverweis gibt es nicht: sourceReference.reference ist verboten (max 0); vorgesehen
    ist der Ablageort über https://fhir.kbv.de/StructureDefinition/KBV_EX_MIO_ULB_Consent_File_Location (valueAddress).
    provision.actor.role Pattern SNOMED 54056000.'
```

**V03 · ersetzt den dritten Eintrag (`fhir-r4-base`, `:58–60`)** · Gruppe `formale-korrektur` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E7

Belege: [FHIR R4 DocumentReference](https://hl7.org/fhir/R4/documentreference.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/DocumentReference
  resource: DocumentReference
  path: DocumentReference.type; DocumentReference.content.attachment
  notes: 'FHIR R4 (4.0.1). Verweis auf das Dokument selbst. Das bloße Vorhandensein ohne Dokument wird in den
    KBV-Profilen als Consent mit scope adr (http://terminology.hl7.org/CodeSystem/consentscope) geführt.'
```

**V04 · anhängen** · Gruppe `international` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E2

Belege: [IPS 2.0.1, Composition](http://hl7.org/fhir/uv/ips/StructureDefinition-Composition-uv-ips.json) · [LOINC 42348-3 „Advance Healthcare Directives“ (tx.fhir.org)](https://tx.fhir.org/r4/CodeSystem/$lookup?system=http://loinc.org&code=42348-3)

```yaml
- standard: other
  profile_or_url: http://hl7.org/fhir/uv/ips/StructureDefinition/Composition-uv-ips
  resource: Composition
  path: Composition.section:sectionAdvanceDirectives.entry (Consent | DocumentReference)
  notes: 'HL7 International Patient Summary 2.0.1 (STU 2, 19.06.2026). Abschnitt 0..1 mit section.code Pattern
    LOINC 42348-3 (Advance Healthcare Directives), dem LOINC-Code des Elements; entry verweist auf Consent
    oder DocumentReference. IPS nutzt 42348-3 „Advance Healthcare Directives“ als Abschnittscode; LOINC selbst führt den Code als Dokument-Code
    (Scale Doc, Klasse DOC.ONTOLOGY).'
```

**V05 · anhängen** · Gruppe `register` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E4

Belege: [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) (S. 12) · [DGP-Projektseite zum Register](https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister)

```yaml
- standard: other
  profile_or_url: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
  resource: Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz Grundmodul
  path: 1.11 Absprache / Vorausverfügung, Ausprägungen „Patientenverfügung“, „Vollmacht“, „Betreuung“
  notes: 'Gemeinsamer Datensatz für Palliativ- und Hospizpatienten, Entwurf V6 vom 01.09.2019 (Anlage 1 der
    Informationsbroschüre vom 01.10.2019, S. 12). Das Register ist seit 2023 außer Betrieb (DGP: Betrieb
    im Juli 2023 bis auf Weiteres eingestellt, Datenlieferung bis 30.09.2023, neues Register in Entwicklung;
    https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister); der Eintrag beschreibt nur den Datensatz.
    Erfasst wird nur das Vorhandensein, kein Dokumentverweis. Zwei Angaben je Versorgungsabschnitt: vor
    Beginn bereits vorhanden, im Verlauf erstellt. „Betreuung“ meint die amtlich bestellte Betreuung
    und hat im Element keine Entsprechung.'
```

### 3.3 anxietyHadsScore

- **Heute:** kein Mapping.
- **V06:** Das MII-Modul PRO hat kein HADS-Profil und keinen HADS-Code im Score-Katalog. Der MII-Fragebogen `mii-qst-pro-hads` besteht nur aus einem Lizenzhinweis. Es bleibt die generische Score-Instanz.
- **V07:** `valueInteger` ist in FHIR R4 zulässig, im MII-Profil nicht.
- **Kein Ziel** in oBDS, ISiK, mCODE und den KBV-Basisprofilen. Der Kerndatensatz des eingestellten Registers führt „Angst“ nur als vierstufiges Symptom (Item 1.23), keinen HADS-Score.

**V06 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: –

Belege: [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh) · [MII PRO, Score-Katalog](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/CodeSystem-mii-cs-pro-score-catalogue.json)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-score-instance
  resource: Observation
  path: Observation.code = SNOMED 401319005; Observation.valueQuantity (UCUM {score}); Observation.method
    = SNOMED 273524006; Observation.derivedFrom -> QuestionnaireResponse
  notes: 'MII KDS PRO 2026.7.0 (stabil), generische Score-Instanz; ein eigenes HADS-Profil gibt es nicht.
    value[x] erlaubt nur Quantity, CodeableConcept oder string, kein integer: Wert als valueQuantity mit
    system http://unitsofmeasure.org und code {score}. Der Score-Katalog https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/CodeSystem/mii-cs-pro-score-catalogue
    (47 Codes) enthält keinen HADS-Code, daher der SNOMED-Code des Elements als Observation.code. Der Fragebogenkatalog
    führt hads; der Fragebogen https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/Questionnaire/mii-qst-pro-hads
    enthält aber nur einen Lizenzhinweis und keine Items. Eine Erfassung der Einzelantworten ist darüber
    nicht möglich.'
```

**V07 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code = SNOMED 401319005; Observation.valueInteger (0..21); Observation.category survey
  notes: FHIR R4 (4.0.1). valueInteger ist in R4 zulässig, im MII-Profil nicht.
```

### 3.4 caregiverBurden

- **Heute:** kein Mapping.
- **V08:** reiner Strukturvorschlag. Für CAREPAL, Zarit Burden Interview und Häusliche Pflegeskala gibt es keinen veröffentlichten Fragebogen und keinen Code.
- **Geprüft und verworfen:** MII-PRO-Fragebogenkatalog 2026.7.0 (26 Codes, keines der Instrumente). KBV PIO `Observation_Care_By_Relatives` (fragt, ob Pflege durch Angehörige möglich ist: anderes Merkmal). Item 1.28 „Überforderung der Familie, des Umfeldes“ im Kerndatensatz des eingestellten Registers (vierstufige Fremdeinschätzung: anderes Merkmal).

**V08 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: niedrig · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) · [FHIR R4 QuestionnaireResponse](https://hl7.org/fhir/R4/questionnaireresponse.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.method (Instrument) in der Score-Observation von caregiverBurdenScore; alternativ QuestionnaireResponse.questionnaire
  notes: 'FHIR R4 (4.0.1). Kein Standard-Ziel für die Instrumente: Der Fragebogenkatalog des MII-KDS-Moduls
    PRO 2026.7.0 (26 Codes) enthält weder CAREPAL noch Zarit Burden Interview noch Häusliche Pflegeskala;
    LOINC- und SNOMED-Codes fehlen (siehe value_set.notes). Das Instrument lässt sich daher nur mit lokalem
    Code führen: als Observation.method der Score-Observation oder, wenn ein eigener Fragebogen als Questionnaire
    hinterlegt ist, über QuestionnaireResponse.questionnaire mit source -> RelatedPerson (Angehörige:r)
    und subject -> Patient.'
```

### 3.5 caregiverBurdenScore

- **Heute:** kein Mapping.
- **V09:** FHIR R4 sieht `Observation.focus` genau für Beobachtungen über Angehörige vor. So bleibt sichtbar, dass der Wert eine andere Person betrifft (siehe Paket 10 der Nutzbarkeitsprüfung).
- **V10 (bedingt, nicht empfohlen):** Das MII-Profil passt formal (`focus` ist Must-Support). Es fehlt aber jeder Code für den Score. Nur aufnehmen, wenn ein Code festgelegt ist (E9).
- **Reihenfolge, falls beide übernommen werden:** V10 vor V09.

**V09 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation.focus](https://hl7.org/fhir/R4/observation-definitions.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.valueInteger; Observation.subject -> Patient; Observation.focus -> RelatedPerson (Angehörige:r);
    Observation.method (Instrument aus caregiverBurden)
  notes: 'FHIR R4 (4.0.1). Observation.focus (0..*, Reference(Any)) ist für Beobachtungen gedacht, deren
    Gegenstand nicht die Patient:in selbst ist, etwa Ehepartner:in oder Elternteil; die Patient:in bleibt
    subject. So ist erkennbar, dass der Wert eine andere Person betrifft. Observation.code bleibt offen
    (kein LOINC-/SNOMED-Code, siehe value_set.notes).'
```

**V10 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E9

Belege: [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-score-instance
  resource: Observation
  path: Observation.code (offen); Observation.valueQuantity (UCUM {score}); Observation.focus -> RelatedPerson;
    Observation.method (Instrument)
  notes: 'MII KDS PRO 2026.7.0 (stabil), generische Score-Instanz. focus ist Must-Support und nimmt die
    Angehörige:n auf; subject (1..1) bleibt die Patient:in. value[x] erlaubt kein integer, daher valueQuantity
    mit {score}. Der Score-Katalog enthält keinen Code für Zarit, CAREPAL oder HPS, und LOINC/SNOMED fehlen
    (siehe value_set.notes): Observation.code wäre projekt-lokal. Das Mapping ist deshalb formal möglich,
    aber nicht interoperabel.'
```

### 3.6 complexityLevel

- **Heute:** kein Mapping.
- **V11:** Nur die Struktur ist standardisiert. Der Wertebereich bleibt projekt-lokal. Kein Standard-Ziel (Abschnitt 4).

**V11 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code; Observation.valueCodeableConcept (low | medium | high)
  notes: 'FHIR R4 (4.0.1). Kein Standard-Ziel: Weder MII KDS (Onkologie 2026.0.3, PRO 2026.7.0, Basismodule
    2026.0.1) noch oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofile 1.10.0, KBV PIO Überleitungsbogen 1.0.0 oder
    mCODE STU4 kennen die Komplexitätsstufe der S3-LL Palliativmedizin. Code und Wertebereich bleiben
    projekt-lokal. Die OPS-Kodes 8-982 und 8-98e bezeichnen eine Komplexbehandlung, nicht die Komplexität
    der Situation.'
```

### 3.7 dyingPhaseDiagnosed

- **Heute:** kein Mapping.
- **V12:** SNOMED 399069006 ist „Dying process (observable entity)“ und passt als `Observation.code`. Als Diagnose nach MII KDS Diagnose ist der Code nicht zulässig: Er wird von keinem der drei Wurzelkonzepte des ValueSets subsumiert (Clinical finding, Event, Situation).

**V12 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) · [SNOMED 399069006 (tx.fhir.org)](https://tx.fhir.org/r4/CodeSystem/$lookup?system=http://snomed.info/sct&code=399069006)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code = SNOMED 399069006; Observation.valueBoolean; Observation.effectiveDateTime (Zeitpunkt
    der Feststellung)
  notes: 'FHIR R4 (4.0.1). SNOMED 399069006 ist „Dying process (observable entity)“ (SNOMED CT International
    20260701) und eignet sich damit als Observation.code. Als Condition nach MII KDS Diagnose (Basismodul
    2026.0.1) ist der Code nicht zulässig: Der SNOMED-Slice ist REQUIRED an Clinical finding (404684003),
    Event (272379006) und Situation (243796009) gebunden, 399069006 wird von keinem der drei subsumiert.
    Kein spezifisches Profil oder Feld in MII KDS, oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofilen 1.10.0 und
    mCODE STU4. Die Re-Evaluation nach spätestens 72 h ergibt je Feststellung eine neue Observation.'
```

### 3.8 dyspneaIntensityNrs

- **Heute:** kein Mapping.
- **V13:** Für die Atemnot-NRS gibt es keinen veröffentlichten Code (siehe `value_set.notes` des Elements). `Observation.code` bleibt offen.
- **V14 (zurückgestellt):** Register-Item 1.15 „Luftnot“, vierstufig. Der Datensatz nennt selbst die Schwellen zur NRS (0, 1–3, 4–6, 7–10). Die Umrechnung geht nur in eine Richtung.
- **Geprüft und verworfen:** KBV PIO `Observation_Qualitative_Description_Breathing` (Freitext zur Atmung). MII PRO `eortc-qlq-c30-dy` (EORTC-Skala, anderes Instrument). MIDOS2-Item „Luftnot“ (vierstufig). ISiK und KBV-Basisprofile kennen nur die Atemfrequenz.

**V13 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code (offen); Observation.valueInteger (0..10); Observation.performer -> Patient
  notes: 'FHIR R4 (4.0.1). Kein spezifisches Profil: ISiK 6.0.0 und KBV-Basisprofile 1.10.0 kennen nur die
    Atemfrequenz, der KBV PIO Überleitungsbogen 1.0.0 nur eine Freitextbeschreibung der Atmung, das MII-KDS-Modul
    PRO 2026.7.0 nur die EORTC-QLQ-C30-Dyspnoe-Skala und das vierstufige MIDOS2-Item Luftnot. Für die Atemnot-NRS
    0–10 gibt es keinen instrumentenunabhängigen LOINC-Code (siehe value_set.notes); SNOMED 267036007 ist
    ein Befund und kein Messgrößen-Code. Observation.code bleibt offen.'
```

**V14 · anhängen** · Gruppe `register` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E4

Belege: [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) (S. 13) · [DGP-Projektseite zum Register](https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister)

```yaml
- standard: other
  profile_or_url: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
  resource: Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz Grundmodul
  path: 1.15 Luftnot (kein | leicht | mittel | stark)
  notes: 'Gemeinsamer Datensatz für Palliativ- und Hospizpatienten, Entwurf V6 vom 01.09.2019 (Anlage 1 der
    Informationsbroschüre vom 01.10.2019, S. 13). Das Register ist seit 2023 außer Betrieb (DGP: Betrieb
    im Juli 2023 bis auf Weiteres eingestellt, Datenlieferung bis 30.09.2023, neues Register in Entwicklung;
    https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister); der Eintrag beschreibt nur den Datensatz.
    Vierstufig; der Datensatz gibt die Entsprechung zur NRS selbst an: kein = 0, leicht = 1–3, mittel
    = 4–6, stark = 7–10. Umrechnung nur NRS → Kategorie, nicht zurück. Angabe laut Patient:in oder
    stellvertretender Person; das Element lässt nur Selbsteinschätzung zu. Erhoben zu Beginn und Ende
    des Versorgungsabschnitts, nicht je Visite.'
```

### 3.9 functionalStatus

- **Heute:** kein Mapping.
- **Die Mappings gelten je Instrument.** V15 deckt ECOG und Karnofsky ab, V16 und V19 nur ECOG, V17 und V20 nur Karnofsky, V18 nur den Barthel-Index, V22 fängt AKPS und den ADL-Index nach Katz auf.
- **V15:** oBDS-Feld 12.1 mit ECOG 0–4, U oder Karnofsky 10 %–100 %. Pflichtfeld in Diagnose- und Verlaufsmeldung.
- **V16, V17:** Die Code-Muster der MII-Profile (ECOG: SNOMED 423740007 und LOINC 89262-0 „ECOG Performance Status [Interpretation]“; Karnofsky: SNOMED 761869008 und LOINC 89243-0 „Karnofsky Performance Status score“) sind die Codings des Elements. V17 nicht für AKPS verwenden.
- **V18:** Code-Muster SNOMED 725594005 und LOINC 96761-2 „Total score Barthel Index“ wie im Element. Das Profil verlangt alle 10 Einzelitems.
- **V19:** mCODE verlangt LOINC 89247-1 „ECOG Performance Status score“ und `valueInteger`. Das Element führt LOINC 89262-0 „ECOG Performance Status [Interpretation]“.
- **V21 (zurückgestellt):** Register-Item 1.8, fünf Textkategorien ohne Ziffern.
- **V22:** Für AKPS gibt es kein Profil. Die SNOMED-Textsuche nach „Australia-modified Karnofsky“ blieb ohne Treffer.
- **Offener Punkt des Elements bleibt:** ein Sammelelement oder instrumentspezifische Elemente (`functionalStatus.yaml:150–160`). Er wird dringlicher: V15–V17 verlangen kodierte Werte (0–4/U bzw. Prozentstufen), das Element hat keinen Wertebereich.

**V15 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [oBDS-XSD 3.1.0](https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd) (Zeilen 2074–2122, 4246, 6006) · [oBDS, Feld 12.1](https://basisdatensatz.de/feld/189/allgemeiner-leistungszustand)

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 12 Allgemeiner Leistungszustand (in der Diagnosemeldung 5 bzw. der Verlaufsmeldung 17)
  path: '12.1 Allgemeiner Leistungszustand (XSD: Diagnose/Allgemeiner_Leistungszustand bzw. Verlauf/Allgemeiner_Leistungszustand)'
  notes: 'Pflichtmeldung gem. § 65c SGB V; im XSD Pflichtfeld der Diagnose- und der Verlaufsmeldung. Allgemeiner_Leistungszustand_Typ:
    ECOG 0, 1, 2, 3, 4, U (unbekannt) oder Karnofsky 10% bis 100%. Feldseite 12.1: https://basisdatensatz.de/feld/189/allgemeiner-leistungszustand.
    XML-Namen nach https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd (oBDS 3.1.0, XSD vom 14.10.2026; Annahme
    durch die Landeskrebsregister geplant ab 01.04.2027). Deckt nur ECOG und Karnofsky ab, nicht AKPS, Barthel-Index
    oder ADL-Index nach Katz. Das Element hat keinen Wertebereich; für die Meldung sind die oBDS-Ausprägungen
    nötig (siehe offenen Punkt zu Datentyp und Wertebereich).'
```

**V16 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [MII Onkologie, Profil ECOG](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-ecog.json)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-allgemeiner-leistungszustand-ecog
  resource: Observation
  path: 'Observation.valueCodeableConcept.coding:obds (CodeSystem https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/CodeSystem/mii-cs-onko-allgemeiner-leistungszustand-ecog:
    0, 1, 2, 3, 4, U)'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Allgemeiner_Leistungszustand_ECOG); nur für das Instrument
    ECOG. Observation.code: coding:snomed 1..1 Pattern 423740007 und coding:loinc Pattern 89262-0 „ECOG Performance Status [Interpretation]“, also
    zwei Codings des Elements. value[x] 1..1 nur CodeableConcept; coding:obds 1..1 REQUIRED mii-vs-onko-allgemeiner-leistungszustand-ecog,
    optional coding:loinc (ConceptMap mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc).'
```

**V17 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [MII Onkologie, Profil Karnofsky](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-karnofsky.json)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-allgemeiner-leistungszustand-karnofsky
  resource: Observation
  path: 'Observation.valueCodeableConcept.coding:obds (CodeSystem https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/CodeSystem/mii-cs-onko-allgemeiner-leistungszustand-karnofsky:
    100% bis 0% in Zehnerschritten)'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Allgemeiner_Leistungszustand_Karnofsky); nur für den
    Karnofsky-Index. Observation.code: coding:snomed 1..1 Pattern 761869008 und coding:loinc Pattern 89243-0 „Karnofsky Performance Status score“,
    also zwei Codings des Elements. value[x] 1..1 nur CodeableConcept; coding:obds 1..1 REQUIRED mii-vs-onko-allgemeiner-leistungszustand-karnofsky,
    optional coding:loinc (ConceptMap mii-cm-onko-allgemeiner-leistungszustand-karnofsky-loinc). Das CodeSystem
    enthält auch 0%, das oBDS-XSD 3.1.0 nur 10% bis 100%. Nicht für AKPS-Werte verwenden (siehe value_set.notes).'
```

**V18 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [PIO Überleitungsbogen, Total_Barthel_Index](https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805248)

```yaml
- standard: kbv-mio
  profile_or_url: https://fhir.kbv.de/StructureDefinition/KBV_PR_MIO_ULB_Observation_Total_Barthel_Index
  resource: Observation
  path: Observation.valueQuantity.value (0..100); Observation.hasMember -> 10 Barthel-Einzelitems
  notes: 'KBV PIO Überleitungsbogen 1.0.0 (kbv.mio.ueberleitungsbogen); nur für den Barthel-Index. Observation.code
    mit genau zwei Codings: SNOMED 725594005 und LOINC 96761-2 „Total score Barthel Index“, beide im Element vorhanden. valueQuantity
    1..1 mit Wert 0 bis 100; unit, system und code sind verboten (max 0). hasMember 10..10: Das Profil verlangt
    alle zehn Einzelitems (Mobilität, Transfer, Toilettenbenutzung, Harn- und Stuhlkontrolle, Treppensteigen,
    An-/Auskleiden, Essen, Baden, Körperpflege); ein Gesamtwert allein erfüllt es nicht.'
```

**V19 · anhängen** · Gruppe `international` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [mCODE STU4, ECOG](http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html)

```yaml
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-ecog-performance-status
  resource: Observation
  path: Observation.valueInteger
  notes: 'mCODE STU4 (4.0.0); nur für das Instrument ECOG. Observation.code Pattern LOINC 89247-1 „ECOG Performance Status score“ (ECOG
    Performance Status score), nicht das im Element geführte 89262-0 (ECOG Performance Status [Interpretation]).
    Wert als valueInteger; Observation.interpretation ist REQUIRED an die LOINC-Antwortliste LL529-9 „ECOG_Performance status“ gebunden.'
```

**V20 · anhängen** · Gruppe `international` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E10

Belege: [mCODE STU4, Karnofsky](http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-karnofsky-performance-status.html)

```yaml
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-karnofsky-performance-status
  resource: Observation
  path: Observation.valueInteger
  notes: mCODE STU4 (4.0.0); nur für den Karnofsky-Index. Observation.code Pattern LOINC 89243-0 „Karnofsky Performance Status score“, im Element
    vorhanden. Wert als valueInteger (0 bis 100 in Zehnerschritten).
```

**V21 · anhängen** · Gruppe `register` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E4

Belege: [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) (S. 10) · [DGP-Projektseite zum Register](https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister)

```yaml
- standard: other
  profile_or_url: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
  resource: Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz Grundmodul
  path: 1.8 Funktionsstatus (ECOG)
  notes: 'Gemeinsamer Datensatz für Palliativ- und Hospizpatienten, Entwurf V6 vom 01.09.2019 (Anlage 1 der
    Informationsbroschüre vom 01.10.2019, S. 10). Das Register ist seit 2023 außer Betrieb (DGP: Betrieb
    im Juli 2023 bis auf Weiteres eingestellt, Datenlieferung bis 30.09.2023, neues Register in Entwicklung;
    https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister); der Eintrag beschreibt nur den Datensatz.
    Fünf Textkategorien von „normale Aktivität“ bis „pflegebedürftig, permanent bettlägerig“, ohne Ziffern;
    sie entsprechen der Reihenfolge nach ECOG 0 bis 4 (Zuordnung im Datensatz nicht ausdrücklich angegeben).
    Erhoben zu Beginn und Ende des Versorgungsabschnitts.'
```

**V22 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E10

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code (Instrument bzw. Score); Observation.value[x]
  notes: 'FHIR R4 (4.0.1). Auffangziel für die Instrumente ohne Profil: AKPS (kein Profil und kein LOINC-/SNOMED-Code;
    Suche „Australia-modified Karnofsky“ in SNOMED CT International 20260701 ohne Treffer) und ADL-Index
    nach Katz. Im HL7 International Patient Summary 2.0.1 gehört der Funktionsstatus in Composition.section:sectionFunctionalStatus
    (LOINC 47420-5 „Functional Status Assessment Note“; entry Condition, ClinicalImpression oder DocumentReference).'
```

### 3.10 illnessPhase

- **Heute:** kein Mapping.
- **V23:** Nur die Struktur ist standardisiert. Die Textsuche in SNOMED CT International 20260701 nach „phase of illness“ und „palliative care phase“ blieb ohne Treffer. Kein Standard-Ziel (Abschnitt 4).

**V23 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code; Observation.valueCodeableConcept (stable | unstable | deteriorating | dying)
  notes: 'FHIR R4 (4.0.1). Kein Standard-Ziel: Die Krankheitsphase nach S3-LL Palliativmedizin kommt weder
    in MII KDS (Onkologie 2026.0.3, PRO 2026.7.0, Basismodule 2026.0.1) noch in oBDS 3.1.0, ISiK 6.0.0,
    KBV-Basisprofilen 1.10.0, KBV PIO Überleitungsbogen 1.0.0 oder mCODE STU4 vor. SNOMED CT International
    20260701 enthält kein Konzept „phase of illness“ bzw. „palliative care phase“ (Textsuche ohne Treffer).
    Code und Wertebereich bleiben projekt-lokal.'
```

### 3.11 opioidDailyOmme

- **Heute:** 1 Eintrag (`fhir-r4-base` Observation). Er stimmt.
- **Kein Vorschlag.** Ein spezifisches Ziel gibt es nicht: Der Kerndatensatz des eingestellten Registers führt nur Medikamentenklassen (Item 1.30: Opioide Stufe 2, Stufe 3), keine Äquivalenzdosis. Ob LOINC oder SNOMED inzwischen einen Code für die oMME haben, wurde nicht erneut geprüft.

### 3.12 painIntensityNrs

- **Heute:** kein Mapping.
- **V24:** `KBV_PR_Base_Observation_Pain_Scale_Score` ist das einzige Profil für Schmerzskalen-Scores in den geprüften nationalen Paketen. Es steht mindestens seit `kbv.basis` 1.6.0 im Paket. Der Slice für SNOMED 1284857008 ist `0..*`, also nicht Pflicht. Das Element führt als Messgrößen-Code bisher nur LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“. Das Schema hat keinen `standard`-Wert für KBV-Basisprofile; `other` ist im Katalog schon für ein KBV-Profil in Gebrauch (`elements/primary-care/workIncapacityCertificate.yaml:24–25`).
- **V25:** Das MII-Modul PRO hat kein eigenes NRS-Profil. Vorbild ist das PROMIS-29-Einzelitem „Pain Intensity“, das als Score-Instanz modelliert ist (anderes Item: Durchschnitt der letzten 7 Tage). Gilt nur für die Selbsteinschätzung.
- **V26:** `performer` trennt Selbst- und Fremdeinschätzung (offener Punkt des Elements).
- **V27 (zurückgestellt):** Register-Item 1.12 „Schmerzen“, vierstufig mit dokumentierten NRS-Schwellen. Umrechnung nur von der NRS zur Kategorie.
- **Geprüft und verworfen:** KBV PIO `Observation_Pain` (nur Vorliegen von Schmerz: kein Schmerz, Schmerz, unbekannt). ISiK 6.0.0, oBDS 3.1.0 und mCODE STU4 haben kein Schmerzprofil bzw. -feld.

**V24 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E2

Belege: [KBV-Basisprofile, Pain_Scale_Score](https://simplifier.net/packages/kbv.basis/1.10.0/files/3943172) · [KBV-Basisprofile, ValueSet Schmerzskalen](https://simplifier.net/packages/kbv.basis/1.10.0/files/3943212)

```yaml
- standard: other
  profile_or_url: https://fhir.kbv.de/StructureDefinition/KBV_PR_Base_Observation_Pain_Scale_Score
  resource: Observation
  path: Observation.code.coding:snomed = SNOMED 1284857008; Observation.valueQuantity (UCUM-Code 1); Observation.category:survey
  notes: 'KBV-Basisprofile 1.10.0 (kbv.basis; Profildatum 15.10.2026), Profil KBV_PR_Base_Observation_Pain_Scale_Score.
    category:survey 1..1. code.coding:snomed (0..*; system, version, code und display darin Pflicht) ist EXTENSIBLE
    an https://fhir.kbv.de/ValueSet/KBV_VS_Base_Pain_Scale_SNOMED_CT gebunden: 1284857008 Numeric Pain Rating
    Scale score, 443394008 Visual analogue scale pain score, 1144798005 Verbal Rating Scale pain intensity
    score. Das Slicing von code.coding ist offen, LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“ kann als weiteres Coding mitgeführt werden.
    value[x] nur Quantity oder CodeableConcept; valueQuantity mit system http://unitsofmeasure.org und code
    1, nicht {score}. Der Integerwert des Elements wird zu valueQuantity.value. Das Schema hat keinen eigenen
    standard-Wert für KBV-Basisprofile, daher other.'
```

**V25 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: –

Belege: [MII PRO, Score-Instanz](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/profiles/mii-pr-pro-score-instance.fsh) · [MII PRO, PROMIS-29 Pain Intensity](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-promis-29-pain-intensity.json)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-score-instance
  resource: Observation
  path: Observation.code = LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“; Observation.valueQuantity (UCUM {score}); Observation.performer
  notes: 'MII KDS PRO 2026.7.0 (stabil), generische Score-Instanz; ein eigenes NRS-Schmerzprofil gibt es
    in MII KDS nicht. value[x] erlaubt nur Quantity, CodeableConcept oder string, kein integer. Vorbild
    im selben Modul: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-promis-29-pain-intensity
    bildet ein Einzelitem 0–10 als Score-Instanz ab (LOINC 75261-8 „How intense was your average pain in the past 7 days [PROMIS]“, durchschnittlicher Schmerz der letzten
    7 Tage; anderes Item, nicht verwenden). Gilt nur für die Selbsteinschätzung; Fremdeinschätzungen sind
    keine patientenberichteten Daten.'
```

**V26 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code = LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“; Observation.valueInteger (0..10); Observation.performer (Patient
    | RelatedPerson | Practitioner)
  notes: 'FHIR R4 (4.0.1). Observation.performer unterscheidet Selbsteinschätzung (Patient) von Fremdeinschätzung
    (RelatedPerson, Practitioner); siehe offenen Punkt zum Erfassungsmodus. Kein Schmerzprofil in ISiK 6.0.0,
    kein Feld in oBDS 3.1.0, kein Profil in mCODE STU4. Der KBV PIO Überleitungsbogen 1.0.0 (KBV_PR_MIO_ULB_Observation_Pain)
    bildet nur das Vorliegen von Schmerz ab (SNOMED 406189006 mit kein Schmerz | Schmerz | unbekannt),
    nicht die Intensität.'
```

**V27 · anhängen** · Gruppe `register` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E4

Belege: [DGP-Broschüre zum Register, 2019 (PDF)](https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf) (S. 13) · [DGP-Projektseite zum Register](https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister)

```yaml
- standard: other
  profile_or_url: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
  resource: Nationales Hospiz- und Palliativregister (DGP), Kerndatensatz Grundmodul
  path: 1.12 Schmerzen (kein | leicht | mittel | stark)
  notes: 'Gemeinsamer Datensatz für Palliativ- und Hospizpatienten, Entwurf V6 vom 01.09.2019 (Anlage 1 der
    Informationsbroschüre vom 01.10.2019, S. 13). Das Register ist seit 2023 außer Betrieb (DGP: Betrieb
    im Juli 2023 bis auf Weiteres eingestellt, Datenlieferung bis 30.09.2023, neues Register in Entwicklung;
    https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister); der Eintrag beschreibt nur den Datensatz.
    Vierstufig; der Datensatz gibt die Entsprechung zur NRS selbst an: kein = 0, leicht = 1–3, mittel
    = 4–6, stark = 7–10. Umrechnung nur NRS → Kategorie, nicht zurück. Angabe laut Patient:in oder
    stellvertretender Person. Erhoben zu Beginn und Ende des Versorgungsabschnitts, nicht je Visite.'
```

### 3.13 painType

- **Heute:** kein Mapping.
- **V28:** Beide Codes des Elements sind Befunde („finding“) und werden von 404684003 subsumiert. Sie sind im SNOMED-Slice von MII KDS Diagnose zulässig. Ob der Schmerztyp als Diagnose geführt werden soll, ist eine Modellierungsentscheidung.
- **V29:** Mischschmerz bleibt ungelöst (offener Punkt des Elements).
- **Alternative, nicht vorgeschlagen:** MII KDS Symptom (`finding-observation`, `finding-condition`), nur als Ballot 2027.0.0-ballot vorhanden (E11).

**V28 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: –

Belege: [MII Diagnose, Profil](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Diagnose_Condition.fsh) · [MII Diagnose, ValueSet SNOMED](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Diagnose_DiagnoseCodes_SNOMED.fsh)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/StructureDefinition/Diagnose
  resource: Condition
  path: Condition.code.coding:sct (SNOMED 247398009 bzw. 735644008)
  notes: 'MII KDS Diagnose (Basismodul 2026.0.1). code.coding:sct ist REQUIRED an https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/ValueSet/diagnoses-sct
    gebunden (is-a 404684003 Clinical finding, 272379006 Event, 243796009 Situation with explicit context).
    247398009 Neuropathic pain (finding) und 735644008 Chronic nociceptive pain (finding) werden von 404684003
    subsumiert (SNOMED CT International 20260701) und sind damit zulässig. Mischschmerz ist nur als zwei
    Conditions darstellbar (siehe offenen Punkt). Eine spezifische ICD-10-GM-Entsprechung für die Unterscheidung
    nozizeptiv/neuropathisch wurde nicht geprüft. Alternative nur als Ballot: MII KDS Symptom 2027.0.0-ballot
    (finding-observation, finding-condition).'
```

**V29 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Condition](https://hl7.org/fhir/R4/condition.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Condition
  resource: Condition
  path: Condition.code
  notes: FHIR R4 (4.0.1). Kein spezifisches Profil oder Feld in oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofilen
    1.10.0, KBV PIO Überleitungsbogen 1.0.0 und mCODE STU4.
```

### 3.14 palliativeCareTier

- **Heute:** kein Mapping.
- **V30:** Nur die Struktur ist standardisiert. Die Werte PBP, APV und SPV bleiben projekt-lokal. Kein Standard-Ziel für die Stufe (Abschnitt 4).
- **V31 (Näherung, nicht empfohlen):** Die OPS-Kodes zeigen eine erbrachte stationäre Leistung, nicht die indizierte Stufe. Welcher Kode welcher Stufe entspricht, ist eine fachliche Festlegung und nicht belegt (E3).
- **Weitere Näherungen in Routinedaten, nicht als Mapping vorgeschlagen:** Fachabteilungsschlüssel 3752 „Palliativmedizin“ in `Encounter.serviceType` (MII KDS Fall, Slice `ErweiterterFachabteilungsschluessel`; https://simplifier.net/packages/de.basisprofil.r4/1.6.0/files/3644138). ICD-10-GM Z51.5 (steht schon als Coding im Element). Items 1.9 und 1.10 im Kerndatensatz des eingestellten Registers (meldende und beteiligte Versorger).
- **Nicht gefunden:** ein FHIR-Profil für die SAPV-Verordnung (Muster 63). Dass es keines gibt, ist nicht bestätigt.
- **Reihenfolge, falls beide übernommen werden:** V31 vor V30.

**V30 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code; Observation.valueCodeableConcept (PBP | APV | SPV)
  notes: 'FHIR R4 (4.0.1). Kein Standard-Ziel für die Versorgungsstufe: weder in MII KDS (Onkologie 2026.0.3,
    PRO 2026.7.0, Basismodule 2026.0.1) noch in oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofilen 1.10.0, KBV PIO
    Überleitungsbogen 1.0.0 oder mCODE STU4. Ein FHIR-Profil für die SAPV-Verordnung (Muster 63) wurde
    nicht gefunden. Code und Wertebereich bleiben projekt-lokal.'
```

**V31 · anhängen** · Gruppe `naeherung` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E3

Belege: [OPS 2027, 8-97 bis 8-98](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm) · [MII Prozedur, Profil](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.code.coding:ops (OPS 8-98e, 8-98h, 8-982)
  notes: 'NÄHERUNG, kein Wert-Mapping. MII KDS Prozedur (Basismodul 2026.0.1); code.coding:ops ist REQUIRED
    an mii-vs-prozedur-ops gebunden. OPS 2027 (Stand 16.10.2026; Kodes auch in OPS 2026): 8-98e Spezialisierte
    stationäre palliativmedizinische Komplexbehandlung, 8-98h Spezialisierte palliativmedizinische Komplexbehandlung
    durch einen Palliativdienst, 8-982 Palliativmedizinische Komplexbehandlung. Die Kodes belegen eine
    erbrachte stationäre Leistung, nicht die indizierte Versorgungsstufe; ambulante Versorgung (AAPV, SAPV)
    und die Basisversorgung erfassen sie nicht. Welcher Kode welcher Stufe (APV, SPV) entspricht, ist fachlich
    festzulegen. Weitere Näherung: Encounter.serviceType mit erweitertem Fachabteilungsschlüssel 3752 Palliativmedizin
    (MII KDS Fall).'
```

### 3.15 phq9DepressionScore

- **Heute:** kein Mapping. Das Element erwähnt die Abbildung im MII-Modul PRO nur in einem offenen Punkt.
- **V32:** Das Profil legt `Observation.code` auf LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ fest, den Code des Elements. Es ist `active`, aber als `experimental` markiert. Der Wert ist nur als Quantity zulässig.
- **V33:** `valueInteger` ist in FHIR R4 zulässig, im MII-Profil nicht.
- **Kein Ziel** in oBDS, ISiK, mCODE und den KBV-Basisprofilen.

**V32 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: –

Belege: [MII PRO, Profil PHQ-9](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/input/fsh/definitions/phq-9/mii-pr-pro-observation-phq-9.fsh)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-observation-phq-9
  resource: Observation
  path: Observation.code = LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“; Observation.valueQuantity (UCUM {score}); Observation.method =
    LOINC 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“; Observation.derivedFrom -> QuestionnaireResponse
  notes: 'MII KDS PRO 2026.7.0 (stabil; Profil status active, experimental true), Basis mii-pr-pro-score-instance.
    Observation.code ist auf LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ festgelegt, den Code des Elements. value[x] nur Quantity: Score
    als valueQuantity mit system http://unitsofmeasure.org und code {score} statt integer. Verweis auf https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/ObservationDefinition/mii-obsdef-pro-score-phq-9
    (Wertebereich 0–27, 0 Nachkommastellen). Einzelantworten über den Fragebogen https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/Questionnaire/mii-qst-pro-phq-9
    als QuestionnaireResponse nach mii-pr-pro-questionnaire-response, verknüpft über derivedFrom.'
```

**V33 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code = LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“; Observation.valueInteger (0..27); Observation.category survey
  notes: FHIR R4 (4.0.1). valueInteger ist in R4 zulässig, im MII-Profil nicht.
```

### 3.16 qualityOfLifeScore

- **Heute:** 2 Einträge. `fhir-mii-kds` Score-Instanz stimmt und bleibt. Der `fhir-r4-base`-Eintrag (`:47–49`) ist überholt.
- **V34:** löst den Mapping-Teil des offenen Punkts `:199`. Der Datentyp `integer` des Elements bleibt eine eigene Entscheidung.

**V34 · ersetzt den zweiten Eintrag (`fhir-r4-base`, `:47–49`)** · Gruppe `formale-korrektur` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E7

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code; Observation.valueQuantity (UCUM {score}); Observation.derivedFrom -> QuestionnaireResponse
  notes: 'FHIR R4 (4.0.1). valueQuantity statt valueInteger: EORTC-Skalenwerte sind nach der linearen Transformation
    auf 0–100 meist nicht ganzzahlig, und Observation.value[x] kennt kein decimal (siehe offenen Punkt
    zum Datentyp). Die Einzelantworten stehen in einer eigenen QuestionnaireResponse (http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse).'
```

### 3.17 spiritualNeedsAssessment

- **Heute:** kein Mapping.
- **V35:** SNOMED 105408001 ist „Spiritual assessment (procedure)“ und wird von 71388002 subsumiert. Gleiches Muster wie bei `advanceCarePlanning`, mit derselben offenen Frage zum Wert `false`.
- **V36:** generischer Eintrag. In den übrigen geprüften Standards gibt es kein spezifisches Ziel.
- **Nicht abbildbar:** Die Einwilligungsvorgabe aus `constraints_de` lässt sich im Mapping nicht ausdrücken. Sie gehört ins Zugriffskonzept.

**V35 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: –

Belege: [MII Prozedur, Profil](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh) · [SNOMED 105408001 (tx.fhir.org)](https://tx.fhir.org/r4/CodeSystem/$lookup?system=http://snomed.info/sct&code=105408001)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.code.coding:sct = SNOMED 105408001; Procedure.status; Procedure.performed[x]
  notes: 'MII KDS Prozedur (Basismodul 2026.0.1). code.coding:sct ist REQUIRED an https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/ValueSet/procedures-sct
    gebunden (Nachfahren von 71388002 |Procedure|); 105408001 Spiritual assessment (procedure) wird davon
    subsumiert (SNOMED CT International 20260701). performed[x] 1..1. Vorschlag für das Boolean-Element,
    analog advanceCarePlanning: true = Procedure mit status completed, false = keine Procedure bzw. status
    not-done. Die Einwilligungsvorgabe aus constraints_de (Dokumentation nur mit Einverständnis) ist im
    Profil nicht abbildbar und gehört ins Zugriffskonzept.'
```

**V36 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Procedure](https://hl7.org/fhir/R4/procedure.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.code; Procedure.status; Procedure.performed[x]
  notes: FHIR R4 (4.0.1). Kein spezifisches Profil oder Feld in oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofilen
    1.10.0, KBV PIO Überleitungsbogen 1.0.0 und mCODE STU4.
```

### 3.18 symptomAssessmentInstrument

- **Heute:** kein Mapping.
- **V37:** Für MIDOS2 gibt es einen MII-Fragebogen (Status `draft`) und den Katalogcode `midos-midos2`. Für ESAS, IPOS und das Distress-Thermometer gibt es keinen MII-Fragebogen.
- **V38:** generischer Formular-Container im Krankenhaus-Primärsystem, ohne Bezug zu Palliativinstrumenten. Sicherheit niedrig.
- **V39:** generischer Eintrag; nennt die OPS-Kodes 1-774 und 1-773 als Näherung in Abrechnungsdaten.
- **Näherung, nicht als eigenes Mapping vorgeschlagen:** OPS 1-774 „Standardisiertes palliativmedizinisches Basisassessment (PBA)“ und 1-773 „Multidimensionales palliativmedizinisches Screening und Minimalassessment“ zeigen, dass standardisiert erhoben wurde, nicht womit. Laut DGP gehören zum PBA verpflichtend der Kerndatensatz des Registers, ein Selbsterfassungsinstrument und eine Analyse der sozialen Situation. Das ist eine Empfehlung der Fachgesellschaft, keine OPS-Vorgabe (Stand 01/2016, Änderung 08/2022, also vor der Einstellung des Registers): https://www.dgpalliativmedizin.de/images/DGP_Palliativmedizinisches_Basisassessment_2016_%C3%84nd_2022.pdf (S. 2). Dieselbe Übersicht nennt den Kerndatensatz in der Fassung „Version 18.7.2011“ (S. 3).

**V37 · anhängen** · Gruppe `spezifisches-ziel` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: –

Belege: [MII PRO, Fragebogen MIDOS2](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-midos-midos2.json) · [MII PRO, Fragebogenkatalog](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/CodeSystem-mii-cs-pro-questionnaire-catalogue.json)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-questionnaire-response
  resource: QuestionnaireResponse
  path: QuestionnaireResponse.questionnaire (Canonical des Instruments)
  notes: 'MII KDS PRO 2026.7.0 (MII_PR_PRO_QuestionnaireResponse, Basis SDC 3.0.0). Das Instrument ergibt
    sich aus QuestionnaireResponse.questionnaire. Nur für MIDOS2 gibt es einen MII-Fragebogen: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/Questionnaire/mii-qst-pro-midos-midos2
    (status draft; 11 Symptom-Items vierstufig, Wohlbefinden, Freitext) mit Questionnaire.code midos-midos2
    aus https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/CodeSystem/mii-cs-pro-questionnaire-catalogue.
    Dieser Katalogcode kann den projekt-lokalen Platzhalter MIDOS2 ergänzen. Für ESAS/ESAS-r, IPOS/POS und
    das Distress-Thermometer enthält der Katalog (26 Codes) keinen Eintrag; dafür wären eigene Questionnaire-Ressourcen
    nötig. Der Ballot 2027.0.0-ballot.2 ergänzt den Score-Code midos2-symptom-sum.'
```

**V38 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: niedrig · Entscheidung: –

Belege: [ISiK 6.0.0, ISiKFormularDaten](https://github.com/gematik/spec-ISiK-Basismodul/blob/v.6.0.0/Resources/fsh-generated/resources/StructureDefinition-ISiKFormularDaten.json)

```yaml
- standard: fhir-isik
  profile_or_url: https://gematik.de/fhir/isik/StructureDefinition/ISiKFormularDaten
  resource: QuestionnaireResponse
  path: QuestionnaireResponse.questionnaire
  notes: 'ISiK Stufe 6 (de.gematik.isik 6.0.0). Generisches Profil für ausgefüllte Formulare im Krankenhaus-Primärsystem;
    questionnaire 1..1, subject 1..1, authored 1..1. Das zugehörige Formular folgt https://gematik.de/fhir/isik/StructureDefinition/ISiKFormularDefinition.
    ISiK definiert keine Palliativ-Instrumente.'
```

**V39 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 QuestionnaireResponse](https://hl7.org/fhir/R4/questionnaireresponse.profile.json)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/QuestionnaireResponse
  resource: QuestionnaireResponse
  path: QuestionnaireResponse.questionnaire; alternativ Observation.method an den abgeleiteten Score- bzw.
    Symptom-Observations
  notes: 'FHIR R4 (4.0.1). Die SNOMED-Codes des Elements (451021004 ESAS, 718975008 und 718973001 IPOS) sind
    Assessment-scale-Konzepte und eignen sich als Questionnaire.code bzw. Observation.method. Näherung
    in Abrechnungsdaten: OPS 1-774 Standardisiertes palliativmedizinisches Basisassessment (PBA) und 1-773
    Multidimensionales palliativmedizinisches Screening und Minimalassessment (Kurzform des Basisassessments)
    zeigen, dass standardisiert erhoben wurde, nicht mit welchem Instrument (OPS 2027, Stand 16.10.2026).'
```

### 3.19 treatmentDecisionDocumentation

- **Heute:** 3 Einträge. `gematik-epa-fhir` MHD und `fhir-mii-kds` Dokument stimmen und bleiben. Der `fhir-r4-base`-Eintrag (`:30–32`) ist unvollständig.
- **V40:** Der Freitext „CarePlan / DocumentReference“ wird durch zwei saubere Einträge ersetzt: V40a (DocumentReference) und V40b (CarePlan). Beide gehören zusammen. Der bestehende MII-Eintrag verweist im Text auf den CarePlan-Eintrag (`:55`); ohne V40b liefe dieser Verweis ins Leere.
- **Zielreihenfolge:** `gematik-epa-fhir` (besteht), `fhir-mii-kds` (besteht), dann V40a und V40b am Ende.
- **Hinweis ohne Vorschlag:** Für ein einzelnes strukturiertes Therapieziel gibt es `KBV_PR_Base_Treatment_Goal` (Goal, `kbv.basis` 1.10.0; https://simplifier.net/packages/kbv.basis/1.10.0/files/3943184). Das Element ist aber ein Dokumentverweis.

**V40a · ersetzt den ersten Eintrag (`fhir-r4-base`, `:30–32`)** · Gruppe `formale-korrektur` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E7

Belege: [FHIR R4 DocumentReference](https://hl7.org/fhir/R4/documentreference.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/DocumentReference
  resource: DocumentReference
  path: DocumentReference.type; DocumentReference.content.attachment
  notes: FHIR R4 (4.0.1). Verweis auf das Dokument mit dem Ergebnis der Entscheidungsfindung.
```

**V40b · anhängen** · Gruppe `formale-korrektur` · Empfehlung: ja · Sicherheit: hoch · Entscheidung: E7

Belege: [FHIR R4 CarePlan](https://hl7.org/fhir/R4/careplan.html)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/CarePlan
  resource: CarePlan
  path: CarePlan.goal -> Goal (Therapieziel); CarePlan.activity (vereinbarte Maßnahmen)
  notes: 'FHIR R4 (4.0.1). Strukturierte Fassung von Therapieziel und Maßnahmen, falls nicht nur ein Dokument
    abgelegt wird. Für ein einzelnes Behandlungsziel gibt es national https://fhir.kbv.de/StructureDefinition/KBV_PR_Base_Treatment_Goal
    (Goal, KBV-Basisprofile 1.10.0).'
```

### 3.20 wishToDie

- **Heute:** kein Mapping.
- **V41:** SNOMED 225876004 ist „Wanting to die (finding)“. Ein Befundcode mit Boolean-Wert ist ein mögliches, aber nicht normiertes Muster. Die Vertraulichkeit läuft über `meta.security`.
- **V42 (bedingt, nicht empfohlen):** Formal zulässig, weil der Code von 404684003 subsumiert wird. Ob ein Todeswunsch als Diagnose in ein Forschungs-Datenintegrationszentrum fließen soll, ist eine Datenschutz- und Fachfrage. Nicht aufnehmen, bevor das Zugriffskonzept steht (E8).
- **Reihenfolge, falls beide übernommen werden:** V42 vor V41.

**V41 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: ja · Sicherheit: mittel · Entscheidung: E1

Belege: [FHIR R4 Observation](https://hl7.org/fhir/R4/observation.profile.json) · [SNOMED 225876004 (tx.fhir.org)](https://tx.fhir.org/r4/CodeSystem/$lookup?system=http://snomed.info/sct&code=225876004)

```yaml
- standard: fhir-r4-base
  profile_or_url: http://hl7.org/fhir/StructureDefinition/Observation
  resource: Observation
  path: Observation.code = SNOMED 225876004; Observation.valueBoolean; Observation.meta.security
  notes: 'FHIR R4 (4.0.1). 225876004 ist ein Befundkonzept (finding); ein Befundcode als Observation.code
    mit valueBoolean ist möglich, aber nicht normiert (Muster offen, vgl. followUpHistoryFinding). Vertraulichkeit
    über Observation.meta.security, z. B. http://terminology.hl7.org/CodeSystem/v3-Confidentiality Code
    R (restricted). Kein spezifisches Profil oder Feld in MII KDS, oBDS 3.1.0, ISiK 6.0.0, KBV-Basisprofilen
    1.10.0, KBV PIO Überleitungsbogen 1.0.0 und mCODE STU4.'
```

**V42 · anhängen** · Gruppe `generisch-kein-standard` · Empfehlung: nein · Sicherheit: niedrig · Entscheidung: E8

Belege: [MII Diagnose, ValueSet SNOMED](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Diagnose_DiagnoseCodes_SNOMED.fsh)

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/StructureDefinition/Diagnose
  resource: Condition
  path: Condition.code.coding:sct = SNOMED 225876004; Condition.verificationStatus
  notes: 'MII KDS Diagnose (Basismodul 2026.0.1). code.coding:sct ist REQUIRED an https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/ValueSet/diagnoses-sct
    gebunden; 225876004 Wanting to die (finding) wird von 404684003 Clinical finding subsumiert (SNOMED
    CT International 20260701) und ist damit formal zulässig. true = Condition mit verificationStatus confirmed,
    false = keine Condition bzw. verificationStatus refuted. Schutzbedürftige Angabe: Ob sie als Diagnose
    in ein Datenintegrationszentrum fließen darf, ist vor Nutzung dieses Mappings mit Datenschutz und Ethik
    zu klären (siehe offene Punkte zum Zugriffskonzept).'
```

## 4 Kein Standard vorhanden

Für diese Elemente gibt es in den geprüften Standards kein Profil und kein Feld, das genau dieses Merkmal meint. Vorgeschlagen ist jeweils nur ein generisches Ziel, damit Entwickler:innen eine Zielressource haben.

Gesucht wurde in: MII KDS Onkologie 2026.0.3 (Profilliste), MII KDS PRO 2026.7.0 (Profile, Score- und Fragebogenkatalog), MII-Basismodule 2026.0.1, MII KDS Symptom 2027.0.0-ballot, oBDS-XSD 3.1.0 (Volltext), ISiK 6.0.0 (178 StructureDefinitions), KBV-Basisprofile 1.10.0 (44 Profile), KBV PIO Überleitungsbogen 1.0.0 (91 Profile), mCODE STU4 (Artefaktliste), IPS 2.0.1 (Abschnitte) und im Kerndatensatz des Hospiz- und Palliativregisters (Entwurf V6, Items 1.1–1.38; Register seit 2023 außer Betrieb). Ein eigenes MII-Modul für Palliativversorgung gibt es nicht.

**Ohne Standard-Ziel (11 Elemente):**

- **anxietyHadsScore:** nur das generische MII-PRO-Score-Profil. Kein HADS-Profil, kein HADS-Score-Code; der MII-Fragebogen ist ein Lizenzplatzhalter.
- **caregiverBurden:** Für CAREPAL, Zarit Burden Interview und Häusliche Pflegeskala gibt es weder einen veröffentlichten Fragebogen (MII-PRO-Katalog) noch LOINC- oder SNOMED-Codes.
- **caregiverBurdenScore:** Es fehlt ein Code für den Score. Nur die Struktur (Observation mit `focus` auf die Angehörige:n) ist standardisiert.
- **complexityLevel:** Die Komplexitätsstufe ist ein Konstrukt der S3-Leitlinie Palliativmedizin. Kein geprüfter Datensatz führt sie. OPS 8-982 und 8-98e bezeichnen eine Behandlung, nicht die Komplexität.
- **dyingPhaseDiagnosed:** Kein Profil oder Feld für die festgestellte Sterbephase. Der SNOMED-Code ist ein „observable entity“ und passt nur in eine generische Observation.
- **dyspneaIntensityNrs:** Für die NRS 0–10 fehlt schon ein Code. Der Kerndatensatz des eingestellten Registers führt Luftnot nur vierstufig.
- **illnessPhase:** Kein deutscher Datensatz und kein Konzept in SNOMED CT International für die Krankheitsphase. Ob eine australische oder britische SNOMED-Edition Phasen-Codes führt, wurde nicht geprüft.
- **painType:** Kein eigenes Profil oder Feld. Abbildbar nur über das allgemeine MII-Profil Diagnose, weil beide SNOMED-Codes Befunde sind. Mischschmerz hat keinen Code.
- **palliativeCareTier:** Kein Ziel für die Stufe PBP/APV/SPV. Routinedaten liefern nur Näherungen (OPS, Fachabteilungsschlüssel 3752, Z51.5).
- **spiritualNeedsAssessment:** Kein eigenes Profil oder Feld. Abbildbar nur über das allgemeine MII-Profil Prozedur, weil der SNOMED-Code des Elements eine Prozedur ist.
- **wishToDie:** Nur generisch als Observation oder, formal zulässig, als Condition nach MII KDS Diagnose abbildbar.

**Bestehendes generisches Mapping, kein spezifisches Ziel:**

- **opioidDailyOmme:** Kein spezifisches Ziel für die berechnete Äquivalenzdosis.

**Teilweise ohne Ziel:**

- **functionalStatus:** AKPS und ADL-Index nach Katz ohne Profil; AKPS auch ohne Code.
- **symptomAssessmentInstrument:** ESAS, IPOS und Distress-Thermometer ohne veröffentlichten Fragebogen; nur MIDOS2 ist abgedeckt.
- **qualityOfLifeScore:** QLQ-C15-PAL ohne Code im MII-Score-Katalog (steht schon im Element).

**Wo der Satz „kein Standard“ im Eintrag steht:** Bei 10 der 11 Elemente sagt ein empfohlener Eintrag ausdrücklich, dass ein eigenes Profil oder Feld fehlt (V06, V08, V11, V12, V13, V23, V29, V30, V36, V41). Bei `caregiverBurdenScore` steht in V09 nur, dass `Observation.code` offen bleibt. Wer E1 mit Option (a) streng umsetzt, ergänzt dort den Satz.

## 5 Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung | Betrifft |
| --- | --- | --- | --- | --- |
| E1 | Sollen Elemente ohne spezifisches Standard-Ziel einen generischen `fhir-r4-base`-Eintrag bekommen? | (a) ja, mit ausdrücklichem Satz „Kein Standard-Ziel“ in `notes`; (b) nur ein Vermerk in `value_set.notes` oder `issues`; (c) unverändert lassen | (a). So sieht eine Planerin „bewusst kein Standard“ statt „nicht geprüft“, und Entwickler:innen haben eine Zielressource. | V07, V08, V09, V11, V12, V13, V23, V26, V29, V30, V33, V36, V39, V41 |
| E2 | Wie werden Ziele geführt, für die das Schema keinen `standard`-Wert hat (KBV-Basisprofile, IPS)? | (a) vorerst `other`; (b) Enum erweitern, z. B. `kbv-basis`, `ips` (Schemaänderung) | (a) jetzt; das entspricht dem Bestand (`workIncapacityCertificate` führt ein KBV-Profil als `other`). (b) zusammen mit den Schemaänderungen aus Paket 5 und 6 entscheiden, mindestens `kbv-basis`. Ein Wert für das Register ist nicht nötig (E4). | V04, V24 |
| E3 | Sollen Näherungen aus Routinedaten (OPS 8-98e/8-98h/8-982, 1-774, Fachabteilungsschlüssel 3752) als Mapping-Einträge geführt werden? | (a) nein, nur als Satz in `notes` des generischen Eintrags; (b) ja, mit Kennzeichnung „NÄHERUNG“; (c) später in `data_flows` | (a). Ein eigener Eintrag wird leicht als Wert-Mapping gelesen. | V31 |
| E4 | Register-Einträge aufnehmen? | (a) jetzt, mit Vermerk „Register seit 2023 außer Betrieb“; (b) erst, wenn das neue Register der DGP einen Datensatz veröffentlicht hat; (c) nicht aufnehmen | (c), mit Wiedervorlage nach (b). Das Register nimmt seit 2023-09-30 keine Daten mehr an, und die Quelle ist ein Entwurf von 2019. Ob Dokumentationssysteme den Kerndatensatz weiter erfassen, gehört in die Erhebung der `data_flows` (Paket 6), nicht in `standard_mappings`. | V01, V05, V14, V21, V27 |
| E5 | `painIntensityNrs`: SNOMED 1284857008 zusätzlich zu LOINC 72514-3 „Pain severity - 0-10 verbal numeric rating [Score] - Reported“ als Coding aufnehmen? | (a) ja, nach `$lookup` am MII TermServ; (b) nein, nur im Mapping nennen | (a). Es ist der Code des einzigen gefundenen nationalen Profils. Voraussetzung für V24 ist er nicht: Der SNOMED-Slice des Profils ist `0..*`. | kein Mapping-Eintrag (Coding) |
| E6 | `symptomAssessmentInstrument`: MII-Katalogcode `midos-midos2` neben dem lokalen Platzhalter `MIDOS2` aufnehmen? | (a) ergänzen; (b) Platzhalter ersetzen; (c) nur im Mapping nennen | (a). Ersetzen erst, wenn die Rolle der Codings (Paket 5) geklärt ist. | kein Mapping-Eintrag (Coding) |
| E7 | Die drei unvollständigen `fhir-r4-base`-Einträge ersetzen und den veralteten offenen Punkt in `advanceCarePlanning` bereinigen? | (a) ja; (b) nur V34 und den offenen Punkt; (c) nein | (a). V34 beseitigt einen Widerspruch im Element. V03 und V40 sind Stilkorrekturen; katalogweit haben 28 von 38 `fhir-r4-base`-Einträgen keine URL. Wer das einheitlich halten will, wählt (b) und entscheidet die URL-Frage für den ganzen Katalog. | V03, V34, V40a, V40b; dazu der offene Punkt `advanceCarePlanning.yaml:152` |
| E8 | `wishToDie`: Diagnose-Mapping aufnehmen? | (a) nein, nur V41; (b) ja, mit Datenschutzvermerk | (a), bis das Zugriffskonzept steht. | V42 |
| E9 | `caregiverBurdenScore`: MII-Eintrag ohne Code aufnehmen? | (a) nein, nur V09; (b) ja | (a). | V10 |
| E10 | `functionalStatus`: Mappings jetzt aufnehmen oder erst nach der Entscheidung über die Aufteilung des Elements? | (a) jetzt, je Instrument gekennzeichnet; (b) erst nach der Aufteilung | (a). Die Ziele ändern sich durch die Aufteilung nicht; sie wandern nur mit. | V15, V16, V17, V18, V19, V20, V22 |
| E11 | Ballot-Profile (MII KDS Symptom 2027.0.0-ballot) als Mapping führen? | (a) nein, nur als Hinweis; (b) ja, wie bei `smokingStatus` mit Vermerk „nur Ballot“ | (a) für die Palliativ-Elemente; es gibt jeweils ein stabiles generisches Ziel. | kein Mapping-Eintrag |

**Einträge ohne eigene Entscheidungsfrage:** V02, V06, V25, V28, V32, V35, V37, V38. Sie sind zur Übernahme empfohlen und brauchen nur die Freigabe je Element.

**Zur Zuordnung E1:** Dem Wortlaut nach betrifft E1 die 11 Elemente ohne spezifisches Ziel. V26, V33 und V39 gehören zu Elementen mit spezifischem Ziel. Sie sind trotzdem E1 zugeordnet, weil alle generischen `fhir-r4-base`-Einträge erst nach dieser Entscheidung folgen sollen. V22 hängt an E10 und zusätzlich an E1.

**Folge von E3 = (a):** V31 entfällt. Der Satz zu OPS und Fachabteilungsschlüssel kann dann in die `notes` von V30 wandern. Ein fertiger Wortlaut dafür liegt nicht vor; er ist bei der Umsetzung mit der Maintainer:in abzustimmen. Die geprüften Fakten stehen in den `notes` von V31.

**Kleinster sinnvoller erster Schritt:** E7 sowie die Einträge mit spezifischem Ziel (V02, V15–V20, V24, V32, V37). Die generischen `fhir-r4-base`-Einträge folgen nach der Entscheidung E1.

## 6 Offene Risiken und nicht bestätigte Angaben

**Fachliche und rechtliche Risiken**

- **Keine Prüfung durch Menschen.** Alle Zuordnungen stammen von KI-Agenten. Vor produktivem Einsatz braucht es eine klinische und eine Interoperabilitäts-Prüfung.
- **Schutzbedürftige Angaben.** `wishToDie`, `spiritualNeedsAssessment` und die Angehörigen-Elemente betreffen besonders sensible Daten oder Daten Dritter. Ein Mapping macht sie leichter auswertbar. V42 ist deshalb nicht empfohlen; V41 nennt `meta.security`; die Einwilligungsvorgabe bei `spiritualNeedsAssessment` ist im Mapping nicht abbildbar. Das Zugriffskonzept ist offen.
- **`functionalStatus` hat keinen Wertebereich.** V15–V17 verlangen kodierte Werte. Ohne Entscheidung über Datentyp und Aufteilung des Elements bleiben diese Mappings Hinweise.
- **Modellierungsentscheidungen stecken in den Einträgen.** V28 führt den Schmerztyp als Diagnose, V35 das spirituelle Assessment als Prozedur, V41 den Todeswunsch als Observation mit Boolean-Wert. Jede dieser Lösungen ist möglich, keine ist normiert.
- **Reifegrad einzelner Ziele.** Das PHQ-9-Profil (V32) ist als `experimental` markiert. Der MIDOS2-Fragebogen (V37) hat den Status `draft`. MII PRO 2026.7.0 hängt noch an SDC 3.0.0. Die Annahme von oBDS 3.1.0 durch die Landeskrebsregister ist laut V15 erst ab 2027-04-01 geplant.
- **`other` als Sammelwert.** V04 und V24 nutzen `other`, weil das Schema keinen Wert für IPS und KBV-Basisprofile hat (E2). Auswertungen nach `standard` finden diese Ziele nicht gezielt.

**Nicht bestätigt oder nicht geprüft**

- **Register und Kerndatensatz:** Das Nationale Hospiz- und Palliativregister ist außer Betrieb. Die DGP schreibt (Stand Juli 2023): Betrieb bis auf Weiteres eingestellt, Verträge aufgelöst, Datenlieferung und Auslesen bis 2023-09-30, Entwicklung eines neuen Registers über voraussichtlich mindestens drei Jahre (https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister). Gelesen wurde der Datensatz „Entwurf V6 vom 01.09.2019“. Die PBA-Seite der DGP verlinkt weiter die Fassung „Version 18.7.2011“. Nicht bestätigt: welche Fassung Dokumentationssysteme heute erfassen und ob das neue Register schon einen Datensatz veröffentlicht hat.
- **HOPE:** Die Bögen wurden nicht geprüft. Die Adresse `hope-clara.de` lieferte am 2026-11-28 nur eine Weiterleitungsseite ohne Inhalt. Belegt ist nur die Aussage der DGP, der HOPE-Basisbogen enthalte den gesamten Kerndatensatz (bezogen auf die Fassung von 2011).
- **SAPV-Verordnung (Muster 63) als FHIR-Profil:** bei der Websuche nicht gefunden. Nicht bestätigt, dass es keines gibt.
- **Terminologie:** Die SNOMED- und LOINC-Prüfungen liefen am öffentlichen Server `tx.fhir.org`, nicht am MII TermServ. Für die Übernahme neuer Codes als Coding (z. B. 1284857008) gilt die übliche Prüfung am MII TermServ.
- **Codes außerhalb der Element-Codings:** Vier Einträge verlangen oder nennen als Code bzw. Methode einen Code, der kein Coding des Elements ist: SNOMED 1284857008 (V24), LOINC 89247-1 „ECOG Performance Status score“ (V19), LOINC 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“ (V32, als `method`) und SNOMED 273524006 (V06, als `method`; im Element nur in `value_set.notes` genannt).
- **LOINC-Suche nach Zarit, HADS, IPOS, oMME und Atemnot-NRS:** Die Textsuche am öffentlichen Server ist unscharf und lieferte nichts Verwertbares. Die Aussagen „kein Code“ stützen sich auf die `value_set.notes` der Elemente (MII TermServ, 2026-10-13/14), nicht auf eine neue Prüfung.
- **ICD-10-GM-Entsprechungen** (z. B. für `painType`) wurden nicht geprüft.
- **Zuordnung „ePA 3.1.3“** im bestehenden MHD-Eintrag wurde nicht geprüft.
- **KBV-Basisprofil Pain_Scale_Score:** im Paket mindestens seit 1.6.0 (Profillisten von 1.6.0 bis 1.10.0 gelesen; ältere Versionen nicht geprüft). Inhaltlich gelesen wurde nur 1.10.0.
- **openEHR, OMOP, CDISC** wurden nicht systematisch geprüft. Eine Stichprobe am GitHub-Spiegel des internationalen openEHR CKM (https://github.com/openEHR/CKM-mirror, Stand 2026-11-27) zeigt als „published“ u. a. `openEHR-EHR-OBSERVATION.ecog.v2`, `openEHR-EHR-OBSERVATION.karnofsky_performance_status_scale.v1`, `openEHR-EHR-OBSERVATION.esas_r.v1` und `openEHR-EHR-EVALUATION.advance_care_directive.v2`; `openEHR-EHR-OBSERVATION.phq_9.v0` ist „in_development“. Für HADS, IPOS, Zarit, AKPS und eine Schmerz- oder Atemnot-NRS wurde im Spiegel kein Archetyp gefunden (nicht bestätigt, dass es im CKM keinen gibt). Das ist kein Vorschlag. Es zeigt nur, dass sich für `functionalStatus`, `symptomAssessmentInstrument` (ESAS-r) und `advanceDirectiveDocument` eine openEHR-Prüfung lohnt.
- **OPS 2027:** Die Geltung ab 2027-01-01 steht nicht auf den gelesenen Kode-Seiten (dort nur „Stand: 16.10.2026“) und ist nicht bestätigt.
- **PIO Überleitungsbogen:** Geprüft wurde das Paket 1.0.0 (erstellt 2022-12-21). Ob und wo das PIO in der Versorgung schon genutzt wird, wurde nicht geprüft.

## 7 Hinweise zur Umsetzung

### 7.1 Arten der Änderung

- **Anhängen (40 Einträge):** neuer Eintrag am Ende von `standard_mappings`.
- **Ersetzen (3 Einträge):** V03 ersetzt den dritten Eintrag von `advanceDirectiveDocument` (`:58–60`). V34 ersetzt den zweiten Eintrag von `qualityOfLifeScore` (`:47–49`). V40a ersetzt den ersten Eintrag von `treatmentDecisionDocumentation` (`:30–32`).
- **Notiz ergänzen:** kommt nicht vor.
- **Neuer Block:** In 15 Elementen gibt es den Schlüssel `standard_mappings` noch nicht. Im Bestand steht er in allen 81 Elementen mit Mappings direkt nach `value_set`.

### 7.2 Reihenfolge der Einträge

Das Schema nennt als Konvention: nationale Ziele zuerst, dann internationale. Bei schlichtem Anhängen in der Reihenfolge der IDs stimmt die Reihenfolge für alle neu belegten Elemente, solange nur die empfohlenen Einträge übernommen werden. Zwei Elemente mit bestehenden Einträgen weichen ab:

| Element | Ergebnis bei schlichtem Anhängen und Ersetzen | Zielreihenfolge des Vorschlags |
| --- | --- | --- |
| advanceDirectiveDocument | `kbv-mio` DPE · `fhir-mii-kds` · `fhir-r4-base` (V03) · `kbv-mio` PIO (V02) · `other` IPS (V04) | `kbv-mio` DPE · `kbv-mio` PIO (V02) · `fhir-mii-kds` · `fhir-r4-base` (V03) · `other` IPS (V04) |
| treatmentDecisionDocumentation | `fhir-r4-base` DocumentReference (V40a) · `gematik-epa-fhir` · `fhir-mii-kds` · `fhir-r4-base` CarePlan (V40b) | `gematik-epa-fhir` · `fhir-mii-kds` · `fhir-r4-base` DocumentReference (V40a) · `fhir-r4-base` CarePlan (V40b) |

Das Umsortieren bestehender Einträge ist eine eigene formale Änderung und braucht ebenfalls die Freigabe.

Für die nicht empfohlenen Einträge gilt, falls sie doch übernommen werden: V10 vor V09, V31 vor V30, V42 vor V41. Ein Register-Eintrag (V01, V05, V14, V21, V27) gehört vor den `fhir-r4-base`-Eintrag des Elements.

### 7.3 Folgearbeiten außerhalb der Mapping-Liste

- **Offene Punkte der Elemente nachziehen:** `advanceCarePlanning.yaml:152` (veraltet, E7). `qualityOfLifeScore.yaml:199` (der Mapping-Teil ist mit V34 erledigt, die Datentyp-Frage bleibt). `phq9DepressionScore` (der offene Punkt nennt die Abbildung im MII-Modul PRO; mit V32 steht sie als Mapping im Element).
- **Codings (E5, E6):** eigene Änderungen an `value_set.codings`, mit Prüfung am MII TermServ.
- **Pflichten nach AGENTS.md:** Eintrag in `docs/audit-log.md` je Element. Glossar-Einträge für neue Begriffe; im Glossar fehlen heute u. a. PBA, PIO Überleitungsbogen, IPS und KBV-Basisprofile. Danach Validierung und Neuaufbau der generierten Sichten.

### 7.4 Formale Prüfung der Einträge

Die 43 Einträge wurden am 2026-11-28 mit einem Skript gegen den Arbeitsstand geprüft. Ergebnis: alle Prüfungen bestanden.

- Jede Zieldatei existiert, und ihr `name` passt zum Element.
- Die drei zu ersetzenden Einträge stehen an der genannten Stelle und sind die gemeinten (`standard` und `resource` verglichen; alle drei haben heute keine `profile_or_url`).
- Jeder Eintrag erfüllt die Definition der Listenelemente von `standard_mappings` im Schema (zulässiger `standard`-Wert, nur erlaubte Schlüssel).
- Kein Eintrag wiederholt einen Eintrag, der im Element bestehen bleibt, und keine zwei neuen Einträge eines Elements sind gleich.
- Die YAML-Blöcke in Abschnitt 3 sind wortgleich mit den geprüften Einträgen.

Nicht Teil dieser formalen Prüfung: ein erneuter Abruf der externen Quellen. Er lag bei Recherche und Gegenprüfung (Abschnitt 8).

## 8 Änderungen der Gegenprüfung

Ein zweiter KI-Agent hat am 2026-11-28 alle externen Angaben erneut an den Quellen gelesen und die Repo-Angaben gegen Commit `fda8c99` nachgerechnet. Nachgelesen wurden die Paketregister und GitHub-Tags der MII, die Profil-, ValueSet- und CodeSystem-Dateien der genannten Pakete, mCODE STU4, IPS 2.0.1, FHIR R4, das oBDS-XSD 3.1.0, die OPS-Seiten 2026 und 2027, beide DGP-PDFs und alle SNOMED- und LOINC-Codes an `tx.fhir.org`.

**Ergebnis:** Die Angaben zu Profilen, Versionen, Bindungen, Codes und zum Repo stimmen bis auf die folgenden Punkte. Falsch war vor allem eine Annahme: dass das Hospiz- und Palliativregister ein laufender Routine-Datensatz ist.

### 8.1 Korrigiert

| Nr. | Betrifft | Vorher | Jetzt | Beleg (Abruf 2026-11-28) |
| --- | --- | --- | --- | --- |
| 1 | V01, V05, V14, V21, V27; E4 | Register als möglicher Routine-Datensatz; Stand „nicht bestätigt“; Empfehlung „bei der DGP nachfragen“ | Das Register ist außer Betrieb (Betrieb im Juli 2023 eingestellt, Datenlieferung bis 2023-09-30, neues Register in Entwicklung). Die fünf Vorschläge sind zurückgestellt; Empfehlung E4 jetzt (c). | https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister |
| 2 | Einträge der betroffenen Elemente | Register-Einträge standen zwischen den Einträgen zur Übernahme; Satz „die Daten gehen anonymisiert an das Register“ | Getrennt ausgewiesen; der Satz ist gestrichen (das Register nimmt keine Daten mehr an). | wie Nr. 1 |
| 3 | `notes` von V11, V12, V23, V30, V36, V41 | Aufzählung „… und im Kerndatensatz des Nationalen Hospiz- und Palliativregisters (Entwurf V6, 2019)“ | Gestrichen. Die Aussage stimmt, aber dauerhafte Element-Notizen sollen kein eingestelltes Register als geprüften Standard nennen. | wie Nr. 1 |
| 4 | V04 | IPS-Abschnittscode „erklärt, warum 42348-3 „Advance Healthcare Directives“ nicht in `c80-doc-typecodes` steht“; „kein Dokumenttyp“ | Gestrichen. LOINC führt 42348-3 selbst als Dokument-Code. Warum der Code in `c80-doc-typecodes` fehlt, ist nicht geklärt. | https://tx.fhir.org/r4/CodeSystem/$lookup?system=http://loinc.org&code=42348-3 |
| 5 | V24, E5 | „Seit welcher Version … nicht geprüft“; SNOMED 1284857008 als „Voraussetzung für V24“ | Das Profil steht mindestens seit `kbv.basis` 1.6.0 im Paket. Der SNOMED-Slice ist `0..*`, also keine Voraussetzung. | https://simplifier.net/packages/kbv.basis/1.6.0/~files?category=Profile&text=Pain · https://simplifier.net/packages/kbv.basis/1.10.0/files/3943172 |
| 6 | symptomAssessmentInstrument (PBA) | PBA laut DGP: zwei verpflichtende Bestandteile | Drei: Kerndatensatz, Selbsterfassungsinstrument, Analyse der sozialen Situation. Die Übersicht nennt den Kerndatensatz in der Fassung „Version 18.7.2011“. | https://www.dgpalliativmedizin.de/images/DGP_Palliativmedizinisches_Basisassessment_2016_%C3%84nd_2022.pdf (S. 2–3) |
| 7 | `notes` von V39 | OPS 1-773 „(Kurzform)“ | Amtlicher Titel „Multidimensionales palliativmedizinisches Screening und Minimalassessment“; „Kurzform des Basisassessments“ steht nur im Hinweis des OPS. | https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-1-70...1-79.htm |
| 8 | OPS 2027 | „gültig ab 2027-01-01“ | Als nicht bestätigt markiert; auf den Kode-Seiten steht nur „Stand: 16.10.2026“. | wie Nr. 7 |
| 9 | `notes` von V12 | 399069006 „wird von 404684003 nicht subsumiert“ | Vollständig: von keinem der drei Wurzelkonzepte des ValueSets (404684003, 272379006, 243796009). | https://tx.fhir.org/r4/CodeSystem/$subsumes?system=http://snomed.info/sct&codeA=272379006&codeB=399069006 |
| 10 | E7 | Drei `fhir-r4-base`-Einträge „unvollständig“ | Einordnung ergänzt: kein Schemafehler, katalogweit 28 von 38 solchen Einträgen ohne URL. E7 hat jetzt die Option (b). | `elements/**/*.yaml`, Commit `fda8c99` |
| 11 | HOPE | „Website nicht erreichbar“ | Genauer: Die Adresse liefert nur eine Weiterleitungsseite ohne Inhalt. HOPE bleibt ungeprüft. | https://www.hope-clara.de/ |
| 12 | MII KDS Symptom | Profile „finding-observation“, „finding-condition“ | Ergänzt: Das sind die Endungen der Canonicals; die Profil-Ids sind `mii-pr-symptom-observation` und `mii-pr-symptom-condition`. Vor dem Ballot 2027 gab es schon einen Ballot 2024.0.0 (2023-11-17). | https://github.com/medizininformatik-initiative/kerndatensatzmodul-symptome/tree/v2027.0.0-ballot |
| 13 | `notes` von V41 | Befundcode mit Boolean-Wert „gängig“ bzw. „verbreitet“ | „möglich“; für die Verbreitung gibt es keinen Beleg. | — |
| 14 | Übersicht zu advanceDirectiveDocument | „KBV PKA/PIO Consent … (bestehen)“ | Das PIO-Mapping besteht noch nicht; es ist der Vorschlag V02. | `elements/palliative/advanceDirectiveDocument.yaml:31–60` |

### 8.2 Ergänzt

- **Zählung:** 34 Vorschläge empfohlen, 3 bedingt, 5 zurückgestellt.
- **`other` für KBV-Profile** hat im Katalog einen Vorläufer: `elements/primary-care/workIncapacityCertificate.yaml:24–25` (E2).
- **Kein MII-Modul Palliativversorgung** (Liste der MII-Repositorien).
- **openEHR:** Stichprobe am GitHub-Spiegel des CKM (Abschnitt 6). Kein Vorschlag, nur ein Hinweis auf Prüfbedarf.
- **Erster Schritt** für die Umsetzung (Abschnitt 5).

### 8.3 Entfernt oder zurückgestellt

Kein Vorschlag wurde ganz gestrichen. Die fünf Register-Vorschläge (V01, V05, V14, V21, V27) sind zurückgestellt und als nicht empfohlen geführt.

### 8.4 Unverändert, weil bestätigt

Alle Aussagen zu MII PRO 2026.7.0 (PHQ-9-Profil, Score-Instanz, 47 Score-Codes, 26 Fragebogen-Codes, HADS-Platzhalter, MIDOS2-Fragebogen, Abhängigkeit von SDC 3.0.0), MII Onkologie 2026.0.3 (ECOG, Karnofsky), den MII-Basismodulen 2026.0.1, oBDS 3.1.0, KBV-Basisprofilen 1.10.0 (44 Profile), PIO Überleitungsbogen 1.0.0 (91 Profile), Patientenkurzakte 1.0.0, ePA MHD 1.1.3, MII Dokument 2026.0.1, ISiK 6.0.0 (178 StructureDefinitions), mCODE STU4, IPS 2.0.1, FHIR R4, OPS 2026/2027 (Kodes und Titel), zum Fachabteilungsschlüssel 3752, zu den SNOMED-Konzepten und Subsumtionen und zum Inhalt des Register-Kerndatensatzes (Items 1.8, 1.11, 1.12, 1.15, 1.23, 1.28, 1.30). Ebenso die Repo-Angaben: 5 von 20 Elementen mit zusammen 10 Einträgen, 18 `standard`-Werte im Schema, keine MII-Mappings ohne Version im Palliativ-Ordner, die beiden Widersprüche in `qualityOfLifeScore` und `advanceCarePlanning`.

### 8.5 Weiter nicht bestätigt

- Ob es ein FHIR-Profil für die SAPV-Verordnung (Muster 63) gibt.
- Die Zuordnung „ePA 3.1.3“ im bestehenden MHD-Eintrag.
- Ob LOINC inzwischen Codes für Zarit, HADS, IPOS, oMME oder die Atemnot-NRS hat.
- Welche Fassung des DGP-Kerndatensatzes Dokumentationssysteme heute erfassen und was das neue Register vorsehen wird.
- Die Geltung des OPS 2027 ab 2027-01-01.

## 9 Quellen

Alle abgerufen am 2026-11-28.

**MII Kerndatensatz**

- Paketregister PRO: https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.pros
- PRO 2026.7.0, Profile und Kataloge: https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/tree/v2026.7.0 (darin `input/fsh/profiles/mii-pr-pro-score-instance.fsh`, `input/fsh/definitions/phq-9/`, `fsh-generated/resources/Questionnaire-mii-qst-pro-hads.json`, `fsh-generated/resources/Questionnaire-mii-qst-pro-midos-midos2.json`, `fsh-generated/resources/CodeSystem-mii-cs-pro-score-catalogue.json`, `fsh-generated/resources/CodeSystem-mii-cs-pro-questionnaire-catalogue.json`, `sushi-config.yaml`)
- PRO Releases (2026.7.0 vom 2026-09-02, 2027.0.0-ballot.2 vom 2026-11-16): https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/releases
- Paketregister Onkologie: https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie
- Onkologie 2026.0.3: https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3
- Paketregister Basismodule: https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base
- Basismodule 2026.0.1 (Prozedur, Diagnose, Fall, ValueSets): https://github.com/medizininformatik-initiative/kerndatensatz-basis/tree/v2026.0.1
- Symptom 2027.0.0-ballot: https://github.com/medizininformatik-initiative/kerndatensatzmodul-symptome/tree/v2027.0.0-ballot
- Liste der MII-Repositorien (kein Modul Palliativversorgung): https://github.com/orgs/medizininformatik-initiative/repositories
- Dokument 2026.0.1: https://simplifier.net/packages/de.medizininformatikinitiative.kerndatensatz.dokument/2026.0.1/files/3347649

**oBDS**

- XML-Schema 3.1.0: https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd (Feld 12.1: Zeilen 2074–2122, 4246, 6006)
- Versionsübersicht: https://basisdatensatz.de/xml-schnittstelle
- Feld 12.1: https://basisdatensatz.de/feld/189/allgemeiner-leistungszustand

**gematik**

- ISiK 6.0.0: https://github.com/gematik/spec-ISiK-Basismodul/tree/v.6.0.0/Resources/fsh-generated/resources · https://packages.simplifier.net/de.gematik.isik
- ePA MHD 1.1.3: https://simplifier.net/packages/de.gematik.epa.mhd/1.1.3/files/3681586

**KBV**

- KBV-Basisprofile 1.10.0: https://simplifier.net/packages/kbv.basis/1.10.0
- Profilliste einer älteren Version (1.6.0): https://simplifier.net/packages/kbv.basis/1.6.0/~files?category=Profile&text=Pain
- Pain_Scale_Score: https://simplifier.net/packages/kbv.basis/1.10.0/files/3943172 · zugehöriges ValueSet: https://simplifier.net/packages/kbv.basis/1.10.0/files/3943212
- Treatment_Goal: https://simplifier.net/packages/kbv.basis/1.10.0/files/3943184
- PIO Überleitungsbogen 1.0.0: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0
- PIO Observation_Pain: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805232
- PIO Observation_Assessment_Free: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805193
- PIO Consent_Statement: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805178
- PIO Total_Barthel_Index: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805248
- PIO ValueSets: https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805359 · https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805318 · https://simplifier.net/packages/kbv.mio.ueberleitungsbogen/1.0.0/files/805342
- MIO Patientenkurzakte 1.0.0: https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/files/611133 · https://simplifier.net/packages/kbv.mio.patientenkurzakte/1.0.0/files/611098
- Fachabteilungsschlüssel (`de.basisprofil.r4` 1.6.0): https://simplifier.net/packages/de.basisprofil.r4/1.6.0/files/3644138

**HL7**

- mCODE Versionsliste: http://hl7.org/fhir/us/mcode/package-list.json · Artefakte: http://hl7.org/fhir/us/mcode/STU4/artifacts.html
- mCODE ECOG: http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html · Karnofsky: http://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-karnofsky-performance-status.html
- IPS: http://hl7.org/fhir/uv/ips/package-list.json · http://hl7.org/fhir/uv/ips/StructureDefinition-Composition-uv-ips.json
- SDC: http://hl7.org/fhir/uv/sdc/package-list.json
- FHIR R4: https://hl7.org/fhir/R4/observation.profile.json · https://hl7.org/fhir/R4/observation-definitions.html · https://hl7.org/fhir/R4/questionnaireresponse.profile.json · https://hl7.org/fhir/R4/documentreference.html · https://hl7.org/fhir/R4/careplan.html · https://hl7.org/fhir/R4/condition.html · https://hl7.org/fhir/R4/procedure.html · https://hl7.org/fhir/R4/extension-workflow-supportinginfo.html
- Terminologieserver (SNOMED CT International 20260701, LOINC 2.83; `$lookup`, `$subsumes`, `$expand`): https://tx.fhir.org/r4
- openEHR CKM, GitHub-Spiegel (nur Stichprobe der Gegenprüfung): https://github.com/openEHR/CKM-mirror

**OPS und Palliativregister**

- OPS 2027, 1-773/1-774: https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-1-70...1-79.htm
- OPS 2027, 8-982/8-98e/8-98h: https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm
- OPS 2026 (Gegenprobe): https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2026/block-1-70...1-79.htm · https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2026/block-8-97...8-98.htm
- Nationales Hospiz- und Palliativregister, Informationsbroschüre vom 2019-10-01 mit Anlage 1 „Datensatz und Glossar“: https://www.dgpalliativmedizin.de/images/19_10_01_Informationsbrosch%C3%BCre_NHPREGISTER_V7.pdf
- DGP, Projektseite zum Register (Betrieb im Juli 2023 bis auf Weiteres eingestellt): https://www.dgpalliativmedizin.de/projekte/hospiz-und-palliativregister
- DGP, Kerndatensatz „Version 18.7.2011“ (von der PBA-Seite verlinkt): https://www.dgpalliativmedizin.de/service/dgp-dokumentationshilfen/3-pba-dokumentationshilfen?download=33:kerndatensatz
- DGP, Palliativmedizinisches Basisassessment, Stand 01/2016, Änderung 08/2022: https://www.dgpalliativmedizin.de/images/DGP_Palliativmedizinisches_Basisassessment_2016_%C3%84nd_2022.pdf
- DGP, PBA-Dokumentationshilfen: https://www.dgpalliativmedizin.de/service/dgp-dokumentationshilfen/3-pba-dokumentationshilfen

**Repo (Commit `fda8c99`)**

- `schemas/data-element.schema.json:138–185`
- `elements/palliative/*.yaml` (Zeilenangaben im Text)
- `elements/surveillance/recistResponse.yaml:39–87`, `elements/follow-up/smokingStatus.yaml:58–77`, `elements/follow-up/ecogPerformanceStatus.yaml:23–43` (Stil des Bestands)
- `elements/primary-care/workIncapacityCertificate.yaml:24–25` (KBV-Profil als `standard: other`)
