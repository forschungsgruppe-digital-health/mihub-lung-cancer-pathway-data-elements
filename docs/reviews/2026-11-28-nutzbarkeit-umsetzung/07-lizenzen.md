# Lizenzen und Drittinhalte (Paket 7) — Vorschlag (2026-11-28)

> **Nachfolger:** Die Lizenzprüfung vom 2026-12-20 ([`../2026-12-20-lizenzpruefung.md`](../2026-12-20-lizenzpruefung.md)) korrigiert und ergänzt diese Fassung (dort Abschnitt 4.3).

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Lizenztexte und -bedingungen prüfen und umsetzen/anwenden“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

> Maßgeblich sind die Texte in `README.md` (Abschnitt „Lizenz und Drittinhalte“), `NOTICE.md` und `DISCLAIMER.md` § 8. Die Textbausteine in Abschnitt 5 sind der Entwurf vor der Gegenprüfung; diese hat einige Formulierungen vorsichtiger gefasst (u. a. Zitate nach § 51 UrhG als nicht rechtlich geprüft, SNOMED CT, ATC, MedDRA, ICD-O-3/ICF als „in Klärung“).

**Umgesetzt am 2026-11-28** (Arbeitsstand, nicht eingecheckt; kein Datenelement geändert):

| Datei | Änderung |
| --- | --- |
| `README.md` | Abschnitt „Lizenz“ zu „Lizenz und Drittinhalte“ erweitert: Tabelle Ordner → Lizenz (nur bereits Geregeltes), Unterabschnitt „Drittinhalte“ mit LOINC-Hinweis, Bedingungen je Terminologie, Zitate nach § 51 UrhG, Absatz „In Klärung“; `NOTICE.md` in der Artefakttabelle |
| `NOTICE.md` (neu) | Hinweise je Rechteinhaber mit Quelle und Lesedatum; Quellen der Zitate; Messinstrumente |
| `DISCLAIMER.md` | § 8 in beiden Sprachfassungen um Drittinhalte ergänzt |
| `.github/scripts/validate-agent-skills.py` | Kopfzeile `SPDX-License-Identifier: Apache-2.0` |
| `CITATION.cff` | Kommentar vor `license: CC-BY-4.0`; der Einzelwert bleibt |
| `.gitattributes` | `NOTICE.md` in der Kommentarliste der Archivdateien |

Bewusst nicht umgesetzt: SNOMED-CT-Hinweis mit „used by permission“, eine neue Urheberzeile, `REUSE.toml` und `LICENSES/`, Änderungen an Elementen, Schema, `scripts/`, `CONTRIBUTING.md`, Audit-Log und Glossar.

**Offen:**

| Nr. | Was offen ist | Wer entscheidet |
| --- | --- | --- |
| E1 | Grundlage für SNOMED-CT-Codes mit Bezeichnung (Affiliate-Lizenz, Global Patient Set) | Maintainer:in klärt den Lizenzstatus, Justiziariat bewertet |
| E2 | 3 MedDRA-Codings behalten (Subskription, KI-Klausel der MSSO) | Justiziariat; Elementänderung nur mit Maintainer:in |
| E3 | 267 Zitate aus geschützten Quellen: § 51 UrhG, zusätzlich Erlaubnis anfragen | Justiziariat, Maintainer:in |
| E4 | 3 ICF-Anzeigetexte auf den amtlichen Titel zurückführen | Maintainer:in, elementweise |
| E5 | Wortlaut der Urheberzeile | Maintainer:in, Justiziariat |
| E6 | Lizenz für `schemas/`, `templates/`, `skills/`, `.github/`, Konfigurationsdateien | Maintainer:in |
| E8 | REUSE einführen (zweiter Schritt) | Maintainer:in |
| E9 | KDL-Bedingungen beim DVMD erfragen; Zustimmung der Erhebungsbeitragenden festhalten | Maintainer:in |
| E10 | Zenodo-Einträge `rc.1` und `rc.2` um Hinweise ergänzen | Maintainer:in (mit Paket 8) |
| E11 | ICD-O-3 und ICF: nur für Deutschland bestimmt, Repo weltweit abrufbar | Justiziariat |
| E12 | ATC: Genehmigung des AOK-Bundesverbandes nötig? | Justiziariat |
| — | Audit-Log-Eintrag (Regel 3), Glossarbegriffe (Regel 5), Folgeänderungen aus 5.6 | Maintainer:in |

E7 (`CITATION.cff`) ist erledigt. Einzelheiten zur Umsetzung: Abschnitt 5.

## 1 Befunde der Prüfung

**Keine Rechtsberatung.** Alle rechtlichen Einordnungen sind Arbeitshypothesen für das Justiziariat der TU Dresden. Alle Webquellen wurden am 2026-11-28 abgerufen (Abschnitt 8). Ein zweiter KI-Agent hat am selben Tag die Webquellen erneut geöffnet, die Lizenztexte im Volltext gelesen und die Repo-Zahlen mit eigenem Skript nachgerechnet (Abschnitt 9). Die Zählungen sind für `fda8c99` und den Arbeitsstand vom 2026-11-28 identisch.

Die Befunde beschreiben den Stand `fda8c99`. Seit 2026-11-28 sind im Arbeitsstand umgesetzt: der LOINC-Hinweis mit den drei Drittvermerken (Befund 2), die Ausnahme der Zitate von CC BY (Befund 6), der Kommentar in `CITATION.cff` (Befund 7) und der fehlende SPDX-Kopf (Befund 8). Die Befunde 3, 4 und 5 sind in README und `NOTICE.md` als „in Klärung“ gekennzeichnet. Befund 9 ist offen (E8).

1. **Der Katalog enthält Drittinhalte, die nicht unter CC BY 4.0 stehen können:** 403 Codings aus 9 fremden Codesystemen (mit Anzeigetext), 283 wörtliche Zitate aus fremden Quellen (plus 56 aus eigenen Erhebungsmappen), dazu Namen lizenzierter Instrumente. Fragebogentexte (Items) enthält er nicht.
2. **LOINC verlangt einen festen Hinweistext** auf der Seite, von der das Material heruntergeladen wird. Der Text enthält seit der aktuellen Lizenzfassung keine Jahreszahl mehr. Drei der 55 LOINC-Codes tragen zusätzlich Hinweise Dritter (Pfizer/PHQ-9, NCS Pearson/BDI-II, MedChi/Barthel-Index), die mitzugeben sind.
3. **SNOMED CT:** Die Affiliate-Lizenz (Fassung April 2023) schreibt einen Hinweistext und die Angabe von Version und Datum vor. In Deutschland ist die Lizenz kostenfrei, gilt aber nur für die Nutzung in Deutschland. **Neu seit 2026-03-11:** SNOMED International gibt Identifier, FSN und englische Vorzugsbezeichnung aller Konzepte als „Global Patient Set“ unter CC BY-ND 4.0 frei, auch für Nicht-Mitgliedsländer. Das kann die weltweite Abrufbarkeit des Repos tragen. Ob die TU Dresden eine Affiliate-Lizenz hält, ist nicht bekannt.
4. **MedDRA:** Die Subskriptionsbedingungen verbieten Veröffentlichung und Weitergabe an Dritte. Für Publikationen sind Beispiele bis unter 1 000 Begriffe erlaubt. Der Katalog enthält 3 Codes mit Anzeigetext. Die MSSO-Erklärung vom 2026-05-20 schränkt außerdem die Nutzung mit KI-Werkzeugen ein. Entscheidung nötig.
5. **BfArM-Klassifikationen:** ICD-10-GM und OPS sind amtliche Werke (§ 5 Abs. 2 UrhG): frei nutzbar, aber Texte nicht ändern und Quelle angeben. Für ICD-O-3 und ICF gilt zusätzlich: nach WHO-Vorgabe nur für die Verwendung in Deutschland bestimmt. Drei der vier ICF-Anzeigetexte im Katalog weichen vom amtlichen Titel ab (d4 und d5: eigener Zusatz; b440: anderer Wortlaut). Das berührt das Änderungsverbot. Die amtliche deutsche ATC-Fassung nennt im Impressum eigene Bedingungen: Urheberrecht beim WIdO, Vervielfältigung auch von Teilen nur mit Genehmigung des AOK-Bundesverbandes.
6. **Leitlinien-Zitate:** Die S3-Leitlinie verbietet jede Reproduktion ohne schriftliche Genehmigung „außerhalb der Bestimmung des Urhebergesetzes“. Onkopedia erlaubt Kopien nur für den privaten Gebrauch. Die Zitate stützen sich also allein auf § 51 UrhG. Sie sind kurz (Median 213 Zeichen, bei Leitlinien höchstens 300) und mit Quelle belegt. CC BY kann daran keine Rechte einräumen; ein Ausnahmehinweis fehlte in `fda8c99`.
7. **CITATION.cff: keine Lizenzliste eintragen.** CFF 1.2.0 liest mehrere Lizenzen als ODER (Wahlrecht), nicht als „Inhalte CC BY, Skripte Apache“. Der Vorschlag aus dem Prüfbericht ist an dieser Stelle zu korrigieren. Bei Zenodo lassen sich dagegen mehrere Lizenzen je Datensatz angeben.
8. **SPDX:** In `fda8c99` fehlen zwei Köpfe: in `.github/scripts/validate-agent-skills.py` und in `scripts/build-fhir-logical-models.py`. Beide sind im Arbeitsstand ergänzt.
9. **REUSE lohnt sich als zweiter Schritt** (eine `REUSE.toml`, zwei Lizenzkopien, ein CI-Job). Drittinhalte innerhalb der YAML-Dateien kann REUSE nicht ausdrücken; dafür braucht es `NOTICE.md`. Der Entwurf der `REUSE.toml` ist nicht mit dem Werkzeug geprüft; ein Pfadabgleich fand eine nicht abgedeckte Datei (`.github/CODEOWNERS`), sie ist ergänzt.

## 2 Bestandsaufnahme: Was das Repo an Drittinhalten enthält

Zählung per Ad-hoc-Skript über `elements/*/*.yaml` (112 Dateien), Stand `fda8c99`.

### 2.1 Codes und Anzeigetexte (`value_set.codings[]`)

434 Codings, alle mit `display`. Davon 31 projekt-lokal, 403 aus fremden Systemen.

| `system` | Codings | verschiedene Codes | Elemente | Sprache der Anzeigetexte | Zeichen Anzeigetext |
| --- | ---: | ---: | ---: | --- | ---: |
| `snomed-ct` | 208 | 173 | 91 | Englisch | 5 204 |
| `loinc` | 62 | 55 | 46 | Englisch (Long Common Name) | 1 751 |
| `kdl` | 58 | 33 | 43 | Deutsch | 1 159 |
| `local-no-standard-binding` | 31 | 31 | 9 | Deutsch (eigene Texte) | 1 470 |
| `icd-10-gm` | 28 | 22 | 12 | Deutsch | 1 718 |
| `ops` | 18 | 14 | 9 | Deutsch | 823 |
| `atc` | 11 | 11 | 2 | Deutsch | 109 |
| `icd-o-3` | 11 | 11 | 2 | Deutsch | 248 |
| `icf` | 4 | 4 | 3 | Deutsch | 109 |
| `meddra` | 3 | 3 | 1 | Englisch | 34 |

Weitere Fundorte derselben Inhalte:

- **Freitext in den YAMLs** (`value_set.notes`, `issues`, Mapping-Hinweise): rund 170 weitere 6- bis 18-stellige Nummern, die nicht als Coding geführt sind (Gegenprüfung: 174 verschiedene, 413 Fundstellen, darunter 4 Datumsangaben; überwiegend SNOMED-CT-Konzepte, oft mit Bezeichnung). Dazu 37 weitere Codes im LOINC-Format (59 Fundstellen) und 22 LOINC-Antwort- oder Teilcodes (LA…/LP…, 34 Fundstellen). Die Zahlen hängen vom Suchmuster ab. Die Angabe „103 LOINC-artige Codes“ der Erstprüfung ließ sich nicht reproduzieren.
- **Generierte und begleitende Dateien:** `catalog/data-dictionary.*`, `docs/phases-overview.md`, `docs/reviews/2026-10-13-terminologie-verifikation.md` (Tabellen mit Code und Anzeigetext; die Angabe „50 Paare“ der Erstprüfung wurde nicht nachgezählt), `docs/reviews/2026-10-14-zweitpruefung.md`, `GLOSSARY.md`. Im Arbeitsbaum neu: `catalog/codings.csv` mit allen 434 Codings in einer Tabelle.
- **Einheiten (UCUM):** 14 Elemente mit `unit`: `{score}` (9), `%` (3), `mg/d` (1), `kg/m2` (1).
- **HL7:** `value_set.uri` verweist in 2 Elementen auf FHIR-ValueSets (`smoking-status`, `administrative-gender`). HL7-v3-Codes kommen in den Codings nicht vor (das Kürzel `hl7-v3` steht nur in den Skripten).
- **MedDRA:** nur in `elements/surveillance/adverseEventCtcae.yaml:17-25` (3 Codes: [MedDRA-Code entfernt], [MedDRA-Code entfernt], [MedDRA-Code entfernt], je mit englischem Begriff).

