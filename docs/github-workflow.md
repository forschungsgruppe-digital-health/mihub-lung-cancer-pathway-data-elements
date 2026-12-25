# GitHub-Workflow für die Pflege der MiHUB-Datenelemente

## 1 Repository-Setup

- **Branches:** `main` (Default + **Release**-Branch; Branch-Protection vorgesehen: mind. 1 Review, CI grün,
  lineare History; Stand 2026-12-20 noch nicht aktiviert, siehe Issue #26) und `dev` (**Integrations-/Review**-Branch). Beiträge per Pull Request gegen
  **`dev`**; Freigabe in eine Release erfolgt via PR `dev` → `main`. Nicht direkt auf `main` pushen.
- **CODEOWNERS** je Phase (klinisch-fachliche Reviewer:innen), siehe [`.github/CODEOWNERS`](../.github/CODEOWNERS).
  Die Teams `@mihub-ap8/*` sind Platzhalter und auf GitHub noch nicht angelegt (Issue #26).
- **Issue-Formulare** (`.github/ISSUE_TEMPLATE/`): „Neues Datenelement vorschlagen“, „Änderung / Rückmeldung zu bestehendem Element“, „Frage“ und „Risiko (Lizenz, Datenschutz, Recht)“; Pflichtfelder u. a. Phase, Bezeichnung und Quellen-Bezug bzw. betroffenes Element und gewünschte Änderung. Risiko-Issues (Label `risiko`) halten offene Lizenz- und Rechtsfragen mit Einstufung, Maßnahmen und Entwurf einer Anfrage fest; personenbezogene Daten und Lizenznummern gehören nicht hinein.
- **PR-Template**: Checkliste (Schema valid, CSV neu generiert, LL-Referenz angegeben, Klinik-Reviewer markiert).

## 2 Branching-/Commit-Konvention

- Feature-Branches: `feat/<phase>/<elementName>`, z. B. `feat/palliative/dyspneaIntensity`; **PR gegen `dev`**.
- Conventional Commits: `feat(palliative): add dyspneaIntensity (NRS, S3-PalliativLL Empf. 9.1)`.
- Pro PR ein **kohärentes thematisches Set** (z. B. „alle Bildgebungselemente Nachsorge“) — atomare Element-PRs sind besser, aber gruppierte PRs für initiale Bulk-Erfassung akzeptabel.
- **Drei Beitrags-Wege** (Issue · Excel · YAML) — siehe [`../CONTRIBUTING.md`](../CONTRIBUTING.md); neue Kandidaten vor Aufnahme auf Dubletten prüfen (`scripts/check-duplicates.py`).

## 3 CI-Pipeline (GitHub Actions)

Aktive Workflows (`.github/workflows/`):

1. **`validate.yml`** — Schema-Validierung (`python scripts/validate.py`) **und** Catalog-Drift-Check
   (`build-catalog.py --check`; bricht ab, wenn `catalog/` oder `docs/phases-overview.md` nicht aktuell committed sind).
2. **`skill-lint.yml`** — prüft die Agent Skills + Sub-Agenten + Symlinks + Copilot-Brücke
   (`python3 .github/scripts/validate-agent-skills.py`).
3. **`duplicate-check.yml`** — pflegt bei „data-element"-Issues genau einen Kommentar mit möglichen
   Dubletten (`scripts/check-duplicates.py --from-issue-file`); nach einer Bearbeitung des Issues wird
   er neu berechnet und ersetzt. Verglichen wird mit dem Stand auf `main`.
4. **`citation-validate.yml`** — validiert `CITATION.cff` gegen das CFF-Schema (blockierend; ein
   ungültiges CFF bricht den Zenodo-Publish still ab) und vergleicht `.zenodo.json` mit `CITATION.cff`
   (`python scripts/check-zenodo-metadata.py`).
5. **`link-check.yml`** — lychee-Prüfung der Markdown-Links (intern + Attributions-/Förder-URLs;
   non-blocking, wöchentlich + bei PRs).
6. **`release-please.yml`** — erzeugt auf `main` aus Conventional Commits den Release-PR, Tag und
   `CHANGELOG.md` (Ablauf: §4).
7. **Optional/geplant**: Markdown-Lint für `docs/*.md`; Pages-Deploy (mkdocs/Material) als Browse-Oberfläche.

> Runner: alle Workflows nutzen `ubuntu-latest` (GitHub-hosted). Self-hosted Runner sind für das
> öffentliche Repo nicht vorgesehen, weil Pull Requests aus Forks darauf beliebigen Code ausführen
> könnten.

## 4 Releases

- SemVer-Tags je Reife-Iteration: `v0.x.y` (Author/Committee Draft), `v1.0.0` (erste freigegebene Fassung), Folgeversionen für additive Phasen-Erweiterungen.
- **Automatik**: `release-please` (siehe §3 Nr. 6); fachliche Release-Notes je Version unter [`releases/`](releases/).
- **Ablauf** (Dateien: `release-please-config.json`, `.release-please-manifest.json`, `version.txt`):
  1. PR `dev` → `main`. Eine bestimmte Version (z. B. ein Release Candidate) setzt der Footer `Release-As: x.y.z` in der
     Merge-Commit-Nachricht. `release-as` nicht in der Config festschreiben, sonst entsteht dasselbe Tag immer wieder.
  2. release-please öffnet den Release-PR gegen `main` und setzt `version.txt`, `CHANGELOG.md` und `version` in
     `CITATION.cff`. `date-released` in diesem PR von Hand nachtragen. Die CI läuft für diesen PR nicht von selbst.
  3. Nach dem Merge entstehen Tag und GitHub-Prerelease. Den Textblock aus den Release-Notes (Drittinhalte) über den
     Changelog der Release-Seite setzen.
  4. Zenodo archiviert das Tag und liest dafür `.zenodo.json`; ausgenommen ist, was `.gitattributes` mit
     `export-ignore` kennzeichnet. Weitere Lizenzangaben trägt nur die Maintainer:in in der Weboberfläche nach.
  5. Versions-DOI in `README.md` und `CITATION.cff` eintragen, danach `main` nach `dev` zurückführen.
- `iso13972_metadata.publication_status` der einzelnen Elemente synchronisiert mit Release-Stage:
  - `AuthorDraft` (offene Bearbeitung)
  - `CommitteeDraft` (Konsultation)
  - `ApprovedForTesting` (Pilotierung)
  - `ApprovedForProductionUse` (Produktivnutzung)

## 5 Pflege-Lebenszyklus pro Element

```
AuthorDraft  ──►  CommitteeDraft  ──►  ApprovedForTesting  ──►  ApprovedForProductionUse
                                                              │
                                                              ▼
                                                         Superseded ◄── neue Version
                                                         Withdrawn / Rejected
```

Statuswechsel **immer** als Diff im YAML (`publication_status`, `next_revision_date`, `supersededBy`/`supersedes` über `related_elements`).

## 6 Mehrsprachigkeit & Lokalisation

- Inhalte in Deutsch (`label_de`, `definition_de`, `instruction_de`).
- Englisch optional (`label_en`).
- Sprache(n) explizit in `iso13972_metadata.language` (ISO 639).

## 7 Externe Anbindung

- **FHIR Implementation Guide-Generierung**: Aus den YAMLs werden in einer nachgelagerten Iteration StructureDefinitions / ValueSets erzeugt (`fhir-mii-kds`, `mcode`, `kbv-mio`).
- **oBDS-Mapping**: Strukturierte Tumorhistorie wird in den oBDS-Pflichtmeldungspfad gekoppelt (`obds`).
- **gematik ePA / KBV MIO**: Übergaben Onko ↔ Hausarzt nutzen die `kbv-mio`- bzw. `gematik-epa-fhir`-Mappings.
- **Versorgungsforschung**: SNOMED-CT-Implicit-ValueSets, OMOP-CDM-Brücke (mCODE↔OMOP) und FDPG-Anbindung folgen schrittweise.
