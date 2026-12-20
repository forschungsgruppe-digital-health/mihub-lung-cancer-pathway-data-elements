# Einstieg und Recherche: Katalog nutzen, Phasen, Schlagworte, offene Punkte — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Vorschlag zur Verbesserung erarbeiten“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

**Lage.** Paket 9 des Prüfberichts nennt sieben Befunde (4 mittel, 3 niedrig): keine Anleitung für Nutzende, Phasen nur mit je einem Satz erklärt, „Surveillance“ mehrdeutig, Schlagworte ohne Information, 125 offene Punkte nur im YAML lesbar, Abkürzungen und Codesystem-URLs fehlen im Glossar. Für alle Teile liegen fertige Textentwürfe vor (Abschnitte 2 bis 7).

**Vorschlag in acht Schritten.** Aufwand: S = klein, M = mittel; Personentage sind nicht geschätzt. Die Schritte 1 bis 4 ändern kein Datenelement und passen in einen Pull Request.

| Nr. | Was | Datei | Aufwand | Zustimmung je Datenelement |
| --- | --- | --- | --- | --- |
| 1 | Glossar in einem Zug: Abschnitt „Versorgungsphasen“ (3.2), Tabelle der Codesystem-Kürzel (7.1), 22 Abkürzungen (6.2) | `GLOSSARY.md`; die URL-Tabelle erzeugt `scripts/build-catalog.py` aus `scripts/_codesystems.py` | S | nein; Rückfrage je Glossar-Eintrag (Regel 5) |
| 2 | Phase `surveillance` klarstellen: deutscher Titel ohne das Wort „Surveillance“, Beschreibung, Namenstabelle in der Übersicht (3.3) | `schemas/data-element.schema.json` (nur Beschreibung), `scripts/build-catalog.py`, `scripts/build-fhir-logical-models.py`, `scripts/_elicitation.py`, Issue-Formular; danach Excel-Vorlage und Sichten neu erzeugen | S | nein; Freigabe der Schema- und Doku-Änderung |
| 3 | Liste aller offenen Punkte erzeugen, mit Such-Link auf die GitHub-Issues (5.2) | `scripts/build-catalog.py`, `docs/open-issues.md` (neu, generiert) | S | nein |
| 4 | Seite „Katalog nutzen“ anlegen; drei Zeilen im README-Schnellstart; Zitierhinweis (2.2, 2.3) | `docs/howto-use-catalog.md` (neu), `README.md` | S | nein |
| 5 | Schlagworte: Regel, Validator-Warnung, Vorschlagstabelle je Phase (Abschnitt 4) | `docs/howto-add-element.md`, `scripts/validate.py`, `schemas/TEMPLATE.element.yaml`, `scripts/import-elicitation-workbook.py`, 112 YAML-Dateien | M | ja, 112 Elemente (je Phase eine Tabelle zum Abhaken) |
| 6 | Offene Punkte einstufen: Art, Tragweite, Kurztitel und Issue-Nummer als Präfix im Text (5.3 bis 5.6) | `scripts/validate.py`, `GLOSSARY.md`, `docs/howto-add-element.md`, 83 YAML-Dateien | M | ja, 125 Einträge in 83 Elementen |
| 7 | Stichwortverzeichnis mit „Bekannte Lücken“ und „Gleiche Codes in mehreren Phasen“ (4.5, 3.5) | `scripts/build-catalog.py`, `docs/keyword-index.md` (neu, generiert), `docs/keyword-gaps.yaml` (neu) | S | nein |
| 8 | Fehlende `related_elements` ergänzen; Abkürzungs-Abgleich als Warnung (3.5, 6.3) | je Kandidat zwei YAML-Dateien; `scripts/validate.py` | S–M | ja für `related_elements`; nein für die Warnung |

**Erster Schritt diese Woche:** Schritt 1 freigeben; dafür E4, E10 und E11 entscheiden. Zugleich festlegen, ob die Schritte 5 und 6 vor dem Tag `v0.2.0-rc.1` kommen (E6, E7, E12). Nach dem Release bräuchte jedes berührte Element einen Patch-Sprung.

**Bereits umgesetzt (2026-11-28), im Arbeitsstand geprüft, nicht eingecheckt:** `catalog/mappings.csv`, `codings.csv`, `references.csv` und `catalog/statistics.md` liegen vor; `catalog/data-dictionary.csv` hat 33 statt 25 Spalten; `scripts/build-catalog.py --check` meldet alle 7 Sichten als aktuell. `scripts/_codesystems.py` ist die gemeinsame URL-Tabelle beider Skripte (Widerspruch bei KDL, ICD-O-3 und MedDRA behoben); Namensraum-Vorgabe ist `https://mihub.digital/fhir`. `language` steht in 112 von 112 Elementen auf `[de]`. `docs/howto-add-element.md` §C nennt den stabilen Schlüssel (`uuid`, `name`). Noch nicht neu erzeugt: `derived/fhir-logical-model/` (alte OIDs, alter Namensraum).

**Nicht bekannt oder nicht bestätigt:**

- Für dieses Paket liegt kein Ergebnis einer Gegenprüfung vor. Bei der Aufbereitung wurden nur die Angaben zum Repo nachgeprüft (Abschnitt 12), nicht die externen Quellen und nicht die GitHub-Abfragen.
- Englische Phasennamen („on-treatment monitoring“), Schlagworte und Einstufungen sind Vorschläge des Agenten ohne klinische Prüfung. Klinisch offen ist, wohin Konsolidierungstherapie und Rezidivbehandlung gehören.
- ICF-URL `http://fhir.de/CodeSystem/bfarm/icf`: in keinem geprüften Paket gefunden (4 Codings in 3 Elementen). Nicht geprüft: KDL-OIDs, Weboberfläche der GitHub-Suche (nur API), Normtext ISO 13972 (HTTP 403), mögliche Neufassung der ASCO-Leitlinie von 2020.
- Glossar-Entwürfe: 2Q-SAM, SpNQ-10, IFCT, AHB und UC II sind an der Quelle nicht bestätigt. MIDOS2 steht schon im Glossar (§3).

**Entscheidungen der Maintainer:in** (voller Wortlaut in Abschnitt 9):

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Wo steht „Katalog nutzen“? | (a) eigene Seite plus drei Zeilen im README; (b) voller Abschnitt im README | (a) |
| E2 | Was geschieht mit dem Phasenwert `surveillance`? | (a) behalten und klarstellen; (b) vor 1.0 umbenennen (bricht 20 IDs, Ordner, Links); (c) nichts tun | (a) jetzt; (b) im klinischen Review vor 1.0 entscheiden |
| E3 | Deutscher Titel der Phase? | (a) „Verlaufskontrolle unter Systemtherapie (Stadium IV)“; (b) bisherigen Titel behalten | (a) |
| E4 | Englische Entsprechungen der Phasen? | (a) wie in 3.2; (b) eigene Formulierung des klinischen Teams | (a) als vorläufige Fassung, klinisch bestätigen lassen |
| E5 | Wohin gehört die Konsolidierungs- oder adjuvante Systemtherapie nach kurativer Lokaltherapie? | (a) `followup`; (b) `surveillance`; (c) offen lassen und im Glossar nennen | klinisch entscheiden; bis dahin (c) |
| E6 | Wie werden Schlagworte gepflegt? | (a) je Element im YAML, deutsch und englisch, Freigabe je Phase; (b) nur erzeugen plus Synonymliste; (c) so lassen | (a), vor dem Tag `v0.2.0-rc.1` |
| E7 | Welche Struktur bekommen die offenen Punkte? | (a) nur generierte Liste; (b) Liste plus Präfix im Text; (c) Liste plus Objektform im Schema | (b); (c) nur, wenn Paket 5 das Schema ohnehin ändert |
| E8 | Wer stuft die Tragweite ein? | (a) MI-Team schlägt vor, klinisches Team bestätigt `fachlich` und `blockierend`; (b) nur klinisches Team; (c) nur MI-Team | (a) |
| E9 | Welche System-URL gilt für ICF? | (a) bei BfArM oder im Terminologieserver klären; (b) sofort auf `http://hl7.org/fhir/sid/icf` umstellen; (c) so lassen | (a); wenn es kein deutsches CodeSystem gibt, (b) |
| E10 | Wo steht die Tabelle der Codesystem-Kürzel? | (a) generierter Block im Glossar; (b) eigene generierte Datei `catalog/code-systems.md`; (c) von Hand im Glossar | (a) oder (b), nicht (c) |
| E11 | Die 22 Glossar-Einträge aufnehmen? | je Eintrag ja, nein oder ändern (Regel 5) | alle aufnehmen; UC II und AHB erst nach Klärung der Quelle |
| E12 | Zählen Schlagworte und Einstufung als Patch? | (a) ja, in `docs/howto-add-element.md` §C ergänzen; (b) ohne Versionssprung | (a) |

## 1 Ausgangslage und nachgeprüfte Zahlen

**Grundlage:** Prüfbericht der Nutzbarkeitsprüfung vom 2026-11-27, Paket 9 (7 Befunde: 4 mittel, 3 niedrig). Dieses Paket hat im Repo nichts geändert: kein schreibendes Skript, kein git-Befehl, der den Zustand ändert. Die unter „Bereits umgesetzt“ genannten Änderungen stammen aus anderen Arbeitsschritten desselben Tages. Alle Zahlen stammen aus Lese-Skripten über eine Kopie der YAML-Dateien (Anhang A).

„Arbeitsverzeichnis“ meint im Folgenden den nicht eingecheckten Arbeitsstand vom 2026-11-28. Wo Arbeitsstand und Commit `fda8c99` abweichen, steht es dabei.

Fachliche Aussagen zu Phasen, Schlagworten und zur Tragweite offener Punkte sind Vorschläge und brauchen die Prüfung durch das Projektteam. Externe Angaben tragen eine Quelle aus Abschnitt 11 (Abruf jeweils 2026-11-28). Was nicht bestätigt werden konnte, ist als „nicht bestätigt“ markiert und in Abschnitt 10 gesammelt.

### 1.1 Befunde und Vorschläge je Teil

| Teil | Befund im Prüfbericht | Vorschlag in einem Satz | Aufwand | Dateien | Zustimmung je Element? |
| --- | --- | --- | --- | --- | --- |
| (a) Katalog nutzen | „Keine Anleitung für Nutzende“; „Einstieg fehlt“ | Neue Seite `docs/howto-use-catalog.md` (Text in 2.2), drei neue Zeilen im README-Schnellstart | S | `docs/howto-use-catalog.md` (neu), `README.md` | nein |
| (b) Phasen | „Phasen nur mit einem Satz“, „surveillance“; „vier Namen je Phase“ | Glossar-Abschnitt „Versorgungsphasen des Katalogs“ (Text in 3.2); Wort „Surveillance“ aus dem deutschen Titel nehmen; Phasenwert bleibt | S (Glossar) + S (Texte in Schema und Generatoren) | `GLOSSARY.md`, `schemas/data-element.schema.json` (nur Beschreibung), `scripts/build-catalog.py`, `scripts/build-fhir-logical-models.py`, `scripts/_elicitation.py`, Issue-Formular | nein; ja für fehlende `related_elements` |
| (c) Schlagworte | „Suche kaum möglich“ | Regel für `keywords` (deutsch + englisch, 4–10 je Element), Vorschlagstabellen je Phase, danach generiertes Stichwortverzeichnis mit „Bekannte Lücken“ | M | 112 YAMLs, `scripts/build-catalog.py`, `scripts/validate.py`, `docs/keyword-index.md` (neu, generiert) | ja (112 Elemente, tabellenweise je Phase) |
| (d) Offene Punkte | „Freitexte ohne Art und Tragweite, nicht verknüpft“ | Sofort: generierte `docs/open-issues.md` ohne Änderung an Elementen. Danach Einstufung über ein Präfix im Text (Option A), Objektform (Option B) nur, wenn das Schema ohnehin geändert wird | S (Liste) + M (Einstufung) | `scripts/build-catalog.py`, `docs/open-issues.md` (neu, generiert), `scripts/validate.py`; später 83 YAMLs | Liste: nein; Einstufung: ja (125 Einträge in 83 Elementen) |
| (e) Abkürzungen | „Abkürzungen fehlen im Glossar“ | 22 Einträge ergänzen (Entwürfe in 6.2), Abgleich als Warnung in `validate.py` | S | `GLOSSARY.md`, `scripts/validate.py` | nein (Rückfrage je Eintrag nach Regel 5) |
| (f) Codesystem-URLs | „Kürzel nirgends in URLs übersetzt“ | Tabelle ins Glossar, erzeugt aus `scripts/_codesystems.py`; ICF-URL klären | S | `GLOSSARY.md`, `scripts/build-catalog.py` | nein |

Drei Dinge fallen auf, die im Prüfbericht nicht oder anders standen:

1. **Das Arbeitsverzeichnis ist weiter als der geprüfte Commit.** Die Langformat-Tabellen (`catalog/mappings.csv`, `codings.csv`, `references.csv`), `catalog/statistics.md` und die gemeinsame URL-Tabelle `scripts/_codesystems.py` gibt es dort schon. Sie sind noch nicht eingecheckt (bei der Aufbereitung am 2026-11-28 bestätigt, Abschnitt 12.2). Die Texte unten setzen sie voraus.
2. **„Surveillance“ hat im Projekt vier Lesarten, nicht zwei** (Abschnitt 3.1). Auch „palliativ“ und „Follow-up“ sind doppelt belegt.
3. **Die Einstufung offener Punkte und die Schlagworte kosten keinen Versionssprung, wenn sie vor dem Release `v0.2.0-rc.1` kommen.** Danach braucht jedes berührte Element einen Patch-Sprung (`docs/howto-add-element.md` §C).

### 1.2 Nachgeprüfte Zahlen

Geprüft am 2026-11-28 gegen das Arbeitsverzeichnis (112 YAML-Dateien, identisch mit der Kopie für die Skripte).