Geprüft: Alle 62 LOINC-Anzeigetexte stimmen mit dem Long Common Name auf loinc.org überein (55 Seiten `https://loinc.org/<Code>/` abgerufen). Die Gegenprüfung hat das über zwei andere Dienste bestätigt (NLM Clinical Tables und tx.fhir.org mit LOINC 2.83: 55 Codes, 0 Abweichungen) [S39]. Nicht geprüft: ob die 208 SNOMED-CT-Anzeigetexte jeweils FSN oder Vorzugsbezeichnung sind (laut `provenance.verification` vom MII TermServ übernommen).

### 2.2 Wörtliche Zitate (`evidence.guideline_references[].quote`)

339 Quellenangaben, jede mit Zitat. Zusammen 67 187 Zeichen (8 609 Wörter), 314 verschiedene Zitate (62 809 Zeichen). Median 213 Zeichen, Maximum 493. 232 Zitate enthalten gekennzeichnete Auslassungen („…“). Höchstens 8 Zitate je Element, Median 3.

| Quelle (`source` bzw. `version`) | Zitate | Zeichen | Median | Max | Herausgeber | Rechtelage |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| S3-LL Lungenkarzinom 5.1 | 108 | 24 150 | 241 | 300 | Leitlinienprogramm Onkologie (AWMF, DKG, DKH) | alle Rechte vorbehalten |
| Expert:innen-Erhebung MiHUB | 56 | 5 827 | 82 | 379 | eigene Erhebungsmappen | Beiträge unter CC BY 4.0 (`templates/README.md:27`) |
| S3-LL Palliativmedizin 3.0 | 48 | 10 389 | 223 | 295 | Leitlinienprogramm Onkologie | alle Rechte vorbehalten |
| OCP Lung (AU), 2nd ed. | 34 | 7 530 | 235 | 298 | Cancer Council Victoria, Department of Health Victoria | keine Lizenzangabe im Dokument |
| Onkopedia NSCLC | 33 | 7 143 | 243 | 299 | DGHO | alle Rechte vorbehalten |
| Onkopedia SCLC | 25 | 4 615 | 159 | 295 | DGHO | alle Rechte vorbehalten |
| Klein et al. 2026, Die Onkologie | 15 | 2 076 | 142 | 268 | Springer; Open Access | CC BY 4.0 |
| S3-LL Supportive Therapie 2.1 | 9 | 2 354 | 259 | 300 | Leitlinienprogramm Onkologie | alle Rechte vorbehalten |
| AG LONKO (Nationaler Krebsplan) | 4 | 1 012 | 276 | 284 | BMG | nicht geprüft |
| S3-LL Tabakentwöhnung 3.1 | 2 | 501 | 250 | 275 | AWMF | nicht geprüft |
| S3-LL Psychoonkologie 2.1 | 1 | 299 | — | 299 | Leitlinienprogramm Onkologie | alle Rechte vorbehalten |
| G-BA KFE-Richtlinie | 1 | 413 | — | 413 | G-BA | vermutlich amtliches Werk (nicht bestätigt) |
| Onkopedia Impfungen | 1 | 292 | — | 292 | DGHO | alle Rechte vorbehalten |
| STIKO-Empfehlungen, Epid. Bull. 4/2026 | 1 | 493 | — | 493 | RKI | CC BY 4.0 |
| EORTC QLQ-C30 Scoring Manual | 1 | 93 | — | 93 | EORTC | alle Rechte vorbehalten |

Fremde Zitate ohne freie Lizenz: 267 (S3-Leitlinien, Onkopedia, OCP, BMG, G-BA, EORTC). Unter CC BY 4.0: 16 (Klein et al., RKI). Eigene: 56.

Weitere Fundorte: `docs/reviews/2026-10-13-leitlinien-abgleich/*.md` (Gegenprüfung: 17 Zitate aus fremden Quellen vollständig wortgleich; die Angabe „26“ der Erstprüfung ließ sich nicht reproduzieren), `docs/phases-overview.md` (2, davon 1 aus fremder Quelle), `catalog/data-dictionary.*` (1, aus eigener Erhebung). Die Quelltexte selbst liegen nicht im Repo (`scripts/verify-quotes.py:5`).

### 2.3 Namen lizenzierter Instrumente

Volltextsuche nach typischen Item-Formulierungen (deutsch und englisch) in `elements/`, `GLOSSARY.md`, `docs/`, `catalog/`, `schemas/`: **kein Treffer**. Der Katalog nennt nur Namen, Wertebereiche, Cut-offs und Fundstellen.

| Instrument | Wo | Was enthalten ist |
| --- | --- | --- |
| EORTC QLQ-C30, QLQ-C15-PAL | `qolEortcQlqC30`, `qualityOfLifeScore`, Glossar | Name, Skalenname „Global health status/QoL“, Item-Nummern 29 und 30, Rechenformel der linearen Transformation, 1 Zitat aus der Tabellenüberschrift des Scoring Manual (`qolEortcQlqC30.yaml:6`, `:83`) |
| HADS | `anxietyHadsScore`, Glossar | Name, Subskala, Wertebereich 0–21, Cut-offs |
| PHQ-9 | `phq9DepressionScore`, Glossar | Name, Wertebereich 0–27, Cut-offs, LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ |
| NCCN Distress-Thermometer | `distressThermometerScore` u. a. | Name, Wertebereich 0–10, Cut-off ≥ 5 |
| ESAS/ESAS-r, IPOS/POS, MIDOS 2 | `symptomAssessmentInstrument`, Glossar | Namen, SNOMED-CT-Codes der Instrumente, Item-Zahl |
| Zarit Burden Interview, CAREPAL, Häusliche Pflegeskala | `caregiverBurden`, Glossar | Namen (lokale Codes), Wertebereiche |
| BDI-II | `standardizedAssessmentScore` | Name, SNOMED CT und LOINC 89209-1 „Beck Depression Inventory II total score [BDI]“ |
| Barthel-Index, Karnofsky, ECOG | `functionalStatus`, `ecogPerformanceStatus*`, Glossar | Namen, Wertebereiche; im Glossar eine eigene Kurzumschreibung der ECOG- und MRC-Stufen (kein Wortlaut) |
| CTCAE | `adverseEventCtcae*`, Glossar | Name, Grade 1–5 mit Kurzwort |

EQ-5D kommt im Katalog nicht vor, FACT/FACIT nur als Nebenbemerkung zu einem Suchtreffer.

### 2.4 Verweise auf Standard-Profile

153 Mappings in 81 Elementen. Enthalten sind nur URLs, Ressourcennamen, Elementpfade, Feldnummern und eigene Hinweise, keine kopierten Profilinhalte.

| Standard | Mappings | Host der URL |
| --- | ---: | --- |
| `fhir-mii-kds` | 72 | medizininformatik-initiative.de |
| `fhir-r4-base` | 38 | hl7.org (28 ohne URL) |
| `obds` | 18 | basisdatensatz.de |
| `kbv-mio` (+1 `other`) | 8 | fhir.kbv.de |
| `mcode`, `fhir-genomics` | 7 | hl7.org |
| `gematik-epa-fhir`, `fhir-isik` | 5 | gematik.de |
| `ihe-xds`, `hl7-cda`, `omop-cdm` | 5 | ihe-d.de, download.hl7.de, ohdsi.github.io |

### 2.5 Sonstiges

- `CODE_OF_CONDUCT.md` ist eine Anpassung des Contributor Covenant 2.1 (`CODE_OF_CONDUCT.md:37`).
- README nennt INA (gematik) und CraNE mit Attribution (`README.md:263-270`).
- Logos (BMFTR, MiHUB) werden nur verlinkt, nicht mitgeliefert.

## 3 Bedingungen der Rechteinhaber

### 3.1 Übersicht

| Inhalt | Rechteinhaber | Bedingungen in einem Satz | Was das Repo tun muss | Quelle (Abruf 2026-11-28) |
| --- | --- | --- | --- | --- |
| SNOMED CT: 208 Codings, englische Bezeichnungen | SNOMED International (IHTSDO) | Nutzung und Weitergabe nur mit Affiliate-Lizenz und Unterlizenz an Endnutzer; Hinweistext und Version/Datum Pflicht; keine eigenen Übersetzungen; in Nicht-Mitgliedsländern Melde- und Gebührenpflicht. Daneben: Identifier + FSN + englische Vorzugsbezeichnung aller Konzepte als GPS unter CC BY-ND 4.0, ohne Lizenzvertrag. | Aus CC BY ausnehmen; Hinweistext (Klausel 8.3.1) und Stand der Edition angeben; Lizenzstatus der TU Dresden klären; Texte nicht ändern; Nutzende auf eigene Lizenz hinweisen. | [S1] Klauseln 2.1, 2.4, 8.3, 9, Anhang A/B; [S2]; [S3]; [S4] |
| SNOMED CT in Deutschland | BfArM (National Release Center) | Affiliate-Lizenz erforderlich, kostenfrei, Antrag über MLDS, gilt nur für die Nutzung in Deutschland; Endnutzer über Unterlizenz. | Wie oben; im Hinweis den Weg über das BfArM nennen. | [S5], [S6] |
| LOINC: 62 Codings | Regenstrief Institute, Inc. und LOINC Committee | Kostenfrei und dauerhaft nutzbar; fester Hinweistext auf der Download-Seite; Code immer mit LOINC-Namen; Inhalte nicht ändern; nicht für einen konkurrierenden Standard; Hinweise Dritter mitgeben. | Hinweistext wörtlich in README und `NOTICE.md`; Drittvermerke für 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“, 89209-1 „Beck Depression Inventory II total score [BDI]“, 96761-2 „Total score Barthel Index“; Anzeigetexte unverändert lassen. | [S7] Abschnitt mit dem Hinweistext („Section 10“) und „Notice of Third-Party Content“; [S8] |
| UCUM: 4 Einheiten | Regenstrief Institute, Inc. | Kostenfrei nach UCUM-Lizenz 1.1; keine Änderungen, keine abgeleiteten Werke; Hinweispflicht nur bei Weitergabe des vollständigen Werks. | Kurzer Hinweis genügt; Einheiten nicht umdefinieren. | [S9] Abschnitte 2, 3 |
| ICD-10-GM (28), OPS (18) | BfArM; ICD-10: © WHO 1992 | „Anderes amtliches Werk“ nach § 5 Abs. 2 UrhG: Nutzungsrechte bei Beachtung von Änderungsverbot (§ 62) und Quellenangabe (§ 63); ICD-10-GM: keine kommerzielle Werbung. | Quelle mit Jahrgang nennen; Titel unverändert übernehmen. | [S10] Teil I und II; [S11] |
| ICD-O-3 (11), ICF (4), deutsche Fassungen | WHO; deutsche Ausgabe BfArM | Wie oben; zusätzlich: nach WHO-Vorgabe nur für die Verwendung in Deutschland bestimmt; keine Änderung an Codes, Begriffen und Texten; nicht für Werbung. | Quellenangabe laut Anhang; ICF-Anzeigetexte auf die amtlichen Titel zurückführen (E4); Auslandsnutzung im Hinweis ausschließen. | [S10] Teil V und VI |
| ATC (11) | WHO Collaborating Centre for Drug Statistics Methodology; amtliche deutsche Fassung: erstellt vom WIdO, herausgegeben vom BfArM | WHO-Zentrum: Quelle nennen; keine kommerzielle Verbreitung; keine Änderung. Amtliche deutsche Fassung: Die BfArM-Webseite nennt keine Bedingungen, das Impressum der Fassung 2026 aber schon: urheberrechtlich geschütztes Eigentum des WIdO; Nachdruck, Vervielfältigung und Verbreitung, auch von Teilen, nur mit Genehmigung des AOK-Bundesverbandes; keine Änderung. | Quelle nennen; Texte nicht ändern; Entscheidung E12. | [S12], [S13], [S43] |
| KDL (58 Codings) | DVMD e. V. | Urheberrecht beim DVMD; **Lizenz- oder Nutzungsbedingungen nicht gefunden (nicht bestätigt)**. | Quelle nennen; Bedingungen beim DVMD erfragen. | [S14] |
| MedDRA (3 Codings) | ICH; Verwaltung MSSO | Subskribenten dürfen MedDRA nicht veröffentlichen oder an Dritte weitergeben; Beispiele in Publikationen unter 1 000 Begriffen erlaubt; KI-Nutzung nur intern oder zwischen Subskribenten. | Entscheidung E2; bei Beibehalten: Pflichtsatz und Markenhinweis. | [S15] Nr. 2; [S16] |
| CTCAE (Name, Grade) | NCI | Aktuell v6.0 (2025, MedDRA 28.0); keine eigene Lizenzangabe zu CTCAE. Die Seite verweist auf „Reuse of NCI Information“: NCI-Texte sind frei von Urheberrecht und ohne Erlaubnis nutzbar, erbeten wird die Quellenangabe NCI. Ob das auch für die in CTCAE verwendeten MedDRA-Begriffe gilt, sagt die Seite nicht. | Nur Namensnennung; kein Handlungsbedarf. | [S17], [S44] |
| Zitate aus S3-Leitlinien des Leitlinienprogramms Onkologie (166) | Leitlinienprogramm Onkologie (OL-Office bei der DKG) | „Kein Teil des Werkes darf … ohne schriftliche Genehmigung der OL-Redaktion reproduziert werden“; Verwertung nur im Rahmen des UrhG. | Als Zitate nach § 51 UrhG kennzeichnen und aus CC BY ausnehmen; Zitierweise der Leitlinie übernehmen; Entscheidung E3. | [S18] Kap. 1.5, 1.7; [S19] |
| Zitate Onkopedia (59) | DGHO | Kopien nur für den privaten, nicht-kommerziellen Gebrauch; Übernahme zu anderen Zwecken nur mit schriftlicher Zustimmung. | Wie oben. | [S20] |
| Zitate OCP Lung (34) | Cancer Council Victoria, Department of Health Victoria | Keine Lizenz im Dokument angegeben; Zitiervorgabe auf der Impressumsseite. | Wie oben; Zitiervorgabe übernehmen. | [S21] S. 4 |
| Zitate Klein et al. (15) | Autor:innen; Springer | CC BY 4.0. | Namensnennung, Lizenzlink, Hinweis auf Kürzung. | [S22] |
| Zitat STIKO/RKI (1) | RKI | CC BY 4.0. | Namensnennung, Lizenzlink. | [S23] |
| Zitate BMG (4), G-BA (1), AWMF 076-006 (2) | BMG, G-BA, AWMF | Nicht geprüft. G-BA-Richtlinien sind vermutlich amtliche Werke nach § 5 Abs. 1 UrhG (nicht bestätigt). | Als Zitate kennzeichnen. | — |
| EORTC QLQ: Name, Formel, 1 Zitat | EORTC | Nutzung der Fragebögen nur mit Erlaubnis (akademisch kostenfrei, je Studie); Abdruck des Fragebogens nicht erlaubt, nur als Muster mit Wasserzeichen. Das Scoring Manual (3. Auflage 2001) untersagt die Vervielfältigung ohne Erlaubnis und nennt eine Stelle für Erlaubnisanfragen, ausdrücklich auch zum Zitieren aus dem Manual. | Keine Items aufnehmen; Hinweis, dass Nutzende eine Erlaubnis brauchen; das eine Zitat aus dem Manual in E3 einbeziehen. | [S24], [S45] |
| NCCN Distress-Thermometer: Name, Cut-off | NCCN | NCCN-Inhalte dürfen ohne schriftliche Erlaubnis nicht kopiert oder verwendet werden; eigener Antragsweg für das Distress-Thermometer. | Keine Abbildung, keine Problemliste aufnehmen; Hinweis. | [S25] |
| PHQ-9: Name, LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ | Pfizer Inc. | Keine Erlaubnis nötig für Vervielfältigung, Übersetzung, Anzeige, Verbreitung (so der Vermerk in LOINC [S8]). Die PHQ-Seite nimmt ihre Inhalte von Pfizers allgemeinen Urheberrechtsbeschränkungen aus [S26]. | Drittvermerk aus LOINC mitgeben. | [S8], [S26] |
| BDI-II: Name, LOINC 89209-1 „Beck Depression Inventory II total score [BDI]“ | NCS Pearson, Inc. | Vermerk in LOINC: „Used with permission.“ | Drittvermerk mitgeben; keine Items. | [S8] |
| Barthel-Index: Name, LOINC 96761-2 „Total score Barthel Index“ | MedChi (Maryland State Medical Society) | Vermerk in LOINC: Erlaubnis nötig für Änderung oder kommerzielle Nutzung. | Drittvermerk mitgeben. | [S8] |
| ECOG Performance Status | ECOG-ACRIN | Gemeinfrei; Quellenangabe (Oken et al. 1982) erbeten. | Zitat steht im Glossar (`GLOSSARY.md:37`); kein weiterer Bedarf. | [S27] |
| HADS, ESAS, IPOS, MIDOS, Zarit, CAREPAL, HPS | verschiedene | **Nicht geprüft.** | Nur Namen enthalten; allgemeiner Hinweis genügt. | — |
| Profil-URLs MII, mCODE, gematik, KBV, oBDS | jeweilige Herausgeber | MII Prozedur und Fall: CC BY 4.0; MII Onkologie und mCODE: CC0-1.0 laut Paketmetadaten; gematik ISiK und ePA Medication: Apache-2.0; KBV und oBDS nicht geprüft. | Nichts: Es werden nur URLs, Pfade und Feldnummern genannt. | [S28] |
| FHIR-ValueSet-URIs | HL7 | FHIR-Spezifikation steht unter CC0; SNOMED-CT-Nutzung ist davon nicht gedeckt. | Nichts. | [S29] |
| `CODE_OF_CONDUCT.md` | Contributor Covenant | Lizenz des Textes nicht bestätigt: Die Seite zu Version 2.1 und das Projekt-Repository nennen für den Text keine Lizenz (früher üblich: CC BY 4.0; nicht bestätigt). | Attribution steht in der Datei; in `REUSE.toml` gesondert führen. | [S30] |

