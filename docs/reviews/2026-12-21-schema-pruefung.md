# Kritische Prüfung des Datenschemas (2026-12-21)

> Prüfung von `schemas/data-element.schema.json` gegen die 112 Elemente unter `elements/`.
> Frage: Welche Felder braucht der Katalog wirklich, und welche Defizite des Schemas zeigen die
> Einträge? Read-only; **keine Änderung** an Schema oder Elementen. Jede Umsetzung braucht die
> Zustimmung der Maintainer:in (AGENTS.md, Regel 1). Zahlen: Auswertung der YAML-Dateien am
> 2026-12-21. **Umsetzung:** Schema 2.0, siehe Abschnitt 5.

## 1 Überblick

| Kennzahl | Wert |
| --- | --- |
| Felder im Schema (inkl. Unterfelder) | 91 |
| Pflichtfelder auf oberster Ebene | 9 (`id`, `name`, `label_de`, `definition_de`, `phase`, `datatype`, `cardinality`, `iso13972_metadata`, `provenance`) |
| Bedingte Regeln (`if`/`then`) | 1 (`quote` nur bei der eigenen Erhebung) |
| Felder ohne Inhalt in allen 112 Elementen | `label_en`, `provenance.reviewers`, `provenance.git_commit` (leer), `next_revision_date`, `expiration_date`, `publication_date` |
| Felder mit nur einem Wert in allen 112 Elementen | `publisher`, `endorsing_authority` (beide „MiHUB Konsortium AP8“), `license` (CC-BY-4.0), `publication_status` (AuthorDraft), `language` ([de]) |

## 2 Befunde

Einstufung: **hoch** = Daten lassen sich nicht zuverlässig maschinell auswerten oder sind
missverständlich; **mittel** = Freitext, wo eine Liste oder ein Code nötig wäre; **gering** =
Ballast oder Unschärfe.

### 2.1 `value_set.codings` vermischt Konzeptcode und Werte (hoch)

`value_set.codings` enthält zwei verschiedene Dinge, ohne sie zu unterscheiden:

- den **Code des Elements selbst** (später `Observation.code`), etwa bei `followUpVisitDate`
  (dateTime): 185389009 „Follow-up visit“, 390906007, Z08, KDL SD150101;
- die **erlaubten Werte** (Antwortliste), etwa bei `smokingStatus`: 266919005 „Never smoked
  tobacco“, 8517006 „Ex-smoker“ usw.

55 Elemente mit nicht codiertem Datentyp (dateTime 15, Reference 10, integer 8, boolean 8,
decimal 5, text 4, string 2, Quantity, date, Period je 1) führen Codings; das sind fast immer
Konzeptcodes. Trotzdem tragen sie `binding_strength`, obwohl sich eine Bindungsstärke nur auf
Werte bezieht. Beispiel: `ecogPerformanceStatus` ist `integer` mit `binding_strength: required`
an LOINC 89262-0 „ECOG Performance Status [Interpretation]“, also an einen Konzeptcode. In
Mischfällen (Konzeptcode und Werte in einer Liste) ist die Rolle eines Codes nur aus `notes`
erkennbar.

**Vorschlag:** zwei Felder, `concept_codings` (Code des Elements, 0..*) und
`value_set.codings` (erlaubte Werte); oder je Coding ein Feld `role: concept | value`.
`binding_strength` nur, wenn Werte vorhanden sind (Regel `if`/`then`). Migration per Skript nach
Datentyp, Mischfälle von Hand (geschätzt 10–15 Elemente).

### 2.2 `frequency_pattern` ist Freitext mit mehreren Angaben (hoch)

42 verschiedene Werte bei 112 Elementen. Neben Codes wie `per-encounter` (28) oder `ad-hoc` (21)
stehen:

- Codes mit Kommentar in Klammern: `once (Update bei Zweittumor)`, `weekly (Beispiel der S3-LL
  Palliativmedizin 3.0, …)`;
- mehrere Muster in einem Text: `per-encounter / Q1M`, `per-event; Abfrage bei jedem Kontakt`;
- Zeitpläne je Quelle in einer Zeichenkette: `S3: Q3M-Y1-Y2;Q6M-Y3-Y5 · Onkopedia NSCLC:
  M3;M6;M12;… · …`;
- reiner Freitext: `Re-Evaluation der Feststellung spätestens nach 72 h im multiprofessionellen
  Team`.

Das Schema nennt im Beispiel selbst eine Liste (`Q3M-Y1-Y2; Q6M-Y3-Y5`), definiert aber weder
Codes noch Syntax.