| Aussage | Wert | Beleg |
| --- | --- | --- |
| Elemente je Ordner / Phasenwert | `follow-up`/`followup` 34 · `surveillance`/`surveillance` 20 · `palliative`/`palliative` 20 · `primary-care`/`primarycare` 38 | Auszählung; Zählzeilen in `docs/phases-overview.md` (nur Arbeitsstand: Zeilen 11, 54, 83, 112) |
| Schlagworte | 112 von 112 Elementen tragen nur `Lungenkarzinom` und den Phasenwert; 7 zusätzlich `result-artifact`. 7 verschiedene Kombinationen. | Auszählung `iso13972_metadata.keywords` |
| Offene Punkte | 125 Einträge in 83 Elementen (followup 45, primarycare 33, palliative 29, surveillance 18). Länge 92 bis 2092 Zeichen, Median 689. | Auszählung `issues`; `catalog/statistics.md` |
| Verweise auf GitHub-Issues in den YAMLs | 0 | Suche nach `#NN` und `issues/NN` in allen `issues`-Texten |
| GitHub-Issues | 16 (#17–#32), alle offen. Titel-Präfixe: `[Fachlich]` 5, `[Modell]` 4, `[Governance]` 4, `[Terminologie]` 2, `[Doku]` 1 | `gh issue list --state all` |
| Glossar | kein Vorkommen von „surveillance“ (Groß-/Kleinschreibung egal); kein Abschnitt zu Phasen | `grep -ci surveillance GLOSSARY.md` → 0 |
| GitHub-Codesuche (REST) | 0 Treffer in diesem Repo für `Lungenkarzinom`, `smokingStatus`, `README`, `ECOG`; 29 Treffer für `README` im Schwester-Repo. Die Issue-Suche findet „Pflegegrad“ (#32). | `gh api search/code`, `gh api search/issues` |
| Suchbegriff „Fatigue“ | 0 Treffer in YAMLs, Übersicht, CSV und Glossar. „Müdigkeit“: 3 YAML-Dateien, 0 Zeilen in der Übersicht. „Pflegegrad“: 0 Treffer überall. | `grep -i` |
| Kennungen über Versionen | Alle 51 Elemente des Tags `v0.1.0-rc.2` haben im Arbeitsverzeichnis denselben `name` und dieselbe `uuid`; bei 16 hat sich die `id` geändert (`v0.1` → `v0.2`). | Vergleich Tag gegen Arbeitsverzeichnis |

### 1.3 Abweichungen zum Prüfbericht (Stand `fda8c99`)

Alle vier Punkte sind bei der Aufbereitung am 2026-11-28 im Arbeitsstand bestätigt (Abschnitt 12.2).

- Die Übersicht zeigt in der Spalte „Quellen“ jetzt die Fundstelle in Kurzform. Die Kürzel VRS, MST, BDI und IFCT stehen deshalb nicht mehr in der Übersicht, sondern nur noch im YAML (`evidence.guideline_references[].section`).
- Die beiden URL-Tabellen der Skripte sind im Arbeitsverzeichnis zu `scripts/_codesystems.py` zusammengelegt. Im Commit `fda8c99` widersprechen sie sich noch (Abschnitt 7).
- `language` steht in allen 112 Elementen auf `[de]`.
- `docs/howto-add-element.md` §C erklärt jetzt, welcher Schlüssel stabil bleibt (`uuid`, `name`).

## 2 Teil (a) — Abschnitt „Katalog nutzen“

### 2.1 Wohin damit

Empfehlung: eine eigene Seite `docs/howto-use-catalog.md`, passend zu `docs/howto-add-element.md`. Das README ist schon lang (325 Zeilen in `fda8c99`, 373 im Arbeitsstand); dort reichen drei neue Zeilen im Schnellstart und ein Verweis im Abschnitt „Zitieren“. Der Text in 2.2 funktioniert auch als README-Abschnitt, falls das lieber ist. Der Prüfbericht schlägt für die Machbarkeit eine eigene Seite `docs/howto-feasibility.md` vor; hier ist sie Abschnitt 3 derselben Seite, damit es nur einen Einstieg gibt.

### 2.2 Entwurf für `docs/howto-use-catalog.md`

Der Text setzt voraus, dass die Sichten aus Paket 2 eingecheckt sind (`catalog/mappings.csv`, `codings.csv`, `references.csv`, `statistics.md`). Stellen in eckigen Klammern hängen an anderen Teilen dieses Vorschlags.

````markdown
# Katalog nutzen — nachschlagen, planen, zitieren

Diese Seite ist für alle, die den Katalog lesen oder weiterverwenden: für eine Recherche, für die Planung einer Machbarkeitsprüfung oder eines Piloten und für Veröffentlichungen. Wer Elemente ändern oder ergänzen will, liest [`howto-add-element.md`](./howto-add-element.md).

> **Vorab:** Alle Elemente haben den Status `AuthorDraft`. Sie sind KI-gestützt erstellt und noch nicht klinisch geprüft (siehe [`AI_USAGE.md`](../AI_USAGE.md) und [`DISCLAIMER.md`](../DISCLAIMER.md)). Offene Punkte stehen je Element im Feld `issues`.

## 1 Welche Sicht beantwortet welche Frage?

Maßgeblich sind die YAML-Dateien unter `elements/`. Alle anderen Sichten werden daraus erzeugt.

| Frage | Sicht | Grenzen |
| --- | --- | --- |
| Welche Elemente gibt es in einer Phase? Wann, wie oft und von wem wird ein Element erhoben? | [`docs/phases-overview.md`](./phases-overview.md) | Keine Definition, kein Status. Codings, Standards und Quellen nur in Kurzform. |
| Wie ist ein Element definiert? Welchen Datentyp, welche Kardinalität, welchen Status hat es? | [`catalog/data-dictionary.md`](../catalog/data-dictionary.md) zum Lesen und Durchsuchen, [`catalog/data-dictionary.csv`](../catalog/data-dictionary.csv) zum Filtern | Eine Zeile je Element, 33 Spalten. Listen (Codings, Mappings, Quellen) stehen zusammen in einer Zelle; zum Zählen die drei Tabellen darunter nehmen. Nicht enthalten: Erfassungshinweise und Einschränkungen (`instruction_de`, `constraints_de`), die Texte der offenen Punkte (nur ihre Anzahl), Zitate, Beziehungen, Versionshistorie. |
| Welche Elemente lassen sich auf einen Standard abbilden (oBDS, MII-KDS, mCODE …)? | [`catalog/mappings.csv`](../catalog/mappings.csv) | Eine Zeile je Mapping. Elemente ohne Mapping fehlen in der Datei. Die Version des Standards steht, wenn überhaupt, im Freitext `notes`. Ein Mapping ist ein Hinweis auf das Ziel, kein geprüftes Profil. |
| Welche Codes aus welchem Codesystem nutzt ein Element? | [`catalog/codings.csv`](../catalog/codings.csv) | Das Codesystem steht als Kürzel (`snomed-ct`, `icd-10-gm` …); die System-URL steht im [`GLOSSARY.md`](../GLOSSARY.md) [§ Codesystem-Kürzel]. Die Liste trennt nicht zwischen dem Code, der das Element beschreibt, und zulässigen Antwortwerten. Anzeigetexte von SNOMED CT, LOINC und MedDRA sind englisch. |
| Welche Leitlinie belegt ein Element, mit welchem Empfehlungsgrad? | [`catalog/references.csv`](../catalog/references.csv) | Ohne wörtliches Zitat; das steht nur im YAML. |
| Welche Kennzahlen nenne ich in einem Bericht oder Paper? | [`catalog/statistics.md`](../catalog/statistics.md) | Zahlen von dort übernehmen und die Katalogversion dazu nennen. |
| Was steht insgesamt zu einem Element fest: Zitate, offene Punkte, Beziehungen, Historie? | `elements/<ordner>/<name>.yaml` | Feldnamen englisch, Inhalte deutsch. Lesehilfe: `GLOSSARY.md` §21. |
| Was bedeutet eine Abkürzung, ein Frequenzcode, ein Feldwert, eine Phase? | [`GLOSSARY.md`](../GLOSSARY.md) | — |
| Zu welchem Schritt im Patientenpfad gehört ein Element? | BPMN-Modelle im Repository [`mihub-lung-cancer-pathway`](https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway) | Der Bezug besteht nur auf Ebene der Phase. Eine Zuordnung zu einzelnen Schritten gibt es nicht. |
| Gibt es ein FHIR-Modell? | `derived/fhir-logical-model/` | Beschreibt die Katalogeinträge, nicht die klinischen Daten. Keine Profile, kein Implementation Guide. |

Die CSV-Dateien sind UTF-8 mit Semikolon als Trennzeichen. In Excel über „Daten → Aus Text/CSV“ öffnen, nicht per Doppelklick.

## 2 Ein Element finden

1. **Im Browser suchen:** [`catalog/data-dictionary.md`](../catalog/data-dictionary.md) öffnen und mit Strg+F suchen. Die Datei enthält Bezeichnung und Definition aller Elemente. [Alternativ: das Stichwortverzeichnis [`keyword-index.md`](./keyword-index.md) mit deutschen und englischen Suchbegriffen.]
2. **Mit mehreren Begriffen suchen:** deutscher Fachbegriff, gängige Synonyme und der englische Kurzname (`name`, z. B. `dyspnea`, `recurrence`). Die Inhalte sind deutsch; englische Bezeichnungen fehlen noch.
3. **Lokal suchen:** Nach dem Klonen findet `grep -ril "atemnot" elements/` auch Treffer in Hinweisen und offenen Punkten.
4. **Die GitHub-Suche hilft nur begrenzt:** Die Codesuche erfasst nur den Standard-Branch `main`. Bei einer Prüfung über die Such-API am 2026-11-28 lieferte sie für dieses Repository keine Treffer. Die Suche im Reiter „Issues“ funktioniert.
5. **Kein Treffer heißt nicht „gibt es nicht“:** Bekannte Lücken stehen in den Issues (Beispiel: Pflegegrad, Issue #32). Dort nach dem Begriff suchen.
6. **Nicht nur in einer Phase suchen:** Ein Konzept kann in mehreren Phasen stehen, zum Teil mit anderem Datentyp (Beispiel: der ECOG-Status in drei Elementen). Die Phase `primarycare` enthält Basisdaten für alle Abschnitte, etwa Diagnose, TNM-Stadium und Histologie. Was die Phasen bedeuten, steht im `GLOSSARY.md` [§ Versorgungsphasen].

Ordner und Phasenwert heißen nicht immer gleich:

| Ordner unter `elements/` | Wert im Feld `phase`, in den CSV-Dateien und in der `id` |
| --- | --- |
| `follow-up` | `followup` |
| `surveillance` | `surveillance` |
| `palliative` | `palliative` |
| `primary-care` | `primarycare` |

## 3 Machbarkeit oder Pilot planen

1. **Stand festlegen.** Ein Release (Git-Tag) wählen und notieren, siehe Abschnitt 5. Nicht gegen einen Branch planen; Branches ändern sich.
2. **Elemente auswählen.** In `catalog/data-dictionary.csv` nach `phase` und `category` filtern. `primarycare` mit einbeziehen.
3. **Reife prüfen.** `publication_status` ist derzeit überall `AuthorDraft`. Steht in `n_open_issues` eine Zahl größer 0, die Texte im YAML unter `issues` lesen. Offene Punkte können Datentyp, Kardinalität oder Wertemenge betreffen. [Übersicht aller offenen Punkte: [`open-issues.md`](./open-issues.md).]
4. **Kodierung prüfen.** `standard_binding_status` sagt, ob Standardcodes vorliegen (`mapped`), noch fehlen (`pending-mapping`), nicht existieren (`no-standard-found`, dann projekt-lokale Platzhalter im System `local-no-standard-binding`) oder nicht nötig sind (`n/a`). Die Codes stehen in `catalog/codings.csv`.
5. **Anschluss an Standards prüfen.** `catalog/mappings.csv` nach `standard` filtern. Kein Eintrag heißt: kein Ziel bekannt. Es heißt nicht: nicht abbildbar.
6. **Erhebungsaufwand abschätzen.** `trigger`, `frequency_pattern` und `responsible_role` nennen Anlass, Rhythmus und Rolle (Frequenzcodes: `GLOSSARY.md` §11). In welchem System welche Rolle die Daten erfasst oder liest, steht in `care_process.data_flows`; das Feld ist nur bei einem Teil der Elemente gefüllt.
7. **Pflicht oder optional.** `cardinality` sagt, wie oft ein Wert vorkommen kann. Ein Bezugsrahmen (je Kontakt, je Fall, je Patient:in) ist nicht festgelegt. Als Pflichtfeld-Angabe deshalb nur nach Rückfrage verwenden.
8. **Schlüssel in eigener Software.** Die `uuid` als stabilen Schlüssel speichern, dazu `id` und Katalogversion. Die `id` enthält die Version des Elements und ändert sich bei brechenden Änderungen ([`howto-add-element.md`](./howto-add-element.md) §C).

## 4 Den Katalog mit Python auswerten

Voraussetzung: Python ≥ 3.10 und `pip install pyyaml`. Im Wurzelordner des Repositorys ausführen. Das Beispiel listet alle Standard-Mappings je Phase:

```python
import collections, glob, yaml  # pip install pyyaml; im Wurzelordner des Repos ausführen

per_phase = collections.defaultdict(list)
for path in sorted(glob.glob("elements/*/*.yaml")):
    el = yaml.safe_load(open(path, encoding="utf-8"))
    for m in el.get("standard_mappings") or []:
        per_phase[el["phase"]].append((el["name"], m["standard"], m.get("profile_or_url") or m.get("resource") or "-"))
for phase, rows in sorted(per_phase.items()):
    print(f"\n{phase}: {len(rows)} Mappings in {len({r[0] for r in rows})} Elementen")
    print("\n".join(f"  {name:38} {standard:17} {target}" for name, standard, target in rows))
```

Dieselbe Frage für einen Standard und eine Phase, ohne YAML, nur mit der Standardbibliothek:

```python
import csv
rows = list(csv.DictReader(open("catalog/mappings.csv", encoding="utf-8"), delimiter=";"))
print(sorted({r["name"] for r in rows if r["phase"] == "followup" and r["standard"] == "obds"}))
```

Die Feldnamen der YAML-Dateien beschreibt `schemas/data-element.schema.json`.

## 5 Zitieren

**Den ganzen Katalog:** den Versions-DOI des verwendeten Release angeben, nicht nur den Concept-DOI. Der Concept-DOI zeigt immer auf die neueste Fassung; der Versions-DOI zeigt auf genau die Fassung, mit der gearbeitet wurde. Die DOIs stehen im README unter „Zitieren“, die Metadaten in [`CITATION.cff`](../CITATION.cff).

**Ein einzelnes Element:** Bezeichnung, Kurzname, `id`, Elementversion und `uuid` nennen, dazu den Katalog mit Version und Versions-DOI.

> ⟨label_de⟩ (`⟨name⟩`, ID ⟨id⟩, Elementversion ⟨iso13972_metadata.version_number⟩, UUID ⟨uuid⟩). In: ⟨Autor:innen laut CITATION.cff⟩ (⟨Jahr⟩): Lungenkrebs-Datenelemente – MiHUB (Datenelement-Katalog), Version ⟨Katalogversion⟩. Zenodo. https://doi.org/⟨Versions-DOI⟩

Beispiel (Form; Release `v0.1.0-rc.2`):

> Rauchstatus (`smokingStatus`, ID mihub.lung.followup.smokingStatus.v0.1, Elementversion 0.1.0, UUID 0e39538d-7ac1-5c78-a7aa-ee553e5bf28e). In: ⟨Autor:innen laut CITATION.cff⟩ (2026): Lungenkrebs-Datenelemente – MiHUB (Datenelement-Katalog), Version v0.1.0-rc.2. Zenodo. https://doi.org/10.5281/zenodo.21106995

Was die Kennungen bedeuten:

| Kennung | Beispiel | Bleibt stabil? |
| --- | --- | --- |
| `name` | `smokingStatus` | ja, über alle Entwurfsversionen |
| `uuid` | `0e39538d-7ac1-5c78-a7aa-ee553e5bf28e` | ja; für Verweise aus Software und Daten |
| `id` | `mihub.lung.followup.smokingStatus.v0.1` | nein; enthält Phase und Version, wechselt bei brechenden Änderungen |
| `iso13972_metadata.version_number` | `0.1.0` | zählt je Element hoch |
| Katalogversion | `v0.1.0-rc.2` | Git-Tag und Zenodo-Fassung des ganzen Katalogs |

**Links:** auf einen Tag setzen, nicht auf `main` oder einen anderen Branch. Ein Branch-Link zeigt nach jeder Änderung etwas anderes und bricht, wenn eine Datei verschoben wird. Muster:

`https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/blob/⟨Tag⟩/elements/⟨ordner⟩/⟨name⟩.yaml`

Dauerhaft archiviert ist nur die Zenodo-Fassung. Für eine Veröffentlichung deshalb immer auch den DOI angeben.

**Stände ohne Release:** Elemente, die in keinem Release enthalten sind, haben keinen DOI. Wer sie trotzdem nennen muss, verlinkt auf einen Commit (auf GitHub in der Dateiansicht die Taste `y` drücken) und kennzeichnet den Stand als unveröffentlichten Entwurf.

## 6 Was der Katalog nicht leistet

- Er ist nicht klinisch validiert und kein Medizinprodukt.
- Die Inhalte gibt es nur auf Deutsch.
- Er ordnet Elemente einer Versorgungsphase zu, nicht einzelnen Schritten des BPMN-Pfads.
- Er sagt nicht, ob ein Element in einem bestimmten System vorliegt oder über das Forschungsdatenportal Gesundheit abfragbar ist.
- Er enthält keine FHIR-Profile.
- Früherkennung, Diagnostik und Staging sowie Primärtherapie sind noch keine eigenen Phasen.
````

### 2.3 Änderungen im README

**Schnellstart (`README.md:21–26`; im Arbeitsstand unverändert).** Die erste Zeile ersetzen, zwei Zeilen ergänzen; die drei übrigen Zeilen bleiben:

````markdown
> - **Ein Datenelement nachschlagen:** [`docs/howto-use-catalog.md`](./docs/howto-use-catalog.md) erklärt, welche Sicht welche Frage beantwortet. Kurz: Übersicht je Phase in [`docs/phases-overview.md`](./docs/phases-overview.md), alle Definitionen in [`catalog/data-dictionary.md`](./catalog/data-dictionary.md), das vollständige Element in `elements/<ordner>/<name>.yaml` (Ordner: `follow-up`, `surveillance`, `palliative`, `primary-care`), Abkürzungen und Phasen im [`GLOSSARY.md`](./GLOSSARY.md).
> - **Machbarkeit prüfen oder einen Piloten planen:** [`docs/howto-use-catalog.md`](./docs/howto-use-catalog.md) §3 und §4.
> - **Den Katalog oder ein einzelnes Element zitieren:** [`docs/howto-use-catalog.md`](./docs/howto-use-catalog.md) §5.
````

Grund für `<ordner>` statt `<phase>`: Der Pfad `elements/followup/smokingStatus.yaml` auf `main` liefert HTTP 404, der Pfad mit `follow-up` am Tag `v0.1.0-rc.2` liefert 200 (geprüft 2026-11-28).

**Abschnitt „Zitieren / Citation“ (`README.md:291–300`; im Arbeitsstand Zeilen 339–348).** Der erste Satz empfiehlt den Concept-DOI. Vorschlag für den Ersatz:

````markdown
Bitte den **Versions-DOI** des verwendeten Release zitieren. Der DOI-Badge oben und der Concept-DOI zeigen stets auf die neueste archivierte Fassung; sie eignen sich, wenn der Katalog als Ganzes gemeint ist. Wie man ein einzelnes Element zitiert, steht in [`docs/howto-use-catalog.md`](./docs/howto-use-catalog.md) §5.
````

Das deckt sich mit der Zenodo-Hilfe: Der Versions-DOI steht für eine bestimmte Fassung, der Concept-DOI für alle Fassungen; in Zitaten ist der Versions-DOI der Normalfall, der Concept-DOI passt für ein sich entwickelndes Artefakt [Q6].

**Tabelle „Aggregierte Sichten“:** eine Zeile für `docs/howto-use-catalog.md` ergänzen.

### 2.4 Was geprüft wurde

- Das Python-Beispiel (10 Zeilen) lief ohne Fehler in einer Kopie des Arbeitsverzeichnisses: followup 49 Mappings in 28 Elementen, palliative 10 in 5, primarycare 73 in 38, surveillance 21 in 10; Summe 153, wie in `catalog/statistics.md`. Es lief auch gegen eine Kopie des Tags `v0.1.0-rc.2` (51 Elemente): followup 17 in 12, palliative 3 in 3, surveillance 10 in 5.
- Das CSV-Beispiel liefert für `followup` und `obds` 7 Elemente: `brainMriFinding`, `ctThoraxFinding`, `curativeRecurrencePotential`, `curativeTreatmentModality`, `ecogPerformanceStatus`, `prophylacticCranialIrradiationStatus`, `recurrenceOrSecondPrimary`. Das ist die Aufgabe (b) der Rolle „recherche“, die im Prüfbericht als „nicht gelöst“ steht; für MII-KDS sind es in `followup` 22 Elemente.
- Die Werte des Zitierbeispiels stimmen mit dem Tag überein: `smokingStatus` hat dort `id` `…v0.1`, Version 0.1.0 und dieselbe `uuid` wie heute. Der Zenodo-Datensatz 21106995 trägt die Version `v0.1.0-rc.2`, Datum 2026-07-01, Concept-DOI 10.5281/zenodo.21083229 [Q7].
- `data_flows` ist bei 54 von 112 Elementen gefüllt (primarycare 38, followup 13, surveillance 2, palliative 1).
- **Hinweis aus der Nachprüfung bei der Aufbereitung (2026-11-28):** Beide Beispiele liefen am Arbeitsstand mit denselben Ergebnissen. In `catalog/data-dictionary.csv` tragen Spaltennamen einen Marker: `*` für eine Pflichtangabe im Schema, `+` für eine empfohlene Angabe (`phase*`, `cardinality*`, `publication_status*`, `trigger+`, `frequency_pattern+`, `responsible_role+`). Der Entwurf in 2.2 nennt die Spalten ohne Marker. Beim Übernehmen einen Satz dazu ergänzen. Die drei Langformat-Tabellen haben Spaltennamen ohne Marker.

### 2.5 Offen und Abhängigkeiten

- Das Zitierbeispiel nutzt `v0.1.0-rc.2`, weil es das letzte Release mit DOI ist. Diese Fassung ist inhaltlich überholt (Paket 1). Beim Release `v0.2.0-rc.1` das Beispiel umstellen.
- 61 der 112 Elemente, darunter alle 38 der Phase `primarycare`, stehen in keinem Release. Sie sind bis zum nächsten Release nicht per DOI zitierbar.
- GitHub erlaubt in Datei-Links jede Kennung, die sich zu einem Commit auflösen lässt, auch Tags; der Stand am Kopf eines Branches kann sich ändern [Q8]. Ein Tag lässt sich technisch verschieben. Streng unveränderlich ist nur der Commit-Link; dauerhaft archiviert ist nur Zenodo.
- Die Weboberfläche der GitHub-Codesuche wurde nicht geprüft (Login nötig). Laut GitHub-Dokumentation sind nicht alle Repositorys indiziert, und durchsucht wird nur der Standard-Branch [Q9, Q10]. Ob eine Anfrage beim GitHub-Support die Indizierung auslöst: nicht bestätigt.

## 3 Teil (b) — Glossar-Abschnitt „Versorgungsphasen des Katalogs“

### 3.1 Befund: vier Lesarten von „Surveillance“

| Nr. | Wo | Bedeutung | Beleg |
| --- | --- | --- | --- |
| 1 | Katalog, Phasenwert `surveillance` | Verlaufskontrolle **unter** laufender, palliativ intendierter Systemtherapie im Stadium IV | `schemas/data-element.schema.json:50`; `docs/phases-overview.md:48–50` |
| 2 | Englische Fachsprache | Beobachten ohne Behandlung, und: Suche nach frühen Zeichen eines Rückfalls. Die ASCO-Leitlinie von 2020 nennt so die Bildgebung **nach** kurativ intendierter Therapie im Stadium I–III. | NCI Dictionary [Q1]; ASCO-Leitlinie [Q5] |
| 3 | Schwester-Repo, übergreifendes BPMN-Modell | Aufgabe „Nachsorge, Follow-up [LC SoS 10.3.2], Surveillance“, also **nach** Therapieende | `models/lung-cancer-overarching-pathway.bpmn` im Pfad-Repo (Commit `93c3925`, `version.txt` 0.6.3-rc.1) [Q25] |
| 4 | Fünf Elemente des Katalogs | „active surveillance“: MRT-Überwachung des Gehirns **statt** prophylaktischer Schädelbestrahlung; in `treatmentStatus` zusätzlich als Antwortwert „Active surveillance (watchful waiting)“ | `brainMriFinding`, `brainMriHighRisk`, `prophylacticCranialIrradiationStatus`, `brainMriUnderTherapy`, `treatmentStatus` |

Lesart 2 beschreibt genau die Katalog-Phase `followup`. Wer in einem englischen Text „surveillance“ für die Katalog-Phase `surveillance` schreibt, wird falsch verstanden. Das NCI definiert „follow-up care“ als Versorgung nach Abschluss der Behandlung [Q2] und „active surveillance“ als Beobachten ohne Behandlung [Q3]; beides passt nicht zu einer Phase unter laufender Therapie.

Zwei weitere Wörter sind doppelt belegt:

- **„palliativ“** meint im Katalog einmal die Therapieintention („palliative Systemtherapie“, Phase `surveillance`) und einmal die Palliativversorgung (Phase `palliative`). Beides kann gleichzeitig laufen.
- **„Follow-up“**: Die S3-Leitlinie nennt auch den Plan im Stadium IV „Verlaufsplan/Follow-up-Plan“ (Empf. 16.2, zitiert in `elements/surveillance/structuredSurveillancePlan.yaml`). Und im Nachsorge-Modell des Pfad-Repos heißt eine Gruppe „Verlaufsbeobachtung“, obwohl sie Teil der Nachsorge ist.

Die S3-Leitlinie selbst zieht die Grenze sauber, und der Katalog folgt ihr: Empf. 16.1 gilt „nach Abschluss einer multimodalen Therapie (Stadium I–IIIC, OMD)“ mit lokal ablativem Verfahren, Empf. 16.2 „im Verlauf einer systemischen Therapie (Stadium IVA, IVB)“ (Zitate in `structuredFollowUpPlan.yaml` und `structuredSurveillancePlan.yaml`). Diese Grenze steht bisher nirgends in der Doku.

### 3.2 Entwurf für `GLOSSARY.md`

Als neuer Abschnitt nach §21. Achtung Nummer: PR #16 legt ebenfalls einen §21 an (`docs/audit-log.md` §16.6 Nr. 19); die Nummer beim Zusammenführen prüfen. Die Tabelle „Namen“ deckt sich mit der Phasentabelle aus Paket 4; es sollte nur eine geben, und zwar hier.

````markdown
## 22 Versorgungsphasen des Katalogs — `phase` (projekt-eigenes Vokabular)

Jedes Element gehört zu genau einer von vier Phasen. Drei davon sind Abschnitte der Versorgung. Die vierte, `primarycare`, ist eine Sicht: Sie sammelt Basisdaten, die in allen Abschnitten gebraucht werden. Die Phasen bilden keine lückenlose Zeitachse. Früherkennung, Diagnostik und Staging sowie Primärtherapie fehlen noch, und Palliativversorgung kann parallel zur Systemtherapie laufen.

> **Achtung „Surveillance“:** Im Katalog heißt `surveillance` die Verlaufskontrolle **unter** Systemtherapie im Stadium IV. Im englischen Schrifttum meint „surveillance“ meist die Nachsorge **nach** kurativ intendierter Therapie (z. B. ASCO-Leitlinie „Lung Cancer Surveillance After Definitive Curative-Intent Therapy“, 2020). Das entspricht der Katalog-Phase `followup`. In englischen Texten für die Katalog-Phase `surveillance` deshalb „on-treatment monitoring“ schreiben, nicht „surveillance“. Daneben steht „active surveillance“ in einigen Elementen für die MRT-Überwachung des Gehirns anstelle einer prophylaktischen Schädelbestrahlung.

**Namen einer Phase**

| Ordner unter `elements/` | Wert in `phase`, CSV und `id` | Titel in Übersicht, Excel-Vorlage und Issue-Formular | BPMN-Modell im Pfad-Repo (`models/…`) |
| --- | --- | --- | --- |
| `follow-up` | `followup` | Onkologische Nachsorge (kurativ behandelt) | `lung-cancer-aftercare-pathway.bpmn` |
| `surveillance` | `surveillance` | Verlaufsbeobachtung / Surveillance (unter Systemtherapie) | kein eigenes Modell; fällt in den Abschnitt Behandlung (`lung-cancer-treatment-pathway.bpmn`) |
| `palliative` | `palliative` | Palliativversorgung | `lung-cancer-palliative-care-pathway.bpmn` (Entwurf) |
| `primary-care` | `primarycare` | Hausärztliche Versorgung / sektorenübergreifende Basisdaten | kein eigenes Modell; hausärztliche Anteile stehen in mehreren Modellen |

**Definitionen**

| | `followup` | `surveillance` | `palliative` | `primarycare` |
| --- | --- | --- | --- | --- |
| **Definition** | Nachsorge nach abgeschlossener, kurativ intendierter Therapie mit lokal ablativem Verfahren (Operation, Strahlentherapie, Radiochemotherapie) | Verlaufskontrolle unter oder nach palliativ intendierter Systemtherapie im Stadium IV | Allgemeine und spezialisierte Palliativversorgung bei nicht heilbarer Erkrankung | Hausärztliche Sicht und sektorenübergreifende Basisdaten für Übergabe und Langzeitbegleitung |
| **Eingeschlossen** | Nachsorgeplan und -termine, Bildgebung und Lungenfunktion in der Nachsorge, Therapiefolgen, Erkennen von Rezidiv und Zweittumor, Rauchstatus und Entwöhnung, Rehabilitation, Psychoonkologie, Abschlussbericht, Übergang in die Früherkennung | Verlaufsplan und Visiten, Restaging und Ansprechen, Nebenwirkungen, Labor, Therapieregime und Therapielinie, Erhaltungstherapie, therapiefreie Beobachtung nach Erstlinientherapie, molekulare Resistenztestung, Symptom-Selbsteinschätzung, Anbindung an die Palliativmedizin | Symptome und Belastungen, Funktionsstatus, Komplexität und Versorgungsstufe, Krankheitsphase, vorausschauende Versorgungsplanung, Angehörigenbelastung, Sterbephase | Stammdaten, Krebsdiagnose mit Stadium und Histologie, bisherige Therapie und Therapiestatus, Befund- und Arztbriefe, Medikation, Impfstatus, soziale Situation, Überweisung, Arbeitsunfähigkeit |
| **Nicht eingeschlossen** | Kontrolle unter laufender Systemtherapie im Stadium IV (→ `surveillance`) | Nachsorge nach kurativer Therapie (→ `followup`); Symptom- und Belastungserfassung der Palliativversorgung (→ `palliative`) | Steuerung und Kontrolle der tumorspezifischen Therapie (→ `surveillance`) | — (keine zeitliche Grenze) |
| **Beispiele** | `structuredFollowUpPlan`, `ctThoraxScan`, `recurrenceOrSecondPrimary` | `surveillanceVisit`, `recistResponse`, `adverseEventCtcae` | `painIntensityNrs`, `palliativeCareTier`, `advanceCarePlanning` | `cancerDiagnosis`, `currentMedicationPlan`, `dischargeOrVisitReport` |
| **Englisch** | follow-up care after curative-intent treatment (im Schrifttum oft „surveillance“) | on-treatment monitoring during palliative-intent systemic therapy (nicht „surveillance“) | palliative care (general and specialist) | primary care view; cross-sector core data |
| **Anker in den Quellen** | S3-LL Lungenkarzinom Empf. 16.1, 16.7; Onkopedia NSCLC Kap. 8.1, SCLC Kap. 10.2 | S3-LL Lungenkarzinom Empf. 16.2, 16.9; Onkopedia NSCLC Kap. 8.2 | S3-LL Palliativmedizin Kap. 5 | Expert:innen-Erhebung Allgemeinmedizin / LoTeCaS-GP |

**Wohin gehört was?**

| Situation | Phase | Elemente |
| --- | --- | --- |
| Rezidiv oder Zweittumor wird in der Nachsorge entdeckt | `followup` | `recurrenceOrSecondPrimary`, `curativeRecurrencePotential` |
| Erhaltungstherapie im Stadium IV | `surveillance` | `surveillanceVisit`, `systemicTherapyRegimen` |
| Therapiefreie Beobachtung nach Erstlinientherapie im Stadium IV | `surveillance` | `surveillanceVisit` |
| Palliativversorgung parallel zur tumorspezifischen Therapie | `palliative` und `surveillance` zugleich; die Anbindung selbst steht in `surveillance` | `earlyPalliativeReferral` |
| Sterbephase | `palliative` | `dyingPhaseDiagnosed`, `illnessPhase` |
| Diagnose, TNM-Stadium, Histologie, Lokalisation | `primarycare`, weil es noch keine Phase Diagnostik gibt | `cancerDiagnosis`, `tnmStage`, `tumorHistology`, `tumorLocalisation` |
| Übergang in die Lungenkrebs-Früherkennung nach fünf Jahren Nachsorge | `followup`; die Früherkennung selbst ist noch keine Phase | `screeningProgramEnrolment` |
| Lebensqualität | `surveillance` und `palliative` | `qolEortcQlqC30`, `qualityOfLifeScore` |
| Leistungs- und Funktionsstatus (ECOG) | `followup`, `surveillance` und `palliative` | `ecogPerformanceStatus`, `ecogPerformanceStatusSurveillance`, `functionalStatus` |

Wer nach einem Konzept sucht, sucht deshalb in allen Phasen und immer auch in `primarycare`.

**Wörter mit zwei Bedeutungen:** „palliativ“ steht für die Therapieintention (palliative Systemtherapie, Phase `surveillance`) und für die Palliativversorgung (Phase `palliative`). „Follow-up“ steht in der S3-Leitlinie für die Nachsorge (Empf. 16.1) und für den Verlaufsplan im Stadium IV (Empf. 16.2).
````

### 3.3 Dieselbe Klarstellung an den Quellen der Namen

Damit der Hinweis auch in Exporten steht, schlägt die Gegenprüfung im Prüfbericht vom 2026-11-27 vor, ihn in die Schema-Beschreibung zu schreiben. Vier Stellen, alle ohne Wirkung auf IDs oder Validierung:

| Stelle | Heute | Vorschlag |
| --- | --- | --- |
| `schemas/data-element.schema.json:50`, `phase.description` | „… surveillance = Verlaufsbeobachtung unter Systemtherapie; …“ | „… followup = Nachsorge nach kurativ intendierter Therapie (engl. follow-up care; im englischen Schrifttum oft ‚surveillance‘); surveillance = Verlaufskontrolle unter oder nach palliativ intendierter Systemtherapie im Stadium IV (engl. on-treatment monitoring; NICHT ‚surveillance‘ im Sinne der Nachsorge nach kurativer Therapie); palliative = Palliativversorgung (kann parallel zur Systemtherapie laufen); primarycare = hausärztliche Sicht und sektorenübergreifende Basisdaten (kein Zeitabschnitt). Definitionen: GLOSSARY.md, Abschnitt Versorgungsphasen. …“ |
| `scripts/build-fhir-logical-models.py:191`, `PhasesCS` | `* #surveillance "Verlaufsbeobachtung unter Systemtherapie"` | `* #surveillance "Verlaufskontrolle unter Systemtherapie (Stadium IV)" "On-treatment monitoring during palliative-intent systemic therapy; not post-curative surveillance."` (dritte Zeichenkette = Definition des Codes) |
| `scripts/build-catalog.py:160–162`, Liste `phases` (Titel und Einleitung der Übersicht; im Arbeitsstand Konstante `PHASES`, Zeilen 43–45) | „Verlaufsbeobachtung / Surveillance (unter Systemtherapie)“ · „Datenelemente unter laufender palliativer Systemtherapie. …“ | „Verlaufskontrolle unter Systemtherapie (Stadium IV)“ · „Datenelemente zur Verlaufskontrolle unter oder nach palliativ intendierter Systemtherapie im Stadium IV, einschließlich Erhaltungstherapie und therapiefreier Beobachtung. Nicht gemeint ist die Nachsorge nach kurativer Therapie (englisch oft ‚surveillance‘); sie steht unter Onkologische Nachsorge. …“ |
| `scripts/_elicitation.py:63` (Excel-Auswahl) und `.github/ISSUE_TEMPLATE/new-data-element.yml:26` | „Verlaufsbeobachtung / Surveillance (unter Systemtherapie)“ | derselbe neue Titel; danach `templates/datenelement-erhebung.xlsx` neu erzeugen |

Zusätzlich sollte oben in `docs/phases-overview.md` die Tabelle „Namen einer Phase“ stehen. Sie kommt über die Phasenliste in `scripts/build-catalog.py` (im Arbeitsstand `PHASES`), nicht von Hand.

Zum deutschen Titel: „Verlaufskontrolle“ ist das Wort, das die Elemente selbst benutzen (`surveillanceVisit`: „Verlaufskontroll-Visite unter Systemtherapie“). „Verlaufsbeobachtung“ kollidiert mit der gleichnamigen Gruppe im Nachsorge-Modell des Pfad-Repos.

**Phasenwert umbenennen?** Das wäre brechend: 20 `id`s, der Ordner, alle Links, `related_elements` in anderen Elementen (z. B. `physicalExaminationFinding`), das ID-Muster im Schema. Empfehlung: jetzt nicht. Die Frage gehört in das klinische Review vor Version 1.0. Paket 4 kommt zum selben Ergebnis.

### 3.4 Fachlich offen (im Glossar nicht behauptet)

Diese Grenzen lassen sich aus dem Katalog nicht eindeutig ableiten. Sie brauchen eine klinische Entscheidung:

1. **Konsolidierungs- oder adjuvante Systemtherapie nach kurativer Lokaltherapie** (z. B. nach Radiochemotherapie im Stadium III). `systemicTherapyRegimen` (Phase `surveillance`) schließt laut Definition „Erhaltungs- und Konsolidierungstherapie“ ein. Der Nachsorgeplan dieser Patient:innen liegt in `followup` (`ctThoraxScan` nennt die CT vor Konsolidierung). Wohin gehören Toxizität und Labor in dieser Zeit?
2. **Behandlung eines Rezidivs.** Die Entdeckung steht in `followup`. Wird das Rezidiv systemisch im Stadium IV behandelt, passen die Elemente aus `surveillance`; nach erneuter kurativer Therapie wieder `followup`. Das ist eine Ableitung aus den Triggern, keine dokumentierte Regel.
3. **Die englischen Entsprechungen** sind Vorschläge des Agenten. „on-treatment monitoring“ ist kein Begriff aus einer Leitlinie; die Wahl stützt sich auf die NCI-Definition von „monitor“ (regelmäßig beobachten und prüfen) [Q4]. Fachlich und sprachlich zu bestätigen.
4. **`primarycare` als Phase.** Der Wert ist ein Setting, kein Abschnitt. Ob ein zusätzliches Merkmal „Setting“ sinnvoll ist, behandelt Paket 4.

### 3.5 Gleiche Konzepte in mehreren Phasen

Der Prüfbericht nennt ECOG (dreifach, ohne Verweis von `functionalStatus`). Die Auswertung der Codings bestätigt das und zeigt den Umfang:

- 293 verschiedene Standardcodes (ohne KDL und lokale Codes). 40 davon stehen in Elementen aus mindestens zwei Phasen.
- Bei 24 dieser 40 gibt es mindestens ein Elementpaar ohne direkten Eintrag in `related_elements`. Das ist eine Kandidatenliste, keine Fehlerliste: Geteilte Antwortwerte wie „Patient's condition stable“ brauchen keinen Verweis.
- Klare Kandidaten für einen Verweis: `functionalStatus` ↔ `ecogPerformanceStatus` / `ecogPerformanceStatusSurveillance` (LOINC 89262-0 „ECOG Performance Status [Interpretation]“, SNOMED CT 423740007); `brainMriHighRisk` ↔ `brainMriUnderTherapy` (LOINC 24590-2 „MR Brain“, OPS 3-800, 3-820); `laboratoryTestFollowUp` ↔ `laboratoryPanelSurveillance` (SNOMED CT 15220000); `ctThoraxScan` ↔ `restagingImagingDate` (SNOMED CT 169069000, OPS 3-222).
- Von 145 Einträgen in `related_elements` zeigen 55 in eine andere Phase. Die Verknüpfung über Phasen ist also üblich; sie ist nur unvollständig.

Vorschlag: Das Stichwortverzeichnis aus Teil (c) bekommt einen generierten Abschnitt „Gleiche Codes in mehreren Phasen“ (aus `value_set.codings`, etwa 25 Zeilen Code). Fehlende Verweise ergänzt die Maintainer:in je Element.

### 3.6 Aufwand, Dateien, Zustimmung

| Schritt | Aufwand | Dateien | Zustimmung |
| --- | --- | --- | --- |
| Glossar-Abschnitt | S | `GLOSSARY.md` | Doku-Änderung, nicht je Element |
| Beschreibungstexte und Titel (3.3) | S | Schema (nur `description`), drei Skripte, Issue-Formular, Excel-Vorlage neu erzeugen, generierte Sichten neu erzeugen | Schema- und Doku-Änderung, nicht je Element |
| Fehlende `related_elements` | S–M | je Kandidat zwei YAMLs | ja, je Element |
| Abschnitt „Gleiche Codes in mehreren Phasen“ | S | `scripts/build-catalog.py` | nein |

## 4 Teil (c) — Schlagworte

### 4.1 Befund

Die Schlagworte tragen heute keine Information: 112 von 112 Elementen haben `Lungenkarzinom` und den Phasenwert, 7 zusätzlich `result-artifact`. Der Importer schreibt genau dieses Paar fest (`scripts/import-elicitation-workbook.py:170`). Die Vorlage nennt als Beispiel `Lungenkarzinom`, `Nachsorge` (`schemas/TEMPLATE.element.yaml:96–98`). Eine Regel gibt es nicht.

Das Feld ist ein Metadatum nach ISO 13972 („Keywords“; laut Schema-Beschreibung Pflicht, 1..*; am Normtext nicht geprüft, er ist kostenpflichtig). Zum Vergleich: openEHR beschreibt dasselbe Feld als Schlagworte, die eine Ressource kennzeichnen und zum Indizieren und Suchen dienen, und führt sie je Sprache [Q17].

### 4.2 Regel für `iso13972_metadata.keywords` (Entwurf für `docs/howto-add-element.md`, Schritt B4)

````markdown
**Schlagworte (`iso13972_metadata.keywords`)** sind Suchbegriffe: Wörter, unter denen jemand das Element erwarten würde.

1. **4 bis 10 Schlagworte je Element.** Zuerst deutsch, dann englisch.
2. **Deutsch:** der Kernbegriff und seine Synonyme, auch Alltagswörter (Atemnot, Dyspnoe, Luftnot; Rezidiv, Rückfall). Substantive im Singular, Großschreibung wie im Wörterbuch.
3. **Englisch:** zwei bis vier gängige Begriffe, klein geschrieben (dyspnea, breathlessness). Wo ein SNOMED-CT- oder LOINC-Code am Element hängt, dessen Anzeigetext als Ausgangspunkt nehmen.
4. **Instrumente und Abkürzungen** in der Schreibweise des Glossars (ECOG, NRS, PHQ-9).
5. **Nicht als Schlagwort:** Codes, Leitlinien, Rollen, Frequenzen, der Elementname. Dafür gibt es eigene Felder.
6. **Kein Schlagwort für Dinge, die das Element nicht erfasst.** Deckt ein Element einen Begriff nur am Rand ab, gehört der Begriff in die Liste „Bekannte Lücken“ des Stichwortverzeichnisses, nicht in die Schlagworte.
7. `Lungenkarzinom` und der Phasenwert bleiben stehen; das Stichwortverzeichnis übergeht sie. `result-artifact` kennzeichnet weiterhin Ergebnis-Elemente.
````

Dazu drei kleine technische Schritte:

- `scripts/validate.py`: Warnung, wenn ein Element nur `Lungenkarzinom`, einen Phasenwert oder `result-artifact` als Schlagwort hat; Fehler bei doppelten Schlagworten.
- `schemas/TEMPLATE.element.yaml`: das Beispiel an die Regel anpassen.
- `docs/howto-add-element.md` §C: „Schlagworte“ in die Liste der nicht brechenden Änderungen aufnehmen (Patch). Heute nennt die Liste sie nicht.

**Keine Schema-Änderung nötig.** `keywords` bleibt eine flache Liste von Zeichenketten. Eine Trennung nach Sprache (`keywords_en`) wäre sauberer, bräuchte aber ein neues Feld; sie lohnt erst, wenn `label_en` und englische Definitionen kommen (Paket 8).

**Warum von Hand und nicht nur generiert?** Die Gegenprüfung im Prüfbericht schlägt vor, Schlagworte aus vorhandenen Feldern zu erzeugen. Das liefert englische Begriffe aus den Anzeigetexten, aber keine Synonyme: „Fatigue“, „Rückfall“, „Luftnot“ oder „Krankschreibung“ stehen in keinem Feld. Der Mittelweg: Ein Agent entwirft die Schlagworte je Phase aus Bezeichnung, Definition und Anzeigetexten; die Maintainer:in gibt sie tabellenweise frei.

### 4.3 Vorschlag für 12 Beispiel-Elemente

Vorschlag des Agenten, nicht klinisch geprüft. „Neu auffindbar“ zählt die Schlagworte, die heute weder in `label_de` noch in `definition_de` des Elements stehen.

| Element | Phase | Bezeichnung | Deutsch | Englisch | Neu auffindbar |
| --- | --- | --- | --- | --- | --- |
| `smokingStatus` | followup | Rauchstatus | Rauchen, Tabakkonsum, Raucherstatus, Nikotin, E-Zigarette, Passivrauchen | smoking status, tobacco use, e-cigarette | 7 von 9 |
| `ctThoraxScan` | followup | CT Thorax in der Nachsorge | Computertomographie, Thorax-CT, Bildgebung, Verlaufsdiagnostik | chest CT, computed tomography, surveillance imaging | 5 von 7 |
| `recurrenceOrSecondPrimary` | followup | Rezidiv oder Zweittumor | Rezidiv, Rückfall, Lokalrezidiv, Fernmetastase, Metastasierung, Zweitkarzinom, Zweittumor | recurrence, relapse, metastasis, second primary cancer | 6 von 11 |
| `patientReportedSymptomWeb` | surveillance | Web-basierte Selbsteinschätzung von Symptomen (PROM) | PROM, ePRO, Selbsteinschätzung, Symptomtagebuch, Atemnot, Schmerz, Husten, Müdigkeit, Fatigue, Erschöpfung | patient-reported outcome, symptom monitoring, fatigue | 7 von 13 |
| `adverseEventCtcae` | surveillance | Unerwünschtes Ereignis (CTCAE) | Nebenwirkung, Toxizität, unerwünschtes Ereignis, CTCAE | adverse event, side effect, toxicity | 5 von 7 |
| `weightChangePercent` | surveillance | Gewichtsverlust (%) | Gewichtsverlust, Gewichtsabnahme, Mangelernährung, Kachexie, Tumorkachexie, Ernährungszustand | weight loss, malnutrition, cachexia | 5 von 9 |
| `painIntensityNrs` | palliative | Tumorschmerz-Intensität (NRS 0–10) | Schmerz, Tumorschmerz, Schmerzintensität, Schmerzskala, NRS | pain, cancer pain, pain intensity, numeric rating scale | 5 von 9 |
| `dyspneaIntensityNrs` | palliative | Atemnot-Intensität (NRS 0–10) | Atemnot, Dyspnoe, Luftnot, Kurzatmigkeit, NRS | dyspnea, breathlessness, shortness of breath | 6 von 8 |
| `functionalStatus` | palliative | Funktionsstatus (AKPS / ECOG) | Funktionsstatus, Allgemeinzustand, Leistungsstatus, ECOG, AKPS, Karnofsky-Index, Barthel-Index, ADL | performance status, functional status, activities of daily living | 4 von 11 |
| `socialSituation` | primarycare | Soziale Situation | Sozialanamnese, Wohnsituation, Pflegebedarf, Unterstützungsbedarf, Angehörige, Berufstätigkeit | social history, living situation, care needs, caregiver | 8 von 10 |
| `currentMedicationPlan` | primarycare | Aktuelle Medikation / Medikationsplan (BMP/eMP) | Medikation, Medikationsplan, Arzneimittel, Dauermedikation, BMP, eMP | medication, medication plan, medication list | 5 von 9 |
| `workIncapacityCertificate` | primarycare | Arbeitsunfähigkeit (AU) | Arbeitsunfähigkeit, AU, eAU, Krankschreibung, Krankmeldung | sick leave, work incapacity, sick note | 5 von 8 |

Zwei Hinweise zu den Beispielen:

- `ctThoraxScan` bekommt „surveillance imaging“, weil englische Leser:innen die Nachsorge-CT unter diesem Wort suchen [Q5]. Das Schlagwort ist richtig, obwohl das Element in der Phase `followup` liegt. Der Glossar-Abschnitt aus Teil (b) erklärt den Widerspruch.
- „Pflegegrad“ steht bewusst nicht bei `socialSituation` (Regel 6). Das Element erfasst Unterstützungsbedarf, nicht den Pflegegrad nach SGB XI; dafür gibt es Issue #32.

Hochrechnung: 111 Schlagworte für 12 Elemente, also etwa 9 je Element und rund 1000 für den Katalog.

### 4.4 Liste „Bekannte Lücken“ (Entwurf)

Eine kleine, von Hand gepflegte Liste, die das Stichwortverzeichnis mit ausgibt. Vorschlag für den Ort: `docs/keyword-gaps.yaml` (Begriff, nächstliegende Elemente, Issue). Startinhalt:

| Suchbegriff | Stand im Katalog | Issue |
| --- | --- | --- |
| Pflegegrad (SGB XI), Pflegebedürftigkeit | kein eigenes Element; am Rand: `socialSituation` (Unterstützungsbedarf), `ongoingSupportiveServices` (Pflegedienst) | #32 |
| Fatigue, Müdigkeit, Erschöpfung | kein eigenes Element; als Beispiel-Symptom in `patientReportedSymptomWeb`; im offenen Punkt 2 von `postTherapyComplication` als Beratungsanlass genannt | keines (Issue-Suche „Fatigue“: 0 Treffer am 2026-11-28) |
| Sterbephase: was wird noch erhoben? | `dyingPhaseDiagnosed`, `illnessPhase`; Regel offen | #30 |
| Lokalisation eines Rezidivs | in `recurrenceOrSecondPrimary` nicht getrennt erfasst | #31 |

Weitere Einträge ergeben sich beim Durchgehen der 16 Issues.

### 4.5 Lohnt ein generiertes Stichwortverzeichnis?

**Ja, aber erst mit gepflegten Schlagworten.** Begründung:

- Die GitHub-Codesuche fällt aus (Abschnitt 1) und erfasst ohnehin nur `main` [Q9, Q10].
- Ohne Schlagworte brächte die Seite wenig: `catalog/data-dictionary.md` enthält schon Bezeichnung und Definition und lässt sich mit Strg+F durchsuchen. Der Mehrwert sind Synonyme, englische Begriffe und die Liste der Lücken.
- Der Aufwand ist klein: etwa 40 Zeilen in `scripts/build-catalog.py`, eine generierte Datei `docs/keyword-index.md`, ein Eintrag in `--check`.

Aufbau: (1) alphabetische Tabelle Begriff → Elemente mit Phase und Link; (2) „Bekannte Lücken“ aus 4.4; (3) „Gleiche Codes in mehreren Phasen“ aus 3.5. Muster, erzeugt aus den Vorschlägen in 4.3:

| Begriff | Elemente |
| --- | --- |
| Atemnot | `patientReportedSymptomWeb` (surveillance), `dyspneaIntensityNrs` (palliative) |
| Erschöpfung | `patientReportedSymptomWeb` (surveillance) |
| Fatigue | `patientReportedSymptomWeb` (surveillance) |
| Krankschreibung | `workIncapacityCertificate` (primarycare) |
| Luftnot | `dyspneaIntensityNrs` (palliative) |
| NRS | `painIntensityNrs` (palliative), `dyspneaIntensityNrs` (palliative) |
| Rückfall | `recurrenceOrSecondPrimary` (followup) |
| Schmerz | `patientReportedSymptomWeb` (surveillance), `painIntensityNrs` (palliative) |
| surveillance imaging | `ctThoraxScan` (followup) |

### 4.6 Aufwand, Dateien, Zustimmung

| Schritt | Aufwand | Dateien | Zustimmung |
| --- | --- | --- | --- |
| Regel, Vorlage, Validator-Warnung | S | `docs/howto-add-element.md`, `schemas/TEMPLATE.element.yaml`, `scripts/validate.py`, `scripts/import-elicitation-workbook.py` | Doku und Skripte, nicht je Element |
| Schlagworte für 112 Elemente | M | 112 YAMLs, generierte Sichten, FHIR-Ausgabe | **ja, je Element**; praktikabel als vier Tabellen (eine je Phase) zum Abhaken |
| Stichwortverzeichnis und Lückenliste | S | `scripts/build-catalog.py`, `docs/keyword-index.md` (neu), `docs/keyword-gaps.yaml` (neu), README-Tabelle | nein |

**Zeitpunkt:** Vor dem Tag `v0.2.0-rc.1` kostet das keinen Versionssprung. Bezugspunkt ist die zuletzt veröffentlichte Fassung, mehrere Änderungen zwischen zwei Releases ergeben einen Sprung, und Elemente ohne Release bleiben bei 0.1.0 (`docs/howto-add-element.md:207–209`). Nach dem Release bräuchte jedes der 112 Elemente einen Patch-Sprung.

## 5 Teil (d) — Offene Punkte auffindbar machen und mit Issues verknüpfen

### 5.1 Befund

- 125 Einträge in 83 Elementen, nur im YAML lesbar. Die CSV nennt die Anzahl (`n_open_issues`), nicht den Inhalt.
- Kein Eintrag verweist auf ein GitHub-Issue. Umgekehrt nennen 13 der 16 Issues unter „Fundorte“ zusammen 38 Elemente; 32 davon haben eigene Einträge in `issues` (49 Einträge). 6 Elemente stehen in einem Issue, haben aber selbst keinen offenen Punkt: `bronchoscopyFollowUp`, `immuneRelatedAdverseEvent`, `petCtFollowUp`, `reasonForEncounter`, `structuredSurveillancePlan`, `tobaccoCessationCounselling`.
- 71 der 125 Texte beginnen mit einem Stichwort vor einem Doppelpunkt. Viele davon taugen nicht als Titel („Stand 2026-11-25“, der Elementname). Eine automatisch gekürzte Liste ist deshalb nur ein erster Schritt (Beispiel in 5.5).
- Die Fundorte der Issues sind als Verknüpfung zu grob: Issue #19 nennt `functionalStatus` nur als Muster, Issue #30 nennt `patientReportedSymptomWeb` am Rand.

### 5.2 Sofortschritt ohne Änderung an Elementen und Schema

`scripts/build-catalog.py` erzeugt zusätzlich `docs/open-issues.md`:

- eine Zeile je Eintrag: Element (Link zur YAML), Phase, laufende Nummer, Kurztext, Länge, Link „Issues zum Element“;
- gruppiert nach Phase, darüber eine Zeile mit den Summen;
- der Link „Issues zum Element“ ist eine Suche: `https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues?q=is%3Aissue+⟨name⟩`. Er braucht keine Pflege. Die Suche über die API liefert z. B. für `followUpInterval` die Issues #17, #21, #23, #28, für `socialSituation` #32, für `recurrenceOrSecondPrimary` #21 und #31 (geprüft 2026-11-28; die Weboberfläche wurde nicht geprüft).

Das löst die Auffindbarkeit und `docs/audit-log.md` §16.6 Nr. 10 (erster Punkt). Art und Tragweite fehlen dann noch.

### 5.3 Zwei Optionen für Art, Tragweite und Verweis

| | **Option A: Präfix im Text** | **Option B: Objekt statt Text** |
| --- | --- | --- |
| Form im YAML | `- "[modell\|blockierend\|#28] Granularität vereinheitlichen: …"` | `- {title: "Granularität vereinheitlichen", type: modell, impact: blockierend, github_issues: [28], text: "…"}` |
| Schema | unverändert (`items: {type: string}`) | `items: oneOf [string, object]`; Objekt mit Pflichtfeld `text`, Enums für `type` und `impact`; abwärtskompatibel |
| Prüfung | Regel in `scripts/validate.py` (Muster des Präfixes, erlaubte Werte); zuerst Warnung, später Fehler | durch das Schema selbst |
| Skripte anpassen | `build-catalog.py` (Präfix lesen, neue Liste) | `build-catalog.py`; `scripts/build-fhir-logical-models.py:618` (schreibt heute jeden Eintrag als Zeichenkette); das Logical Model (`issues` ist dort `string`); `schemas/TEMPLATE.element.yaml` |
| Bestehende 125 Texte | bleiben gültig; Präfix kommt schrittweise dazu | bleiben gültig; Umstellung schrittweise |
| Lesbarkeit im YAML | eine Zeile mehr Zeichen, Text bleibt Fließtext | mehrzeilig, klar getrennt |
| Fehleranfällig? | ja, Tippfehler im Präfix fängt nur der Validator | nein |
| Wirkung auf Exporte | das Präfix steht in FHIR-Ausgabe und in allem, was den Text kopiert | sauber trennbar |
| Zustimmung | Einstufung je Element | Einstufung je Element, dazu Schema-Änderung |
| Späterer Wechsel | A → B geht mechanisch per Skript | — |
| Aufwand ohne Einstufung | S | M |

**Empfehlung:** Sofortschritt jetzt. Für die Einstufung Option A, weil sie das Schema nicht anfasst und sich später verlustfrei in B überführen lässt. **Ausnahme:** Wenn Paket 5 das Schema ohnehin ändert (Rolle der Codings), dann gleich Option B im selben Schritt; zwei Konventionen nacheinander wären unnötig.

In beiden Optionen sollte jeder Eintrag einen **Kurztitel** bekommen (bis etwa 60 Zeichen, vor dem ersten Doppelpunkt). Ohne ihn bleibt die Liste schwer lesbar.

### 5.4 Vokabular (Entwurf)

**Art** — angelehnt an die Titel-Präfixe der vorhandenen GitHub-Issues (`[Fachlich]`, `[Modell]`, `[Terminologie]`, `[Doku]`):

| Wert | Bedeutung |
| --- | --- |
| `fachlich` | klinische Frage: Definition, Anlass, Frequenz, Leitlinienlage, Rückmeldung aus der Erhebung |
| `modell` | Datentyp, Kardinalität, Aufteilung, Beziehungen, Abbildung auf FHIR, oBDS oder MII |
| `terminologie` | Codes, Value Set, fehlende oder unpassende Kodierung |
| `doku` | Formulierung, Quelle, Aktualität, Verweis |

**Tragweite** — aus Sicht einer Person, die das Element nutzen will:

| Wert | Bedeutung | Faustregel |
| --- | --- | --- |
| `blockierend` | Das Element ist bis zur Klärung nicht verlässlich nutzbar. | Datentyp, Kardinalität, Wertemenge oder Bedeutung sind offen. |
| `wichtig` | Nutzbar, aber mit einer bekannten Einschränkung für Auswertung oder Mapping. | Die Klärung kann Werte oder Zuordnungen ändern. |
| `hinweis` | Hintergrund oder Beobachtungspunkt ohne Folge für die Nutzung. | Aktualität einer Quelle, mögliche Ergänzung. |

Wer einstuft, ist zu klären. `fachlich`/`blockierend` braucht eine klinische Stimme; `modell` und `terminologie` kann das MI-Team vorschlagen.

### 5.5 Muster: zehn Zeilen, erzeugt aus den YAML-Dateien

Erzeugt vom Prototyp (Anhang A) aus dem Arbeitsverzeichnis. Die Spalten bis „GitHub-Issues laut Fundorte“ sind maschinell: Der Kurztext ist das Stichwort vor dem ersten Doppelpunkt oder der gekürzte Anfang; die Issues sind die, deren Abschnitt „Fundorte“ die YAML-Datei nennt. Kein Eintrag trägt heute eine Einstufung. Die letzte Spalte ist ein **Vorschlag des Agenten** und steht nicht im YAML.

| Element | Phase | Nr. | Kurztext (aus dem YAML) | Zeichen | GitHub-Issues laut Fundorte | Vorschlag: Art · Tragweite · Issue |
| --- | --- | --: | --- | --: | --- | --- |
| `followUpInterval` | followup | 1 | followUpInterval | 751 | #17, #21, #28 | modell · blockierend · #28 |
| `followUpInterval` | followup | 3 | Reviewer-Kommentar der Nachsorge-WG (Word-Fassung der Phasen-Übersicht, 2026-06-12; von der WG in die … | 1229 | #17, #21, #28 | fachlich · wichtig · #28 |
| `screeningProgramEnrolment` | followup | 2 | Stand 2026-11-25 – gesetzliche Umsetzung | 913 | #17, #27 | fachlich · wichtig · #17 |
| `recurrenceOrSecondPrimary` | followup | 1 | recurrenceOrSecondPrimary vereint zwei Sachverhalte, die MII und oBDS getrennt modellieren | 1197 | #21, #31 | modell · wichtig · #31 |
| `postTherapyComplication` | followup | 2 | Reviewer-Kommentar der Nachsorge-WG (Word-Fassung der Phasen-Übersicht, 2026-06-12; von der WG in die … | 1255 | #29 | fachlich · wichtig · #29 |
| `patientReportedSymptomWeb` | surveillance | 1 | Modellierung klären | 711 | #30 | modell · blockierend · kein Issue (#30 betrifft die Sterbephase) |
| `laboratoryPanelSurveillance` | surveillance | 3 | Stand 2026-11-25 | 702 | #18 | fachlich · wichtig · #18 |
| `dyingPhaseDiagnosed` | palliative | 2 | Reviewer-Kommentar der Nachsorge-WG (Word-Fassung der Phasen-Übersicht, 2026-06-12; von der WG in die … | 1150 | #30 | fachlich · wichtig · #30 |
| `painIntensityNrs` | palliative | 1 | Erfassungsmodus kennzeichnen | 864 | — | modell · wichtig · kein Issue |
| `socialSituation` | primarycare | 1 | Value Set nach Rolle gliedern | 695 | #32 | modell · wichtig · kein Issue (#32 betrifft den Pflegegrad) |

Das Muster zeigt drei Dinge: (1) Drei von zehn Kurztexten sind derselbe Vorspann; ohne Kurztitel hilft die Liste wenig. (2) Die Verknüpfung über „Fundorte“ ist nach Einschätzung des Agenten bei sechs von zehn Zeilen breiter als nötig; bei zwei Zeilen (`patientReportedSymptomWeb`, `socialSituation`) betrifft das genannte Issue den Eintrag gar nicht. Eine Verknüpfung je Eintrag muss ein Mensch setzen. (3) Zwei der zehn Einträge wären „blockierend“; bei `patientReportedSymptomWeb` ist der Datentyp offen, wie der Prüfbericht schreibt.

### 5.6 Aufbau der fertigen `docs/open-issues.md` (nach der Einstufung)

1. Kopf: „Auto-generiert, nicht von Hand ändern“, Datum des Katalogstands, Summen je Tragweite und Art.
2. Tabelle „Blockierend“ (alle Phasen), dann „Wichtig“, dann „Hinweis“, dann „Nicht eingestuft“.
3. Spalten: Element (Link), Phase, Kurztitel, Art, GitHub-Issue (Link), Länge des Volltexts. Der Volltext bleibt im YAML.
4. In `catalog/data-dictionary.csv` zusätzlich die Spalte `n_blocking_issues`; in der Phasenübersicht dieselbe Zahl hinter dem Namen. Das ersetzt die im Prüfbericht vorgeschlagene Ampel mit weniger Aufwand.

### 5.7 Aufwand, Dateien, Zustimmung

| Schritt | Aufwand | Dateien | Zustimmung |
| --- | --- | --- | --- |
| Sofortschritt: generierte Liste mit Such-Link | S | `scripts/build-catalog.py`, `docs/open-issues.md` (neu, generiert), README-Tabelle, CI (`--check`) | nein |
| Option A: Validator-Regel, Vokabular im Glossar, Anleitung | S | `scripts/validate.py`, `GLOSSARY.md` §21, `docs/howto-add-element.md` | Doku und Skript |
| Einstufung und Kurztitel für 125 Einträge | M | 83 YAMLs | **ja, je Element** |
| Option B statt A | M | zusätzlich Schema, `build-fhir-logical-models.py`, Vorlage, FHIR-Ausgabe | zusätzlich Schema-Änderung |

Für den Zeitpunkt gilt dasselbe wie in 4.6: vor `v0.2.0-rc.1` ohne Versionssprung. Änderungen an `issues` zählen laut `docs/howto-add-element.md` §C als nicht brechend (Patch).

## 6 Teil (e) — Abkürzungen, die im Glossar fehlen

### 6.1 Vorgehen

Ein Lese-Skript hat Kürzel (Großbuchstabenfolgen, gemischte Schreibweisen wie `eMP`, Muster wie `2Q-SAM`) in zwei Quellen gesucht: in `docs/phases-overview.md` (ohne die Spalten `name`, Codings und Standards) und in `definition_de` aller 112 Elemente. Jeder Treffer wurde als ganzes Wort in `GLOSSARY.md` gesucht. Ergebnis: 157 Kandidaten, 69 ohne Treffer. Davon sind die meisten Zusammensetzungen mit einem erklärten Kürzel (z. B. „ZNS-Metastasierung“), römische Stadien oder Zeilenkennungen der Erhebung. Übrig bleiben die Einträge unten. Die vier Kürzel aus dem Prüfbericht, die nicht mehr in der Übersicht stehen (VRS, MST, BDI, IFCT), sind aufgenommen, weil sie im YAML weiter vorkommen.

Nicht abgeglichen wurden `instruction_de`, `constraints_de`, `value_set.notes` und die Texte in `issues`. Dort stehen weitere Kürzel (z. B. GAD-2, DMP, NGS, BISAD, BeSD).

### 6.2 Entwürfe (Format des Glossars: Akronym · Bedeutung · Beschreibung · Quelle)

| Akronym | Bedeutung | Beschreibung | Quelle | Fundstelle im Katalog | Zielabschnitt |
| --- | --- | --- | --- | --- | --- |
| **LoE** | Level of Evidence | Evidenzlevel einer Empfehlung; Skalen siehe §16 | AWMF-Regelwerk (wie §16) | Übersicht, Spalte Quellen (33 Zeilen) | §16 |
| **ST** | Statement | Kürzel der S3-Leitlinie für ein Statement (siehe §15) | S3-LL Lungenkarzinom | Übersicht: `screeningProgramEnrolment` | §15 |
| **QI** | Qualitätsindikator | Kennzahl der S3-Leitlinie zur Qualitätsmessung; z. B. QI 15 zur prophylaktischen Schädelbestrahlung | S3-LL Lungenkarzinom 5.1, Tab. 45 (laut YAML) | Übersicht: `prophylacticCranialIrradiationStatus`; YAML: `tumorBoardDecision` | §15 |
| **V. a.** | Verdacht auf | übliche Kurzform in Befunden und Anlässen | — | Übersicht (3 Zeilen), 4 YAMLs | §21 |
| **MFA** | Medizinische:r Fachangestellte:r | Rolle in der Hausarztpraxis; erfasst u. a. Stammdaten und Messwerte | — | Übersicht, Spalte Rolle (7 Zeilen) | §17 |
| **BMP** | Bundeseinheitlicher Medikationsplan | Medikationsplan in Papierform, Anspruch ab drei gleichzeitig verordneten Arzneimitteln | § 31a SGB V [Q22] | `currentMedicationPlan` (Bezeichnung, Definition) | §17 |
| **eMP** | Elektronischer Medikationsplan | elektronische Fassung des Medikationsplans | § 31a SGB V [Q22] | `currentMedicationPlan` | §17 |
| **AU / eAU** | Arbeitsunfähigkeit / elektronische Arbeitsunfähigkeitsbescheinigung | Bescheinigung der Arbeitsunfähigkeit; die eAU ist kein MIO | KBV (Profil `KBV_PR_EAU_Condition_AU`, laut YAML) | `workIncapacityCertificate` | §17 |
| **AHB** | Anschlussheilbehandlung (Anschlussrehabilitation) | Rehabilitation im direkten Anschluss an die Krankenhausbehandlung | nicht bestätigt; Quelle bei Aufnahme ergänzen | `rehabilitationMeasure` (Definition) | §17 |
| **LoTeCaS-GP** | Projekt „Langzeitüberlebende einer Krebserkrankung in der allgemeinmedizinischen Versorgung“ | Pilotprojekt im Forschungspraxennetz SaxoForN, Laufzeit 07/2022–01/2025; Quelle der hausärztlichen Erhebung | Projektsteckbrief TU Dresden, Stand 25.07.2023 [Q21] | Übersicht, Einleitung der Phase `primarycare`; README | §10 |
| **MiHUB** | Medical Informatics Hub | Verbundprojekt der Medizininformatik-Initiative; Herausgeber des Katalogs | README, Abschnitt Projektkontext | Übersicht, Spalte Quellen (56 Zeilen) | §13 |
| **EBUS** | Endobronchialer Ultraschall | Bronchoskopie mit Ultraschall, im Katalog zusammen mit Biopsie genannt | Wortlaut der Erhebung (laut YAML) | `diagnosticReportDocument` (Definition) | §9 |
| **LDH** | Laktatdehydrogenase | Laborwert; Teil des Basislabors | Onkopedia NSCLC (laut YAML) | `laboratoryPanelSurveillance` (Definition) | §9 |
| **RSV** | Respiratorisches Synzytial-Virus | Erreger; Impfung als Indikationsimpfung | STIKO-Empfehlungen 2026 (laut YAML) | `immunizationStatus` | §7 |
| **MIDOS / MIDOS2** | Minimales Dokumentationssystem | Selbsteinschätzung von Symptomen in der Palliativversorgung; MIDOS2 ist die deutsche Version der ESAS | Schmerz 2010;24(6):596–604, DOI 10.1007/s00482-010-0972-5 [Q19] | Übersicht: `symptomAssessmentInstrument` | §3 |
| **2Q-SAM** | 2 Question Spiritual/Holistic Assessment Model | offenes Screening spiritueller Bedürfnisse mit zwei Fragen | Nursing Standard 2018;33(9):78–80, DOI 10.7748/ns.33.9.78.s22 [Q20]; Vollform laut Suchtreffer, an der Primärquelle nicht bestätigt | `spiritualNeedsAssessment` (Definition) | §3 |
| **SpNQ** | Spiritual Needs Questionnaire | Fragebogen zu spirituellen Bedürfnissen; die Kurzform „SpNQ-10“ ist nicht bestätigt | Eur J Med Res 2010;15(6):266–273, DOI 10.1186/2047-783x-15-6-266 [Q19] | `spiritualNeedsAssessment` (Definition) | §3 |
| **QL2** | Skala „Global health status / QoL“ des EORTC QLQ-C30 | zwei Items (29, 30); Rohwert **RS** = Mittelwert der Items, Score = (RS − 1)/6 × 100 | EORTC QLQ-C30 Scoring Manual (laut YAML) | `qolEortcQlqC30` (Definition) | §3 |
| **VRS** | Verbale Rating-Skala | Schmerzintensität in Wortstufen (hier vierstufig), Alternative zur NRS | S3-LL Palliativmedizin 3.0, Kap. 10.2 (laut YAML) | nur YAML: `painIntensityNrs` | §3 |
| **MST** | Malnutrition Screening Tool | Kurz-Screening auf Mangelernährung | Nutrition 1999;15(6):458–464, DOI 10.1016/s0899-9007(99)00084-2 [Q19] | nur YAML: `weightChangePercent` | §3 |
| **BDI** | Beck-Depressions-Inventar | Fragebogen zur Schwere depressiver Symptome; in der Erhebung als Beispiel genannt | Wortlaut der Erhebung; LOINC-Anzeigetext (laut YAML) | nur YAML: `standardizedAssessmentScore` | §3 |
| **IFCT-0302** | Studie der Intergroupe Francophone de Cancérologie Thoracique | randomisierte Studie: CT plus Röntgen gegen Röntgen allein in der Nachsorge nach Resektion; Vollform des Gruppennamens nicht bestätigt | Lancet Oncol 2022;23(9):1180–1188, DOI 10.1016/S1470-2045(22)00451-X [Q19] | nur YAML: `recurrenceOrSecondPrimary` | §4 |

**Hinweis aus der Nachprüfung bei der Aufbereitung (2026-11-28):** **MIDOS2** hat schon einen Eintrag in `GLOSSARY.md` §3 („Minimales Dokumentationssystem 2“), auch in `fda8c99`. Der Abgleich hat ihn nicht gefunden, weil er „MIDOS“ als ganzes Wort gesucht hat. Im Katalog stehen außerdem die Schreibweisen „MIDOS“ und „MIDOS 2“ (`symptomAssessmentInstrument`, `anxietyHadsScore`). Es genügt, den vorhandenen Eintrag zu ergänzen. Neu sind dann 21 Einträge, nicht 22.

Nicht aufgelöst: **UC II** im Kapiteltitel „T790M Mutation (UC II)“ der Onkopedia-Leitlinie (`molecularRetestingCtdna`, Fundstelle). Die Bedeutung ist an der Quelle zu klären.

Empfohlene Ergänzung ohne Kürzel: eine Zeile „Stadium I–IV (UICC), IVA/IVB“ in §1. Die Stadien kommen in Übersicht und Definitionen vor, das Glossar erklärt nur TNM.

### 6.3 Ausnahmeliste und Prüfung

Kürzel, die das Skript meldet, aber keinen Eintrag brauchen: BMI (in der Bezeichnung ausgeschrieben), COVID-19, CO (chemische Formel), römische Stadien, Zeilenkennungen der Erhebung (`DE-042`), Frequenzcodes nach dem Muster `PostY<n>` (in §11 als Regel erklärt), Namen von FHIR-Ressourcen, LOINC-Antwortcodes (`LA…`, `LL…`).

Vorschlag wie in der Gegenprüfung des Prüfberichts: der Abgleich als **Warnung** in `scripts/validate.py`, mit einer Ausnahmeliste am Ende von `GLOSSARY.md` (Abschnitt „Pflege“). Umfang etwa 30 Zeilen. Regel 5 (Rückfrage vor Aufnahme ins Glossar) bleibt.

Aufwand S. Dateien: `GLOSSARY.md`, `scripts/validate.py`. Keine Zustimmung je Element; die 22 Einträge einzeln bestätigen.

## 7 Teil (f) — Codesystem-Kürzel und kanonische System-URL

### 7.1 Tabelle

Spalte „Arbeitsverzeichnis“: `scripts/_codesystems.py:20–32` (nur im Arbeitsstand, nicht eingecheckt; beide Skripte lesen daraus). Spalten „`fda8c99`“: die zwei getrennten Tabellen des eingecheckten Stands (`scripts/build-fhir-logical-models.py:420–433`, `scripts/verify-terminology.py:33–45`). „Codings“ zählt die Verwendungen in den 112 Elementen.

| Kürzel | Arbeitsverzeichnis (maßgeblich) | `fda8c99`: FHIR-Generator | `fda8c99`: Terminologie-Prüfung | Extern geprüft | Codings |
| --- | --- | --- | --- | --- | --: |
| `snomed-ct` | `http://snomed.info/sct` | gleich | gleich | bestätigt [Q12] | 208 |
| `loinc` | `http://loinc.org` | gleich | gleich | bestätigt [Q11, Q12] | 62 |
| `kdl` | `http://dvmd.de/fhir/CodeSystem/kdl` | **`urn:oid:1.2.276.0.76.5.451`** | `http://dvmd.de/fhir/CodeSystem/kdl` | URL bestätigt [Q14]; OID nicht selbst geprüft | 58 |
| `icd-10-gm` | `http://fhir.de/CodeSystem/bfarm/icd-10-gm` | gleich | gleich | bestätigt [Q13] | 28 |
| `ops` | `http://fhir.de/CodeSystem/bfarm/ops` | gleich | gleich | bestätigt [Q13] | 18 |
| `atc` | `http://fhir.de/CodeSystem/bfarm/atc` | gleich | gleich | bestätigt [Q13] | 11 |
| `icd-o-3` | `http://terminology.hl7.org/CodeSystem/icd-o-3` | **`urn:oid:2.16.840.1.113883.6.43.1`** | `http://terminology.hl7.org/CodeSystem/icd-o-3` | bestätigt; URL und OID sind beide als bevorzugt geführt [Q11] | 11 |
| `icf` | `http://fhir.de/CodeSystem/bfarm/icf` | gleich | gleich | **nicht bestätigt**; HL7 Terminology nennt `http://hl7.org/fhir/sid/icf` [Q11] | 4 |
| `meddra` | `https://www.meddra.org` | **`urn:oid:2.16.840.1.113883.6.163`** | **`http://terminology.hl7.org/CodeSystem/mdr`** | bestätigt: `https://www.meddra.org` ist bevorzugt, `…/CodeSystem/mdr` ist als nicht bevorzugt geführt [Q11] | 3 |
| `ucum` | `http://unitsofmeasure.org` | gleich | gleich | bestätigt [Q12] | 0 |
| `hl7-v3` | `http://terminology.hl7.org/CodeSystem/v3-ActCode` | gleich | gleich | URL existiert (Version 11.0.0) [Q11] | 0 |
| `local-no-standard-binding` | `⟨Namensraum⟩/CodeSystem/local-no-standard-binding`, Vorgabe `https://mihub.digital/fhir` | Vorgabe `https://mihub.de/fhir` | kein Abruf (lokal) | projekt-eigen | 31 |

### 7.2 Wo die Stände nicht übereinstimmen

1. **Im eingecheckten Stand `fda8c99` widersprechen sich die zwei Skripte bei drei Systemen:** KDL, ICD-O-3 und MedDRA. Der FHIR-Generator nutzt OIDs, die Terminologie-Prüfung URLs. Das betrifft 72 der 434 Codings (58 + 11 + 3).
2. **Bei MedDRA stimmt keine der beiden alten Angaben mit der neuen überein.** Die neue (`https://www.meddra.org`) ist die laut HL7 Terminology 7.5.0 bevorzugte.
3. **Die abgeleiteten FHIR-Dateien unter `derived/fhir-logical-model/` tragen noch die OIDs** (58 × KDL, 11 × ICD-O-3, 3 × MedDRA; Stand Arbeitsverzeichnis). Sie müssen nach der Vereinheitlichung neu erzeugt werden. Hinweis aus der Nachprüfung bei der Aufbereitung (2026-11-28): Die Dateien tragen auch noch den alten Namensraum `https://mihub.de/fhir` (53 Vorkommen).
4. **ICF ist ungeklärt.** Beide Stände nutzen `http://fhir.de/CodeSystem/bfarm/icf`. Diese URL ist gegen kein Paket belegt (so auch der Kommentar in `_codesystems.py`). Die Basisprofile von HL7 Deutschland definieren Namensräume für ICD-10-GM, OPS und ATC, nicht für ICF [Q13]. Betroffen sind 4 Codings in 3 Elementen.
5. **Das Schema nennt nicht alle verwendeten Kürzel.** `schemas/data-element.schema.json:129` zählt `snomed-ct, loinc, icd-10-gm, ops, kdl, atc, ucum, hl7-v3, meddra` auf. `icd-o-3` (11 Codings) und `icf` (4) fehlen. `ucum` und `hl7-v3` sind genannt, aber in keinem Coding verwendet. `hl7-v3` steht zudem nur für ein einzelnes v3-Codesystem (ActCode).
6. **Außerhalb des Repos:** Das Beispiel der FDPG-Abfragesprache CCDL nutzt für ICD-10-GM noch `http://fhir.de/CodeSystem/dimdi/icd-10-gm` (dreimal) und für OPS `http://fhir.de/CodeSystem/bfarm/ops` (Datei vom 2026-08-18) [Q15]. Wer Codes aus dem Katalog in eine FDPG-Abfrage übernimmt, muss das beachten. Für ATC listet die FHIR-Spezifikation das WHO-System `http://www.whocc.no/atc` [Q12]; die deutsche Fassung hat den eigenen Namensraum aus der Tabelle.

### 7.3 Vorschlag

- Die Tabelle 7.1 (Spalten Kürzel, System-URL, Hinweis) als neuen Abschnitt „Codesystem-Kürzel“ ins Glossar, direkt nach §13. `scripts/build-catalog.py` erzeugt sie aus `scripts/_codesystems.py` zwischen zwei Markierungen, damit es eine Quelle bleibt. Wenn eine generierte Stelle in einer handgepflegten Datei nicht gewünscht ist: als eigene generierte Datei `catalog/code-systems.md` und im Glossar verlinken.
- `catalog/codings.csv` um die Spalte `system_url` ergänzen. Dann braucht niemand die Tabelle nachzuschlagen.
- Schema-Beschreibung (`:129`) um `icd-o-3` und `icf` ergänzen.
- ICF klären (Entscheidung E9), bis dahin im Glossar als „nicht bestätigt“ kennzeichnen.

Aufwand S. Dateien: `GLOSSARY.md`, `scripts/build-catalog.py`, `catalog/codings.csv` (generiert), Schema (nur Beschreibung). Keine Zustimmung je Element.

## 8 Empfohlene Reihenfolge

| Schritt | Inhalt | Aufwand | Warum an dieser Stelle |
| --- | --- | --- | --- |
| 1 | Glossar in einem Zug: Phasen (3.2), Codesystem-Kürzel (7.1), 22 Abkürzungen (6.2) | S | Reine Doku, keine Abhängigkeit. Alles Weitere verweist darauf. |
| 2 | Titel und Beschreibungen der Phase `surveillance` (3.3); Namenstabelle in die Übersicht | S | Kleine Änderung an Generatoren; verhindert das Missverständnis in jedem Export. |
| 3 | `docs/open-issues.md` als generierte Liste mit Such-Link (5.2) | S | Sofort nutzbar, ohne Element-Änderung. |
| 4 | `docs/howto-use-catalog.md` und README-Schnellstart (2.2, 2.3) | S | Verweist auf Schritt 1 und 3 und auf die Sichten aus Paket 2; nach deren Einchecken. |
| 5 | Regel für Schlagworte, Validator-Warnung, Vorschlagstabellen je Phase, Freigabe je Element (4) | M | Vor dem Tag `v0.2.0-rc.1`, sonst 112 Patch-Sprünge. |
| 6 | Einstufung und Kurztitel der offenen Punkte, Option A (5.3–5.6) | M | Ebenfalls vor dem Tag; zuerst die Elemente mit GitHub-Issue. |
| 7 | Stichwortverzeichnis mit Lückenliste und „Gleiche Codes in mehreren Phasen“ (4.5, 3.5) | S | Lohnt erst nach Schritt 5. |
| 8 | Fehlende `related_elements` (3.5); Validator-Warnung für Abkürzungen (6.3) | S–M | Kann jederzeit folgen. |

Schritte 1 bis 4 passen in einen Pull Request ohne Änderung an Elementen. Schritte 5 und 6 brauchen die Zustimmung je Element und lassen sich phasenweise vorlegen.

## 9 Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| E1 | Wo steht „Katalog nutzen“? | a) eigene Seite `docs/howto-use-catalog.md` plus drei Zeilen im README · b) voller Abschnitt im README | a) |
| E2 | Umgang mit dem Phasenwert `surveillance`? | a) Wert behalten, im Glossar, Schema und in den Generatoren klarstellen · b) Wert vor 1.0 umbenennen (bricht 20 IDs, Ordner, Links) · c) nichts tun | a) jetzt; b) im klinischen Review vor 1.0 entscheiden |
| E3 | Deutscher Titel der Phase? | a) „Verlaufskontrolle unter Systemtherapie (Stadium IV)“ · b) „Verlaufsbeobachtung / Surveillance (unter Systemtherapie)“ behalten | a); keine ID betroffen |
| E4 | Englische Entsprechungen der Phasen? | a) wie in 3.2 · b) eigene Formulierung des klinischen Teams | a) als vorläufige Fassung, vom klinischen Team bestätigen lassen |
| E5 | Wohin gehört die Konsolidierungs- oder adjuvante Systemtherapie nach kurativer Lokaltherapie? | a) `followup` · b) `surveillance` · c) offen lassen und im Glossar als offen nennen | klinisch entscheiden; bis dahin c) |
| E6 | Schlagworte: wie pflegen? | a) je Element im YAML, deutsch und englisch, Entwurf durch Agent, Freigabe tabellenweise · b) nur aus vorhandenen Feldern erzeugen plus zentrale Synonymliste · c) so lassen | a), vor dem Tag `v0.2.0-rc.1` |
| E7 | Offene Punkte: welche Struktur? | a) nur generierte Liste · b) Liste plus Präfix im Text (Option A) · c) Liste plus Objektform (Option B) | b); c) nur, wenn Paket 5 das Schema ohnehin ändert |
| E8 | Wer stuft die Tragweite ein? | a) MI-Team schlägt vor, klinisches Team bestätigt `fachlich` und `blockierend` · b) nur klinisches Team · c) nur MI-Team | a) |
| E9 | System-URL für ICF? | a) bei BfArM bzw. im Terminologieserver klären, ob es ein deutsches ICF-CodeSystem mit eigener URL gibt · b) sofort auf `http://hl7.org/fhir/sid/icf` umstellen · c) so lassen | a); wenn es keines gibt, b) |
| E10 | Tabelle der Codesystem-Kürzel: wo? | a) generierter Block im Glossar · b) eigene generierte Datei `catalog/code-systems.md` · c) von Hand im Glossar | a) oder b); nicht c), sonst gibt es wieder zwei Quellen |
| E11 | Die 22 Glossar-Einträge aus 6.2 aufnehmen? | je Eintrag ja / nein / ändern (Regel 5) | alle aufnehmen; UC II und AHB erst nach Klärung der Quelle |
| E12 | Zählen Schlagworte und die Einstufung offener Punkte als Patch? | a) ja, in `howto-add-element.md` §C ergänzen · b) ohne Versionssprung | a) |

