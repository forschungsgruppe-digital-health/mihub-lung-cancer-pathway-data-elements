# Phase `screening` — Krebsfrüherkennung (Lungenkrebs-Früherkennung mit Niedrigdosis-CT)

> ⚠️ **Entwurf – mit KI-Unterstützung erstellt.** Status `AuthorDraft`, klinisch noch nicht geprüft; siehe [`AI_USAGE.md`](../../AI_USAGE.md) und [`DISCLAIMER.md`](../../DISCLAIMER.md).

51 Datenelemente von der Raucheranamnese bis zur Abklärung eines auffälligen Befunds.

- **Geltung:** nur Personen ohne Symptome (KFE-RL § 38 Abs. 3). Wer über Symptome, Notfall oder Zufallsbefund kommt,
  steht in der Phase [`initialentry`](../initial-entry/). Die Elemente zum Lungenrundherd, `packYearsCalculated`,
  `recommendedControlInterval` und `recommendedManagement` gelten für beide Wege und stehen nur hier.
- **Rechtsgrundlagen:** Lungenkrebs-Früherkennungs-Verordnung (LuKrFrühErkV vom 15.05.2024, in Kraft 01.07.2024) und
  G-BA Krebsfrüherkennungs-Richtlinie, Abschnitt D.III (§§ 37–46, in Kraft seit 05.09.2025; Fassung vom 18.12.2025, in Kraft 12.03.2026); Abrechnung nach EBM seit
  01.04.2026. Fachlich ergänzt die S3-Leitlinie Lungenkarzinom 5.1, Kap. 5 und 6.
- **Verbindlichkeit:** `instruction_de` nennt je Element, ob die Angabe Pflicht, Soll oder freiwillig ist.
- **Herkunft:** Quellen-Dossier und Entwürfe unter [`../../docs/screening/`](../../docs/screening/); Entscheidungen je
  Element im [Audit-Log §35](../../docs/audit-log.md). Zurückgestellt ist `ldctAcquisitionParameters`.