### 3.2 SNOMED CT im Einzelnen

**Affiliate-Lizenz (Fassung „Version updated: April 2023“, [S1]):**

- Lizenzgegenstand ist die International Release. Ein „Sub-Set“ (Auswahl von SNOMED-CT-Inhalten für einen Zweck) ist ein „Derivative“ (Anhang A). Ein Produkt, das Teile der International Release oder solche Derivate enthält, ist ein „Licensee Product“.
- Licensee Products dürfen nur unter Unterlizenz an Endnutzer verteilt werden (Klauseln 2.1.3, 2.1.5, 2.5).
- Klausel 8.3.1 schreibt diesen Hinweis auf allen Medien vor, auf denen Licensee Products verteilt werden:

  > “This material includes SNOMED Clinical Terms® (SNOMED CT®) which is used by permission of the International Health Terminology Standards Development Organisation (IHTSDO). All rights reserved. SNOMED CT®, was originally created by The College of American Pathologists. “SNOMED” and “SNOMED CT” are registered trademarks of the IHTSDO.”

- Klausel 8.3.2: Version und Datum der enthaltenen International Release sind anzugeben.
- Klausel 2.4: keine Übersetzung ohne schriftliche Zustimmung.
- Klausel 9 und Anhang B Nr. 4.1: Wer ein Licensee Product an Personen in einem Nicht-Mitgliedsland verteilt, muss das vorher melden; es können Gebühren anfallen. Ausnahme: ausschließlich für ein „Qualifying Research Project“.

**Deutschland ([S5], [S6]):** „Für die Nutzung von SNOMED CT in Deutschland ist eine Affiliate-Lizenz erforderlich.“ Sie ist kostenfrei, wird über MLDS beim National Release Center des BfArM beantragt und gilt nur für die Nutzung in Deutschland. Endnutzer brauchen keine eigene Lizenz, wenn der Software-Betreiber sie über Unterlizenzen führt. Jährliche Nutzungserklärung bis 15. Januar. Zur Veröffentlichung von Codes in Dokumenten oder Repositorien sagen die BfArM-Seiten nichts.

**Global Patient Set ([S3], [S4]):** Seit 2026-03-11 umfasst das GPS „all SNOMED CT unique identifiers, fully specified names (FSNs), preferred terms in international English, and active/inactive indicators“. Lizenz: CC BY-ND 4.0. Es ist für Mitglieds- und Nicht-Mitgliedsländer gedacht, „without requiring access to the full SNOMED CT terminology or a licensing agreement“. Nicht enthalten: Beziehungen, Hierarchien, weitere Beschreibungen, Übersetzungen, Refsets. Zusatz von SNOMED International zu „NoDerivatives“: Geändertes Material darf ohne vorherige Zustimmung nicht verbreitet werden. Einen eigenen Pflichthinweis für GPS-Inhalte nennt die Seite nicht; für die Bedingungen verweist sie nur auf den Lizenztext von CC BY-ND 4.0.

**Folgerung (Arbeitshypothese):** Der Katalog enthält von SNOMED CT nur Identifier und englische Bezeichnungen, also genau die Art von Inhalt, die das GPS freigibt. Die weltweite Abrufbarkeit auf GitHub und Zenodo lässt sich darauf stützen, wenn (a) die 173 Codes mit ihren Bezeichnungen der GPS-Datei entsprechen und (b) eine Auswahl von Einträgen in einem größeren Werk keine „Bearbeitung“ im Sinn von CC BY-ND ist. Zu (b) sagt die CC-FAQ: Ein unveränderter Auszug in einem größeren Werk ist nur dann eine Bearbeitung, wenn das größere Werk auf dem Ausgangswerk aufbaut und davon abgeleitet ist; ein Auszug als Beleg oder Beispiel ist es in der Regel nicht [S31]. Das muss das Justiziariat oder SNOMED International (Kontakt laut GPS-Seite) bestätigen. Der Abgleich (a) wurde nicht durchgeführt: Der GPS-Download verlangt eine Registrierung mit Personenangaben.

**Deutsche Anzeigetexte (Bezug zu Paket 5):** Wenn deutsche Bezeichnungen für SNOMED-CT-Codes ergänzt werden, dürfen es keine eigenen Übersetzungen sein (Klausel 2.4). Sie müssten aus der Germany Edition des BfArM stammen. Diese ist nicht Teil des GPS.

### 3.3 LOINC im Einzelnen

Quelle [S7] (loinc.org/license leitet auf loinc.org/kb/license weiter). Aktuelle LOINC-Version laut Download-Seite: 2.83, veröffentlicht 2026-08-19 [S32], gleich dem Stand im Repo (`README.md:256`). Die Seite kündigt für 2027 monatliche Ausgaben an; der Stand im Hinweis ist dann öfter nachzuführen.

- Erlaubt: Nutzung, Kopie und Weitergabe „in perpetuity, without payment of license fees or royalties … for any commercial or non-commercial purpose“.
- Teile der LOINC-Tabelle dürfen in andere Produkte und Dokumente übernommen werden („data dictionaries … implementation guides and other technical specifications“), wenn das Produkt diesen Hinweis enthält:

  > “This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.”

  Der Text enthält in der heutigen Fassung keine Jahreszahl. Ältere Fassungen mit „© 1995-20xx“ nicht verwenden.
- Ort des Hinweises: „Where the product or service is distributed via the Internet, this notice must be accessible on the same Internet page from which the product is available for download.“ Für GitHub heißt das: in der README. Für Zenodo: in der Beschreibung des Datensatzes (Bezug zu Paket 8).
- Jeder übernommene Code muss mit einem LOINC-Namen verbunden sein (voll spezifizierter Name, Short Name, Long Common Name oder Display Name). Im Katalog erfüllt: alle 62 Codings tragen den Long Common Name. In Freitexten stehen LOINC-Codes teils ohne Namen.
- Nicht erlaubt: Nutzung für einen konkurrierenden Standard; Änderung von Feldinhalten; Übersetzungen nur nach Meldung an Regenstrief.
- **Drittinhalte:** Enthält ein LOINC-Begriff einen Vermerk im Feld `EXTERNAL_COPYRIGHT_NOTICE`, muss dieser zusätzlich mitgegeben werden. Von den 55 Codes des Katalogs betrifft das drei [S8]:

| LOINC | Element | Vermerk auf loinc.org |
| --- | --- | --- |
| 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“ | `phq9DepressionScore` | Copyright © Pfizer Inc. All rights reserved. Developed by Drs. Robert L. Spitzer, Janet B.W. Williams, Kurt Kroenke and colleagues, with an educational grant from Pfizer Inc. No permission required to reproduce, translate, display or distribute. |
| 89209-1 „Beck Depression Inventory II total score [BDI]“ | `standardizedAssessmentScore` | Copyright © 2017 NCS Pearson, Inc. Used with permission. |
| 96761-2 „Total score Barthel Index“ | `functionalStatus` | Barthel Index© MedChi, 1965. All Rights Reserved. The Maryland State Medical Society holds the copyright for the Barthel Index. Mahoney FI, Barthel D. "Functional evaluation: the Barthel Index." Maryland State Med Journal 1965;14:56-61. Used with permission. Permission is required to modify the Barthel Index or to use it for commercial purposes. |

Drei weitere Codes (21902-2 „Stage group.pathology Cancer“, 21976-6 „Cancer outcome status“, 69548-6 „Genetic variant assessment“) tragen auf loinc.org einen SNOMED-Hinweis für ihre Antwortlisten. Antwortlisten übernimmt der Katalog nicht.

### 3.4 UCUM

UCUM-Lizenz Version 1.1 (Juni 2024, [S9]). Abschnitt 3(a): keine Änderung, kein abgeleitetes Werk, kein konkurrierender Standard. Abschnitt 3(b): Hinweispflicht (Copyright, Verweis auf Lizenz und Gewährleistungsausschluss, Lizenztext oder URL), „if you reproduce or distribute copies of the Work in its entirety“. Der Katalog nutzt 4 Einheiten, nicht das ganze Werk. Ein kurzer Hinweis ist Kür, keine Pflicht. Der frühere lange UCUM-Hinweistext („This product includes all or a portion of the UCUM table …“) steht nicht mehr in der UCUM-Lizenz 1.1.

### 3.5 BfArM-Klassifikationen

Quelle: „Downloadbedingungen für ICD-10-GM, OPS, ICD-10-WHO, Alpha-ID-SE, ICD-O-3 und ICF“, Stand 2025-08-01 [S10]. Mit dem Download entsteht ein Nutzungsvertrag mit dem BfArM [S11].

