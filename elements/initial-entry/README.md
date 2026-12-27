# Phase `initialentry` — Konventioneller Einstieg (Symptome, Notfall, Zufallsbefund)

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Status `AuthorDraft`, klinisch noch nicht geprüft; siehe [`AI_USAGE.md`](../../AI_USAGE.md) und [`DISCLAIMER.md`](../../DISCLAIMER.md).

12 Datenelemente vom ersten Verdacht bis zur Überweisung: Zugangsweg, Symptome, Anamnese und Risikofaktoren,
Allgemeinzustand, Basislabor, erste Thorax-Bildgebung und Ergebnis der ambulanten Abklärung.

- **Geltung:** Personen, die nicht über die Früherkennung kommen. Diese ist auf symptomfreie Personen beschränkt und
  steht in der Phase [`screening`](../screening/).
  Ausnahme: `pathwayEntryRoute` hält für alle fest, auf welchem Weg der Verdacht entstand, auch nach der Früherkennung.
- **Grundlagen:** S3-Leitlinie Lungenkarzinom 5.1, Kap. 6; BPMN-Modell „Initialer Einstieg“ aus AP3. Die meisten Angaben
  sind klinische Praxis oder Leitlinienempfehlung, keine gesetzliche Pflicht.
- **Von dort mitgenutzt:** `pulmonaryNoduleFinding`, `noduleSizeMeasurement`, `noduleVolumeDoublingTime`,
  `noduleMalignancyProbability`, `packYearsCalculated`, `recommendedControlInterval` und `recommendedManagement` aus
  `screening`; `referralOrder`, `comorbidity` und `diagnosticReportDocument` aus `primary-care`.
- **Abgrenzung:** Staging und Diagnosesicherung stehen in der Phase [`diagnostics`](../diagnostics/).
- **Herkunft:** Entscheidungen je Element im [Audit-Log §35](../../docs/audit-log.md).
