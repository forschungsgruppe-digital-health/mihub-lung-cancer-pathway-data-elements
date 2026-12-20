# Quellen-Extraktion 09-ng3: zusätzliche Entwürfe nach der Gesamtprüfung – Psychoonkologie und Selbsthilfe (followup)

- **Datum:** 2026-12-04
- **Auftrag:** Neue Entwürfe: jetzt entwerfen; Entscheidungen 2026-12-04 (`10-gesamtpruefung/01-entscheidungen.md`, Abschnitt „Zusätzliche Entwürfe“; Fragen ergaenzungen-1, -3, -21, -22)
- **KI-Unterstützung:** Claude Code (Opus 5.5) mit KI-Sub-Agenten; nicht fachlich geprüft
- **Status:** Entwurf, keine Aufnahme ohne Freigabe je Element
- **Ablage:** `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/<name>.yaml`

## Überblick

Alle fünf beauftragten Elemente sind als Entwurf der Phase `followup` angelegt (Version 0.1.0, ID `v0.1`). Grundlage sind die Kandidaten in `kandidaten.json` (alle Batch 10), die Abschnitte zu `distressThermometerScore` und `psychoOncologyReferral` in `e1.md`, zu `psychoOncologyContact` und `rehabilitationAndSocialCounselling` in `e2.md`, die Zeilen E1, E3, E21 und E22 in `10-gesamtpruefung/ergaenzungen.md` und die Kopien dieser Bestandselemente unter `entwuerfe/ergaenzungen/`.

| Element | Frage | Pflichtgrundlage | sensibel |
| --- | --- | --- | --- |
| `psychosocialDistressScreening` | ergaenzungen-1 (a) | S3 PSO QI 3, DKG-Kennzahl 5, EB 1.4.2 | ja |
| `psychoOncologySupportInformation` | ergaenzungen-3 (a) | S3 PSO QI 1 | nein |
| `psychoOncologicalDiagnosticInterview` | ergaenzungen-21 (a) | S3 PSO QI 4 | ja |
| `psychosocialCounsellingOffer` | ergaenzungen-21 (a) | S3 PSO QI 6 | ja |
| `selfHelpGroupInformation` | ergaenzungen-22 (a) | S3 PSO QI 2 | nein |

Angewandte Regeln aus den Entscheidungen:

- **Zuschnitt (Grundsatzregel):** Instrument (Screening), Status mit Datum (Angebot, Durchführung), anbietende Stelle (Beratung) und Empfänger:in (Selbsthilfe) sind Komponenten im Element, keine eigenen Elemente.
- **Angebots-Muster:** Status über die SNOMED-Kontextqualifier 410527000 Offered, 443390004 Declined, 410530007 Not offered (beim diagnostischen Gespräch zusätzlich 385658003 Done), wie in `nutritionalCounsellingOffer`. Datum je Ereignis über `ServiceRequest.authoredOn` bzw. `Procedure.performed[x]`.
- **Information mit Datum:** `psychoOncologySupportInformation` und `selfHelpGroupInformation` als `dateTime` 0..* mit dem Maßnahmen-Code (Muster wie `immuneRelatedAdverseEventEducation`).
- **G2:** `psychosocialDistressScreening` ist Sammelelement und trägt `hasPart` auf `distressThermometerScore` (Bestand, v0.2). Der Gegenverweis `isPartOf` steht in der Kopie unter `entwuerfe/ergaenzungen/follow-up/` (parallel zur Erstfassung gesetzt; Stand der Gegenprüfung).
- **G1:** Alle fünf Angaben gelten laut Quelle bzw. Konsolidierung ab der Diagnose. Nach r4-10 werden G1-Elemente weiterer Phasen erst bei deren Bearbeitung angelegt; jedes Element trägt dazu einen offenen Punkt. Ein Fall besteht schon (Gegenprüfung): Das durchgeführte diagnostische Gespräch steht auch in `psychoOncologyContact` (primarycare, Wert 371585000); die Kopie dort verweist mit „Gleiche Angabe in Phase followup“ auf `psychoOncologicalDiagnosticInterview`, der Entwurf trägt jetzt den Gegenhinweis „Gleiche Angabe in Phase primarycare“. Für die übrigen vier Elemente hält kein Element einer anderen Phase dieselbe Angabe.
- **Zitatregel:** `quote` nur wörtlich aus `kandidaten.json`; alle Fundstellen stammen aus der S3-LL Psychoonkologie, der S3-LL Lungenkarzinom und den DKG-Dokumenten, für die Zitate zulässig sind.
- **Fundstellen ohne umgesetzte Angabe:** keine; jede Fundstelle stützt die im Element umgesetzte Angabe. Der Bezug von Empf. 8.77 (Kapitel Stadium IV) ist als offener Punkt vermerkt.
- **Quellen außerhalb des Schema-Enums:** S3-LL Psychoonkologie 2.1 und DKG-Dokumente als `andere`, der volle Name im Feld `version`. Qualitätsindikatoren tragen den Grad ihrer Referenz-Empfehlung (EK), Art in eckigen Klammern im Feld `section`.
- **Web-Recherche:** Die Seite des Leitlinienprogramms Onkologie nennt am 2026-12-04 weiterhin Version 2.1 der S3-LL Psychoonkologie als aktuell; keine neuere Fassung angekündigt.

