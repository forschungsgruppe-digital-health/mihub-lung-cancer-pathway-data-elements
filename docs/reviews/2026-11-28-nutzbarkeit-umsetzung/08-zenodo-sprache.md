# Zenodo-Typ, Alternativen zu Zenodo und Sprachangabe (Paket 8) — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Sprache deutsch und Alternativen für Zenodo-Katalog prüfen“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

## Kurzfassung

**Lage.** Der Katalog steht auf Zenodo als „Software“, obwohl `CITATION.cff` seit dem ersten Release `type: dataset` nennt. Zenodo liest dieses Feld nicht; ohne `.zenodo.json` setzt die GitHub-Integration immer „Software“. In beiden Datensätzen (rc.1, rc.2) fehlen außerdem Sprache und Förderung. Empfehlung: Typ **Dataset** und Sprache `deu` über eine `.zenodo.json`, wie im Schwester-Repo (BPMN-Pfad) seit 2026-09-04.

**Vorschlag in acht Schritten.** Jeder Schritt braucht die Freigabe der Maintainer:in. Kein Schritt ändert ein Element-YAML. Aufwand: S = Stunden, M = Tage, L = Wochen oder Dauerbetrieb. Für die Schritte 2 bis 5 nennt die Recherche keinen Aufwand; „S“ ist dort eine Einschätzung aus der Aufbereitung, weil die Entwürfe vorliegen.

| Nr. | Was | Wo | Aufwand | Zustimmung je Datenelement |
| --- | --- | --- | --- | --- |
| 1 | Datensätze rc.1 und rc.2 im Webformular berichtigen: Typ Dataset, Sprache German, gekürzte Beschreibung, Notiz, Förderung als Custom Award, Verknüpfung zum BPMN-DOI (Tabelle in 1.5) | zenodo.org, keine Repo-Datei; nur mit dem Konto, dem die Datensätze gehören | S (je etwa 10 Minuten) | nein |
| 2 | `.zenodo.json` anlegen (Entwurf in 1.7): `upload_type: dataset`, `language: deu`, Förderung und Lizenzaufteilung in `notes`, kein `grants`; Datei aus dem ZIP heraushalten | neu: `.zenodo.json`; `.gitattributes` (eine Zeile) | S | nein |
| 3 | `CITATION.cff` angleichen (1.8): `message`, `abstract` ohne openEHR, `url` = DOI, 22 Schlagwörter, `references[0].type: data`, Datums-Annotation, drei fehlende Affiliationen | `CITATION.cff` | S | nein |
| 4 | CI-Abgleich beider Dateien einrichten (getestete Skizze in Anhang A) | `.github/workflows/citation-validate.yml`; neu: `.github/scripts/check-zenodo-sync.py` | S | nein |
| 5 | Release-Ablauf und Doku nachziehen: nach jedem Release Custom Award nachtragen, DataCite-Eintrag prüfen, Versions-DOI nachziehen; GitHub-Homepage auf den Concept-DOI setzen, Beschreibung zweisprachig, Topics ergänzen (1.9) | `docs/go-public-checklist.md` §7, `docs/github-workflow.md`, `README.md` („Zitieren“), `docs/audit-log.md`; Repo-Einstellungen | S | nein |
| 6 | Bündeln: eigene Zenodo-Community „mihub“ für Katalog und BPMN-Pfad; Links von den Projektseiten auf Repo und DOI (Abschnitt 2) | zenodo.org; Seiten von FGDH, IMB, mihubx.de, mihub.digital | S | nein |
| 7 | Nach Release 0.2.0: lesbare, durchsuchbare GitHub-Pages-Seite aus den YAMLs | neu: Generator und Workflow (noch nicht entworfen); die Adresse klärt Paket 5 | S–M | nein (liest die YAMLs nur) |
| 8 | Nach Release 0.2.0: eine Phase als Probe ins MDM-Portal (Export YAML → CDISC ODM) | neu: Exportskript (noch nicht entworfen); medical-data-models.org | M, danach S je Release | nein (liest die YAMLs nur) |

**Bereits umgesetzt (2026-11-28), im Arbeitsstand geprüft, nicht eingecheckt:** `iso13972_metadata.language` ist `[de]` in 112 von 112 Elementen (bei `fda8c99`: `[de, en]`). `scripts/validate.py` lässt `en` erst zu, wenn die englischen Inhalte gepflegt sind. Die Schema-Adresse (`$id`) liegt auf `mihub.digital`. `CITATION.cff` begründet in einem Kommentar, warum `license` ein Einzelwert bleibt. Von den Schritten 1 bis 8 ist nichts umgesetzt: Es gibt keine `.zenodo.json`; `CITATION.cff` nennt weiter openEHR und „as below“.

**Erster Schritt diese Woche:** Entscheidungen 1, 3 und 4 treffen und Schritt 1 ausführen: Typ, Sprache, Förderung und Verknüpfung in beiden Datensätzen ändern, danach den DataCite-Eintrag prüfen (Adresse in 1.5). Fehlt der Erratum-Hinweis aus Paket 1 noch, kann die Beschreibung später folgen; Metadaten lassen sich laut Zenodo-Hilfe jederzeit bearbeiten.

**Nicht bekannt oder nicht bestätigt** (vollständig in Abschnitt 5):

- Nichts wurde gegen Zenodo getestet (kein Zugang). Alles, was eine Anmeldung braucht, ist aus Hilfe, Quelltext und öffentlichen API-Antworten abgeleitet.
- Ob sich der Ressourcentyp eines veröffentlichten Datensatzes im Webformular ändern lässt (Indiz dafür: Datensatz 21029417 des Schwester-Repos) und ob Zenodo die Änderung sofort an DataCite weitergibt.
- Ob ein `grants`-Eintrag mit dem BMFTR-Kennzeichen das Release scheitern lässt, ob `communities` in der Datei wirkt und ob Angaben aus dem Webformular bei der nächsten Version verloren gehen.
- Ob `x-release-please-date` in diesem Repo wie beschrieben arbeitet. Mit Typ Dataset entfällt sehr wahrscheinlich die Software-Heritage-Kennung.
- MDM-Portal: verlangte ODM-Version und Pflegezustand. ISO 13972 und ISO/IEC 11179: Stand nur über Suchtreffer belegt (iso.org antwortet mit HTTP 403).

**Entscheidungen der Maintainer:in** (alle 14 mit vollem Wortlaut in Abschnitt 6):

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| 1 | Welcher Zenodo-Typ? | Dataset · Model · Other · Software belassen | Dataset |
| 2 | `.zenodo.json` einführen? | ja, mit CI-Abgleich · ja, aus der CFF erzeugt · nein, nur Webformular je Version | ja, mit CI-Abgleich (Python-Skizze aus Anhang A) |
| 3 | rc.1 und rc.2 berichtigen? | beide jetzt · nur rc.2 · erst ab 0.2.0 | beide jetzt, mit gekürzter Beschreibung und Erratum-Hinweis aus Paket 1 |
| 4 | Förderung wie eintragen? | `notes` + Custom Award im Webformular · `grants` in der Datei versuchen | `notes` + Custom Award; kein `grants` |
| 5 | Zenodo-Community? | eigene „mihub“ · Anfrage bei „nfdi4health“ · „mii“ · keine | eigene „mihub“ für Katalog und BPMN-Pfad; „mii“ nicht |
| 9 | GitHub-Pages-Seite bauen? | vor 0.2.0 · nach 0.2.0 · nein | nach 0.2.0 |
| 10 | MDM-Portal-Probe? | eine Phase nach 0.2.0 · nein | eine Phase als Probe, danach entscheiden |
| 13 | Verknüpfungen in `.zenodo.json`? | feste Liste (BPMN-DOI, Repo-URL) · weglassen: Tag-Link bleibt von selbst, BPMN-DOI je Version von Hand | feste Liste |
| 14 | Sprache des Beschreibungstexts auf Zenodo? | Englisch zuerst, deutscher Absatz · Deutsch zuerst, englischer Absatz | Englisch zuerst; das Sprachfeld bleibt `deu` |
| 6–8, 11, 12 | Fünf Detailfragen: englischer Titel, Schlagwörter, `references[0].type`, Affiliationen, `date-released` | Empfehlungen gesammelt annehmen · einzeln entscheiden | gesammelt annehmen: Titel unverändert, 22 Schlagwörter, `data`, Affiliationen ergänzen, Annotation `x-release-please-date` |

## 0 Grundlage, Grenzen und Kernaussagen

**Grundlage.** Alle Web-Angaben wurden am 2026-11-28 abgerufen; die Quellen stehen in Abschnitt 7. Die Gegenprüfung hat sie am selben Tag erneut abgerufen; was sie geändert hat, steht im vorletzten Abschnitt.

**Nicht getestet.** Die Recherche hatte keinen Zenodo-Zugang. Alles, was eine Anmeldung braucht (Datensatz bearbeiten, Community anlegen, Release auslösen), ist aus Doku, Quelltext und öffentlichen API-Antworten abgeleitet und so gekennzeichnet.

**Zeilenangaben.** Sie gelten für `fda8c99`. Im Arbeitsstand stehen in `CITATION.cff` nach Zeile 38 drei neue Kommentarzeilen; alles danach liegt dort drei Zeilen tiefer (zum Beispiel `version` in Zeile 48 statt 45). Angaben der Form `git show <tag>:CITATION.cff` gelten für den genannten Tag.

**Kernaussagen der Recherche.**

1. Der Katalog steht auf Zenodo als „Software“, obwohl `CITATION.cff` seit dem ersten Release `type: dataset` sagt. Ursache: Zenodo liest das Feld `type` aus der CFF nicht. Ohne `.zenodo.json` setzt die GitHub-Integration immer „Software“.
2. Empfehlung: Typ **Dataset**. Das ist der einzige passende Typ, der für `.zenodo.json` dokumentiert ist. Das Schwester-Repo (BPMN-Pfad) macht es seit 2026-09-04 genau so (erstes Release mit der Datei: v0.4.0-rc.1 vom 2026-09-05).
3. Weg: eine `.zenodo.json` anlegen (Entwurf in 1.7) und per CI gegen `CITATION.cff` prüfen. Die Prüfung des Schwester-Repos lässt sich nicht 1:1 übernehmen (siehe 1.9).
4. Die zwei vorhandenen Datensätze (rc.1, rc.2) lassen sich im Webformular ohne neue Version und ohne neuen DOI korrigieren. Für sie gilt eine gekürzte Beschreibung, weil beide Fassungen noch keine hausärztliche Phase enthalten (siehe 1.5).
5. Die Förderung (BMFTR, 01ZZ2506A) lässt sich voraussichtlich **nicht** über `grants` in `.zenodo.json` eintragen (aus Doku und Quelltext abgeleitet, nicht getestet). Sie gehört in `notes` und zusätzlich als „Custom award“ ins Webformular.
6. Die Zenodo-Community „mii“ hat einen einzigen Datensatz (von 2021). Sie bringt keine Reichweite.
7. Ergänzungen, die zu einem kleinen Team passen: (a) GitHub-Pages-Seite aus den YAMLs, (b) eigene Zenodo-Community für beide MiHUB-Datensätze plus Links von den Projektseiten, (c) später ein Eintrag im MDM-Portal. Nicht jetzt: FAIRsharing, Simplifier, ART-DECOR, eigenes Metadaten-Register, OpARA.
8. Sprache: überall Deutsch für den Inhalt angeben (`de` im YAML, `deu` bei Zenodo). Englisch bleibt auf Beschreibung und Schlagwörter beschränkt.

