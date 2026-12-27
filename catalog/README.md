# catalog/ — erzeugte Sichten des Datenelement-Katalogs

> **Auto-generiert** durch `scripts/build-catalog.py` aus `elements/<phase>/*.yaml` (320 Datenelemente). Nicht von Hand ändern.

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Alle 320 Datenelemente haben den Status `AuthorDraft`: Sie sind klinisch noch nicht geprüft und können Fehler enthalten. Definitionen, Codes, Zuordnungen und Quellenangaben sind mit Unterstützung von KI-Sprachmodellen (Anthropic Claude) entstanden; Umfang, Modelle und Prüfung stehen in `AI_USAGE.md`. Nicht für die Versorgung von Patient:innen und nicht für klinische Entscheidungen verwenden (`DISCLAIMER.md`).

| Datei | Inhalt |
| --- | --- |
| `data-dictionary.csv` | flache Sicht, eine Zeile je Datenelement |
| `data-dictionary.md` | Spiegel der CSV in Markdown |
| `codings.csv` | eine Zeile je Coding, mit Anzeigetext |
| `mappings.csv` | eine Zeile je Standard-Mapping |
| `references.csv` | eine Zeile je Quellenangabe, ohne wörtliches Zitat |
| `statistics.md` | Kennzahlen |

In jeder CSV-Zeile nennen die Spalten `publication_status` (Reifegrad) und `ai_usage` (KI-Nutzung) die Kennzeichnung des Datenelements. Bitte beim Weitergeben oder Auswerten nicht entfernen.

## Lizenz und Drittinhalte

Eigene Inhalte (Auswahl, Struktur, Definitionen, Hinweise): CC BY 4.0, siehe `LICENSE`. Dieser Hinweis gilt für alle Dateien in diesem Ordner, auch für die CSV-Dateien. Wer eine CSV-Datei weitergibt, gibt diesen Text mit.

> **Drittinhalte:** Codes und Anzeigetexte fremder Terminologien (SNOMED CT, LOINC, ICD-10-GM, OPS, ICD-O-3, ICF, ATC, KDL, UCUM, RadLex, NCI Thesaurus, DICOM, RadElement, openEHR, HL7 Terminology, EBM) stehen nicht unter CC BY 4.0, sondern unter den Bedingungen ihrer Rechteinhaber; Hinweise und Pflichtvermerke in `NOTICE.md`.

> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog weder geprüft noch empfohlen.

Alle weiteren Pflichtvermerke (BfArM für ICD-10-GM, OPS, ICD-O-3 und ICF; Hinweise Dritter zu einzelnen LOINC-Begriffen; UCUM; RadLex mit Lizenztext; NCI Thesaurus; DICOM; RadElement; openEHR; HL7 Terminology; EBM): `NOTICE.md`.