## Elemente

### psychosocialDistressScreening

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Screening auf psychosoziale Belastung (Instrument, Ergebnis) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/psychosocialDistressScreening.yaml` |
| ID | `mihub.lung.followup.psychosocialDistressScreening.v0.1` |
| Phase · Datentyp · Kardinalität | followup · CodeableConcept · 0..* (Kategorie `assessment`) |
| Codings | `snomed-ct\|58351000087105\|Assessment of signs of psychological distress`<br>`snomed-ct\|263654008\|Abnormal`<br>`snomed-ct\|17621005\|Normal`<br>`snomed-ct\|273524006\|Hospital anxiety and depression scale`<br>`snomed-ct\|704501007\|Generalized Anxiety Disorder 7 item scale`<br>`loinc\|44249-1\|PHQ-9 quick depression assessment panel [Reported.PHQ]` |
| Bindung | extensible · mapped |
| Mappings | fhir-r4-base: Observation (code, valueCodeableConcept, method = Instrument, component = Rohwert anderer Instrumente, effectiveDateTime, hasMember); kein oBDS-Feld, kein Profil in MII KDS Onkologie 2026.0.3 oder mCODE STU4 |
| Fundstellen / Zitate | 6 / 6<br>S3-LL Psychoonkologie 2.1: Empf. 7.3 mit QI 3 (EK; Kap. 7.2, S. 50; QI 3 Tab. 12, S. 170) – Zitat<br>DKG-Datenblatt Lunge J2.1: Kennzahl 5 – Zitat<br>DKG-Erhebungsbogen J2: EB 1.4.2 – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 7.2 (EK; S. 50) – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 7.4 (A, 1b; Kap. 7.3.1, S. 52) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 11 (Verweis; S. 469) – Zitat |
| Pflichtgrundlage | S3 PSO QI 3; DKG-Kennzahl 5; DKG EB 1.4.2 |
| Beziehungen | hasPart → `mihub.lung.followup.distressThermometerScore.v0.2` |
| Offene Punkte | G2 (Gegenverweis `isPartOf` in der Kopie von `distressThermometerScore` gesetzt)<br>QI 3, Kennzahl 5 (Sollvorgabe ≥ 65 %) und Anteil überschwellig Belasteter (EB 1.4.2) abgeleitet<br>Kennzahl 5 zählt das Screening der Primärfälle (vor allem diagnostics, treatment) und neu aufgetretener Rezidive oder Fernmetastasen (auch followup); G1 erst bei Bearbeitung (r4-10)<br>Dimension des Sammelelements `oncologicalBaselineScreening` (r4-4): Verknüpfung nach Freigabe; dortiger Dimensions-Code 371585000 angleichen<br>Codes offen: Distress-Thermometer, FBK, instrumentenneutrales Screening; Ergebniswerte und Cut-offs je Instrument bestätigen<br>sensibel (Einwilligung, Zugriffsregeln) |

### psychoOncologySupportInformation

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Information über psychoonkologische Unterstützungsangebote |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/psychoOncologySupportInformation.yaml` |
| ID | `mihub.lung.followup.psychoOncologySupportInformation.v0.1` |
| Phase · Datentyp · Kardinalität | followup · dateTime · 0..* (Kategorie `prozedur`) |
| Codings | `snomed-ct\|1156521001\|Education about health service` |
| Bindung | extensible · mapped (Oberbegriff; Gegenstand nachkoordiniert über 363702006 Has focus = 413736002) |
| Mappings | fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (Basis 2026.0.1; 1156521001 in procedures-sct)<br>fhir-r4-base: Procedure (alternativ Communication); oBDS Psychoonkologiekontakt erfasst nur den Kontakt (kein Mapping) |
| Fundstellen / Zitate | 3 / 3<br>S3-LL Psychoonkologie 2.1: QI 1, Zähler [Qualitätsindikator] (EK; Tab. 12, S. 169) – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 4.10 (EK; Kap. 4.5, S. 36) – Zitat<br>S3-LL Lungenkarzinom 5.1: Empf. 8.77 (EK; Kap. 8.6.1, S. 287) – Zitat |
| Pflichtgrundlage | S3 PSO QI 1 |
| Beziehungen | keine (Abgrenzung in `issues`) |
| Offene Punkte | QI 1 abgeleitet (Anlässe Erstdiagnose, Rezidiv, erste Fernmetastase)<br>G1 erst bei Bearbeitung (r4-10)<br>Codes offen: kein vorkoordiniertes Konzept<br>Abgrenzung zu `psychoOncologyReferral`, `psychoOncologyContact`, `psychosocialCounsellingOffer`, `selfHelpGroupInformation`<br>Empf. 8.77 gilt im Kapitel Stadium IV |