## 1 Zenodo

### 1.1 Ist-Stand der Datensätze

Abgefragt über `https://zenodo.org/api/records/<id>` und `https://api.datacite.org/dois/<doi>`.

| Merkmal | rc.1 (21083230) | rc.2 (21106995) | zum Vergleich: BPMN-Pfad (24285012, Concept 20943916) |
| --- | --- | --- | --- |
| Ressourcentyp | Software | Software | Dataset |
| DataCite `resourceTypeGeneral` | Software | Software | Dataset |
| schema.org-Typ laut DataCite | SoftwareSourceCode | SoftwareSourceCode | Dataset |
| Sprache | leer | leer | `deu` (DataCite: `de`) |
| Lizenz | cc-by-4.0 | cc-by-4.0 | cc-by-sa-4.0 |
| Förderung (`grants` / `fundingReferences`) | leer | leer | leer (steht dort im Feld `notes`) |
| Verknüpfungen | nur GitHub-Tag (isSupplementTo) | nur GitHub-Tag (isSupplementTo) | nur GitHub-Tag (isSupplementTo) |
| Communities | keine | keine | keine |
| `notes` | Zitierbitte „as below“ | Zitierbitte „as below“ | Zweck, Förderung, Lizenzaufteilung |
| Dateien | ein ZIP (267 267 Byte) | ein ZIP (267 578 Byte) | ein ZIP |
| Autor:innen | 3 | 6 | 4 |
| Software-Heritage-Kennung (`swh`) | vorhanden | vorhanden | fehlt |
| Zitat im APA-Stil | „… (Version v0.1.0-rc.1) [Computer software]. Zenodo.“ | „… (Version v0.1.0-rc.2) [Computer software]. Zenodo.“ | „… (Version v0.6.3-rc.1) [Dataset]. Zenodo.“ |

Vier Nebenbefunde:

- Die `CITATION.cff` im Tag `v0.1.0-rc.2` nennt noch `version: "0.1.0-rc.1"` und `date-released: "2026-06-30"` (`git show v0.1.0-rc.2:CITATION.cff`, Zeilen 44–45). Zenodo stört das nicht, weil es Version und Datum aus dem Tag nimmt. Das archivierte ZIP enthält aber eine CFF mit falscher Version.
- Die Beschreibung auf Zenodo nennt openEHR-Mappings. Im Arbeitsstand gibt es keins: `standard_mappings` zählt fhir-mii-kds 72, fhir-r4-base 38, obds 18, kbv-mio 7, mcode 5, gematik-epa-fhir 4, übrige 9, openEHR 0 (Auszählung über `elements/*/*.yaml`). Das gehört zu Paket 3, betrifft aber den Beschreibungstext unten.
- Die beiden archivierten Fassungen enthalten 51 Elemente in drei Phasen: Nachsorge 18, Palliativ 18, Verlaufsbeobachtung 15 (`git ls-tree` auf beide Tags). Die hausärztliche Phase fehlt dort noch, und alle 51 Elemente nennen noch `language: [de, en]`. Das ist für die Korrektur in 1.5 wichtig.
- Der Datensatz rc.2 trägt auf Zenodo die Version „v0.1.0-rc.2“ und das Datum 2026-07-01, obwohl die CFF im Tag `0.1.0-rc.1` und 2026-06-30 nennt. Das zeigt am eigenen Datensatz, dass Zenodo `version` und `date-released` nicht aus der CFF nimmt.

### 1.2 Warum „Software“, obwohl die CFF „dataset“ sagt

- Beide Tags enthalten `type: dataset` (`git show v0.1.0-rc.1:CITATION.cff` und `v0.1.0-rc.2:CITATION.cff`, jeweils Zeile 15). Eine `.zenodo.json` gab es in keinem Tag.
- Zenodos CFF-Leser kennt nur sechs Felder (Tabelle in 1.4). `type` ist nicht darunter. Quelle: `site/zenodo_rdm/vcs/schemas.py`, Klasse `CitationMetadataSchema`, im Repo `zenodo/zenodo-rdm` (Stand `c7e8994`, 2026-11-26).
- Der Vorgabewert der Integration ist `resource_type = software`. Quelle: `invenio_rdm_records/services/vcs/metadata.py`, `default_metadata`, im Repo `inveniosoftware/invenio-rdm-records` (Stand `25b8331`, 2026-11-27).
- Einschränkung: Ob zenodo.org genau diese Quelltext-Stände betreibt, ist nicht bekannt. Das beobachtete Verhalten (CFF sagt dataset, Datensatz ist Software) passt dazu.
- Die Zenodo-Hilfe zeigt in ihrem CFF-Beispiel „mit allen unterstützten Feldern“ auch `type` und `version`. Der Quelltext liest beide nicht. Die eigenen Datensätze passen zum Quelltext, nicht zum Hilfe-Beispiel (siehe 1.1).

### 1.3 Welche Ressourcentypen Zenodo heute anbietet

Quelle: `https://zenodo.org/api/vocabularies/resourcetypes?size=200` → 43 Einträge.

- **Ohne Untertyp:** dataset, software, model, workflow, other, event, lesson, physicalobject, poster, presentation, video, publication, image.
- **Untertypen von publication (23):** annotationcollection, article, book, conferencepaper, conferenceproceeding, datamanagementplan, datapaper, deliverable, dissertation, journal, milestone, other, patent, peerreview, preprint, proposal, report, section, softwaredocumentation, standard, taxonomictreatment, technicalnote, workingpaper.
- **Weitere Untertypen:** image-diagram, -drawing, -figure, -other, -photo, -plot; software-computationalnotebook.

Für einen Datenelement-Katalog kommen fünf Typen in Frage (die letzte Zeile zeigt zum Vergleich den heutigen Typ):

| Zenodo-Typ | DataCite `resourceTypeGeneral` | schema.org (Zenodo-Vokabular) | APA-Zitat bei Zenodo | In `.zenodo.json` dokumentiert? | Passung |
| --- | --- | --- | --- | --- | --- |
| **dataset** | Dataset | Dataset | mit Zusatz „[Dataset]“ (beobachtet an 24285012) | ja (`upload_type: dataset`) | **gut.** DataCite versteht darunter Daten in einer festgelegten Struktur. Das trifft auf YAML-Dateien und CSV-Katalog zu. |
| model | Model | CreativeWork | mit Zusatz „[Figure]“ (beobachtet an 24635810; das Vokabular ordnet model dem Zitiertyp „figure“ zu) | nein; die Legacy-Doku führt `model` nicht als `upload_type` | inhaltlich denkbar (klinisches Informationsmodell), praktisch schlecht: falscher Zusatz im Zitat, kein schema.org-Dataset, nicht dokumentiert |
| publication-standard | Standard | „other“ | ohne Typzusatz (beobachtet an 24567289) | nein; `standard` fehlt in der Liste der `publication_type` | passt nicht. DataCite meint damit etwas, das durch Autorität oder Konsens festgelegt ist. Der Katalog ist ein Autorenentwurf. |
| other | Other | CreativeWork | ohne Typzusatz (beobachtet an 24636446) | ja | Notlösung, sagt nichts aus |
| publication-technicalnote / -report | Text / Report | ScholarlyArticle | ohne Typzusatz (beobachtet an 24635800 und 24633183) | ja (`upload_type: publication` + `publication_type`) | für einen Methodikbericht geeignet, nicht für den Katalog selbst |
| software (heute) | Software | SoftwareSourceCode | mit Zusatz „[Computer software]“ | ja (Vorgabe) | falsch. Software sind nur die Skripte in `scripts/`. |

Zu „nicht dokumentiert“: Der Quelltext prüft `upload_type` nicht gegen eine feste Liste. Er bildet daraus die Typ-Kennung (`legacy/deserializers/metadata.py`, `load_upload_type`), und die Kennungen `model` und `publication-standard` stehen im Vokabular. `"upload_type": "model"` käme also vermutlich durch. Getestet ist das nicht, zugesichert auch nicht.

Was der Typ sonst noch bewirkt:

- **Suchfilter auf Zenodo:** Der Filter „Resource types“ hat die Gruppen publication, dataset, software, image, presentation, other, poster, model, lesson, video (API-Antwort `aggregations.resource_type`). Wer nach „Dataset“ filtert, findet den Katalog heute nicht.
- **Export in Zitierformate (laut DataCite-API):** Software → RIS `COMP`, schema.org `SoftwareSourceCode`; Dataset → RIS `DATA`, schema.org `Dataset`, CSL `dataset`.
- **Google Dataset Search:** verlangt schema.org-`Dataset` oder DCAT. Als „Software“ oder „Model“ erfüllt der Eintrag das nicht. Ob Google den Zenodo-Eintrag als Dataset tatsächlich aufnimmt, ist nicht bestätigt.
- **OpenAIRE:** Das Zenodo-Vokabular ordnet dataset und model dem OpenAIRE-Typ „dataset“ zu, software dem Typ „software“.
- **Software Heritage:** Die zwei Software-Datensätze des Katalogs haben eine `swh`-Kennung, der Dataset-Datensatz des BPMN-Repos hat keine. Die Zenodo-Hilfe beschreibt die Archivierung bei Software Heritage nur für Software-Datensätze, und das Modul `invenio-swh` lässt in der Vorgabe nur den Typ `software` zu (`SWH_ACCEPTED_RECORD_TYPES`; welche Einstellung zenodo.org nutzt, ist nicht einsehbar). Mit „Dataset“ entfällt die Zweitarchivierung also sehr wahrscheinlich. Sicher ist sie auch bei „Software“ nicht: Die zwei ältesten BPMN-Datensätze (20943917, 20945321) sind „Software“ und haben keine `swh`-Kennung. Der Verlust ist verkraftbar.
- **FAIR-Bewertung:** Ein Bewertungswerkzeug (z. B. F-UJI) wurde nicht ausgeführt. Ob der Typ dort Punkte kostet oder bringt, ist nicht bestätigt.

### 1.4 Wie die Zenodo-GitHub-Integration die Metadaten wählt

**Vorrang.** Gibt es im getaggten Commit eine `.zenodo.json`, nimmt Zenodo nur sie und ignoriert `CITATION.cff` vollständig. Sonst liest es die CFF. Sonst gelten Vorgaben aus dem GitHub-Repo. Quellen: Zenodo-Hilfe „CITATION.cff“ und „.zenodo.json“; Quelltext `site/zenodo_rdm/vcs/release.py`, Methode `build_metadata`.

**Vorgaben, die immer gesetzt werden** (und von `.zenodo.json` bzw. CFF nur überschrieben werden, wenn das Feld dort vorkommt):

