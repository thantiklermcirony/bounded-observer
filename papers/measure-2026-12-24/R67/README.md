# R67 and the charge-transfer follow-up

**Daniel John Murray, Bounded Observer programme, 24 December 2026**

Begin with the [interactive instrument](Inside-Recoil/Demo/index.html) and [research guide](Inside-Recoil/README.md). Read the [finite-volume calculation](Inside-Recoil/Volume/README.md), the [two-spacing theorem](Inside-Recoil/Ratio/Interval.md) and the [boundary failure](Inside-Recoil/Mix/Local.md).

The [charge-transfer follow-up](Inside-ChargeTransfer/README.md) extends the graph example. [Exchange triggered by the packets themselves](Inside-ChargeTransfer/Autonomous.md) removes a timing assumption. Neither graph includes dynamical Einstein gravity. The equations are candidate models and the numbers are calculated guarantees. No experimental confirmation is claimed.

Use the [reproduction environment](Inside-Recoil/Checks.md). From this folder run

```text
python -B Inside-Recoil/verify.py --lean --display
python -B Inside-ChargeTransfer/verify.py
python -B Inside-Recoil/Baseline/verify.py --lean --display
```

The first two commands replay this edition and the follow-up. The third replays R66.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
