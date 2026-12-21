# Kennzahlen des Katalogs

> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml`. Nicht von Hand ändern. Zahlen in README, Release-Notes und Publikationen bitte von hier übernehmen.

> **Drittinhalte:** Codes und Anzeigetexte fremder Terminologien (SNOMED CT, LOINC, ICD-10-GM, OPS, ICD-O-3, ICF, ATC, KDL, UCUM) stehen nicht unter CC BY 4.0, sondern unter den Bedingungen ihrer Rechteinhaber; Hinweise und Pflichtvermerke in `NOTICE.md`.

> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog weder geprüft noch empfohlen.

## Überblick

| Kennzahl | Wert |
| --- | --- |
| Datenelemente | 112 |
| Codings | 434 |
| Standard-Mappings | 235 |
| verschiedene Mapping-Ziele mit Profil/URL (Standard + Profil/URL) | 78 |
| Mappings ohne Profil/URL (nur Ressource angegeben) | 17 |
| Elemente mit mindestens einem Standard-Mapping | 112 |
| davon nur mit generischem FHIR-R4-Ziel (alle Einträge `fhir-r4-base`) | 28 |
| Elemente ohne Standard-Mapping | 0 |
| Quellenangaben | 352 |
| offene Punkte (`issues`) | 135 |
| Elemente mit offenen Punkten | 86 |

## Datenelemente je Phase

| Phase | Elemente | mit Mapping | davon nur generisch | ohne Mapping | Codings | Quellenangaben | offene Punkte |
| --- | --- | --- | --- | --- | --- | --- | --- |
| screening | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| diagnostics | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| treatment | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| followup | 34 | 34 | 6 | 0 | 144 | 120 | 55 |
| surveillance | 20 | 20 | 3 | 0 | 69 | 71 | 18 |
| palliative | 20 | 20 | 9 | 0 | 52 | 50 | 29 |
| primarycare | 38 | 38 | 10 | 0 | 169 | 111 | 33 |
| gesamt | 112 | 112 | 28 | 0 | 434 | 352 | 135 |

„Nur generisch“ heißt: Alle Mapping-Einträge des Elements haben den Standard `fhir-r4-base`. Ob es ein spezifisches Profil oder Feld gibt, wurde am 2026-11-28 für Nachsorge, Surveillance und Palliativ geprüft (in den geprüften Standards keines gefunden; Berichte: `docs/audit-log.md` §17.6), für die Hausarzt-Phase nicht.

## Codings je Codesystem

| Codesystem | Codings | Elemente |
| --- | --- | --- |
| snomed-ct | 211 | 91 |
| loinc | 62 | 46 |
| kdl | 58 | 43 |
| local-no-standard-binding | 31 | 9 |
| icd-10-gm | 28 | 12 |
| ops | 18 | 9 |
| atc | 11 | 2 |
| icd-o-3 | 11 | 2 |
| icf | 4 | 3 |

## Mappings je Standard

| Standard | Mappings | Elemente |
| --- | --- | --- |
| fhir-mii-kds | 107 | 76 |
| fhir-r4-base | 63 | 62 |
| obds | 28 | 28 |
| mcode | 10 | 9 |
| kbv-mio | 9 | 8 |
| gematik-epa-fhir | 4 | 4 |
| fhir-genomics | 3 | 2 |
| other | 3 | 3 |
| fhir-isik | 2 | 2 |
| hl7-cda | 2 | 2 |
| ihe-xds | 2 | 2 |
| omop-cdm | 2 | 2 |

### Elemente mit Mapping je Standard und Phase

| Standard | screening | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fhir-mii-kds | 0 | 0 | 0 | 26 | 17 | 11 | 22 | 76 |
| fhir-r4-base | 0 | 0 | 0 | 18 | 8 | 19 | 17 | 62 |
| obds | 0 | 0 | 0 | 10 | 9 | 1 | 8 | 28 |
| mcode | 0 | 0 | 0 | 2 | 3 | 1 | 3 | 9 |
| kbv-mio | 0 | 0 | 0 | 1 | 0 | 2 | 5 | 8 |
| gematik-epa-fhir | 0 | 0 | 0 | 0 | 0 | 1 | 3 | 4 |
| fhir-genomics | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |
| other | 0 | 0 | 0 | 0 | 0 | 2 | 1 | 3 |
| fhir-isik | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 2 |
| hl7-cda | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| ihe-xds | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 2 |
| omop-cdm | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 2 |

## Quellenangaben je Quelle

| Quelle | Quellenangaben | Elemente |
| --- | --- | --- |
| S3-LL Lungenkarzinom | 116 | 76 |
| Expert:innen-Erhebung MiHUB | 56 | 50 |
| S3-LL Palliativmedizin | 48 | 29 |
| OCP Lung (AU) | 34 | 34 |
| Onkopedia NSCLC | 33 | 33 |
| Onkopedia SCLC | 25 | 25 |
| Klein A-A et al. 2026 | 15 | 15 |
| S3-LL Supportive Therapie bei onkologischen PatientInnen 2.1 | 9 | 6 |
| AG LONKO / Survivorship | 4 | 4 |
| DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten | 4 | 3 |
| S3-LL Tabakentwöhnung | 3 | 2 |
| EORTC QLQ-C30 Scoring Manual | 1 | 1 |
| G-BA Krebsfrüherkennungs-Richtlinie | 1 | 1 |
| Onkopedia-Leitlinie „Impfungen bei malignen Erkrankungen und Immunsuppression“ | 1 | 1 |
| S3-LL Psychoonkologie 2.1 | 1 | 1 |
| STIKO-Empfehlungen 2026 | 1 | 1 |

Die Sammelquelle `andere` ist hier nach dem Kurztitel aus `version` aufgeteilt.

### Elemente mit Beleg je Quelle und Phase

| Quelle | screening | diagnostics | treatment | followup | surveillance | palliative | primarycare | gesamt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S3-LL Lungenkarzinom | 0 | 0 | 0 | 33 | 18 | 12 | 13 | 76 |
| Expert:innen-Erhebung MiHUB | 0 | 0 | 0 | 9 | 1 | 2 | 38 | 50 |
| S3-LL Palliativmedizin | 0 | 0 | 0 | 2 | 2 | 20 | 5 | 29 |
| OCP Lung (AU) | 0 | 0 | 0 | 4 | 7 | 1 | 22 | 34 |
| Onkopedia NSCLC | 0 | 0 | 0 | 17 | 13 | 0 | 3 | 33 |
| Onkopedia SCLC | 0 | 0 | 0 | 17 | 6 | 0 | 2 | 25 |
| Klein A-A et al. 2026 | 0 | 0 | 0 | 1 | 0 | 0 | 14 | 15 |
| S3-LL Supportive Therapie bei onkologischen PatientInnen 2.1 | 0 | 0 | 0 | 1 | 4 | 0 | 1 | 6 |
| AG LONKO / Survivorship | 0 | 0 | 0 | 1 | 0 | 0 | 3 | 4 |
| DKG Erhebungsbogen Lungenkrebszentren und Mesotheliomeinheiten | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 |
| S3-LL Tabakentwöhnung | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 |
| EORTC QLQ-C30 Scoring Manual | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| G-BA Krebsfrüherkennungs-Richtlinie | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Onkopedia-Leitlinie „Impfungen bei malignen Erkrankungen und Immunsuppression“ | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| S3-LL Psychoonkologie 2.1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| STIKO-Empfehlungen 2026 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |

## Empfehlungsgrade

| Empfehlungsgrad | Quellenangaben | Elemente |
| --- | --- | --- |
| n/a | 210 | 94 |
| EK | 89 | 68 |
| A | 31 | 20 |
| B | 15 | 13 |
| 0 | 5 | 5 |
| Statement | 2 | 2 |

## Evidenzlevel

| Evidenzlevel (Notation der jeweiligen Quelle) | Quellenangaben | Elemente |
| --- | --- | --- |
| n/a | 297 | 110 |
| 3 | 15 | 12 |
| 2 | 10 | 8 |
| 1 | 8 | 6 |
| 4 | 6 | 5 |
| 1+ | 3 | 3 |
| 1a | 3 | 2 |
| 1- | 2 | 1 |
| ⊕⊕⊕⊕ | 2 | 1 |
| 1b | 1 | 1 |
| 2a | 1 | 1 |
| 2b | 1 | 1 |
| 5 | 1 | 1 |
| I–IIu (AGIHO/ESCMID-Skala, nicht AWMF) | 1 | 1 |
| ⊕⊕⊕⊕ bis ⊕⊕⊕⊝ | 1 | 1 |

Die Evidenzlevel stammen aus verschiedenen Skalen (u. a. Oxford 2009/2011, SIGN, GRADE); siehe `GLOSSARY.md` und die Quelle je Zeile in `catalog/references.csv`.

## Kategorien

| Kategorie | Elemente |
| --- | --- |
| assessment | 17 |
| befund | 13 |
| versorgungsplanung | 10 |
| bildgebung | 8 |
| prozedur | 8 |
| diagnose | 7 |
| kontakt-visite | 7 |
| dokument | 5 |
| laborbefund | 5 |
| medikation | 5 |
| mitbetreuung | 5 |
| versorgungskontext | 5 |
| administrativ | 4 |
| messwert | 4 |
| stammdaten | 4 |
| prom | 3 |
| sozialanamnese | 2 |

## Datentypen

| Datentyp | Elemente |
| --- | --- |
| CodeableConcept | 41 |
| dateTime | 17 |
| integer | 11 |
| Reference | 10 |
| code | 10 |
| boolean | 9 |
| decimal | 5 |
| text | 4 |
| string | 2 |
| Period | 1 |
| Quantity | 1 |
| date | 1 |

## Herkunft der Elemente

| provenance.origin.type | Elemente |
| --- | --- |
| erstbefuellung-leitlinien | 51 |
| expert-erhebung | 50 |
| leitlinien-abgleich | 11 |

## Publikationsstatus

| publication_status | Elemente |
| --- | --- |
| AuthorDraft | 112 |