| Feld | Vorgabe |
| --- | --- |
| Ressourcentyp | software |
| Version | Name des Tags, z. B. `v0.1.0-rc.2` |
| Veröffentlichungsdatum | Datum des GitHub-Release |
| Titel | `<owner>/<repo>: <Release-Name>` |
| Beschreibung | Text des GitHub-Release, sonst Repo-Beschreibung |
| Verknüpfung | GitHub-URL des Tags, Relation isSupplementTo, Typ software |
| Autor:innen | GitHub-Contributors |
| Lizenz | von GitHub erkannte Repo-Lizenz, sonst cc-by-4.0 |
| Zusatzfeld | `code:codeRepository` = Repo-URL |

**Was Zenodo aus `CITATION.cff` liest** (nur wenn keine `.zenodo.json` da ist):

| CFF-Feld | Zenodo-Feld | Anmerkung |
| --- | --- | --- |
| `title` | Titel | Pflicht, mindestens 3 Zeichen |
| `abstract` | Beschreibung | |
| `authors` (`family-names`, `given-names`, `name`, `affiliation`, `orcid`) | Autor:innen | wird zu „Nachname, Vorname“; ungültige ORCID bricht ab |
| `keywords` | Schlagwörter | |
| `license` | Lizenz | nur **ein** Wert als Text; eine Liste würde scheitern |
| `message` | `notes` | daher steht „please cite them as below“ in den Zenodo-Notizen |
| `type`, `doi`, `identifiers`, `references`, `version`, `date-released`, `url`, `repository-code`, `contact`, `preferred-citation` | – | werden nicht gelesen |

`type: dataset` in der CFF hat bei Zenodo also keine Wirkung. Es wirkt nur bei GitHub („Cite this repository“) und bei Werkzeugen, die die CFF direkt lesen.

**Was `.zenodo.json` kann** (Legacy-Format; Quelle: `developers.zenodo.org` und `site/zenodo_rdm/legacy/deserializers/metadata.py`): `upload_type` (+ `publication_type`, `image_type`), `title`, `description`, `creators`, `contributors` (mit Rolle), `license`, `access_right`, `language`, `keywords`, `notes`, `related_identifiers`, `references`, `grants`, `communities`, `version`, `publication_date`, `subjects`, `dates`, `locations`. Die Zenodo-Hilfe nennt `grants`, `communities`, `access_right`, `related_identifiers` und Rollen für Mitwirkende als Gründe, die Datei zu nutzen.

**Fallstricke** (aus dem Quelltext abgeleitet, nicht getestet):

1. Unbekannte Felder verwirft Zenodo stillschweigend. Ein Tippfehler im Feldnamen fällt also nicht auf.
2. Ungültige Werte (unbekannte Lizenz, Sprachcode mit falscher Länge, kaputtes JSON) lassen das Release auf Zenodo scheitern. Der Fehler steht dann in Zenodo unter GitHub → Repository → fehlgeschlagenes Release → „Errors“ (Zenodo-Hilfe). Laut Quelltext verschickt Zenodo zusätzlich eine Benachrichtigung; an wen, wurde nicht geprüft. Zur Korrektur braucht es ein neues Release. Zum Sprachcode: Die Doku verlangt drei Buchstaben; der Quelltext nimmt auch zwei (`de`) und wandelt sie um.
3. Eigene `related_identifiers` **ersetzen** die Vorgabe. Der Link auf das GitHub-Tag fällt dann weg, wenn man ihn nicht selbst einträgt. Die Gegenprobe steht im Schwester-Repo: Dessen `.zenodo.json` hat kein `related_identifiers`, und der Tag-Link ist im Datensatz 24285012 erhalten.
4. Fehlt `license` und ist `upload_type: dataset`, setzt das Legacy-Schema CC0-1.0, sofern GitHub keine Repo-Lizenz erkennt. Die Lizenz deshalb immer ausdrücklich angeben. Für dieses Repo erkennt GitHub derzeit CC-BY-4.0 (API-Feld `license.spdx_id`).
5. `grants` nimmt nur Förderungen aus der OpenAIRE-Liste. Die Legacy-Doku nennt dafür 26 Förderer-Kennungen, die Zenodo-Hilfe zehn Förderer mit Standard-Awards (u. a. EU-Kommission, NIH, NSF, UKRI, NWO, ANR). Das BMFTR (Förderer-DOI `10.13039/501100002347`) steht in keiner der beiden Listen. Die Suche nach `01ZZ2506A` in `https://zenodo.org/api/awards` liefert 0 Treffer, die Suche nach Awards dieses Förderers (`funder.id:04pz7b180`) ebenfalls. Ein `grants`-Eintrag mit diesem Kennzeichen würde voraussichtlich das Release scheitern lassen.
6. Jedes neue Release baut die Metadaten neu aus `.zenodo.json` auf. Was nur im Webformular nachgetragen wurde (z. B. ein Custom Award), geht bei der nächsten Version voraussichtlich nicht mit. Communities hängen dagegen am Gesamtdatensatz und gelten für alle Versionen (in der API unter `parent.communities` sichtbar).
7. Zenodo liest `.zenodo.json` über die GitHub-API am Tag, nicht aus dem ZIP. Die Datei muss also im getaggten Commit auf `main` liegen, darf aber per `export-ignore` aus dem ZIP herausgehalten werden (so im Schwester-Repo, `.gitattributes` Zeile 48).

### 1.5 Lassen sich die vorhandenen Datensätze ohne neue Version ändern?

Ja, soweit es um Metadaten geht.

- Die Zenodo-Hilfe („Manage records“ → „Edit published records“) sagt: Metadaten eines veröffentlichten Datensatzes lassen sich jederzeit bearbeiten; der DOI bleibt unberührt; die Änderung wird mit „Publish“ sichtbar.
- Dateien lassen sich nach der Veröffentlichung nur über den Zenodo-Support ändern. Das ZIP von rc.1 und rc.2 bleibt also, wie es ist.
- Die Hilfe nennt als Beispiele Titel und Autor:innen. Den Ressourcentyp nennt sie nicht eigens. Dass auch er änderbar ist, ist **nicht bestätigt**. Es gibt aber ein Indiz: Der Datensatz 21029417 des Schwester-Repos (v0.3.0-rc.1) entstand am 2026-06-29 ohne `.zenodo.json` im Tag, nach Quelltext also als „Software“. Heute ist er „Dataset“, zuletzt geändert am 2026-09-04; seine Notiz ist noch die alte Zitierbitte aus der CFF. Die Änderungshistorie ist öffentlich nicht einsehbar, deshalb bleibt es ein Indiz.
- Ob Zenodo die geänderten Metadaten sofort an DataCite weitergibt, ist nicht bestätigt. Im genannten Fall führt DataCite den Datensatz heute als Dataset; wann die Änderung dort ankam, lässt sich nicht ablesen. Nach der Änderung prüfen: `https://api.datacite.org/dois/10.5281/zenodo.21106995` (Felder `types`, `language`, `fundingReferences`, `relatedIdentifiers`).
- Bearbeiten kann, wem der Datensatz gehört (das Zenodo-Konto, das die GitHub-Integration eingerichtet hat), und Kurator:innen einer Community, bei der der Datensatz eingereicht wurde (Zenodo-Hilfe „Submit to community“).

Vorschlag für beide vorhandenen Versionen (Webformular, je etwa 10 Minuten):

| Feld im Webformular | Neuer Wert |
| --- | --- |
| Resource type | Dataset |
| Languages | German |
| Description | gekürzte Fassung des Textes aus 1.7: ohne „primary care“ und ohne „hausärztliche Versorgung“, weil rc.1 und rc.2 nur drei Phasen enthalten (51 Elemente, siehe 1.1); dazu der Erratum-Hinweis aus Paket 1 |
| Additional descriptions → Notes | Text aus 1.7 statt „please cite them as below“ |
| Funding → „Add custom“ | Förderer per ROR `04pz7b180` wählen; Nummer `01ZZ2506A`; Titel laut Förderkatalog des Bundes: „MiHUB - Medical Informatics Hub - Teilprojekt TU Dresden: Projektkoordination und Infrastruktur“ |
| Related works | zusätzlich zum vorhandenen GitHub-Tag-Link: „Is supplement to“ DOI `10.5281/zenodo.20943916`, Typ Dataset |
| Licenses | cc-by-4.0 belassen; ob Apache-2.0 als zweite Lizenz dazukommt, entscheidet Paket 7 |
| Keywords | Liste aus 1.7 ohne „primary care“ und „Hausärztliche Versorgung“ |
| Communities | je nach Entscheidung in Abschnitt 6 |

Ein ausformulierter Kurztext für die Beschreibung von rc.1 und rc.2 liegt nicht vor. Vorgegeben ist nur, was gegenüber 1.7 entfällt.

Hinweis zum Förderer: Zenodo führt ROR `04pz7b180` noch als „Federal Ministry of Education and Research“ / „Bundesministerium für Bildung und Forschung“. Die Suche nach „BMFTR“ liefert in Zenodos Förderer-Liste 0 Treffer. ROR selbst führt die Organisation inzwischen als „Bundesministerium für Forschung, Technologie und Raumfahrt“. Der Förderkatalog des Bundes führt das Vorhaben 01ZZ2506A unter dem Ressort BMFTR, Laufzeit 2026-01-01 bis 2029-12-31.

### 1.6 Empfehlung

**Typ Dataset, gesetzt über eine `.zenodo.json`.** Gründe:

1. Die DataCite-Definition passt: strukturierte Daten, hier ein YAML je Element plus CSV-Katalog.
2. Es ist der einzige passende Typ, den die Doku für `.zenodo.json` nennt. „model“ und „standard“ sind dort nicht dokumentiert.
3. Das Schwester-Repo nutzt genau diesen Weg seit v0.4.0-rc.1 (2026-09-05). Sein neuester Datensatz 24285012 vom 2026-11-16 ist Dataset mit Sprache `deu`. Beide MiHUB-Artefakte wären dann gleich typisiert.
4. Das Zitat bekommt den Zusatz „[Dataset]“ statt „[Computer software]“.
5. Ein vergleichbarer deutscher Katalog steht ebenfalls als Dataset auf Zenodo: die Datensatzbeschreibung des Forschungsdatenzentrums Gesundheit (`10.5281/zenodo.17789383`, Sprache `deu`, CC BY 4.0, mit CSV-Dateien und einer GitHub-Pages-Ansicht).

Preis: `CITATION.cff` und `.zenodo.json` müssen gleich gehalten werden (siehe 1.9), und die automatische Software-Heritage-Kennung entfällt sehr wahrscheinlich (siehe 1.3).

### 1.7 Entwurf `.zenodo.json`

Der Entwurf gilt ab dem nächsten Release (Arbeitsstand: 112 Elemente in vier Phasen); für rc.1 und rc.2 siehe 1.5. Er ist vollständig bis auf die sechs Personen-Einträge. Diese bitte 1:1 aus `CITATION.cff` Zeilen 17–38 übernehmen (Reihenfolge beibehalten, Schreibweise „Nachname, Vorname“, ORCID nur als 16-stellige Kennung). Namen stehen hier bewusst nicht.

