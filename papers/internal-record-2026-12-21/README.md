# When a web carries its own reference

**Daniel John Murray · 21 December 2026 · Working note released 22 December**

These unreviewed calculations extend the earlier clock models. [Continue to the collected research](../records-2026-12-22/README.md).

1. [One reversed link](Triangle.md) is the quickest entry. On a triangle with the stated parameters, at a specified time, the probability of correctly reading a sign changes from 0.9333367 to 0.5000000 when one link reverses the field. The graph stays connected. This is an externally timed calculation.
2. [Two channels and autonomous clocks](Mechanism.md) asks which comparison distant registers can agree on when no external gate schedule is used. A fixed coupling and low-entropy preparation are inputs.
3. [The volume available to a clock](Volume.md) uses the entire apparatus energy in a chosen homogeneous gravitational reduction. This is a consistency construction. It imports its gravitational and quantum dynamics. No result here selects the laws of motion from a trace condition.

For context see the [earlier moving-source work](../clock-control-2026-12-20/TravellingSource.md). Run with Python, NumPy and SciPy.

    python triangle.py
    python volume.py

Compare with [the triangle output](triangle.txt) and [the volume output](volume.txt). The first script cross-checks the analytic spin coherence against oscillator matrices. The second integrates classical rays, the derivative of the gravitational phase and projected spin equations. Neither simulates the full autonomous many-body system or constitutes a physical experiment. The derivations remain unreviewed. The graph is internal to the matter variables in the volume calculation. It does not supply spacetime geometry.