- **ICD-10-GM, OPS:** amtliche Werke nach § 5 Abs. 2 UrhG. „Bei Beachtung des Änderungsverbotes (§ 62 UrhG) und des Gebotes der Quellenangabe (§ 63 UrhG) verfügen Sie über die Nutzungsrechte an diesen Werken.“ Bei Weitergabe sind die Quellenangaben aus dem Anhang aufzunehmen. ICD-10-GM: keine kommerzielle Werbung (Vorgabe der WHO). Quellenangabe ICD-10-GM (Kern): beruht auf der ICD-10 der WHO (© WHO 1992) und der ICD-10-AM (© Commonwealth of Australia 1998); „Herausgegeben vom Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) im Auftrag des Bundesministeriums für Gesundheit (BMG)“.
- **ICD-O-3:** amtliches Werk; das Änderungsverbot umfasst ausdrücklich Codes, Begriffe und Texte. Nach WHO-Vorgabe „nur dafür bezweckt …, innerhalb der Landesgrenzen der Bundesrepublik Deutschland eingesetzt zu werden“. Genehmigte Zwecke sind unter anderem die Entwicklung elektronischer Werkzeuge für Verwaltungs-, Statistik-, Forschungs- und Planungszwecke (Teil V § 1 Nr. 4 c). Anwendungen durch akademische Einrichtungen zur Unterstützung dieser Zwecke „erfolgen mit Genehmigung des BfArM“ (Nr. 4 d); ob damit eine Einzelgenehmigung gemeint ist, lässt der Text offen. Keine Verwendung für Marketing. Quellenangabe: „ICD-O-3-Kodes, -Begriffe und -Texte © Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM), übersetzt von der International Classification of Diseases for Oncology, 3rd Edition – ICD-O-3, herausgegeben durch die Weltgesundheitsorganisation (WHO)“.
- **ICF:** wie ICD-O-3. Zusätzlich: Die Urheberrechte an der deutschen Fassung liegen bei der WHO. Die ICF ist so zu nutzen, wie in der Klassifikation beschrieben (Anhang 3, Option 4: gleiche Domänen für Aktivitäten und Partizipation). Quellenangabe: „ICF-Kodes, -Begriffe und -Texte © Weltgesundheitsorganisation (WHO), übersetzt und herausgegeben durch das Bundesinstitut für Arzneimittel und Medizinprodukte (BfArM) von der International Classification of Functioning, Disability and Health – ICF, herausgegeben durch die Weltgesundheitsorganisation (WHO)“.
- **Befund ICF (in der Gegenprüfung an der Quelle geprüft, [S42]):** Die Online-Fassung der ICF beim BfArM (Version 2005) nennt als Titel: d4 „Mobilität“, d5 „Selbstversorgung“, b440 „Atmungsfunktionen“, b280 „Schmerz“. Der Katalog führt dagegen „Mobilität (Aktivität & Partizipation)“ und „Selbstversorgung (Aktivität & Partizipation)“ (`elements/palliative/functionalStatus.yaml:38` und `:41`) sowie „Funktionen der Atmung“ für b440 (`elements/palliative/dyspneaIntensityNrs.yaml:26`). Nur b280 „Schmerz“ (`elements/palliative/painIntensityNrs.yaml:27`) stimmt. Drei von vier ICF-Anzeigetexten weichen also vom amtlichen Titel ab. ICF steht nicht auf dem MII TermServ; die Texte wurden dort nie abgeglichen. Korrektur: Entscheidung E4.
- **ATC:** Die amtliche deutsche Fassung gibt das BfArM heraus (§ 73 Abs. 8 SGB V); Nutzungsbedingungen nennt die Webseite nicht [S12]. Das WHO Collaborating Centre verlangt: Quellenangabe, keine kommerzielle Verbreitung, keine Änderung [S13]. **Ergänzung der Gegenprüfung:** Das Impressum der amtlichen Fassung 2026 (PDF, erstellt vom GKV-Arzneimittelindex im WIdO) enthält eigene Bedingungen [S43]. Jede Änderung ist untersagt. Die Werke sind urheberrechtlich geschütztes Eigentum des WIdO. Nachdruck, öffentliche Wiedergabe, Vervielfältigung und Verbreitung, auch von Teilen, brauchen die ausdrückliche Genehmigung des AOK-Bundesverbandes. Der Katalog führt 11 ATC-Codes mit Bezeichnung (10 Wirkstoffnamen, 1 Gruppenname „OPIOIDE“). Ob einzelne Wirkstoffnamen von der Genehmigungspflicht erfasst sind, muss das Justiziariat beurteilen (E12).

### 3.6 MedDRA

- Subskriptionsbedingungen Nr. 2 [S15]: „Subscriber shall not grant any sublicense, publish, or otherwise distribute MedDRA Terminology to a third party.“
- „Statement on MedDRA Data Sharing“, 2026-05-20 [S16]:
  - „Sharing MedDRA with a non-subscribing organization is a violation of the MedDRA license.“
  - Akademische Einrichtungen, die Daten mit MedDRA-Begriffen und -Codes ohne Hierarchie erhalten, brauchen keine Subskription.
  - „MedDRA in publications“: „MedDRA text terms may be used in examples, but the examples need to be limited in size (less than 1,000 terms).“ Artikel sollen den Satz enthalten: „MedDRA® the Medical Dictionary for Regulatory Activities terminology is the international medical terminology developed under the auspices of the International Council for Harmonisation of Technical Requirements for Pharmaceuticals for Human Use (ICH)“. Dazu der Vermerk: „MedDRA® trademark is registered by ICH.“
  - KI: Nutzung von MedDRA-Inhalten mit KI nur intern oder mit anderen Subskribenten; ausdrücklich unzulässig in „open-source platforms, publicly accessible datasets“.
- Zugang ist für Hochschulen und Non-Profit kostenfrei, setzt aber eine Subskription voraus [S33].
- **Lage im Repo:** 3 Begriffe als Beispielcodes eines `extensible`-Bindings. Laut `adverseEventCtcae.yaml:27` wurden sie gegen das öffentliche MII-ValueSet und die CTCAE-Tabellen des NCI geprüft; eine MedDRA-Lieferung nennt die Datei nicht als Quelle. Ob die TU Dresden MedDRA-Subskribentin ist, ist nicht bekannt. Das Repo wird mit KI-Werkzeugen gepflegt (`AI_USAGE.md`).

### 3.7 Leitlinien-Zitate und § 51 UrhG

**Gesetz** (amtlicher Text, [S34]): § 51 Satz 1: „Zulässig ist die Vervielfältigung, Verbreitung und öffentliche Wiedergabe eines veröffentlichten Werkes zum Zweck des Zitats, sofern die Nutzung in ihrem Umfang durch den besonderen Zweck gerechtfertigt ist.“ Satz 2 Nr. 2 nennt als Fall, dass „Stellen eines Werkes nach der Veröffentlichung in einem selbständigen Sprachwerk angeführt werden“. § 63 Abs. 1: „… ist stets die Quelle deutlich anzugeben.“ § 62 Abs. 1: keine Änderungen; Abs. 2 erlaubt Auszüge, soweit der Zweck es erfordert. Ergänzung der Gegenprüfung: Der Katalog wird online bereitgestellt (öffentliche Wiedergabe). Dafür verlangt § 63 Abs. 2 Satz 2 bei Zitaten nach § 51 die Quelle einschließlich des Namens des Urhebers, soweit das möglich ist.

**Bedingungen der Herausgeber:**

- S3-Leitlinie Lungenkarzinom 5.1, Kap. 1.7 [S18]: „Das Werk ist in allen seinen Teilen urheberrechtlich geschützt. Jede Verwertung außerhalb der Bestimmung des Urhebergesetzes ist ohne schriftliche Zustimmung der OL-Redaktion unzulässig und strafbar. Kein Teil des Werkes darf in irgendeiner Form ohne schriftliche Genehmigung der OL-Redaktion reproduziert werden.“ Die gesetzlichen Schranken bleiben damit ausdrücklich offen.
- Website des Leitlinienprogramms [S19]: „Eine Übernahme von Textinhalten und Designelementen bedarf der ausdrücklichen Genehmigung.“ Downloads und Kopien sind dort nur für den privaten Gebrauch gestattet.
- Onkopedia [S20]: Inhalte sind urheberrechtlich geschützt; Kopien nur für den „persönlichen, privaten und nicht-kommerziellen Gebrauch“; andere Nutzung nur mit schriftlicher Zustimmung der DGHO. Die Seite bezieht das Zustimmungserfordernis auf Verwertungen, die das Urheberrecht nicht zulässt; die gesetzlichen Schranken bleiben also auch hier offen.
- Vorgeschriebene Zitierweise der S3-LL Lungenkarzinom (Kap. 1.5): „Leitlinienprogramm Onkologie (Deutsche Krebsgesellschaft, Deutsche Krebshilfe, AWMF): Prävention, Diagnostik, Therapie und Nachsorge des Lungenkarzinoms, Langversion 5.1, 2026, AWMF-Registernummer: 020-007OL, https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom/ ; Zugriff am `[tt.mm.jjj]`“.

**Einordnung (Arbeitshypothese, vom Justiziariat zu prüfen):**

| Kriterium | Lage im Katalog | Bewertung |
| --- | --- | --- |
| Zitatzweck (Beleg für eine eigene Aussage) | Jedes Zitat belegt die Aussage eines Elements (Definition, Auslöser, Frequenz) und steht bei dessen Quellenangabe. | spricht für § 51 |
| Umfang | Median 213 Zeichen; Leitlinien-Zitate höchstens 300 Zeichen; aus der 691-seitigen S3-LL Lungenkarzinom 101 verschiedene Stellen mit 22 873 Zeichen. | spricht für § 51 |
| Quellenangabe | Quelle, Version, URL, Abschnitt, Fundstelle mit Seite, Abrufdatum je Zitat. | erfüllt § 63 Abs. 1; vorgeschriebene Zitierweise fehlt noch an zentraler Stelle; Urheberangabe nach § 63 Abs. 2 Satz 2 über den Herausgeber laut Zitierweise (vom Justiziariat zu bestätigen) |
| Keine Änderung | Auslassungen mit „…“ gekennzeichnet; maschinell gegen die Quelltexte geprüft (`docs/audit-log.md` §14.8). | erfüllt § 62 |
| Selbständiges Werk | Datenkatalog mit eigenen Definitionen. | wahrscheinlich; Risiko: maschinenlesbare Sammlung von 267 fremden Textstellen kann als Zitatsammlung gewertet werden |
| CC-BY-Kennzeichnung | Dateien stehen pauschal unter CC BY 4.0. | **Mangel:** Ausnahme fehlt. |
| Auslandsbezug | Abruf weltweit; OCP-Zitate stammen aus Australien. | § 51 gilt nur für Deutschland; nicht geprüft |

Folge für Nachnutzende: Sie können sich für die Zitate nicht auf CC BY berufen. Wer die Zitate weitergibt, braucht einen eigenen Zitatzweck oder eine Erlaubnis des Herausgebers.

### 3.8 Aktualität der zitierten Regelwerke (Repo-Regel 2)

| Regelwerk | Stand im Repo | Aktuell am 2026-11-28 | Folge |
| --- | --- | --- | --- |
| LOINC | 2.83 | 2.83, veröffentlicht 2026-08-19 [S32] | keine |
| SNOMED CT Affiliate-Lizenz | nicht genannt | Fassung April 2023 [S1] | übernehmen |
| SNOMED CT GPS | nicht genannt | erweitert seit 2026-03-11 [S4] | Entscheidung E1; Glossar |
| UCUM-Lizenz | nicht genannt | 1.1, Juni 2024 [S9] | übernehmen |
| BfArM-Downloadbedingungen | nicht genannt | Stand 2025-08-01 [S10] | übernehmen |
| ICD-10-GM, OPS, ATC | 2026 | OPS 2027 steht beim BfArM bereit (Stand 2026-10-16); eine ICD-10-GM 2027 führt die Download-Seite nicht (laut Seite Überarbeitung im dreijährigen Turnus) [S11]; ATC 2026 ist die dort angebotene amtliche Fassung [S12] | Paket „Quellen“; Stände in `NOTICE.md` zum Jahreswechsel nachführen |
| MedDRA Data Sharing | nicht genannt | 2026-05-20 [S16] | Entscheidung E2 |
| S3-LL Lungenkarzinom | 5.1 (Juli 2026) | 5.1 als Langversion verlinkt [S18] | keine |
| CTCAE | Glossar: „v6.0 (geplant)“ (`GLOSSARY.md:86`) | v6.0 ist 2025 erschienen [S17] | Glossar korrigieren (gehört nicht zu Paket 7) |
| KDL-Paket | nicht genannt | `dvmd.kdl.r4` 2026.0.0 [S14] | nur zur Kenntnis |
| REUSE-Spezifikation | nicht genutzt | 3.3 (2024-11-14) [S35] | Abschnitt 5.7 |
| CFF | 1.2.0 | 1.2.0 (letzte Veröffentlichung 2021-08-09) [S36] | keine |