```json
{
  "upload_type": "dataset",
  "title": "Lungenkrebs-Datenelemente – MiHUB (Datenelement-Katalog)",
  "description": "<p><strong>Lung cancer data elements – MiHUB (data element catalogue).</strong> Structured, versioned catalogue of clinical data elements along the lung-cancer patient pathway (NSCLC, SCLC), developed in the MiHUB project (TU Dresden, Forschungsgruppe Digital Health). One YAML file per data element is the single source of truth. Each element has a clinical definition, terminology bindings, guideline evidence and, where available, mappings to existing standards (e.g. MII core data set, oBDS, KBV-MIO, mCODE). The element metadata are oriented on ISO 13972:2022. A generated data dictionary (CSV, Markdown) is included. Care phases covered: oncological follow-up, monitoring under systemic therapy, palliative care, primary care.</p><p><strong>Language:</strong> the content (labels, definitions, notes) is German; field names and this description are English.</p><p><strong>Status:</strong> author draft, created with AI assistance (see AI_USAGE.md), not clinically validated, not for use in direct patient care (see DISCLAIMER.md).</p><p>The catalogue supplements the BPMN patient-pathway models of the sibling repository mihub-lung-cancer-pathway (https://doi.org/10.5281/zenodo.20943916).</p><p><strong>Deutsch:</strong> Strukturierter, versionierter Katalog klinischer Datenelemente entlang des Lungenkrebs-Patientenpfads (Nachsorge, Verlaufsbeobachtung unter Systemtherapie, Palliativversorgung, hausärztliche Versorgung). Autorenentwurf, KI-gestützt erstellt, nicht klinisch validiert.</p>",
  "creators": [
    { "name": "<Nachname, Vorname — CITATION.cff authors[0]>", "affiliation": "<wie CITATION.cff>", "orcid": "<0000-0000-0000-0000>" },
    { "name": "<authors[1]>", "affiliation": "<wie CITATION.cff>", "orcid": "<…>" },
    { "name": "<authors[2]>", "affiliation": "<fehlt in CITATION.cff — ergänzen>", "orcid": "<…>" },
    { "name": "<authors[3]>", "affiliation": "<fehlt in CITATION.cff — ergänzen>", "orcid": "<…>" },
    { "name": "<authors[4]>", "affiliation": "<fehlt in CITATION.cff — ergänzen>", "orcid": "<…>" },
    { "name": "<authors[5]>", "affiliation": "<wie CITATION.cff>", "orcid": "<…>" }
  ],
  "license": "cc-by-4.0",
  "access_right": "open",
  "language": "deu",
  "keywords": [
    "data elements", "data dictionary", "clinical information model", "ISO 13972",
    "lung cancer", "NSCLC", "SCLC", "oncology", "follow-up care", "palliative care", "primary care",
    "FHIR", "MII core data set", "oBDS", "MiHUB", "Medical Informatics Initiative",
    "Datenelemente", "Datenkatalog", "Lungenkarzinom", "Nachsorge", "Palliativversorgung",
    "Hausärztliche Versorgung"
  ],
  "related_identifiers": [
    { "identifier": "10.5281/zenodo.20943916", "relation": "isSupplementTo", "resource_type": "dataset" },
    { "identifier": "https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway-data-elements", "relation": "isSupplementTo", "resource_type": "software" }
  ],
  "notes": "Funding: German Federal Ministry of Research, Technology and Space (BMFTR), grant 01ZZ2506A (Medical Informatics Initiative, Medical Informatics Hub / MiHUB). Licences: data elements, documentation and catalogue are CC BY 4.0; the scripts in scripts/ are Apache-2.0; codes and quotations from third-party terminologies and guidelines remain subject to their own terms (see README and LICENSE). Concept DOI (all versions): 10.5281/zenodo.21083229. Please cite the version DOI of the release you used. Research, education and interoperability-reference artifact; no medical purpose is assigned (see DISCLAIMER.md)."
}
```

Erläuterungen zu einzelnen Feldern:

| Feld | Begründung |
| --- | --- |
| `title` | Unverändert, damit das Zitat über die Versionen gleich bleibt. Der englische Titel steht als erster Satz der Beschreibung. Ein eigenes Feld für einen übersetzten Titel kennt `.zenodo.json` nicht. |
| `description` | Englisch, damit internationale Suchen greifen, plus ein deutscher Absatz. Keine Elementzahlen, damit der Text nicht bei jedem Release veraltet. Kein openEHR (kein Mapping vorhanden). Die Formulierung zu ISO 13972 bitte mit dem Ergebnis von Paket 3 abgleichen. |
| `version`, `publication_date` | Bewusst weggelassen. Zenodo nimmt die Version aus dem Tag und setzt das Datum selbst. |
| `language` | `deu`. Die Legacy-Doku verlangt ISO 639-2 oder 639-3. Zenodo gibt das an DataCite als `de` weiter (beobachtet am BPMN-Datensatz). Der Quelltext nähme auch `de` und wandelt es in `deu` um; die Form der Doku ist sicherer. |
| `related_identifiers[0]` | Concept-DOI des BPMN-Pfads, damit die Verknüpfung auf die jeweils neueste Fassung zeigt. `isSupplementTo` entspricht der Aussage in `CITATION.cff` Zeilen 11–14. Hinweis aus Paket 4: Auf Elementebene gibt es den Bezug zu BPMN-Schritten noch nicht. |
| `related_identifiers[1]` | Ersetzt die Vorgabe (GitHub-Tag), die sonst entfiele. Eine tag-genaue URL geht in einer statischen Datei nicht. Die Alternative: `related_identifiers` ganz weglassen. Dann bleibt der tag-genaue Link von selbst erhalten (so im Schwester-Repo), der Verweis auf den BPMN-Pfad muss aber je Version im Webformular nachgetragen werden (Entscheidung 13). |
| `notes` | Trägt Förderung und Lizenzaufteilung dauerhaft, weil beides sonst je Version von Hand nachzutragen wäre. Förderangabe nach `README.md`, Abschnitt „Förderhinweis“ (Zeile 306). Der Satz zu Fremdrechten bitte mit Paket 7 abgleichen. |

**Bewusst nicht im Entwurf:**

- `grants`: würde so aussehen: `"grants": [{"id": "10.13039/501100002347::01ZZ2506A"}]`. Das Kennzeichen steht nicht in Zenodos Award-Liste (siehe 1.4 Nr. 5). Deshalb weglassen und die Förderung je Version im Webformular als Custom Award nachtragen.
- `communities`: würde so aussehen: `"communities": [{"identifier": "<slug>"}]`. Ob die GitHub-Integration daraus eine Community-Anfrage macht, ist nicht bestätigt. Die Zenodo-Hilfe nennt das Feld als unterstützt. Der Quelltext legt den Wert nur als Zusatzfeld ab und reicht beim GitHub-Release allein den Metadaten-Teil weiter (`vcs/release.py`, `load_extra_metadata`). Sicherer: einmal im Web „Submit to community“ wählen; das gilt dann für alle Versionen.
- `contributors`: Die Würdigung der Erhebungsgruppen (Befund zu CRediT in der Nutzbarkeitsprüfung) erst eintragen, wenn die Rollen im Manuskript feststehen. Das Legacy-Schema behandelt jeden Eintrag als Person; eine Gruppe ließe sich nur als „Nachname“ ablegen.
- Zweite Lizenz Apache-2.0: `license` nimmt nur einen Wert. Die Aufteilung steht deshalb in `notes`.

### 1.8 Passende Änderungen an `CITATION.cff`

GitHub („Cite this repository“) und andere Werkzeuge lesen weiter die CFF. Vorschlag, nur die geänderten Schlüssel:

```yaml
message: "If you use this catalogue, please cite it with the metadata from this file (concept DOI for all versions; version DOI for a specific release)."
abstract: >-
  Lung cancer data elements – MiHUB (data element catalogue). Structured, versioned catalogue of
  clinical data elements along the lung-cancer patient pathway (NSCLC, SCLC), developed in the
  MiHUB project (TU Dresden / Forschungsgruppe Digital Health). One YAML file per data element with
  clinical definition, terminology bindings, guideline evidence and, where available, mappings to
  existing standards (e.g. MII core data set, oBDS, KBV-MIO, mCODE); element metadata oriented on
  ISO 13972:2022. Content language: German; field names and this abstract: English. Author draft,
  created with AI assistance (AI_USAGE.md), not clinically validated, not for use in direct patient
  care (DISCLAIMER.md). Supplements the BPMN patient-pathway models of the sibling repository
  mihub-lung-cancer-pathway. Funded by the German Federal Ministry of Research, Technology and
  Space (BMFTR), grant 01ZZ2506A.
type: dataset            # bleibt; wirkt bei GitHub, nicht bei Zenodo
license: CC-BY-4.0       # bleibt ein Wert; Skripte in scripts/: Apache-2.0 (siehe README)
url: "https://doi.org/10.5281/zenodo.21083229"
date-released: "2026-07-01" # x-release-please-date
keywords:                # dieselbe Liste wie in .zenodo.json (22 Einträge, siehe 1.7)
  - data elements
  # …
references:
  - type: data           # statt software: der BPMN-Datensatz ist auf Zenodo ein Dataset
    languages: [de]
    # übrige Felder unverändert
```

Begründungen:

| Schlüssel | Warum |
| --- | --- |
| `message` | „as below“ zeigt in der CFF auf nichts. Mit `.zenodo.json` landet der Text nicht mehr in den Zenodo-Notizen. |
| `abstract` | openEHR streichen; Sprache, KI-Unterstützung und Förderung nennen. CFF 1.2.0 hat kein Feld für Förderung und keins für die Sprache des Werks. |
| `license` | Nicht als Liste schreiben. CFF 1.2.0 deutet mehrere Lizenzen als „oder“, nicht als „und“. Das wäre für „Inhalte CC BY, Skripte Apache“ falsch. Bereits umgesetzt (2026-11-28), nicht eingecheckt: Im Arbeitsstand steht über dem Feld ein Kommentar mit genau dieser Begründung (dort Zeilen 39–41); der Wert selbst ist unverändert. |
| `url` | Heute gleich `repository-code`. Der DOI als Landing-Page ist nützlicher. |
| `references[0].type` | Die Typenliste für Referenzen in CFF 1.2.0 kennt `data`, aber nicht `dataset`. |
| `version`, `date-released` | `version` pflegt release-please (`release-please-config.json` Zeile 9; Annotation in `CITATION.cff` Zeile 45). Für das Datum gibt es seit release-please 16.17.0 (2025-02-20) die Annotation `x-release-please-date`. Sie steht im Quelltext (`src/updaters/generic.ts`), aber nicht auf der Doku-Seite `customizing.md`. Die eingesetzte Action v5.0.0 verlangt release-please ab 17.6.0. Vorschlag: Zeile 46 der CFF mit `# x-release-please-date` versehen (im Arbeitsstand sind es die Zeilen 48 und 49). Einschränkung: Eingesetzt wird das Datum des Laufs, der den Release-PR zuletzt aktualisiert hat, nicht das Datum des Merge. In diesem Repo nicht getestet. Bis dahin bleibt die Handarbeit im Release-PR (`docs/go-public-checklist.md` Zeilen 60–61). |