**Vorschlag:**

```yaml
care_process:
  frequency:
    pattern: per-encounter          # Enum: once, once-per-…, per-encounter, per-event,
                                    # per-cycle, per-line, per-imaging-event, ad-hoc, scheduled, ongoing
    schedules:                      # nur bei pattern: scheduled
      - source: S3-LL Lungenkarzinom
        intervals:
          - every: P3M              # ISO-8601-Dauer
            from: P0M
            to: P2Y
          - every: P6M
            from: P2Y
            to: P5Y
    notes: Aktualisierung bei Änderung des Nachsorgeplans
```

Der Code-Teil lässt sich aus dem Bestand weitgehend automatisch ableiten; die Zeitpläne (12
Elemente mit Intervallangaben, vor allem Nachsorge und Surveillance) brauchen eine Übertragung von Hand.

### 2.3 `responsible_role` ist eine Liste in einer Zeichenkette (mittel)

58 verschiedene Werte; 70 von 112 enthalten mehrere Rollen, getrennt mit „/“, „+“ oder Komma
(`Onkolog:in / Pneumolog:in / Hausärzt:in`), dazu Erläuterungen in Klammern. Dieselben Rollen
stehen ein zweites Mal in `data_flows[].actor_role` (14 Werte), ebenfalls als Freitext.

**Vorschlag:** `responsible_roles` als Liste mit Codes aus einer festen Rollenliste (z. B.
`oncologist`, `pulmonologist`, `gp`, `mfa`, `palliative-team`, `radiologist`, `tumor-board`,
`social-service`, `nursing`, `patient`), optional `primary: true`; dieselbe Liste für
`data_flows[].actor_role`. Anzeige deutsch über ein Glossar.

### 2.4 Kein Verweis auf den BPMN-Pfad (mittel)

Laut README definieren die BPMN-Modelle aus AP3, *wann und von wem* ein Schritt erfolgt, die
Datenelemente, *was* dabei dokumentiert wird. Das Schema hat aber kein Feld für die Verbindung;
`care_process.trigger` beschreibt den Zeitpunkt nur als Freitext (105 verschiedene Werte, 61 mit
mehreren Bedingungen). In den Screening-Entwürfen stehen Prozessanker wie „G12 Abklärung“ deshalb
in `issues`.

**Vorschlag:** `care_process.pathway_refs: [{model, element_id, label}]` mit den IDs der
BPMN-Aufgaben oder -Ereignisse; `trigger` bleibt als Erläuterung.

### 2.5 `provenance.history` sammelt viele Änderungen in einem Eintrag (mittel)

Je Element 1 oder 2 Einträge, aber 110 von 163 Einträgen enthalten im Feld `change` drei oder mehr
Datumsangaben; Länge bis 1 801 Zeichen (Median 653). Grund: Änderungen ohne Versionssprung werden
an den Text des letzten Eintrags angehängt. So ist nicht maschinell erkennbar, was wann geändert
wurde.

**Vorschlag:** je Version eine Liste `changes: [{date, change, reference}]`, oder ein Eintrag je
Änderung mit demselben `version`-Wert. Migration: Aufteilen an den Datumsangaben per Skript, dann
Sichtprüfung.

### 2.6 `issues` ohne Struktur (mittel)

160 offene Punkte in 91 Elementen, Median 605 Zeichen, bis 2 143 Zeichen. Es gibt weder Status
noch Art noch Datum; erledigte und offene Punkte lassen sich nicht unterscheiden, und ein Bezug zu
GitHub-Issues fehlt. Einzelne Einträge beginnen mit einem selbst gewählten Stichwort
(„Trendcodes:“, „ACP-Status:“).

**Vorschlag:** Objekte `{id, type, status, raised, resolved, text, ref}` mit
`type: clinical | terminology | mapping | scope | legal` und `status: open | decided | wontfix`;
`ref` für ein GitHub-Issue oder einen Abschnitt im Audit-Log. Migration: Bestand als
`status: open`, `type` von Hand.

### 2.7 Quellenangaben: `andere`, Bewertungsskalen, Platzhalter (mittel)

- `source` ist eine Liste fester Quellen; 32 Angaben stehen unter `andere`, die eigentliche Quelle
  steht dann in `version` (z. B. „Klein A-A et al. 2026, …“ 15-mal, S3-LL Supportive Therapie 9,
  DKG-Erhebungsbogen 4, STIKO, EORTC-Handbuch). Auswertungen nach Quelle sind so unvollständig.
