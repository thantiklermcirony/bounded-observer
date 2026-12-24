# A single theorem from the original law to a failed fit

[Map](../README.md) · [Read the theorem](Bridge.lean) · [Axiom report](Lean-log.txt) · [Numerical premise](../Certificate/README.md) · [Raw data](../Hardware/README.md)

The theorem **BO98.Bridge.incompatibility** connects the programme's [original law](../../R96/Origin/InsideKernel/Law.lean) to a concrete experimental test. It excludes an assignment of only two quantum states in the sense of a two-dimensional Hilbert space at a particular boundary. A qubit has infinitely many possible pure states, even though its Hilbert dimension is two.

## The physical claim under test

A single record hands everything needed for subsequent tests from the past to the future. The return law holds with identity weight $W(1)=2$. Every preparation $i$ has finitely many alternatives $s_{iu}$, with total return weight one. Every final test $j$ has positive-outcome alternatives $m_{jv}$ which act the same way for every history. The predicted probability is

```math
Y_{ij}=\sum_{u,v} W((m_{jv}s_{iu})^*(m_{jv}s_{iu})).
```

This expresses incoherent addition of weights over unobserved alternatives. It is an interpretation of the laboratory interface. The original law does not specify where an actual device should be cut or which operations should be grouped together.

## The formal chain

1. **two** invokes **one_law_iff_quantum**. The identity weight fixes the matrix size at two.
2. **table** uses the [outcome identity](../Foundation/Foundation.lean) to construct $P_i$ of trace one and common $E_j$, with $Y_{ij}=\mathrm{tr}(P_i E_j)$. Normalization applies to the sum of branches. The number of alternatives is arbitrary and finite.
3. **incompatibility** allows arbitrary four row combinations with coefficients summing to zero in each row, and any four column combinations, including the fixed scale factor. Every resulting entry is the trace of a traceless two-by-two matrix times a two-by-two matrix. The [certificate](../Certificate/Certificate.lean) shows that no such array lies in the measured box.

**The empirical premise is external to Lean.** A [separate exact-arithmetic replay](../Certificate/check.py) maps the observed counts at 500 ns into the integer array in the theorem and checks the stated tail bound. The connection assumes the source data, time and circuit labels, and independent shots. Lean does not certify that a real device satisfies these assumptions.

**What loses the test?** The joint claim that the two-dimensional record is sufficient at that cut, the future tests are fixed, the return weights have the specified statistical meaning and the experimental confidence box contains their means. Giving the resonator or control history a continuing role can remove the contradiction. The data cannot isolate the return postulate as the cause of failure. They also do not select a unique replacement, validate a universal dynamics or imply additional spatial dimensions.

This is one way the original mathematical framework can confront an experimental record. An assumed boundary can fail even while its internal mathematics is consistent.