Unverändert bleiben `title`, `authors`, `doi` (Concept-DOI), `repository-code`, `contact`.

### 1.9 Begleitende Änderungen

1. **CI-Abgleich.** `citation-validate.yml` reagiert heute nur auf `CITATION.cff` (Zeilen 9 und 12). `.zenodo.json` in beide `paths` aufnehmen und einen Abgleich-Schritt ergänzen. Das Schwester-Repo hat einen solchen Schritt (Shell mit `grep` und `jq`). Er lässt sich hier **nicht 1:1 übernehmen**: Er zählt alle `family-names`-Zeilen und alle ORCIDs der CFF. In diesem Repo stehen unter `references` drei weitere Personen mit ORCID (9 Zeilen gegenüber 6 Autor:innen). Der Schritt würde also immer fehlschlagen. Abhilfe: ein kleines Python-Skript, das die CFF als YAML liest und nur die `authors` der obersten Ebene vergleicht. Eine getestete Skizze (58 Zeilen, nur PyYAML) steht in Anhang A. Sie vergleicht Typ, Titel, Lizenz, Schlagwörter und Autor:innen (Reihenfolge, Name, ORCID), prüft den Sprachcode und meldet unbekannte Felder und `grants`. Getestet mit sechs Fällen gegen die aktuelle CFF (gleich → 0; je eine Abweichung → 1). Die Affiliation vergleicht sie nicht. Der Workflow braucht dafür Python und `pip install pyyaml` (so schon in `validate.yml` Zeile 25). Die Nutzbarkeitsprüfung vom 2026-11-27 nennt als Alternative, `.zenodo.json` aus der CFF zu erzeugen. Auch dann muss die erzeugte Datei im getaggten Commit liegen, und die CI muss prüfen, dass sie aktuell ist. Der Aufwand ist ähnlich; der Abgleich ist leichter zu durchschauen (Entscheidung 2).
2. **`.gitattributes`.** Zeile `/.zenodo.json export-ignore` ergänzen, wie im Schwester-Repo. Die Datei muss im Tag liegen, gehört aber nicht ins ZIP.
3. **Release-Ablauf** (`docs/go-public-checklist.md` §7, `docs/github-workflow.md`): nach jedem Release (a) Custom Award im Webformular nachtragen, (b) DataCite-Eintrag prüfen, (c) Versions-DOI in README nachziehen.
4. **GitHub-Repo-Einstellungen** (keine Dateiänderung): Homepage auf `https://doi.org/10.5281/zenodo.21083229` setzen (heute leer; das Schwester-Repo hat dort seinen DOI). Beschreibung zweisprachig fassen. Topics um `data-dictionary`, `fhir`, `iso-13972` ergänzen.
5. **Pflichten nach AGENTS.md:** Eintrag in `docs/audit-log.md`; Konsistenz von README (Abschnitt „Zitieren“), Methodik und Checkliste prüfen.

Ein offizielles JSON-Schema für `.zenodo.json` wurde nicht gefunden (SchemaStore führt keins). `cffconvert` kann laut README Zenodo-JSON aus einer CFF erzeugen; die letzte Version 2.0.0 ist von 2021-09-22. Version 2.0.0 setzt `upload_type`, Sprache, Verknüpfungen und Notizen nicht (Quelltext `cffconvert/behavior_shared/zenodo_object_shared.py` im Tag 2.0.0). Empfohlen wird deshalb die eigene kleine Prüfung statt der Generierung mit diesem Werkzeug.

## 2 Alternativen und Ergänzungen zu Zenodo

Bewertet für ein kleines Team. Aufwand: S = Stunden, M = Tage, L = Wochen oder Dauerbetrieb.

| Ort | Zweck | Passung für den Katalog | Aufwand | Wer darf einreichen | Kosten | Vergleichbares Beispiel dort | Urteil |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **GitHub Pages** aus den YAMLs | Lesbare, durchsuchbare Webseite; feste URL je Element | hoch. Löst zugleich Befunde aus Paket 9 (Suche, Einstieg) | S–M einmalig, danach automatisch | Repo-Eigner; bei GitHub Free muss das Repo öffentlich sein (ist es) | keine; Grenzen: 1 GB je Seite, 100 GB/Monat Datenverkehr (weich) | Datensatzbeschreibung FDZ Gesundheit: GitHub-Pages-Ansicht plus Zenodo-Dataset | **empfohlen** |
| **Zenodo-Community** | Sammelseite, über die verwandte Datensätze gefunden werden | „mii“: 1 Datensatz (2021), keine Reichweite. „nfdi4health“: 62 Datensätze, neuester 2026-11-24; MiHUB gehört laut README zur Medizininformatik-Initiative, ein Bezug zu NFDI4Health ist im Repo nicht belegt. Eigene Community „mihub“: existiert nicht, bündelt Katalog und BPMN-Pfad | S | eigene Community: jede Person mit Zenodo-Konto über „New community“ (Zenodo-Hilfe); fremde: jede:r darf einreichen, Kurator:innen entscheiden | keine Angabe gefunden | – | **empfohlen** (eigene Community; Anfrage bei nfdi4health optional) |
| **MDM-Portal** (Portal für Medizinische Datenmodelle) | Register für medizinische Formulare und Datenmodelle im Format CDISC ODM; nach eigener Angabe 25 129 Modelle; richtet sich nach eigener Angabe an die akademische, nicht kommerzielle Forschung | fachlich gut, das Beispiel ist aber dünn: Eintrag 15067 (Lungen-Ergänzung zum ADT/GEKID-Basisdatensatz) stammt von 2016 und enthält ein einziges Item (EGFR-Mutation). Der Katalog braucht eine Umwandlung YAML → ODM-XML | M für den Export, S je Release | registrierte Nutzer:innen (Registrierung kostenlos; auch der Download verlangt eine Anmeldung); Lizenz wählbar: CC BY 4.0, BY-SA 4.0, BY-NC 4.0, BY-NC-SA 4.0; DOI auf Antrag nach Prüfung | keine | „Pulmonary carcinoma“ – Ergänzung zum ADT-Basisdatensatz (Eintrag 15067, CC BY-NC 3.0) | **später prüfen** (nach 0.2.0; erst eine Phase als Probe) |
| **NFDI4Health Health Study Hub** (früher csh.nfdi4health.de, jetzt health-study-hub.de; auf den Seiten von ZB MED als Dienst beschrieben, ein Betreiber ist dort nicht ausdrücklich genannt) | Verzeichnis für Studien, Studiendokumente und Register | mittel. Datenwörterbücher und Variablenkataloge sind als Studiendokumente vorgesehen, hängen aber an einer Studie. Passt, sobald MiHUB-Pilotstudien (AP6–AP8) dort stehen | S–M | Forschende und datenhaltende Organisationen, über Weboberfläche oder API; es gilt eine Publication Policy | keine Angabe gefunden | konkretes Beispiel nicht bestätigt (die Seite lädt nur mit JavaScript) | später, zusammen mit einer Studie |
| **NFDI4Health Local Data Hub** | lokale Installation (angepasstes FAIRDOM-SEEK) für eine Einrichtung; meldet an den Health Study Hub | gering. Das ist Infrastruktur für eine Einrichtung, kein Ort zum Einreichen | L | die betreibende Einrichtung | Betrieb | – | nein |
| **FAIRsharing** | Register für Standards, Datenbanken, Richtlinien | derzeit gering. Standards müssen von einer Community getragen sein. Der Katalog ist ein Autorenentwurf eines Projekts | S | mit Konto; Redaktion prüft | keine Angabe gefunden | Standard-Eintrag eines vergleichbaren Katalogs nicht bestätigt; das MDM-Portal selbst ist dort geführt (FAIRsharing-DOI `10.25504/FAIRsharing.wnk2eq` laut re3data-Eintrag) | nein, erst nach Konsens und Publikation |
| **Simplifier** (FHIR-Artefakte) | Veröffentlichen von FHIR-Profilen und Paketen | derzeit gering. Das erzeugte Logical Model kompiliert nicht fehlerfrei und beschreibt Katalogeinträge, nicht klinische Daten (Paket 5) | M | jedes Konto | Stufe „Entry“ kostenlos (1 Projekt, 1 Mitglied); „Professional“ 2 950 € pro Jahr | MII-Kerndatensatz-Module (heute auf medizininformatik-initiative.de veröffentlicht, z. B. `KDS_Onkologie_2026`) | nein, erst wenn es echte Profile gibt |
| **ART-DECOR** | Werkzeug zum Modellieren von Datensätzen und Value Sets; die MII nutzt es für den Kerndatensatz | fachlich passend, organisatorisch nicht: gehostete Projekte laufen über Supportverträge; wer in den MII-Projekten schreiben darf, ist nicht bestätigt | L | Projektmitglieder mit Schreibrecht | Preise stehen nicht auf der Preisseite | MII-Kerndatensatz (laut MII-Seite) | nein |
| **MII-Infrastruktur** (Kerndatensatz-Seiten, Terminologieserver) | Veröffentlichung der abgestimmten MII-Module | kein Einreichungsweg für Projektkataloge erkennbar; die Weiterentwicklung regelt die KDS-Governance v4.0 vom 2026-05-07 | – | MII-Gremien; Kontakt über die Geschäftsstelle | – | Modul Onkologie | kein Veröffentlichungsort; als Bezug in den Mappings nutzen |
| **ISO/IEC 11179-Metadaten-Register** | Register für Datenelemente mit Registrierungsstatus | ein offenes Register, das fremde Kataloge aufnimmt, wurde nicht gefunden. Eigenbetrieb ist für ein kleines Team zu teuer. Fachlich nah: CoMetaR des Deutschen Zentrums für Lungenforschung (RDF und Git; die Produktivinstanz ist laut Publikation öffentlich einsehbar; wer bearbeiten darf, ist nicht bestätigt) | L | – | Betrieb | CoMetaR (DZL) | nein; CoMetaR eher als fachlicher Kontakt |
| **OpARA** (TU Dresden u. a.) | Institutionelles Repositorium mit DOI und Begutachtung | technisch möglich, erzeugt aber einen zweiten DOI neben Zenodo. Quelltext gehört laut OpARA-Doku vorrangig auf Code-Plattformen | S–M | Forschende der angeschlossenen sächsischen Hochschulen (TU Dresden, TU Bergakademie Freiberg, HTW Dresden, Universität Leipzig) | keine | nicht gesucht | nein, außer eine Vorgabe der TU verlangt es |
| **Projektseiten und Repo-Einstellungen** | Links von tu-dresden.de (FGDH, IMB), mihubx.de und mihub.digital auf Repo und DOI | hoch, weil dort heute nichts steht (Befund „Außerhalb von GitHub …“ der Nutzbarkeitsprüfung; am 2026-11-28 erneut abgerufen: keine der vier Seiten verlinkt github.com, zenodo.org oder doi.org; bei mihub.digital nur die Startseite geprüft) | S | Projektteam | keine | BPMN-Repo: DOI als Homepage gesetzt | **empfohlen**, gehört zum Punkt Zenodo-Community |