### psychoOncologicalDiagnosticInterview

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Psychoonkologisches diagnostisches Gespräch (Angebot und Durchführung) |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/psychoOncologicalDiagnosticInterview.yaml` |
| ID | `mihub.lung.followup.psychoOncologicalDiagnosticInterview.v0.1` |
| Phase · Datentyp · Kardinalität | followup · CodeableConcept · 0..* (Kategorie `mitbetreuung`) |
| Codings | `snomed-ct\|371585000\|Psychosocial assessment`<br>`snomed-ct\|410527000\|Offered`<br>`snomed-ct\|385658003\|Done`<br>`snomed-ct\|443390004\|Declined`<br>`snomed-ct\|410530007\|Not offered` |
| Bindung | extensible · mapped |
| Mappings | obds: `Modul_Allgemein/Psychoonkologiekontakt` (Datum oder N; Felder 25.1 = PS, 25.2, 25.3; nur näherungsweise für „durchgeführt“)<br>fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (371585000 in procedures-sct)<br>fhir-r4-base: ServiceRequest (Angebot)<br>fhir-r4-base: Procedure (Durchführung, Ablehnung über statusReason) |
| Fundstellen / Zitate | 2 / 2<br>S3-LL Psychoonkologie 2.1: QI 4, Zähler [Qualitätsindikator] (EK; Tab. 12, S. 170) – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 7.6 (EK; Kap. 7.3, S. 53) – Zitat |
| Pflichtgrundlage | S3 PSO QI 4 |
| Beziehungen | dependsOn → `mihub.lung.followup.psychosocialDistressScreening.v0.1` |
| Offene Punkte | QI 4 abgeleitet<br>gilt ab Diagnose; G1 in treatment bei deren Bearbeitung prüfen (r4-10)<br>Gleiche Angabe in Phase primarycare: `psychoOncologyContact` (G1, nur „durchgeführt“, Wert 371585000); Doppelerfassung, auch über das gemeinsame oBDS-Feld<br>Auslöser subjektiver Bedarf: `subjectivePsychosocialSupportNeed` nur in treatment<br>Statuswerte als Vorschlag; Kernmerkmale (psychoOncologyCareDocumentation) bleiben offener Punkt in `psychoOncologyContact`<br>sensibel |

### psychosocialCounsellingOffer

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Angebot einer psychosozialen Beratung |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/psychosocialCounsellingOffer.yaml` |
| ID | `mihub.lung.followup.psychosocialCounsellingOffer.v0.1` |
| Phase · Datentyp · Kardinalität | followup · CodeableConcept · 0..* (Kategorie `mitbetreuung`) |
| Codings | `snomed-ct\|428997004\|Psychosocial counseling about cancer`<br>`snomed-ct\|410527000\|Offered`<br>`snomed-ct\|306225008\|Referral to counseling service`<br>`snomed-ct\|443390004\|Declined`<br>`snomed-ct\|410530007\|Not offered` |
| Bindung | extensible · mapped (anbietende Stelle als Komponente, Beispiele 106328005 Social worker, 59944000 Psychologist nur in `value_set.notes`) |
| Mappings | fhir-r4-base: ServiceRequest (Angebot, Vermittlung, performerType)<br>fhir-r4-base: Procedure (not-done mit statusReason Declined); kein oBDS-Feld für das Angebot (Sozialdienst- und Psychoonkologiekontakt erfassen nur den Kontakt) |
| Fundstellen / Zitate | 2 / 2<br>S3-LL Psychoonkologie 2.1: QI 6, Zähler [Qualitätsindikator] (EK; Tab. 12, S. 171) – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 8.2 (EK; Kap. 8.1, S. 59) – Zitat |
| Pflichtgrundlage | S3 PSO QI 6 |
| Beziehungen | dependsOn → `mihub.lung.followup.psychosocialDistressScreening.v0.1`<br>dependsOn → `mihub.lung.followup.psychoOncologicalDiagnosticInterview.v0.1` |
| Offene Punkte | QI 6 abgeleitet (Zähler aus „angeboten“ und „vermittelt“)<br>gilt ab Diagnose; G1 in treatment bei deren Bearbeitung prüfen (r4-10)<br>Abgrenzung zu `psychoOncologyReferral` (ebenfalls 428997004; Status „vermittelt“ überschneidet sich bei der Vermittlung an eine Krebsberatungsstelle), `rehabilitationAndSocialCounselling`, `socialServiceCounselling` (treatment, Entwurf), `psychoOncologySupportInformation`<br>Statuswerte und Code für „vermittelt“ als Vorschlag<br>sensibel |

