# Datenelemente Lungenkrebs (MiHUB)

> **Strukturiertes, versionierbares Repository der klinischen Datenelemente entlang der Lungenkrebs-Patient Journey** im Rahmen des Medical Informatics Hub (MiHUB). Die Datenelemente operationalisieren den in [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) (AP3) modellierten BPMN-Patientenpfad und werden in den Use-Case-Arbeitspaketen **AP6 (Krebsfrüherkennung)**, **AP7 (Kooperative Krebsversorgung _einschließlich Palliativversorgung_)** und **AP8 (Nachsorge und Langzeitbegleitung _einschließlich Palliativversorgung_)** erhoben — in der Wortwahl der drei strategischen Use-Cases des MiHUB-Antrags.

[![DOI](https://zenodo.org/badge/1229623883.svg)](https://zenodo.org/badge/latestdoi/1229623883)
[![Lizenz eigene Inhalte: CC BY 4.0](https://img.shields.io/badge/Lizenz%20eigene%20Inhalte-CC%20BY%204.0-lightgrey.svg)](#lizenz-und-drittinhalte)
[![Lizenz Skripte: Apache 2.0](https://img.shields.io/badge/Lizenz%20Skripte-Apache%202.0-lightgrey.svg)](https://www.apache.org/licenses/LICENSE-2.0)
[![Projekt: MiHUB](https://img.shields.io/badge/Projekt-MiHUB-blue)](https://mihubx.de/mihub/)
[![Projekt: MII](https://img.shields.io/badge/Projekt-MII-blue)](https://www.medizininformatik-initiative.de/)
[![Status: Entwurf, nicht klinisch geprüft](https://img.shields.io/badge/Status-Entwurf%2C%20nicht%20klinisch%20gepr%C3%BCft-orange)](DISCLAIMER.md)
[![Erstellung: KI-gestützt](https://img.shields.io/badge/Erstellung-KI--gest%C3%BCtzt-yellow)](AI_USAGE.md)
[![Ergänzt: BPMN-Pfad](https://img.shields.io/badge/Erg%C3%A4nzt-BPMN--Pfad%20(mihub--lung--cancer--pathway)-1A5DAB)](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway)

> 🧩 **Ergänzung/Erweiterung des Schwester-Repositorys [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) (AP3).** Der BPMN-Pfad beschreibt den Prozess (*wann, durch wen*); dieses Repository die Datenseite (*was wird dokumentiert/ausgetauscht*). Beide sind komplementär.

> ⚠️ **Author Draft — KI-gestützt erstellt.** Inhalte sind als Entwurf zu betrachten und vor produktivem Einsatz klinisch zu reviewen — siehe [`AI_USAGE.md`](AI_USAGE.md). Pflege erfolgt über konsens-basierte, werkzeug-unabhängige Skills/Sub-Agenten — siehe [`AGENTS.md`](AGENTS.md).

> ⚠️ **Hinweis zur Zweckbestimmung / Haftungsausschluss.** Diese Datenelemente sind ein **Forschungs-, Lehr- und Interoperabilitäts-Referenzartefakt** (klinisches Informationsmodell / Datenkatalog), **nicht klinisch validiert** und **nicht** für die unmittelbare Patient:innenversorgung oder klinische Entscheidungsfindung bestimmt. Die Autor:innen weisen ihnen **keine medizinische Zweckbestimmung** im Sinne der EU-MDR (2017/745) zu. Es gelten [`DISCLAIMER.md`](DISCLAIMER.md) und Abschnitt 5 der [`LICENSE`](LICENSE).
>
> _These data elements are a research, education and interoperability-reference artifact — an author draft, **not** clinically validated and **not** for direct patient care. No medical intended purpose under EU MDR 2017/745. See [`DISCLAIMER.md`](DISCLAIMER.md)._

> 🧭 **Schnellstart — was möchten Sie tun?**
>
> - **Ein Datenelement nachlesen:** [`docs/phases-overview.md`](./docs/phases-overview.md) (Übersicht je Versorgungsphase); die vollständige Beschreibung steht in `elements/<phase>/<name>.yaml`, Abkürzungen im [`GLOSSARY.md`](./GLOSSARY.md).
> - **Rückmeldung zu einem bestehenden Element geben:** Issue-Formular [„Änderung / Rückmeldung zu bestehendem Element“](../../issues/new/choose) — ohne Git/YAML.
> - **Ein neues Element vorschlagen:** Issue-Formular oder Excel-Vorlage, siehe [`CONTRIBUTING.md`](./CONTRIBUTING.md).
> - **Technisch mitarbeiten (YAML, Skripte, FHIR):** [`docs/howto-add-element.md`](./docs/howto-add-element.md).

> 📊 **Reifegrad (Stand 2026-12-27):** 320 Datenelemente in acht Versorgungsphasen, **alle im Status `AuthorDraft` — noch nicht klinisch reviewt.** Maschinell geprüft sind Schema und Codes (MII TermServ, tx.fhir.de); Fundstellen sind durch KI-Agenten gegengeprüft. Quellen und Standard-Mappings der ersten 175 Elemente wurden am 2026-12-25 erneut am Original geprüft; was nicht prüfbar war, steht im Audit-Log (§37), die Prüfung der 145 neuen Elemente in §41. 306 Elemente verweisen auf ihren Schritt im BPMN-Pfad (`care_process.pathway_refs`); die Zuordnung ist KI-gestützt und klinisch nicht geprüft (§39). Die klinische Bewertung steht aus. Jede Elementdatei, jede erzeugte Übersicht und jede Zeile der CSV-Dateien nennt den Status und die KI-Nutzung. Offene Fachfragen stehen je Element unter `issues` (1180 im Katalog). Letztes Release: `v0.3.0-rc.1` ([Release-Notes](./docs/releases/v0.3.0-rc.1.md)); Diagnostik und Therapie kamen danach hinzu (Audit-Log §41). **Noch nicht abgedeckt:** Rehabilitation; FHIR-Profile bzw. ein Implementation Guide (es gibt nur ein generiertes Logical Model).

---

## Projektkontext

Dieses Repository ist Teil des [**Medical Informatics Hub (MiHUB)**](https://mihubx.de/mihub/), einem Digitalen FortschrittsHub (DigiHub) der [Medizininformatik-Initiative (MII)](https://www.medizininformatik-initiative.de/) des Bundesministeriums für Forschung, Technologie und Raumfahrt (BMFTR). MiHUB hat das Ziel, eine intersektorale, serviceorientierte Infrastruktur zur Verbesserung der sektorenübergreifenden Versorgung und Forschung in der Onkologie aufzubauen. Das übergreifende Anwendungsszenario ist die **Versorgung von Lungenkrebspatient:innen** entlang einer vollständigen Patient Journey – von der Früherkennung über Diagnostik und Behandlung bis hin zu Nachsorge und Langzeitbegleitung.

Konsortialführer ist die Technische Universität Dresden (Zentrum für Medizinische Informatik, ZMI). Weitere Konsortialpartner sind die Medizinische Universität Lausitz – Carl Thiem (Cottbus), das Klinikum Chemnitz und die Hochschule Mittweida. MiHUB kooperiert eng mit anderen DigiHubs im Rahmen des Cross-Hub Use Case _„Digitale Unterstützung in komplexen Patientenpfaden"_ am Beispiel Lungenkrebs.

Die Entwicklung folgt **drei strategischen Use Cases** (MiHUB-Antrag, §3 Overall Objectives):

1. **Prävention / Lungenkrebsfrüherkennung** (AP6)
2. **Kooperative Krebsversorgung — einschließlich Palliativversorgung** (AP7; explizit für Patient:innen in fortgeschrittener und palliativer Lungenkrebsversorgung)
3. **Nachsorge / Langzeitbegleitung — einschließlich Palliativversorgung** (AP8)

Diese drei Use Cases adressieren unterschiedliche Stadien der übergreifenden Patient Journey. **Palliativversorgung** ist im Antrag explizit in beiden Use-Case-Strängen verankert (Abbildung 1: „Treatment > Palliative Care" und „Aftercare > Palliative Care") und ist zudem als eine der modellierten Phasen des AP3-Pfads (_„screening, treatment, follow-up, palliative, and primary care"_) Teil der Patient-Journey-Modellierung.

Während das Schwester-Repository [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) die Patient Journey **prozessual** als BPMN-Modell beschreibt, beschreibt **dieses** Repository die **inhaltliche** Seite — also welche klinischen Daten an den Aktivitäten und Übergängen des Pfads erhoben, ausgetauscht und sekundär genutzt werden. Beide Artefakte sind komplementär: Der BPMN-Pfad legt fest *wann und durch wen* etwas geschieht; die Datenelemente legen fest *was dabei dokumentiert wird*.

---

## Arbeitspakete mit Bezug zur Datenelement-Erhebung

Die Datenelemente bilden die strukturierte Datenseite des in AP3 modellierten Patientenpfads. Sie werden in den Use-Case-Arbeitspaketen AP6, AP7 und AP8 erhoben, verfeinert und in den jeweiligen Versorgungsphasen verankert. AP3 stellt den methodischen und prozessualen Rahmen.

### AP3 – Übergreifende Patientenpfade (Rahmen)

AP3 entwickelt den integrierten Lungenkrebs-Patientenpfad — laut Antrag (§8.4) ausdrücklich für die Phasen **„screening, treatment, follow-up, palliative, and primary care"** — und überführt ihn in HL7-FHIR-Spezifikationen (siehe Schwester-Repository [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway)). Palliativversorgung ist somit **integraler Bestandteil** des AP3-Pfades, nicht nachgelagerter Zusatz. Die hier gepflegten Datenelemente werden so strukturiert, dass sie **plattform-neutral** an die in AP3 entstehenden FHIR-Profile bindbar sind (Aufgabe 3.2 — *Computerinterpretierbare Spezifikation*, M10–M16); eine on-demand-FHIR-Logical-Model-Generierung ist als technischer Brückenkopf vorgesehen.

### AP9 – Stakeholder Involvement & User-Centered Design (begleitend)

AP9 unterstützt AP6/7/8 methodisch — insbesondere Aufgabe 8.1 (Anforderungsanalyse / Stakeholder-Workshops zur Datenelement-Erhebung) erfolgt explizit „gemeinsam mit WP9" (Antrag §8.9). Anforderungen aus Patient:innen-, Behandler- und Forscher:innen-Perspektive werden über User-Centered Design (ISO 9241-210) erhoben und prägen die klinische Definition und Erhebungs-Trigger einzelner Datenelemente.

### AP6 – Use Case: Krebsfrüherkennung

AP6 leitet den in AP3 entwickelten Patientenpfad domänenspezifisch für die Hochrisiko-Identifikation und Lungenkrebsfrüherkennung ab.

**Aufgabe 6.2 – Datenanalyse und Spezifikation (M7–M12)**
Definition von Datenelementen zur Patient:innen­identifikation gemäß Lungenkrebsfrüherkennungsverordnung; partizipative Verfeinerung mit hausärztlichen Praxen.

| ID   | Beschreibung       | Fälligkeit |
| ---- | ------------------ | ---------- |
| D6.2 | Datenspezifikation | M12        |

### AP7 – Use Case: Kooperative Krebsversorgung (einschließlich Palliativversorgung)

AP7 fokussiert Patient:innen in **fortgeschrittener und palliativer Lungenkrebsversorgung** (Antrag §8.8): Vermeidung von Informationsverlusten zwischen Versorgungssettings, Zugang zu Expertenwissen und neuartigen Therapien (insb. molekulare Diagnostik und zielgerichtete Therapien), aktive Einbindung von Patient:innen und Bezugspersonen, umfassende Datenerhebung. Pilotiert wird ein integrierter Ansatz, der das CCC NCT/UCC Dresden mit weiteren Versorger:innen im Großraum Dresden verbindet (Vorarbeiten: nNGM, DigiNET, MiHUBx).

**Aufgabe 7.1 – Erhebung der Patient Journey und Definition von Teilpfaden (M1–M9)**
In Zusammenarbeit mit AP3 wird die Patient Journey für die Behandlungsepisode detailliert; Patient:innenportal-Nutzung und Datenpfad werden spezifiziert.

**Aufgabe 7.2 – Anpassung & Implementierung Patient:innenportal (M13–M48)**
Erweiterung des Portals um nNGM-/MASTER-basierte molekulare Stratifikation und **explizite Palliativversorgungs-Anforderungen** (PROMs, Erinnerungen, Care-/Family-Support-Funktionen).

**Aufgabe 7.3 – Integration der Vernetzungsplattform (M10–M36)**
Integration der kooperativen Versorgungsplattform mit **Schwerpunkt Palliativversorgung**.

| ID   | Beschreibung                                  | Fälligkeit |
| ---- | --------------------------------------------- | ---------- |
| D7.1 | Verfeinerte Patient Journey und Patientenpfad | M9         |
| D7.2 | Prototypischer Einsatz und Test-Version       | M24        |
| D7.3 | Portal Kooperative Krebsversorgung            | M36        |

### AP8 – Use Case: Nachsorge und Langzeitbegleitung (einschließlich Palliativversorgung)

AP8 stärkt die hausärztliche und ambulante onkologische Versorgung durch verbesserte Kommunikation und Datenaustausch (Antrag §8.9). Schwerpunkte sind die **frühzeitige Erkennung von Rezidiven und schwerwiegenden klinischen Komplikationen (SCC)**, **mentale Gesundheit** und **Vital-Status-Erhebung**. KI-Modelle und Continuous Remote Patient Monitoring (CRPM) werden integriert und mit regionalen Partner:innen pilotiert; ELSI-Aspekte werden adressiert.

**Aufgabe 8.1 – Anforderungsanalyse (M1–M6)**
Erhebung notwendiger Datenelemente, digitaler Unterstützungsoptionen und gewünschter Prozesse für die Patient:innen-Nachsorge in Stakeholder-Workshops **gemeinsam mit AP9** (Stakeholder Involvement & User-Centered Design). Definition von Kohorten und Forschungsfragen für vertiefende Studien.

**Aufgabe 8.5 – Mentales Selbstbeurteilungs-Werkzeug (M9–M32)**
Partizipative Entwicklung mit Hausärzt:innen und Patient:innen — datenseitig anschlussfähig an die Erhebungs-Items zu psychischer Belastung in den Phasen Nachsorge und Palliativversorgung.

**Aufgaben 8.6–8.8 – CRPM-Studienpaket (M7–M48)**
Continuous Remote Patient Monitoring; sicherer, interoperabler Vital-Daten-Gateway sowie Studien-Support-Werkzeuge. Datenseitig liefert dieser Strang weitere Anknüpfungspunkte für Symptom- und Vital-Selbsterhebung in der Nachsorge.

| ID   | Beschreibung                                       | Fälligkeit |
| ---- | -------------------------------------------------- | ---------- |
| D8.1 | Anforderungsspezifikation                          | M6         |
| D8.2 | Systemarchitektur für digitale Nachsorge-Unterstützung | M12    |
| D8.3 | Digital Toolset                                    | M24, M36   |
| D8.5 | Mental Self-Evaluation Tool                        | M32        |

---

## Artefakte in diesem Repository

Die Datenelemente werden als **YAML-Single-Source-of-Truth** geführt; abgeleitete Sichten (CSV, Markdown, FHIR) werden aus den YAML-Quellen generiert. Die Erhebung erfolgt **iterativ und phasenweise**: Pro Versorgungsphase existiert ein eigenes Verzeichnis unter `elements/`; weitere Phasen können additiv ergänzt werden, ohne Schema-Bruch — siehe [`docs/howto-add-element.md`](./docs/howto-add-element.md) §D. Befüllt sind acht Phasen: **Krebsfrüherkennung / LDCT-Screening** (`screening/`, seit 2026-12), **Konventioneller Einstieg** über Symptome, Notfall oder Zufallsbefund (`initial-entry/`, seit 2026-12), **Diagnostik und Staging** (`diagnostics/`, seit 2026-12), **Therapieplanung und Therapie** (`treatment/`, seit 2026-12), **Onkologische Nachsorge** (`follow-up/`), **Verlaufsbeobachtung/Surveillance** (`surveillance/`), **Palliativversorgung** (`palliative/`) und **Hausärztliche Versorgung / sektorenübergreifende Basisdaten** (`primary-care/`, seit 2026-10). Quellen-Dossier zur Früherkennung: [`docs/screening/`](./docs/screening/README.md). Im Feld `phase` und in den CSV-Dateien heißen die Werte `screening`, `initialentry`, `diagnostics`, `treatment`, `followup`, `surveillance`, `palliative` und `primarycare` (ohne Bindestrich); jedes Element trägt optional eine klinische **Kategorie** (`category`, 17 Werte) als Sortier-/Review-Hilfe.

Eine aktuelle, autogenerierte Übersicht über alle befüllten Phasen und Datenelemente liefert [`docs/phases-overview.md`](./docs/phases-overview.md). Für Auswertungen gibt es unter [`catalog/`](./catalog/) eine flache Sicht mit einer Zeile je Datenelement ([`data-dictionary.csv`](./catalog/data-dictionary.csv), Markdown-Spiegel [`data-dictionary.md`](./catalog/data-dictionary.md)), drei Tabellen im Langformat (Codings, Mappings, Quellenangaben) und die Kennzahlen des Katalogs ([`statistics.md`](./catalog/statistics.md)). Vollständig mit Versionshistorie und offenen Punkten sind nur die YAML-Dateien.

Jedes Datenelement ist eine eigene, versionierte `.yaml`-Datei (Versionsregeln: [`docs/howto-add-element.md`](./docs/howto-add-element.md) §C) mit standardisiertem Header (ISO 13972 / ISO 13606), klinischer Definition, Coding-Bindings (u. a. SNOMED CT, LOINC, ICD-10-GM, ICD-O-3, ICF, KDL — gegen den **MII TermServ** und **tx.fhir.de** geprüft; MedDRA führt keiner der beiden, die ICF nur **tx.fhir.org**; siehe `scripts/verify-terminology.py` und [`docs/reviews/`](./docs/reviews/)), parallelen Standard-Mappings (u. a. oBDS, KBV-MIO, MII-KDS, mCODE, OMOP CDM), der **Datennutzung entlang des Pfads** (`care_process.data_flows[]` — WO/System · WER/Rolle · WIE/Nutzung; z. B. erfasst der Hausarzt im PVS, liest die Onkolog:in im KIS) und Quellenbelegen aus den verwendeten Leitlinien und Fachpublikationen — je Quellenangabe mit genauer Fundstelle (Kapitel, Empfehlung, Tabelle), damit sie ohne Suchen nachgeprüft werden kann — sowie der **Herkunft** des Elements (`provenance`: Entstehung, Versionshistorie, Prüfläufe; siehe Abschnitt *Vorarbeiten und Grundlagen*).

### Schema und Vorlagen

| Datei                                                                                              | Beschreibung                                       |
| -------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| [`schemas/data-element.schema.json`](./schemas/data-element.schema.json)                           | JSON-Schema 2.1 (Single Source of Truth, CI-validiert; Änderungen gegenüber 1.x: [`docs/schema-2.0-migration.md`](./docs/schema-2.0-migration.md)) |
| [`registry/`](./registry/)                                                                          | Verzeichnisse, auf die die Elemente verweisen: Quellen (`sources.yaml`, mit Version, URL und Evidenzskala), Rollen (`roles.yaml`), Prüfläufe (`verification-runs.yaml`); `validate.py` prüft die Verweise |
| [`schemas/TEMPLATE.element.yaml`](./schemas/TEMPLATE.element.yaml)                                 | Vorlage zum Kopieren für neue Datenelemente        |
| [`templates/datenelement-erhebung.xlsx`](./templates/README.md)                                   | Excel-Erhebungs-Vorlage (Klinik-Spur, ohne Git/YAML) |
| [`templates/datenelement-abnahme.xlsx`](./docs/acceptance-procedure.md)                           | Excel-Mappe für die fachliche Abnahme, ein Blatt je Phase (Verfahren: Vorschlag, noch nicht bestätigt) |

### Aggregierte Sichten (autogeneriert)

| Datei                                                                              | Beschreibung                                              |
| ---------------------------------------------------------------------------------- | --------------------------------------------------------- |
| [`catalog/data-dictionary.csv`](./catalog/data-dictionary.csv)                     | Flache Sicht, eine Zeile je Datenelement (35 Spalten, mit `uuid`, Definition, Status, KI-Nutzung, Frequenz und Rollen im Klartext); Listenfelder (Codings, Mappings, Quellen) vollständig, mit ` \| ` getrennt. Semikolon-CSV in UTF-8; in Excel über „Daten → Aus Text/CSV“ öffnen |
| [`catalog/codings.csv`](./catalog/codings.csv)                                     | Langformat: eine Zeile je Coding (System, Code, Anzeigetext, Rolle; Status und KI-Nutzung des Elements) |
| [`catalog/mappings.csv`](./catalog/mappings.csv)                                   | Langformat: eine Zeile je Standard-Mapping (Standard, Profil/URL, Ressource, Pfad, Hinweise; Status und KI-Nutzung des Elements) |
| [`catalog/references.csv`](./catalog/references.csv)                               | Langformat: eine Zeile je Quellenangabe (Quelle, Version, Abschnitt, Fundstelle, Empfehlungsgrad, Evidenzlevel; Status und KI-Nutzung des Elements) |
| [`catalog/statistics.md`](./catalog/statistics.md)                                 | Kennzahlen: Elemente je Phase, Codings je Codesystem, Mappings je Standard, Quellen, Empfehlungsgrade, Herkunft, offene Punkte |
| [`catalog/data-dictionary.md`](./catalog/data-dictionary.md)                       | 1:1-Markdown-Spiegel der CSV (für PR-Diffs, Web-Browsing) |
| [`catalog/README.md`](./catalog/README.md) | Begleittext zu den Sichten: Lizenz, Drittinhalte und Pflichtvermerke (LOINC, SNOMED CT), gilt auch für die CSV-Dateien |
| [`docs/phases-overview.md`](./docs/phases-overview.md)                             | Lesefreundliche Phasen-Übersicht (10 Spalten, gruppiert); Codings, Standards und Quellen je Element vollständig in Kurzform, mit Link zur YAML |
| [`docs/methodology.md`](./docs/methodology.md)                                     | Methodik, Gap-Analyse, Designentscheidungen               |
| [`docs/acceptance-procedure.md`](./docs/acceptance-procedure.md)     | Fachliche Abnahme der Datenelemente: Ablauf, Kriterien, Regeln, Stellen (Vorschlag) |
| [`docs/audit-log.md`](./docs/audit-log.md)                           | Audit-Trail (Quellen, Codings, Iterationen)               |
| [`GLOSSARY.md`](./GLOSSARY.md)                                                     | Akronyme, Skalen, Frequenz-Codes, Standard-Identifier     |
| [`NOTICE.md`](./NOTICE.md)                                                         | Hinweise zu Inhalten Dritter (Terminologien, Fundstellen, Messinstrumente) mit Quellen und Lesedatum |
| [`docs/reviews/`](./docs/reviews/)                                                 | Momentaufnahmen der Leitlinien-Abgleiche, der Terminologie-Verifikation und der Zweitprüfung gegen die Primärquellen (datiert, unveränderlich) |
| [`docs/releases/`](./docs/releases/)                                               | Fachliche Release-Notes je Version (ergänzen den automatisch erzeugten `CHANGELOG.md`) |

### Skripte

| Datei                                                                                              | Funktion                                                        |
| -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| [`scripts/validate.py`](./scripts/validate.py)                                                     | YAML gegen JSON-Schema validieren; katalogweite Konsistenz (IDs, Version ↔ ID-Suffix, Ordner, Eindeutigkeit, Verweisziele) |
| [`scripts/_marking.py`](./scripts/_marking.py)                                                     | Setzt in jeder Elementdatei die erste Zeile mit Status und KI-Nutzung (`--check` prüft nur; `validate.py` prüft mit) |
| [`scripts/verify-quotes.py`](./scripts/verify-quotes.py)                                           | Wortlaut der eigenen Erhebung (`quote`) gegen die Erhebungsmappen prüfen; Zitate aus fremden Quellen führt der Katalog seit 2026-12-21 nicht mehr (Herkunftsnachweis) |
| [`scripts/build-catalog.py`](./scripts/build-catalog.py)                                           | YAML → flache CSV + Markdown-Spiegel, Langformat-Tabellen, Kennzahlen und Phasen-Übersicht; `--check` prüft nur, ob die Sichten aktuell sind |
| [`scripts/build-fhir-logical-models.py`](./scripts/build-fhir-logical-models.py)                   | YAML → FHIR Logical Model (FSH, on-demand, projekt-agnostisch). Meta-Modell der Katalogeinträge (je Element eine Instanz), kein klinisches Datenmodell; nicht abgebildet: `data_flows`, Zitat (`quote`), Prüfdatum und Fundort der Quellen (`accessed`, `locator`) sowie `provenance.origin`, `.history`, `.verification`. Kompiliert mit SUSHI |
| [`scripts/build-elicitation-workbook.py`](./scripts/build-elicitation-workbook.py)                 | Excel-Erhebungs-Vorlage erzeugen (schema-getrieben; benötigt `openpyxl`) |
| [`scripts/import-elicitation-workbook.py`](./scripts/import-elicitation-workbook.py)               | Ausgefüllte Excel-Mappe → YAML-Entwürfe (`elements/_incoming/`); Spalten werden über die Kopfzeile zugeordnet |
| [`scripts/build-acceptance-workbook.py`](./scripts/build-acceptance-workbook.py)                   | YAML → Abnahme-Mappe (Gesamtdatei) und je Stelle eine Kopie; Einstellungen in `templates/acceptance/` (benötigt `openpyxl`) |
| [`scripts/merge-acceptance-workbooks.py`](./scripts/merge-acceptance-workbooks.py)                 | Ausgefüllte Abnahme-Kopien in der Gesamtdatei zusammenführen; ändert keine Elemente und keinen Status |
| [`scripts/verify-terminology.py`](./scripts/verify-terminology.py)                                 | Alle Codings per `$lookup` gegen einen FHIR-Terminologieserver prüfen (Default: MII TermServ, mTLS mit Client-Zertifikat; Querprüfung mit `--base-url https://tx.fhir.de/fhir`, ohne Zertifikat) |
| [`scripts/check-duplicates.py`](./scripts/check-duplicates.py)                                      | Dubletten-/Ähnlichkeitsprüfung neuer Kandidaten gegen den Bestand |
| [`scripts/check-license-privacy.py`](./scripts/check-license-privacy.py)                            | Lizenz- und Datenschutzprüfung: fremde E-Mail-Adressen, Initialen, Zitate aus fremden Quellen, MedDRA, Pflichtvermerke (Skill `license-privacy-check`) |
| [`scripts/check-zenodo-metadata.py`](./scripts/check-zenodo-metadata.py)                            | Vergleicht `.zenodo.json` mit `CITATION.cff` (Titel, Autor:innen, Schlagwörter, Lizenz); läuft in der CI |

### Agent Skills (werkzeug-unabhängig)

Die spezialisierten Fähigkeiten liegen als portable **Agent Skills** in [`skills/`](./skills) (eine
Quelle, [agentskills.io](https://agentskills.io/specification)) und werden für jedes Werkzeug
bereitgestellt: Claude Code (`.claude/skills` + `.claude/agents`), Codex/Cursor/Gemini
(`.codex/skills`), GitHub Copilot (Brücke [`.github/copilot-instructions.md`](./.github/copilot-instructions.md)).
Vendor-neutraler Katalog + Mechanik: [`AGENTS.md`](./AGENTS.md) · [`skills/SKILLS_SETUP.md`](./skills/SKILLS_SETUP.md).

| Skill | Zweck |
| --- | --- |
| [`data-element-analyzer`](./skills/data-element-analyzer/SKILL.md) | Leitlinien/Onkopedia/Publikationen → datenelementweise Änderungsvorschläge (Konsultations-Pflicht). |
| [`data-element-validator`](./skills/data-element-validator/SKILL.md) | YAML verifizieren (Schema, Codings, Konsistenz), Catalog + Phasen-Übersicht regenerieren. |
| [`check-duplicate-data-element`](./skills/check-duplicate-data-element/SKILL.md) | Neue Kandidaten (Issue/Excel/YAML) vor Aufnahme auf Dubletten/Ähnlichkeit prüfen (read-only). |
| [`ai-usage-curator`](./skills/ai-usage-curator/SKILL.md) | KI-Nutzungs-Disklosure `AI_USAGE.md` pflegen (EU AI Act Art. 50). |
| [`license-privacy-check`](./skills/license-privacy-check/SKILL.md) | Lizenzbedingungen fremder Inhalte und personenbezogene Daten prüfen (mit `scripts/check-license-privacy.py`). |

---

## Verwendung

### Drei Wege beizutragen (klinisch wie technisch)

Sie müssen **weder programmieren noch Git/YAML kennen**, um beizutragen. Vollständiger Vergleich
in [`CONTRIBUTING.md`](./CONTRIBUTING.md):

- **🟢 GitHub-Issue-Formular** — niederschwellig, online, ohne Git/YAML → [Neues Datenelement vorschlagen](../../issues/new/choose).
- **🟡 Excel-Vorlage** — für viele Elemente / Workshops, ohne Git/YAML → [`templates/`](./templates/README.md).
- **🔵 YAML + Pull Request** — technisch → [`docs/howto-add-element.md`](./docs/howto-add-element.md).

Neue Kandidaten werden vor Aufnahme auf **Dubletten** geprüft (`scripts/check-duplicates.py`).
Beiträge gehen per Pull Request gegen **`dev`** (Integrations-/Review-Branch); **`main`** ist die
Release-Branch.

### Voraussetzungen (für die YAML-/MI-Spur)

- Python ≥ 3.10
- Empfohlen: VS Code mit YAML-Erweiterung (Schema-Autocompletion, Echtzeit-Validierung)

### Einmaliges Setup

```bash
git clone https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements
cd mihub-lung-cancer-pathway-data-elements

python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt      # pyyaml + jsonschema (+ openpyxl für die Excel-Vorlage)
```

### Tägliche Nutzung

```bash
# Validierung eines Datenelements gegen das Schema
python scripts/validate.py <pfad/zur/datei.yaml>

# Aggregat-Sichten regenerieren (CSV + Markdown + Phasen-Übersicht)
python scripts/build-catalog.py

# Dubletten neuer Kandidaten gegen den Bestand prüfen
python scripts/check-duplicates.py --candidates <pfad/zur/datei.yaml>

# Excel-Erhebungs-Vorlage erzeugen bzw. ausgefüllte Mappe importieren (benötigt openpyxl)
python scripts/build-elicitation-workbook.py
python scripts/import-elicitation-workbook.py ausgefuellt.xlsx --validate

# Optional: FHIR Logical Model generieren (FSH; on-demand, projekt-agnostisch)
python scripts/build-fhir-logical-models.py --help
```

Vollständige Schritt-für-Schritt-Anleitung: [`docs/howto-add-element.md`](./docs/howto-add-element.md).
PR-/CI-/CODEOWNERS-Workflow: [`docs/github-workflow.md`](./docs/github-workflow.md).
Drei Beitrags-Wege (Issue · Excel · YAML): [`CONTRIBUTING.md`](./CONTRIBUTING.md).

---

## Vorarbeiten und Grundlagen

### Standards der Medizininformatik

Das Repository folgt etablierten Mustern der klinischen Modellierung:

| Standard                       | Funktion im Repository                                                                                |
| ------------------------------ | ----------------------------------------------------------------------------------------------------- |
| **ISO 13972:2022**             | Header/Metadaten-Satz pro Datenelement (§6.6 + §7 Tabelle 2 — Clinical Information Models)            |
| **ISO 13606-2:2019**           | Governance, Publikationsstatus, Versionsmanagement (§6.2.5–§6.2.7 — Archetype Interchange)            |
| **ISO 13940 (ContSys)**        | Bezug zum klinischen Geschäftsprozess pro Element (`care_process.trigger`)                            |
| **ISO 23903**                  | Plattformneutralität — Trennung Domänen-Modell ↔ Implementierung                                       |
| **HL7 HSRA Edition 1 (2023)**  | Datenelemente als Inhalte der HSRA-Capabilities (Common Terminology Service, Care Coordination …)     |

### Klinische Quellen

- **S3-Leitlinie Lungenkarzinom**, Langversion **5.1** (Juli 2026, final; AWMF 020-007OL) — löst die Konsultationsfassung 5.01 (04/2026) und die Erstfassung 5.0 (06/2026) ab; Kapitel 4.2 (Tabakrauchen, Empf. 4.1–4.5 modifiziert/neu 2026, A/LoE 1), Kapitel 15 (Rehabilitation, 2026 ausgesetzt), Kapitel 16 (Nachsorge / Verlauf / Follow-up; Empf. 16.1–16.9 geprüft 2026 — 16.1/16.2/16.4/16.7/16.8/16.9 EK, 16.3 B, 16.5 A/B, 16.6 A); Tab. 44 (Nachsorge-Indikationen), Tab. 48 (Änderungsübersicht).
- **S3-Leitlinie Palliativmedizin für Patient:innen mit einer nicht heilbaren Krebserkrankung**, Langversion **3.1** (Dezember 2026; AWMF 128-001OL; gültig bis 20.07.2031) — ersetzt die Fassung 3.0 (Juli 2026), die zitierten Empfehlungen sind inhaltlich unverändert; Kap. 5, 6, 7.4, 9, 10, 17–21, Tab. 6 und 9.
- **S3-Leitlinie Rauchen und Tabakabhängigkeit: Screening, Diagnostik und Behandlung** (AWMF 076-006, Version 3.1, Stand 01/2021, Langversion 03/2021; Gültigkeit bis 31.12.2025 abgelaufen, Aktualisierung seit 12/2024 angemeldet) — im Katalog als Quelle `S3-LL Tabakentwöhnung`.
- **Onkopedia** Lungenkarzinom NSCLC (Stand April 2025; Kap. 7 Rehabilitation, Kap. 8 Nachsorge, Tab. 12) und SCLC (Stand August 2026; Kap. 9 Rehabilitation, Kap. 10 Nachsorge, Tab. 9).
- **Optimal Care Pathway for People with Lung Cancer**, Cancer Council Victoria, 2nd ed. (2021, Update 07/2025).
- Ergänzend (je ein Element): **S3-Leitlinie Psychoonkologie** 2.1 (August 2023, AWMF 032-051OL; Distress-Thermometer, Empf. 7.4) · **Onkopedia** „Impfungen bei malignen Erkrankungen und Immunsuppression“ (Stand Mai 2026; Impfstatus) · **EORTC QLQ-C30 Scoring Manual**, 3rd ed. 2001 (Skalenberechnung).
- Ergänzend (seit 2026-11-25, Abgleich in [`docs/audit-log.md`](./docs/audit-log.md) §16): **S3-Leitlinie Supportive Therapie bei onkologischen PatientInnen** 2.1 (Juni 2026, AWMF 032-054OL; Kap. 13 immunvermittelte Nebenwirkungen, Kap. 11.11 radiogene Pneumonitis) · **G-BA Krebsfrüherkennungs-Richtlinie** (KFE-RL, Abschnitt D III Lungenkrebsfrüherkennung mittels Niedrigdosis-CT, Fassung in Kraft 12.03.2026) · **STIKO-Empfehlungen 2026** (Epid Bull 4/2026, COVID-19 geändert durch Epid Bull 28/2026; Indikationsimpfungen bei Immundefizienz und malignen Erkrankungen).
- Ergänzend (seit 2026-12-20, Abgleich in [`docs/audit-log.md`](./docs/audit-log.md) §19): **DKG-Erhebungsbogen für Lungenkrebszentren und Mesotheliomeinheiten**, Version K1 (11.12.2026, Auditjahr 2027; Tabakentwöhnung, Raucherstatus, Follow-up-Angaben).
- Seit 2026-12-25 für Früherkennung und konventionellen Einstieg ([`docs/audit-log.md`](./docs/audit-log.md) §35): **Lungenkrebs-Früherkennungs-Verordnung** (LuKrFrühErkV vom 15.05.2024) · **KFE-RL Abschnitt D.III** mit Tragenden Gründen des G-BA · S3-Leitlinie Lungenkarzinom 5.1, Kap. 3, 5 und 6 · Strahlenschutzrecht, EBM und QS-Vereinbarung · ergänzend Lung-RADS v2022, ESTI, ERS/ESTS u. a. Alle Quellen mit Version und URL: [`registry/sources.yaml`](./registry/sources.yaml).
- Seit 2026-12-27 für Diagnostik und Therapie ([`docs/audit-log.md`](./docs/audit-log.md) §41): S3-Leitlinien Lungenkarzinom 5.1, Supportive Therapie 2.1, Psychoonkologie 2.1 und Palliativmedizin 3.1 · Onkopedia NSCLC und SCLC · **Erhebungsbögen und Kennzahlen der Deutschen Krebsgesellschaft** (Auditjahr 2027) · **onkologischer Basisdatensatz** (oBDS 2021, XML-Schema 3.1.0) · Mindestmengenregelungen und ASV-Richtlinie des G-BA · Gendiagnostik-, Krebsregister- und Unfallversicherungsrecht.
- **Klein A-A et al. (2026).** _Relevante Informationen aus der Onkologie für die hausärztliche Versorgung von Langzeitüberlebenden einer Krebserkrankung. Empfehlungen zum Verfassen von onkologischen Abschlussberichten._ Die Onkologie 32(1):91–99 (online 02.12.2025). doi:10.1007/s00761-025-01867-1 — Empfehlungsliste (Dos/Don'ts) im Zusatzmaterial Anhang 2.
- **AG LONKO** (Arbeitsgruppe „Langzeitüberleben nach Krebs“ im Nationalen Krebsplan): Empfehlungspapiere der UAG „Datenerhebung und Datenanalyse“ (Stand 17.06.2021) und der UAG „Bedarfsgerechte Versorgungsmodelle“ (Stand 18.06.2021) — eigenständige Quelle, nicht mit Klein 2026 zu vermengen.
- **Expert:innen-Erhebungen MiHUB** (Klinik-Spur, Excel-Vorlage): Nachsorge-WG eines Lungenkrebszentrums (Stand 2026-07-30; Kategorien + 27 neue Zeilen) und Allgemeinmedizin / LoTeCaS-GP (Stand 2026-10-13; 38 hausärztliche Elemente) — Quellen `mihub-erhebung-nachsorge-wg-2026-07` und `mihub-erhebung-allgemeinmedizin-2026-10` in [`registry/sources.yaml`](./registry/sources.yaml), Abgleich in [`docs/audit-log.md`](./docs/audit-log.md) §13.
- **MII TermServ** (Ontoserver der Medizininformatik-Initiative; SNOMED CT 20260701, LOINC 2.83, ICD-10-GM/OPS/ATC 2026, KDL, ICD-O-3) — Verifikationsquelle der Codings, außer MedDRA (nicht auf dem Server); ICF dort als BfArM-ICF 2005 ohne Anzeigetexte; KDL dort als Jahrgang 2025; mTLS-Zugang über ein Funktionszertifikat; letzter Lauf 2026-12-26/27 (SNOMED CT 20261201), 2026-11-25 zusätzlich gegen die SNOMED CT Germany Edition 20261115.
- **tx.fhir.de** (FHIR-Terminologieserver von HL7 Deutschland, öffentlich) — zweite Verifikationsquelle seit 2026-12-20, u. a. für die KDL 2026.0.0; ICD-O-3 dort unvollständig, ICF und MedDRA nicht vorhanden.
- **tx.fhir.org** (FHIR-Terminologieserver von HL7 International, öffentlich) — dritter Server für die Code-Suche seit 2026-12-20, u. a. für ICF, RadLex, DICOM und NCIt.

### Verwandte MiHUB-Artefakte

| Repository / Quelle | Bezug |
| --- | --- |
| [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) | BPMN-Modell der übergreifenden Patient Journey (AP3) — strukturelle Klammer dieses Repositorys |
| [INA Arbeitskreis Fachanwender Journey Onkologie (gematik)](https://www.ina.gematik.de/community-hub/vernetzen-mitwirken/arbeitskreise/fachanwender-journey-onkologie) | Vorarbeit zu Datenflüssen und Schnittstellen entlang der onkologischen Versorgung. Nur genannt und verlinkt; dieses Repository übernimmt keine Inhalte daraus. Die BPMNs der Teiljourneys dürfen laut der verlinkten Seite unter Creative Commons mit Namensnennung („Interop Council“) und unter gleichen Bedingungen weitergegeben werden (Version dort nicht angegeben; gelesen 2026-12-21). |
| [CraNE Joint Action WP6](https://crane4health.eu/wp6-organization-of-comprehensive-high-quality-cancer-care-in-comprehensive-cancer-care-networks-cccns/) | EU-Standard für Lungenkrebsversorgung in Comprehensive Cancer Care Networks (EU4Health). Nur genannt und verlinkt; dieses Repository übernimmt keine Inhalte daraus. Eine Lizenzangabe steht auf der verlinkten Seite nicht (gelesen 2026-12-21). |

> **Attribution INA:** Interop Council / INA – Interoperabilitäts-Navigator der gematik (2023). Fachanwender Journey Onkologie.
>
> **Attribution CraNE:** CraNE Joint Action WP6 (2024). Standard for Lung Cancer Care / Patient Pathway for Lung Cancer Patients. Funded by the European Union (EU4Health Programme).
>
> _Funded by the European Union. Views and opinions expressed are those of the author(s) only and do not necessarily reflect those of the European Union or HaDEA. Neither the European Union nor the granting authority can be held responsible for them._

---

## Lizenz und Drittinhalte

Die eigenen Inhalte dieses Repositorys stehen unter zwei abgestimmten Lizenzen. Inhalte Dritter sind davon ausgenommen, siehe [Drittinhalte](#drittinhalte).

- **Inhalte** (YAML-Datenelemente, Markdown-Dokumentation, Glossar, Catalog) — **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)** → [`LICENSE`](./LICENSE)
- **Skripte** (`scripts/*.py`) — **[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)** → [`LICENSE-APACHE-2.0.txt`](./LICENSE-APACHE-2.0.txt)

| Ordner | Lizenz der eigenen Inhalte |
| --- | --- |
| `elements/` | CC BY 4.0 (zusätzlich je Element im Feld `iso13972_metadata.license`) |
| `catalog/` | CC BY 4.0 |
| `docs/` und die Markdown-Dateien im Wurzelverzeichnis (einschließlich `GLOSSARY.md`) | CC BY 4.0. Ausnahme: `CODE_OF_CONDUCT.md` ist aus dem Contributor Covenant 2.1 angepasst; die Lizenz der Vorlage ist nicht bestätigt (siehe `NOTICE.md`); `docs/screening/RadLex-License-2.1.pdf` ist der Lizenztext der RSNA, den die RadLex-Lizenz mitzugeben verlangt |
| `schemas/` | CC BY 4.0 (Entscheidung der Maintainer:in, 2026-12-20) |
| `templates/` (Erhebungs- und Abnahme-Mappe, Einstellungen, Anleitung) | CC BY 4.0 (Entscheidung der Maintainer:in, 2026-12-20), ohne die Drittinhalte der Abnahme-Mappe (Blatt „Rechte Dritter“); Beiträge, die mit der Mappe eingehen, ebenfalls unter CC BY 4.0 |
| `scripts/` | Apache 2.0 (Kopfzeile `SPDX-License-Identifier: Apache-2.0` in jeder Datei) |
| `skills/` (Agent Skills, `SKILL.md`) | CC BY 4.0 (Entscheidung der Maintainer:in, 2026-12-21) |

Noch nicht festgelegt (Entscheidung der Maintainer:in offen): Für `.github/`, `CITATION.cff`, die Konfigurationsdateien im Wurzelverzeichnis und die Ausgabe von `scripts/build-fhir-logical-models.py` (Ordner `derived/`, nicht eingecheckt) gibt es noch keine ausdrückliche Zuordnung. Das Python-Skript `.github/scripts/validate-agent-skills.py` trägt wie die Skripte unter `scripts/` die Kopfzeile `SPDX-License-Identifier: Apache-2.0`.

[![CC BY 4.0](https://licensebuttons.net/l/by/4.0/88x31.png)](https://creativecommons.org/licenses/by/4.0/)

Zweckbestimmung/Haftung (kein Medizinprodukt, kein klinischer Einsatz): [`DISCLAIMER.md`](./DISCLAIMER.md).

### Drittinhalte

Der Katalog nennt Codes fremder Terminologien mit ihren Anzeigetexten und belegt jede Quellenangabe mit ihrer Fundstelle; wörtliche Zitate aus fremden Quellen enthält er nicht (Regel: [`CONTRIBUTING.md`](./CONTRIBUTING.md), Abschnitt „Zitate und Fundstellen“). Diese Teile gehören den jeweiligen Rechteinhabern. Die CC-BY-4.0-Lizenz dieses Repositorys räumt daran **keine** Rechte ein. Wer den Katalog weiterverwendet, muss die Bedingungen der Rechteinhaber selbst einhalten. Die vollständigen Hinweise mit Quellen stehen in [`NOTICE.md`](./NOTICE.md).

Nicht unter CC BY 4.0 stehen:

- **Codes und Anzeigetexte fremder Terminologien:** Einträge in `value_set.codings[]` mit einem anderen `system` als `local-no-standard-binding`, außerdem Codes und Bezeichnungen fremder Terminologien in Hinweis-, Mapping- und Prüftexten (auch in `catalog/`, `docs/`, `templates/` und `GLOSSARY.md`).
- **Bezeichnungen aus fremden Quellen:** Titel, Kapitel- und Tabellenüberschriften und Namen von Feldern, Skalen und Instrumenten, die als Teil einer Fundstelle genannt sind. Wörtliche Zitate aus fremden Quellen sind seit 2026-12-21 durch Fundstellen ersetzt (ältere Fassungen in der Git-Historie enthalten sie noch). Der Wortlaut der eigenen MiHUB-Erhebungen steht unter CC BY 4.0.
- **Namen und Marken** von Messinstrumenten und Organisationen sowie Logos.

| Terminologie | Rechteinhaber | Was für die Weiterverwendung gilt |
| --- | --- | --- |
| SNOMED CT | SNOMED International (IHTSDO) | Der Katalog enthält nur Identifier und unveränderte englische Vorzugsbezeichnungen der International Edition. Grundlage ist das Global Patient Set unter CC BY-ND 4.0: weitergeben erlaubt, nicht verändern, nicht übersetzen, Vermerk in `NOTICE.md` mitgeben. Für weitere Inhalte (deutsche Bezeichnungen, Hierarchien, Synonyme) ist eine SNOMED-CT-Lizenz nötig; in Deutschland die kostenfreie Affiliate-Lizenz über das BfArM, gültig nur für die Nutzung in Deutschland. |
| LOINC | Regenstrief Institute, Inc. und LOINC Committee | Kostenfrei nach der LOINC-Lizenz. Der Hinweis unten ist mitzugeben, ebenso die Hinweise Dritter zu einzelnen Codes (`NOTICE.md`). Codes nur zusammen mit dem LOINC-Namen und unverändert verwenden. |
| ICD-10-GM, OPS | BfArM (ICD-10: WHO) | Amtliche Werke (§ 5 Abs. 2 UrhG): Nutzung frei, Texte nicht ändern, Quellenangabe des BfArM mitgeben (Wortlaut in `NOTICE.md`). |
| ICD-O-3, ICF (deutsche Fassungen) | WHO; deutsche Ausgabe: BfArM | Wie ICD-10-GM. Nach den Vorgaben der WHO nur für die Verwendung in Deutschland bestimmt; keine Verwendung für Werbung. Der Katalog enthält nur die Codes, ohne Anzeigetexte. |
| ATC | WHO Collaborating Centre for Drug Statistics Methodology | Quelle angeben, nicht ändern, keine kommerzielle Weiterverbreitung. Der Katalog nutzt seit 2026-12-21 die englischen Namen des WHO-Zentrums; die Namen der amtlichen deutschen Fassung (WIdO, Genehmigungsvorbehalt des AOK-Bundesverbandes) sind entfernt. |
| KDL | DVMD e. V. | Urheberrecht beim DVMD. Veröffentlichte Nutzungsbedingungen wurden nicht gefunden (Stand 2026-11-28). Der Katalog enthält nur die Codes, ohne Anzeigetexte. |
| MedDRA | ICH (verwaltet durch die MSSO) | Der Katalog enthält seit 2026-12-20 keine MedDRA-Codes mehr; `adverseEventCtcae` nennt CTCAE-Begriffe des NCI und verweist auf das MII-ValueSet `mii-vs-onko-nebenwirkung-art`. Ältere Fassungen enthalten drei Codes. |
| UCUM | Regenstrief Institute, Inc. | Kostenfrei nach der UCUM-Lizenz 1.2 (Dezember 2026). Einheiten nicht ändern. |
| RadLex, NCI Thesaurus, DICOM | RSNA; National Cancer Institute; NEMA | Seit 2026-12-25 auch in `elements/` und `catalog/` (Phase `screening`, NCI Thesaurus seit 2026-12-27 auch in `diagnostics`, `treatment` und in einem Mapping der Phase `primarycare`, DICOM auch in `treatment`), außerdem in `docs/screening/`. RadLex-Lizenz 2.1: Hinweis und Lizenz mitgeben ([`docs/screening/RadLex-License-2.1.pdf`](./docs/screening/RadLex-License-2.1.pdf)); NCI Thesaurus: CC BY 4.0; DICOM: frei nutzbar. Einzelheiten in `NOTICE.md`. |
| HL7 FHIR | Health Level Seven International | Der Katalog nennt Adressen und Pfade von Ressourcen, Profilen und ValueSets, dazu in den Phasen `screening` und `diagnostics` einzelne Codes mit Anzeigetext aus FHIR und HL7 Terminology (CC0). Die FHIR-Spezifikation steht unter CC0; die Nutzung von SNOMED CT deckt sie nicht ab. |

LOINC-Hinweis (Wortlaut von Regenstrief vorgeschrieben):

> This material contains content from LOINC (http://loinc.org). LOINC is copyright © Regenstrief Institute, Inc. and the Logical Observation Identifiers Names and Codes (LOINC) Committee and is available at no cost under the license at http://loinc.org/license. LOINC® is a registered United States trademark of Regenstrief Institute, Inc.

SNOMED-CT-Vermerk (Global Patient Set, CC BY-ND 4.0):

> Enthält ausgewählte, unveränderte Einträge (Identifier und englische Vorzugsbezeichnungen) aus dem SNOMED CT Global Patient Set, © SNOMED International, lizenziert unter Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0, https://creativecommons.org/licenses/by-nd/4.0/). Quelle: https://www.snomed.org/gps. Es gilt der Gewährleistungs- und Haftungsausschluss dieser Lizenz. SNOMED CT is © and ® SNOMED International. SNOMED CT® was originally created by the College of American Pathologists. Diese Einträge stehen nicht unter CC BY 4.0 und dürfen nicht verändert oder übersetzt weitergegeben werden. SNOMED International hat diesen Katalog weder geprüft noch empfohlen.

Weitere Vermerke: HL7® und FHIR® sind eingetragene Marken von Health Level Seven International. RadLex® ist eine Marke der RSNA, NCI Thesaurus™ des National Cancer Institute, DICOM® der NEMA.

Enthaltene Stände: SNOMED CT International Edition 2026-07-01 (alle Codes am 2026-12-26/27 gegen die International Edition 2026-12-01 bestätigt; zusätzlich geprüft gegen die Germany Edition 2026-11-15; die am 2026-12-20 ergänzten Codes 767659008 und 719509001 gegen die International Edition 2026-12-01, der Glossar-Beispielcode 1406968007 gegen die International Edition 2026-09-01), LOINC 2.83, ICD-10-GM, OPS und ATC 2026. KDL 2026.0.0 (tx.fhir.de; am MII TermServ KDL 2025). RadLex 4.3, NCI Thesaurus 26.0.5 und DICOM 2025.3 (MII TermServ, Abfrage 2026-12-25; die Hinweise in den Elementen nennen den Stand der Zuordnung vom Oktober: RadLex 4.2, NCI Thesaurus 25.6). Für ICD-O-3 und ICF nennt der Katalog keinen Ausgabestand.

**In Klärung (Stand 2026-12-21, Lizenzprüfung [`docs/reviews/2026-12-20-lizenzpruefung.md`](docs/reviews/2026-12-20-lizenzpruefung.md) §9.7, Anfragen vorbereitet in [`docs/reviews/2026-12-21-anfragen-rechteinhaber.md`](docs/reviews/2026-12-21-anfragen-rechteinhaber.md)):** Für KDL gibt es keine veröffentlichten Nutzungsbedingungen. Für ICD-O-3 und ICF ist offen, ob der Hinweis auf die Verwendung in Deutschland bei weltweitem Abruf genügt und ob akademische Einrichtungen eine Genehmigung des BfArM brauchen. Bis zur Antwort der Rechteinhaber enthält der Katalog bei KDL, ICD-O-3 und ICF nur die Codes, ohne Anzeigetexte. Dieses Repository behauptet für diese Punkte keine Erlaubnis der Rechteinhaber (dokumentierte Risikoabwägung). Den Abgleich der SNOMED-CT-Codes mit dem Global Patient Set beschreibt `NOTICE.md`. Einzelheiten je Rechteinhaber: [`NOTICE.md`](./NOTICE.md).

Die Namen von Fragebögen und Skalen (z. B. EORTC QLQ-C30, HADS, PHQ-9, NCCN Distress-Thermometer, IPOS, ESAS, MIDOS, Zarit Burden Interview, BDI-II, Barthel-Index) bezeichnen nur das Instrument. Der Katalog enthält keine Fragebogentexte. Wer ein Instrument einsetzt, muss die Bedingungen des jeweiligen Rechteinhabers einhalten; viele verlangen eine Erlaubnis (z. B. EORTC, NCCN).

### Attribution

Bei Weiterverwendung bitte folgende Angabe verwenden:

> _Forschungsgruppe Digital Health (FGDH), Technische Universität Dresden (2026). Lungenkrebs-Datenelemente – MiHUB. GitHub: https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements. Lizenzen: CC BY 4.0 (Inhalte) / Apache 2.0 (Skripte)._

### Zitieren / Citation

Bitte über den **Zenodo-DOI** zitieren — der DOI-Badge oben verweist stets auf die neueste
archivierte Release (Concept-DOI, alle Versionen). Maschinenlesbare Metadaten in
[`CITATION.cff`](./CITATION.cff) (GitHub-Schaltfläche „Cite this repository").

> **Concept-DOI (alle Versionen):** [10.5281/zenodo.21083229](https://doi.org/10.5281/zenodo.21083229) —
> archivierte Fassungen sind Release Candidates (Prerelease, Author Draft). Diese Fassung: `v0.3.0-rc.1`
> ([10.5281/zenodo.25619458](https://doi.org/10.5281/zenodo.25619458)). Vorgänger: `v0.2.0-rc.1`
> ([10.5281/zenodo.25485290](https://doi.org/10.5281/zenodo.25485290)). Zurückgezogen, Dateien gesperrt
> seit 2026-12-21 (Drittinhalte ohne die geforderten Vermerke): `v0.1.0-rc.1`
> ([10.5281/zenodo.21083230](https://doi.org/10.5281/zenodo.21083230)) und `v0.1.0-rc.2`
> ([10.5281/zenodo.21106995](https://doi.org/10.5281/zenodo.21106995)).

---

## Förderhinweis

Dieses Artefakt ist im Rahmen des Verbundprojekts **Medical Informatics Hub/MiHUB** als Teil der **Medizininformatik-Initiative (MII)** entstanden und wird gefördert durch das **Bundesministerium für Forschung, Technologie und Raumfahrt (BMFTR)**, Förderkennzeichen: 01ZZ2506A.

<p align="middle">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/d/df/BMFTR_Logo.svg/1280px-BMFTR_Logo.svg.png" width="500" />
  <img src="https://mihubx.de/wp-content/uploads/2026/01/FortschrittsHubs_rgb_mihub.png" width="300" />
</p>

---

## Kontakt

E-Mail: digital-health@tu-dresden.de\
Webseite: https://tu-dresden.de/bu/wirtschaft/winf/digital-health

Technische Universität Dresden\
Fakultät Wirtschaftswissenschaften\
Forschungsgruppe Digital Health\
01062 Dresden

Für Fragen und Beiträge bitte ein [GitHub Issue](../../issues) erstellen oder die Beitragsspuren in [`CONTRIBUTING.md`](./CONTRIBUTING.md) nutzen.