Beide Repositorien haben einen re3data-Eintrag (über die re3data-API abgerufen): OpARA `r3d100012966`, MDM-Portal `r3d100013816` (zuletzt geändert 2026-06-08).

### Empfehlung: höchstens drei

1. **GitHub Pages aus den YAMLs.** Kein neuer Dienst, kein neues Konto, läuft im vorhandenen Release-Ablauf. Jede Seite kann den DOI und die Zitierweise zeigen. Die Schema-Adresse liegt im Arbeitsstand auf `mihub.digital` (`schemas/data-element.schema.json` Zeile 3; Auftrag zu Paket 5; bereits umgesetzt am 2026-11-28, nicht eingecheckt; bei `fda8c99` steht dort `mihub.de`). Unter der Schema-Adresse liegt dort noch nichts (HTTP 404, Abruf 2026-11-28). Ob die Pages-Seite unter dieser Domain laufen oder nur dorthin verlinken soll, klärt Paket 5. Hier wird keine zweite Adresse eingeführt. Die Zenodo-Beschreibung verlinkt darauf.
2. **Zenodo in Ordnung bringen und bündeln.** Typ, Sprache, Förderung, Verknüpfung (Abschnitt 1); dazu eine eigene Community „mihub“ für Katalog und BPMN-Pfad und Links von den Projektseiten (FGDH, IMB, mihubx.de, mihub.digital). Das ist der kleinste Schritt mit der größten Wirkung auf Suchdienste, die DataCite auswerten.
3. **MDM-Portal als Probe, nach dem Release 0.2.0.** Eine Phase (z. B. Palliativ, 20 Elemente) nach ODM exportieren und einstellen. Erst danach entscheiden, ob sich der Export für alle Phasen lohnt. Offene Punkte vorab klären: verlangte ODM-Version, Umgang mit deutschsprachigen Modellen, ob das Portal weiter gepflegt wird (auf der Startseite steht nur „©2026“, keine Neuigkeiten mit Datum).

Wenn MiHUB-Pilotstudien registriert werden, gehört der Katalog zusätzlich als Studiendokument in den NFDI4Health Health Study Hub.

## 3 Sprache

Der Inhalt ist deutsch und sollte überall so ausgewiesen sein:

- `[de]` in den Elementen. Bereits umgesetzt (2026-11-28), im Arbeitsstand geprüft, nicht eingecheckt: 112 von 112. Bei `fda8c99` und in den archivierten Fassungen rc.1 und rc.2 steht noch `[de, en]`.
- `"deu"` in `.zenodo.json`.
- Ein Satz im `abstract` der `CITATION.cff`, die für das Werk selbst kein Sprachfeld hat.

Für internationale Leser:innen genügen vorerst die englische Beschreibung in CFF und Zenodo, englische Schlagwörter und ein kurzer englischer Abschnitt in der README. `label_en` kommt später, zuerst für die Elemente, die im Paper gezeigt werden; erst wenn `label_en` und eine englische Definition gepflegt sind, gehört `en` in die Sprachangabe. Offen ist nur die Reihenfolge im Beschreibungstext: Der Entwurf in 1.7 stellt Englisch voran und hängt einen deutschen Absatz an (die Beschreibung des Schwester-Repos ist nur englisch). Wer den Auftrag „Sprache Deutsch“ strenger liest, dreht die Reihenfolge um (Entscheidung 14).

| Ort | Feld | Wert | Code-Norm |
| --- | --- | --- | --- |
| `elements/*/*.yaml` | `iso13972_metadata.language` | `[de]` | ISO 639-1 (so die Schema-Beschreibung im Arbeitsstand, Zeile 369; bei `fda8c99` steht dort nur „ISO 639 codes (de, en).“) |
| `.zenodo.json` | `language` | `"deu"` | ISO 639-2 / 639-3 (Zenodo-Legacy-Doku) |
| DataCite (erzeugt Zenodo) | `language` | `de` | Sprach-Tag nach XML-Schema-Typ `language` |
| `CITATION.cff` | kein Feld für das Werk | Satz im `abstract` | – |
| `CITATION.cff` → `references[]` | `languages` | `[de]` | ISO 639, zwei oder drei Buchstaben |
| GitHub-Repo | Beschreibung | Deutsch und Englisch | – |

## 4 Aktualität der genannten Standards und Werkzeuge

| Standard / Werkzeug | Stand heute | Folge |
| --- | --- | --- |
| Citation File Format | 1.2.0 vom 2021-08-09 ist die neueste Version | `cff-version: 1.2.0` ist aktuell |
| DataCite Metadata Schema | 4.7 vom 2026-03-03 (neu u. a. die Typen Poster und Presentation) | keine; Dataset, Model, Standard, Software sind unverändert |
| Zenodo `.zenodo.json` | weiterhin das Legacy-Format der alten Deposit-API | Typen „model“ und „standard“ dort nicht dokumentiert |
| ISO 13972:2022 | 1. Ausgabe 2022-02; laut Suchtreffern auf iso.org veröffentlicht, keine Änderung bekannt | nicht direkt bestätigt (iso.org antwortet auf automatisierte Abrufe mit HTTP 403, auch bei der Gegenprüfung) |
| ISO/IEC 11179 | Teile 1, 3, 6 in 4. Ausgabe von 2023, Teil 31 neu 2023; zu Teil 3 laut Suchtreffer eine Änderung Amd 1:2026 | nicht direkt bestätigt; nur relevant, falls ein Register erwogen wird |
| release-please | v17.11.2 vom 2026-08-24; Annotationen für Versionsteile und seit 16.17.0 auch für das Datum (`x-release-please-date`, nur im Quelltext beschrieben) | `date-released` lässt sich automatisch setzen (Vorschlag in 1.8, hier nicht getestet) |
| NFDI4Health-Metadatenschema | Version 3.3 (laut Beschreibung des LDH-Repos) | nur relevant für den Health Study Hub |
| cffconvert | 2.0.0 vom 2021-09-22; setzt in der Zenodo-Ausgabe kein `upload_type` | siehe 1.9 |

## 5 Nicht bestätigt

- Ob sich der Ressourcentyp eines veröffentlichten Datensatzes im Webformular ändern lässt (die Hilfe nennt Metadaten allgemein; ein Indiz dafür steht in 1.5).
- Ob Zenodo geänderte Metadaten sofort an DataCite weitergibt.
- Ob `upload_type: "model"` oder `publication_type: "standard"` in `.zenodo.json` funktioniert (nach Quelltext vermutlich ja; nicht getestet).
- Ob `communities` in `.zenodo.json` bei der GitHub-Integration eine Anfrage auslöst (Hilfe und Quelltext widersprechen sich).
- Ob ein `grants`-Eintrag mit dem BMFTR-Kennzeichen das Release tatsächlich scheitern lässt (abgeleitet aus Quelltext und leerer Award-Suche).
- Ob im Webformular nachgetragene Felder bei der nächsten GitHub-Version verloren gehen (abgeleitet aus dem Quelltext).
- Ob zenodo.org die gelesenen Quelltext-Stände betreibt.
- Wer eine Zenodo-Community anlegen darf und ob das etwas kostet.
- Kosten und genaue Einreichungsregeln des Health Study Hub; ein Beispiel für ein dort eingestelltes Datenwörterbuch.
- ODM-Version und Pflegezustand des MDM-Portals.
- Wer den Health Study Hub betreibt und wer in CoMetaR bearbeiten darf.
- Wirkung des Ressourcentyps auf FAIR-Bewertungen und auf Google Dataset Search.
- Ob `x-release-please-date` in diesem Repo wie beschrieben arbeitet (aus dem Quelltext abgeleitet).
- Welche Einstellung zenodo.org für Software Heritage nutzt (`SWH_ACCEPTED_RECORD_TYPES`).
- Stand von ISO 13972 und ISO/IEC 11179 (nur über Suchtreffer; iso.org antwortet mit HTTP 403).
- Ob die Zenodo-Benachrichtigung über ein gescheitertes Release das Konto erreicht, das die Integration eingerichtet hat.

## 6 Entscheidungen für die Maintainer:in

| Nr. | Frage | Optionen | Empfehlung |
| --- | --- | --- | --- |
| 1 | Welcher Zenodo-Typ? | Dataset · Model · Other · Software belassen | Dataset |
| 2 | `.zenodo.json` einführen? | ja, mit CI-Abgleich · ja, aus der CFF erzeugt (Vorschlag aus der Nutzbarkeitsprüfung) · nein, nur Webformular je Version | ja, mit CI-Abgleich (Python, nicht die Shell-Prüfung des Schwester-Repos) |
| 3 | Vorhandene Datensätze rc.1 und rc.2 korrigieren? | beide jetzt · nur rc.2 · gar nicht, erst ab 0.2.0 | beide jetzt, mit gekürzter Beschreibung (ohne hausärztliche Phase) und dem Erratum-Hinweis aus Paket 1 |
| 4 | Förderung wie eintragen? | `notes` + Custom Award im Webformular · `grants` in der Datei versuchen | `notes` + Custom Award; kein `grants` |
| 5 | Zenodo-Community? | eigene „mihub“ · Anfrage bei „nfdi4health“ · „mii“ · keine | eigene „mihub“ für Katalog und BPMN-Pfad; „mii“ nicht |
| 6 | Englischer Titel? | Titel unverändert, englischer Titel als erster Satz der Beschreibung · Paralleltitel im Titelfeld | Titel unverändert lassen |
| 7 | Schlagwörter | Liste aus 1.7 (22, deutsch und englisch) · bisherige 9 | Liste aus 1.7, in beiden Dateien gleich |
| 8 | `references[0].type` in der CFF | `data` · `software` belassen | `data` |
| 9 | GitHub-Pages-Seite bauen? | ja, vor 0.2.0 · ja, nach 0.2.0 · nein | ja, nach 0.2.0 |
| 10 | MDM-Portal-Probe? | eine Phase nach 0.2.0 · nein | eine Phase als Probe, danach entscheiden |
| 11 | Affiliation der drei Autor:innen ohne Angabe ergänzen? | ja · nein | ja, in CFF und `.zenodo.json` gleich |
| 12 | `date-released` automatisch setzen? | Annotation `x-release-please-date` · weiter von Hand | Annotation; beim nächsten Release-PR prüfen, ob das Datum stimmt |
| 13 | Verknüpfungen in `.zenodo.json`? | feste Liste (BPMN-DOI und Repo-URL) · weglassen: Tag-Link von selbst, BPMN-DOI je Version von Hand | feste Liste |
| 14 | Sprache des Beschreibungstexts auf Zenodo | Englisch zuerst, deutscher Absatz · Deutsch zuerst, englischer Absatz | Englisch zuerst; das Sprachfeld bleibt in beiden Fällen `deu` |