Nicht geprüft: neueste SNOMED-CT-Monatsausgabe, aktuelle MedDRA-Version, Onkopedia-Stände (Paket „Quellen“).

## 4 Eigene Lizenzierung des Repos: Ist-Stand

Stand `fda8c99`, vor der Umsetzung vom 2026-11-28 (dazu Abschnitt 5).

| Stelle | Aussage | Lücke |
| --- | --- | --- |
| `LICENSE` | Volltext CC BY 4.0, ohne Geltungsbereich | GitHub und Zenodo melden deshalb nur CC-BY-4.0 |
| `LICENSE-APACHE-2.0.txt` | Volltext Apache 2.0 | wird von GitHub nicht als zweite Lizenz gemeldet |
| `README.md:274-289` (Abschnitt „Lizenz“, „Attribution“) | Inhalte (YAML, Markdown, Glossar, Catalog): CC BY 4.0; Skripte `scripts/*.py`: Apache 2.0 | keine Aussage zu `schemas/`, `templates/`, `skills/`, `.github/`, generierten FSH-Dateien; keine Drittinhalte |
| `DISCLAIMER.md:84-90`, `:160-167` (§ 8) | Material Dritter „zu deren Bedingungen“, nennt nur INA und CraNE | Terminologien und Zitate fehlen |
| `CITATION.cff:39` | `license: CC-BY-4.0` | richtig für den Datensatz; Skripte nicht genannt |
| `iso13972_metadata.license` | `CC-BY-4.0` in 112 von 112 Elementen; Schema-Default `schemas/data-element.schema.json:371` | deckt Drittinhalte im selben Element sprachlich mit ab |
| SPDX-Köpfe | `scripts/`: 8 von 9 in `fda8c99`; `.github/scripts/`: 0 von 1 | `build-fhir-logical-models.py` im Arbeitsbaum schon ergänzt; `validate-agent-skills.py` fehlt (am 2026-11-28 ergänzt, siehe 5.4) |
| `.gitattributes` | steuert nur den Inhalt des Release-Archivs | neue Dateien (`NOTICE.md`, `REUSE.toml`, `LICENSES/`) müssen im Archiv bleiben; Kommentarzeile 16 nachführen |
| `CONTRIBUTING.md:81-82`, `templates/README.md:27` | Beiträge unter CC BY 4.0 bzw. Apache 2.0 | keine Regel zu Drittinhalten in Beiträgen |
| GitHub-API | `license.spdx_id = CC-BY-4.0` | — |

**Vorschlag Zuordnung Ordner → Lizenz** (Entscheidung E6):

| Pfad | Heute geregelt? | Vorschlag |
| --- | --- | --- |
| `elements/**` | ja (README, YAML-Feld) | CC-BY-4.0, ohne Drittinhalte |
| `catalog/**` (generiert) | ja („Catalog“) | CC-BY-4.0, ohne Drittinhalte |
| `docs/**`, Markdown im Wurzelverzeichnis, `GLOSSARY.md`, `CITATION.cff` | ja („Markdown-Dokumentation, Glossar“) | CC-BY-4.0, ohne Drittinhalte |
| `schemas/**` | nein | CC-BY-4.0 (so bereits in den Zenodo-Fassungen enthalten, dort nur `LICENSE` als Aussage) |
| `templates/**` | nein | CC-BY-4.0 |
| `skills/**` (`.claude/`, `.codex/` sind Symlinks darauf) | nein | CC-BY-4.0 |
| `.github/ISSUE_TEMPLATE/**`, `.github/*.md` | nein | CC-BY-4.0 |
| `scripts/**` | ja (`scripts/*.py`) | Apache-2.0 |
| `.github/scripts/**`, `.github/workflows/**`, `.github/CODEOWNERS` | nein | Apache-2.0 |
| `requirements.txt`, `version.txt`, `.gitignore`, `.gitattributes`, `release-please-config.json`, `.release-please-manifest.json` | nein | Apache-2.0 |
| Ausgabe von `build-fhir-logical-models.py` (`derived/`, nicht eingecheckt) | nein | CC-BY-4.0, ohne Drittinhalte |
| `CODE_OF_CONDUCT.md` | Attribution in der Datei | Contributor Covenant 2.1, angepasst |

## 5 Umsetzung

Stand 2026-11-28: 5.1 bis 5.3, 5.5, ein Kopf aus 5.4 und Punkt 1 aus 5.6 sind im Arbeitsstand umgesetzt (nicht eingecheckt). Alles andere in diesem Abschnitt ist Vorschlag. Die fertigen Texte stehen in den genannten Dateien und werden hier nicht wiederholt. Wo die Umsetzung vom vorbereiteten Textbaustein der Prüfung abweicht, steht der Grund dabei. Leitlinie für alle Abweichungen: Das Repo behauptet keine Lizenz und keine Erlaubnis, die nicht belegt ist.

### 5.1 README: Abschnitt „Lizenz und Drittinhalte“ (umgesetzt)

- Die Überschrift `## Lizenz` heißt jetzt `## Lizenz und Drittinhalte`. Die Unterabschnitte „Attribution“ und „Zitieren / Citation“ sind unverändert.
- Die beiden bisherigen Lizenzzeilen (Inhalte CC BY 4.0, Skripte Apache 2.0) sind geblieben.
- Neu: Tabelle Ordner → Lizenz mit vier Zeilen (`elements/`, `catalog/`, `docs/` mit den Markdown-Dateien im Wurzelverzeichnis, `scripts/`). Das sind die Ordner, deren Lizenz das Repo schon vorher festlegte (Abschnitt 4).
- Neu: eine Zeile „Noch nicht festgelegt (Entscheidung der Maintainer:in offen)“ für `schemas/`, `templates/`, `skills/`, `.github/`, die Konfigurationsdateien und die Ausgabe des FHIR-Generators.
- Neu: Unterabschnitt „Drittinhalte“. Er sagt, was nicht unter CC BY 4.0 steht (Codes und Anzeigetexte, wörtliche Zitate nach § 51 UrhG, Namen und Marken). Er enthält eine Tabelle je Terminologie, den LOINC-Hinweis im vorgeschriebenen Wortlaut, Markenvermerke, die enthaltenen Stände, einen Absatz „In Klärung“ und den Hinweis zu Messinstrumenten.
- `NOTICE.md` steht zusätzlich in der Artefakttabelle „Aggregierte Sichten“.

| Textbaustein der Prüfung | Umgesetzt | Grund |
| --- | --- | --- |
| Lizenztabelle auch für `schemas/`, `templates/`, `skills/`, `.github/`, Konfigurationsdateien, `derived/` | nur die vier schon geregelten Ordner; der Rest als „noch nicht festgelegt“ | E6 ist nicht entschieden |
| SNOMED-CT-Hinweis nach Klausel 8.3.1 („used by permission“) | Vermerk ohne Erlaubnisaussage: urheberrechtlich geschützt, Rechteinhaber, Marken | E1: Lizenzstatus der TU Dresden nicht bekannt |
| kein Absatz zum offenen Status | Absatz „In Klärung“ für SNOMED CT, MedDRA, ATC, KDL, ICD-O-3, ICF | Der offene Status soll für Nachnutzende sichtbar sein |
| KDL: nur „Urheberrecht beim DVMD“ | ergänzt: veröffentlichte Nutzungsbedingungen nicht gefunden | 3.1 |
| keine Zeile zu HL7 | Zeile „HL7 FHIR“ und Markenvermerk | Auftrag nennt HL7; Quelle [S29] |
| Stände ohne KDL, ICD-O-3, ICF, MedDRA | Satz: Für diese nennt der Katalog keinen Ausgabestand | Hinweis der Prüfung zur Übernahme |

Später im README nachzuführen:

- Stände der Terminologien bei jedem Prüflauf (Quelle: Zeile „MII TermServ“ unter „Klinische Quellen“).
- Nach E1: SNOMED-CT-Hinweis nach Klausel 8.3.1 einsetzen, wenn die Affiliate-Lizenz feststeht.
- Nach E2: MedDRA-Zeile und Markenvermerk streichen, falls die drei Codings entfallen.
- Nach E4: Satz zu den ICF-Anzeigetexten streichen.
- Nach E6: Tabelle Ordner → Lizenz erweitern, Zeile „noch nicht festgelegt“ streichen.
- Mit REUSE (5.7): Satz „Die Zuordnung je Datei steht maschinenlesbar in `REUSE.toml`“ ergänzen.

### 5.2 DISCLAIMER.md: § 8 in beiden Sprachfassungen (umgesetzt)

- § 8 nennt jetzt in beiden Fassungen, was CC BY 4.0 nicht abdeckt: Codes und Anzeigetexte fremder Terminologien, wörtliche Zitate (§ 51 UrhG), Namen und Marken.
- Er sagt, dass Nachnutzende die nötigen Lizenzen selbst halten müssen, und verweist auf `NOTICE.md`.
- Der Verweis auf den README-Abschnitt lautet jetzt „Lizenz und Drittinhalte“.
- Zusätzlich zum Textbaustein: ein Absatz, dass für SNOMED CT, MedDRA, ATC, KDL, ICD-O-3 und ICF die Grundlage der Veröffentlichung noch geklärt wird und das Repo dafür keine Lizenz und keine Erlaubnis behauptet.
- Die Datei bleibt ein Entwurf, den das Justiziariat noch freigibt. Die neuen Absätze dort mit vorlegen.

### 5.3 Neue Datei `NOTICE.md` im Wurzelverzeichnis (umgesetzt)

Eine `NOTICE`-Datei ist der übliche Ort für Hinweise, die mit dem Werk weitergegeben werden müssen (Apache-2.0 kennt sie in Abschnitt 4 d, `LICENSE-APACHE-2.0.txt`). Die Endung `.md` sorgt für lesbare Darstellung auf GitHub. Die Datei bleibt im Release-Archiv (kein `export-ignore`).

Aufbau: Kopf mit Stand und Entwurfsvermerk; eigene Inhalte; 1 Terminologien (SNOMED CT, LOINC, ICD-10-GM und OPS, ICD-O-3, ICF, ATC, KDL, MedDRA, UCUM, HL7 FHIR); 2 wörtliche Zitate; 3 Messinstrumente; 4 weitere Übernahmen. Je Rechteinhaber stehen: Vermerk oder Hinweistext, was der Katalog enthält, Bedingungen für die Weiterverwendung, offener Status („In Klärung“), Quellenadressen mit Lesedatum 2026-11-28.

| Textbaustein der Prüfung | Umgesetzt | Grund |
| --- | --- | --- |
| Zeile „Copyright 2026 Technische Universität Dresden, Forschungsgruppe Digital Health“ | Kopf mit der Namensnennung aus dem README, ohne das Wort „Copyright“ | E5 offen; kein neuer Urhebervermerk ohne Entscheidung |
| SNOMED-CT-Hinweis nach Klausel 8.3.1 | nicht gesetzt; stattdessen Vermerk und „In Klärung“ | E1 |
| ICD-10-GM und OPS: „Codes und Titel sind unverändert übernommen“ | „Die Anzeigetexte wurden mit dem Terminologieserver der Medizininformatik-Initiative abgeglichen“ | Die Aussage „unverändert“ war nicht erneut geprüft |
| ICF ohne Hinweis auf Abweichungen | „In Klärung“: drei von vier Anzeigetexten weichen vom amtlichen Titel ab | 3.5, E4 |
| ATC: nur Quellenangabe und Genehmigungspflicht | zusätzlich: Das Repo beruft sich auf keine Genehmigung | E12 |
| MedDRA: Pflichtsatz und Subskriptionshinweis | zusätzlich Bedingungen (keine Weitergabe, Beispiele unter 1 000 Begriffen, KI-Klausel) und „In Klärung“ | E2 |
| Quelltabelle der Zitate mit „alle Rechte vorbehalten“ | belegter Wortlaut der Herausgeber; BMG, G-BA und AWMF 076-006: „Bedingungen nicht geprüft“ | Kein Vermerk ohne Beleg |
| keine Quellenadressen | je Rechteinhaber Adressen und Lesedatum | Auftrag |
| LOINC ohne Hinweis auf Lücken | Satz „Offen“: einzelne LOINC-Codes in Hinweistexten ohne LOINC-Namen | 3.3 |
| keine Abschnitte zu HL7 FHIR, CTCAE und Profilen | ergänzt | Vollständigkeit; Quellen [S29], [S17], [S44] |

Weiter zu prüfen:

- ICD-10-GM und OPS: Die Quellenangabe ist eine Kurzform der Angaben im Anhang der Downloadbedingungen, kein vollständiger Abdruck. Das Justiziariat soll sagen, ob die Kurzform genügt.
- Zitierweisen der übrigen S3-Leitlinien: jeweils aus Kap. „Zitierweise“ der Langversion übernehmen (nur für Lungenkarzinom 5.1 geprüft).
- Urheberzeile: E5. SNOMED-CT-Hinweis: E1. Lizenz der Erhebungsbeiträge: E9.
- Stände in `NOTICE.md` zum Jahreswechsel und bei jedem Prüflauf nachführen (LOINC kündigt für 2027 monatliche Ausgaben an).

### 5.4 SPDX-Köpfe