### selfHelpGroupInformation

| Feld | Inhalt |
| --- | --- |
| Bezeichnung | Information über Angebote der Krebs-Selbsthilfe |
| Datei | `docs/reviews/2026-12-03-quellen-extraktion/entwuerfe/neu/follow-up/selfHelpGroupInformation.yaml` |
| ID | `mihub.lung.followup.selfHelpGroupInformation.v0.1` |
| Phase · Datentyp · Kardinalität | followup · dateTime · 0..* (Kategorie `prozedur`) |
| Codings | `snomed-ct\|698631004\|Education about self-help group` |
| Bindung | extensible · mapped (Empfänger:in als Komponente: 116154003 Patient, 125677006 Relative, nur in `value_set.notes`) |
| Mappings | fhir-mii-kds: Procedure/MII_PR_Prozedur_Procedure (698631004 in procedures-sct)<br>fhir-r4-base: Procedure (Empfänger:in alternativ über Communication.recipient) |
| Fundstellen / Zitate | 4 / 4<br>S3-LL Psychoonkologie 2.1: QI 2, Zähler [Qualitätsindikator] (EK; Tab. 12, S. 169) – Zitat<br>S3-LL Psychoonkologie 2.1: Empf. 4.7 (EK; Kap. 4.4, S. 35) – Zitat<br>S3-LL Lungenkarzinom 5.1: Empf. 8.77 (EK; Kap. 8.6.1, S. 287) – Zitat<br>S3-LL Lungenkarzinom 5.1: Kap. 7.3.2, Hintergrundtext (S. 196) – Zitat |
| Pflichtgrundlage | S3 PSO QI 2 |
| Beziehungen | keine (Abgrenzung in `issues`) |
| Offene Punkte | QI 2 abgeleitet (Einträge mit Empfänger:in Patient:in)<br>gilt in jeder Phase; G1 erst bei Bearbeitung (r4-10)<br>vorbereiteter Code und Fundstellen aus der Kopie von `rehabilitationAndSocialCounselling` hierher (offener Punkt der Kopie verweist bereits auf den Entwurf); Abgrenzung zu `caregiverSupportOffer`<br>Empf. 8.77 (Stadium IV) und Kap. 7.3.2 (Hintergrund) nennen weitere Angebote |

## Nicht gefunden / offen