- `evidence_level` ist Freitext mit mehreren Skalen (Oxford 1–5, SIGN 1+/1-, GRADE ⊕⊕⊕⊕,
  AGIHO) und Zusätzen in Klammern.
- `recommendation_grade` ist 214-mal `n/a` und `evidence_level` 307-mal `n/a`, weil die Felder
  zwar nicht Pflicht sind, aber als Platzhalter gefüllt werden.

**Vorschlag:** ein zentrales Quellenverzeichnis (`schemas/sources.yaml` mit ID, Titel, Version,
URL), in den Elementen nur noch `source_id`; `evidence_level` als `{scale, value}`; `n/a`
abschaffen (Feld weglassen).

### 2.8 Felder ohne Nutzen oder mit festem Wert (gering)

| Feld | Befund | Vorschlag |
| --- | --- | --- |
| `label_en` | in 0 Elementen | streichen oder bewusst füllen (Zenodo, internationale Nutzung) |
| `provenance.reviewers` | in allen Elementen leer | erst mit der klinischen Review füllen; sonst streichen |
| `provenance.git_commit` | in allen Elementen leer | streichen, Git liefert das |
| `next_revision_date`, `expiration_date`, `publication_date` | nie gesetzt | behalten (ISO 13972), aber erst bei Veröffentlichung füllen |
| `publisher`, `endorsing_authority` | überall „MiHUB Konsortium AP8“ | auf Katalogebene festlegen, im Element nur bei Abweichung |
| `license` | überall CC-BY-4.0 | **missverständlich:** Codes und Anzeigetexte im Element stehen nicht unter CC BY (`NOTICE.md`); streichen oder „CC-BY-4.0 (eigene Inhalte, ohne Drittinhalte)“ |
| `language` | überall [de] | auf Katalogebene |
| `authors` | entspricht `provenance.created_by` | eines von beiden |
| `keywords` | 2 bis 3 je Element, meist „Lungenkarzinom“ und die Phase | wiederholen `tumor_entity` und `phase`; streichen oder fachlich füllen |

### 2.9 Datentyp und Kardinalität (gering)

- Doppelte Typen: `code` (10) neben `CodeableConcept` (41), `text` (4) neben `string` (2) ohne
  festgelegten Unterschied.
- `Reference` (10) ohne Angabe des Zieltyps; das Ziel steht nur in `notes` oder im Mapping.
- 81 von 112 Elementen haben `0..*`, darunter 5 `boolean`. Das Schema sagt nicht, worauf sich die
  Kardinalität bezieht (je Patient:in, je Kontakt, je Episode).
- `unit` ist eine einzelne Zeichenkette; bei 3 numerischen Elementen fehlt sie (ECOG zweimal,
  Therapielinie), ohne Kennzeichnung als einheitenlos.

**Vorschlag:** Typenliste auf FHIR-Typen ausrichten (`code` nur für feste lokale Codes),
`reference_target` ergänzen, Bezugsrahmen der Kardinalität in der Schemabeschreibung festlegen
(oder `cardinality_context`), `unit` als Liste mit `"1"` für einheitenlose Werte.

### 2.10 `tumor_entity` doppelt codiert (gering)

72 Elemente tragen `[NSCLC, SCLC]`, 38 `[lung_cancer_any]`; fachlich dasselbe. **Vorschlag:**
`lung_cancer_any` streichen oder als einzige Form für „beide“ festlegen.

### 2.11 Wenig Regeln im Schema (gering)

Außer der Zitat-Regel prüft das Schema keine Abhängigkeiten. Mögliche Regeln:
`binding_strength` nur mit Werten (2.1); bei `standard_binding_status: no-standard-found` mindestens
ein Coding `local-no-standard-binding`; `quote` nie bei fremden Quellen (besteht);
`evidence_level` nur mit `scale`.

### 2.12 `provenance.verification` sehr umfangreich (gering)

830 Einträge (6 bis 10 je Element) mit nur 11 verschiedenen Methoden; viele wiederholen
katalogweite Prüfläufe. **Vorschlag:** katalogweite Läufe zentral (Audit-Log, Bericht), im
Element nur elementspezifische Prüfungen.

## 3 Was das Schema wirklich braucht

Gemessen an Zweck und Nutzung genügt ein Kern aus:

- **Identität:** `id`, `uuid`, `name`, `label_de` (`label_en` optional);
- **Inhalt:** `definition_de`, `phase`, `tumor_entity`, `category`, `datatype`, `cardinality`,
  `unit`, Konzeptcode und Werte (2.1), `instruction_de`, `constraints_de`;
