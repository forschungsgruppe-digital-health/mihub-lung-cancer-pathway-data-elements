# Standard-Mappings der Phase surveillance — Vorschlag (2026-11-28)

> **Momentaufnahme (datiert, unveränderlich).** Auftrag der Maintainer:in (2026-11-28) zu diesem Paket der Nutzbarkeitsprüfung vom 2026-11-27: „Mappings prüfen und angeben“.
>
> **Stand:** Branch `feat/source-check-2026-11-25`, Commit `fda8c99`, dazu der nicht eingecheckte Arbeitsstand vom 2026-11-28. Angaben `Datei:Zeile` gelten für `fda8c99`.
>
> **KI-Unterstützung:** Claude Code (Fable 5.2) mit KI-Sub-Agenten: je Paket ein Agent für Recherche und Entwurf, ein zweiter für die Gegenprüfung aller Angaben. Keine Person hat die Inhalte bisher geprüft. Offenlegung: `AI_USAGE.md`.
>
> **Status:** Vorschlag. Nichts davon ist umgesetzt, soweit nicht ausdrücklich vermerkt. Umsetzung nur mit Freigabe der Maintainer:in, inhaltliche Änderungen datenelementweise (AGENTS.md Regel 1). Rechtliche Einordnungen sind keine Rechtsberatung.

> **Nachtrag 2026-12-03:** Die Maintainer:in hat alle in der Freigabe-Tabelle mit „ja“ empfohlenen Einträge freigegeben; sie stehen jetzt in den Elementen (`docs/audit-log.md` §17.6). Die mit „nein“ markierten Einträge sind nicht übernommen. Der Text darunter beschreibt den Stand vor der Übernahme.

## Kurzfassung

- **Umfang.** Geprüft sind alle 20 Elemente unter `elements/surveillance/`. 10 haben bisher kein Mapping, 10 haben zusammen 21 Einträge. Kein bestehender Eintrag ist inhaltlich falsch.
- **Vorschläge.** 34 Änderungen (S01–S34) an 17 Elementen: 30 neue Einträge und 4 Ersetzungen bestehender Einträge. 32 sind zur Übernahme empfohlen, 2 nicht (S07, S20). Dazu kommt eine reine Umsortierung (U1).
- **Gruppen** (empfohlen / nicht empfohlen): spezifisches Ziel 17 / 0, international 7 / 0, Näherung 2 / 2, generisch ohne Standard 2 / 0, formale Korrektur 2 / 0, Versionsangabe 2 / 0. Register und Ballot: keine Vorschläge.
- **Wirkung.** Mit den 32 empfohlenen Vorschlägen hat jedes der 20 Elemente mindestens ein Mapping (49 Einträge statt 21).
- **Kein Standard.** Für earlyPalliativeReferral, weightChangePercent und structuredSurveillancePlan wurde kein fachlich passender Standard gefunden. Dort steht generisches FHIR R4, und die Notiz sagt das ausdrücklich. Für therapyLineNumber gibt es nur ein Feld für Vortherapien (MII Molekulares Tumorboard) und OMOP.
- **Ohne Änderung.** adverseEventCtcaeGrade, laboratoryPanelSurveillance und patientReportedSymptomWeb sind geprüft und stimmig.
- **Versionen.** Die zitierten stabilen Versionen sind aktuell, mit einer Ausnahme: Für OMOP CDM ist v5.5 erschienen, zitiert wird v5.4 (E10). Für die MII-Module gibt es Ballot-Fassungen 2027.0.0, aber noch kein stabiles Release.
- **Entscheidungen.** 10 Fragen an die Maintainer:in (E1–E10, Abschnitt 8). 16 der 34 Vorschläge hängen an einer davon.
- **Reihenfolge.** Neue Einträge werden angehängt. Bei drei Elementen mit bestehenden Einträgen gehört der neue Eintrag an eine andere Stelle (Abschnitt 5).
- **Offene Risiken.** Keine Person hat die Inhalte geprüft. Ob die SNOMED-Codes der Elemente in den MII-ValueSets liegen, ist nicht am Terminologieserver geprüft. Der Zusatz „Pflichtmeldung gem. § 65c SGB V“ ist verkürzt (E9). Alle Punkte stehen in Abschnitt 9.

## Tabelle zur Freigabe

Eine Zeile je Vorschlag, sortiert nach Element. „Empfehlung“ ist das Ergebnis von Erstprüfung und Gegenprüfung. Gruppen und Sicherheit sind unter der Tabelle erklärt.