| Datei | Stand `fda8c99` | Änderung | Stand 2026-11-28 |
| --- | --- | --- | --- |
| `.github/scripts/validate-agent-skills.py` | kein Kopf | nach Zeile 1 (`#!/usr/bin/env python3`): `# SPDX-License-Identifier: Apache-2.0` | **umgesetzt** |
| `scripts/build-fhir-logical-models.py` | kein Kopf | dieselbe Zeile nach Zeile 1 | im Arbeitsstand schon vorhanden (anderer Arbeitsschritt) |
| `scripts/_codesystems.py` (neu im Arbeitsstand) | — | Kopf vorhanden | — |
| `.github/workflows/*.yml` (6 Dateien) | kein Kopf | optional als erste Zeile: `# SPDX-License-Identifier: Apache-2.0` | offen (hängt an E6) |
| `schemas/TEMPLATE.element.yaml` | kein Kopf | optional als erste Zeile: `# SPDX-License-Identifier: CC-BY-4.0` | offen (hängt an E6; Datei unter `schemas/`) |
| `schemas/data-element.schema.json` | kein Kopf (JSON kennt keine Kommentare) | nur über `REUSE.toml` abdecken. Ein Schlüssel `"$comment"` wäre möglich, ist aber eine Schemaänderung und braucht Zustimmung nach Regel 1 | offen |
| `elements/**/*.yaml` | Feld `iso13972_metadata.license` | keine Kopfzeilen einfügen (112 Dateiänderungen ohne Nutzen); über `REUSE.toml` abdecken | — |

Wenn REUSE eingeführt wird (5.7), braucht jede Datei zusätzlich eine Urheberangabe. Dann in allen Python-Dateien unter `scripts/` und `.github/scripts/` (10 in `fda8c99`, 11 im Arbeitsstand) direkt über der Lizenzzeile ergänzen (Wortlaut nach E5):

```python
# SPDX-FileCopyrightText: 2026 Technische Universität Dresden, Forschungsgruppe Digital Health
# SPDX-License-Identifier: Apache-2.0
```

Danach `docs/go-public-checklist.md:19` anpassen: „Skripte unter `scripts/` und `.github/scripts/` tragen `SPDX-License-Identifier: Apache-2.0`“.

### 5.5 CITATION.cff (umgesetzt)

**Keine Liste eintragen.** Der CFF-Leitfaden zu Version 1.2.0 sagt zum Schlüssel `license`: „When there are multiple licenses, it is assumed their relationship is OR, not AND.“ [S36] `license: [CC-BY-4.0, Apache-2.0]` hieße also: Das zitierte Werk steht wahlweise unter CC BY 4.0 oder Apache 2.0. Das ist nicht gemeint. Wie Zenodo eine Liste verarbeitet, ist nicht dokumentiert (nicht bestätigt) [S37].

Umgesetzt: Die Zeile `license: CC-BY-4.0` bleibt. Davor stehen drei Kommentarzeilen:

```yaml
# Lizenz des zitierten Werks (Datensatz). Bewusst ein Einzelwert: CFF 1.2.0 liest eine Liste als
# ODER (Wahlrecht), nicht als Aufteilung. Die Python-Skripte stehen unter Apache-2.0, Drittinhalte
# unter den Bedingungen ihrer Rechteinhaber (README „Lizenz und Drittinhalte“, NOTICE.md).
license: CC-BY-4.0
```

Die zweite Lizenz gehört in README, `NOTICE.md` und später `REUSE.toml`. Zenodo kann je Datensatz mehrere Lizenzen führen; die Hilfe sieht das für Dateien unter verschiedenen Lizenzen ausdrücklich vor [S40]. Dort also beide Lizenzen im Feld „Licenses“ eintragen (Paket 8). Ob die GitHub-Anbindung das aus `CITATION.cff` oder `.zenodo.json` übernimmt, ist nicht dokumentiert (nicht bestätigt). Hinweis: Liegt eine `.zenodo.json` im Repo, ignoriert Zenodo die `CITATION.cff` vollständig [S37].

### 5.6 Kleinere Folgeänderungen

1. **`.gitattributes`, Kommentarliste der Archivdateien: umgesetzt.** `NOTICE.md` steht jetzt in der Zeile mit `README.md`, `LICENSE` und `LICENSE-APACHE-2.0.txt`. Keine neue `export-ignore`-Regel. Bei REUSE zusätzlich eine Zeile `#   REUSE.toml  LICENSES/` ergänzen.
2. **`CONTRIBUTING.md`, Abschnitt „Verhaltenskodex & Lizenz“** (offen): Wenn E6 angenommen wird, in Zeile 81–82 die Angabe „(Skripte unter `scripts/`)“ an die neue Zuordnung anpassen, zum Beispiel „(Skripte und CI-Konfiguration, siehe README „Lizenz und Drittinhalte“)“. Außerdem einen Absatz anfügen:

   ```markdown
   **Drittinhalte in Beiträgen:** Codes fremder Terminologien nur mit dem unveränderten amtlichen
   Anzeigetext eintragen (LOINC: Long Common Name; SNOMED CT: englische Bezeichnung der
   International Edition; keine eigenen Übersetzungen). Zitate aus Quellen kurz halten (höchstens
   300 Zeichen), Auslassungen mit „…" kennzeichnen und die Fundstelle angeben. Keine
   Fragebogentexte (Items), keine Abbildungen und keine Tabellen aus fremden Quellen übernehmen.
   ```

   Das ist eine Änderung der Beitragsregeln und braucht die Freigabe der Maintainer:in.
3. **`schemas/data-element.schema.json:371`**, Beschreibung ergänzen (offen; Schemaänderung, braucht Zustimmung nach Regel 1): `"license": { "type": "string", "default": "CC-BY-4.0", "description": "Lizenz der eigenen Inhalte des Elements (SPDX-Kennung). Gilt nicht für Codes und Anzeigetexte fremder Terminologien und nicht für wörtliche Zitate, siehe NOTICE.md." }`
4. **Generator `scripts/build-fhir-logical-models.py`** (offen): In die erzeugte `README.md` und als Kommentarkopf jeder FSH-Datei einen Verweis auf `NOTICE.md` schreiben; den LOINC-Hinweis in die erzeugte README übernehmen, den SNOMED-CT-Hinweis nach E1. Wenn der Generator später ValueSets mit fremden Codes erzeugt: `^copyright` je ValueSet setzen. Code-Änderung, Abstimmung mit Paket 5.
5. **`catalog/`** (offen): Im Arbeitsstand liegt neu `catalog/codings.csv` (alle 434 Codings). Eine CSV kann keinen Hinweis tragen. Deshalb in `catalog/statistics.md` oder einer `catalog/README.md` einen Satz mit Verweis auf `NOTICE.md` erzeugen lassen (Abstimmung mit Paket 2).
6. **`docs/methodology.md:187`** („CTCAE/MedDRA-Lizenz-Restriktionen“, offen): Verweis auf `NOTICE.md` ergänzen.
7. **`docs/go-public-checklist.md:20`** (offen): Der Punkt nennt den README-Abschnitt noch „Lizenz“. Auf „Lizenz und Drittinhalte“ anpassen und einen Punkt „`NOTICE.md` vorhanden und aktuell“ ergänzen.
8. **Zenodo (Paket 8, offen):** LOINC-Hinweis und Verweis auf `NOTICE.md` in die Beschreibung des Datensatzes aufnehmen. Für die bereits archivierten Fassungen `v0.1.0-rc.1` und `-rc.2` lässt sich die Beschreibung nachträglich ergänzen, die Dateien nicht [S41] (Entscheidung E10).
9. **Audit-Log (Regel 3, offen):** ein Eintrag „Lizenzen und Drittinhalte“ mit: betroffene Dateien (Kurzfassung), Änderungstyp (Doku, Lizenzhinweise, SPDX), Quellen S1–S46, Datum. Kein Element inhaltlich geändert, solange E2 und E4 offen sind.
10. **Glossar (Regel 5, offen):** neue Begriffe zur Aufnahme vorschlagen: SPDX, REUSE, Affiliate-Lizenz, MLDS, NRC (National Release Center), GPS (Global Patient Set), MSSO, WIdO, IHTSDO.

### 5.7 REUSE: lohnt es sich?

**Empfehlung: ja, als zweiter Schritt vor der nächsten zitierfähigen Version.**

| | |
| --- | --- |
| Nutzen | Zuordnung Datei → Lizenz wird maschinenlesbar und in der CI prüfbar (`reuse lint`). Eine Rechtsabteilung beim Pilotpartner kann sie ohne README-Lektüre auswerten. Löst den dritten Befund vollständig. |
| Aufwand | S bis M: `REUSE.toml` (unten), Ordner `LICENSES/` mit `CC-BY-4.0.txt` und `Apache-2.0.txt`, Urheberzeile in den Python-Dateien (10 in `fda8c99`, 11 im Arbeitsbaum), ein CI-Job. |
| Grenze | REUSE arbeitet je Datei. Drittinhalte *innerhalb* einer YAML-Datei (Zitate, fremde Codes) lassen sich nicht ausdrücken. `NOTICE.md` bleibt nötig. |
| Regeln (Spezifikation 3.3 [S35]) | Lizenztexte in `LICENSES/`, benannt nach SPDX-Kennung. Jede Datei braucht Urheber- und Lizenzangabe: per Kommentarkopf, `.license`-Begleitdatei oder `REUSE.toml`. `LICENSE*` im Wurzelverzeichnis, die `REUSE.toml` selbst, Symlinks und leere Dateien zählen nicht mit. Trifft eine Datei auf mehrere Tabellen derselben `REUSE.toml`, gilt nur die letzte. DEP5 ist abgekündigt. |
| GitHub-Anzeige | Die Wurzeldatei `LICENSE` bleibt, damit GitHub weiter CC-BY-4.0 erkennt. GitHub rät bei mehreren Lizenzen, die `LICENSE` einfach zu halten und die Aufteilung in der README zu erklären [S38]. |

Entwurf `REUSE.toml` (nicht mit `reuse lint` geprüft; das Werkzeug wurde nicht installiert). Die Gegenprüfung hat die Pfadmuster per Skript mit den 178 abzudeckenden Dateien in `fda8c99` verglichen. Nur `.github/CODEOWNERS` war nicht abgedeckt und ist unten ergänzt. Keine Datei fällt in beide Blöcke. Die fünf neuen Dateien im Arbeitsbaum sind abgedeckt:

```toml
version = 1

# Eigene Inhalte: CC BY 4.0. Drittinhalte innerhalb dieser Dateien (Codes und Anzeigetexte fremder
# Terminologien, wörtliche Zitate) sind ausgenommen, siehe NOTICE.md.
[[annotations]]
path = [
  "elements/**",
  "catalog/**",
  "docs/**",
  "schemas/**",
  "templates/**",
  "skills/**",
  "*.md",
  "CITATION.cff",
  ".github/ISSUE_TEMPLATE/**",
  ".github/*.md",
]
precedence = "aggregate"
SPDX-FileCopyrightText = "2026 Technische Universität Dresden, Forschungsgruppe Digital Health"
SPDX-License-Identifier = "CC-BY-4.0"

# Code und Konfiguration: Apache-2.0
[[annotations]]
path = [
  "scripts/**",
  ".github/scripts/**",
  ".github/workflows/**",
  ".github/CODEOWNERS",
  "requirements.txt",
  "version.txt",
  ".gitignore",
  ".gitattributes",
  "release-please-config.json",
  ".release-please-manifest.json",
]
precedence = "aggregate"
SPDX-FileCopyrightText = "2026 Technische Universität Dresden, Forschungsgruppe Digital Health"
SPDX-License-Identifier = "Apache-2.0"

# Angepasste Übernahme des Contributor Covenant 2.1. Die Lizenz des Originals war am 2026-11-28
# auf der Projektseite nicht bestätigt; vor dem Einchecken prüfen.
[[annotations]]
path = "CODE_OF_CONDUCT.md"
precedence = "override"
SPDX-FileCopyrightText = [
  "Contributor Covenant authors",
  "2026 Technische Universität Dresden, Forschungsgruppe Digital Health",
]
SPDX-License-Identifier = "CC-BY-4.0"
```

Schritte: (1) `REUSE.toml` anlegen, (2) `LICENSES/CC-BY-4.0.txt` und `LICENSES/Apache-2.0.txt` anlegen (Kopien der vorhandenen Texte), (3) `reuse lint` lokal laufen lassen und Lücken schließen, (4) CI-Job ergänzen, (5) README-Abschnitt „Lizenz und Drittinhalte“ um einen Satz ergänzen: „Die Zuordnung je Datei steht maschinenlesbar in `REUSE.toml`.“

## 6 Was nicht geprüft oder nicht bestätigt ist