| Punkt | Ergebnis | Element |
| --- | --- | --- |
| Distress-Thermometer, FBK | kein SNOMED-CT- und kein LOINC-Konzept (Suche „distress thermometer“, „distress screening“, „psychosocial screening“, „FBK“) | `psychosocialDistressScreening` |
| instrumentenneutrales psychosoziales Belastungsscreening | kein eigenes Konzept; 58351000087105 (Assessment of signs of psychological distress) gewählt; 410229003 Mental health screening assessment und 371585000 Psychosocial assessment verworfen (siehe `value_set.notes`) | `psychosocialDistressScreening` |
| PHQ-9 als Skala | kein aktives SNOMED-Skalenkonzept (715251000 inaktiv); LOINC-Panel 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“ | `psychosocialDistressScreening` |
| Information über psychoonkologische Angebote | kein vorkoordiniertes Konzept; „Cancer information offered …“ (393053009, 395580008 u. a.) inaktiv; Oberbegriff 1156521001 | `psychoOncologySupportInformation` |
| „Beratung angeboten“ als eigenes Konzept | 170977008 Counseling offered inaktiv; Status über Kontextqualifier | `psychoOncologicalDiagnosticInterview`, `psychosocialCounsellingOffer` |
| „vermittelt“ als Qualifier | 85241004 Referred inaktiv; 306225008 Referral to counseling service (procedure) als Vorschlag | `psychosocialCounsellingOffer` |
| psychoonkologische Fachkraft | kein Berufs-Code; 59944000 Psychologist nur als Beispiel | `psychosocialCounsellingOffer` |
| Gegenverweis G2 | erledigt (Gegenprüfung): Die Kopie von `distressThermometerScore` trägt `isPartOf` → `psychosocialDistressScreening` und verweist im offenen Punkt auf den Entwurf (parallel gesetzt) | `psychosocialDistressScreening` |
| Kopie `rehabilitationAndSocialCounselling` | erledigt (Gegenprüfung): Der offene Punkt zur Selbsthilfe verweist bereits auf `selfHelpGroupInformation` (Code 698631004 und Fundstellen Empf. 4.7, QI 2 gehören in den Entwurf) | `selfHelpGroupInformation` |
| Dimensions-Code in `oncologicalBaselineScreening` | dort 371585000 für „psychosoziale Belastungen“; dieser Lauf nutzt 371585000 für das diagnostische Gespräch und 58351000087105 für das Screening; angleichen, wenn die Verknüpfung gesetzt wird (r4-4) | `psychosocialDistressScreening`, `psychoOncologicalDiagnosticInterview` |
| Doppelerfassung durchgeführter Gespräche | `psychoOncologyContact` (primarycare) führt 371585000 als Wert und bleibt bei „durchgeführt“ (ergaenzungen-21) | `psychoOncologicalDiagnosticInterview` |
| G1 für die Phasen diagnostics und treatment | alle fünf Angaben gelten ab der Diagnose; Kennzahl 5 zählt das Screening der Primärfälle. Nach r4-10 erst bei Bearbeitung der Phase anlegen | alle |
| Kandidat `psychoOncologyCareDocumentation` | nicht beauftragt (ergaenzungen-21: Empfehlung (a) nur für QI 4 und QI 6); bleibt offener Punkt in `psychoOncologyContact` | – |

## Prüfläufe

| Prüfung | Ergebnis |
| --- | --- |
| `scripts/verify-terminology.py` (MII TermServ, mTLS) über die 5 Entwürfe | 18 Codings, Zusammenfassung OK=18 (keine NOT-FOUND, INACTIVE, ERROR, UNKNOWN-SYSTEM); Exit-Code 0; Anzeigetexte im Entwurf und am Server in allen 18 Fällen gleich (Abgleich der JSON-Ausgabe). SNOMED CT International 20260701, LOINC 2.83 |
| `CodeSystem/$lookup` je Code | FSN, semantic tag, Elternkonzept und Status geprüft; verworfene inaktive Codes in `value_set.notes` bzw. oben |
| `ValueSet/$validate-code` gegen MII procedures-sct | 371585000, 1156521001, 698631004, 428997004: enthalten (Bindung der Slice `coding:sct` in MII_PR_Prozedur_Procedure) |
| `check_draft.py` über die 5 Entwürfe | 5/5 OK, 0 Fehler |
| `check_draft.py` über `entwuerfe/neu` (Stand dieses Laufs, 170 Dateien) | 144 OK; die 26 Meldungen betreffen ausschließlich Verweisziele unter den geplanten IDs der zusätzlichen Entwürfe (Dateien anderer Gruppen, entstehen parallel); keine andere Meldung |
| `check_draft.py` über `entwuerfe/neu` (Stand der Gegenprüfung, 186 Dateien) | 185/186 OK; die eine Meldung betrifft einen Entwurf einer anderen Gruppe (`preferredPlaceOfCareAndDeath`, Ziel `advanceCarePlanning.v0.2` = Kopie unter `entwuerfe/ergaenzungen`, brechende Änderung). Mit `entwuerfe/ergaenzungen` zusammen geprüft: 228/228 OK. Keine Meldung zu den 5 Entwürfen dieser Gruppe |
| Canonical-URLs der Mappings | MII_PR_Prozedur_Procedure in der Paketliste (MII Basis 2026.0.1); FHIR-R4-Basis über `http://hl7.org/fhir/StructureDefinition/<Ressource>`; oBDS über `https://basisdatensatz.de/xml/oBDS_v3.1.0.xsd` (Modul_Allgemein_Typ: Sozialdienstkontakt, Psychoonkologiekontakt, jeweils Datum oder N) |
| Zitate | 17 von 17 Fundstellen mit `quote`, alle wörtlich aus `kandidaten.json` (eigener Abgleich: jedes Zitat ist mit einem Zitat in `kandidaten.json` identisch), alle unter 600 Zeichen |
| Version der S3-LL Psychoonkologie | 2.1 weiterhin aktuell (Seite des Leitlinienprogramms Onkologie, 2026-12-04) |

