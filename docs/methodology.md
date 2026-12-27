# MiHUB Patientenpfad — Methodik & Gap-Analyse

> Begleitdokument zur strukturierten Erhebung von Datenelementen entlang des onkologischen Patientenpfads (Lungenkarzinom).
> Stand 2026-12-25 · alle Elemente `AuthorDraft` (Katalog 0.3.0-rc.1) · Sprache Deutsch (Inhalte) / Englisch (Feldnamen).

## 1 Zweck

Das Repository erhebt die Datenelemente, die im Verlauf des onkologischen Patientenpfads (Lungenkarzinom: NSCLC, SCLC) intersektoral dokumentiert und ausgetauscht werden müssen — über *alle* Versorgungsphasen hinweg (Prävention, Diagnostik, Staging, Therapie, Nachsorge, Surveillance, Palliativversorgung, Rehabilitation, Übergänge). Die Erhebung folgt einer expliziten Systematik der Medizininformatik, ist nachvollziehbar versionierbar und legt den Grundstein für das nachgelagerte vollständige Profile-Authoring (FHIR-IG, oBDS-Mapping, ePA-MIO etc.).

Befüllt sind die Versorgungsphasen **Onkologische Nachsorge, Verlaufsbeobachtung/Surveillance, Palliativversorgung** (initial, 2026-05) und **Hausärztliche Versorgung / sektorenübergreifende Basisdaten** (`primarycare`, seit 2026-10 aus der Erhebung Allgemeinmedizin/LoTeCaS-GP). Seit 2026-12-25 kommen **Krebsfrüherkennung / LDCT-Screening** (`screening`; Quellen-Dossier: [`docs/screening/`](screening/)) und **Konventioneller Einstieg** (`initialentry`: Verdacht über Symptome, Notfall oder Zufallsbefund bis zur Überweisung) hinzu. Die Früherkennung gilt nur für symptomfreie Personen; Elemente, die in beiden Wegen gebraucht werden (Rundherd, Packungsjahre, Kontrollintervall, weiteres Vorgehen), stehen einmal unter `screening`. Seit 2026-12-27 sind auch **Diagnostik und Staging** (`diagnostics`) und **Therapieplanung und Therapie** (`treatment`) befüllt. Ihre Elemente sind entlang der BPMN-Modelle aus den Primärquellen gezogen (`audit-log.md` §41); Angaben zum Tod stehen in `palliative`, weil nur dieses Modell einen Schritt dafür hat. Weitere Phasen werden additiv ergänzt; das Schema bleibt dabei stabil.

## 2 Methodik der Datenerhebung

Die Erhebung folgt einem **vierstufigen, iterativen Vorgehen je Versorgungsphase**:

1. **Standards-/Referenzarchitektur-Sichtung.** Sichten der einschlägigen Normen und Referenzarchitekturen mit dem Ziel, die Struktur (Header/Metadaten) für jedes Datenelement von etablierten internationalen Mustern abzuleiten — *nicht* eine eigene Vorlage zu erfinden.
2. **Leitlinien-Auswertung.** Pro Phase werden die einschlägigen nationalen Leitlinien (S3-Leitlinien des Leitlinienprogramms Onkologie, AWMF-Leitlinien, Onkopedia-Leitlinien der DGHO) sowie ergänzend internationale Leitlinien (ESMO, ASCO, NCCN, OCP) und versorgungsforscherische Primärquellen ausgewertet.
3. **Konsolidierung.** Ableitung der Datenelemente in YAML pro Element (Single Source of Truth), Aggregation als CSV-Data-Dictionary, lesbare Phasenübersicht in Markdown — alles aus dem YAML autogeneriert.
4. **Terminologie-Verifikation.** Alle `value_set.codings[]` werden an zwei Terminologieservern geprüft, dem MII TermServ und seit 2026-12-20 zusätzlich tx.fhir.de (Querprüfung mit `scripts/verify-terminology.py`: `$lookup` je Coding; neue und Ersatzcodes per `$expand` recherchiert, zusätzlich an tx.fhir.org), Anzeigetexte auf die Server-Displays synchronisiert, nicht auffindbare Codes ersetzt oder als `pending-mapping` begründet. ICF führt der MII TermServ (BfArM-ICF 2005, unter `http://hl7.org/fhir/sid/icf`, ohne Anzeigetexte), nicht aber tx.fhir.de, ergänzend tx.fhir.org (ICF 2017a, englisch); MedDRA führt keiner der Server (als nicht verifizierbar vermerkt); ICD-O-3 führt vollständig nur der MII TermServ, die KDL 2026 nur tx.fhir.de (MII TermServ: KDL 2025).

Validierung gegen JSON-Schema; Konsistenzprüfung CSV ↔ YAML automatisiert (CI).

Ergänzend zum vierstufigen Vorgehen wird pro Datenelement eine **Re-Verifikation gegen die Primärquelle** durchgeführt (Belegtext mit Kapitel/Empfehlungs-Nr./Tabellenverweis).

## 3 Vorlagenstruktur — Herleitung aus Standards

### 3.1 ISO 13972:2022 — Clinical Information Models

Die Norm beschreibt **klinische Informationsmodelle (CIM)** als Bausteine semantisch interoperabler Versorgung. Sie liefert in §6.6 die Pflichtangaben pro Datenelement und in Tabelle 2 (§7) den vollständigen Metadaten-Kanon. Die Repository-Vorlage übernimmt diese Strukturen 1:1.

| ISO 13972 §/Element | Schema-Feld |
| --- | --- |
| §6.6.3 Data Element Name & Identifier | `name`, `id`, `uuid` |
| §6.6.4 Data Element descriptions | `definition_de`, `instruction_de` |
| §6.6.5 Semantic coding | `value_set.codings[]` mit `role` (concept, value, encounter-type, document-class, reason) |
| §6.6.6 Datatype | `datatype` (mappt auf ISO 21090 / FHIR-Typen) |
| §6.6.7 Value & §6.6.8 Value set expression | `value_set.uri`, `value_set.binding_strength` (Wertebereich), `value_set.concept_binding_strength` (Code des Elements), `units[]` |
| §6.6.9 Relationships | `related_elements[]` |
| §6.9 Constraints | `constraints_de` |
| §6.10 Instructions for use | `instruction_de` |
| §6.11 Care process / dependence | `care_process.trigger`, `frequency` (Muster und Zeitpläne in ISO-8601-Dauern), `responsible_roles[]` (ids aus `registry/roles.yaml`), `pathway_refs[]` |
| §6.12 Issues | `issues[]` (id, type, status, text, ref) |
| §6.14 References & §6.5 Evidence base | `evidence.guideline_references[]` (source = id aus `registry/sources.yaml`, `evidence_level` mit Skala) |
| Tab. 2 #1 Name | `label_de`, `label_en` |
| Tab. 2 #2 Type | `iso13972_metadata.type` |
| Tab. 2 #4 Keywords | `iso13972_metadata.keywords[]` |
| Tab. 2 #5 Authors | `iso13972_metadata.authors[]` |
| Tab. 2 #6/7 Endorsing authority | `iso13972_metadata.endorsing_authority` |
| Tab. 2 #8 Version number | `iso13972_metadata.version_number` (SemVer) |
| Tab. 2 #9–14 Datumsfelder | `creation_date`, `publication_date`, `expiration_date`, `next_revision_date` |
| Tab. 2 #15–17 Status | `iso13972_metadata.publication_status` |
| Tab. 2 #18 Publisher | `iso13972_metadata.publisher` |
| Tab. 2 #19 Language | `iso13972_metadata.language[]` (ISO 639) |