Welche Entscheidung welchen Schritt der Kurzfassung betrifft:

| Schritt | Entscheidungen |
| --- | --- |
| 1 Webformular rc.1 und rc.2 | 1, 3, 4, 14 |
| 2 `.zenodo.json` | 1, 2, 4, 6, 7, 11, 13, 14 |
| 3 `CITATION.cff` | 6, 7, 8, 11, 12 |
| 4 CI-Abgleich | 2 |
| 5 Release-Ablauf und Doku | 4 |
| 6 Community und Projektseiten | 5 |
| 7 GitHub Pages | 9 |
| 8 MDM-Portal | 10 |

## 7 Quellen

Alle abgerufen am 2026-11-28.

**Zenodo, DataCite, CFF**

- Zenodo-Datensätze: https://zenodo.org/api/records/21083230 · https://zenodo.org/api/records/21106995 · https://zenodo.org/api/records/24285012 (über Concept 20943916) · ältere Fassungen des BPMN-Pfads: https://zenodo.org/api/records/20943917 · https://zenodo.org/api/records/20945321 · https://zenodo.org/api/records/21029417 · https://zenodo.org/api/records/22327274
- DataCite: https://api.datacite.org/dois/10.5281/zenodo.21106995 · https://api.datacite.org/dois/10.5281/zenodo.21083229 · https://api.datacite.org/dois/10.5281/zenodo.24285012 · https://api.datacite.org/dois/10.5281/zenodo.21083230 · https://api.datacite.org/dois/10.5281/zenodo.21029417
- Zenodo-Vokabulare: https://zenodo.org/api/vocabularies/resourcetypes?size=200 · https://zenodo.org/api/vocabularies/relationtypes?size=100 · https://zenodo.org/api/vocabularies/languages/deu · https://zenodo.org/api/vocabularies/licenses/cc-by-4.0
- Zenodo-Förderer und Awards: https://zenodo.org/api/funders/04pz7b180 · https://zenodo.org/api/funders?q=BMFTR · https://zenodo.org/api/awards?q=01ZZ2506A · https://zenodo.org/api/awards?q=funder.id:04pz7b180 · https://api.ror.org/v2/organizations/04pz7b180
- Zenodo-Communities: https://zenodo.org/api/communities/mii · https://zenodo.org/api/communities/mii/records · https://zenodo.org/api/communities/nfdi4health · https://zenodo.org/api/communities/nfdi4health/records · `https://zenodo.org/api/communities/mihub` (HTTP 404, die Community gibt es nicht)
- Zenodo-Hilfe: https://help.zenodo.org/docs/github/describe-software/citation-file/ · https://help.zenodo.org/docs/github/describe-software/zenodo-json/ · https://help.zenodo.org/docs/deposit/manage-records/ · https://help.zenodo.org/docs/deposit/describe-records/funding/ · https://help.zenodo.org/docs/share/submit-to-community/ · https://help.zenodo.org/docs/communities/ · https://help.zenodo.org/docs/communities/about-communities/ · https://help.zenodo.org/docs/communities/creating-a-community/ · https://help.zenodo.org/docs/github/archive-software/github-upload/
- Zenodo-Legacy-Doku (`.zenodo.json`-Felder): https://developers.zenodo.org/
- Zenodo-Quelltext: https://github.com/zenodo/zenodo-rdm/blob/c7e89940a86e4f69a50b967776db24a2d86b8b29/site/zenodo_rdm/vcs/schemas.py · im selben Stand auch `site/zenodo_rdm/vcs/release.py`, `site/zenodo_rdm/legacy/deserializers/metadata.py` und `site/zenodo_rdm/legacy/deserializers/schemas.py`
- InvenioRDM-Quelltext: https://github.com/inveniosoftware/invenio-rdm-records/blob/25b8331ed008728065eabe0ece2da5ad9507597e/invenio_rdm_records/services/vcs/metadata.py · im selben Stand auch `invenio_rdm_records/services/vcs/release.py` · Software Heritage: https://github.com/inveniosoftware/invenio-swh/blob/main/invenio_swh/config.py · https://github.com/inveniosoftware/invenio-swh/blob/main/invenio_swh/service.py (`validate_record`; Standardzweig, kein fester Commit)
- Beispiel-Datensätze für das Zitatformat: https://zenodo.org/api/records/24635810 (model) · https://zenodo.org/api/records/24567289 (standard) · https://zenodo.org/api/records/24636446 (other) · https://zenodo.org/api/records/24635800 (technicalnote) · https://zenodo.org/api/records/24633183 (report), jeweils mit `Accept: text/x-bibliography` und `?style=apa`
- Vergleichskatalog: https://zenodo.org/api/records/17789383 · https://fdz-gesundheit.github.io/datensatzbeschreibung_fdz_gesundheit/
- DataCite-Schema: https://schema.datacite.org/ · https://datacite-metadata-schema.readthedocs.io/en/4.7/appendices/appendix-1/resourceTypeGeneral/ · https://datacite-metadata-schema.readthedocs.io/en/4.7/introduction/version-update/ · https://datacite-metadata-schema.readthedocs.io/en/4.7/properties/language/
- CFF: https://github.com/citation-file-format/citation-file-format/blob/main/schema.json · https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md (Abschnitt `license`) · https://github.com/citation-file-format/citation-file-format/releases
- cffconvert: https://github.com/citation-file-format/cffconvert · https://github.com/citation-file-format/cffconvert/blob/2.0.0/cffconvert/behavior_shared/zenodo_object_shared.py
- release-please: https://github.com/googleapis/release-please/blob/main/docs/customizing.md · https://github.com/googleapis/release-please/blob/v17.11.2/src/updaters/generic.ts (Zeilen 23–29 und 54–69) · https://github.com/googleapis/release-please/blob/main/CHANGELOG.md (Eintrag 16.17.0, „allow date updating in generic strategy“) · https://github.com/googleapis/release-please-action/blob/45996ed1f6d02564a971a2fa1b5860e934307cf7/package.json
- Google Dataset Search: https://developers.google.com/search/docs/appearance/structured-data/dataset
- Schwester-Repo: https://github.com/forschungsgruppe-digital-health/mihub-lung-cancer-pathway (`.zenodo.json`, `.gitattributes`, `.github/workflows/citation-validate.yml`; Historie der `.zenodo.json` über `gh api repos/…/commits?path=.zenodo.json`: erster Commit `4048b64` vom 2026-09-04)
- Förderkatalog des Bundes: https://foerderportal.bund.de/foekat/jsp/SucheAction.do?actionMode=searchlist&suche.fkz=01ZZ2506A
- SchemaStore-Katalog (kein Schema für `.zenodo.json`): https://www.schemastore.org/api/json/catalog.json

**Alternativen**

- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits · https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- MDM-Portal: https://medical-data-models.org/ · https://medical-data-models.org/about · https://mdm.mi.uni-heidelberg.de/help · https://medical-data-models.org/15067 · https://www.re3data.org/api/v1/repository/r3d100013816
- NFDI4Health: https://www.zbmed.de/en/search-find/health-study-hub · https://health-study-hub.de/ · https://zenodo.org/records/6257742 (Publication Policy) · https://github.com/nfdi4health/ldh
- FAIRsharing: https://fairsharing.gitbook.io/fairsharing/record-sections-and-fields/general-information/registry-type
- Simplifier: https://simplifier.net/pricing
- ART-DECOR: https://art-decor.org/ · https://art-decor.org/pricing/
- MII: https://www.medizininformatik-initiative.de/en/medical-informatics-initiatives-core-data-set · https://www.medizininformatik-initiative.de/en/modules-mii-core-data-set
- CoMetaR: JMIR Med Inform 2021;9(11):e30308, https://doi.org/10.2196/30308 (Volltext über Europe PMC gelesen: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8669586/fullTextXML)
- OpARA: https://opara.zih.tu-dresden.de/docs/ · https://www.re3data.org/api/v1/repository/r3d100012966
- ISO: https://www.iso.org/standard/79498.html (ISO 13972; nur über Suchtreffer) · https://www.iso.org/standard/78915.html (ISO/IEC 11179-3; nur über Suchtreffer)
- Projektseiten und Schema-Adresse: `https://mihub.digital/schemas/data-element.schema.json` (HTTP 404, dort liegt noch nichts) · https://tu-dresden.de/bu/wirtschaft/winf/digital-health/projekte/mihub-medical-informatics-hub · https://tu-dresden.de/med/mf/imb/forschung/forschungsprojekte/mihub · https://mihubx.de/mihub/ · https://mihub.digital/

**Repo (Stand `fda8c99` plus Arbeitsstand)**

- `CITATION.cff` Zeilen 2, 15, 17–38, 39, 42–46, 47–56, 61–76
- `README.md` Zeilen 293, 297–300 (Abschnitt „Zitieren“), 304–306 (Abschnitt „Förderhinweis“)
- `.github/workflows/citation-validate.yml` Zeilen 9, 12 · `.github/workflows/validate.yml` Zeile 25 · `.github/workflows/release-please.yml` Zeile 34
- `release-please-config.json` Zeile 9 · `.gitattributes` Zeilen 1–5, 23–34
- `schemas/data-element.schema.json` (Zeile 3 `$id`; Zeile 369 Beschreibung von `iso13972_metadata.language`; beide Inhalte im Arbeitsstand geändert, siehe Abschnitt 3 und Abschnitt 2)
- `docs/go-public-checklist.md` Zeilen 60–61
- Tags: `git show v0.1.0-rc.1:CITATION.cff`, `git show v0.1.0-rc.2:CITATION.cff`, `git ls-tree -r <tag> --name-only` (Elemente je Ordner)

## Anhang A — Skizze für den CI-Abgleich (`check-zenodo-sync.py`)

Nur lesend. Aufruf im Workflow: `python .github/scripts/check-zenodo-sync.py CITATION.cff .zenodo.json`. Der Ablageort ist ein Vorschlag: Die Skripte des Repos heißen mit Bindestrich, und `.github/` kommt nicht ins Zenodo-Archiv; `scripts/` ginge auch. Getestet am 2026-11-28 gegen die aktuelle `CITATION.cff` mit sechs Fällen: gleich → Exit 0; anderer Typ, ein Schlagwort mehr, eine Person weniger, `grants` plus unbekanntes Feld, Sprachcode `de` → jeweils Exit 1. Die Gegenprüfung hat diese sechs Fälle wiederholt und fünf weitere ergänzt (Reihenfolge vertauscht, Sprache fehlt, Sprache als Liste → Exit 1; ORCID als URL, Lizenz in Großschreibung → Exit 0). Die Liste `EXPECTED` ist bewusst eng: Felder, die Zenodo zwar liest, die hier aber niemand braucht (z. B. `embargo_date`), meldet die Prüfung ebenfalls.