## Änderungen der Gegenprüfung

Gegenprüfung am 2026-12-04 (KI-Agent, Haltung: Fehler finden). Geprüft je Element: Auftrag nach `10-gesamtpruefung/01-entscheidungen.md` (Phase, Name, ID, Pflichtgrundlage, Fragen ergaenzungen-1, -3, -21, -22 einschließlich der Optionen und Empfehlungen), alle 18 Codings und die in `value_set.notes` genannten Komponenten- und verworfenen Codes mit `CodeSystem/$lookup` am MII TermServ (FSN, semantic tag, Elternkonzept, Status, Normalform), Suche nach genaueren Codes (u. a. „psychological support“, „information about support“, „education about counseling“, „education about mental health“, „provision of information“, „signposting“, „psychology service“, „counselling service“, „self-help“, „support group“, „distress“; Skalen im Teilbaum `isa/273249006`; LOINC „PHQ-9“, „distress“), Zugehörigkeit von 371585000, 1156521001, 698631004 und 428997004 zu `procedures-sct` (`$validate-code`), Canonical-URLs gegen die Paketliste, alle 17 Fundstellen gegen `kandidaten.json` (source, version, section, locator, Grad, Evidenzlevel, URL, Abrufdatum; Zitate zeichengleich), Zitatregel R7, Regeln R1 bis R10, G1/G2 gegen die Kopien unter `entwuerfe/ergaenzungen` (`distressThermometerScore`, `psychoOncologyReferral`, `psychoOncologyContact`, `rehabilitationAndSocialCounselling`), Dubletten gegen Bestand und alle Entwürfe (`scripts/check-duplicates.py` und eigener Abgleich von Codings und Wortähnlichkeit). Web-Recherche: Die Seite des Leitlinienprogramms Onkologie führt weiter die Langversion 2.1 der S3-LL Psychoonkologie; keine Aktualisierung angekündigt.