| ID | Element | Gruppe | Ziel in einem Satz | Empfehlung übernehmen | Sicherheit | Beleg |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | adverseEventCtcae | spezifisches Ziel | Ereignisart (MedDRA) → oBDS 15.2 Nebenwirkungen nach CTCAE Art (Meldung SYST bzw. ST); Art nur ab Grad 3 meldbar | ja | hoch | [B29](https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art) |
| S02 | adverseEventCtcae | spezifisches Ziel | Ereignisart (MedDRA) → MII Onkologie 2026.0.3, Profil Nebenwirkung, AdverseEvent.event.coding:meddra | ja | hoch | [B03](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) |
| S03 | brainMriUnderTherapy | spezifisches Ziel | Datum der Schädel-MRT → MII Prozedur (Basis 2026.0.1), Procedure.performed[x] mit OPS 3-800 bzw. 3-820 | ja | hoch | [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh) |
| S04 | brainMriUnderTherapy | spezifisches Ziel | Datum der Schädel-MRT → MII Bildgebung 2026.0.0, Profil Bildgebungsstudie, ImagingStudy.started | ja | hoch | [B13](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json) |
| S05 | consultationModality | formale Korrektur | MII-Fall-Eintrag: Pfad um Encounter.class ergänzt, Notiz um den Code VR (virtuell) für Video und Telefon | ja | mittel | [B70](https://github.com/hl7germany/basisprofil-de-r4/blob/v1.5.0/resources/fsh-generated/resources/ValueSet-EncounterClassDE.json) |
| S06 | earlyPalliativeReferral | generisch, kein Standard | Palliativ-Anbindung → FHIR R4 ServiceRequest (generisch); Notiz: kein Feld in oBDS, MII Onkologie und mCODE | ja | mittel | [B56](https://hl7.org/fhir/R4/servicerequest.html) |
| S07 | earlyPalliativeReferral | Näherung | Palliativ-Anbindung → MII Prozedur mit OPS 8-98h, 8-982, 8-98e; nur Hilfsgröße für erfolgte stationäre Behandlung | nein | niedrig | [B41](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm) |
| S08 | ecogPerformanceStatusSurveillance | spezifisches Ziel | ECOG vor jedem Zyklus → oBDS 12.1 Allgemeiner Leistungszustand in der Verlaufsmeldung (je Meldung, nicht je Zyklus) | ja | hoch | [B28](https://www.basisdatensatz.de/feld/189/allgemeiner-leistungszustand) |
| S09 | ecogPerformanceStatusSurveillance | spezifisches Ziel | ECOG → MII Onkologie 2026.0.3, Profil ECOG, Observation.valueCodeableConcept.coding:obds (Integer n → Code n) | ja | hoch | [B06](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-ecog.json) |
| S10 | ecogPerformanceStatusSurveillance | international | ECOG → mCODE STU4 ECOGPerformanceStatus, Observation.valueInteger (mCODE verlangt LOINC 89247-1 „ECOG Performance Status score“) | ja | hoch | [B34](https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html) |
| S11 | immuneRelatedAdverseEvent | spezifisches Ziel | irAE → oBDS 15.2 Art der Nebenwirkung (Freitext oder MedDRA); SNOMED nicht meldbar, kein Kennzeichen „immunvermittelt“ | ja | mittel | [B29](https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art) |
| S12 | immuneRelatedAdverseEvent | spezifisches Ziel | irAE → MII Onkologie 2026.0.3, Profil Nebenwirkung, AdverseEvent.event (MedDRA oder Text; SNOMED erst im Ballot 2027) | ja | mittel | [B03](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) |
| S13 | immuneRelatedAdverseEvent | spezifisches Ziel | irAE als Diagnose → MII Diagnose (Basis 2026.0.1), Condition.code.coding:sct | ja | mittel | [B12](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Diagnose_Condition.fsh) |
| S14 | molecularResistanceFinding | spezifisches Ziel | Resistenzbefund → MII Onkologie 2026.0.3, Profil Genetische Variante (FHIR-Gegenstück zu oBDS 23) | ja | hoch | [B09](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-genetische-variante.json) |
| S15 | molecularRetestingCtdna | Näherung | Erneute Testung → oBDS 23 Genetische Variante, Datum der Variante; die Testung selbst ist nicht meldbar | ja | mittel | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd) |
| S16 | molecularRetestingCtdna | spezifisches Ziel | Erneute Testung → MII MolGen 2026.0.4, Molekulargenetischer Befundbericht, DiagnosticReport (specimen, issued, result) | ja | hoch | [B18](https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-molekulargenetischer-befundbericht.json) |
| S17 | molecularRetestingCtdna | international | Erneute Testung → HL7 Genomics Reporting STU3, genomic-report, DiagnosticReport (specimen, issued, result) | ja | hoch | [B37](https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-report.html) |
| S18 | postInductionEvaluationDate | Versionsangabe | MII-Fall-Eintrag erhält Notiz mit Paket und Version (Basis 2026.0.1); Ziel Encounter.period.start bleibt | ja | hoch | [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh) |
| S19 | postInductionEvaluationDate | international | Datum der Basisevaluation → FHIR R4 Encounter.period.start (generisch, neben dem MII-Profil; wie followUpVisitDate) | ja | hoch | [B56](https://hl7.org/fhir/R4/encounter.html) |
| S20 | postInductionEvaluationDate | Näherung | Datum der Basisevaluation → oBDS 17.1 Untersuchungsdatum Verlauf; Näherung (Datum der Untersuchung, nicht der Visite) | nein | niedrig | [B32](https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf) |
| S21 | qolEortcQlqC30 | spezifisches Ziel | Globalskala QLQ-C30 → MII PRO 2026.7.0, Score-Instanz, Observation.valueQuantity mit Code eortc-qlq-c30-ql | ja | hoch | [B15](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-score-instance.json) |
| S22 | qolEortcQlqC30 | international | Globalskala QLQ-C30 → FHIR R4 Observation.valueQuantity (generisch, neben dem MII-Profil) | ja | hoch | [B56](https://hl7.org/fhir/R4/observation.html) |
| S23 | recistResponse | spezifisches Ziel | RECIST-Ansprechen → MII Molekulares Tumorboard 2026.0.1, Response-Befund, valueCodeableConcept.coding:MTB und method | ja | hoch | [B23](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-response-befund.json) |
| S24 | restagingImagingDate | Näherung | Datum der Restaging-CT → oBDS 17.1 Untersuchungsdatum Verlauf; Näherung (ein Datum je Verlaufsmeldung) | ja | mittel | [B32](https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf) |
| S25 | restagingImagingDate | spezifisches Ziel | Datum der Restaging-CT → MII Prozedur (Basis 2026.0.1), Procedure.performed[x] mit OPS 3-222, 3-225, 3-226 | ja | hoch | [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh) |
| S26 | restagingImagingDate | spezifisches Ziel | Datum der Restaging-CT → MII Bildgebung 2026.0.0, Profil Bildgebungsstudie, ImagingStudy.started | ja | hoch | [B13](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json) |
| S27 | structuredSurveillancePlan | formale Korrektur | R4-CarePlan-Eintrag: Pfad um intent und status ergänzt, neue Notiz (kein nationales Profil gefunden) | ja | mittel | [B56](https://hl7.org/fhir/R4/careplan.html) |
| S28 | surveillanceVisit | Versionsangabe | MII-Fall-Eintrag erhält Notiz mit Paket und Version (Basis 2026.0.1); Ziel Encounter.period.start bleibt | ja | hoch | [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh) |
| S29 | surveillanceVisit | international | Visitentermin → FHIR R4 Encounter.period.start (generisch, neben dem MII-Profil; wie followUpVisitDate) | ja | hoch | [B56](https://hl7.org/fhir/R4/encounter.html) |
| S30 | systemicTherapyRegimen | spezifisches Ziel | Regime und Substanzen → oBDS 16 Systemische Therapie (Substanz mit ATC, Protokoll, Therapieart; Meldung SYST) | ja | hoch | [B30](https://www.basisdatensatz.de/feld/213/systemische-therapie-substanz) |
| S31 | systemicTherapyRegimen | international | Substanz → mCODE STU4 CancerRelatedMedicationAdministration, medication[x] (ob ATC der Bindung genügt, ist offen) | ja | mittel | [B35](https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-cancer-related-medication-administration.html) |
| S32 | therapyLineNumber | spezifisches Ziel | Therapielinie → MII Molekulares Tumorboard 2026.0.1, Extension Therapielinie an der Vortherapie (nur Vortherapien) | ja | mittel | [B20](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-ex-mtb-leitlinie-dokumentation.json) |
| S33 | therapyLineNumber | international | Therapielinie → OMOP CDM v5.4 EPISODE.episode_number (Ordnungszahl einer Behandlungs-Episode) | ja | mittel | [B39](https://ohdsi.github.io/CommonDataModel/cdm54.html) |
| S34 | weightChangePercent | generisch, kein Standard | Gewichtsverlust in % → FHIR R4 Observation.valueQuantity (generisch); Notiz: kein Profil in oBDS, MII, ISiK, mCODE | ja | mittel | [B56](https://hl7.org/fhir/R4/observation.html) |

**Zusätzlich zu entscheiden, ohne Tabellenzeile:** U1, molecularResistanceFinding: die fünf bestehenden Einträge umsortieren (oBDS und MII zuerst, dann `fhir-genomics`). Gruppe formale Korrektur, empfohlen, Sicherheit hoch. Grundlage ist die Konvention „nationale Ziele zuerst“ in `docs/methodology.md` §3.6. Der Wortlaut der Einträge ändert sich nicht. Zielreihenfolge in Abschnitt 5.

**Gruppen.**

- **spezifisches Ziel:** Profil oder Feld, das das Element fachlich abbildet.
- **international:** internationales Ziel (mCODE, HL7 Genomics Reporting, OMOP) oder generisches FHIR R4 neben einem nationalen Profil (S19, S22, S29).
- **Näherung:** Hilfsgröße, zum Beispiel ein OPS-Kode oder ein Datumsfeld des oBDS. Sie bildet das Element nur näherungsweise ab.
- **generisch, kein Standard:** generisches FHIR-R4-Ziel. Die Notiz sagt ausdrücklich, dass kein Standardziel gefunden wurde.
- **formale Korrektur:** Ein bestehender Eintrag ist unvollständig oder uneinheitlich und wird berichtigt.
- **Versionsangabe:** Ein bestehender Eintrag erhält die fehlende Angabe zu Paket und Version.
- **Register** (Hospiz- und Palliativregister) und **Ballot** (Ziel nur in einer Ballot-Fassung): keine Vorschläge in dieser Phase.

**Sicherheit.** hoch = Profil oder Feld am 2026-11-28 in der genannten Version eingesehen, das Element passt ohne Umdeutung. mittel = Ziel existiert, aber Bedeutung oder Granularität weichen ab, oder ein Detail ist ungeprüft. niedrig = nur Hilfsgröße.

## 1 Vorgehen und Lesehilfe

**Grundlage.** Dieses Papier beruht auf zwei Schritten vom 2026-11-28: der Erstprüfung durch einen KI-Sub-Agenten und der Gegenprüfung durch einen zweiten (Abschnitt 11). Danach wurden die Vorschläge für die Freigabe aufbereitet (Schritt 5). Im Repository wurde nichts geändert. Es gibt keinen Eintrag in `docs/audit-log.md` zu diesem Lauf.

**Schritte der Prüfung.**

1. Schema gelesen (`schemas/data-element.schema.json`, Feld `standard_mappings`: `standard` aus fester Liste, dazu `profile_or_url`, `resource`, `path`, `notes`). Hausstil aus `elements/surveillance/recistResponse.yaml` und `elements/follow-up/smokingStatus.yaml` übernommen: Version und Paket stehen in `notes`, nationale Ziele zuerst (`docs/methodology.md` §3.6).
2. Je Element verwandte Elemente über `related_elements` und Namen gesucht und deren Mappings verglichen.
3. Jedes Ziel am Original geprüft: MII-Profile im GitHub-Repository des Moduls am Versions-Tag (Abruf über die GitHub-API), oBDS im XML-Schema 3.1.0 und auf den Feldseiten, mCODE und Genomics Reporting auf hl7.org, OMOP auf der CDM-Seite. Zusätzlich jede Canonical-URL gegen Paket und Version aufgelöst (B02).
4. Gegenprüfung: alle Belege neu abgerufen, Repo-Angaben neu ausgezählt, YAML-Ausschnitte erneut gegen das Schema geprüft.
5. Aufbereitung für die Freigabe: Jeder Vorschlag hat eine ID (S01–S34), eine Gruppe und eine Aktion. Ein Skript hat alle 34 am Arbeitsstand vom 2026-11-28 geprüft: Die Datei existiert. Bei Ersetzungen existiert der Index, und der Eintrag dort ist der gemeinte (gleicher Standard, gleiche Ressource, gleiches Profil). Jeder Eintrag ist gültig gegen die Definition von `standard_mappings` im Schema. Kein Vorschlag wiederholt einen vorhandenen Eintrag. Ergebnis: 34 von 34 bestanden, nichts wurde gestrichen oder geändert. Die Aufbereitung hat keine externe Quelle neu abgerufen.

**Kennungen.** S01–S34 = Vorschläge, in der Reihenfolge der Elemente. U1 = Umsortierung ohne neuen Inhalt. E1–E10 = Entscheidungen für die Maintainer:in (Abschnitt 8). B01–B73 = Belege (Abschnitt 10). Die Gruppen hat die Aufbereitung vergeben, nicht die Erstprüfung.

**Aktionen.** „Anhängen“ fügt einen neuen Eintrag am Ende von `standard_mappings` an. „Ersetzen“ tauscht den bestehenden Eintrag am genannten Index (ab 0 gezählt) gegen den Vorschlag. Reine Ergänzungen einer bestehenden Notiz gibt es in dieser Phase nicht.

**Grenzen.** Seiten von hl7.org hat die Erstprüfung über ein Abruf-Werkzeug gelesen, das den Inhalt zusammenfasst. Die Gegenprüfung hat die hier genannten Kardinalitäten und Bindungen von mCODE STU4 und Genomics Reporting STU3 am JSON der Profile nachgelesen (Adresse der Profilseite mit Endung `.json` statt `.html`); sie stimmen. Ob einzelne SNOMED-Codes in den ECL-definierten MII-ValueSets liegen, wurde nicht am Terminologieserver geprüft. Wo das zutrifft, steht es in der Notiz des Vorschlags. Hinweise auf das FDPG beziehen sich auf die Modulliste und die Kriterien-Dateien der Kohortenontologie; ob ein Standort die Daten liefert, sagen sie nicht. Der Zusatz „Pflichtmeldung gem. § 65c SGB V“ in den oBDS-Vorschlägen folgt dem Wortlaut der bestehenden Einträge (z. B. `elements/surveillance/recistResponse.yaml:45`). Die Erstprüfung hat ihn nicht an der Rechtsquelle geprüft. Die Gegenprüfung hat den Gesetzestext gelesen ([B59](https://www.gesetze-im-internet.de/sgb_5/__65c.html)): § 65c SGB V regelt Aufgaben und Förderung der klinischen Krebsregister; Absatz 6 spricht von der „landesrechtlich vorgesehenen Meldung“. Die Meldepflicht selbst steht demnach im Landesrecht; der Zusatz ist verkürzt. Die Vorschläge behalten den Wortlaut, damit der Katalog einheitlich bleibt (E9). Eine juristische Prüfung durch Menschen gibt es nicht.

## 2 Geprüfte Standards und Versionen

| Standard | Zitierte bzw. vorgeschlagene Version | Neuere Fassung am 2026-11-28 | Beleg |
| --- | --- | --- | --- |
| oBDS XML-Schema | 3.1.0 (veröffentlicht 2026-10-14; Annahme durch die Landeskrebsregister geplant ab 2027-04-01) | keine | [B27](https://www.basisdatensatz.de/xml), [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd) |
| MII KDS Onkologie | 2026.0.3 | 2027.0.0-ballot.1 (Ballot) | [B01](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie) |
| MII KDS Basis (Person, Fall, Diagnose, Prozedur) | 2026.0.1 | 2027.0.0-ballot (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.base), [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh) |
| MII KDS Bildgebung | 2026.0.0 | 2027.0.0-ballot.1 (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.bildgebung), [B13](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json) |
| MII KDS PRO | 2026.7.0 | 2027.0.0-ballot.2 (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.pros), [B15](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-score-instance.json) |
| MII KDS Molekulargenetischer Befundbericht | 2026.0.4 | 2027.0.0-ballot.1 (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.molgen), [B18](https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-molekulargenetischer-befundbericht.json) |
| MII KDS Molekulares Tumorboard | 2026.0.1 | 2027.0.0-ballot.1 (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.mtb), [B20](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-ex-mtb-leitlinie-dokumentation.json) |
| MII KDS Laborbefund | 2026.0.3 | 2027.0.0-ballot (Ballot) | [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.laborbefund), [B25](https://github.com/medizininformatik-initiative/kerndatensatzmodul-labor/blob/2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-labor-laborbefund.json) |
| HL7 mCODE | STU4 (4.0.0, 2025-02-16) | keine (Registry und HL7-Versionsliste) | [B33](https://hl7.org/fhir/us/mcode/STU4/artifacts.html), [Registry](https://packages.simplifier.net/hl7.fhir.us.mcode), [B63](https://hl7.org/fhir/us/mcode/package-list.json) |
| HL7 Genomics Reporting | STU3 (3.0.0, 2024-12-12) | keine (Registry und HL7-Versionsliste) | [B37](https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-report.html), [Registry](https://packages.simplifier.net/hl7.fhir.uv.genomics-reporting), [B64](https://hl7.org/fhir/uv/genomics-reporting/package-list.json) |
| OMOP CDM | v5.4 | v5.5 (laut OHDSI-Seite die aktuelle Version; GitHub-Release v5.5.0 vom 2026-08-25). `EPISODE.episode_number` ist in v5.5 wortgleich beschrieben. | [B39](https://ohdsi.github.io/CommonDataModel/cdm54.html), [B60](https://ohdsi.github.io/CommonDataModel/), [B61](https://ohdsi.github.io/CommonDataModel/cdm55.html), [B62](https://github.com/OHDSI/CommonDataModel/releases) |
| gematik ISiK | 6.0.0 | keine in der Registry | [B46](https://simplifier.net/packages/de.gematik.isik/6.0.0/files/package/structuredefinition-isikkoerpergewicht.json), [Registry](https://packages.simplifier.net/de.gematik.isik) |
| OPS | 2027 (online beim BfArM; Codes des Pakets unverändert) | – | [B41](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm), [B42](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-20...3-26.htm), [B43](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-80...3-84.htm) |
| FDPG-Kohortenontologie | v5.2.2 (2026-11-17; auf GitHub als Vorabversion markiert, letzte reguläre Version v5.2.1 vom 2026-11-12); Module: Bioprobe, Diagnose, Einwilligung, Fall, ICU, Labor, Medikation, Molgen, Onkologie, Person, Prozedur | – | [B40](https://github.com/medizininformatik-initiative/fhir-ontology-generator/tree/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules), [B65](https://github.com/medizininformatik-initiative/fhir-ontology-generator/releases) |

Die Registry hat je Paket eine eigene Adresse; B01 ist die des Onkologie-Pakets, die übrigen sind als „Registry“ verlinkt. Die FDPG-Modulliste stammt vom Standard-Branch, die Kriterien des Moduls Onkologie vom Tag v5.2.2 (u. a. ECOG, Nebenwirkung, Systemtherapie, Verlauf, Variantenassessment). Die Gegenprüfung hat die Modulliste am Tag v5.2.2 gelesen; sie ist dieselbe. Das Onkologie-Modul der Ontologie baut laut `required_packages.json` auf dem Paket onkologie 2025.1.0 auf, nicht auf 2026.0.3 ([B66](https://github.com/medizininformatik-initiative/fhir-ontology-generator/blob/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules/Onkologie/required_packages.json)).

## 3 Übersicht je Element

| Element | Mappings bisher | Befund | Vorschlag | IDs |
| --- | --- | --- | --- | --- |
| adverseEventCtcae | 0 | Standardziel vorhanden | + oBDS 15.2, + MII Onko Nebenwirkung | S01, S02 |
| adverseEventCtcaeGrade | 2 (oBDS, MII) | geprüft, stimmig | keine Änderung | – |
| brainMriUnderTherapy | 0 | Standardziel vorhanden | + MII Prozedur (OPS), + MII Bildgebung | S03, S04 |
| consultationModality | 2 (MII, R4) | Notiz unvollständig | Notiz ergänzen (Encounter.class VR) | S05 |
| earlyPalliativeReferral | 0 | kein Standard | generisch R4 ServiceRequest; OPS nur als Hilfsgröße | S06, S07 |
| ecogPerformanceStatusSurveillance | 0 | Standardziel vorhanden | + oBDS 12.1, + MII Onko ECOG, + mCODE | S08, S09, S10 |
| immuneRelatedAdverseEvent | 0 | Standardziel vorhanden, Kodierung passt nur teilweise | + oBDS 15.2, + MII Onko Nebenwirkung, + MII Diagnose | S11, S12, S13 |
| laboratoryPanelSurveillance | 1 (MII) | geprüft, stimmig | keine Änderung | – |
| molecularResistanceFinding | 5 (Genomics, MII, oBDS) | Reihenfolge; ein Profil fehlt | umsortieren; + MII Onko Genetische Variante | U1, S14 |
| molecularRetestingCtdna | 0 | Standardziel vorhanden | + oBDS 23, + MII MolGen Befundbericht, + Genomics | S15, S16, S17 |
| patientReportedSymptomWeb | 2 (MII, R4) | geprüft, stimmig | keine Änderung | – |
| postInductionEvaluationDate | 1 (MII) | Version fehlt | Notiz mit Version; + R4; oBDS 17.1 als Näherung | S18, S19, S20 |
| qolEortcQlqC30 | 0 | Standardziel vorhanden | + MII PRO Score-Instanz, + R4 | S21, S22 |
| recistResponse | 4 (oBDS, MII, mCODE, OMOP) | geprüft; ein Profil fehlt | + MII MTB Response-Befund | S23 |
| restagingImagingDate | 0 | Standardziel vorhanden | + oBDS 17.1, + MII Prozedur (OPS), + MII Bildgebung | S24, S25, S26 |
| structuredSurveillancePlan | 1 (R4) | kein nationaler Standard; Pfad weicht vom Schwester-Element ab | Pfad und Notiz angleichen | S27 |
| surveillanceVisit | 1 (MII) | Version fehlt | Notiz mit Version; + R4 | S28, S29 |
| systemicTherapyRegimen | 2 (MII) | oBDS fehlt | + oBDS 16, + mCODE | S30, S31 |
| therapyLineNumber | 0 | nur MTB-Extension und OMOP | + MII MTB, + OMOP; Lücke benennen | S32, S33 |
| weightChangePercent | 0 | kein Standard | generisch R4 Observation | S34 |

## 4 Elemente im Einzelnen

Reihenfolge: Elementname alphabetisch. Die Spalte „bisher“ nennt die Einträge am Stand vom 2026-11-28. Zeilen ohne ID („–“) sind Befunde ohne Änderungsvorschlag. Die YAML-Ausschnitte zeigen jeden Eintrag so, wie er in der Elementdatei stehen soll.

### adverseEventCtcae

Art des unerwünschten Ereignisses (MedDRA). Das Teil-Element adverseEventCtcaeGrade ist bereits auf oBDS 15.1 und MII gemappt und nennt dort dieses Element als Träger der Ereignisart; das Gegenstück fehlt. Der offene Punkt des Elements verlangt das MII-Mapping bereits.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | kein Mapping | oBDS 15.2 (Art) mit 15.3 (Version) ergänzen | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B29](https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art) | hoch | Art wird nur für Einzelereignisse ab Grad 3 gemeldet; MedDRA-Code 8-stellig passt direkt. |
| S02 |  | MII Onko Nebenwirkung, `AdverseEvent.event.coding:meddra` | MII KDS Onkologie 2026.0.3 | [B03](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json), [B04](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ValueSet-mii-vs-onko-nebenwirkung-art.json), [B05](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2027.0.0-ballot.1/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) | hoch | FDPG-Kriterium „Nebenwirkung“ vorhanden (B40). Ballot 2027: ValueSet nur noch CTCAE v4.03, neuer SNOMED-Slice, Extension ctcaeVersion. |
| – |  | mCODE: kein Ziel | mCODE STU4 (4.0.0) | [B33](https://hl7.org/fhir/us/mcode/STU4/artifacts.html) | – | mCODE hat kein Profil für unerwünschte Ereignisse. |

**S01 und S02 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 15 Nebenwirkungen von Strahlentherapie oder systemischer Therapie (Meldung SYST bzw. ST)
  path: '15.2 Nebenwirkungen nach CTCAE Art: SYST/Nebenwirkungen/Menge_Nebenwirkung/Nebenwirkung/Art (MedDRA_Code
    oder Bezeichnung) mit Version (15.3) und Grad (15.1)'
  notes: 'Pflichtmeldung gem. § 65c SGB V. Feldseite 15.2: https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art.
    XML-Schema oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die Landeskrebsregister geplant ab 01.04.2027),
    https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd, Nebenwirkung_Typ: Die Art wird nur für Einzelereignisse
    ab Grad 3 gemeldet (MedDRA_Code 8-stellig oder Bezeichnung als Freitext); bei Grad ≤ 2 entfällt die
    Art, gemeldet wird nur Grad_maximal2_oder_unbekannt. Die MedDRA-Codes des Elements passen ohne Umsetzung
    in MedDRA_Code. Version (15.3): 4, 4.03, 5.0, 6.0 oder Sonstige. Der Grad ist das Element adverseEventCtcaeGrade.
    Für Strahlentherapie analog ST/Nebenwirkungen.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-nebenwirkung-adverse-event
  resource: AdverseEvent
  path: AdverseEvent.event.coding:meddra
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Nebenwirkung_Adverse_Event). AdverseEvent.event 1..1
    MS; event.coding ist REQUIRED an mii-vs-onko-nebenwirkung-art gebunden, Slice coding:meddra 0..1 (System
    https://www.meddra.org). In 2026.0.3 schließt dieses ValueSet das gesamte MedDRA ein. In 2027.0.0-ballot.1
    liegt die Bindung am Slice coding:meddra und umfasst nur noch die MedDRA-Codes der CTCAE v4.03 ([MedDRA-Code entfernt]
    Pneumonia fehlt); neu sind dort der Slice coding:snomed und die Extension ctcaeVersion. Pflichtangaben
    des Profils, die andere Elemente liefern: seriousness 1..1 (Element adverseEventCtcaeGrade) und suspectEntity
    1..* (auslösende Therapie als Procedure bzw. MedicationStatement).'
```

Hinweis zur bestehenden Notiz in `value_set.notes`: Die Aussage, das ValueSet mii-vs-onko-nebenwirkung-art enthalte die MedDRA-Codes der CTCAE v4.03, gilt für 2027.0.0-ballot.1 (790 Codes; [MedDRA-Code entfernt], [MedDRA-Code entfernt] und [MedDRA-Code entfernt] enthalten, [MedDRA-Code entfernt] nicht). In der stabilen Fassung 2026.0.3 schließt das ValueSet das ganze MedDRA ein (B04). Die Notiz nennt die Ballot-Version korrekt; ein Leser kann sie trotzdem für den stabilen Stand halten.

### adverseEventCtcaeGrade

Schweregrad nach CTCAE. Beide Einträge am 2026-11-28 nachgeprüft.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| – | oBDS 15.1; MII Onko Nebenwirkung `AdverseEvent.seriousness` (2026.0.3) | keine Änderung | oBDS 3.1.0; MII KDS Onkologie 2026.0.3 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B03](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) | hoch | XSD bestätigt: Grad 3, 4, 5 je Ereignis; Grad_maximal2_oder_unbekannt K, 1, 2, U; Version inkl. 6.0. Profil bestätigt: seriousness 1..1 MS, REQUIRED mii-vs-onko-nebenwirkung-ctcae-grad. Im Ballot 2027 unverändert. |

### brainMriUnderTherapy

Datum der Schädel-MRT. Das Element trägt OPS-Codes (3-800, 3-820), aber bisher kein Mapping. Der Befund (brainMriFinding, Phase followup) ist auf MII Bildgebung gemappt und verweist in seiner Notiz auf die Bildgebungsstudie dieses Elements. Das Schwester-Element brainMriHighRisk (followup) hat ebenfalls kein Mapping.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S03 | kein Mapping | MII Prozedur, `Procedure.performed[x]` mit OPS | MII KDS Basis 2026.0.1 | [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh), [B52](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Prozedur_Prozeduren_SNOMEDCT.fsh), [B43](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-80...3-84.htm) | hoch | Prozedur ist ein Modul der FDPG-Ontologie (B40). OPS-kodierte Bildgebung liegt vor allem aus stationären Fällen vor (Annahme, nicht geprüft). Bei OPS-Kodierung verlangt das Profil zusätzlich eine SNOMED-kodierte `Procedure.category` (Invariante proc-mii-1; [B68](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/invariants/proc-mii-1.fsh), [B69](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Prozedur_OpsKategorien_SNOMEDCT.fsh)). |
| S04 |  | MII Bildgebung, `ImagingStudy.started` | MII KDS Bildgebung 2026.0.0 | [B13](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json), [B14](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsprozedur.json) | hoch | Wie ctThoraxScan und ctAbdomenFollowUp. Bildgebung ist kein FDPG-Modul. |
| – |  | oBDS: kein eigenes Feld | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd) | – | Das XSD hat kein Feld für das Datum einer einzelnen Bildgebung; 17.1 passt nur beim Restaging (siehe restagingImagingDate). |

**S03 und S04 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt. S03 hängt an E4.

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.performed[x]; Procedure.code.coding:ops (3-800, 3-820) bzw. Procedure.code.coding:sct
  notes: MII KDS Basismodul Prozedur (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1,
    MII_PR_Prozedur_Procedure). performed[x] 1..1 (dateTime oder Period); code.coding:ops REQUIRED mii-vs-prozedur-ops
    (System http://fhir.de/CodeSystem/bfarm/ops), code.coding:sct REQUIRED an Nachfahren von SNOMED CT
    71388002 Procedure. Bei OPS-Kodierung verlangt die Invariante proc-mii-1 zusätzlich eine SNOMED-CT-kodierte
    Procedure.category (bevorzugt aus dem ValueSet procedures-category-sct, hier 363679005 Imaging). Das
    ist der Weg über die OPS-Kodierung; die OPS-Codes des Elements (3-800, 3-820) sind in OPS 2027 unverändert
    vorhanden. Ob 241601008 im SNOMED-ValueSet liegt, ist nicht am Terminologieserver geprüft.
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsstudie
  resource: ImagingStudy
  path: ImagingStudy.started
  notes: MII KDS Bildgebung 2026.0.0 (MII_PR_Bildgebung_Bildgebungsstudie); ImagingStudy.started 0..1
    MS. Modalität über ImagingStudy.modality bzw. ImagingStudy.series.modality (REQUIRED DICOM CID 33,
    System http://dicom.nema.org/resources/ontology/DCM), hier MR. Das Profil beschreibt eine DICOM-Studie;
    ohne DICOM-Studie alternativ Procedure https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsprozedur
    (abgeleitet vom MII-Prozedur-Profil; Procedure.basedOn 1..* auf die Bildgebungs-Anforderung, category.coding:sct
    = 363679005, code.coding:sct REQUIRED an Nachfahren von 363679005 Imaging). Der Befund ist das Element
    brainMriFinding (DiagnosticReport).
```

### consultationModality

Kontaktform (Präsenz, Video, Telefon). Die Notiz sagt zutreffend, dass Encounter.class die SNOMED-Codes nicht aufnimmt. Sie erwähnt nicht, dass das gebundene ValueSet einen Code für virtuelle Kontakte hat.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S05 | MII Fall `Encounter.type` (Basis 2026.0.1); R4 `Encounter.class / Encounter.type` | Notiz des MII-Eintrags ergänzen: Encounter.class = VR für Video und Telefon | MII KDS Basis 2026.0.1; de.basisprofil.r4 1.6.0 | [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh), [B44](https://github.com/hl7germany/basisprofil-de-r4/blob/master/resources/input/fsh/valuesets/EncounterClassDE.fsh) | mittel | VR geprüft im Paket 1.6.0, im FSH-Quelltext (Branch master) und am Git-Tag v1.5.0 ([B70](https://github.com/hl7germany/basisprofil-de-r4/blob/v1.5.0/resources/fsh-generated/resources/ValueSet-EncounterClassDE.json)). MII Basis 2026.0.1 hängt von de.basisprofil.r4 1.5.4 ab; dort löst die Canonical auf (B02), der Inhalt wurde nicht gelesen. VR steht in 1.5.0 und in 1.6.0; für 1.5.4 ist es damit naheliegend, aber nicht am Paket bestätigt. Die Definition von VR im HL7-CodeSystem v3-ActCode nennt Telefon- und Videokonferenz als Beispiele ([B71](https://terminology.hl7.org/CodeSystem-v3-ActCode.json)). Kein Standardfeld unterscheidet Video und Telefon. |

**S05 ersetzt den ersten Eintrag** (Index 0, `fhir-mii-kds`). Der R4-Eintrag (Index 1) bleibt.

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-fall/StructureDefinition/KontaktGesundheitseinrichtung
  resource: Encounter
  path: Encounter.type; Encounter.class
  notes: 'MII KDS Modul Fall (seit 2026 im Paket de.medizininformatikinitiative.kerndatensatz.base, 2026.0.1);
    derselbe Encounter wie surveillanceVisit. Die Kontaktform als zusätzliches Encounter.type-CodeableConcept
    mit dem SNOMED-Code des Elements; das Slicing von Encounter.type ist offen, die Slices Kontaktebene
    und KontaktArt bleiben unberührt. Encounter.class (1..1) ist REQUIRED an http://fhir.de/ValueSet/EncounterClassDE
    gebunden (HL7 v3 ActCode) und nimmt die SNOMED-Codes nicht auf. Das ValueSet enthält neben AMB auch
    VR (virtual; geprüft in de.basisprofil.r4 1.5.0 und 1.6.0): Video- und Telefonkontakte lassen sich
    darüber als virtuell kennzeichnen, Präsenzkontakte als AMB. Die Unterscheidung Video/Telefon bleibt
    dem Encounter.type-Coding vorbehalten.'
```

### earlyPalliativeReferral

Boolesches Element: Anbindung an eine palliativmedizinische Mitbetreuung. Kein verwandtes Element trägt ein passendes Mapping (psychoOncologyReferral: keines; referralOrder: R4 ServiceRequest).

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S06 | kein Mapping | R4 `ServiceRequest` (generisch) | FHIR R4 (4.0.1) | [B56](https://hl7.org/fhir/R4/servicerequest.html) | mittel | Kein Feld in oBDS 3.1.0 (B26), MII KDS Onkologie 2026.0.3 (Dateiliste der Profile, B57) und mCODE STU4 (B33). |
| S07 |  | optional: MII Prozedur mit OPS 8-98h, 8-982, 8-98e als Hilfsgröße | MII KDS Basis 2026.0.1; OPS 2027 | [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh), [B41](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm) | niedrig | Belegt erfolgte stationäre Palliativbehandlung, nicht das Angebot. FDPG-abfragbar (Modul Prozedur). |
| – |  | Hospiz- und Palliativregister: kein Ziel | HOPE-Basisbogen (MDM-Portal, Fassung 2016) | [B48](https://medical-data-models.org/14645) | – | Der Bogen führt Aufnahmedatum und Vorbehandlung, kein Feld für Angebot oder Zeitpunkt der Frühintegration. Er führt auch ein ungefähres Diagnosedatum und die Art der angeforderten spezialisierten ambulanten Palliativversorgung; ableiten ließe sich daraus nur der Abstand zwischen Diagnose und Aufnahme in eine Palliativeinrichtung. Aktueller Kerndatensatz des Nationalen Hospiz- und Palliativregisters: nicht bestätigt (keine öffentliche Feldliste gefunden). |

**S06 anhängen** (Variante A, empfohlen; E3 Option a). Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: fhir-r4-base
  resource: ServiceRequest
  path: ServiceRequest.code; ServiceRequest.authoredOn; ServiceRequest.status
  notes: 'Kein spezifisches Ziel gefunden: oBDS 3.1.0 (Modul_Allgemein kennt nur Sozialdienstkontakt,
    Psychoonkologiekontakt und Studienteilnahme), MII KDS Onkologie 2026.0.3 und mCODE STU4 (4.0.0) haben
    kein Feld für das Angebot oder die Anbindung an eine Palliativversorgung. Daher generisch als Anforderung
    bzw. Zuweisung (ServiceRequest.code z. B. SNOMED CT 103735009, authoredOn = Zeitpunkt des Angebots).
    Das boolesche Element ist wahr, wenn eine solche Anforderung oder ein dokumentiertes Angebot vorliegt.
    Hilfsgröße aus Routinedaten: eine erfolgte stationäre Mitbehandlung ist über OPS 8-98h (Palliativdienst),
    8-982 und 8-98e im MII-Prozedur-Profil erkennbar; das Angebot selbst und die ambulante Palliativversorgung
    sind darüber nicht erfasst.'
```

**S07 anhängen** (Variante B, nicht empfohlen; nur bei E3 Option b, wenn Hilfsgrößen als Mapping gelten sollen).

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.code.coding:ops (8-98h, 8-982, 8-98e); Procedure.performed[x]
  notes: 'Hilfsgröße, kein direktes Ziel: MII KDS Basismodul Prozedur (Paket de.medizininformatikinitiative.kerndatensatz.base
    2026.0.1). OPS 2027: 8-98h Spezialisierte palliativmedizinische Komplexbehandlung durch einen Palliativdienst
    (8-98h.0 intern, 8-98h.1 extern), 8-982 Palliativmedizinische Komplexbehandlung, 8-98e Spezialisierte
    stationäre palliativmedizinische Komplexbehandlung. Belegt eine erfolgte stationäre palliativmedizinische
    (Mit-)Behandlung, nicht das Angebot und nicht dessen Zeitpunkt nach Diagnosestellung; ambulante Angebote
    fehlen. Bei OPS-Kodierung verlangt das Profil zusätzlich eine SNOMED-CT-kodierte Procedure.category
    (Invariante proc-mii-1).'
```

### ecogPerformanceStatusSurveillance

Spezialisiert `ecogPerformanceStatus` (followup; `related_elements`, Relation specializes). Das generalisierende Element ist auf oBDS 12.1 und MII Onko ECOG gemappt, dieses Element nicht. In der Nutzbarkeitsprüfung vom 2026-11-27 als Beispiel genannt.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S08 | kein Mapping | oBDS 12.1 in der Verlaufsmeldung | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B28](https://www.basisdatensatz.de/feld/189/allgemeiner-leistungszustand) | hoch | Pflichtfeld in Verlauf_Typ. oBDS erfasst je Meldung, nicht je Zyklus. |
| S09 |  | MII Onko ECOG, `Observation.valueCodeableConcept.coding:obds` | MII KDS Onkologie 2026.0.3 | [B06](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-ecog.json), [B51](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ConceptMap-mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc.json) | hoch | FDPG-Kriterium „ECOG“ vorhanden (B40). Integer → Code; offener Punkt zum Datentyp steht schon bei ecogPerformanceStatus. |
| S10 |  | mCODE ECOGPerformanceStatus, `Observation.valueInteger` | mCODE STU4 (4.0.0) | [B34](https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html) | hoch | mCODE verlangt LOINC 89247-1 „ECOG Performance Status score“; das Element führt 89262-0 „ECOG Performance Status [Interpretation]“. |

**S08, S09 und S10 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt. Alle drei hängen an E1.

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 12 Allgemeiner Leistungszustand (in der Verlaufsmeldung 17)
  path: '12.1 Allgemeiner Leistungszustand (XSD: Verlauf/Allgemeiner_Leistungszustand)'
  notes: 'Pflichtmeldung gem. § 65c SGB V; im XSD Pflichtfeld der Verlaufsmeldung (Verlauf_Typ). Allgemeiner_Leistungszustand_Typ:
    ECOG 0, 1, 2, 3, 4, U (unbekannt) oder Karnofsky als Prozentangabe. Feldseite 12.1: https://www.basisdatensatz.de/feld/189/allgemeiner-leistungszustand;
    XML-Namen nach https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd, oBDS 3.1.0 (XSD vom 14.10.2026;
    Annahme durch die Landeskrebsregister geplant ab 01.04.2027). Der oBDS führt den ECOG je Verlaufsmeldung,
    nicht je Therapiezyklus; die Erhebung vor jedem Zyklus geht also über die Meldepflicht hinaus. Transformation:
    Integerwert n → Code ''n''; ''U'' hat kein Integer-Pendant (siehe offene Punkte im Element ecogPerformanceStatus).'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-allgemeiner-leistungszustand-ecog
  resource: Observation
  path: 'Observation.valueCodeableConcept.coding:obds (CodeSystem https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/CodeSystem/mii-cs-onko-allgemeiner-leistungszustand-ecog:
    0, 1, 2, 3, 4, U)'
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Allgemeiner_Leistungszustand_ECOG). value[x] 1..1 nur
    CodeableConcept, valueInteger ist unzulässig; coding:obds 1..1 REQUIRED mii-vs-onko-allgemeiner-leistungszustand-ecog;
    optional coding:loinc (MII-ConceptMap mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc: 0 → LA9622-2
    bis 4 → LA9626-3, U ohne Entsprechung). Observation.code: coding:snomed 1..1 Pattern 423740007 und
    coding:loinc Pattern 89262-0 „ECOG Performance Status [Interpretation]“, also die beiden Codings des Elements. Transformation: Integerwert n
    → Code ''n''. Gleiches Ziel wie das generalisierende Element ecogPerformanceStatus; der Erhebungszeitpunkt
    (vor jedem Zyklus) steht in Observation.effective[x].'
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-ecog-performance-status
  resource: Observation (ECOGPerformanceStatus)
  path: Observation.valueInteger
  notes: mCODE STU4 (4.0.0). Observation.code = LOINC 89247-1 „ECOG Performance Status score“ (Pattern), nicht 89262-0 „ECOG Performance Status [Interpretation]“ wie im Element;
    value[x] ist valueInteger und passt zum datatype integer. Observation.interpretation ist REQUIRED
    an die LOINC-Antwortliste LL529-9 „ECOG_Performance status“ gebunden.
```

### immuneRelatedAdverseEvent

Spezialisiert adverseEventCtcae, ist aber mit SNOMED CT kodiert, nicht mit MedDRA. Das Element treatmentSideEffectOrComplication (Hausarzt-Phase), das adverseEventCtcae generalisiert, ist auf MII Diagnose gemappt (dort ohne Pfad und Notiz).

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S11 | kein Mapping | oBDS 15.2 (Bezeichnung oder MedDRA nach Umsetzung) | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B29](https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art) | mittel | Keine Kennzeichnung „immunvermittelt“ im oBDS; SNOMED nicht meldbar. |
| S12 |  | MII Onko Nebenwirkung, `AdverseEvent.event` | MII KDS Onkologie 2026.0.3 | [B03](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json), [B04](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ValueSet-mii-vs-onko-nebenwirkung-art.json), [B05](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2027.0.0-ballot.1/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) | mittel | In 2026.0.3 nur MedDRA oder Text; SNOMED-Slice erst im Ballot 2027. |
| S13 |  | MII Diagnose, `Condition.code.coding:sct` | MII KDS Basis 2026.0.1 | [B12](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Diagnose_Condition.fsh) | mittel | Nimmt die SNOMED-Codes auf, sofern sie Befund-Konzepte sind; Diagnose ist FDPG-Modul (B40). |

**S11, S12 und S13 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt. S11 hängt an E1, S12 und S13 an E5.

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 15 Nebenwirkungen von Strahlentherapie oder systemischer Therapie (Meldung SYST)
  path: '15.2 Nebenwirkungen nach CTCAE Art: SYST/Nebenwirkungen/Menge_Nebenwirkung/Nebenwirkung/Art (MedDRA_Code
    oder Bezeichnung)'
  notes: 'Pflichtmeldung gem. § 65c SGB V. XML-Schema oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die
    Landeskrebsregister geplant ab 01.04.2027), https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd, Nebenwirkung_Typ.
    Der oBDS kennt keine Kennzeichnung ''immunvermittelt'': Eine irAE wird wie jede Nebenwirkung gemeldet,
    als Einzelereignis nur ab Grad 3. Die SNOMED-Codes des Elements sind nicht meldbar; möglich sind die
    Bezeichnung als Freitext oder ein MedDRA-Code nach Umsetzung. Feldseite 15.2: https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-nebenwirkung-adverse-event
  resource: AdverseEvent
  path: AdverseEvent.event (coding:meddra bzw. text)
  notes: MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Nebenwirkung_Adverse_Event), gleiches Ziel wie adverseEventCtcae.
    AdverseEvent.event.coding ist in 2026.0.3 REQUIRED an ein reines MedDRA-ValueSet gebunden; die SNOMED-Codes
    des Elements sind dort als Coding nicht zulässig (nur MedDRA-Code oder event.text). Ab 2027.0.0-ballot.1
    gibt es den Slice event.coding:snomed (0..1), der die SNOMED-Codes aufnimmt. Die auslösende Checkpoint-Inhibitor-Therapie
    über suspectEntity (1..*), der Grad über seriousness (Element adverseEventCtcaeGrade).
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-diagnose/StructureDefinition/Diagnose
  resource: Condition
  path: Condition.code.coding:sct
  notes: MII KDS Basismodul Diagnose (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1,
    MII_PR_Diagnose_Condition), falls die irAE als Diagnose dokumentiert ist; gleiches Ziel wie das Element
    treatmentSideEffectOrComplication, das adverseEventCtcae generalisiert. code.coding:sct REQUIRED an
    SNOMED-CT-Konzepte unter 404684003 Clinical finding, 272379006 Event und 243796009 Situation with
    explicit context; daneben code.coding:icd10-gm (Version Pflicht). recordedDate 1..1. Ob alle SNOMED-Codes
    des Elements in diesem ValueSet liegen, ist nicht am Terminologieserver geprüft.
```

### laboratoryPanelSurveillance

Basislabor unter Systemtherapie. Eintrag am 2026-11-28 nachgeprüft.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| – | MII Labor `DiagnosticReport.code; .result` (2026.0.3) | keine Änderung | MII KDS Laborbefund 2026.0.3 | [B25](https://github.com/medizininformatik-initiative/kerndatensatzmodul-labor/blob/2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-labor-laborbefund.json) | hoch | Bestätigt: code.coding:loinc-labReport 1..1 = LOINC 11502-2 „Laboratory report“; category:lab-category = 26436-6 „Laboratory studies (set)“ + LAB; result 1..*; basedOn 1..*. 2026.0.3 ist die aktuelle stabile Version des Labormoduls (Registry, Abschnitt 2). |

### molecularResistanceFinding

Fünf Einträge; alle Canonicals existieren in den genannten Versionen (MolGen 2026.0.4, Genomics Reporting 3.0.0). Zwei Punkte:

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| U1 | Genomics variant; MII MolGen Variante; oBDS 23; MII MolGen Therapeutische Implikation; Genomics therapeutic-implication | Reihenfolge angleichen: oBDS und MII zuerst, dann fhir-genomics | – | docs/methodology.md §3.6 | hoch | Reine Umsortierung, kein inhaltlicher Eingriff. Die Liste beginnt bisher mit einem internationalen Ziel. |
| S14 |  | MII Onko Genetische Variante ergänzen | MII KDS Onkologie 2026.0.3 | [B09](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-genetische-variante.json) | hoch | FHIR-Gegenstück zum vorhandenen oBDS-23-Eintrag. Die FDPG-Ontologie hat im Modul Onkologie ein Kriterium „Variantenassessment“; das MolGen-Kriterium „Variante“ ist deaktiviert (B40). Die Zuordnungsdatei des Onkologie-Moduls (v5.2.2) bindet „Variantenassessment“ an MII_PR_Onko_Genetische_Variante ([B67](https://github.com/medizininformatik-initiative/fhir-ontology-generator/blob/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules/Onkologie/profile_to_query_meta_data_resolver_mapping.json)); die Ontologie baut dabei auf dem Paket onkologie 2025.1.0 auf (B66). |

**S14 anhängen.** Zielposition: direkt nach dem oBDS-Eintrag (Abschnitt 5).

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-genetische-variante
  resource: Observation
  path: Observation.interpretation:oBDS; Observation.component:gene-studied.valueCodeableConcept
  notes: 'MII KDS Onkologie 2026.0.3 (MII_PR_Onko_Genetische_Variante, abgeleitet von https://www.medizininformatik-initiative.de/fhir/ext/modul-molgen/StructureDefinition/variante).
    FHIR-Gegenstück zum oBDS-Abschnitt 23: die oBDS-Ausprägung der Variante steht in Observation.interpretation:oBDS
    (0..1, REQUIRED mii-vs-onko-genetische-variante-auspraegung); Observation.focus verweist auf den Primärtumor
    (mii-pr-onko-diagnose-primaertumor), Observation.specimen auf mii-pr-onko-specimen. Gen und Mutation
    wie in der MII-Variante (component:gene-studied, HGVS-Komponenten).'
```

### molecularRetestingCtdna

Erneute molekulare Testung (Liquid Biopsy oder Re-Biopsie). Das spezialisierende Element molecularResistanceFinding (Ergebnis) ist fünffach gemappt, die Untersuchung selbst nicht.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S15 | kein Mapping | oBDS 23 (Datum der Variante) | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd) | mittel | oBDS meldet nur Ergebnisse je Variante, nicht die Testung als solche. |
| S16 |  | MII MolGen Befundbericht, `DiagnosticReport` | MII KDS MolGen 2026.0.4 | [B18](https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-molekulargenetischer-befundbericht.json), [B19](https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-genomic-study.json) | hoch | FDPG-Kriterium „MolekulargenetischerBefundbericht“ aktiv; „MolekulargenetischeStudie“ deaktiviert (B40). |
| S17 |  | HL7 Genomics Reporting, `genomic-report` | STU3 (3.0.0) | [B37](https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-report.html), [B38](https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-study.html) | hoch | Basisprofil des MII-Befundberichts. |
| – |  | optional: mCODE GenomicsReport | mCODE STU4 (4.0.0) | [B33](https://hl7.org/fhir/us/mcode/STU4/artifacts.html) | niedrig | Nur die Existenz des Profils geprüft, Inhalt nicht gelesen; deshalb kein Vorschlag. |

**S15, S16 und S17 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 23 Genetische Variante (XSD Menge_Genetik; in den Meldungen Verlauf, Pathologie, Diagnose
    und OP)
  path: Menge_Genetik/Genetische_Variante/Datum (optional) mit Bezeichnung (23.1) und Auspraegung (23.2)
  notes: 'XML-Schema oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die Landeskrebsregister geplant ab
    01.04.2027), https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd, Menge_Genetik_Typ. Der oBDS kennt
    keine eigene Angabe, dass eine erneute Testung stattgefunden hat: Meldbar ist das Ergebnis je Variante
    mit optionalem Datum. Material (Liquid Biopsy oder Gewebe) und Anlass (Progression) sind nicht abbildbar.
    Das Ergebnis ist das Element molecularResistanceFinding.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-molgen/StructureDefinition/molekulargenetischer-befundbericht
  resource: DiagnosticReport
  path: DiagnosticReport.specimen; DiagnosticReport.issued; DiagnosticReport.result
  notes: 'MII KDS Molekulargenetischer Befundbericht 2026.0.4 (MII_PR_MolGen_MolekulargenetischerBefundbericht,
    abgeleitet von genomics-reporting genomic-report 3.0.0). Die erneute Testung erscheint als Befundbericht:
    Material (ctDNA aus Blut oder Gewebe) über DiagnosticReport.specimen (MS), Befunddatum über issued
    (MS), Ergebnisse über result:variant (Element molecularResistanceFinding). DiagnosticReport.code ist
    im Basisprofil per Pattern auf LOINC 51969-4 „Genetic analysis report“ festgelegt (dieses Coding muss enthalten sein); die Element-Codes
    (LOINC 107453-3 „Circulating tumor DNA [Interpretation] Narrative“, SNOMED 405825005, KDL PT130102) können nur als zusätzliche Codings mitgeführt werden.
    Die Durchführung selbst über https://www.medizininformatik-initiative.de/fhir/ext/modul-molgen/StructureDefinition/mii-pr-molgen-genomic-study
    (Procedure.performed[x], Procedure.code), die Anforderung über https://www.medizininformatik-initiative.de/fhir/ext/modul-molgen/StructureDefinition/anforderung-genetischer-test
    (ServiceRequest).'
- standard: fhir-genomics
  profile_or_url: http://hl7.org/fhir/uv/genomics-reporting/StructureDefinition/genomic-report
  resource: DiagnosticReport (GenomicReport)
  path: DiagnosticReport.specimen; DiagnosticReport.issued; DiagnosticReport.result
  notes: HL7 Genomics Reporting STU3 (3.0.0). DiagnosticReport.code 1..1 mit Pattern LOINC 51969-4 „Genetic analysis report“; specimen
    0..*, issued 0..1; Verweis auf die Untersuchung über die Extension http://hl7.org/fhir/uv/genomics-reporting/StructureDefinition/genomic-study-reference
    auf das Profil genomic-study (Procedure).
```

Einordnung: S15 steht in der Gruppe Näherung, weil der oBDS die Testung selbst nicht kennt und nur das Datum eines Variantenergebnisses meldbar ist. Die Erstprüfung empfiehlt S15 ohne Vorbehalt, und die Gegenprüfung hat das nicht geändert; E7 nennt nur das oBDS-Feld 17.1 und erfasst S15 nicht.

### patientReportedSymptomWeb

Wöchentliche Selbsteinschätzung. Einträge am 2026-11-28 nachgeprüft.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| – | MII PRO `QuestionnaireResponse.item` (2026.7.0); R4 QuestionnaireResponse | keine Änderung | MII KDS PRO 2026.7.0 | [B54](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-questionnaire-response.json), [B55](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-pro-ctcae-onkologisches-basisscreening.json), [Registry](https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.pros) | hoch | Canonical in 2026.7.0 vorhanden. Bestätigt: die im offenen Punkt genannten Fragebögen (PRO-CTCAE Onkologisches Basisscreening, MIDOS2) haben Status draft. Das Mapping bleibt unvollständig, bis das Instrument festgelegt ist (offener Punkt des Elements). |

### postInductionEvaluationDate

Datum der Basisevaluation. Der einzige Eintrag (MII Fall) hat weder Version noch Notiz. Die Schwester-Elemente followUpVisitDate und firstFollowUpVisitDate führen zusätzlich einen R4-Eintrag.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S18 | MII Fall `Encounter.period.start`, ohne Version | Notiz mit Paket und Version ergänzen | MII KDS Basis 2026.0.1 | [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh) | hoch | Eine der 15 Versionslücken aus der Nutzbarkeitsprüfung vom 2026-11-27. |
| S19 |  | R4 `Encounter.period.start` ergänzen | FHIR R4 (4.0.1) | [B56](https://hl7.org/fhir/R4/encounter.html) | hoch | Angleichung an followUpVisitDate. |
| S20 |  | optional: oBDS 17.1 Untersuchungsdatum Verlauf | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B32](https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf) | niedrig | 17.1 ist das Datum der Untersuchung, nicht der Visite. Nur aufnehmen, wenn Näherungen erwünscht sind. |

**S18 ersetzt den einzigen Eintrag** (Index 0, `fhir-mii-kds`), **S19 anhängen.**

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-fall/StructureDefinition/KontaktGesundheitseinrichtung
  resource: Encounter
  path: Encounter.period.start
  notes: MII KDS Basismodul Fall (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1, MII_PR_Fall_KontaktGesundheitseinrichtung).
    Das Datum der Basisevaluation ist der Beginn des Kontakts (period 0..1 MS; ob period.start Pflicht
    ist, regeln die Invarianten des Profils je nach Encounter.status). Das Profil kennzeichnet den Kontakt
    nicht als Basisevaluation; die Teilbefunde (Bildgebung, Ansprechen, körperliche Untersuchung) sind
    eigene Ressourcen mit Verweis auf diesen Encounter.
- standard: fhir-r4-base
  resource: Encounter
  path: Encounter.period.start
```

**S20 anhängen** (nicht empfohlen; nur bei E7 Option a). Zielposition: erster Eintrag, vor dem MII-Eintrag (Abschnitt 5).

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 17 Verlauf (Meldung Verlauf, XSD Verlauf_Typ)
  path: Verlauf/Untersuchungsdatum_Verlauf (17.1 Untersuchungsdatum Verlauf)
  notes: 'Näherung: 17.1 ist das taggenaue Datum der letzten Untersuchung, auf der die Einschätzung des
    Tumorstatus beruht (Feldseite https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf),
    also in der Regel das Datum der Bildgebung und nicht das der Visite. Eine Kennzeichnung als Basisevaluation
    nach Induktion gibt es im oBDS nicht. XML-Schema oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die
    Landeskrebsregister geplant ab 01.04.2027), https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd.'
```

Einordnung: S19 steht wie S22 und S29 in der Gruppe international. Es ist ein generisches FHIR-R4-Ziel neben einem nationalen Profil; die Aussage „kein Standard vorhanden“ trifft hier nicht zu.

### qolEortcQlqC30

Score der Globalskala des EORTC QLQ-C30. `value_set.notes` nennt den MII-Score-Code bereits und bittet um Prüfung. Das palliative Element qualityOfLifeScore, das dieses Element spezialisiert, ist auf dasselbe Profil gemappt.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S21 | kein Mapping | MII PRO Score-Instanz, `Observation.valueQuantity`, Code eortc-qlq-c30-ql | MII KDS PRO 2026.7.0 | [B15](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-score-instance.json), [B16](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/CodeSystem-mii-cs-pro-score-catalogue.json), [B53](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/ObservationDefinition-mii-obsdef-pro-eortc-qlq-c30-ql.json), [B17](https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-eortc-qlq-c30.json) | hoch | Datentyp decimal und Einheit {score} passen. PRO ist kein FDPG-Modul (B40). Lizenzfrage des Fragebogens bleibt offen (offener Punkt des Elements). |
| S22 |  | R4 `Observation.valueQuantity` | FHIR R4 (4.0.1) | [B56](https://hl7.org/fhir/R4/observation.html) | hoch | Wie qualityOfLifeScore, dort aber valueInteger. |
| – |  | LOINC/SNOMED für den Score | – | – | – | Die Aussage des Elements (kein LOINC-Code für QLQ-C30) wurde am 2026-11-28 nicht nachgeprüft: nicht bestätigt. |

**S21 und S22 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/StructureDefinition/mii-pr-pro-score-instance
  resource: Observation
  path: Observation.valueQuantity ({score}); Observation.code = eortc-qlq-c30-ql; Observation.derivedFrom
    -> QuestionnaireResponse
  notes: 'MII KDS PRO 2026.7.0 (MII_PR_PRO_Score_Instance). value[x] erlaubt Quantity, CodeableConcept
    oder string; der Score kommt als valueQuantity mit UCUM {score} und passt zu datatype decimal und
    unit {score} des Elements (ObservationDefinition mii-obsdef-pro-eortc-qlq-c30-ql: Einheit {score},
    2 Nachkommastellen). Observation.code aus https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/CodeSystem/mii-cs-pro-score-catalogue:
    eortc-qlq-c30-ql ''EORTC QLQ-C30 Global Health Status / Quality of Life Score''. Die Antworten als
    QuestionnaireResponse (mii-pr-pro-questionnaire-response) zum Fragebogen https://www.medizininformatik-initiative.de/fhir/ext/modul-pro/Questionnaire/mii-qst-pro-eortc-qlq-c30
    (QLQ-C30 Version 3.0, Status active, Copyright EORTC Quality of Life Group), verknüpft über derivedFrom;
    category survey (MII-Beispiel).'
- standard: fhir-r4-base
  resource: Observation
  path: Observation.valueQuantity
```

### recistResponse

Vier Einträge, am 2026-11-28 nachgeprüft: oBDS 17.2 (Wertebereich im XSD), MII Onko Verlauf 2026.0.3 (Code 396432002, focus 1..1, value extensible an mii-vs-onko-verlauf-gesamtbeurteilung, drei Komponenten), mCODE CancerDiseaseStatus (ValueSet mit vier Codes, 260415000 nicht enthalten), OMOP v5.4 (Tabellen EPISODE und EPISODE_EVENT vorhanden; die zitierte Abgrenzung von MEASUREMENT und OBSERVATION steht so auf der CDM-Seite). Der oBDS-Wertebereich V, T, K, P, D, B, R, Y, U, X stimmt mit dem XSD überein. Alles stimmt.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S23 | oBDS 17.2; MII Onko Verlauf; mCODE CancerDiseaseStatus; OMOP MEASUREMENT/EPISODE | MII MTB Response-Befund ergänzen | MII KDS Molekulares Tumorboard 2026.0.1 | [B23](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-response-befund.json), [B24](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/CodeSystem-mii-cs-mtb-response-befund-beurteilung.json) | hoch | Führt CR, PR, MR, SD, PD, NA, NYA und die Methode RECIST. Berührt den offenen Punkt des Elements (Option b: Standard-Kategoriensatz). MTB ist kein FDPG-Modul (B40). |
| – |  | bestehende Einträge | oBDS 3.1.0; MII 2026.0.3; mCODE 4.0.0; OMOP v5.4 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B07](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-verlauf.json), [B36](https://hl7.org/fhir/us/mcode/STU4/ValueSet-mcode-condition-status-trend-vs.html), [B39](https://ohdsi.github.io/CommonDataModel/cdm54.html) | hoch | keine Änderung am Inhalt. Der OMOP-Eintrag zitiert v5.4; v5.5 ist erschienen (E10). |

**S23 anhängen** (E6 Option a). Zielposition: nach dem Eintrag `mii-pr-onko-verlauf` (Abschnitt 5).

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-mtb/StructureDefinition/mii-pr-mtb-response-befund
  resource: Observation
  path: Observation.valueCodeableConcept.coding:MTB; Observation.method
  notes: 'MII KDS Molekulares Tumorboard 2026.0.1 (MII_PR_MTB_Response_Befund, abgeleitet von mii-pr-onko-verlauf).
    Nationales Profil mit RECIST-Kategorien: value[x].coding:MTB REQUIRED mii-vs-mtb-response-befund-beurteilung
    (CodeSystem https://www.medizininformatik-initiative.de/fhir/ext/modul-mtb/CodeSystem/mii-cs-mtb-response-befund-beurteilung:
    CR, PR, MR Mixed Response, SD, PD, NA Not assessable, NYA Not yet assessable); daneben coding:oBDS
    mit der oBDS-Gesamtbeurteilung. Observation.method 1..1 REQUIRED: RECIST oder RANO. Abbildung: CR→CR,
    PR→PR, SD→SD, PD→PD, NE→NA. Observation.partOf verweist auf mii-pr-mtb-systemische-therapie. Das Profil
    stammt aus dem Kontext des Molekularen Tumorboards (Follow-up einer umgesetzten Empfehlung).'
```

### restagingImagingDate

Datum der Restaging-CT. Das Element trägt OPS- und SNOMED-Codes, aber kein Mapping. Die Nachsorge-Elemente ctThoraxScan und ctAbdomenFollowUp sind auf MII Bildgebung gemappt.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S24 | kein Mapping | oBDS 17.1 Untersuchungsdatum Verlauf | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B32](https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf) | mittel | Ein Datum je Verlaufsmeldung; Modalität und Region fehlen. |
| S25 |  | MII Prozedur, `Procedure.performed[x]` mit OPS | MII KDS Basis 2026.0.1 | [B10](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh), [B52](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Prozedur_Prozeduren_SNOMEDCT.fsh), [B42](https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-20...3-26.htm) | hoch | FDPG-abfragbar (Modul Prozedur, B40). OPS vor allem stationär (Annahme, nicht geprüft). SNOMED-kodierte Kategorie ist bei OPS Pflicht (proc-mii-1, B68). |
| S26 |  | MII Bildgebung, `ImagingStudy.started` | MII KDS Bildgebung 2026.0.0 | [B13](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json), [B14](https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsprozedur.json) | hoch | Wie die Nachsorge-Elemente. |

**S24, S25 und S26 anhängen.** Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt. S24 hängt an E7, S25 an E4.

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 17 Verlauf (Meldung Verlauf, XSD Verlauf_Typ)
  path: Verlauf/Untersuchungsdatum_Verlauf (17.1 Untersuchungsdatum Verlauf)
  notes: 'Näherung: 17.1 ist das taggenaue Datum der letzten Untersuchung, auf der die Einschätzung des
    Tumorstatus beruht (Feldseite https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf).
    Beim Restaging ist das in der Regel die CT. Je Verlaufsmeldung gibt es ein Datum; Modalität und Körperregion
    werden nicht gemeldet. XML-Schema oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die Landeskrebsregister
    geplant ab 01.04.2027), https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd.'
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-prozedur/StructureDefinition/Procedure
  resource: Procedure
  path: Procedure.performed[x]; Procedure.code.coding:ops (3-222, 3-225, 3-226) bzw. Procedure.code.coding:sct
  notes: MII KDS Basismodul Prozedur (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1,
    MII_PR_Prozedur_Procedure). performed[x] 1..1 (dateTime oder Period); code.coding:ops REQUIRED mii-vs-prozedur-ops
    (System http://fhir.de/CodeSystem/bfarm/ops), code.coding:sct REQUIRED an Nachfahren von SNOMED CT
    71388002 Procedure. Bei OPS-Kodierung verlangt die Invariante proc-mii-1 zusätzlich eine SNOMED-CT-kodierte
    Procedure.category (bevorzugt aus dem ValueSet procedures-category-sct, hier 363679005 Imaging). Je
    Körperregion eine Procedure. Das ist der Weg über die OPS-Kodierung; die OPS-Codes des Elements (3-222,
    3-225, 3-226) sind in OPS 2027 unverändert vorhanden. Ob die SNOMED-Codes des Elements im ValueSet
    liegen, ist nicht am Terminologieserver geprüft.
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsstudie
  resource: ImagingStudy
  path: ImagingStudy.started
  notes: MII KDS Bildgebung 2026.0.0 (MII_PR_Bildgebung_Bildgebungsstudie); ImagingStudy.started 0..1
    MS. Modalität über ImagingStudy.modality bzw. ImagingStudy.series.modality (REQUIRED DICOM CID 33,
    System http://dicom.nema.org/resources/ontology/DCM), hier CT; Körperregion über ImagingStudy.series.bodySite.
    Das Profil beschreibt eine DICOM-Studie; ohne DICOM-Studie alternativ Procedure https://www.medizininformatik-initiative.de/fhir/ext/modul-bildgebung/StructureDefinition/mii-pr-bildgebung-bildgebungsprozedur
    (abgeleitet vom MII-Prozedur-Profil; Procedure.basedOn 1..* auf die Bildgebungs-Anforderung, code.coding:sct
    REQUIRED an Nachfahren von 363679005 Imaging). Gleiches Ziel wie die Nachsorge-Elemente ctThoraxScan
    und ctAbdomenFollowUp.
```

### structuredSurveillancePlan

Boolesches Element (Plan vorhanden). Spezialisiert structuredFollowUpPlan. Beide sind nur auf R4 CarePlan gemappt, aber mit verschiedenen Pfaden: hier `CarePlan.category`, dort `CarePlan.intent='plan'`.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S27 | R4 `CarePlan.category`, ohne Notiz | Pfad und Notiz angleichen | FHIR R4 (4.0.1) | `elements/follow-up/structuredFollowUpPlan.yaml:29`; [B56](https://hl7.org/fhir/R4/careplan.html) | mittel | Kein nationales Profil gefunden; MII Onko 2026.0.3 kennt als CarePlan nur die Tumorkonferenz (Dateiliste der Profile, B57). Die Angleichung betrifft auch das generalisierende Element structuredFollowUpPlan (Teilpaket follow-up). |

**S27 ersetzt den einzigen Eintrag** (Index 0, `fhir-r4-base`).

```yaml
- standard: fhir-r4-base
  resource: CarePlan
  path: CarePlan.category; CarePlan.intent = plan; CarePlan.status
  notes: 'Kein nationales Profil für einen strukturierten Verlaufsplan gefunden: MII KDS Onkologie 2026.0.3
    führt als CarePlan nur die Tumorkonferenz (mii-pr-onko-tumorkonferenz), oBDS 3.1.0 hat kein Feld.
    Das boolesche Element ist wahr, wenn ein CarePlan mit passender category (z. B. SNOMED CT 736252007
    Cancer care plan) vorliegt. Pfad gemeinsam mit dem generalisierenden Element structuredFollowUpPlan
    festlegen (dort CarePlan.intent=''plan'').'
```

Einordnung: S27 steht in der Gruppe formale Korrektur, weil ein bestehender Eintrag berichtigt wird. Der erste Satz der neuen Notiz hält zugleich fest, dass kein nationales Profil gefunden wurde (Muster aus E8 Option a). Den Pfad legt die Maintainer:in zusammen mit dem generalisierenden Element structuredFollowUpPlan fest; das gehört zum Teilpaket follow-up.

### surveillanceVisit

Datum der Verlaufskontroll-Visite. Der einzige Eintrag (MII Fall) hat weder Version noch Notiz; consultationModality nennt für denselben Encounter die Version 2026.0.1.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S28 | MII Fall `Encounter.period.start`, ohne Version | Notiz mit Paket und Version ergänzen | MII KDS Basis 2026.0.1 | [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh) | hoch | Eine der 15 Versionslücken aus der Nutzbarkeitsprüfung vom 2026-11-27. Fall ist FDPG-Modul (B40). |
| S29 |  | R4 `Encounter.period.start` ergänzen | FHIR R4 (4.0.1) | [B56](https://hl7.org/fhir/R4/encounter.html) | hoch | Angleichung an followUpVisitDate. |
| – |  | optional: ISiK Kontakt | ISiK 6.0.0 | [Registry](https://packages.simplifier.net/de.gematik.isik) | niedrig | ISiKKontaktGesundheitseinrichtung liegt im Paket 6.0.0; Inhalt nicht geprüft. Kein Visiten-Element des Katalogs ist bisher auf ISiK gemappt, deshalb kein Vorschlag. |

**S28 ersetzt den einzigen Eintrag** (Index 0, `fhir-mii-kds`), **S29 anhängen.**

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/core/modul-fall/StructureDefinition/KontaktGesundheitseinrichtung
  resource: Encounter
  path: Encounter.period.start
  notes: MII KDS Basismodul Fall (Paket de.medizininformatikinitiative.kerndatensatz.base 2026.0.1, MII_PR_Fall_KontaktGesundheitseinrichtung).
    Der Visitentermin ist der Beginn des Kontakts (period 0..1 MS; ob period.start Pflicht ist, regeln
    die Invarianten des Profils je nach Encounter.status). Encounter.class REQUIRED http://fhir.de/ValueSet/EncounterClassDE
    (z. B. AMB). Die Kontaktform ist das Element consultationModality; Anamnese, Untersuchungsbefund und
    Nebenwirkungen sind eigene Ressourcen mit Verweis auf diesen Encounter.
- standard: fhir-r4-base
  resource: Encounter
  path: Encounter.period.start
```

### systemicTherapyRegimen

Zwei MII-Einträge (Medikation und Regime), am 2026-11-28 nachgeprüft und stimmig: partOf 1..*, usedCode extensible an die Protokoll-Liste, Intention 1..1, performedPeriod.start 1..1; ATC-Slices atcClassDe und atcClassEn im MII-Medikationsprofil 2026.0.1 (B50). Es fehlt das oBDS-Mapping, obwohl das generalisierende Element cancerTreatmentHistory (Hausarzt-Phase) den oBDS-Abschnitt 16 führt. In der Nutzbarkeitsprüfung vom 2026-11-27 als Beispiel genannt.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S30 | MII Onko Systemische Therapie Medikation; MII Onko Systemische Therapie (2026.0.3) | oBDS 16 (Substanz, Protokoll, Therapieart) ergänzen | oBDS 3.1.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B30](https://www.basisdatensatz.de/feld/213/systemische-therapie-substanz), [B31](https://www.basisdatensatz.de/feld/211/systemische-therapie-protokoll) | hoch | ATC-Code mit Version meldbar. FDPG-Kriterium „Systemtherapie“ vorhanden (B40). |
| S31 |  | mCODE CancerRelatedMedicationAdministration ergänzen | mCODE STU4 (4.0.0) | [B35](https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-cancer-related-medication-administration.html) | mittel | Bindung an ein VSAC-ValueSet, Inhalt nicht eingesehen. |
| – |  | bestehende Einträge | MII KDS Onkologie 2026.0.3 | [B08](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-systemische-therapie.json), [B50](https://github.com/medizininformatik-initiative/kerndatensatzmodul-medikation/blob/v2026.0.1/input/fsh/profiles/Profile-MedicationStatement.fsh) | hoch | keine Änderung |

**S30 und S31 anhängen.** Zielposition: S30 als erster Eintrag vor den MII-Einträgen, S31 am Ende (Abschnitt 5).

```yaml
- standard: obds
  profile_or_url: https://www.basisdatensatz.de/basisdatensatz
  resource: 16 Systemische Therapie (Meldung SYST, XSD SYST_Typ)
  path: 'SYST/Menge_Substanz/Substanz (16.6: Bezeichnung oder ATC/Code mit ATC/Version); SYST/Protokoll
    (16.4); SYST/Therapieart (16.3); SYST/Beginn (16.5); SYST/Ende (16.8)'
  notes: 'Pflichtmeldung gem. § 65c SGB V (Meldeanlass behandlungsbeginn bzw. behandlungsende). XML-Schema
    oBDS 3.1.0 (XSD vom 14.10.2026; Annahme durch die Landeskrebsregister geplant ab 01.04.2027), https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd.
    Je Substanz ein Eintrag, entweder als Bezeichnung (Freitext) oder als ATC-Code der 5. Ebene mit ATC-Version
    (Jahr); die ATC-Codes des Elements passen ohne Umsetzung. Protokoll ist optionaler Freitext (übliche
    Abkürzung des Protokollnamens). Therapieart (Pflicht): CH, HO, IM, ZS, CI, CZ, CIZ, IZ, SZ, AS, WS,
    WW, SO; das Element führt sie nicht (siehe offener Punkt ''Repräsentation Regime''). Weitere Pflichtangaben
    der Meldung, die das Element nicht trägt: Intention (16.1), Stellung zur operativen Therapie (16.2),
    Beginn (16.5), Nebenwirkungen. Feldseiten: https://www.basisdatensatz.de/feld/213/systemische-therapie-substanz,
    https://www.basisdatensatz.de/feld/211/systemische-therapie-protokoll.'
- standard: mcode
  profile_or_url: http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-cancer-related-medication-administration
  resource: MedicationAdministration (CancerRelatedMedicationAdministration)
  path: MedicationAdministration.medication[x]
  notes: mCODE STU4 (4.0.0). Je Substanz eine Ressource; medication[x] 1..1 ist extensible an das VSAC-ValueSet
    'Medication Clinical Drug' (http://cts.nlm.nih.gov/fhir/ValueSet/2.16.840.1.113762.1.4.1010.4) gebunden,
    dessen Inhalt nicht eingesehen wurde; ob ATC-Codes der Bindung genügen, ist offen. effective[x] 1..1;
    Therapieintention über die Extension http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-procedure-intent
    (Slice treatmentIntent). Für Verordnungen analog http://hl7.org/fhir/us/mcode/StructureDefinition/mcode-cancer-related-medication-request.
    Ein Profil für das Regime als Ganzes hat mCODE STU4 nicht.
```

### therapyLineNumber

Nummer der Systemtherapielinie. `value_set.notes` sagt, es gebe keinen Standard-Elementcode. Für die Zielstrukturen gilt das nur teilweise.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S32 | kein Mapping | MII MTB, Extension Therapielinie an der systemischen Vortherapie | MII KDS Molekulares Tumorboard 2026.0.1 | [B20](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-ex-mtb-leitlinie-dokumentation.json), [B21](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-systemische-vortherapie.json), [B22](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-lm-mtb.json) | mittel | Gilt laut Extension und logischem Modell für Vortherapien (0 bis 9; nur als Text, keine Invariante), nicht für die laufende Linie. Dieselbe Extension hängt an der Vortherapie in der Behandlungsepisode ([B72](https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-behandlungsepisode.json)). MTB ist kein FDPG-Modul (B40). |
| S33 |  | OMOP `EPISODE.episode_number` | OMOP CDM v5.4 (v5.5 gleichlautend) | [B39](https://ohdsi.github.io/CommonDataModel/cdm54.html), [B61](https://ohdsi.github.io/CommonDataModel/cdm55.html) | mittel | Ordnungszahl einer Episode, kein eigenes Merkmal. |
| – |  | oBDS, MII Onkologie, mCODE: kein Feld | oBDS 3.1.0; MII Onko 2026.0.3 und 2027.0.0-ballot.1; mCODE 4.0.0 | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B08](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-systemische-therapie.json), [B57](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources), [B58](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2027.0.0-ballot.1/fsh-generated/resources), [B33](https://hl7.org/fhir/us/mcode/STU4/artifacts.html) | – | XSD-Suche nach „Therapielinie“: 0 Treffer. Profil Systemische Therapie und Dateilisten des Onko-Moduls (stabil und Ballot): kein Feld. mCODE-Artefaktliste: kein Profil. |

**S32 und S33 anhängen** (E2 Option a). Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: fhir-mii-kds
  profile_or_url: https://www.medizininformatik-initiative.de/fhir/ext/modul-mtb/StructureDefinition/mii-pr-mtb-systemische-vortherapie
  resource: Procedure
  path: Procedure.extension:Leitlinie.extension:Therapielinie.valueUnsignedInt
  notes: MII KDS Molekulares Tumorboard 2026.0.1 (MII_PR_MTB_Systemische_Vortherapie, abgeleitet von mii-pr-onko-systemische-therapie).
    Die Therapielinie steht in der Extension https://www.medizininformatik-initiative.de/fhir/ext/modul-mtb/StructureDefinition/mii-ex-mtb-leitlinie-dokumentation
    (Slice Procedure.extension:Leitlinie 0..1 MS; Sub-Extension Therapielinie 0..1 MS, unsignedInt). Dieselbe
    Extension hängt im Profil mii-pr-mtb-behandlungsepisode an ClinicalImpression.supportingInfo:Vortherapie.
    Extension und logisches Modell des Moduls beschreiben das Feld als Therapielinie der Vortherapie mit
    Wertebereich 0 bis 9 (nur als Text, keine Invariante); es gilt für Vortherapien im Kontext des Molekularen
    Tumorboards, nicht allgemein für die laufende Linie. Kein Feld für die Therapielinie in oBDS 3.1.0,
    MII KDS Onkologie 2026.0.3 und mCODE STU4 (4.0.0).
- standard: omop-cdm
  profile_or_url: https://ohdsi.github.io/CommonDataModel/cdm54.html
  resource: EPISODE
  path: EPISODE.episode_number
  notes: 'OMOP CDM v5.4: episode_number gibt die Reihenfolge aufeinanderfolgender Episoden an; die Spezifikation
    nennt Therapielinien ausdrücklich als Beispiel. Die Liniennummer ist damit die Ordnungszahl einer
    Behandlungs-Episode (episode_concept_id aus der Domain Episode), kein eigenes Merkmal. Concept-IDs
    nicht gegen Athena verifiziert. In CDM v5.5 (https://ohdsi.github.io/CommonDataModel/cdm55.html) ist
    das Feld wortgleich beschrieben.'
```

Einordnung: S32 steht in der Gruppe spezifisches Ziel, weil das Feld eine Therapielinie trägt. Es gilt aber nur für Vortherapien im Kontext des Molekularen Tumorboards; für die laufende Linie gibt es kein Standardfeld (Abschnitt 7). S33 zitiert OMOP CDM v5.4 wie der bestehende Eintrag von recistResponse; bei E10 Option b werden beide zusammen umgestellt.

### weightChangePercent

Relativer Gewichtsverlust in Prozent. Das verwandte Element bodyMassIndex (Hausarzt-Phase) ist auf das R4-Vitalzeichen-Profil BMI gemappt. Für den prozentualen Verlust gibt es kein solches Profil.

| ID | bisher | Vorschlag | Standard/Version | Beleg | Sicherheit | Hinweis |
| --- | --- | --- | --- | --- | --- | --- |
| S34 | kein Mapping | R4 `Observation.valueQuantity` in %, abgeleitet aus Körpergewicht-Observations | FHIR R4 (4.0.1) | [B56](https://hl7.org/fhir/R4/observation.html), [B45](https://simplifier.net/packages/de.basisprofil.r4/1.6.0/files/package/structuredefinition-observation-de-vitalsign-koerpergewicht.json), [B46](https://simplifier.net/packages/de.gematik.isik/6.0.0/files/package/structuredefinition-isikkoerpergewicht.json), [B47](https://simplifier.net/packages/kbv.basis/1.10.0/files/package/structuredefinition-kbv-pr-base-observation-body-weight.json) | mittel | Körpergewicht-Profile existieren (FHIR R4, fhir.de, ISiK, KBV), ein Profil für die relative Änderung nicht. Der offene Punkt zur Vorzeichenkonvention bleibt. |

**S34 anhängen** (E8 Option a). Das Element hat bisher keinen Block `standard_mappings`; er wird direkt nach `value_set` angelegt.

```yaml
- standard: fhir-r4-base
  resource: Observation
  path: Observation.valueQuantity (UCUM %); Observation.code; Observation.derivedFrom -> Körpergewicht
  notes: 'Kein Profil für den relativen Gewichtsverlust gefunden in oBDS 3.1.0, MII KDS (Onkologie 2026.0.3,
    Basis 2026.0.1, PRO 2026.7.0), ISiK 6.0.0 und mCODE STU4 (4.0.0); KBV-Basisprofile nicht vollständig
    geprüft. Daher generische Observation mit Observation.code = SNOMED CT 248349002 und valueQuantity
    in % (system http://unitsofmeasure.org, code %). Der Wert ist abgeleitet: Ausgangs- und aktuelles
    Gewicht als Körpergewicht-Observations (LOINC 29463-7 „Body weight“) über derivedFrom verknüpfen. Profile dafür:
    http://hl7.org/fhir/StructureDefinition/bodyweight (FHIR R4), http://fhir.de/StructureDefinition/observation-de-vitalsign-koerpergewicht
    (de.basisprofil.r4 1.6.0), https://gematik.de/fhir/isik/StructureDefinition/ISiKKoerpergewicht (ISiK
    6.0.0), https://fhir.kbv.de/StructureDefinition/KBV_PR_Base_Observation_Body_Weight (kbv.basis 1.10.0).'
```

## 5 Reihenfolge der Einträge nach Übernahme

Die Konvention lautet: nationale Ziele zuerst, dann internationale (`docs/methodology.md` §3.6). Das Schema und die Skripte unter `scripts/` prüfen die Reihenfolge nicht. „Anhängen“ setzt einen neuen Eintrag ans Ende. Bei Elementen ohne bisherigen Block ergibt die Reihenfolge der IDs bereits die Zielreihenfolge. Bei den folgenden Elementen gehört der neue Eintrag an eine andere Stelle. Die Zahlen sind die bisherigen Indizes (ab 0).

| Element | Bisherige Einträge | Zielreihenfolge | Vorgabe der Prüfung |
| --- | --- | --- | --- |
| molecularResistanceFinding | 0 Genomics Variant; 1 MII MolGen Variante; 2 oBDS 23; 3 MII MolGen Therapeutische Implikation; 4 Genomics Therapeutic Implication | mit U1: 2 → S14 → 1 → 3 → 0 → 4. Ohne U1: 0 → 1 → 2 → S14 → 3 → 4 | S14 direkt nach dem oBDS-Eintrag; U1 stellt oBDS und MII vor `fhir-genomics` |
| recistResponse | 0 oBDS 17.2; 1 MII Onkologie Verlauf; 2 mCODE; 3 OMOP | 0 → 1 → S23 → 2 → 3 | S23 nach dem Eintrag `mii-pr-onko-verlauf` |
| systemicTherapyRegimen | 0 MII Onkologie Medikation; 1 MII Onkologie Systemische Therapie | S30 → 0 → 1 → S31 | oBDS als erster Eintrag vor den MII-Einträgen, mCODE danach |
| postInductionEvaluationDate | 0 MII Fall | S18 (ersetzt 0) → S19. Nur falls S20 übernommen wird: S20 → S18 → S19 | S20 als erster Eintrag vor dem MII-Eintrag |

Bei molecularResistanceFinding legt die Prüfung die Folge der MII-Einträge untereinander nicht fest. Die Zielreihenfolge oben setzt S14 direkt hinter den oBDS-Eintrag und lässt die übrigen MII-Einträge in ihrer bisherigen Folge.

Die Indexangaben gelten für den Stand vom 2026-11-28. Bei der Umsetzung je Element zuerst ersetzen, dann anhängen, zuletzt die Reihenfolge herstellen. So bleibt jeder Index gültig.

## 6 Auffällige bestehende Mappings

Kein bestehender Eintrag der Phase ist inhaltlich falsch. Ein Eintrag zitiert eine überholte Fassung (Nr. 9). Auffällig sind:

| Nr. | Element | Fundstelle | Befund | Beleg | Vorschlag |
| --- | --- | --- | --- | --- | --- |
| 1 | surveillanceVisit | `elements/surveillance/surveillanceVisit.yaml:29-33` | MII-Mapping ohne Version und ohne Notiz | Auszählung der `notes`; [B11](https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh) | S28 |
| 2 | postInductionEvaluationDate | `elements/surveillance/postInductionEvaluationDate.yaml:22-26` | MII-Mapping ohne Version und ohne Notiz | wie Nr. 1 | S18 |
| 3 | structuredSurveillancePlan | `elements/surveillance/structuredSurveillancePlan.yaml:25-28` | Pfad `CarePlan.category`; das generalisierende Element nutzt `CarePlan.intent='plan'` | `elements/follow-up/structuredFollowUpPlan.yaml:29` | S27 |
| 4 | molecularResistanceFinding | `elements/surveillance/molecularResistanceFinding.yaml:34` | Liste beginnt mit `fhir-genomics`; Konvention: nationale Ziele zuerst | docs/methodology.md §3.6 | U1 |
| 5 | systemicTherapyRegimen | `elements/surveillance/systemicTherapyRegimen.yaml:54-63` | oBDS-Abschnitt 16 fehlt, obwohl ATC-Code und Protokoll meldbar sind | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd), [B30](https://www.basisdatensatz.de/feld/213/systemische-therapie-substanz) | S30 |
| 6 | consultationModality | `elements/surveillance/consultationModality.yaml:36-37` | Notiz nennt für Encounter.class nur AMB; das ValueSet hat auch VR (virtual) | [B44](https://github.com/hl7germany/basisprofil-de-r4/blob/master/resources/input/fsh/valuesets/EncounterClassDE.fsh) | S05 |
| 7 | adverseEventCtcae | `value_set.notes` und `issues` | Die Aussage, das ValueSet enthalte nur die CTCAE-v4.03-Codes, trifft auf den Ballot 2027 zu; in 2026.0.3 umfasst es das ganze MedDRA. Kein Fehler, aber leicht misszuverstehen. | [B04](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ValueSet-mii-vs-onko-nebenwirkung-art.json), [B05](https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2027.0.0-ballot.1/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json) | keiner; Hinweis |
| 8 | alle oBDS-Einträge | `notes` | Feldseiten sind mit `https://basisdatensatz.de/...` zitiert; der Server leitet auf `https://www.basisdatensatz.de/...` um (HTTP 301). Die Links funktionieren. | [B26](https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd) | keiner |
| 9 | recistResponse | OMOP-Eintrag (`standard: omop-cdm`) | Zitiert OMOP CDM v5.4; die OHDSI-Seite führt v5.5 als aktuelle Version. Die zitierte Abgrenzung von MEASUREMENT und OBSERVATION und die Tabellen EPISODE und EPISODE_EVENT stehen auch in v5.5. Kein Fehler, aber nicht mehr die aktuelle Fassung. | [B60](https://ohdsi.github.io/CommonDataModel/), [B61](https://ohdsi.github.io/CommonDataModel/cdm55.html) | E10 |
| 10 | alle oBDS-Einträge mit dem Zusatz „Pflichtmeldung gem. § 65c SGB V“ | `notes` (z. B. recistResponse, adverseEventCtcaeGrade) | Verkürzt: § 65c SGB V regelt die klinischen Krebsregister; die Meldepflicht ist laut Absatz 6 „landesrechtlich vorgesehen“. Betrifft den ganzen Katalog, nicht nur diese Phase. | [B59](https://www.gesetze-im-internet.de/sgb_5/__65c.html) | E9 |

Drei `fhir-r4-base`-Einträge haben keine Notiz (consultationModality, patientReportedSymptomWeb, structuredSurveillancePlan). Das Schema verlangt keine; die Version ergibt sich aus dem Standard-Kürzel (R4). Mit S27 erhält der Eintrag von structuredSurveillancePlan eine Notiz.

**MII-Mappings ohne Version.** Zwei der elf MII-Einträge der Phase nennen keine Version: der einzige Eintrag von surveillanceVisit und der einzige von postInductionEvaluationDate (beide Profil KontaktGesundheitseinrichtung). S28 und S18 ergänzen Paket `de.medizininformatikinitiative.kerndatensatz.base` 2026.0.1 in `notes`. Die übrigen 9 MII-Einträge nennen eine Version: Onkologie 2026.0.3 (4 Einträge), MolGen 2026.0.4 (2), Basis 2026.0.1 (1), Laborbefund 2026.0.3 (1), PRO 2026.7.0 (1). Alle sind die aktuell stabilen Versionen (Registry, Abschnitt 2).

## 7 Kein Standard vorhanden

- **weightChangePercent.** Kein Feld und kein Profil für den relativen Gewichtsverlust in oBDS 3.1.0 (XSD-Suche „Gewicht“: 0 Treffer), MII KDS Onkologie 2026.0.3, Basis 2026.0.1 und PRO 2026.7.0 (Dateilisten der Module), ISiK 6.0.0 (nur Körpergewicht) und mCODE STU4. KBV-Basisprofile: nur das Körpergewicht-Profil geprüft.
- **earlyPalliativeReferral.** Kein Feld für Angebot oder Anbindung an Palliativversorgung in oBDS 3.1.0 (Modul_Allgemein: nur Sozialdienst, Psychoonkologie, Studienteilnahme), MII KDS Onkologie 2026.0.3 und mCODE STU4. Der HOPE-Basisbogen (Fassung im MDM-Portal von 2016) hat kein solches Feld. Aktuelle Feldliste des Nationalen Hospiz- und Palliativregisters: nicht bestätigt. OPS 8-98h, 8-982 und 8-98e belegen nur erfolgte stationäre Behandlung.
- **therapyLineNumber.** Kein Feld in oBDS 3.1.0, MII KDS Onkologie (2026.0.3 und 2027.0.0-ballot.1) und mCODE STU4. Nur das MII-Modul Molekulares Tumorboard führt eine Therapielinie, und zwar für Vortherapien.
- **structuredSurveillancePlan.** Kein nationales Profil für einen strukturierten Verlaufsplan; nur R4 CarePlan.
- **consultationModality.** Kein Standardfeld unterscheidet Video und Telefon. Encounter.class kennt nur „virtuell“.
- **adverseEventCtcae, immuneRelatedAdverseEvent, qolEortcQlqC30, restagingImagingDate, brainMriUnderTherapy, weightChangePercent in mCODE.** mCODE STU4 hat dafür keine Profile (Artefaktliste, B33).
- **KBV MIO.** Auf der Startseite von mio.kbv.de ist kein MIO für Onkologie, Tumordokumentation oder Palliativversorgung genannt (B49). Die vollständige MIO-Liste wurde nicht geprüft: nicht bestätigt.
- **HL7 IPS und SDC.** Nicht eigens geprüft. Das MII-PRO-Modul baut laut bestehender Notiz in patientReportedSymptomWeb auf SDC auf.

Vorschlag zur Dokumentation: Die Lücke bei therapyLineNumber, weightChangePercent und earlyPalliativeReferral steht in den Vorschlägen S06, S32 und S34 jeweils im ersten Satz der `notes`. So ist sie im Katalog sichtbar, ohne dass ein neues Schemafeld nötig ist. Ob stattdessen ein eigenes Feld für „geprüft, kein Standard“ kommt, ist eine Schema-Entscheidung (E8, Abschnitt 8).

## 8 Entscheidungen für die Maintainer:in

„Empfehlung“ ist die Empfehlung aus Erstprüfung und Gegenprüfung. Hängt ein Vorschlag an mehreren Entscheidungen, steht er in jeder betroffenen Zeile.

| Nr. | Frage | Optionen | Empfehlung | Betrifft |
| --- | --- | --- | --- | --- |
| E1 | Sollen spezialisierende Elemente die Mappings ihres Ziels erben, oder werden sie kopiert? | (a) kopieren und anpassen; (b) im Build als geerbt ausgeben; (c) beides | (a) für diese Phase. Die Ziele weichen im Detail ab (ECOG nur Verlaufsmeldung; irAE mit SNOMED statt MedDRA). Die Regel zu (b) getrennt festlegen. | S08–S13 |
| E2 | therapyLineNumber: MTB-Extension und OMOP als Mapping aufnehmen? | (a) beide aufnehmen, Lücke in `notes` benennen; (b) nur die Lücke vermerken; (c) nichts ändern | (a) | S32, S33 |
| E3 | earlyPalliativeReferral: Wie mit dem fehlenden Standard umgehen? | (a) nur R4 ServiceRequest mit OPS-Hinweis in `notes`; (b) zusätzlich OPS-Hilfsgröße als eigenes MII-Mapping; (c) kein Mapping | (a). Hilfsgrößen als Mapping würden die Zählung „hat Standard-Mapping“ verfälschen. | S06, S07 |
| E4 | Bildgebungsdaten: zusätzlich zu MII Bildgebung auch auf MII Prozedur (OPS) mappen? | (a) ja, in surveillance und followup; (b) nur surveillance; (c) nein | (a). Nur das Prozedur-Modul ist im FDPG abfragbar. | S03, S25; dazu die Bildgebungselemente der Phase followup (nicht Teil dieses Papiers) |
| E5 | immuneRelatedAdverseEvent: welches MII-Ziel? | (a) AdverseEvent und Condition; (b) nur AdverseEvent; (c) nur Condition | (a). AdverseEvent ist das Onko-Ziel, nimmt die SNOMED-Codes aber erst ab 2027 auf. | S12, S13 |
| E6 | recistResponse: MTB-Response-Befund aufnehmen? | (a) als weiteres Mapping; (b) zusätzlich als Kandidat für den Wertebereich im offenen Punkt; (c) nein | (a) jetzt, (b) bei der Entscheidung des offenen Punkts. | S23 |
| E7 | Näherungen aufnehmen (oBDS 17.1 für restagingImagingDate und postInductionEvaluationDate)? | (a) beide; (b) nur restagingImagingDate; (c) keine | (b). Beim Restaging ist 17.1 das Datum der Bildgebung; bei der Basisevaluation nicht das der Visite. | S20, S24 |
| E8 | Wie wird „geprüft, kein Standard“ festgehalten? | (a) erster Satz in `notes` des generischen Mappings; (b) Eintrag in `issues`; (c) neues Schemafeld mit Prüfdatum | (a) kurzfristig; (c) zusammen mit den Feldern `package` und `version` aus der Nutzbarkeitsprüfung vom 2026-11-27 entscheiden. | S06, S32, S34; S27 folgt demselben Muster |
| E9 | Zusatz „Pflichtmeldung gem. § 65c SGB V“ in den oBDS-Einträgen: beibehalten oder umformulieren? | (a) Wortlaut belassen; (b) im ganzen Katalog und in docs/methodology.md §3.6 umformulieren, z. B. „Meldung an das Krebsregister nach Landesrecht; klinische Krebsregister nach § 65c SGB V“; (c) erst juristisch prüfen lassen | (b), Wortlaut vorher von einer fachkundigen Person bestätigen lassen. Bis dahin bleiben die Vorschläge beim bisherigen Wortlaut. | S01, S08, S11, S30; dazu alle bestehenden oBDS-Einträge mit diesem Zusatz |
| E10 | OMOP CDM: auf v5.5 umstellen? | (a) v5.4 beibehalten, v5.5 nur vermerken; (b) v5.5 freigeben und alle OMOP-Einträge gemeinsam umstellen; (c) nichts tun | (b) in einem eigenen Schritt. Bis dahin zitiert der neue Eintrag von therapyLineNumber v5.4 wie der bestehende Eintrag von recistResponse. | S33; dazu der bestehende OMOP-Eintrag von recistResponse (Index 3) |

## 9 Folgen bei Übernahme und offene Risiken

### Folgen bei Übernahme

- **Audit-Log (Regel 3).** Jede übernommene Änderung braucht einen Eintrag in `docs/audit-log.md` (Element-ID, Änderungstyp Mapping, Quelle, Begründung, Datum) und einen Eintrag in `provenance.history` bzw. `provenance.verification` des Elements.
- **Glossar (Regel 5).** Begriffe aus den Vorschlägen, die in `GLOSSARY.md` fehlen (Suche am Arbeitsstand vom 2026-11-28): MTB bzw. Molekulares Tumorboard (MII-Modul), RANO, OMOP EPISODE, Palliativdienst bzw. OPS 8-98h, ImagingStudy, GenomicStudy, VR (virtueller Kontakt), UCUM, VSAC. Die letzten beiden hat die Aufbereitung ergänzt.
- **YAML.** Ein neuer Block `standard_mappings` steht direkt nach `value_set`; so steht er in allen 81 Elementen, die den Block haben. Alle 112 Elementdateien entsprechen der Ausgabe von PyYAML mit `allow_unicode=True`, `sort_keys=False`, `width=100`. Die Ausschnitte in Abschnitt 4 sind in diesem Stil.
- **Generierte Sichten.** Nach Änderungen validieren (`python scripts/validate.py`) und den Katalog neu erzeugen (`python scripts/build-catalog.py`). Es ändern sich `catalog/data-dictionary.csv` und `.md`, `docs/phases-overview.md` und, soweit im Arbeitsstand vorhanden, `catalog/mappings.csv` und `catalog/statistics.md`. `docs/phases-overview.md` nennt für die Phase bisher „10 mit mindestens einem Standard-Mapping und 10 ohne“; mit den empfohlenen Vorschlägen werden daraus 20 und 0.
- **Doku-Konsistenz (Regel 4).** Zähler und Verweise in `README.md`, `docs/methodology.md`, `docs/phases-overview.md` und `docs/audit-log.md` nach der Übernahme abgleichen.
- **Andere Phasen (nicht Teil dieses Papiers).** Dieselben Lücken bestehen bei brainMriHighRisk (followup, kein Mapping), structuredFollowUpPlan (Pfad), followUpVisitDate (MII Fall ohne Version; firstFollowUpVisitDate nennt 2026.0.1 bereits in seiner Notiz) sowie treatmentSideEffectOrComplication (MII Diagnose ohne Version, Pfad und Notiz). Die Nachsorge-Bildgebungselemente sind nur auf MII Bildgebung gemappt, nicht auf MII Prozedur mit OPS.
- **Ballot 2027.** Nach dem Release von MII KDS 2027.0.0 die Einträge zu Nebenwirkungen neu prüfen (ValueSet, SNOMED-Slice, Extension ctcaeVersion). Das betrifft S02, S12 und den bestehenden Eintrag von adverseEventCtcaeGrade.
- **OMOP CDM v5.5 (Regel 2).** Eine neue Fassung wird nur nach Zustimmung aufgenommen. Bei Zustimmung den bestehenden OMOP-Eintrag von recistResponse und S33 zusammen umstellen (URL `cdm55.html`) und die OMOP-Einträge anderer Phasen mitprüfen. Die Unterschiede zwischen v5.4 und v5.5 hat die Gegenprüfung nur für die hier zitierten Stellen gelesen.

### Offene Risiken

- **Keine fachliche Prüfung.** Alle Angaben stammen von KI-Sub-Agenten. Keine Person hat Inhalte oder Belege geprüft.
- **Terminologie.** Ob die SNOMED-Codes der Elemente in den ECL-definierten MII-ValueSets liegen, ist nicht am Terminologieserver geprüft (betrifft S03, S13, S25).
- **de.basisprofil.r4 1.5.4.** MII Basis 2026.0.1 hängt von dieser Version ab. Der Inhalt des ValueSets EncounterClassDE wurde dort nicht gelesen; VR steht in 1.5.0 und in 1.6.0 (betrifft S05).
- **Nicht gelesene Inhalte.** VSAC-ValueSet „Medication Clinical Drug“ (S31) sowie die Profile ISiKKontaktGesundheitseinrichtung, mCODE GenomicsReport und KBV Body Weight. Für die ersten beiden Profile gibt es deshalb keinen Vorschlag.
- **Ungeprüfte Annahme.** „OPS-kodierte Bildgebung liegt vor allem aus stationären Fällen vor“ (S03, S25).
- **qolEortcQlqC30.** Die Aussage des Elements, es gebe keinen LOINC-Code für den QLQ-C30, wurde nicht nachgeprüft.
- **Register und MIO.** Die aktuelle Feldliste des Nationalen Hospiz- und Palliativregisters und die vollständige MIO-Liste der KBV sind nicht bestätigt.
- **OMOP.** Concept-IDs sind nicht gegen Athena geprüft. Die Unterschiede zwischen CDM v5.4 und v5.5 außerhalb der zitierten Stellen wurden nicht gelesen (S33).
- **§ 65c SGB V.** Nur der Bundestext wurde gelesen; die Landeskrebsregistergesetze nicht. Der Zusatz „Pflichtmeldung gem. § 65c SGB V“ ist verkürzt. S01, S08, S11 und S30 behalten ihn, damit der Katalog einheitlich bleibt (E9). Das ist keine Rechtsberatung.
- **FDPG.** Die Hinweise beziehen sich auf die Modulliste und die Kriterien-Dateien der Kohortenontologie. Sie sagen nicht, ob ein Standort die Daten liefert. Version v5.2.2 ist als Vorabversion markiert; das Onkologie-Modul der Ontologie baut auf dem Paket onkologie 2025.1.0 auf.
- **Näherungen.** S15 und S24 bilden das Element nur näherungsweise ab; das steht in der jeweiligen Notiz. Beide Elemente erhalten daneben ein spezifisches Ziel (S16, S25, S26). S07 und S20 sind Näherungen ohne Empfehlung. Würde S07 allein übernommen, zählte earlyPalliativeReferral als „hat Standard-Mapping“, obwohl nur eine Hilfsgröße vorliegt.
- **Einordnung in Gruppen.** Die Gruppen stammen aus der Aufbereitung. Grenzfälle sind in Abschnitt 4 benannt (S15, S19, S27, S32).
- **Arbeitsstand.** Die Blöcke `standard_mappings` der Phase waren am Ende der Prüfung zwischen Commit `fda8c99` und Arbeitsstand unverändert. Ändert sich ein Block vor der Umsetzung, sind Index und Dublettenprüfung zu wiederholen.

## 10 Belege

Abruf jeweils am 2026-11-28.

| Nr. | Quelle | URL |
| --- | --- | --- |
| B01 | Paket-Registry (Versionslisten, dist-tag latest); je Paket eigene Adresse, im Text als „Registry“ verlinkt | https://packages.simplifier.net/de.medizininformatikinitiative.kerndatensatz.onkologie |
| B02 | Canonical-Auflösung je Paket@Version (302 auf die Paketdatei = vorhanden; 200 ohne Weiterleitung = nicht vorhanden) | https://simplifier.net/resolve?scope=de.medizininformatikinitiative.kerndatensatz.onkologie@2026.0.3&canonical=https://www.medizininformatik-initiative.de/fhir/ext/modul-onko/StructureDefinition/mii-pr-onko-nebenwirkung-adverse-event |
| B03 | MII Onkologie 2026.0.3, Profil Nebenwirkung (AdverseEvent) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json |
| B04 | MII Onkologie 2026.0.3, ValueSet Nebenwirkung Art | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ValueSet-mii-vs-onko-nebenwirkung-art.json |
| B05 | MII Onkologie 2027.0.0-ballot.1, Profil Nebenwirkung | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2027.0.0-ballot.1/fsh-generated/resources/StructureDefinition-mii-pr-onko-nebenwirkung-adverse-event.json |
| B06 | MII Onkologie 2026.0.3, Profil ECOG | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-allgemeiner-leistungszustand-ecog.json |
| B07 | MII Onkologie 2026.0.3, Profil Verlauf | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-verlauf.json |
| B08 | MII Onkologie 2026.0.3, Profil Systemische Therapie | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-systemische-therapie.json |
| B09 | MII Onkologie 2026.0.3, Profil Genetische Variante | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-onko-genetische-variante.json |
| B10 | MII Basis 2026.0.1, Profil Prozedur (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Prozedur_Procedure.fsh |
| B11 | MII Basis 2026.0.1, Profil Fall/Kontakt (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Fall_KontaktGesundheitseinrichtung.fsh |
| B12 | MII Basis 2026.0.1, Profil Diagnose (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/profiles/MII_PR_Diagnose_Condition.fsh |
| B13 | MII Bildgebung 2026.0.0, Profil Bildgebungsstudie | https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsstudie.json |
| B14 | MII Bildgebung 2026.0.0, Profil Bildgebungsprozedur | https://github.com/medizininformatik-initiative/kerndatensatz-bildgebung/blob/v2026.0.0/fsh-generated/resources/StructureDefinition-mii-pr-bildgebung-bildgebungsprozedur.json |
| B15 | MII PRO 2026.7.0, Profil Score-Instanz | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-score-instance.json |
| B16 | MII PRO 2026.7.0, Score-Katalog (CodeSystem) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/CodeSystem-mii-cs-pro-score-catalogue.json |
| B17 | MII PRO 2026.7.0, Fragebogen EORTC QLQ-C30 | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-eortc-qlq-c30.json |
| B18 | MII MolGen 2026.0.4, Profil Molekulargenetischer Befundbericht | https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-molekulargenetischer-befundbericht.json |
| B19 | MII MolGen 2026.0.4, Profil Genomic Study | https://github.com/medizininformatik-initiative/kerndatensatzmodul-GenetischeTests/blob/v2026.0.4/fsh-generated/resources/StructureDefinition-mii-pr-molgen-genomic-study.json |
| B20 | MII MTB 2026.0.1, Extension Leitlinie-Dokumentation (Therapielinie) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-ex-mtb-leitlinie-dokumentation.json |
| B21 | MII MTB 2026.0.1, Profil Systemische Vortherapie | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-systemische-vortherapie.json |
| B22 | MII MTB 2026.0.1, Logisches Modell | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-lm-mtb.json |
| B23 | MII MTB 2026.0.1, Profil Response-Befund | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-response-befund.json |
| B24 | MII MTB 2026.0.1, CodeSystem Response-Beurteilung | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/CodeSystem-mii-cs-mtb-response-befund-beurteilung.json |
| B25 | MII Labor 2026.0.3, Profil Laborbefund | https://github.com/medizininformatik-initiative/kerndatensatzmodul-labor/blob/2026.0.3/fsh-generated/resources/StructureDefinition-mii-pr-labor-laborbefund.json |
| B26 | oBDS XML-Schema 3.1.0 | https://www.basisdatensatz.de/xml/oBDS_v3.1.0.xsd |
| B27 | oBDS, Versionsübersicht der XML-Schnittstelle | https://www.basisdatensatz.de/xml |
| B28 | oBDS Feld 12.1 Allgemeiner Leistungszustand | https://www.basisdatensatz.de/feld/189/allgemeiner-leistungszustand |
| B29 | oBDS Feld 15.2 Nebenwirkungen nach CTCAE Art | https://www.basisdatensatz.de/feld/206/nebenwirkungen-nach-ctcae-art |
| B30 | oBDS Feld 16.6 Systemische Therapie Substanz | https://www.basisdatensatz.de/feld/213/systemische-therapie-substanz |
| B31 | oBDS Feld 16.4 Systemische Therapie Protokoll | https://www.basisdatensatz.de/feld/211/systemische-therapie-protokoll |
| B32 | oBDS Feld 17.1 Untersuchungsdatum Verlauf | https://www.basisdatensatz.de/feld/219/untersuchungsdatum-verlauf |
| B33 | mCODE STU4, Artefaktliste | https://hl7.org/fhir/us/mcode/STU4/artifacts.html |
| B34 | mCODE STU4, Profil ECOG Performance Status | https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-ecog-performance-status.html |
| B35 | mCODE STU4, Profil Cancer-Related Medication Administration | https://hl7.org/fhir/us/mcode/STU4/StructureDefinition-mcode-cancer-related-medication-administration.html |
| B36 | mCODE STU4, ValueSet Condition Status Trend | https://hl7.org/fhir/us/mcode/STU4/ValueSet-mcode-condition-status-trend-vs.html |
| B37 | HL7 Genomics Reporting STU3, Profil Genomic Report | https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-report.html |
| B38 | HL7 Genomics Reporting STU3, Profil Genomic Study | https://hl7.org/fhir/uv/genomics-reporting/STU3/StructureDefinition-genomic-study.html |
| B39 | OMOP CDM v5.4, Tabelle EPISODE | https://ohdsi.github.io/CommonDataModel/cdm54.html |
| B40 | FDPG-Kohortenontologie, Module (Release v5.2.2 vom 2026-11-17) | https://github.com/medizininformatik-initiative/fhir-ontology-generator/tree/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules |
| B41 | BfArM OPS 2027, Kodes 8-97 bis 8-98 | https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-8-97...8-98.htm |
| B42 | BfArM OPS 2027, Kodes 3-20 bis 3-26 (CT) | https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-20...3-26.htm |
| B43 | BfArM OPS 2027, Kodes 3-80 bis 3-84 (MRT) | https://klassifikationen.bfarm.de/ops/kode-suche/htmlops2027/block-3-80...3-84.htm |
| B44 | Deutsche Basisprofile, ValueSet EncounterClassDE (FSH, Branch master) | https://github.com/hl7germany/basisprofil-de-r4/blob/master/resources/input/fsh/valuesets/EncounterClassDE.fsh |
| B45 | Deutsche Basisprofile 1.6.0, Profil Körpergewicht | https://simplifier.net/packages/de.basisprofil.r4/1.6.0/files/package/structuredefinition-observation-de-vitalsign-koerpergewicht.json |
| B46 | ISiK 6.0.0, Profil ISiKKoerpergewicht | https://simplifier.net/packages/de.gematik.isik/6.0.0/files/package/structuredefinition-isikkoerpergewicht.json |
| B47 | KBV-Basis 1.10.0, Profil Body Weight | https://simplifier.net/packages/kbv.basis/1.10.0/files/package/structuredefinition-kbv-pr-base-observation-body-weight.json |
| B48 | HOPE-Basisbogen im MDM-Portal (Modell 14645, hochgeladen 2016) | https://medical-data-models.org/14645 |
| B49 | KBV MIO, Startseite | https://mio.kbv.de/ |
| B50 | MII Medikation 2026.0.1, Profil MedicationStatement (FSH) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-medikation/blob/v2026.0.1/input/fsh/profiles/Profile-MedicationStatement.fsh |
| B51 | MII Onkologie 2026.0.3, CodeSystem und ConceptMap ECOG | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/blob/v2026.0.3/fsh-generated/resources/ConceptMap-mii-cm-onko-allgemeiner-leistungszustand-ecog-loinc.json |
| B52 | MII Basis 2026.0.1, ValueSets SNOMED für Prozedur und Diagnose (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Prozedur_Prozeduren_SNOMEDCT.fsh |
| B53 | MII PRO 2026.7.0, ObservationDefinition QLQ-C30 Globalskala | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/ObservationDefinition-mii-obsdef-pro-eortc-qlq-c30-ql.json |
| B54 | MII PRO 2026.7.0, Profil QuestionnaireResponse | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/StructureDefinition-mii-pr-pro-questionnaire-response.json |
| B55 | MII PRO 2026.7.0, Fragebogen PRO-CTCAE Onkologisches Basisscreening (Status draft; MIDOS2 analog unter Questionnaire-mii-qst-pro-midos-midos2.json) | https://github.com/medizininformatik-initiative/kerndatensatzmodul-proms/blob/v2026.7.0/fsh-generated/resources/Questionnaire-mii-qst-pro-pro-ctcae-onkologisches-basisscreening.json |
| B56 | FHIR R4 (4.0.1), Ressourcen ServiceRequest, Encounter, Observation, CarePlan (je eigene Seite, im Text verlinkt) | https://hl7.org/fhir/R4/servicerequest.html |
| B57 | MII Onkologie 2026.0.3, Dateiliste der Ressourcen | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2026.0.3/fsh-generated/resources |
| B58 | MII Onkologie 2027.0.0-ballot.1, Dateiliste der Ressourcen | https://github.com/medizininformatik-initiative/kerndatensatzmodul-onkologie/tree/v2027.0.0-ballot.1/fsh-generated/resources |
| B59 | § 65c SGB V Klinische Krebsregister (Gesetze im Internet) | https://www.gesetze-im-internet.de/sgb_5/__65c.html |
| B60 | OHDSI, Startseite der CDM-Dokumentation (nennt v5.5 als aktuelle Version) | https://ohdsi.github.io/CommonDataModel/ |
| B61 | OMOP CDM v5.5, Tabelle EPISODE | https://ohdsi.github.io/CommonDataModel/cdm55.html |
| B62 | OHDSI CommonDataModel, Releases (v5.5.0 vom 2026-08-25) | https://github.com/OHDSI/CommonDataModel/releases |
| B63 | HL7 mCODE, Versionsliste | https://hl7.org/fhir/us/mcode/package-list.json |
| B64 | HL7 Genomics Reporting, Versionsliste | https://hl7.org/fhir/uv/genomics-reporting/package-list.json |
| B65 | FDPG-Kohortenontologie, Releases (v5.2.2 als Vorabversion markiert; v5.2.1 vom 2026-11-12) | https://github.com/medizininformatik-initiative/fhir-ontology-generator/releases |
| B66 | FDPG-Kohortenontologie v5.2.2, Modul Onkologie, benötigte Pakete | https://github.com/medizininformatik-initiative/fhir-ontology-generator/blob/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules/Onkologie/required_packages.json |
| B67 | FDPG-Kohortenontologie v5.2.2, Modul Onkologie, Zuordnung Profil zu Kriterium | https://github.com/medizininformatik-initiative/fhir-ontology-generator/blob/v5.2.2/projects/fdpg-ontology/input/cohort_selection_ontology/modules/Onkologie/profile_to_query_meta_data_resolver_mapping.json |
| B68 | MII Basis 2026.0.1, Invariante proc-mii-1 (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/invariants/proc-mii-1.fsh |
| B69 | MII Basis 2026.0.1, ValueSet OPS-Kategorien SNOMED CT (FSH) | https://github.com/medizininformatik-initiative/kerndatensatz-basis/blob/v2026.0.1/input/fsh/valuesets/MII_VS_Prozedur_OpsKategorien_SNOMEDCT.fsh |
| B70 | Deutsche Basisprofile, ValueSet EncounterClassDE am Git-Tag v1.5.0 | https://github.com/hl7germany/basisprofil-de-r4/blob/v1.5.0/resources/fsh-generated/resources/ValueSet-EncounterClassDE.json |
| B71 | HL7 Terminology (THO 7.5.0), CodeSystem v3-ActCode, Definition von VR | https://terminology.hl7.org/CodeSystem-v3-ActCode.json |
| B72 | MII MTB 2026.0.1, Profil Behandlungsepisode | https://github.com/medizininformatik-initiative/kerndatensatzmodul-molekulares-tumorboard/blob/v2026.0.1/fsh-generated/resources/StructureDefinition-mii-pr-mtb-behandlungsepisode.json |
| B73 | oBDS, Feldliste (Feldnummern 12.1, 15.1–15.3, 16.1–16.8, 17.1–17.5, 23.1–23.2) | https://www.basisdatensatz.de/basisdatensatz |

Ergänzende Angaben zu den Belegen:

- **B03–B25, B50–B53:** Dateien am Versions-Tag des jeweiligen MII-Repositorys, gelesen über die GitHub-API. Die Paketversion steht im Feld `version` der Ressource bzw. in `sushi-config.yaml`.
- **B26:** HTTP-Kopf der Datei: zuletzt geändert 2026-10-22. Die Versionsseite B27 nennt als Stand des Schemas den 2026-10-14; das Attribut `version` im Schema lautet „3.1.0 vom 14.10.2026“.
- **B33–B38:** Erstprüfung: Inhalt über ein Abruf-Werkzeug mit Zusammenfassung gelesen; Existenz der Canonicals zusätzlich über B02 geprüft. Gegenprüfung: Profile und ValueSet als JSON von hl7.org gelesen (z. B. `.../STU4/StructureDefinition-mcode-ecog-performance-status.json`), Artefaktliste B33 als HTML.
- **B44:** Der Inhalt des ValueSets wurde zusätzlich im FHIR-Paket `de.basisprofil.r4` 1.6.0 gelesen (Datei `ValueSet-EncounterClassDE.json`): AMB, IMP, PRENC, VR, SS, HH. Am Git-Tag v1.5.0 (B70) stehen dieselben sechs Codes.
- **B45–B47:** Existenz der Canonical über B02 geprüft. ISiKKoerpergewicht und das fhir.de-Profil wurden zusätzlich im jeweiligen FHIR-Paket gelesen. LOINC 29463-7 „Body weight“ steht im fhir.de-Profil; ISiKKoerpergewicht ist davon abgeleitet. Das KBV-Profil wurde nur auf Existenz geprüft.
- **B56:** Die Seiten wurden nur auf Erreichbarkeit geprüft. Die genannten Elemente (z. B. ServiceRequest.authoredOn, Encounter.period, Observation.derivedFrom, CarePlan.intent) wurden im FHIR-Paket `hl7.fhir.r4.core` 4.0.1 gelesen.
- **B57, B58:** Dateilisten über die GitHub-API am Tag gelesen und nach Stichwörtern durchsucht (B57: u. a. Linie, Palliativ, Gewicht; B58: Linie).
- **B59–B73:** Belege der Gegenprüfung. B66–B70 und B72 sind Dateien am genannten Versions-Tag. B71 wurde zusätzlich im FHIR-Paket `hl7.terminology.r4` 7.5.0 gelesen.

## 11 Änderungen der Gegenprüfung

Gegenprüfung am 2026-11-28 durch einen zweiten KI-Sub-Agenten, ohne fachliche Prüfung durch Menschen. Im Repository wurde nichts geändert.

**Vorgehen.** Alle Beleg-Adressen neu abgerufen (70 Adressen der Erstfassung, alle erreichbar). MII-Profile, ValueSets, ConceptMaps und FSH-Dateien am Versions-Tag als Rohdatei gelesen und Kardinalitäten, Bindungen und Pattern ausgelesen. oBDS-XSD 3.1.0, Feldliste und fünf Feldseiten gelesen. mCODE- und Genomics-Reporting-Profile als JSON von hl7.org gelesen. Paket-Registry je Paket abgefragt, 37 Canonicals gegen Paket und Version aufgelöst (dazu eine erfundene als Gegenprobe). Repo-Angaben mit eigenem Skript am Commit `fda8c99` ausgezählt (nur lesend). Alle YAML-Ausschnitte erneut gegen das Teilschema geprüft.

### Korrigiert oder ergänzt

| Nr. | Stelle | Erstfassung | Nach der Gegenprüfung | Beleg |
| --- | --- | --- | --- | --- |
| 1 | Kurzfassung, Abschnitt 2, Abschnitt 6 Nr. 9, Abschnitt 9, E10 | „Keine der zitierten stabilen Versionen ist überholt“; OMOP CDM: neuere Fassung „nicht geprüft“ | OMOP CDM v5.5 ist die aktuelle Version (Release 2026-08-25). recistResponse zitiert v5.4. `episode_number` und die zitierte Abgrenzung von MEASUREMENT und OBSERVATION stehen wortgleich in v5.5. | B60, B61, B62 |
| 2 | Abschnitt 9 (andere Phasen) | firstFollowUpVisitDate als MII-Mapping ohne Version genannt | Falsch für dieses Element: Seine Notiz nennt das Paket base 2026.0.1. Die Lücke besteht nur bei followUpVisitDate. | `elements/follow-up/firstFollowUpVisitDate.yaml`, Block `standard_mappings` (Commit `fda8c99`) |
| 3 | therapyLineNumber (S32), YAML-Ausschnitt und Tabelle | `resource: Extension (…)`, `profile_or_url` = Extension | `resource: Procedure`, `profile_or_url` = Profil Systemische Vortherapie; die Extension-Adresse steht in `notes`. Grund: Der Pfad beginnt bei Procedure, und Extension ist kein FHIR-Ressourcentyp (die Nutzbarkeitsprüfung vom 2026-11-27 schlägt vor, `resource` künftig gegen die Ressourcentypen zu prüfen). Ergänzt: zweite Verwendung der Extension in der Behandlungsepisode; „0 bis 9“ steht nur als Text im Profil. | B20, B21, B22, B72 |
| 4 | molecularRetestingCtdna (S16, S17) | `DiagnosticReport.code` „festgelegt“, Element-Codes „nicht vorgesehen“ | Es ist ein Pattern: LOINC 51969-4 „Genetic analysis report“ muss enthalten sein, weitere Codings sind formal zulässig. | B37 (JSON der Profilseite) |
| 5 | brainMriUnderTherapy (S03), restagingImagingDate (S25), earlyPalliativeReferral (S07) | Pflichtangabe des MII-Prozedur-Profils fehlte | Bei OPS-Kodierung muss `Procedure.category` SNOMED-kodiert vorliegen (Invariante proc-mii-1). In `notes` und Tabellen ergänzt. | B68, B69 |
| 6 | postInductionEvaluationDate (S18–S20), YAML-Ausschnitte | ein Block, der den optionalen oBDS-Eintrag enthält | zwei Blöcke: Ersatz (MII, R4) und optionaler oBDS-Eintrag. Grund: Die Empfehlung zu E7 rät von diesem oBDS-Eintrag ab; so wird er nicht versehentlich übernommen. Der Text der Einträge ist unverändert. | – |
| 7 | consultationModality (S05) | VR in de.basisprofil.r4 1.5.4 „nicht bestätigt“ | VR steht schon am Git-Tag v1.5.0 und in 1.6.0. 1.5.4 selbst ist weiter nicht am Inhalt gelesen. Ergänzt: Die Definition von VR nennt Telefon- und Videokonferenz. | B70, B71 |
| 8 | molecularResistanceFinding (S14) | Bezug zwischen FDPG-Kriterium „Variantenassessment“ und dem Onko-Profil „nicht geprüft“ | Belegt: Die Zuordnungsdatei bindet das Kriterium an MII_PR_Onko_Genetische_Variante. | B67 |
| 9 | Abschnitt 2, Zeile FDPG | v5.2.2 ohne Einschränkung | v5.2.2 ist auf GitHub als Vorabversion markiert; letzte reguläre Version v5.2.1 (2026-11-12). Das Modul Onkologie baut auf onkologie 2025.1.0 auf. | B65, B66 |
| 10 | Abschnitt 1 (Grenzen), Abschnitt 6 Nr. 10, E9 | Zusatz „Pflichtmeldung gem. § 65c SGB V“ nicht an der Rechtsquelle geprüft | Gesetzestext gelesen: Die Meldung ist „landesrechtlich vorgesehen“ (Absatz 6). Der Zusatz ist verkürzt und betrifft den ganzen Katalog. | B59 |
| 11 | Kurzfassung (Versionen) | Release 2027.0.0 „noch nicht als `latest` geführt“ | Genauer: In der Registry gibt es für keines der sieben MII-Pakete eine stabile Version 2027.0.0. | B01 und Registry-Adressen |
| 12 | immuneRelatedAdverseEvent, qolEortcQlqC30, structuredSurveillancePlan (Fließtext) | Beziehungen ungenau benannt („Schwester-Element“, „generalisierendes Element“) | An `related_elements` angeglichen: treatmentSideEffectOrComplication generalisiert adverseEventCtcae; qualityOfLifeScore spezialisiert qolEortcQlqC30; structuredFollowUpPlan ist das generalisierende Element. | `related_elements` der genannten Elemente (Commit `fda8c99`) |
| 13 | earlyPalliativeReferral, Zeile zum HOPE-Basisbogen | – | Ergänzt: Der Bogen führt auch ein ungefähres Diagnosedatum und die Art der angeforderten SAPV. Die Kernaussage bleibt. | B48 |
| 14 | Abschnitt 1 (Grenzen), Belege B33–B38 | Kardinalitäten von hl7.org nicht am JSON geprüft | Am JSON bestätigt (mCODE ECOG, Medication Administration, Disease Status, ValueSet Condition Status Trend; Genomics Report, Variant, Therapeutic Implication). | B34–B38 |
| 15 | Abschnitt 6 Nr. 6 | Zeile 36 | Zeilen 36-37 („z. B. AMB“ steht in Zeile 37). | `elements/surveillance/consultationModality.yaml` |

### Bestätigt ohne Änderung

- Repo: 10 Elemente ohne Mapping, 21 Einträge in 10 Elementen (14 mit Profil-URL, 3 oBDS, 1 OMOP, 3 generisch), alle Zeilenangaben in Abschnitt 6, die Glossar-Lücken, die Übereinstimmung der Mapping-Blöcke zwischen Arbeitsstand und Commit.
- oBDS 3.1.0: Nebenwirkung_Typ, Allgemeiner_Leistungszustand (Pflicht in Diagnose und Verlauf), SYST_Typ, Menge_Genetik (Diagnose, Pathologie, OP, Verlauf), Modul_Allgemein, Wertebereich der Gesamtbeurteilung, Suche nach „Therapielinie“ und „Gewicht“ ohne Treffer, Veröffentlichung 2026-10-14 und Annahme ab 2027-04-01.
- MII KDS: alle in den Vorschlägen genannten Kardinalitäten, Bindungen und Pattern der Profile Nebenwirkung (2026.0.3 und 2027.0.0-ballot.1), ECOG, Verlauf, Systemische Therapie, Genetische Variante, Prozedur, Diagnose, Fall, Bildgebungsstudie, Bildgebungsprozedur, PRO Score-Instanz, MolGen Befundbericht und Genomic Study, MTB Leitlinie-Dokumentation, Vortherapie und Response-Befund, Laborbefund. Das ValueSet Nebenwirkung-Art: ganzes MedDRA in 2026.0.3, 790 Codes im Ballot.
- mCODE STU4, Genomics Reporting STU3, OMOP `episode_number`, FDPG-Module und -Kriterien, OPS 2027, HOPE-Bogen, Paket-Registry, Canonical-Auflösung.

Was nach der Gegenprüfung offen blieb, steht in Abschnitt 9 unter „Offene Risiken“.