```python
#!/usr/bin/env python3
"""Prueft, dass .zenodo.json und CITATION.cff dieselben Kernangaben tragen.

Aufruf: python check-zenodo-sync.py CITATION.cff .zenodo.json
Exit 0 = gleich, 1 = Abweichung. Liest nur, schreibt nichts.
"""
import json
import re
import sys

import yaml

EXPECTED = {  # Felder, die dieses Repo in .zenodo.json nutzen darf. Zenodos Legacy-Schema liest
    # weitere (z. B. embargo_date, journal_*); wirklich unbekannte verwirft es stillschweigend.
    "upload_type", "publication_type", "image_type", "title", "description", "creators",
    "contributors", "license", "access_right", "language", "keywords", "notes",
    "related_identifiers", "references", "communities", "grants", "version",
    "publication_date", "subjects", "dates", "locations", "method",
}


def orcid(value):
    m = re.search(r"\d{4}-\d{4}-\d{4}-\d{3}[\dX]", value or "")
    return m.group(0) if m else ""


def main(cff_path, zen_path):
    cff = yaml.safe_load(open(cff_path, encoding="utf-8"))
    zen = json.load(open(zen_path, encoding="utf-8"))
    errors = []

    def same(label, a, b):
        if a != b:
            errors.append(f"{label}: CITATION.cff={a!r} | .zenodo.json={b!r}")

    same("Typ", cff.get("type"), zen.get("upload_type"))
    same("Titel", cff.get("title"), zen.get("title"))
    same("Lizenz", str(cff.get("license", "")).lower(), str(zen.get("license", "")).lower())
    same("Schlagwörter", sorted(cff.get("keywords") or []), sorted(zen.get("keywords") or []))
    cff_people = [(f"{a.get('family-names')}, {a.get('given-names')}", orcid(a.get("orcid")))
                  for a in cff.get("authors") or []]          # nur die Autor:innen des Katalogs,
    zen_people = [(c.get("name"), orcid(c.get("orcid")))      # nicht die unter `references`
                  for c in zen.get("creators") or []]
    same("Autor:innen (Reihenfolge, Name, ORCID)", cff_people, zen_people)
    if not re.fullmatch(r"[a-z]{3}", str(zen.get("language", ""))):
        errors.append("language: dreistelliger ISO-639-Code erwartet, z. B. 'deu'")
    unexpected = sorted(set(zen) - EXPECTED)
    if unexpected:
        errors.append(f"nicht vorgesehene Felder (Tippfehler? Unbekannte verwirft Zenodo): {unexpected}")
    if "grants" in zen:
        errors.append("grants: nur OpenAIRE-Förderungen zulässig; BMFTR-Kennzeichen gehört in notes")
    for e in errors:
        print(f"::error file=.zenodo.json::{e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
```

## Änderungen der Gegenprüfung

Geprüft am 2026-11-28 von einem zweiten KI-Sub-Agenten. Alle 31 gelisteten Aussagen und die übrigen Web- und Repo-Angaben wurden neu abgerufen bzw. nachgerechnet. 29 Aussagen sind bestätigt, eine ist widerlegt (Datum in release-please, siehe unten), eine in einem Teil nicht bestätigt (Betreiber des Health Study Hub). Bei zwei bestätigten Aussagen war der Text drumherum falsch oder zu sicher. Recherche und Gegenprüfung haben im Repo nichts geändert.

**Widerlegt und ersetzt**

- release-please kennt eine Datums-Annotation (`x-release-please-date`, seit 16.17.0). Die Aussage „`date-released` bleibt Handarbeit“ ist ersetzt durch einen Vorschlag mit Einschränkung (1.8, Abschnitt 4, Entscheidung 12).

**Korrigiert**

- Das Schwester-Repo nutzt `.zenodo.json` seit 2026-09-04, nicht seit 2026-11-16 (Kernaussagen, 1.6).
- Die Beschreibung und die Schlagwörter aus 1.7 passen nicht auf rc.1 und rc.2: Beide Fassungen enthalten 51 Elemente in drei Phasen, ohne hausärztliche Versorgung. Für die Korrektur der alten Datensätze gilt eine gekürzte Fassung (1.1, 1.5, Entscheidung 3).
- Der Titel des Custom Award folgt jetzt dem Förderkatalog des Bundes statt einer freien Formulierung (1.5).
- Software Heritage: Die Vermutung ist jetzt mit Hilfe und Quelltext belegt. Neu ist die Gegenbeobachtung, dass zwei Software-Datensätze des BPMN-Repos ebenfalls keine Kennung haben (1.3).
- Die Aussage zur Förderung über `grants` ist in den Kernaussagen als Ableitung gekennzeichnet; die Listen der zulässigen Förderer sind genauer benannt (1.4 Nr. 5).
- cffconvert 2.0.0 setzt `upload_type` nicht; das war als „nicht bestätigt“ geführt (1.9, Abschnitt 4).
- OpARA hat einen re3data-Eintrag; das war als „nicht bestätigt“ geführt (Abschnitt 2).
- Fehlermeldung bei gescheitertem Release: Der Weg über die Fehleranzeige in Zenodo ist belegt, der Empfänger der Benachrichtigung nicht (1.4 Nr. 2).
- Die Skizze in Anhang A: Dateiname und Ablageort an die Konventionen des Repos angepasst; die Feldliste heißt jetzt `EXPECTED`, weil Zenodo mehr Felder liest, als sie enthält; eine Sprachangabe, die kein Text ist, führt nicht mehr zu einem Programmabbruch.
- Die Schema-Adresse ist `mihub.digital` (Auftrag zu Paket 5); der Satz zur Pages-Seite ist daran angepasst. `mihub.digital` steht jetzt bei den Projektseiten.

**Ergänzt**

- Fehlende Werte in der Tabelle 1.1 (DataCite-Typ und Zitat für rc.1).
- Widerspruch zwischen Zenodo-Hilfe und Quelltext bei `type`/`version` in der CFF und bei `communities` in `.zenodo.json` (1.2, 1.7).
- Indiz, dass sich der Ressourcentyp nachträglich ändern lässt: Datensatz 21029417 des Schwester-Repos (1.5).
- Beobachtete Zitate für Technical note und Report (1.3); Hinweis, dass `model` und `standard` nach Quelltext vermutlich durchgereicht würden.
- Alternative zu festen `related_identifiers` und die Frage der Sprachreihenfolge im Beschreibungstext (Entscheidungen 13 und 14); dritte Option bei Entscheidung 2.
- MDM-Portal: Der Beispiel-Eintrag 15067 enthält ein einziges Item; das Portal richtet sich an die akademische Forschung.

**Als „nicht bestätigt“ gekennzeichnet**

- Betreiber des Health Study Hub; Bearbeitungsrechte in CoMetaR; Empfänger der Zenodo-Fehlerbenachrichtigung; Einstellung von zenodo.org für Software Heritage; Verhalten von `x-release-please-date` in diesem Repo.
- ISO 13972 und ISO/IEC 11179 bleiben nur über Suchtreffer belegt (iso.org: HTTP 403).

**Entfernt**

- Nichts. Kein Vorschlag erwies sich als unhaltbar; der Typ Dataset, die `.zenodo.json` mit CI-Abgleich und die drei empfohlenen Ergänzungen bleiben.

## Ergänzungen bei der Aufbereitung für das Repo (2026-11-28)

Bei der Aufbereitung wurde der Inhalt nicht erweitert. Web-Angaben wurden dabei nicht erneut abgerufen. Neu oder geändert sind nur diese Punkte:

- **Kurzfassung** neu gefasst: acht nummerierte Schritte, erster Schritt, offene Punkte, Entscheidungstabelle. Fünf Detailfragen (6–8, 11, 12) stehen dort in einer Zeile; alle 14 Entscheidungen stehen einzeln in Abschnitt 6. Die acht Kernaussagen der Recherche stehen in Abschnitt 0.
- **Aufwand.** Die Recherche nennt einen Aufwand nur für das Webformular (je etwa 10 Minuten), GitHub Pages, die Zenodo-Community, die Projektseiten und das MDM-Portal. „S“ für die Schritte 2 bis 5 ist eine Einschätzung aus der Aufbereitung.
- **Zustimmung je Datenelement.** „Nein“ folgt daraus, dass kein Schritt ein Element-YAML ändert. Eine Freigabe der Maintainer:in braucht trotzdem jeder Schritt (AGENTS.md Regel 1). Das spätere Nachtragen von `label_en` (Abschnitt 3) ändert Elemente und bräuchte die Zustimmung je Datenelement.
- **Abgleich mit dem Arbeitsstand** (nur gelesen, 2026-11-28):
  - 112 Element-YAMLs, alle mit `iso13972_metadata.language: [de]`; bei `fda8c99` 112-mal `[de, en]`; in den Tags `v0.1.0-rc.1` und `v0.1.0-rc.2` je 51 Elemente (18/18/15) mit `[de, en]`.
  - `scripts/validate.py` meldet 112 von 112 Elementen als gültig und weist `en` zurück, solange die englischen Felder fehlen. `docs/howto-add-element.md` nennt die Regel.
  - `schemas/data-element.schema.json` Zeile 3: `$id` auf `mihub.digital` (bei `fda8c99`: `mihub.de`).
  - `CITATION.cff`: neuer Kommentar zur Lizenz als Einzelwert. Sonst unverändert: `message` mit „as below“, openEHR im `abstract`, `url` gleich `repository-code`, 9 Schlagwörter, `references[0].type: software`, keine Datums-Annotation, drei Autor:innen ohne Affiliation.
  - Es gibt keine `.zenodo.json`. `.gitattributes` hat keine Zeile dafür. `citation-validate.yml` ist unverändert.
  - Nachgerechnet: Mappings 72/38/18/7/5/4, übrige 9, openEHR 0; Phase Palliativ 20 Elemente.
- **Audit-Log.** `docs/audit-log.md` enthält bei der Aufbereitung keinen Eintrag mit Datum 2026-11-28. Die Umstellung der Sprachangabe und der Schema-Adresse ist dort noch nachzutragen (AGENTS.md Regel 3).
- **Zeilenangaben.** Die Recherche nannte für die Förderangabe `README.md` Zeile 310. Bei `fda8c99` steht das Förderkennzeichen in Zeile 306; berichtigt in 1.7 und Abschnitt 7. Der Hinweis auf die verschobenen Zeilen in `CITATION.cff` (Abschnitt 0, 1.8) ist neu.
- **`NOTICE.md`.** Im Arbeitsstand gibt es die neue Datei `NOTICE.md` (nicht eingecheckt). Der `notes`-Entwurf in 1.7 verweist auf README und LICENSE. Ob er auch `NOTICE.md` nennen soll, gehört zum Abgleich mit Paket 7.
- **Kurztext für rc.1 und rc.2.** Der Satz in 1.5, dass kein ausformulierter Kurztext vorliegt, ist ein Hinweis aus der Aufbereitung.
- **Form.** Ich-Form der Recherche in unpersönliche Form gebracht; „Prüfbericht“ heißt hier „Nutzbarkeitsprüfung vom 2026-11-27“; die internen Nummern der Prüfliste der Gegenprüfung sind weggelassen; abgekürzte und nicht erreichbare Adressen stehen in Code-Schrift.
