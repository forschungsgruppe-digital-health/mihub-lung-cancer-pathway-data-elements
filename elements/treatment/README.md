# Phase `treatment` — Therapieplanung und Therapie

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Status `AuthorDraft`, klinisch noch nicht geprüft; siehe [`AI_USAGE.md`](../../AI_USAGE.md) und [`DISCLAIMER.md`](../../DISCLAIMER.md).

97 Datenelemente von der Beurteilung der Operabilität bis zum Ende der Behandlung: Tumorkonferenz, Gespräche und
Einwilligung, Operation mit Pathologie am Präparat, Bestrahlung, Systemtherapie, supportive Therapie, psychosoziale
Versorgung und die Angaben bei nicht heilbarer Erkrankung.

- **Geltung:** Behandlung mit Heilungsabsicht und erste Behandlungslinie bei nicht heilbarer Erkrankung.
- **Grundlagen:** S3-Leitlinien Lungenkarzinom 5.1, Supportive Therapie 2.1, Psychoonkologie 2.1 und Palliativmedizin 3.1;
  Onkopedia NSCLC und SCLC; Erhebungsbögen und Kennzahlen der Deutschen Krebsgesellschaft; onkologischer Basisdatensatz
  (oBDS 3.1.0) der Krebsregister; BPMN-Modelle „Behandlungsplanung“ und „Behandlung“ aus AP3.
- **Verbindlichkeit:** `instruction_de` nennt je Element, ob ein Gesetz, das Krebsregister, die Zertifizierung oder eine
  Leitlinie die Angabe verlangt.
- **Aus anderen Phasen mitgenutzt:** `tumorBoardDecision`, `treatmentIntent`, `psychoOncologyContact` und `comorbidity` aus
  `primary-care`; `tobaccoCessationCounselling` und `prophylacticCranialIrradiationStatus` aus `follow-up`.
- **Abgrenzung:** Folgelinien und die Kontrolle unter laufender Systemtherapie stehen in [`surveillance`](../surveillance/),
  Spätfolgen in [`follow-up`](../follow-up/), das Sterbedatum in [`palliative`](../palliative/).
- **Herkunft:** Quellen und Entscheidungen im [Audit-Log §41](../../docs/audit-log.md).