### 3.2 ISO 13606-2:2019 — Archetype interchange

Die Norm liefert die Anforderungen an Archetypen — insbesondere Versionsmanagement, Publikationsstatus und Audit-Trail. Das Schema übernimmt:

- **Publikationsstatus-Lebenszyklus** (§6.2.6.1: *Test → In development → Release candidate → Definitive → Deprecated → Rejected*) als `iso13972_metadata.publication_status`.
- **Identifikation** (§6.2.1.1: globally unique identifier) als `uuid`.
- **Provenance** (§6.2.6.3–.6: Person + Behörde + Review-Datum) als `iso13972_metadata.authors[]` + `provenance.reviewers[]`, `provenance.history[]` (je Version die Änderungen) und `provenance.verification[]` (Prüfläufe aus `registry/verification-runs.yaml`).
- **Beziehungen** als `related_elements[]` mit den Relationen `isPartOf`, `hasPart`, `specializes`, `generalizes`, `dependsOn`, `supersedes`, `supersededBy` (Regeln unten; Bedeutung von `dependsOn` offen, Issue #21).

**Regel für Beziehungen** (seit 2026-12-20, Tiefenprüfung, `docs/audit-log.md` §21; löst die Festlegung in `audit-log.md` §4 ab, nach der Ergebnis-Elemente mit `specializes` an das prozedurale Element angebunden wurden):

- **Teil-Ganzes** (`hasPart` / `isPartOf`) und **Ober-/Unterbegriff** (`generalizes` / `specializes`) werden **immer in beiden Elementen** gepflegt: Steht in A `hasPart` B, steht in B `isPartOf` A; steht in A `specializes` B, steht in B `generalizes` A. `scripts/validate.py` meldet eine fehlende Gegenrichtung als Fehler; offen dokumentierte Ausnahmen (derzeit `currentTumorStatus` → `recurrenceOrSecondPrimary`, bis zur Entscheidung zu Issue #31, und `tumorBoardDecision` → `curativeRecurrencePotential`, dort steht `dependsOn`) stehen in `RECIPROCITY_PENDING` und erscheinen nur als Hinweis.
- **Ergebnis `isPartOf` Untersuchung:** Ein Befund oder Messwert ist kein Unterbegriff der Untersuchung, aus der er stammt, sondern ihr Teil. Ergebnis-Elemente (z. B. `ctThoraxFinding`, `fev1PercentPredicted`, `molecularResistanceFinding`) tragen `isPartOf` auf die Untersuchung, die Untersuchung trägt `hasPart` auf das Ergebnis. `specializes` / `generalizes` bleibt echten Ober-/Unterbegriffen vorbehalten (z. B. ein Instrument-Score als Unterbegriff des allgemeinen Scores).
- Andere Relationen (`dependsOn`, `supersedes`, `supersededBy`) werden nur in der Richtung angegeben, in der sie gelten. `scripts/validate.py` meldet Zyklen über `dependsOn` nur als Hinweis, bis die Bedeutung von `dependsOn` entschieden ist (Issue #21).

### 3.3 ISO 13940 — ContSys (Continuity of Care)

ISO 13940 definiert klinische Geschäftsprozesse. ISO 13972 §7.2 Tab. 2 bezieht sich explizit darauf: *„If ISO 13940 (ContSys) is used, then the type of Clinical Information Model will be identified from the business process as defined in that standard."* Das Repository nimmt das im Feld `care_process.trigger` (welches Ereignis im Geschäftsprozess löst die Erhebung aus) und `responsible_role` (welche Rolle erfasst es) auf. Die **vollständige Datennutzung** über mehrere Systeme/Rollen/Nutzungsarten je Datenelement wird in `care_process.data_flows[]` erfasst (WO/System · WER/Rolle · WIE/Nutzung) — z. B. Erfassung im PVS durch die Hausärzt:in, Lesen im KIS durch die Onkolog:in, Sekundärnutzung im Forschungs-DWH.

### 3.4 ISO 23903 — Interoperability and Integration Reference Architecture

ISO 23903 trennt Domänen-Modell von Plattform/Implementierung (Generic Component Model). Das Repository ist deshalb **plattformneutral**: Das YAML beschreibt das Datenelement domänensemantisch; Standard-Bindings sind eine Liste (`standard_mappings[]`) und kein Kernfeld. Damit bleibt die Erhebung anschlussfähig an FHIR R4, openEHR, HL7 V2, gematik ePA, ePA-MIOs, oBDS, OMOP CDM — und für nachgelagertes Profile-Authoring auswählbar.

### 3.5 HL7 HSRA Edition 1 (2023)

HSRA katalogisiert die Service-Capabilities (Identification, Record Management, Healthcare Community Services & Provider Directory, **Common Terminology Service**, Decision Support, Consent Management, **Care Coordination**, Ordering, Event Pub/Sub, Data Mapping/Transformation, ...). Das Repository referenziert HSRA implizit über die `value_set`-Bindings (Common Terminology Service) und über `care_process.responsible_role` (Care Coordination). Die Datenelemente sind die *Inhalte*, die in den HSRA-Capabilities transportiert werden — die Capabilities selbst sind Aufgabe der MiHUB-Architektur (Zielbild).

### 3.6 Standard-Mappings — nationale & internationale Implementation Guides

Pro Datenelement werden **mehrere parallele Bindings** in `standard_mappings[]` gehalten — kein FHIR-Lock-in. Notations-Konvention: **nationale Mapping-Ziele zuerst notieren**, dann internationale.

#### Nationale (DE) Mapping-Ziele

| Code | Standard | Geltungsraum / gesetzliche Verankerung |
| --- | --- | --- |
| `obds` | Onkologischer Basisdatensatz (Feldliste BAnz 12.07.2021; XML-Schema 3.1.0 vom 14.10.2026, Annahme durch die Landeskrebsregister ab 01.04.2027, bis dahin 3.0.5; Plattform §65c) | gesetzlich §65c SGB V — Pflichtmeldung an klinische und epidemiologische Krebsregister; verbindlicher tumortyp-übergreifender Standard, mit organspezifischen Modulen |
| `gekid-adt` | ADT/GEKID-Tumorbasisdokumentation | historischer Vorgänger des oBDS; weiterhin in Bestandssystemen (Onkostar, GTDS, CREDOS) verbreitet |
| `gematik-epa-fhir` | gematik FHIR IGs für „ePA für alle" (TI Common, TI Terminologies, ePA Basic Functions, Medication Service, MHD Service) | gesetzliche ePA-Plattform; flächendeckender Patientenkontext |
| `gematik-erezept-fhir` | gematik eRezept FHIR IG | gesetzliche elektronische Verordnung |
| `kbv-mio` | KBV MIO-Bundles (Patientenkurzakte, Impfpass, Mutterpass, ZahnBonusheft, …) | Inhalte der ePA — strukturierte Übergabe Onko ↔ Hausarzt; für die Survivorship-Care-Plan-Übergabe derzeit nicht umgesetzt: kein passendes MIO, `survivorshipCarePlan` ohne `kbv-mio`-Mapping (Prüfung 2026-12-20, §6.2) |
| `fhir-mii-kds` | MII-Kerndatensatz (Module Person, Diagnose, Prozedur, Labor, Medikation, Bildgebung, Onkologie, …) | Forschung / FDPG / DSF |
| `fhir-isik` | gematik ISiK (Mapping-Prüfung gegen Paket `de.gematik.isik` 6.0.0) | KIS/AIS-Primärsysteme |

#### Internationale Mapping-Ziele

| Code | Standard | Geltungsraum |
| --- | --- | --- |
| `mcode` | HL7 minimal Common Oncology Data Elements (mCODE) Implementation Guide, derzeit STU4 (~40 Profile in 6 Bereichen: Patient, Disease, Assessment, Genomics, Treatment, Outcome) | international, FHIR-basiert; zentral für Onkologie-Interop in Nordamerika, zunehmend in EU |
| `fhir-genomics` | HL7 FHIR Genomics IG | molekulare Diagnostik (EGFR, ALK, ROS1, KRAS, BRAF u. a.) |
| `openehr-archetype` | openEHR Clinical Knowledge Manager (CKM) | EHR-Archetypen, primär in Skandinavien, UK, Brasilien |
| `omop-cdm` | OHDSI OMOP Common Data Model inkl. Onkologie-Extension; FHIR↔OMOP-Mapping (mCODE↔OMOP) im Aufbau | Versorgungsforschung, internationale Kohortenstudien |
| `cdisc-sdtm` | CDISC SDTM/CDASH | klinische Studien, Regulatorik (FDA, EMA) |
| `fhir-r4-base` | FHIR R4 Vanilla | wenn kein Profil exakt passt |
| `hl7-v2` | HL7 V2 ADT / Labor / DALE-UV | Legacy-Schnittstellen |
| `dicom-sr` | DICOM Structured Report | strukturierte Bildbefunde |
| `hl7-cda` | HL7 CDA | eArztbrief, IHE-Inhalte |
| `ihe-xds` | IHE XDS Affinity Domains | Dokumenten-Container |

Beispiel-Mehrfach-Mapping siehe `elements/follow-up/recurrenceOrSecondPrimary.yaml` (FHIR-MII-KDS + oBDS + KBV-MIO). Vollständiges Profile-Authoring (StructureDefinitions, ValueSets, ConceptMaps) ist Aufgabe der nachgelagerten Implementierungsiteration; das Repository liefert die kanonische Spezifikation, gegen die diese Implementierungen erfolgen.

## 4 Format-Wahl & GitHub-Eignung

### 4.1 Vier kohärente Repräsentationen

Auf Basis der Anforderungen wurde eine **kombinierte Form** gewählt:

| Form | Zweck | Begründung |
| --- | --- | --- |
| YAML pro Element | kanonische Form | Atomare Reviews, klare Diff-Geschichte, ein Datenelement = ein PR-Artefakt |
| JSON-Schema | Vertragsdefinition | maschinelle CI-Validierung, Werkzeug-Anschluss (jsonschema, ajv) |
| CSV-Data-Dictionary (semicolon, autogeneriert) | flache Sicht | in Statistikprogrammen direkt lesbar, in Excel über „Daten → Aus Text/CSV“ (Semikolon, UTF-8); einfach an Klinik-Reviewer:innen versendbar; kein REDCap-Data-Dictionary |
| Markdown-Phasenübersicht | lesefreundlich | Schneller Überblick je Phase für Klinik-Reviews |

Diese Kombination ist **nicht redundant**: CSV/Markdown werden aus dem YAML generiert und sind damit konsistent (Single Source of Truth = YAML).

### 4.2 GitHub-Eignung

GitHub ist gut geeignet, weil:

- YAML/JSON-Diffs in PRs sind exzellent reviewbar.
- Atomare PRs pro Element → fokussierte Diskussionen, klare Audit-Trails.
- Branch-Protection + CODEOWNERS sollen die ISO-13606-Governance abbilden (Stand 2026-12-20 noch nicht eingerichtet, Issue #26).
- GitHub Actions validieren das Schema bei jedem Pull Request und Push auf `main`.
- Releases mit SemVer + Zenodo-DOI machen Stände zitierbar (z. B. für Manuskripte).
- Issue-Tracker bietet Verknüpfung zu klinischen Diskussionen je Element.

Risiko und Mitigation:

- **Diff-Lärm bei großen Tabellen:** Die CSV wird lokal mit `build-catalog.py` erzeugt, die CI prüft nur, ob sie aktuell ist; Reviewer:innen reviewen YAML, nicht CSV.
- **Mehrsprachigkeit:** Inhalte deutsch (`label_de`, `definition_de`); Feldnamen englisch — internationale Anschlussfähigkeit ohne Bruch in der Klinik-Sprache.
- **Sensible Inhalte (z. B. Todeswunsch):** als Element-`issues` markiert; Zugriffsschutz wird in der Architektur (Consent / DSF / Broad Consent) gelöst, nicht im Schema.

## 5 Umfang der Befüllung

| Phase | YAMLs v0.1 (2026-05) | YAMLs v0.2 (2026-10) | YAMLs v0.3 (2026-12) | nach `v0.3.0-rc.1` |
| --- | --- | --- | --- | --- |
| Onkologische Nachsorge (`elements/follow-up/`) | 18 | 34 | 34 | 34 |
| Verlaufsbeobachtung / Surveillance (`elements/surveillance/`) | 15 | 20 | 20 | 20 |
| Palliativversorgung (`elements/palliative/`) | 18 | 20 | 20 | 23 |
| Hausärztliche Versorgung / sektorenübergreifende Basisdaten (`elements/primary-care/`) | — | 38 | 38 | 38 |
| Krebsfrüherkennung / LDCT-Screening (`elements/screening/`) | — | — | 51 | 51 |
| Konventioneller Einstieg (Symptome, Notfall, Zufallsbefund) (`elements/initial-entry/`) | — | — | 12 | 12 |
| Diagnostik und Staging (`elements/diagnostics/`) | — | — | — | 45 |
| Therapieplanung und Therapie (`elements/treatment/`) | — | — | — | 97 |
| **GESAMT** | **51** | **112** | **175** | **320** |

Die 51 Elemente der v0.1 umfassen **44 Erhebungs-Datenelemente** (Prozeduren, Werte, Status, Pläne) und **7 Ergebnis-Datenelemente** (Bildbefunde, Lungenfunktionswerte, Mutationsergebnis, CTCAE-Grad, Caregiver-Burden-Score) — siehe `audit-log.md` §4; die 61 Elemente der v0.2 stammen aus den Klinik-Erhebungen und dem Leitlinien-Abgleich (§13). Die 63 Elemente der v0.3 stammen aus der Auswertung der Lungenkrebs-Früherkennungs-Verordnung, der G-BA-Richtlinie (KFE-RL Abschnitt D.III), der S3-Leitlinie Lungenkarzinom 5.1 und der BPMN-Modelle; die Maintainer:in hat sie einzeln freigegeben (§35). Die 145 Elemente für Diagnostik und Therapie sind entlang der BPMN-Modelle aus den Primärquellen gezogen (§41).

Diese Erhebung ist **bewusst kein vollständiger Datensatz**, sondern der **belegbare Kernsatz** aus den oben genannten LL-Quellen für die befüllten Phasen.

**Ausstehende Phasen** (Reihenfolge-Vorschlag):

1. Diagnostik & Staging (TNM 9th edition, Histologie, Molekularpathologie)
2. Therapie (kurativ + palliativ; OP, RTx, CTx, zielgerichtet, Immuntherapie)
3. Rehabilitation (S3-LL Lungenkarzinom Kap. 15; ESPEN-Ernährungsleitlinien)
4. Sektorenübergänge (Aufnahme/Entlassung/Verlegung; eArztbrief, ePA-Übergabe)

Erweiterungen erfolgen iterativ; das Schema bleibt stabil (Phasen-Enum wird ggf. erweitert — Minor-Schema-Bump).

## 6 Gap-Analyse

### 6.1 Was die Standards abdecken

| Frage | Standard | Bewertung |
| --- | --- | --- |
| Wie strukturiere ich ein Datenelement formal? | ISO 13972, ISO 13606-2 | vollständig |
| Wie versioniere und governe ich? | ISO 13606-2, ISO 13972 §7 | vollständig |
| Wie binde ich Terminologien? | HL7 HSRA Common Terminology, MII-KDS, SNOMED CT, LOINC | vollständig |
| Wie verbinde ich mit dem Versorgungsprozess? | ISO 13940 (ContSys), HSRA Care Coordination | adressiert über `care_process.trigger`/`responsible_role` **und** `care_process.data_flows[]` (System·Rolle·Nutzung je Element; Stand 2026-12-25 in 67 von 175 Elementen angegeben, davon screening 12 von 51, initialentry 0 von 12, surveillance 2 von 20, palliative 1 von 20); onkologie-spezifische Tiefe wächst iterativ |
| Wie technisch implementieren? | ISO 23903, FHIR R4, MII-KDS | klar (nachgelagerte Iteration) |

### 6.2 Was die Standards **nicht** abdecken — onkologie-spezifische Lücken

| Lücke | Auswirkung | Repository-Lösung |
| --- | --- | --- |
| Keine standardisierte Liste **onkologie-spezifischer Datenelemente** je Versorgungsphase | LL-Empfehlungen werden nicht konsistent codiert; jede Klinik dokumentiert anders | LL-Empfehlungen als kanonisches Set codieren (initial 51 Elemente in 3 Phasen) |
| Kein international konsentiertes **Survivorship-Care-Plan-Schema** in deutscher Versorgung | Übergabe Onko ↔ Hausarzt fehleranfällig (Klein 2026 belegt Lücken) | Element `survivorshipCarePlan` mit Pflichtinhalten Anamnese/Therapie/Spätfolgen/Prozedere — anschlussfähig an AG-LONKO-Empfehlungen; Mapping auf MII KDS Dokument (DocumentReference, LOINC 74156-1 „Oncology Plan of Care and Summary Note“). Ein passendes KBV-MIO gibt es derzeit nicht (Patientenkurzakte nur Notfalldaten und persönliche Erklärungen, KH-Entlassbrief noch Entwurf; Prüfung 2026-12-20, `docs/audit-log.md` §21) |
| **PROM** (Patient-Reported Outcomes): MII-KDS-Modul PRO 2026.7.0 ist stabil, hat aber keine Codes für Distress-Thermometer und QLQ-C15-PAL (Paketversion geprüft 2026-12-20 auf Simplifier) | Diese Instrumente sind nicht standardkodiert erfassbar | Mapping auf das PRO-Modul (z. B. `distressThermometerScore`, `qualityOfLifeScore`, `phq9DepressionScore`, `patientReportedSymptomWeb`); fehlende Codes als offener Punkt bzw. `no-standard-found` |
| **Komplexitätsbewertung** der Palliativversorgung (low/medium/high + Krankheitsphasen) ist nicht in MII KDS | SPV-Indikation nicht maschinell auslesbar | Projekt-lokale Codes in `complexityLevel` + `illnessPhase` (`local-no-standard-binding`; SNOMED-Mapping offen) |
| **Sensible Datenelemente** (Todeswunsch, Sterbephase, ACP) erfordern besondere Consent-/Access-Logik | Risiko der Fehlbehandlung bei Freigabeproblemen | Markierung in `issues[]`; Governance in Architektur (Broad Consent + dedizierter Palliativ-Modul-Consent) |
| **Onkopedia-Tabellen** sind nicht maschinenlesbar (HTML/PDF) | Nachsorgeintervalle für NSCLC/SCLC werden manuell übertragen | `followUpInterval` mit kontrolliertem Vokabular — Raster nach S3-LL Lungenkarzinom 5.1 Empf. 16.7 (z. B. Q3M-Y1-Y2) sowie nach Onkopedia NSCLC Tab. 12 und SCLC Tab. 9, je ein eigener Code |
| **CTCAE/MedDRA-Lizenz**-Restriktionen | irAE-Erfassung nur eingeschränkt frei codierbar | `extensible`-Binding mit CTCAE-Begriffen des NCI, ohne MedDRA-Codes (Lizenzprüfung 2026-12-20); MedDRA-Codes über das MII-ValueSet `mii-vs-onko-nebenwirkung-art` in der implementierenden Einrichtung |
| **MII-KDS Modul Onkologie** (2026.0.3, geprüft 2026-12-20) bildet den Tumorverlauf auf oBDS-Ebene ab (`mii-pr-onko-verlauf`); nicht abgedeckt sind Nachsorge- und Verlaufspläne sowie die Palliativversorgung | Pläne und Palliativdaten ohne passendes MII-Profil | Verlaufsbefunde auf `mii-pr-onko-verlauf` (z. B. `recistResponse`, `currentTumorStatus`, `recurrenceOrSecondPrimary`); Pläne und Palliativdaten über FHIR-R4-Basisressourcen, `mcode` als internationale Brücke |
| **oBDS** ist auf Krebsregister-Kernfelder fokussiert, nicht auf Verlauf/Symptome/PRO | Daten der laufenden Versorgung sind nicht in oBDS abbildbar | Repository ergänzt diese Domänen; oBDS bleibt Pflichtmeldungspfad für strukturierte Tumorhistorie |

### 6.3 Eigenes vs. importiertes Vokabular

Wo möglich, wurden **internationale Codes** (SNOMED CT, LOINC, ICD-10-GM, OPS, ATC, UCUM) verwendet. Wo kein passender Code existiert (z. B. Krankheitsphasen *stabil/instabil/verschlechternd/sterbend*, Komplexitätsstufen, Versorgungsstufen PBP/APV/SPV, Nachsorgeintervalle Q3M-Y1-Y2), werden **projekt-lokale Codes** geführt (`system: local-no-standard-binding`, `standard_binding_status: no-standard-found`, Begründung in `value_set.notes`); das Mapping nach SNOMED CT (z. B. Refset oder `valueset-extension`) ist Aufgabe einer nachfolgenden Iteration.

## 7 Pflege-Lebenszyklus & Iteration

**Reife-Stufen:**

- **v0.x (`AuthorDraft`)** — Befüllung und Erweiterung (v0.1: drei Phasen, 51 Elemente; v0.2: vier Phasen, 112 Elemente; v0.3: sechs Phasen, 175 Elemente; danach acht Phasen, 320 Elemente)
- **`CommitteeDraft`** — je Element nach interner Konsultation MiHUB-Konsortium / klinischen Reviewer:innen
- **v1.0 (ab `ApprovedForTesting`)** — Erstfreigabe nach klinischem Review (howto §C); Grundlage für nachgelagertes Profile-Authoring (FHIR-IG-Generierung, oBDS-/MIO-Mapping); `ApprovedForProductionUse` nach Pilotierung

Statuswechsel werden je Element einzeln im YAML gepflegt (`publication_status`) — das verhindert Big-Bang-Änderungen und erlaubt ein graduelles Reifen.

**Iterations-Log (Schema- und Inhalts-Änderungen):**

| Iteration | Schema-Änderung | Inhalt |
| --- | --- | --- |
| v0.1 initial | Schema, ID-Pattern (camelCase erlaubt) | 44 Erhebungs-Elemente in 3 Phasen |
| v0.1 multi-standard | `fhir_mapping` (Single-Slot) → `standard_mappings[]` (Liste) | Beispiel-Multi-Mapping `recurrenceOrSecondPrimary` (FHIR-MII-KDS + oBDS + KBV-MIO) |
| v0.1 national-IGs | Standards-Enum erweitert: `obds`, `gekid-adt`, `gematik-epa-fhir`, `gematik-erezept-fhir`, `kbv-mio`, `mcode`, `fhir-genomics`, `omop-cdm`, `cdisc-sdtm` | nationale Mapping-Ziele bevorzugt notiert |
| v0.1 Standardlücken explizit | `value_set.standard_binding_status` und `value_set.notes` ergänzt | Pseudo-System `mihub` durch `local-no-standard-binding` + Begründung ersetzt (6 Elemente) |
| v0.1 CSV-Marker | CSV-Header mit Pflicht-Markern `*` (mandatory) / `+` (recommended) | — |
| v0.1 Ergebnisartefakte | unverändert | +7 Result-Datenelemente (Bildbefunde, Lungenfunktion, Mutation, CTCAE-Grad, Zarit-Score) → 51 |
| v0.1 KDL-Mapping | unverändert | +20 KDL-Codings (DG020103, DG020107, DG060108 Lungenfunktion, PT130102, AD060106 Tumorkonferenzprotokoll, SD150101, AM160104, SD110105 Palliativmed. Komplexbeh., VL010103) |
| v0.1 ICD-O-3 + ICF | `SYSTEM_URL` erweitert (`icd-o-3`, `icf`) | Codings ergänzt: ICD-O-3 M-/T-Codes für Lungenkarzinom-Histologie auf `recurrenceOrSecondPrimary`; ICF b440/b280/d4/d5 auf Atemnot/Schmerz/Funktion; ICD-10-GM Z51.5/Z71.6 auf Palliativ-/Tabakberatung-Elementen |
| v0.1 LL-v5.01-Sync (Analyzer + Validator) | unverändert | Quellen-Pin S3-LL Lungenkarzinom v4.0→v5.01 in 25 Elementen; recommendation_grade EK→B in 7 Nachsorge-/Surveillance-Elementen (Empf. 16.1, 16.4, 16.7, 16.8, 16.9 in v5.01 aufgewertet); smokingStatus erweitert (E-Zigarette + Passivrauch); tobaccoCessationCounselling erweitert (ABC-Schema + DiGA); earlyPalliativeReferral erweitert (standardisiertes Symptomassessment + dependsOn → symptomAssessmentInstrument). Audit-Trail in `audit-log.md` §8. |
| v0.1 FSH-Generator agnostisch | unverändert | `scripts/build-fhir-logical-models.py` projekt-agnostisch refaktoriert: CodeSystem/ValueSet-Namen ohne `MiHUB`-Präfix (PhasesCS/VS, StandardsCS/VS, …); CLI-Parameter `--namespace-base` für FHIR-URL-Basis (Default damals `https://mihub.de/fhir`, seit 2026-11-28 `https://mihub.digital/fhir`) und `--title` für Logical-Model-Titel. Strukturen damit in anderen Projekten direkt wiederverwendbar; nur `--title` und ggf. die Codes in den CodeSystems sind projekt-spezifisch zu konfigurieren. |
| v0.1 Datennutzung + Erhebungs-Tooling | `care_process.data_flows[]` ergänzt (System·Rolle·Nutzung je Element; additive Minor-Erweiterung, alle 51 YAMLs bleiben gültig); CSV nun 24 Spalten (`care_process_data_flows`) | Excel-Erhebungs-Vorlage + Importer (`build-/import-elicitation-workbook.py`) für eine niederschwellige dritte Beitrags-Spur; Dubletten-Prüfung (`check-duplicates.py` + Skill `check-duplicate-data-element`); Skills vendor-neutral (`skills/` als SSoT + `.claude`/`.codex`-Symlinks + Copilot-Brücke + `skill-lint`); Go-public-Artefakte (LICENSE/Apache, DISCLAIMER, CITATION, CoC); `dev`/`main`-Branching. |
| v0.2 Leitlinien-Resync + Terminologie-Verifikation + Klinik-Erhebungen + Phase `primarycare` (2026-10-13) | Phase-Enum + ID-Pattern `primarycare`; optionales `category` (17 klinische Kategorien); Quelle `Expert:innen-Erhebung MiHUB`; CSV nun 25 Spalten (`category`), Phasen-Übersicht 9 Spalten; Excel-Import kopfzeilenbasiert | S3-LL Lungenkarzinom auf **5.1 (Juli 2026)** gepinnt — Erratum: die „Aufwertung EK→B“ aus der v5.01-Iteration war nicht belegt (Grade B→EK in 7 Elementen, LoE-Umstellung, Tab. 42→44); Onkopedia NSCLC auf April 2025, SCLC auf August 2026; **alle Codings gegen den MII TermServ verifiziert** (141 Codings: 38 nicht auffindbar + 2 inaktiv + ≥13 semantisch falsch → 85 Coding-Änderungen, 34 Display-Synchronisationen; neues Skript `verify-terminology.py`); Excel-Erhebungen Nachsorge-WG (78 Zeilen) + Allgemeinmedizin (38 Zeilen) abgeglichen → **+61 Elemente** (16 followup, 5 surveillance, 2 palliative, 38 primarycare) → 112. Audit-Trail in `audit-log.md` §13, Berichte in `docs/reviews/`. |
| v0.2 Zweitprüfung + Mapping-Audit (2026-10-14/15) | `related_elements[].target` als vollständige Element-ID (Pattern); Konsistenzprüfungen in `validate.py` | alle 112 Elemente gegen die Primärquellen geprüft (597 Korrekturen, je zwei unabhängige Skeptiker), S3-LL Palliativmedizin 3.0 final, Standard-Mappings gegen die publizierten Pakete korrigiert (145 Operationen) — `docs/reviews/2026-10-14-zweitpruefung.md`, `audit-log.md` §14 |
| v0.2 Versionierung + Herkunft (2026-10-15) | optionale Felder `guideline_references[].quote/accessed/locator`, `provenance.origin/history/verification`; Validator prüft ID-Suffix ↔ `version_number` | Versionsregeln neu gefasst (howto §C) und angewendet (16 × `0.2.0`, 35 × `0.1.1`, 61 × `0.1.0`); 328 Zitate gegen die Quellen geprüft; Auszug der Klinik-Erhebungen — `audit-log.md` §14.7–14.8 |
| v0.2 Quellen-Aktualität (2026-11-25) | unverändert | Primärquellen auf Aktualität geprüft (S3-LL Lungenkarzinom 5.1, Palliativmedizin 3.0, Psychoonkologie 2.1, Onkopedia NSCLC/SCLC/Impfungen, OCP unverändert; S3-LL Tabak ohne Nachfolgefassung); oBDS-Mappings auf XSD 3.1.0 (18 Elemente); neue Quellen S3-LL Supportive Therapie 2.1, G-BA KFE-RL (LDCT-Screening), STIKO 2026 (9 Elemente); 4 Codes ergänzt; KDL nicht mehr auf dem MII TermServ; Doku-Konsistenzprüfung — `audit-log.md` §16, `docs/reviews/2026-11-25-quellen-aktualitaet.md` |
| v0.2 Nutzbarkeit: Sichten, Adresse, Sprache, Mappings (2026-11-28 bis 2026-12-03) | `$id` unter `https://mihub.digital/schemas/…`; `language` = Sprache der Inhalte (`[de]`); `validate.py` prüft die Formate `date`/`uuid` | flache CSV mit 33 Spalten und vollständigen Listenfeldern, Langformat-Tabellen `codings.csv`/`mappings.csv`/`references.csv`, `statistics.md`, Phasen-Übersicht mit 10 Spalten; FHIR-Generator: Codes mit „/“ unverändert, gemeinsame Codesystem-Tabelle, kompiliert mit SUSHI; Lizenzhinweise (`NOTICE.md`); 82 Mapping-Einträge ergänzt und 33 korrigiert bzw. um die Version ergänzt, in 70 Elementen (153 → 235) — `audit-log.md` §17, `docs/reviews/2026-11-28-nutzbarkeit-umsetzung/` |
| v0.2 Nachprüfung der Nachsorge (2026-12-20) | unverändert | 34 Nachsorge-Elemente gegen S3-LL Lungenkarzinom 5.1, Onkopedia, S3-LL Rauchen und Tabakabhängigkeit 3.1 und den DKG-Erhebungsbogen K1 geprüft; 24 Elemente nach Freigabe je Element geändert, nicht brechend; neue Quelle DKG-Erhebungsbogen K1 (3 Elemente), 3 Codings ergänzt, 4 Kardinalitäten gelockert; tx.fhir.de als zweite Terminologiequelle, alle Codings an beiden Servern geprüft — `audit-log.md` §19, `docs/reviews/2026-12-20-nachsorge-nachpruefung.md` |
| v0.2 Tiefenprüfung aller Elemente (2026-12-20) | Schema-Texte zu `standard_binding_status` (KDL, MedDRA, ICD-O-3, ICF); `validate.py` prüft Gegenrichtungen von Teil-Ganzes- und Ober-/Unterbegriff-Beziehungen | 112 Elemente geprüft (173 Befunde, KI-Gegenprüfung); 23 mittlere und 117 niedrige Befunde je Befund bzw. Themenrunde entschieden und umgesetzt, 1 abgelehnt; Validierungslauf gegen die Primärquellen; dritter Terminologieserver tx.fhir.org für die Code-Suche; 443 Codings, 157 offene Punkte, nach der Prüfung der offenen GitHub-Issues 160 (`audit-log.md` §21, §21.6); `validate.py` meldet dependsOn-Zyklen und lokale Codes bei gemischtem Bindungsstatus als Hinweis |
| v0.2 Lizenzprüfung der Terminologien (2026-12-20) | Beschreibung von `license` (eigene Inhalte, Drittinhalte ausgenommen) | Bedingungen aller Terminologien gegen den Repo-Inhalt geprüft; 3 MedDRA-Codings entfernt (437 → 434), 3 ICF-Titel auf den amtlichen Wortlaut gesetzt, LOINC-Namen in Hinweistexten und erzeugten Sichten ergänzt, `NOTICE.md` (SNOMED CT über das Global Patient Set, BfArM-Quellenangaben wörtlich, LOINC-Dritthinweise, UCUM 1.2, RadLex/NCIt/DICOM), README, DISCLAIMER; danach unabhängige Nachprüfung, Antworttexte zu LOINC-Antwortcodes, `catalog/README.md`, RadLex-Lizenz, Zitatquellen der Screening-Entwürfe, `.zenodo.json` und Release-Schritte für Zenodo, Glossar-Codes korrigiert, `AI_USAGE.md` nachgetragen — `audit-log.md` §22, §23, `docs/reviews/2026-12-20-lizenzpruefung.md` |
| v0.2 Zitate und Personenbezug (2026-12-21) | `guideline_references[].quote` nur bei `source: Expert:innen-Erhebung MiHUB` (if/then-Regel; seit Schema 2.0 Quellen `mihub-erhebung-…`) | 982 Zitate aus fremden Quellen in Elementen, Entwürfen und Prüfprotokollen durch die Fundstelle ersetzt, 508 Zitate in Berichten ersetzt, Initialen und Dritt-E-Mail-Adressen entfernt; Regel in `CONTRIBUTING.md` („Zitate und Fundstellen“); `audit-log.md` §25 |
| v0.2 Lizenz-Optionen und Prüf-Skill (2026-12-21) | unverändert | ATC-Anzeigetexte auf die Namen des WHO-Zentrums umgestellt (11 im Katalog, 39 Codes in Entwürfen); Anfragen an WIdO, BfArM, DVMD vorbereitet; Skill `license-privacy-check` mit `scripts/check-license-privacy.py` und CI-Workflow; `audit-log.md` §26 |
| v0.2 Schema 2.0 (2026-12-21) | `schema_version: "2.0"` Pflicht; `codings[].role`, `concept_binding_strength`; `care_process.frequency` (Muster + Zeitpläne in ISO-8601-Dauern), `responsible_roles[]`/`actor_roles[]`, `pathway_refs[]`; `guideline_references[].source` als id aus `registry/sources.yaml` (Version und URL dort), `evidence_level` mit Skala, `recommendation_grade` ohne `n/a`; `provenance.history[].changes[]`, `verification[].run` aus `registry/verification-runs.yaml`; `issues[]` als Objekte; `units[]`, `reference_targets`, `cardinality_context`; `tumor_entity` nur NSCLC/SCLC; entfernt: `datatype text`, `provenance.created_by`/`git_commit` | alle 112 Elemente mit `scripts/migrations/schema_2_0.py` migriert, ohne inhaltliche Änderung (Abgleich mit dem Vorstand: keine Texte verloren); Katalog, FHIR Logical Model, Excel-Vorlage und Import angepasst; Entwürfe unter `docs/` bleiben bei 1.x ([`schema-2.0-migration.md`](schema-2.0-migration.md), `audit-log.md` §32) |
| v0.3 Früherkennung und konventioneller Einstieg (2026-12-25) | Schema 2.1: Phase `initialentry` (Ordner `initial-entry`), vier Rollen (`first-reader`, `second-reader`, `reporting-physician`, `radiation-protection-responsible`); Elemente nach 2.0 bleiben gültig | **+63 Elemente** (51 `screening`, 12 `initialentry`) → 175; 25 Quellen und 7 Prüfläufe im Register; Gegenverweise in 7 Bestandselementen, zwei Fundstellen in `comorbidity`; `audit-log.md` §35 |
| v0.3 Nachprüfung von Quellen und Mappings (2026-12-25, nach `v0.3.0-rc.1`) | unverändert | alle 44 Quellen und 542 Standard-Mappings erneut geprüft, 107 Befunde freigegeben und umgesetzt; 129 Elemente mit Patch-Version, nicht brechend; S3-LL Palliativmedizin 3.1, MII-KDS-Module 2027; Mappings 542 → 544, offene Punkte 475 → 460 — `audit-log.md` §37 |
| v0.3 Schritte der Pfadmodelle (2026-12-25, nach `v0.3.0-rc.1`) | unverändert | 109 Elementen Schritte der BPMN-Modelle (`mihub-lung-cancer-pathway` `v0.7.0-rc.3`) zugeordnet, nicht brechend; Elemente mit `pathway_refs` 56 → 165, zehn ohne passenden Schritt; Zuordnung KI-gestützt, klinische Prüfung offen — `audit-log.md` §39 |
| v0.3 Kennzeichnung als Entwurf und KI-gestützt (2026-12-26, nach `v0.3.0-rc.1`) | unverändert | Kopfzeile mit Status und KI-Nutzung in jeder Elementdatei (`scripts/_marking.py`, geprüft durch `validate.py`); Hinweis am Anfang aller erzeugten Übersichten und des FHIR Logical Model; Spalten `publication_status` und `ai_usage` in allen CSV-Dateien (flache CSV nun 35 Spalten); Hinweis auf die KI-Nutzung in `DISCLAIMER.md`, `CITATION.cff`, `.zenodo.json` — `audit-log.md` §40 |
| v0.3 Diagnostik und Therapie (2026-12-27, nach `v0.3.0-rc.1`) | unverändert (nur Beschreibungstexte zu den Phasen) | **+145 Elemente** (45 `diagnostics`, 97 `treatment`, 3 `palliative`) → 320, entlang der BPMN-Modelle aus den Primärquellen gezogen; 70 vorhandene Elemente angepasst, davon vier brechend (Regime und Nebenwirkungen in `surveillance` gelten jetzt ab der zweiten Therapielinie); 19 Quellen und drei Prüfläufe im Register; 75 Glossarbegriffe; Tumorentität im FHIR Logical Model nicht mehr Pflicht — `audit-log.md` §41 |

Detaillierter Audit-Trail je Element: `audit-log.md`.

## 8 Verbindung zum MiHUB-Zielbild

Die Datenelemente füttern die drei Säulen des MiHUB-Zielbilds:

- **Intersektoraler Datenraum** — die in `phase: …` codierten Elemente sind Inhalte, die zwischen DIZ-Knoten, Onkologie, Hausarztpraxis, Palliativ-Team, Krebsregister (`obds`) und ePA (`gematik-epa-fhir` / `kbv-mio`) ausgetauscht werden.
- **Patientenportal** — `patientReportedSymptomWeb`, `distressThermometerScore`, EORTC QLQ-C30 sind Patient-zugängliche Inhalte.
- **Forschungs-Service-Portal** — alle Elemente sind durch `value_set`-Bindings + LL-Quellen FDPG/MII-anbindungsfähig; OMOP-Brücke perspektivisch über `omop-cdm`.

## 9 Quellen

### Klinische Leitlinien und Quellen

- S3-Leitlinie **Lungenkarzinom** (Langversion **5.1, Juli 2026**, final; AWMF 020-007OL; löst Konsultationsfassung 5.01 vom 04/2026 und Erstfassung 5.0 vom 06/2026 ab — 5.0 → 5.1 nur Arzneimittelzulassungen und URLs, Kap. 15/16 unverändert; Gültigkeit maximal bis Mai 2031) — insbesondere Kap. 4.2 *Tabakrauchen* (Empf. 4.1–4.4 modifiziert, 4.5 neu 2026; alle A/LoE 1; E-Zigarette, Passivrauch, ABC-Schema, DiGA, Screening-Opt-out), Kap. 16 *Nachsorge / Verlauf / Follow-up* (Empf. 16.1–16.9 geprüft 2026: 16.1/16.2/16.4/16.7/16.8/16.9 EK, 16.3 B/LoE 3, 16.5 A/B/LoE 2, 16.6 A/LoE 2; Tabelle 44 Nachsorge-Indikationen), Kap. 15 Rehabilitation (2026 ausgesetzt), Statement 8.6 / Empf. 8.77, Kap. 11 (Psychoonkologie), Tabelle 48 (Übersicht der Änderungen v4 → v5). Zitierweise nach Kap. 1.5.
- S3-Leitlinie **Palliativmedizin** für Patient:innen mit einer nicht heilbaren Krebserkrankung (Langversion **3.1, Dezember 2026**; AWMF 128-001OL; gültig bis 20.07.2031; ersetzt die Fassung 3.0 vom Juli 2026 — zitierte Empfehlungen inhaltlich unverändert, Seiten verschoben, Evidenzskala je Empfehlung angegeben: SIGN oder Oxford 2011) — Kap. 5, 6, 7.4, 9, 10, 17, 18, 19, 20, 21; Tabellen 6 und 9.
- S3-Leitlinie **Rauchen und Tabakabhängigkeit: Screening, Diagnostik und Behandlung** (Quelle `S3-LL Tabakentwöhnung`; AWMF 076-006, Version 3.1, Stand 01/2021, Langversion 03/2021; Gültigkeit bis 31.12.2025 abgelaufen, Aktualisierung seit 12/2024 angemeldet).
- **Onkopedia** Lungenkarzinom NSCLC, Stand April 2025 (Kap. 7 Rehabilitation, Kap. 8 Nachsorge und Kontrolluntersuchungen, Tab. 12; Kap. 6.1.6.2.1.1, 6.2.2.1). Onkopedia SCLC, Stand August 2026 (Kap. 9 Rehabilitation, Kap. 10 Verlaufskontrolle und Nachsorge, Tab. 9; Kap. 6.1.1.3/6.1.1.5/8.2.2). Online-Fassungen; Abruf 2026-10-13 (`docs/reviews/2026-10-13-leitlinien-abgleich/`).
- **Expert:innen-Erhebungen MiHUB** (Klinik-Spur, Excel-Vorlage): Nachsorge-WG eines Lungenkrebszentrums, Stand 2026-07-30 (78 Zeilen: 51 Bestandselemente bestätigt und kategorisiert, 27 neue Zeilen) und Allgemeinmedizin / LoTeCaS-GP, Stand 2026-10-13 (38 Zeilen aus hausärztlicher Perspektive). Quelle `Expert:innen-Erhebung MiHUB` mit Mappe und Zeilen-ID in `evidence.guideline_references[].section`.
- **MII TermServ** (Ontoserver der Medizininformatik-Initiative, mTLS): Verifikationsquelle aller Codings — SNOMED CT 20260701, seit 2026-12-20 20261201 (zusätzlich SNOMED CT Germany Edition 20261115), LOINC 2.83, ICD-10-GM/OPS/ATC 2026, ICD-O-3; ICF seit dem URI-Wechsel auf `http://hl7.org/fhir/sid/icf` (2026-12-20) als BfArM-ICF 2005 ohne Anzeigetexte, MedDRA nicht verfügbar; KDL am 2026-11-25 nicht abrufbar, am 2026-12-20 als Jahrgang 2025 wieder vorhanden. Optional per MCP-Server AskMIIAnything (`lookup_code`, `validate_code`, `expand_valueset`) abfragbar.
- **tx.fhir.de** (FHIR-Terminologieserver von HL7 Deutschland, Ontoserver; öffentlich, für nicht-kommerzielle Nutzung ohne Anmeldung): zweite Verifikationsquelle und Codesuche seit 2026-12-20 — SNOMED CT Germany Edition 20261115, LOINC 2.83, ICD-10-GM/OPS/ATC 2026, KDL 2026.0.0; ICD-O-3 unvollständig, ICF und MedDRA nicht vorhanden.
- **tx.fhir.org** (FHIR-Terminologieserver von HL7 International, öffentlich): dritter Server für die Code-Suche seit 2026-12-20 — SNOMED CT International 20260701, LOINC 2.83, ATC 2026, ICF 2017a, RadLex 4.1.0, DICOM, NCIt, ICD-11; keine deutschen Bezeichnungen, ohne ICD-10-GM, OPS, KDL und MedDRA.
- Cancer Council Victoria: **Optimal Care Pathway for People with Lung Cancer**, 2nd ed. 2021 (Update 07/2025) — Steps 3–7.
- Ergänzend (je ein Element, Quelle `andere`): S3-Leitlinie **Psychoonkologie** 2.1 (August 2023, AWMF 032-051OL) — Empf. 7.4, Tab. 8 (Distress-Thermometer); Onkopedia **„Impfungen bei malignen Erkrankungen und Immunsuppression“** (DGHO/AGIHO, Stand Mai 2026) — Kap. 6.1, Tab. 5 (Empfehlungsstärke nach AGIHO/ESCMID, nicht AWMF); **EORTC QLQ-C30 Scoring Manual**, 3rd ed. 2001 (Fayers PM et al.) — Skalenberechnung.
- Ergänzend seit 2026-11-25 (Quelle `andere`): S3-Leitlinie **Supportive Therapie bei onkologischen PatientInnen** 2.1 (Juni 2026, AWMF 032-054OL) — Kap. 13 (immunvermittelte Nebenwirkungen durch Immuncheckpoint-Inhibitoren; Empf. 13.2, 13.3, 13.11, 13.12) und Kap. 11.11 (radiogene Pneumonitis); **G-BA Krebsfrüherkennungs-Richtlinie** (KFE-RL, zuletzt geändert 18.12.2025, in Kraft 12.03.2026) — Abschnitt D III, § 38 (Lungenkrebsfrüherkennung mittels Niedrigdosis-CT, GKV-Leistung seit April 2026); **STIKO-Empfehlungen 2026** (Epid Bull 4/2026, 22.01.2026; COVID-19 geändert durch Epid Bull 28/2026, 09.07.2026) — Tab. 2 und Kap. 4.9.
- Ergänzend seit 2026-12-20 (Quelle `andere`): **DKG-Erhebungsbogen für Lungenkrebszentren und Mesotheliomeinheiten**, Version K1 (11.12.2026, Auditjahr 2027) — EB 1.9.2, 2.1.2, 10.3.2, 10.6.1.
- Seit 2026-12-25 für `screening` und `initialentry`: **Lungenkrebs-Früherkennungs-Verordnung** (LuKrFrühErkV vom 15.05.2024), **KFE-RL Abschnitt D.III** (§§ 37–46) mit Tragenden Gründen vom 18.06.2025, EBM-Beschluss (EBA 87. Sitzung), StrlSchG, StrlSchV, QS-Vereinbarung Strahlendiagnostik, S3-LL Lungenkarzinom 5.1 Kap. 3, 5 und 6 sowie die BPMN-Modelle Früherkennung und Initialer Einstieg; vollständige Liste mit Version und URL in [`registry/sources.yaml`](../registry/sources.yaml).
- Seit 2026-12-27 für `diagnostics` und `treatment`: S3-LL Lungenkarzinom 5.1 (vor allem Kap. 6 bis 10), Supportive Therapie 2.1, Psychoonkologie 2.1, Palliativmedizin 3.1; Onkopedia NSCLC und SCLC; **DKG-Erhebungsbögen** Lunge K1 mit Datenblatt K1.1 und FAQ, Pathologie P1, Radioonkologie O1, ambulante Onkologie E1; **oBDS** 2021 und XML-Schema 3.1.0; G-BA **Mm-R** und **ASV-RL**; SGB V, SGB VII, UVAV, GenDG, GenDV, BKRG, Sächsisches Krebsregistergesetz; BPMN-Modelle Diagnostik, Behandlungsplanung und Behandlung. Fassungen und URLs in [`registry/sources.yaml`](../registry/sources.yaml).
- Klein A-A et al. (2026). *Relevante Informationen aus der Onkologie für die hausärztliche Versorgung von Langzeitüberlebenden einer Krebserkrankung. Empfehlungen zum Verfassen von onkologischen Abschlussberichten.* Die Onkologie 32(1):91–99 (online 02.12.2025). doi:10.1007/s00761-025-01867-1.
- AG LONKO (Arbeitsgruppe „Langzeitüberleben nach Krebs“) im Nationalen Krebsplan: Empfehlungspapiere der UAG *Datenerhebung und Datenanalyse* (Stand 17.06.2021) und der UAG *Bedarfsgerechte Versorgungsmodelle* (Stand 18.06.2021); Glossar 10.11.2021.

### Standards & Referenzarchitekturen

- **ISO 13972:2022** *Health informatics — Clinical information models — Characteristics, structures and requirements*.
- **ISO 13606-2:2019** *EHR communication — Archetype interchange specification*.
- ISO 13940 (Konzept ContSys), ISO 23903 (Interoperability and Integration Reference Architecture).
- **HL7 Health Services Reference Architecture (HSRA)** Edition 1 STU, September 2023.

### Implementation Guides — National (DE)

- **Onkologischer Basisdatensatz (oBDS)** — Feldliste (BAnz 12.07.2021) und XML-Schema 3.1.0 (14.10.2026; Annahme durch die Landeskrebsregister ab 01.04.2027), Plattform §65c SGB V — `https://www.basisdatensatz.de/`
- **ADT/GEKID Tumorbasisdokumentation** — `https://www.gekid.de/adt-gekid-basisdatensatz`
- **gematik FHIR Implementation Guides** für „ePA für alle" (TI Common, TI Terminologies, ePA Basic Functions, Medication Service, MHD Service) — `https://gemspec.gematik.de/ig/fhir/`
- **gematik eRezept FHIR IG**.
- **KBV MIO** Patientenkurzakte u. a. — `https://mio.kbv.de/`
- **MII Kerndatensatz** Module — `https://www.medizininformatik-initiative.de/`
- **gematik ISiK** (Paket `de.gematik.isik` 6.0.0).

### Implementation Guides — International

- **HL7 mCODE** — minimal Common Oncology Data Elements Implementation Guide STU4 — `https://hl7.org/fhir/us/mcode/` und `https://build.fhir.org/ig/HL7/fhir-mCODE-ig/`
- **HL7 FHIR Genomics** Implementation Guide.
- **OHDSI OMOP Common Data Model** inkl. Onkologie-Extension; FHIR-OMOP-Mapping (HL7 ballot).
- **CDISC SDTM/CDASH** für klinische Studien.
- **openEHR Clinical Knowledge Manager (CKM)**.
- **DICOM Structured Report**, **HL7 V2**, **HL7 CDA**, **IHE XDS**.
