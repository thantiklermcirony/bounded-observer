# Three paths turn the commutator into an entanglement test

[R347 guide](README.md) · [General memory theorem](Paper.md) · [Three-slot comparison](Horizon.md) · [Check](witness.py) · [Results](witness.txt)

For an observer inside a system there are two different questions. Was the timing chosen in advance? Could a classical memory receiving feedback also explain the results? The [three-slot experiment](Horizon.md) addresses the first. An extra block of independent probes addresses the second. The following argument needs no decomposition into simple matrix blocks.

Use the controlled interaction $B,BW$ and write $W_t=B^{-t}WB^t$. Remove the common final $B^n$ from the path amplitudes. Let $j>0$ be the least lag for which $W_0$ and $W_j$ fail to commute. Let $r$ be the dimension of the span of the translates. For a faithful initial state $\rho$, [the orbit argument](Horizon.md) gives $2j\le r$. At most $r+j+1$ calls suffice for the following construction.

**Early block.** During slots zero through $j$ send independent $|+\rangle$ probes. On the records, use the three histories with no kick, one at zero, or one at $j$. Their hidden factors are $Z_0=I,Z_1=W_0,Z_2=W_j$.

**Late block.** Send $r$ more fresh probes with no link to earlier outputs. The next $r$ translated kicks form a basis of the orbit span. Thus linear combinations of the idle and single-kick rows recover the same three matrices $Z_a$ on the late side. Fit the coefficients in a proposed model or on separate calibration data, then hold them fixed. The witness bound holds for any fixed local rows. Divide each block's row matrix by its operator norm to obtain a physical successful filter. Retain the common positive factors from the two filters and the input amplitudes as a single known scalar $c$ multiplying each joint amplitude. Do not condition either operation on the other.

**A negative square.** Transpose the late subsystem in the path basis. On the three diagonal labels $|aa\rangle$ the corresponding principal matrix, divided by $|c|^2$, is

$$
R_{ab}=\mathrm{tr}(Z_b Z_a\rho Z_b^\dagger Z_a^\dagger).
$$

Its diagonal and its first row and column are ones. For $v=(-2,1,1)$ the resulting quadratic form is

```math
v^\dagger Rv=2\mathrm{Re}\,R_{12}-2=-\|[W_0,W_j]\sqrt\rho\|_{\rm HS}^2<0 .
```

Any separable state has positive partial transpose, including after local filtering. The negative sign rules out even a classical connection with arbitrary feedback under the trusted cut of [Section 6](Paper.md). If all translates commute, diagonalization gives a classical simulator. The same failure of commutation therefore has two experimental expressions, a changed interference term and an entanglement witness. This does not turn a nonzero interference difference by itself into a measurement of entanglement in an uncharacterized apparatus.

The witness can also be measured as the expectation of the partial transpose of the rank-one operator on $\sum_a v_a|aa\rangle$, using local tomography and classical comparison. Multiplying the expectation by the joint success rate accounts for unsuccessful filters. The unconditioned value divided by $`\|v\|^2=6`$ is $`-|c|^2\|[W_0,W_j]\sqrt\rho\|_{\rm HS}^2/6`$. Nearly dependent translated kicks can make this signal arbitrarily weak. The construction gives existence and a length bound. It does not guarantee an efficient test.

**Connection to the starting law.** In [Replay.lean](Replay.lean), the theorem law_finite_test starts with the programme's Law on a star monoid and two reversible elements $b,w$. In the resulting trace representation $d=F(1)$, put $`w_j=(b^*)^jwb^j`$. The tests are

```math
F(w_k^*w_jww_j^*)=F(w_k^*w),\quad j<d^2,\quad k=j+1+n,\quad n<d^2 .
```

If every comparison agrees, every pair of represented translated kicks commutes. With $d>0$ the normalized trace is faithful. The contrapositive and the argument above link the same algebraic obstruction to a possible experiment. The law supplies neither the two reversible elements as physical controls nor the fresh coherent probes and local filters. The trace representation and commutation implication are Lean-checked. The three-path construction here is a paper proof.
