# Kennzahlen des Katalogs

> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml`. Nicht von Hand ändern. Zahlen in README, Release-Notes und Publikationen bitte von hier übernehmen.

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Alle 175 Datenelemente haben den Status `AuthorDraft`: Sie sind klinisch noch nicht geprüft und können Fehler enthalten. Definitionen, Codes, Zuordnungen und Quellenangaben sind mit Unterstützung von KI-Sprachmodellen (Anthropic Claude) entstanden; Umfang, Modelle und Prüfung stehen in `AI_USAGE.md`. Nicht für die Versorgung von Patient:innen und nicht für klinische Entscheidungen verwenden (`DISCLAIMER.md`).

> **Drittinhalte:** Codes und Anzeigetexte fremder Terminologien (SNOMED CT, LOINC, ICD-10-GM, OPS, ICD-O-3, ICF, ATC, KDL, UCUM, RadLex, NCI Thesaurus, DICOM, RadElement, openEHR, HL7 Terminology, EBM) stehen nicht unter CC BY 4.0, sondern unter den Bedingungen ihrer Rechteinhaber; Hinweise und Pflichtvermerke in `NOTICE.md`.

> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog weder geprüft noch empfohlen.

## Überblick

| Kennzahl | Wert |
| --- | --- |
| Datenelemente | 175 |
| Codings | 724 |
| Standard-Mappings | 544 |
| verschiedene Mapping-Ziele mit Profil/URL (Standard + Profil/URL) | 188 |
| Mappings ohne Profil/URL (nur Ressource angegeben) | 21 |
| Elemente mit mindestens einem Standard-Mapping | 175 |
| davon nur mit generischem FHIR-R4-Ziel (alle Einträge `fhir-r4-base`) | 35 |
| Elemente ohne Standard-Mapping | 0 |
| Quellenangaben | 690 |
| offene Punkte (`issues`) | 460 |
| Elemente mit offenen Punkten | 154 |

## Datenelemente je Phase

| Phase | Elemente | mit Mapping | davon nur generisch | ohne Mapping | Codings | Quellenangaben | offene Punkte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| screening | 51 | 51 | 2 | 0 | 194 | 273 | 252 |
| initialentry | 12 | 12 | 5 | 0 | 90 | 54 | 49 |
| diagnostics | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| treatment | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| followup | 34 | 34 | 6 | 0 | 149 | 121 | 59 |
| surveillance | 20 | 20 | 3 | 0 | 71 | 78 | 26 |
| palliative | 20 | 20 | 9 | 0 | 52 | 50 | 31 |
| primarycare | 38 | 38 | 10 | 0 | 168 | 114 | 43 |
| gesamt | 175 | 175 | 35 | 0 | 724 | 690 | 460 |

„Nur generisch“ heißt: Alle Mapping-Einträge des Elements haben den Standard `fhir-r4-base`. Ob es ein spezifisches Profil oder Feld gibt, wurde am 2026-11-28 für Nachsorge, Surveillance und Palliativ geprüft (in den geprüften Standards keines gefunden; Berichte: `docs/audit-log.md` §17.6), für die Hausarzt-Phase, die Früherkennung und den konventionellen Einstieg nicht.

## Codings je Codesystem

| Codesystem | Codings | Elemente |
| --- | --- | --- |
| snomed-ct | 358 | 137 |
| local-no-standard-binding | 101 | 30 |
| loinc | 94 | 66 |
| kdl | 73 | 55 |
| ops | 30 | 12 |
| icd-10-gm | 28 | 11 |
| atc | 11 | 2 |
| icd-o-3 | 11 | 2 |
| radlex | 5 | 3 |
| dicom-dcm | 4 | 3 |
| icf | 4 | 3 |
| http://hl7.org/fhir/episode-of-care-status | 3 | 1 |
| ncit | 2 | 2 |

## Mappings je Standard

| Standard | Mappings | Elemente |
| --- | --- | --- |
| fhir-mii-kds | 190 | 125 |
| fhir-r4-base | 110 | 101 |
| other | 92 | 39 |
| openehr-archetype | 32 | 30 |
| fhir-isik | 30 | 27 |
| obds | 29 | 29 |
| mcode | 16 | 15 |
| dicom-sr | 13 | 12 |
| gematik-epa-fhir | 9 | 9 |
| kbv-mio | 9 | 8 |
| ihe-xds | 7 | 7 |
| fhir-genomics | 3 | 2 |
| hl7-cda | 2 | 2 |
| omop-cdm | 2 | 2 |

### Elemente mit Mapping je Standard und Phase

| Standard | screening | initialentry | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fhir-mii-kds | 42 | 7 | 0 | 0 | 26 | 17 | 11 | 22 | 125 |
| fhir-r4-base | 27 | 12 | 0 | 0 | 18 | 8 | 19 | 17 | 101 |
| other | 36 | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 39 |
| openehr-archetype | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 |
| fhir-isik | 25 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 27 |
| obds | 0 | 1 | 0 | 0 | 10 | 9 | 1 | 8 | 29 |
| mcode | 5 | 1 | 0 | 0 | 2 | 3 | 1 | 3 | 15 |
| dicom-sr | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| gematik-epa-fhir | 5 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 9 |
| kbv-mio | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 5 | 8 |
| ihe-xds | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 7 |
| fhir-genomics | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| hl7-cda | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| omop-cdm | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |

## Quellenangaben je Quelle

| Quelle | Quellenangaben | Elemente |
| --- | --- | --- |
| S3-LL Lungenkarzinom | 230 | 114 |
| G-BA KFE-RL | 58 | 42 |
| Expert:innen-Erhebung MiHUB | 55 | 50 |
| S3-LL Palliativmedizin | 48 | 29 |
| LuKrFrühErkV | 41 | 27 |
| Onkopedia NSCLC | 40 | 39 |
| OCP Lung (AU) | 34 | 34 |
| G-BA Tragende Gründe LDCT | 31 | 30 |
| Onkopedia SCLC | 29 | 29 |
| Klein et al. 2026 | 15 | 15 |
| QS-Vereinbarung Strahlendiagnostik | 12 | 12 |
| EBM-Beschluss LDCT | 11 | 11 |
| DRG/DGP/DGT-Positionspapier LDCT | 9 | 9 |
| KBV PraxisInfoSpezial LDCT | 9 | 9 |
| S3-LL Supportive Therapie | 9 | 6 |
| StrlSchG | 6 | 5 |
| ACR Lung-RADS v2022 | 5 | 5 |
| S3-LL Tabakentwöhnung | 5 | 4 |
| AG LONKO / Survivorship | 4 | 4 |
| DKG-Erhebungsbogen Lunge | 4 | 3 |
| BMV-Ä | 3 | 3 |
| G-BA Tragende Gründe Versicherteninformation LDCT | 3 | 3 |
| KVBB Musterbericht LDCT | 3 | 3 |
| MiHUB BPMN Initialer Einstieg | 3 | 3 |
| NHS England Lung Cancer Screening | 3 | 3 |
| O’Dowd et al. 2023 | 3 | 3 |
| StrlSchV | 3 | 3 |
| BGB | 1 | 1 |
| BKV | 1 | 1 |
| BfS-Bewertung LDCT | 1 | 1 |
| Blum et al. 2026 | 1 | 1 |
| BÄK Fortbildung LDCT | 1 | 1 |
| EORTC QLQ-C30 Scoring Manual | 1 | 1 |
| ESTI-Empfehlungen 2026 | 1 | 1 |
| EU-Ratsempfehlung Krebsfrüherkennung | 1 | 1 |
| KVBW Berichtsvorlage LDCT | 1 | 1 |
| MiHUB BPMN Früherkennung | 1 | 1 |
| MiHUB BPMN Gesamtpfad | 1 | 1 |
| Onkopedia Impfungen | 1 | 1 |
| S3-LL Psychoonkologie | 1 | 1 |
| STIKO 2026 | 1 | 1 |

Die Sammelquelle `andere` ist hier nach dem Kurztitel aus `version` aufgeteilt.

### Elemente mit Beleg je Quelle und Phase

| Quelle | screening | initialentry | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S3-LL Lungenkarzinom | 26 | 12 | 0 | 0 | 33 | 18 | 12 | 13 | 114 |
| G-BA KFE-RL | 40 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 42 |
| Expert:innen-Erhebung MiHUB | 0 | 0 | 0 | 0 | 9 | 1 | 2 | 38 | 50 |
| S3-LL Palliativmedizin | 0 | 0 | 0 | 0 | 2 | 2 | 20 | 5 | 29 |
| LuKrFrühErkV | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 27 |
| Onkopedia NSCLC | 0 | 6 | 0 | 0 | 17 | 13 | 0 | 3 | 39 |
| OCP Lung (AU) | 0 | 0 | 0 | 0 | 4 | 7 | 1 | 22 | 34 |
| G-BA Tragende Gründe LDCT | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 |
| Onkopedia SCLC | 0 | 3 | 0 | 0 | 17 | 7 | 0 | 2 | 29 |
| Klein et al. 2026 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 14 | 15 |
| QS-Vereinbarung Strahlendiagnostik | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| EBM-Beschluss LDCT | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 |
| DRG/DGP/DGT-Positionspapier LDCT | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| KBV PraxisInfoSpezial LDCT | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| S3-LL Supportive Therapie | 0 | 0 | 0 | 0 | 1 | 4 | 0 | 1 | 6 |
| StrlSchG | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| ACR Lung-RADS v2022 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| S3-LL Tabakentwöhnung | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 4 |
| AG LONKO / Survivorship | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 3 | 4 |
| DKG-Erhebungsbogen Lunge | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| BMV-Ä | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| G-BA Tragende Gründe Versicherteninformation LDCT | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| KVBB Musterbericht LDCT | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| MiHUB BPMN Initialer Einstieg | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| NHS England Lung Cancer Screening | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| O’Dowd et al. 2023 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| StrlSchV | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| BGB | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| BKV | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| BfS-Bewertung LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Blum et al. 2026 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| BÄK Fortbildung LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| EORTC QLQ-C30 Scoring Manual | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| ESTI-Empfehlungen 2026 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| EU-Ratsempfehlung Krebsfrüherkennung | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| KVBW Berichtsvorlage LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiHUB BPMN Früherkennung | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiHUB BPMN Gesamtpfad | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Onkopedia Impfungen | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| S3-LL Psychoonkologie | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| STIKO 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

## Empfehlungsgrade

| Empfehlungsgrad | Quellenangaben | Elemente |
| --- | --- | --- |
| ohne | 466 | 157 |
| EK | 132 | 96 |
| A | 42 | 25 |
| B | 36 | 20 |
| 0 | 10 | 10 |
| Statement | 4 | 4 |

## Evidenzlevel

| Evidenzlevel (Notation der jeweiligen Quelle) | Quellenangaben | Elemente |
| --- | --- | --- |
| ohne | 598 | 173 |
| 2 (oxford-2011) | 35 | 19 |
| 3 (oxford-2011) | 21 | 14 |
| 1 (oxford-2011) | 11 | 8 |
| 1a (oxford-2009) | 5 | 4 |
| 4 (sign) | 4 | 3 |
| 1+ (sign) | 3 | 3 |
| 1- (sign) | 2 | 1 |
| 3 (sign) | 2 | 2 |
| 4 (oxford-2011) | 2 | 2 |
| ⊕⊕⊕⊕ (grade) | 2 | 1 |
| ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ (grade) | 2 | 1 |
| 1b (oxford-2009) | 1 | 1 |
| 5 (oxford-2011) | 1 | 1 |
| I–IIu (agiho-escmid) | 1 | 1 |

Die Evidenzlevel stammen aus verschiedenen Skalen (u. a. Oxford 2009/2011, SIGN, GRADE); siehe `GLOSSARY.md` und die Quelle je Zeile in `catalog/references.csv`.

## Kategorien

| Kategorie | Elemente |
| --- | --- |
| befund | 24 |
| assessment | 22 |
| versorgungsplanung | 16 |
| prozedur | 14 |
| bildgebung | 13 |
| kontakt-visite | 11 |
| sozialanamnese | 11 |
| dokument | 9 |
| diagnose | 8 |
| versorgungskontext | 8 |
| administrativ | 7 |
| messwert | 7 |
| mitbetreuung | 7 |
| laborbefund | 5 |
| medikation | 5 |
| prom | 4 |
| stammdaten | 4 |

## Datentypen

| Datentyp | Elemente |
| --- | --- |
| CodeableConcept | 72 |
| dateTime | 24 |
| Reference | 21 |
| integer | 12 |
| code | 10 |
| Quantity | 9 |
| boolean | 9 |
| string | 8 |
| decimal | 5 |
| Period | 3 |
| date | 2 |

## Herkunft der Elemente

| provenance.origin.type | Elemente |
| --- | --- |
| quellenrecherche | 63 |
| erstbefuellung-leitlinien | 51 |
| expert-erhebung | 50 |
| leitlinien-abgleich | 11 |

## Publikationsstatus

| publication_status | Elemente |
| --- | --- |
| AuthorDraft | 175 |
