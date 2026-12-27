# Phase `diagnostics` — Diagnostik und Staging

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Status `AuthorDraft`, klinisch noch nicht geprüft; siehe [`AI_USAGE.md`](../../AI_USAGE.md) und [`DISCLAIMER.md`](../../DISCLAIMER.md).

45 Datenelemente vom begründeten Verdacht bis zur gesicherten Diagnose mit Tumorstadium: Bildgebung zur Ausbreitung,
Gewebeprobe, Pathologie mit PD-L1 und molekularen Befunden, klinisches Stadium, Mitteilung der Diagnose und Meldung an das
Krebsregister.

- **Geltung:** Personen mit Verdacht auf Lungenkrebs oder gesicherter Diagnose, bevor die Behandlung beginnt.
- **Grundlagen:** S3-Leitlinie Lungenkarzinom 5.1, vor allem Kap. 6; Onkopedia NSCLC und SCLC; Erhebungsbögen und
  Kennzahlen der Deutschen Krebsgesellschaft; onkologischer Basisdatensatz (oBDS 3.1.0) der Krebsregister; Gesetze zu
  Einwilligung, Gendiagnostik und Berufskrankheiten; BPMN-Modell „Diagnostik“ aus AP3.
- **Verbindlichkeit:** `instruction_de` nennt je Element, ob ein Gesetz, das Krebsregister, die Zertifizierung oder eine
  Leitlinie die Angabe verlangt.
- **Aus anderen Phasen mitgenutzt:** `cancerDiagnosis`, `tumorHistology`, `tumorLocalisation`, `tnmStage` (Stadiengruppe),
  `comorbidity` und `diagnosticReportDocument` aus `primary-care`; die Elemente zum Lungenrundherd aus `screening`;
  Anamnese, Basislabor und erste CT aus `initial-entry`.
- **Abgrenzung:** Befunde am Operationspräparat stehen in [`treatment`](../treatment/), die erneute Testung unter
  Systemtherapie in [`surveillance`](../surveillance/).
- **Herkunft:** Quellen und Entscheidungen im [Audit-Log §41](../../docs/audit-log.md).