## 10 Nicht bestätigt oder nicht geprüft

- **ICF-URL `http://fhir.de/CodeSystem/bfarm/icf`:** in keinem geprüften Paket gefunden.
- **KDL-OIDs** (`1.2.276.0.76.5.451` im alten Generator, `…562` für KDL 2026 laut Glossar): nicht selbst geprüft; die Simplifier-Seite zeigt keine OID.
- **ISO 13972:2022:** Die ISO-Seite war nicht abrufbar (HTTP 403). Laut Websuche Ausgabe 1, veröffentlicht 2022-02, kein Hinweis auf eine Neufassung [Q23]. Ob „Keywords“ dort Pflicht ist, wurde nicht am Normtext geprüft.
- **ASCO-Leitlinie von 2020:** Eine Websuche fand keine Neufassung von 2025 oder 2026; ein Verzeichnis nennt ein Revisionsdatum 10/2024 ohne Angabe, was sich geändert hat. Nicht bestätigt.
- **Englische Entsprechungen der Phasen:** Vorschlag des Agenten, nicht aus einer Leitlinie. Der Wortlaut der ESMO-Leitlinien wurde nicht an der Primärquelle geprüft.
- **Zuordnung `surveillance` → BPMN-Abschnitt Behandlung:** aus Paket 4 übernommen; dort als Einschätzung des Agenten gekennzeichnet. Selbst geprüft wurden nur die Modellnamen und der Wortlaut „Surveillance“ im übergreifenden Modell.
- **GitHub-Codesuche in der Weboberfläche** und die Such-Links auf Issues in der Weboberfläche: nicht geprüft (nur die API).
- **Glossar-Entwürfe:** 2Q-SAM (Vollform), SpNQ-10 (Kurzform), IFCT (Gruppenname), AHB (Quelle), UC II (Bedeutung). Die Beschreibungen zu EBUS, LDH, RSV, VRS, BDI, QL2 und QI stützen sich auf den Kontext im YAML, nicht auf eine eigene Prüfung der Primärquelle.
- **Schlagworte und Einstufungen:** Vorschläge ohne klinische Prüfung.
- **Gegenprüfung:** Für dieses Paket liegt kein Ergebnis einer Gegenprüfung vor (Abschnitt 12.1).
- **Zeilennummern:** Der Entwurf nannte Zeilen des Arbeitsverzeichnisses. Sie sind auf `fda8c99` umgerechnet (Abschnitt 12.3). Zeilen des Arbeitsstands sind als solche gekennzeichnet; sie können sich verschieben, solange dort gearbeitet wird.
- **Audit-Log:** `docs/audit-log.md` enthält noch keinen §17, auf den die YAMLs und `scripts/_codesystems.py` schon verweisen (bestätigt am 2026-11-28: 112 YAML-Dateien).
- **Aktualität der S3-Leitlinien:** Die Seiten des Leitlinienprogramms zeigen „Version 5, 2026“ mit der Langversion 5.1 (Lungenkarzinom) und Version 3 mit der Langversion 3.0 (Palliativmedizin) [Q18]. Das deckt sich mit dem Katalog. Die Empfehlungstexte wurden nicht erneut gegen die PDF geprüft; die Zitate stammen aus den YAMLs.