- Lizenzstatus der TU Dresden für SNOMED CT (Affiliate) und MedDRA (Subskription).
- Übereinstimmung der 208 SNOMED-CT-Anzeigetexte mit FSN oder Vorzugsbezeichnung der GPS-Datei.
- Amtliche deutsche Titel der 11 ICD-O-3-Codes an der BfArM-Quelle (im Repo mit dem MII TermServ abgeglichen). Die 4 ICF-Titel sind in der Gegenprüfung geprüft (3.5).
- Lizenz- oder Nutzungsbedingungen der KDL (nur Urheberangabe DVMD e. V. gefunden).
- Ob die Genehmigungspflicht im Impressum der amtlichen ATC-Fassung auch einzelne Codes mit Wirkstoffnamen erfasst (E12).
- Bedingungen von BMG (AG-LONKO-Papiere), G-BA, AWMF-Register, KBV (MIO) und basisdatensatz.de.
- Bedingungen für HADS, ESAS-r, IPOS/POS, MIDOS 2, Zarit Burden Interview, CAREPAL, Häusliche Pflegeskala.
- Lizenz des Contributor Covenant für den Text des Verhaltenskodex (die Seite zu Version 2.1 und das Projekt-Repository nennen keine).
- Verhalten von Zenodo bei einer Lizenzliste in `CITATION.cff`.
- Zitierweisen der S3-Leitlinien außer Lungenkarzinom 5.1.
- Zulässigkeit der Zitate nach ausländischem Recht.
- Ob die Beitragenden der beiden Erhebungsmappen der Veröffentlichung ihrer Formulierungen unter CC BY 4.0 nachweisbar zugestimmt haben (Hinweis steht in `templates/README.md:27`).
- Der `REUSE.toml`-Entwurf ist nicht mit dem Werkzeug geprüft.
- Ob einzelne Codes mit Kurzbezeichnung überhaupt Urheberrechtsschutz genießen, und ob die Entnahme von 3 bis 173 Einträgen aus einer Terminologie ein nach Art oder Umfang wesentlicher Teil einer Datenbank ist (§ 87b Abs. 1 UrhG [S46]). Für KDL, MedDRA und ATC ist das die Kernfrage. Sie gehört zum Justiziariat.
- Ob die Empfehlungsliste von Klein et al. (Abb. 2 bzw. Anhang 2; daraus stammen mehrere der 15 Zitate) von der CC-BY-Lizenz des Artikels mit erfasst ist. Die Lizenz ist über Crossref für den Artikel belegt; die Artikelseite ließ sich in der Gegenprüfung nicht abrufen (nicht bestätigt).
- Jahresfassungen 2027 der BfArM-Klassifikationen (Paket „Quellen“).
- Die Zählung „50 Paare“ in 2.1 und die Fundstellenzahlen im Freitext sind Näherungen.

## 7 Entscheidungen für Maintainer:in und Justiziariat

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Worauf stützt sich die Veröffentlichung der SNOMED-CT-Codes mit englischen Bezeichnungen, auch außerhalb der Mitgliedsländer? | (a) Affiliate-Lizenz der TU Dresden klären bzw. über MLDS beantragen und Hinweis nach Klausel 8.3.1 setzen; (b) zusätzlich auf das Global Patient Set (CC BY-ND 4.0) stützen, nach Abgleich der 173 Codes mit der GPS-Datei; (c) Anzeigetexte entfernen und nur Codes führen | (a) und (b). (c) nur, wenn das Justiziariat beides ablehnt. Wer zuständig ist: Maintainer:in klärt den Lizenzstatus, Justiziariat bewertet (b). |
| E2 | Bleiben die 3 MedDRA-Codings mit Anzeigetext (`adverseEventCtcae`)? | (a) behalten, mit ICH-Pflichtsatz und Markenhinweis; (b) `display` entfernen, Codes behalten; (c) Codings entfernen und nur auf CTCAE und das MII-ValueSet verweisen | (a), bis das Justiziariat entschieden hat; parallel klären, ob die TU Dresden eine (für Hochschulen kostenfreie) MedDRA-Subskription hat. Wegen der KI-Klausel der MSSO ausdrücklich vorlegen. Elementänderung nur mit Zustimmung (Regel 1). |
| E3 | Wie werden die 267 Zitate aus geschützten Quellen abgesichert? | (a) als Zitate nach § 51 UrhG belassen, Ausnahme von CC BY erklären; (b) zusätzlich schriftliche Erlaubnis beim OL-Office und bei der DGHO einholen; (c) Zitate kürzen oder durch Paraphrase plus Fundstelle ersetzen | (a) sofort, (b) anfragen. (c) nur bei Ablehnung. Dazu die Regel „höchstens 300 Zeichen je Zitat“ festschreiben. Das eine Zitat aus dem EORTC Scoring Manual in die Klärung einbeziehen: Das Manual sieht Erlaubnisanfragen auch für Zitate vor [S45]. |
| E4 | Drei ICF-Anzeigetexte weichen vom amtlichen Titel ab: `functionalStatus` d4 und d5 (eigener Zusatz), `dyspneaIntensityNrs` b440 („Funktionen der Atmung“ statt „Atmungsfunktionen“) [S42] | (a) auf den amtlichen Titel zurückführen („Mobilität“, „Selbstversorgung“, „Atmungsfunktionen“), den Zusatz nach `value_set.notes` verschieben; (b) belassen | (a), elementweise mit Zustimmung (Regel 1). Betrifft 2 Elemente und 3 Codings. b280 „Schmerz“ stimmt. |
| E5 | Wer steht in der Urheberzeile (`NOTICE.md`, SPDX)? | (a) „Technische Universität Dresden, Forschungsgruppe Digital Health“; (b) nur „Technische Universität Dresden“; (c) „MiHUB Konsortium AP8“ wie im Feld `publisher` der YAMLs | (a), vom Justiziariat bestätigen lassen. |
| E6 | Lizenz für bisher ungeregelte Ordner | (a) `schemas/`, `templates/`, `skills/`, Issue-Vorlagen: CC-BY-4.0; `.github/scripts/`, `.github/workflows/`, Konfigurationsdateien: Apache-2.0; (b) Schema zusätzlich wahlweise unter Apache-2.0 anbieten, damit es leichter in Software eingebunden wird; (c) alles Technische unter Apache-2.0 | (a). (b) später entscheiden, wenn ein Pilotpartner danach fragt. |
| E7 | `CITATION.cff`: Liste oder Einzelwert? | (a) `license: CC-BY-4.0` belassen, Kommentar ergänzen; (b) Liste `[CC-BY-4.0, Apache-2.0]` | (a). Eine Liste bedeutet in CFF 1.2.0 „oder“. |
| E8 | REUSE einführen? | (a) jetzt zusammen mit den Hinweisen; (b) als zweiter Schritt vor der nächsten zitierfähigen Version; (c) nicht | (b). |
| E9 | KDL (58 Codings) und Erhebungsbeiträge (56 Textstellen) | (a) mit Quellenangabe behalten und beim DVMD die Bedingungen erfragen; Zustimmung der Beitragenden im Audit-Log festhalten; (b) ohne Rückfrage behalten | (a). |
| E10 | Bereits archivierte Zenodo-Fassungen (`rc.1`, `rc.2`) ohne Hinweise | (a) Beschreibung der Zenodo-Einträge um LOINC-Hinweis und Verweis auf Drittinhalte ergänzen; (b) unverändert lassen | (a), zusammen mit Paket 8. |
| E11 | ICD-O-3 und ICF: deutsche Fassungen sind nach WHO-Vorgabe nur für Deutschland bestimmt, das Repo ist weltweit abrufbar | (a) mit Hinweis behalten; (b) Anzeigetexte entfernen, nur Codes führen | (a); Justiziariat bestätigen lassen (15 Codings). |
| E12 | ATC: Die amtliche deutsche Fassung verlangt laut Impressum für Vervielfältigung und Verbreitung, auch von Teilen, die Genehmigung des AOK-Bundesverbandes [S43]. Der Katalog führt 11 Codes mit Bezeichnung (`systemicTherapyRegimen`: 10 Wirkstoffnamen; `opioidDailyOmme`: „OPIOIDE“) | (a) mit Quellenangabe behalten und vom Justiziariat bewerten lassen; (b) Genehmigung beim WIdO bzw. AOK-Bundesverband anfragen; (c) `display` entfernen, nur Codes führen | (a), bei Zweifel zusätzlich (b). Die Menge ist klein, die Bezeichnungen sind fast nur Wirkstoffnamen. (c) wäre eine Elementänderung und braucht Zustimmung (Regel 1). |

**Stand nach der Umsetzung vom 2026-11-28:** E7 ist umgesetzt (Option a). Zu E1, E2, E3, E11 und E12 stehen die Hinweise und der Vermerk „in Klärung“ in README und `NOTICE.md`; die Entscheidungen selbst sind offen. Bei E1 ist der Hinweistext nach Klausel 8.3.1 bewusst nicht gesetzt. E4, E5, E6, E8, E9 und E10 sind offen. Kein Element wurde geändert.

## 8 Quellen

Alle abgerufen am 2026-11-28. Seiten mit Zugriffsschutz (loinc.org, snomed.org, meddra.org, nccn.org, qol.eortc.org) wurden im Browser gelesen, PDF-Dateien im Volltext. S39 bis S46 hat die Gegenprüfung ergänzt (Abruf ebenfalls 2026-11-28).

| Nr. | Quelle |
| --- | --- |
| S1 | SNOMED CT Affiliate License Agreement, „Version updated: April 2023“: https://www.snomed.org/_files/ugd/b17a0e_eb9ad064a1774ccaa7e53000b108afd5.pdf (verlinkt von S2) |
| S2 | SNOMED International, Get SNOMED CT: https://www.snomed.org/get-snomed ; Licensing: https://www.snomed.org/licensing |
| S3 | SNOMED International, Global Patient Set: https://www.snomed.org/gps ; FAQ „How is the GPS licensed?“: https://ihtsdo.freshdesk.com/support/solutions/articles/4000146025-how-is-the-gps-licensed- |
| S4 | SNOMED International, Meldung vom 2026-03-11: https://www.snomed.org/news/snomed-international-significantly-expands-the-scope-of-the-global-patient-set |
| S5 | BfArM, SNOMED-CT-Lizenz: https://www.bfarm.de/DE/Kodiersysteme/Terminologien/SNOMED-CT/Lizenz/_node.html |
| S6 | BfArM, FAQ Lizenzvergabe: https://www.bfarm.de/DE/Kodiersysteme/_FAQ/SNOMED-CT/SNOMED-CT-Lizenzvergabe/faq-liste.html |
| S7 | LOINC, Copyright Notice and License: https://loinc.org/license/ (Weiterleitung auf https://loinc.org/kb/license) |
| S8 | LOINC-Detailseiten: https://loinc.org/44261-6/ , https://loinc.org/89209-1/ , https://loinc.org/96761-2/ (und die übrigen 52 Codes nach demselben Muster) |
| S9 | UCUM Copyright Notice and License, Version 1.1, Juni 2024: https://ucum.org/license ; Text: https://github.com/ucum-org/ucum/blob/main/LICENSE.md |
| S10 | BfArM, Downloadbedingungen für ICD-10-GM, OPS, ICD-10-WHO, Alpha-ID-SE, ICD-O-3 und ICF, Stand 2025-08-01: https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/downloadbedingungen_20250801.pdf?__blob=publicationFile |
| S11 | BfArM, Downloads: https://www.bfarm.de/DE/Kodiersysteme/Services/Downloads/_node.html |
| S12 | BfArM, ATC: https://www.bfarm.de/DE/Kodiersysteme/Klassifikationen/ATC/_node.html |
| S13 | WHO Collaborating Centre for Drug Statistics Methodology, Copyright Disclaimer: https://atcddd.fhi.no/copyright_disclaimer/ |
| S14 | KDL auf Simplifier: https://simplifier.net/kdl ; Paketliste: https://packages.simplifier.net/dvmd.kdl.r4 |
| S15 | MedDRA, Terms & Conditions: https://www.meddra.org/node/2773 |
| S16 | MSSO, Statement on MedDRA Data Sharing, 2026-05-20, Dok. 001418: https://files.meddra.org/www/Website%20Files/Welcome%20Pages/001418%20Statement%20on%20MedDRA%20Data%20Sharing.pdf |
| S17 | NCI, CTCAE: https://dctd.cancer.gov/research/ctep-trials/for-sites/adverse-events |
| S18 | S3-Leitlinie Lungenkarzinom, Langversion 5.1, Juli 2026, Kap. 1.5 und 1.7: https://www.leitlinienprogramm-onkologie.de/fileadmin/user_upload/Downloads/Leitlinien/Lungenkarzinom/Version_5/S3_LL_Lungenkarzinom_Langversion_5.1.pdf ; Übersicht: https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom |
| S19 | Leitlinienprogramm Onkologie, Impressum: https://www.leitlinienprogramm-onkologie.de/impressum |
| S20 | Onkopedia, Nutzungsbedingungen: https://www.onkopedia.com/de/hinweise/nutzungsbedingungen |
| S21 | Optimal care pathway for people with lung cancer, 2nd edition (Update 07/2025), Impressumsseite: https://www.cancer.org.au/assets/pdf/lung-cancer-2nd-edition |
| S22 | Crossref-Metadaten zu doi:10.1007/s00761-025-01867-1 (Lizenzeintrag CC BY 4.0): https://api.crossref.org/works/10.1007/s00761-025-01867-1 |
| S23 | RKI, Epidemiologisches Bulletin 4/2026, Impressum („Creative Commons Namensnennung 4.0 International“): https://www.rki.de/DE/Aktuelles/Publikationen/Epidemiologisches-Bulletin/2026/04_26.pdf?__blob=publicationFile |
| S24 | EORTC Quality of Life, FAQ: https://qol.eortc.org/faq/ |
| S25 | NCCN, Permission to Cite or Use NCCN Content: https://www.nccn.org/guidelines/permission-to-cite-or-use-nccn-content |
| S26 | PHQ Screeners, Terms: https://www.phqscreeners.com/terms |
| S27 | ECOG-ACRIN, ECOG Performance Status Scale: https://ecog-acrin.org/resources/ecog-performance-status/ |
| S28 | GitHub-Metadaten: https://github.com/medizininformatik-initiative/kerndatensatzmodul-prozedur , https://github.com/medizininformatik-initiative/kerndatensatzmodul-fall (CC-BY-4.0), https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie (`package.json`: CC0-1.0), https://github.com/HL7/fhir-mCODE-ig (`sushi-config.yaml`: CC0-1.0), https://github.com/gematik/spec-ISiK-Basismodul , https://github.com/gematik/epa-medication (Apache-2.0) |
| S29 | HL7 FHIR R4, License: https://www.hl7.org/fhir/R4/license.html |
| S30 | Contributor Covenant 2.1: https://www.contributor-covenant.org/version/2/1/code_of_conduct/ |
| S31 | Creative Commons, FAQ (Auszüge aus ND-Werken; Kennzeichnung von Drittinhalten): https://creativecommons.org/faq/ |
| S32 | LOINC, Downloads (Version 2.83): https://loinc.org/downloads/ |
| S33 | MedDRA, Subscription Process: https://www.meddra.org/subscription/process |
| S34 | UrhG § 5, § 51, § 62, § 63: https://www.gesetze-im-internet.de/urhg/__5.html , https://www.gesetze-im-internet.de/urhg/__51.html , https://www.gesetze-im-internet.de/urhg/__62.html , https://www.gesetze-im-internet.de/urhg/__63.html |
| S35 | REUSE Specification 3.3 (2024-11-14): https://reuse.software/spec-3.3/ |
| S36 | Citation File Format 1.2.0, Schema Guide, Schlüssel `license`: https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md |
| S37 | Zenodo, CITATION.cff: https://help.zenodo.org/docs/github/describe-software/citation-file/ |
| S38 | GitHub Docs, Licensing a repository: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| S39 | LOINC-Abgleich über zwei weitere Dienste: NLM Clinical Tables, LOINC-Suche (Felder `LONG_COMMON_NAME`, `EXTERNAL_COPYRIGHT_NOTICE`): `https://clinicaltables.nlm.nih.gov/api/loinc_items/v3/search` ; HL7-Terminologieserver, `$lookup` für `http://loinc.org` (meldet LOINC 2.83): `https://tx.fhir.org/r4/CodeSystem/$lookup` |
| S40 | Zenodo-Hilfe, Licenses (mehrere Lizenzen je Datensatz): https://help.zenodo.org/docs/deposit/describe-records/licenses/ |
| S41 | Zenodo-Hilfe, Manage records (Metadaten jederzeit änderbar, Dateien nach der Veröffentlichung nur über den Support): https://help.zenodo.org/docs/deposit/manage-records/ |
| S42 | BfArM, ICF Version 2005, Online-Fassung: https://klassifikationen.bfarm.de/icf/icfhtml2005/index.htm (Kapitel d4, d5), https://klassifikationen.bfarm.de/icf/icfhtml2005/block-b440-b449.htm , https://klassifikationen.bfarm.de/icf/icfhtml2005/block-b280-b289.htm |
| S43 | BfArM und WIdO, Anatomisch-therapeutisch-chemische Klassifikation mit Tagesdosen, Amtliche Fassung des ATC-Index mit DDD-Angaben für Deutschland im Jahr 2026, Deckblatt und Impressum (PDF-Seiten 1 bis 3): https://www.bfarm.de/SharedDocs/Downloads/DE/Kodiersysteme/ATC/atc-ddd-amtlich-2026.pdf?__blob=publicationFile |
| S44 | NCI, Reuse of NCI Information: https://www.cancer.gov/policies/copyright-reuse |
| S45 | EORTC QLQ-C30 Scoring Manual, 3. Auflage 2001, Rechtevermerk auf den ersten Seiten: https://www.eortc.org/app/uploads/sites/2/2018/02/SCmanual.pdf |
| S46 | UrhG § 87b: https://www.gesetze-im-internet.de/urhg/__87b.html (§ 63 Abs. 2: siehe S34) |