- **Abbildung:** `standard_mappings`;
- **Prozess:** Frequenz (2.2), Rollen (2.3), BPMN-Verweis (2.4), `data_flows`;
- **Beleg:** Quellenangaben mit Quellenverzeichnis (2.7);
- **Lebenszyklus:** `version_number`, `publication_status`, `creation_date`, Versionshistorie (2.5),
  strukturierte offene Punkte (2.6), `related_elements`.

Feste Angaben (Herausgeber, Lizenz, Sprache) gehören auf die Katalogebene, Prüfprotokolle in das
Audit-Log.

## 4 Empfohlene Reihenfolge

| Nr. | Maßnahme | Befund | Wirkung | Aufwand | Brechend |
| --- | --- | --- | --- | --- | --- |
| 1 | Konzeptcode und Werte trennen | 2.1 | hoch | mittel (Skript + 10–15 von Hand) | ja (Schema 2.0) |
| 2 | Frequenz strukturieren | 2.2 | hoch | mittel | ja |
| 3 | Rollen als Liste mit Codes | 2.3 | mittel | gering (Skript) | ja |
| 4 | Versionshistorie je Änderung | 2.5 | mittel | gering (Skript) | nein, wenn als neues Feld |
| 5 | `issues` strukturieren | 2.6 | mittel | mittel | ja |
| 6 | Quellenverzeichnis, Bewertungsskala | 2.7 | mittel | mittel | ja |
| 7 | BPMN-Verweis | 2.4 | mittel | Abstimmung mit AP3 | nein (neues Feld) |
| 8 | Ballast entfernen, `license` klarstellen | 2.8 | gering | gering | teilweise |
| 9 | Typen, Kardinalität, `unit` | 2.9 | gering | gering | teilweise |
| 10 | `tumor_entity` vereinheitlichen | 2.10 | gering | gering (Skript) | nein |

Brechende Änderungen betreffen auch `scripts/build-catalog.py`, `scripts/build-fhir-logical-models.py`,
`scripts/validate.py`, die Excel-Vorlage und das Issue-Formular. Sinnvoll ist ein gebündelter
Schemasprung (Version 2.0) mit Migrationsskript nach dem Release `v0.2.0-rc.1`, damit das Release
auf dem geprüften Stand bleibt.

## 5 Umsetzung (Nachtrag 2026-12-21)

Die Maintainer:in hat alle Befunde zur Umsetzung freigegeben, abweichend von Abschnitt 4 vor dem Release
`v0.2.0-rc.1` (Chat, 2026-12-21). Entscheidungen: `tumor_entity` nur `[NSCLC, SCLC]`; `publisher`,
`endorsing_authority`, `license` und `language` bleiben im Element, nur die Beschreibung von `license` wird
präzisiert. Umsetzung in Schema 2.0, Details und Zahlen in
[`docs/schema-2.0-migration.md`](../schema-2.0-migration.md), Audit-Trail in `docs/audit-log.md` §32.

| Befund | Stand |
| --- | --- |
| 2.1 Konzeptcode und Werte | umgesetzt: `role` je Coding, `concept_binding_strength` |
| 2.2 Frequenz | umgesetzt: `frequency.patterns` und `schedules` (ISO-8601-Dauern) |
| 2.3 Rollen | umgesetzt: `responsible_roles[]`, `actor_roles[]`, `registry/roles.yaml` |
| 2.4 BPMN-Verweis | Feld `pathway_refs[]` angelegt; Befüllung erst nach Abstimmung mit AP3 |
| 2.5 Versionshistorie | umgesetzt: `history[].changes[]` |
| 2.6 `issues` | umgesetzt: Objekte mit id, Typ, Status; Typ maschinell vorbelegt |
| 2.7 Quellen | umgesetzt: `registry/sources.yaml`, `evidence_level` mit Skala, ohne `n/a` |
| 2.8 Ballast | `created_by`, `git_commit` entfernt; feste Felder bleiben (Entscheidung oben) |
| 2.9 Typen, Kardinalität, Einheit | umgesetzt: ohne `text`, `units[]`, `reference_targets`, `cardinality_context` |
| 2.10 `tumor_entity` | umgesetzt |
| 2.11 Regeln | umgesetzt: bedingte Regeln für Bindung, Zeitplan, Status, Referenzziel, Zitat |
| 2.12 `verification` | umgesetzt: Verweis auf `registry/verification-runs.yaml` |
