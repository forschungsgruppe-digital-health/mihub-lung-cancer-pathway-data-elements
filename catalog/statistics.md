# Kennzahlen des Katalogs

> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml`. Nicht von Hand ändern. Zahlen in README, Release-Notes und Publikationen bitte von hier übernehmen.

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Alle 320 Datenelemente haben den Status `AuthorDraft`: Sie sind klinisch noch nicht geprüft und können Fehler enthalten. Definitionen, Codes, Zuordnungen und Quellenangaben sind mit Unterstützung von KI-Sprachmodellen (Anthropic Claude) entstanden; Umfang, Modelle und Prüfung stehen in `AI_USAGE.md`. Nicht für die Versorgung von Patient:innen und nicht für klinische Entscheidungen verwenden (`DISCLAIMER.md`).

> **Drittinhalte:** Codes und Anzeigetexte fremder Terminologien (SNOMED CT, LOINC, ICD-10-GM, OPS, ICD-O-3, ICF, ATC, KDL, UCUM, RadLex, NCI Thesaurus, DICOM, RadElement, openEHR, HL7 Terminology, EBM) stehen nicht unter CC BY 4.0, sondern unter den Bedingungen ihrer Rechteinhaber; Hinweise und Pflichtvermerke in `NOTICE.md`.

> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog weder geprüft noch empfohlen.

## Überblick

| Kennzahl | Wert |
| --- | --- |
| Datenelemente | 320 |
| Codings | 1484 |
| Standard-Mappings | 852 |
| verschiedene Mapping-Ziele mit Profil/URL (Standard + Profil/URL) | 227 |
| Mappings ohne Profil/URL (nur Ressource angegeben) | 21 |
| Elemente mit mindestens einem Standard-Mapping | 320 |
| davon nur mit generischem FHIR-R4-Ziel (alle Einträge `fhir-r4-base`) | 55 |
| Elemente ohne Standard-Mapping | 0 |
| Quellenangaben | 1798 |
| offene Punkte (`issues`) | 1194 |
| Elemente mit offenen Punkten | 294 |

## Datenelemente je Phase

| Phase | Elemente | mit Mapping | davon nur generisch | ohne Mapping | Codings | Quellenangaben | offene Punkte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| screening | 51 | 51 | 2 | 0 | 194 | 274 | 251 |
| initialentry | 12 | 12 | 5 | 0 | 90 | 54 | 50 |
| diagnostics | 45 | 45 | 6 | 0 | 280 | 337 | 241 |
| treatment | 97 | 97 | 15 | 0 | 463 | 739 | 484 |
| followup | 34 | 34 | 6 | 0 | 150 | 123 | 56 |
| surveillance | 20 | 20 | 3 | 0 | 73 | 77 | 27 |
| palliative | 23 | 23 | 9 | 0 | 62 | 74 | 45 |
| primarycare | 38 | 38 | 9 | 0 | 172 | 120 | 40 |
| gesamt | 320 | 320 | 55 | 0 | 1484 | 1798 | 1194 |

„Nur generisch“ heißt: Alle Mapping-Einträge des Elements haben den Standard `fhir-r4-base`. Ob es ein spezifisches Profil oder Feld gibt, wurde am 2026-11-28 für Nachsorge, Surveillance und Palliativ geprüft (in den geprüften Standards keines gefunden; Berichte: `docs/audit-log.md` §17.6), für die Hausarzt-Phase, die Früherkennung und den konventionellen Einstieg nicht.

## Codings je Codesystem

| Codesystem | Codings | Elemente |
| --- | --- | --- |
| snomed-ct | 838 | 254 |
| loinc | 199 | 114 |
| local-no-standard-binding | 149 | 42 |
| kdl | 87 | 66 |
| ops | 78 | 25 |
| atc | 52 | 7 |
| icd-10-gm | 35 | 14 |
| ncit | 17 | 11 |
| icd-o-3 | 11 | 2 |
| dicom-dcm | 6 | 4 |
| radlex | 5 | 3 |
| icf | 4 | 3 |
| http://hl7.org/fhir/episode-of-care-status | 3 | 1 |

## Mappings je Standard

| Standard | Mappings | Elemente |
| --- | --- | --- |
| fhir-mii-kds | 364 | 244 |
| fhir-r4-base | 176 | 164 |
| other | 93 | 40 |
| obds | 91 | 85 |
| openehr-archetype | 32 | 30 |
| fhir-isik | 31 | 28 |
| mcode | 19 | 18 |
| dicom-sr | 13 | 12 |
| kbv-mio | 10 | 9 |
| gematik-epa-fhir | 9 | 9 |
| ihe-xds | 7 | 7 |
| fhir-genomics | 3 | 2 |
| hl7-cda | 2 | 2 |
| omop-cdm | 2 | 2 |

### Elemente mit Mapping je Standard und Phase

| Standard | screening | initialentry | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fhir-mii-kds | 42 | 7 | 37 | 80 | 26 | 17 | 13 | 22 | 244 |
| fhir-r4-base | 27 | 12 | 20 | 42 | 18 | 8 | 20 | 17 | 164 |
| other | 36 | 0 | 0 | 0 | 0 | 0 | 3 | 1 | 40 |
| obds | 0 | 1 | 16 | 37 | 10 | 9 | 3 | 9 | 85 |
| openehr-archetype | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 |
| fhir-isik | 25 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 28 |
| mcode | 5 | 1 | 1 | 2 | 2 | 3 | 1 | 3 | 18 |
| dicom-sr | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| kbv-mio | 0 | 0 | 0 | 1 | 1 | 0 | 2 | 5 | 9 |
| gematik-epa-fhir | 5 | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 9 |
| ihe-xds | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 7 |
| fhir-genomics | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| hl7-cda | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| omop-cdm | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |

## Quellenangaben je Quelle

| Quelle | Quellenangaben | Elemente |
| --- | --- | --- |
| S3-LL Lungenkarzinom | 683 | 236 |
| S3-LL Supportive Therapie | 100 | 31 |
| Onkopedia NSCLC | 90 | 83 |
| DKG-Erhebungsbogen Lunge | 82 | 63 |
| S3-LL Palliativmedizin | 76 | 39 |
| Onkopedia SCLC | 65 | 61 |
| G-BA KFE-RL | 58 | 42 |
| Expert:innen-Erhebung MiHUB | 55 | 50 |
| oBDS 2021 | 52 | 49 |
| SächsKRegG | 49 | 44 |
| LuKrFrühErkV | 41 | 27 |
| DKG-Datenblatt Lunge | 39 | 37 |
| OCP Lung (AU) | 34 | 34 |
| oBDS-XML-Schema 3.1.0 | 33 | 33 |
| G-BA Tragende Gründe LDCT | 31 | 30 |
| DKG-Erhebungsbogen Radioonkologie | 24 | 18 |
| StrlSchG | 24 | 19 |
| BKRG | 21 | 21 |
| S3-LL Psychoonkologie | 21 | 9 |
| DKG-FAQ Lunge | 18 | 18 |
| DKG-Erhebungsbogen Pathologie | 17 | 14 |
| BGB | 16 | 8 |
| GenDV | 16 | 8 |
| Klein et al. 2026 | 15 | 15 |
| G-BA ASV-RL | 12 | 12 |
| QS-Vereinbarung Strahlendiagnostik | 12 | 12 |
| EBM-Beschluss LDCT | 11 | 11 |
| DRG/DGP/DGT-Positionspapier LDCT | 9 | 9 |
| KBV PraxisInfoSpezial LDCT | 9 | 9 |
| StrlSchV | 8 | 7 |
| DKG-Erhebungsbogen ambulante Onkologie | 7 | 7 |
| GenDG | 7 | 1 |
| SGB V | 7 | 5 |
| ACR Lung-RADS v2022 | 5 | 5 |
| S3-LL Tabakentwöhnung | 5 | 4 |
| AG LONKO / Survivorship | 4 | 4 |
| BMV-Ä | 3 | 3 |
| G-BA Mm-R | 3 | 3 |
| G-BA Tragende Gründe Versicherteninformation LDCT | 3 | 3 |
| KVBB Musterbericht LDCT | 3 | 3 |
| MiHUB BPMN Gesamtpfad | 3 | 3 |
| MiHUB BPMN Initialer Einstieg | 3 | 3 |
| NHS England Lung Cancer Screening | 3 | 3 |
| O’Dowd et al. 2023 | 3 | 3 |
| UVAV | 3 | 1 |
| BKV | 2 | 2 |
| SGB VII | 2 | 1 |
| BfS-Bewertung LDCT | 1 | 1 |
| Blum et al. 2026 | 1 | 1 |
| BÄK Fortbildung LDCT | 1 | 1 |
| EORTC QLQ-C30 Scoring Manual | 1 | 1 |
| ESTI-Empfehlungen 2026 | 1 | 1 |
| EU-Ratsempfehlung Krebsfrüherkennung | 1 | 1 |
| KVBW Berichtsvorlage LDCT | 1 | 1 |
| MiHUB BPMN Behandlungsplanung | 1 | 1 |
| MiHUB BPMN Früherkennung | 1 | 1 |
| Onkopedia Impfungen | 1 | 1 |
| STIKO 2026 | 1 | 1 |

Die Sammelquelle `andere` ist hier nach dem Kurztitel aus `version` aufgeteilt.

### Elemente mit Beleg je Quelle und Phase

| Quelle | screening | initialentry | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S3-LL Lungenkarzinom | 26 | 12 | 42 | 78 | 33 | 18 | 13 | 14 | 236 |
| S3-LL Supportive Therapie | 0 | 0 | 1 | 24 | 1 | 4 | 0 | 1 | 31 |
| Onkopedia NSCLC | 0 | 6 | 14 | 30 | 17 | 13 | 0 | 3 | 83 |
| DKG-Erhebungsbogen Lunge | 1 | 0 | 14 | 42 | 3 | 0 | 1 | 2 | 63 |
| S3-LL Palliativmedizin | 0 | 0 | 0 | 7 | 2 | 2 | 23 | 5 | 39 |
| Onkopedia SCLC | 0 | 3 | 11 | 21 | 17 | 7 | 0 | 2 | 61 |
| G-BA KFE-RL | 40 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 42 |
| Expert:innen-Erhebung MiHUB | 0 | 0 | 0 | 0 | 9 | 1 | 2 | 38 | 50 |
| oBDS 2021 | 0 | 0 | 13 | 34 | 0 | 0 | 2 | 0 | 49 |
| SächsKRegG | 0 | 0 | 13 | 29 | 0 | 0 | 2 | 0 | 44 |
| LuKrFrühErkV | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 27 |
| DKG-Datenblatt Lunge | 0 | 0 | 8 | 27 | 0 | 0 | 2 | 0 | 37 |
| OCP Lung (AU) | 0 | 0 | 0 | 0 | 4 | 7 | 1 | 22 | 34 |
| oBDS-XML-Schema 3.1.0 | 0 | 0 | 10 | 21 | 0 | 0 | 2 | 0 | 33 |
| G-BA Tragende Gründe LDCT | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 30 |
| DKG-Erhebungsbogen Radioonkologie | 0 | 0 | 1 | 17 | 0 | 0 | 0 | 0 | 18 |
| StrlSchG | 5 | 0 | 6 | 8 | 0 | 0 | 0 | 0 | 19 |
| BKRG | 0 | 0 | 6 | 14 | 0 | 0 | 1 | 0 | 21 |
| S3-LL Psychoonkologie | 0 | 0 | 1 | 6 | 1 | 0 | 0 | 1 | 9 |
| DKG-FAQ Lunge | 0 | 0 | 4 | 14 | 0 | 0 | 0 | 0 | 18 |
| DKG-Erhebungsbogen Pathologie | 0 | 0 | 3 | 11 | 0 | 0 | 0 | 0 | 14 |
| BGB | 1 | 0 | 3 | 4 | 0 | 0 | 0 | 0 | 8 |
| GenDV | 0 | 0 | 4 | 4 | 0 | 0 | 0 | 0 | 8 |
| Klein et al. 2026 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 14 | 15 |
| G-BA ASV-RL | 0 | 0 | 3 | 8 | 0 | 0 | 0 | 1 | 12 |
| QS-Vereinbarung Strahlendiagnostik | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 12 |
| EBM-Beschluss LDCT | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 |
| DRG/DGP/DGT-Positionspapier LDCT | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| KBV PraxisInfoSpezial LDCT | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9 |
| StrlSchV | 3 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 7 |
| DKG-Erhebungsbogen ambulante Onkologie | 0 | 0 | 0 | 6 | 0 | 0 | 0 | 1 | 7 |
| GenDG | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| SGB V | 0 | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 5 |
| ACR Lung-RADS v2022 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| S3-LL Tabakentwöhnung | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 4 |
| AG LONKO / Survivorship | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 3 | 4 |
| BMV-Ä | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| G-BA Mm-R | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 |
| G-BA Tragende Gründe Versicherteninformation LDCT | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| KVBB Musterbericht LDCT | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| MiHUB BPMN Gesamtpfad | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 3 |
| MiHUB BPMN Initialer Einstieg | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| NHS England Lung Cancer Screening | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| O’Dowd et al. 2023 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| UVAV | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| BKV | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| SGB VII | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| BfS-Bewertung LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Blum et al. 2026 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| BÄK Fortbildung LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| EORTC QLQ-C30 Scoring Manual | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| ESTI-Empfehlungen 2026 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| EU-Ratsempfehlung Krebsfrüherkennung | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| KVBW Berichtsvorlage LDCT | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiHUB BPMN Behandlungsplanung | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| MiHUB BPMN Früherkennung | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Onkopedia Impfungen | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| STIKO 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

## Empfehlungsgrade

| Empfehlungsgrad | Quellenangaben | Elemente |
| --- | --- | --- |
| ohne | 1225 | 302 |
| EK | 324 | 203 |
| A | 119 | 75 |
| B | 92 | 54 |
| 0 | 24 | 23 |
| Statement | 14 | 12 |

## Evidenzlevel

| Evidenzlevel (Notation der jeweiligen Quelle) | Quellenangaben | Elemente |
| --- | --- | --- |
| ohne | 1549 | 318 |
| 2 (oxford-2011) | 95 | 63 |
| 3 (oxford-2011) | 49 | 35 |
| 1 (oxford-2011) | 41 | 27 |
| 4 (oxford-2011) | 16 | 13 |
| 5 (oxford-2011) | 9 | 6 |
| ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ (grade) | 8 | 5 |
| 1a (oxford-2009) | 6 | 5 |
| 4 (sign) | 4 | 3 |
| ⊕⊕⊕⊕ (grade) | 4 | 4 |
| 1+ (sign) | 3 | 3 |
| 1b (oxford-2009) | 3 | 3 |
| ⊕⊕⊕⊝ (grade) | 3 | 2 |
| 1- (sign) | 2 | 1 |
| 3 (sign) | 2 | 2 |
| 1a (oxford-2011) | 1 | 1 |
| I–IIu (agiho-escmid) | 1 | 1 |
| ⊕⊕⊕⊝ bis ⊕⊕⊝⊝ (grade) | 1 | 1 |
| ⊕⊝⊝⊝ (grade) | 1 | 1 |

Die Evidenzlevel stammen aus verschiedenen Skalen (u. a. Oxford 2009/2011, SIGN, GRADE); siehe `GLOSSARY.md` und die Quelle je Zeile in `catalog/references.csv`.

## Kategorien

| Kategorie | Elemente |
| --- | --- |
| befund | 58 |
| prozedur | 39 |
| assessment | 38 |
| versorgungsplanung | 31 |
| bildgebung | 17 |
| diagnose | 16 |
| kontakt-visite | 16 |
| messwert | 15 |
| administrativ | 13 |
| dokument | 13 |
| medikation | 13 |
| mitbetreuung | 12 |
| versorgungskontext | 12 |
| sozialanamnese | 11 |
| laborbefund | 7 |
| stammdaten | 5 |
| prom | 4 |

## Datentypen

| Datentyp | Elemente |
| --- | --- |
| CodeableConcept | 139 |
| dateTime | 52 |
| code | 33 |
| Reference | 25 |
| Quantity | 18 |
| integer | 17 |
| boolean | 15 |
| string | 8 |
| Period | 5 |
| decimal | 5 |
| date | 3 |

## Herkunft der Elemente

| provenance.origin.type | Elemente |
| --- | --- |
| quellenrecherche | 208 |
| erstbefuellung-leitlinien | 51 |
| expert-erhebung | 50 |
| leitlinien-abgleich | 11 |

## Publikationsstatus

| publication_status | Elemente |
| --- | --- |
| AuthorDraft | 320 |