| Element | Feld | vorher | nachher | Grund |
| --- | --- | --- | --- | --- |
| `psychosocialDistressScreening` | `issues[0]` (G2) | Gegenverweis `isPartOf` „gehört in die Kopie … (Integrationsschritt)“ | Gegenverweis steht in der Kopie `distressThermometerScore` | Die Kopie trägt `isPartOf` → `psychosocialDistressScreening.v0.1` und den Verweis im offenen Punkt (parallel gesetzt); die Aussage war überholt. |
| `psychosocialDistressScreening` | `standard_mappings[0].path`, `value_set.notes` | `instruction_de` nennt Rohwerte anderer Instrumente als Komponente, Mapping und Hinweise ohne Ort und Code | `Observation.component` im Pfad; Rohwert-Codes nur als Hinweis: HADS-A 401319005, HADS-D 401320004, PHQ-9 LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“, GAD-7 LOINC 70274-6 „Generalized anxiety disorder 7 item (GAD-7) total score [Reported.PHQ]“ | Instruktion und Mapping passten nicht zusammen. Codes am Server geprüft (aktiv; SNOMED CT International 20260701, LOINC 2.83), wie in `depressionScreening` und `anxietyScreening`; nicht Teil der Werteliste. |
| `psychosocialDistressScreening` | `issues[2]` | „Kennzahl 5 zählt das Screening der Primärfälle, also vor allem in den Phasen diagnostics und treatment“ | zusätzlich: und der Patient:innen mit neu aufgetretenem Rezidiv oder Fernmetastasen (auch followup) | Der Nenner der Kennzahl 5 umfasst laut `kandidaten.json` auch neu aufgetretene Rezidive und Fernmetastasen; `issues[1]` nannte das schon. |
| `psychoOncologySupportInformation` | `instruction_de`, `care_process.trigger` | „in der Nachsorge spätestens bei der Erstvorstellung“ | Erstvorstellung als Vorschlag gekennzeichnet; Anlässe von QI 1 (Erstdiagnose, Rezidiv, erste Fernmetastase) genannt | Empf. 4.10 verlangt die Information „frühzeitig und krankheitsbegleitend“, nennt aber keinen Zeitpunkt; „spätestens“ war eine nicht belegte Vorgabe. |
| `psychoOncologicalDiagnosticInterview` | `issues[2]` | „Abgrenzung zu psychoOncologyContact … Doppelerfassung … klären“ | „Gleiche Angabe in Phase primarycare: mihub.lung.primarycare.psychoOncologyContact.v0.1 (G1)“, nur für das durchgeführte Gespräch; Doppelerfassung auch über das gemeinsame oBDS-Feld | R8: Die Kopie von `psychoOncologyContact` führt „Gleiche Angabe in Phase followup: …psychoOncologicalDiagnosticInterview.v0.1 (G1)“; der Gegenhinweis fehlte, der Bericht verneinte jeden G1-Fall. |
| `psychosocialCounsellingOffer` | `issues[2]` | Abgrenzung zu `psychoOncologyReferral` nur über den gemeinsamen Code 428997004 | zusätzlich: Überschneidung beim Status „vermittelt“, weil die Definition von `psychoOncologyReferral` die Krebsberatungsstelle als Vermittlungsziel nennt | echte Überschneidung (siehe „Offen nach der Gegenprüfung“); `scripts/check-duplicates.py` stuft das Paar als NAH-DUBLETTE ein (gemeinsames Coding, gleiche Phase). |
| `selfHelpGroupInformation` | `instruction_de`, `care_process.trigger` | „in der Nachsorge spätestens bei der Erstvorstellung“ | „z. B. bei der Erstvorstellung“, als Vorschlag gekennzeichnet | Empf. 4.7 verlangt die Information „in jeder Phase“, ohne Zeitpunkt. |
| `selfHelpGroupInformation` | `issues[2]` | „nennt die Selbsthilfe nicht … Den offenen Punkt in der Kopie beim Integrationsschritt anpassen“ | zitiert Empf. 8.77 samt Selbsthilfegruppen, führt die Selbsthilfe aber weder in Definition noch Werteliste; der offene Punkt der Kopie verweist bereits auf den Entwurf | sachlich genauer; die Kopie ist schon angepasst. |
| Bericht | „Angewandte Regeln“ (G1, G2), Tabellen „Elemente“ und „Nicht gefunden / offen“, „Prüfläufe“ | G2-Gegenverweis und Kopie `rehabilitationAndSocialCounselling` als offen; kein G1-Fall | beide erledigt; G1-Fall `psychoOncologicalDiagnosticInterview` ↔ `psychoOncologyContact`; `check_draft.py` auf Stand der Gegenprüfung | Folge der Änderungen oben |

`provenance.history` bleibt unverändert: Die Entwürfe sind Erstfassungen dieses Laufs („Erstfassung … nach der Gesamtprüfung“), die Gegenprüfung gehört zur Erstfassung; ein Zusatz „Änderungen aus der Gesamtprüfung“ (R10) würde doppeln. Versionen, IDs und `uuid` unverändert.

Unverändert bestätigt: Phase `followup`, Ordner, Dateinamen und IDs wie im Auftrag; alle 18 Codings aktiv mit Anzeigetext wie am Server, FSN und semantic tag passend zur Rolle (58351000087105 „Assessment of signs of mental distress (procedure)“, Normalform Has focus Mental distress; 371585000, 1156521001, 698631004, 428997004, 306225008 procedure; 263654008, 17621005, 410527000, 385658003, 443390004, 410530007 qualifier value; 273524006, 704501007 assessment scale; LOINC 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“ Panel); die Begründungen für verworfene Codes zutreffend (170977008, 85241004, 393053009, 395580008, 715251000 inaktiv; 410229003, 165172002, 108311000, 170554003, 710908005, 711281004, 1268726004 aktiv, aber enger oder anders); kein genauerer Code für die Information über psychoonkologische Angebote, das Distress-Thermometer oder den FBK gefunden; 371585000, 1156521001, 698631004, 428997004 in `procedures-sct` enthalten; Canonical `MII_PR_Prozedur_Procedure` in der Paketliste (MII Basis 2026.0.1), kein Psychoonkologie-Profil in MII KDS Onkologie 2026.0.3; jedes Element mit `fhir-r4-base`; oBDS-Pfad `Modul_Allgemein/Psychoonkologiekontakt` wie in den Kopien; alle 17 Fundstellen mit `kandidaten.json` übereinstimmend (Quelle, Fassung, Fundort, URL, Abrufdatum, Zitat zeichengleich; QI mit Grad EK der Referenz-Empfehlung und Art in `section`), Pflicht-Fundstellen jeweils zuerst, höchstens 6 je Element, keine Quelle aus der Liste von R7; R1 (kein Datentyp `code`), R3, R4 nicht berührt; R5 eingehalten (jede Fundstelle stützt eine umgesetzte Angabe); R6 (Instrument, Empfänger:in, anbietende Stelle als Komponenten); Hinweise zu sensiblen Angaben bei den drei als sensibel markierten Kandidaten; Muster „angeboten / abgelehnt / nicht angeboten“ wie in `nutritionalCounsellingOffer`, Information mit Datum wie `immuneRelatedAdverseEventEducation`. Keine Personendaten, keine lokalen Pfade.