## 11 Quellen (Abruf jeweils 2026-11-28)

| Nr. | Quelle | URL |
| --- | --- | --- |
| Q1 | NCI Dictionary of Cancer Terms, „surveillance“ | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/surveillance (Text über https://webapis.cancer.gov/glossary/v1/Terms/Cancer.gov/Patient/en/surveillance) |
| Q2 | NCI Dictionary, „follow-up care“ | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/follow-up-care |
| Q3 | NCI Dictionary, „active surveillance“ | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/active-surveillance |
| Q4 | NCI Dictionary, „monitor“ und „palliative care“ | https://www.cancer.gov/publications/dictionaries/cancer-terms/def/monitor · https://www.cancer.gov/publications/dictionaries/cancer-terms/def/palliative-care |
| Q5 | Lung Cancer Surveillance After Definitive Curative-Intent Therapy: ASCO Guideline. J Clin Oncol 2020;38(7):753–766, DOI 10.1200/JCO.19.02748 | https://pubmed.ncbi.nlm.nih.gov/31829901/ (Abstract über die NCBI-E-utilities) |
| Q6 | Zenodo, Hilfe zur DOI-Versionierung | https://zenodo.org/help/versioning |
| Q7 | Zenodo, Datensatz des Release `v0.1.0-rc.2` | https://zenodo.org/api/records/21106995 · https://doi.org/10.5281/zenodo.21106995 |
| Q8 | GitHub Docs, „Getting permanent links to files“ | https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files |
| Q9 | GitHub Docs, „About GitHub Code Search“ | https://docs.github.com/en/search-github/github-code-search/about-github-code-search |
| Q10 | GitHub Docs, REST-API „Search“ | https://docs.github.com/en/rest/search/search?apiVersion=2022-11-28 |
| Q11 | HL7 Terminology 7.5.0 (2026-10-27): NamingSystems ICD-O-3, MedDRA, ICF, LOINC; CodeSystem v3-ActCode | https://terminology.hl7.org/NamingSystem-icd-o-3.json · https://terminology.hl7.org/NamingSystem-mdr.json · https://terminology.hl7.org/NamingSystem-ICF.json · https://terminology.hl7.org/NamingSystem-v3-loinc.json · https://terminology.hl7.org/CodeSystem-v3-ActCode.json · https://terminology.hl7.org/package.manifest.json |
| Q12 | HL7 FHIR R4, „Code Systems“ (SNOMED CT, LOINC, UCUM, WHO-ATC) | https://hl7.org/fhir/R4/terminologies-systems.html |
| Q13 | HL7 Deutschland, Basisprofile R4 (Paket `de.basisprofil.r4`, neueste Version 1.6.0): NamingSystems ICD-10-GM, OPS, ATC | https://github.com/hl7germany/basisprofil-de-r4/tree/master/resources/input/fsh/namingsystems · https://packages.simplifier.net/de.basisprofil.r4 |
| Q14 | DVMD, KDL als FHIR-Paket `dvmd.kdl.r4` (neueste Version 2026.0.0, 2026-08-27) | https://simplifier.net/packages/dvmd.kdl.r4/2026.0.0 · https://simplifier.net/kdl/kdl-cs-2025 · https://packages.simplifier.net/dvmd.kdl.r4 |
| Q15 | MII, Clinical Cohort Definition Language, Beispiel `ccdl-all-properties.json` (Commit `f3318308b4`, 2026-08-18) | https://github.com/medizininformatik-initiative/clinical-cohort-definition-language/blob/main/example-json/ccdl-all-properties.json |
| Q17 | openEHR, Resource Model (BASE Release 1.2.0), `RESOURCE_DESCRIPTION_ITEM.keywords` | https://specifications.openehr.org/releases/BASE/latest/resource.html |
| Q18 | Leitlinienprogramm Onkologie: S3-Leitlinien Lungenkarzinom und Palliativmedizin | https://www.leitlinienprogramm-onkologie.de/leitlinien/lungenkarzinom · https://www.leitlinienprogramm-onkologie.de/leitlinien/palliativmedizin |
| Q19 | PubMed-Einträge 35964621 (IFCT-0302), 20882300 (MIDOS2), 10378201 (MST), 20696636 (SpNQ) | https://pubmed.ncbi.nlm.nih.gov/35964621/ · https://pubmed.ncbi.nlm.nih.gov/20882300/ · https://pubmed.ncbi.nlm.nih.gov/10378201/ · https://pubmed.ncbi.nlm.nih.gov/20696636/ (bibliografische Daten über die NCBI-E-utilities) |
| Q20 | „The power of two simple questions“, Nursing Standard 2018;33(9):78–80 | https://pure.southwales.ac.uk/en/publications/the-power-of-two-simple-questions/ |
| Q21 | TU Dresden, Bereich Allgemeinmedizin: Projektsteckbrief LoTeCaS-GP (Stand 25.07.2023) | https://tu-dresden.de/med/mf/ame/ressourcen/dateien/steckbrief-projekte/Lotecas.pdf |
| Q22 | § 31a SGB V, Medikationsplan | https://www.gesetze-im-internet.de/sgb_5/__31a.html |
| Q23 | ISO 13972:2022 (nur über Websuche; Seite selbst HTTP 403) | https://www.iso.org/standard/79498.html |
| Q24 | GitHub-API dieses Repos: Issues #17–#32, Code- und Issue-Suche, Sichtbarkeit (öffentlich, Standard-Branch `main`) | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements/issues |
| Q25 | Pfad-Repo, `main`, Commit `93c3925` (2026-11-16): Modellnamen, Aufgabe „… Surveillance“, Gruppe „Verlaufsbeobachtung“ | https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway |

Q16 ist nicht vergeben.

## 12 Gegenprüfung und Änderungen bei der Aufbereitung

### 12.1 Stand der Gegenprüfung

Für Paket 9 liegt kein Ergebnis einer Gegenprüfung durch einen zweiten Agenten vor. Der Entwurf dieses Pakets enthält keinen Abschnitt zu Änderungen einer Gegenprüfung, und ein Prüfurteil ist nicht vermerkt. Die Angabe im Kopf („ein zweiter für die Gegenprüfung aller Angaben“) beschreibt das Vorgehen der Paketreihe; für dieses Paket ist sie nicht erfüllt.

Wo der Text „Gegenprüfung“ schreibt (3.3, 4.2, 6.3), ist die Gegenprüfung im Prüfbericht vom 2026-11-27 gemeint. Dort versuchte je ein weiterer Prüfer, jeden Befund zu widerlegen und die Schwere einzuordnen. Eine Prüfung dieses Vorschlags ist das nicht.

Ersatzweise wurden bei der Aufbereitung am 2026-11-28 die Angaben zum Repo nachgeprüft (12.2). Das ersetzt keine vollständige Gegenprüfung.

### 12.2 Bei der Aufbereitung nachgeprüft (2026-11-28)

Nur lesend, gegen den Commit `fda8c99`, den Tag `v0.1.0-rc.2` und den Arbeitsstand. Nichts wurde geändert.

| Angabe | Abschnitt | Ergebnis |
| --- | --- | --- |
| 112 Elemente; je Ordner und Phasenwert 34, 20, 20, 38 | 1.2 | bestätigt |
| Schlagworte: 7 Kombinationen; überall nur `Lungenkarzinom` und der Phasenwert, 7-mal zusätzlich `result-artifact` | 1.2, 4.1 | bestätigt |
| Offene Punkte: 125 Einträge in 83 Elementen (45, 33, 29, 18); Länge 92 bis 2092 Zeichen, Median 689; kein Verweis auf ein GitHub-Issue | 1.2, 5.1 | bestätigt |
| `language` steht in 112 Elementen auf `[de]` | 1.3 | bestätigt |
| Langformat-Tabellen, `catalog/statistics.md` und `scripts/_codesystems.py` liegen im Arbeitsstand vor, nicht eingecheckt | 1.1, 1.3 | bestätigt; `scripts/build-catalog.py --check` meldet „Alle 7 generierten Sichten sind aktuell (112 Datenelemente)“ |
| `catalog/data-dictionary.csv`: 33 Spalten | 2.2 | bestätigt; in `fda8c99` sind es 25 |
| `docs/howto-add-element.md` §C nennt den stabilen Schlüssel | 1.3 | bestätigt im Arbeitsstand; in `fda8c99` fehlt der Absatz |
| Übersicht: Spalte „Quellen“ in Kurzform; VRS, MST, BDI, IFCT stehen dort nicht mehr | 1.3, 6.1 | bestätigt; je Kürzel eine YAML-Datei |
| Python-Beispiel: 49 Mappings in 28 Elementen, 10 in 5, 73 in 38, 21 in 10; Summe 153 | 2.4 | bestätigt, am Arbeitsstand ausgeführt |
| CSV-Beispiel: 7 Elemente für `followup` und `obds`; 22 für MII-KDS | 2.4 | bestätigt |
| Tag `v0.1.0-rc.2`: 51 Elemente, alle mit gleichem `name` und gleicher `uuid` wie heute; 16 geänderte `id`; 61 Elemente ohne Release, davon 38 `primarycare` | 1.2, 2.5 | bestätigt |
| Zitierbeispiel `smokingStatus`: im Tag `id` mit `v0.1`, Version 0.1.0, gleiche `uuid` | 2.4 | bestätigt; im Arbeitsstand `id` mit `v0.2`, Version 0.2.0 |
| `data_flows` in 54 Elementen (38, 13, 2, 1) | 2.4 | bestätigt |
| „active surveillance“ in fünf Elementen | 3.1 | bestätigt |
| `related_elements`: 145 Einträge, 55 in eine andere Phase | 3.5 | bestätigt |
| 293 Standardcodes; 40 in mindestens zwei Phasen; 24 mit einem Paar ohne Verweis | 3.5 | bestätigt (eigene Auszählung nach der beschriebenen Regel) |
| Glossar: kein Vorkommen von „surveillance“, kein Abschnitt zu Phasen, §21 ist der letzte nummerierte Abschnitt | 1.2, 3.2 | bestätigt |
| 22 Kürzel fehlen im Glossar | 6.2 | 21 bestätigt; MIDOS2 hat schon einen Eintrag (Hinweis in 6.2) |
| „Fatigue“ 0 Treffer; „Müdigkeit“ 3 YAML-Dateien, 0 Zeilen in der Übersicht; „Pflegegrad“ 0 Treffer | 1.2 | bestätigt |
| Codings: 434; je Codesystem 208, 62, 58, 28, 18, 11, 11, 4, 3; lokal 31 | 7.1 | bestätigt |
| URL-Tabellen: zwei getrennte in `fda8c99`, eine gemeinsame im Arbeitsstand; Namensraum-Vorgabe `https://mihub.de/fhir` gegen `https://mihub.digital/fhir` | 7.1 | bestätigt |
| `derived/fhir-logical-model/` trägt noch die OIDs (58, 11, 3) | 7.2 | bestätigt; zusätzlich 53 Vorkommen von `https://mihub.de/fhir` |
| Schema nennt `icd-o-3` und `icf` nicht | 7.2 | bestätigt (`schemas/data-element.schema.json:129`) |
| `docs/audit-log.md` hat keinen §17 | 10 | bestätigt; 112 YAML-Dateien und `scripts/_codesystems.py` verweisen darauf |
| `docs/audit-log.md` §16.6 Nr. 10 und Nr. 19 | 3.2, 5.2 | bestätigt |

**Nicht nachgeprüft:**

- alle externen Quellen (Q1 bis Q25) und der Zenodo-Datensatz;
- alle GitHub-Abfragen: Zahl und Titel der Issues, Code- und Issue-Suche, Fundorte der Issues, die Pfadprüfung mit HTTP 404 und 200;
- die Zahl „71 von 125 Texten beginnen mit einem Stichwort“ (5.1). Sie hängt an der Regel des Prototyps; eine eigene Auszählung mit ähnlicher Regel ergab 65 bis 70;
- die Kandidatenzahlen des Kürzel-Abgleichs (157, 69) und die Spalte „Neu auffindbar“ in 4.3;
- die Angaben zum Pfad-Repo (Modellnamen, Commit `93c3925`).

### 12.3 Änderungen gegenüber dem Entwurf

1. **Kopf und Kurzfassung** sind neu. Die frühere Übersichtstabelle je Teil steht in 1.1. Die Entscheidungen heißen jetzt E1 bis E12.
2. **Zeilenangaben** sind auf `fda8c99` umgerechnet. Der Entwurf nannte Zeilen des Arbeitsstands:

   | Datei | Entwurf (Arbeitsstand) | `fda8c99` | Abschnitt |
   | --- | --- | --- | --- |
   | `docs/phases-overview.md` (Zählzeilen je Phase) | 11, 54, 83, 112 | nicht vorhanden; Überschriften der Phasen in Zeile 7, 48, 75, 102 | 1.2 |
   | `docs/phases-overview.md` (Titel und Einleitung `surveillance`) | 50–52 | 48–50 | 3.1 |
   | `README.md` (Abschnitt „Zitieren / Citation“) | 295–304 genannt; im Arbeitsstand 339–348 | 291–300 | 2.3 |
   | `scripts/build-fhir-logical-models.py` (`PhasesCS`) | 205 | 191 | 3.3 |
   | `scripts/build-catalog.py` (Phasenliste) | 43–45, Konstante `PHASES` | 160–162, Liste `phases` in `write_phases_overview` | 3.3 |
   | `docs/howto-add-element.md` (Bezugspunkt für den Versionssprung) | 208–211 | 207–209 | 4.6 |
   | `scripts/build-fhir-logical-models.py` (Ausgabe der `issues`) | 635 | 618 | 5.3 |

   Unverändert gültig für `fda8c99`: `README.md:21–26`, `schemas/data-element.schema.json:50` und `:129`, `scripts/_elicitation.py:63`, `.github/ISSUE_TEMPLATE/new-data-element.yml:26`, `scripts/import-elicitation-workbook.py:170`, `schemas/TEMPLATE.element.yaml:96–98`, `scripts/build-fhir-logical-models.py:420–433`, `scripts/verify-terminology.py:33–45`. Nur im Arbeitsstand vorhanden: `scripts/_codesystems.py:20–32`.
3. **Zeilenzahl des README** korrigiert: 325 in `fda8c99`, 373 im Arbeitsstand (Entwurf: 329).
4. **„Gegenprüfung“** ist an drei Stellen als Gegenprüfung des Prüfberichts benannt (12.1).
5. **Drei Hinweise aus der Nachprüfung** sind ergänzt und als solche gekennzeichnet: Marker in den Spaltennamen der CSV (2.4), MIDOS2 im Glossar (6.2), alter Namensraum in den abgeleiteten FHIR-Dateien (7.2).
6. **Anhang A** nennt die Arbeitsskripte nur noch nach ihrem Zweck.

Sonst ist der Inhalt des Entwurfs unverändert übernommen. Neue fachliche Aussagen sind nicht hinzugekommen.

## Anhang A — Arbeitsskripte und Nachvollziehbarkeit

Alle Skripte dieses Pakets lesen nur. Sie arbeiteten auf einer Kopie der YAML-Dateien vom 2026-11-28 und auf einer Kopie des Tags `v0.1.0-rc.2` (erzeugt mit `git archive`). Skripte und Kopien lagen in einem temporären Arbeitsordner. Sie sind nicht Teil des Repos und nicht dauerhaft abgelegt.

| Skript (Zweck) | Ergebnis in Abschnitt |
| --- | --- |
| Auszählungen: Phasen, Schlagworte, offene Punkte, Versionen, Codesysteme, Standards | 1 |
| das 10-Zeilen-Beispiel, ausgeführt gegen den Arbeitsstand und gegen den Tag | 2.2, 2.4 |
| gleiche Codes in mehreren Phasen, Paare ohne `related_elements` | 3.5 |
| Schlagwort-Vorschläge für 12 Elemente; daraus Tabelle und Muster-Index | 4.3, 4.5 |
| Prototyp für `docs/open-issues.md`; liest die YAMLs und die Issue-Liste aus `gh issue list --json number,title,state,body` | 5.1, 5.5 |
| Abgleich der Kürzel gegen `GLOSSARY.md` | 6 |

Abfragen an externe Dienste enthielten keine personenbezogenen Daten. Dieses Dokument nennt keine Personen; Literatur ist über Zeitschrift, Jahr und DOI angegeben.