## 9 Änderungen der Gegenprüfung

Gegengeprüft am 2026-11-28 von einem zweiten KI-Agenten, keiner Person. Keine Rechtsberatung.

**Vorgehen:** Alle Quellen S1 bis S38 erneut geöffnet. Ausnahmen: Bei S2 wurde die Unterseite „Licensing“ nur auf Erreichbarkeit geprüft; bei S22 nur die Crossref-Metadaten, nicht die Artikelseite; bei S8 fünf der 55 Detailseiten im Browser, die übrigen über S39. Im Volltext gelesen: SNOMED-CT-Affiliate-Lizenz, LOINC-Lizenz, UCUM-Lizenz, MedDRA-Bedingungen und Data-Sharing-Erklärung, BfArM-Downloadbedingungen, S3-Leitlinie Kap. 1.5 und 1.7, OCP S. 4, UrhG §§ 5, 51, 62, 63. Repo-Zahlen mit eigenem Skript für `fda8c99` und den Arbeitsbaum nachgerechnet. Alle 55 LOINC-Codes über zwei andere Dienste abgeglichen. Das Werkzeug `reuse` wurde nicht installiert.

**Bestätigt ohne Änderung:** die Hinweistexte von LOINC und SNOMED CT (wörtlich); die Klauseln 2.1.3, 2.1.5, 2.4, 8.3, 9.3 und Anhang B Nr. 4.1 der Affiliate-Lizenz; die BfArM-Angaben zur SNOMED-Lizenz; Umfang, Lizenz und Datum des Global Patient Set; MedDRA (Nr. 2 der Bedingungen, Erklärung vom 2026-05-20); die BfArM-Downloadbedingungen; UCUM 1.1; die Bedingungen des WHO-Zentrums zu ATC; S3-Leitlinie, Onkopedia, OCP; die UrhG-Wortlaute; Crossref und RKI; EORTC, NCCN, ECOG; CFF, Zenodo, REUSE 3.3; CTCAE v6.0; die Lizenzen der Profil-Repositorien; die CC-FAQ; die Zählungen der Codings und Zitate bis auf ein Zeichen; die drei Drittvermerke in LOINC; LOINC 2.83.

**Geändert:**

| Nr. | Stelle | Änderung | Grund |
| --- | --- | --- | --- |
| 1 | 3.1, 3.5, 5.1, 5.3, 6, neue Entscheidung E12 | ATC: Die Aussage, für die amtliche deutsche Fassung gebe es keine eigenen Bedingungen, ist ersetzt. Titel der Quelle im `NOTICE.md`-Baustein korrigiert. | Das Impressum der Fassung 2026 nennt Urheberrecht des WIdO und eine Genehmigungspflicht des AOK-Bundesverbandes [S43]. Die BfArM-Webseite nennt tatsächlich nichts. |
| 2 | Kurzfassung 5, 3.1, 3.5, 6, E4 | ICF: aus „vermutlich eigener Zusatz, nicht bestätigt“ wird ein belegter Befund. Drei von vier Anzeigetexten weichen ab, auch b440. | Amtliche Titel an der BfArM-Online-Fassung geprüft [S42]. Die Seiten sind erreichbar. |
| 3 | 5.1, 5.2, 5.3 | Satz „Einsatz eines Instruments braucht die Erlaubnis“ abgeschwächt. | Widerspruch zur eigenen Tabelle 3.1: PHQ-9 braucht laut Vermerk keine Erlaubnis, ECOG ist gemeinfrei. |
| 4 | 4, 5.7 | `REUSE.toml`: `.github/CODEOWNERS` ergänzt; Regeln präzisiert. | Pfadabgleich per Skript: einzige nicht abgedeckte Datei. Ohne die Ergänzung hätte sie keine Lizenzangabe gehabt. |
| 5 | Kurzfassung 7, 5.5 | Zenodo: zweite Lizenz gehört in das Feld „Licenses“, nicht in ein Freitextfeld. | Zenodo sieht mehrere Lizenzen je Datensatz vor [S40]. |
| 6 | 3.7 | § 63 Abs. 2 Satz 2 UrhG ergänzt (Urheberangabe bei Online-Bereitstellung). | Der Katalog wird öffentlich wiedergegeben, nicht nur vervielfältigt [S34]. |
| 7 | 2.1, 2.2 | Zeichenzahlen um je 1 korrigiert (67 187; 62 809; 5 827). Fundstellen im Freitext und in `docs/reviews/` neu gezählt; „103“, „26“ und „50“ nicht reproduziert. | Eigene Zählung. Die Kernzahlen (434, 403, 339, 267, 16, 56, Median 213, Maximum 493) stimmen. |
| 8 | 3.6 | MedDRA-Codes: „stammen aus“ ersetzt durch „geprüft gegen“. | So steht es in `adverseEventCtcae.yaml:27`. |
| 9 | 5.3 | Quelltabelle: „alle Rechte vorbehalten“ bei OCP und S3-LL Tabakentwöhnung ersetzt. UCUM-Link aktualisiert. Prüfliste vor der Übernahme erweitert. | Vermerk nicht belegt. Baustein zu ICD-10-GM/OPS ist eine Kurzform, kein Wortlaut des Anhangs. |
| 10 | 3.1 | Zeilen CTCAE, EORTC, PHQ-9, Contributor Covenant präzisiert. | NCI-Regel zur Weiterverwendung [S44]; Rechtevermerk im Scoring Manual [S45]; Herkunft des PHQ-Wortlauts; Projektseite und Repository ohne Lizenzangabe für den Text. |
| 11 | 5.4 | `$comment` im JSON-Schema nicht mehr empfohlen. | Schemaänderung, braucht Zustimmung (Regel 1); `REUSE.toml` genügt. |
| 12 | 3.3, 3.5, 3.8 | LOINC-Datum 2026-08-19 und angekündigter Monatsrhythmus ergänzt; OPS 2027 vermerkt; Nr. 4 d und ICF-Nutzungsvorgabe der Downloadbedingungen ergänzt. | Download-Seiten von LOINC und BfArM [S32], [S11]; Volltext [S10]. |
| 13 | Kopf der Arbeitsfassung | Angabe zum Umfang des Arbeitsstands berichtigt (entfällt in dieser Fassung). | Die Lizenzabschnitte waren bis zur Gegenprüfung unverändert. |
| 14 | 5.6 | Satz in `CONTRIBUTING.md:81-82` zur Anpassung vorgemerkt; Beleg für Zenodo-Metadaten ergänzt. | Doku-Konsistenz (Regel 4); [S41]. |
| 15 | 6 | Neue offene Punkte: Schutzfähigkeit einzelner Codes und § 87b UrhG; Lizenz der Empfehlungsliste von Klein et al. | Nicht geprüft bzw. nicht abrufbar. |

**Entfernt:** keine ganzen Abschnitte. Zwei Aussagen sind ersetzt (Nr. 1 und 2).

**Weiter nicht bestätigt:** siehe Abschnitt 6. Am wichtigsten: Lizenzstatus der TU Dresden für SNOMED CT und MedDRA; Bedingungen der KDL; Abgleich der 173 SNOMED-CT-Codes mit der GPS-Datei; Lizenz des Contributor-Covenant-Textes; ob die Kurzzitate und die wenigen Codes aus MedDRA, ATC und KDL rechtlich tragen. Das entscheidet das Justiziariat.

### Zusätzlich bei der Umsetzung geprüft (2026-11-28)

Der KI-Agent, der die Hinweise in die Dateien übernommen hat, hat vier Quellen noch einmal selbst gelesen. Auch das ist keine Prüfung durch eine Person.

| Quelle | Ergebnis |
| --- | --- |
| LOINC-Lizenz [S7] | Hinweistext wörtlich wie in 3.3, ohne Jahreszahl. Der Satz zum Ort des Hinweises bei Verbreitung über das Internet steht so auf der Seite. |
| BfArM-Downloadbedingungen, Stand 2025-08-01 [S10] | Quellenangaben der Anhänge zu ICD-10-GM, OPS, ICD-O-3 und ICF nachgelesen. Bestätigt: „© World Health Organization (WHO) 2019“ (ICD-O-3) und „© World Health Organization (WHO) 2001“ (ICF); „© zu (1): Weltgesundheitsorganisation (WHO) 1992“ und „© zu (2): Commonwealth of Australia 1998“ (ICD-10-GM). Die Angaben in `NOTICE.md` folgen diesem Wortlaut. |
| UCUM-Lizenz [S9] | Version 1.1, Juni 2024; Urhebervermerk im Lizenztext: 1999-2024. Hinweispflicht nur bei Weitergabe des vollständigen Werks. |
| HL7 FHIR R4, License [S29] | Spezifikation unter CC0 („No Rights Reserved“); HL7 und FHIR sind Marken von Health Level Seven International; die Nutzung von SNOMED CT ist nicht gedeckt. |

Nicht erneut gelesen wurden die übrigen Quellen. Für sie gilt der Stand der Gegenprüfung.