Prüfläufe nach den Korrekturen: `scripts/verify-terminology.py` über die 5 Entwürfe: 18 Codings, OK=18, Exit-Code 0. `check_draft.py`: 5/5 OK; über `entwuerfe/neu` 185/186 OK (einzige Meldung in einem Entwurf einer anderen Gruppe, Ziel ist eine Kopie unter `entwuerfe/ergaenzungen`), mit `entwuerfe/ergaenzungen` zusammen 228/228 OK.

## Offen nach der Gegenprüfung

- **`psychosocialCounsellingOffer` ↔ `psychoOncologyReferral` (Bestand, followup):** Der Status „vermittelt“ (306225008) überschneidet sich mit der Vermittlung an psychoonkologische Versorgung, deren Definition die Krebsberatungsstelle ausdrücklich nennt; beide führen 428997004. Die Auslöser unterscheiden sich (Empf. 8.2: keine oder geringe Belastung; `psychoOncologyReferral`: festgestellter Bedarf), die erfasste Handlung bei einer Krebsberatungsstelle nicht. Bei der Freigabe entscheiden: „vermittelt“ hier streichen und auf `psychoOncologyReferral` verweisen, oder die Definition von `psychoOncologyReferral` auf die psychoonkologische Behandlung begrenzen.
- **`psychoOncologicalDiagnosticInterview` ↔ `psychoOncologyContact` (primarycare, G1):** Das durchgeführte diagnostische Gespräch kann zweimal erfasst und über `Modul_Allgemein/Psychoonkologiekontakt` zweimal gemeldet werden. Die Regel, welches Element das oBDS-Feld befüllt, steht aus.
- **Dimensions-Code in `oncologicalBaselineScreening` (treatment, andere Gruppe):** Das Sammelelement nennt für „psychosoziale Belastungen“ 371585000 Psychosocial assessment; `psychosocialDistressScreening` nutzt 58351000087105, `psychoOncologicalDiagnosticInterview` 371585000. Beim Setzen der Verknüpfung (r4-4) angleichen; nicht in dieser Gruppe geändert.
- **58351000087105:** aktiv in der International Edition 20260701, aber nicht in `procedures-sct` (MII Prozedur) enthalten; für die Rolle `Observation.code` ohne Belang, bei einer Abbildung als Procedure zu beachten.
- **Instrument-Codes in `psychosocialDistressScreening`:** PHQ-9 ist mit dem LOINC-Panel 44249-1 „PHQ-9 quick depression assessment panel [Reported.PHQ]“ als Instrument geführt (kein aktives SNOMED-Skalenkonzept), in `depressionScreening` über die Teilangabe `phq9DepressionScore` (LOINC 44261-6 „Patient Health Questionnaire 9 item (PHQ-9) total score [Reported]“). Für Distress-Thermometer und FBK weiter kein Code. Darstellung katalogweit einheitlich festlegen.
- **`selfHelpGroupInformation` ↔ `caregiverSupportOffer` (palliative):** Die Information von Angehörigen über Selbsthilfe kann in beiden Elementen stehen (dort Vermittlung an Selbsthilfe- und Angehörigengruppen, 711281004, 702982008). Abgrenzung bei der Freigabe bestätigen.
- **Zeitpunkt „Erstvorstellung in der Nachsorge“** in `psychoOncologySupportInformation` und `selfHelpGroupInformation` ist ein Vorschlag ohne Quelle.
- **G1 für diagnostics/treatment** (alle fünf) und der Kandidat `psychoOncologyCareDocumentation` (PSO Kap. 12.2.4) bleiben wie im Abschnitt „Nicht gefunden / offen“.
