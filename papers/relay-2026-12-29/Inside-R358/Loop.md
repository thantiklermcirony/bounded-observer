# When must observers agree on a direction?

**R358 · A common orientation from uncalibrated preparations, readers and lossy links**

[Illustrated argument](Compass.pdf) · [Try the square](index.html) · [Sharp error and proposed test](Square.md) · [Lean](Loop.lean) · [Log](Loop-log.txt) · [Arithmetic](loop.py) · [Output](loop.txt)

Two people send signals. Two others read them. Every sender can reach both readers. Each pair can explain its own measurements using a single two-state quantum system. Do all four explanations fit into one network?

**Sometimes they cannot.** Each sufficiently informative link reports a relative sign. If an odd number of links around a closed circuit report a reversal, the four local explanations cannot share one consistent set of instruments. One weak link can take up the reversal. For the signed volume defined here the precise limit is $1/27$ of the maximum. Even strongly selective loss before the final question cannot move this limit within the model.

This is a statement about the orientation of three independent responses of a two-state quantum system. Neither spatial geometry nor an absolute sense of clockwise is measured. The result joins the [problem of carrying calibration](Context.md) to an experiment in which the relevant signs can be inferred together. It needs no pre-labelled quarter turn. [R339](../Inside-R339/Order.md) asks a related question about three ordered controls on one machine. [The local order test](Orientation.md) asks when a switch extends to all reachable motion.

## 1. Experiment and assumptions

Use a finite bipartite graph. At every sender there are four fixed but unknown qubit states, including possible mixed states. Which reader will receive the system cannot change this preparation. Each reader has three fixed binary measurements, also unknown. Which sender was used cannot change these measurements. Split a laboratory with both roles into a source vertex and a reader vertex. A common local link must be tested if those two roles are to be aligned.

Each directed link between the roles is a completely positive, trace-nonincreasing map from one qubit to one qubit, independent of the two choices. Success must have positive probability for every preparation. The success flag comes before the reader's choice, and the reader has no second input from the sender, the link or a correlated environment. Observed conditional frequencies combine all successes. A time stamp or a choice of subensemble cannot provide extra information. Distinct edges can use different channels and success rates. Parallel links are allowed.

These are physical hypotheses. Unmodelled shared randomness between source and reader, a hidden record going around the link, unequal instruments in different contexts, or selective acceptance after seeing the question can defeat the inference. They are reasons a test can fail. A failure would not disprove quantum mechanics.

Give the four buttons arbitrary labels in a fixed order, the columns of

```math
S=\begin{pmatrix}1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{pmatrix}.
```

The signs are contrasts for analysing a list of four numbers. No shape is assumed for the preparations. For each edge measure the twelve conditional expectations $E_{jp}=2\Pr(+\mid j,p,\mathrm{success})-1$. Compute

$$
M=\frac{\sqrt3}{4} E S^T,\qquad v=\det M .
$$

The determinant is a signed volume of three contrasts. This normalization makes its largest attainable magnitude one. Axis ordering and answer conventions can flip the signs of all links at one vertex. The product round a loop stays fixed.

## 2. Exact theorem for the volumes

A list of real edge volumes can occur **if and only if** the following conditions hold.

1. Each $|v_e|\le1$.
2. Retain just the links with $|v_e|>1/27$. Their signs multiply to positive one around every closed walk, including a return along a parallel link.

To test the second condition, assign a first vertex either sign. Transport it along the retained links, multiplying by the sign on each link. A conflict is exactly a negative closed walk. Otherwise this determines all relative signs in the connected component. It leaves one free global reversal per component. No statement is made about relative signs between disconnected components. A vertex with zero determinant for its own settings does not define a physical handedness.

**Scope of the converse.** It constructs data with the specified volumes. It need not reproduce every entry of an arbitrary supplied table or specified rates of successful transmission. Section 6 gives a family for which the full conditional tables are characterized. [Square](Square.md) gives an exact distance from an inconsistent target even when rival tables can be completely asymmetric.

## 3. Why an unknown device cannot enlarge the volume

Write a qubit density matrix as $(I+x\cdot\sigma)/2$, with real $|x|\le1$ and Pauli matrices $\sigma$. This three-coordinate representation follows here from the two-level quantum premise. It is a state-space representation. It makes no assumption about lengths between laboratories. A binary signed expectation is $\alpha_j+b_j\cdot x$ with $|b_j|\le1$. Put the three rows $b_j^T$ into $B$. First suppose the link is trace preserving. Write its action as $x\mapsto Tx+t$. With input columns $X=(x_1,\ldots,x_4)$ set $A=\sqrt3 XS^T/4$. The constant terms vanish because each row of $S$ sums to zero. Hence

```math
M=BTA,\qquad
\|B\|_F^2\le3,\qquad
\|A\|_F^2=\frac34\sum_{p=1}^4\|x_p-\bar x\|^2\le3 .
```

Here $\bar x$ is the average of the four inputs. The identity follows from $S^TS=4I-\mathbf1\mathbf1^T$. By the arithmetic-geometric mean inequality on the squares of the three singular values, $|\det A|,|\det B|\le1$. A channel maps the ball to itself. Subtracting the images of opposite pure inputs gives $`\|T\|_{\rm op}\le1`$.

The equality cases also say something about measurement. For $|v|=1$ the rows of $B$ must be orthonormal. The four states at the input of the trace-preserving part must be pure with zero mean and $A$ orthogonal. Consequently $X=AS/\sqrt3$ there. The regular tetrahedron follows from maximum volume. This describes the successful, filtered states if there is loss.

## 4. Why early loss cannot reverse the source orientation

For a success map $\Phi$ put $F=(\Phi^\dagger(I))^{1/2}$. If $F$ is singular and nonzero, all Kraus operators kill its common null line. Every successful input yields the same normalized output. Then $v=0$.

Otherwise write $\Phi(\rho)=\Psi(F\rho F)$ with $\Psi$ trace preserving and completely positive, using Kraus operators $K_i F^{-1}$ when $\Phi$ uses $K_i$. Normalize each filtered input before $\Psi$. If $A'$ denotes the contrast matrix of the normalized inputs, then

$$
\det A'=\frac{(\det F)^4}{p_1p_2p_3p_4}\det A,\qquad
p_i=\mathrm{Tr}(F\rho_i F)>0.
$$

Indeed augment each input column by a first coordinate one, its trace. The augmented determinant is a fixed nonzero multiple of the contrast determinant by the change of columns using the rows of $S$ and a row of ones. On Hermitian matrices the linear map $\rho\mapsto F\rho F$ has determinant $(\det F)^4$. In an eigenbasis with eigenvalues $a,b$ its four factors are $a^2,b^2,ab,ab$. Renormalization divides the four columns by $p_i$. Thus the orientation sign of $A$ survives every nonsingular filter although the volume can change. The norm bound applies anew to $A'$.

## 5. Where the number 27 comes from

Let $s_1,s_2,s_3$ be the singular values of the trace-preserving part $T$. When $\det T<0$, proper rotations of the input and output axes put $T$ in the form $-\mathrm{diag}(s_1,s_2,s_3)$. Proper rotations are implementable by qubit unitary conjugations. Apply the rotated map to one half of the normalized Bell state $(|00\rangle+|11\rangle)/\sqrt2$. Its overlap with the original Bell state is $`(1+\mathrm{tr}\,T)/4`$, as follows by expanding its projector as $(I\otimes I+X\otimes X-Y\otimes Y+Z\otimes Z)/4$. Translation makes no contribution. Complete positivity makes that overlap nonnegative. Thus

$$
s_1+s_2+s_3\le1,\qquad |\det T|\le(1/3)^3=1/27 .
$$

So on every edge with $|v|>1/27$, the channel determinant is positive. The sign of $v$ must equal the product of the source sign and the reader sign. Each vertex occurs an even number of times around a closed walk. This proves necessity.

The Bell state is a mathematical test for complete positivity. The laboratories in this experiment never need to prepare one. The negative determinant bound is a property of ordinary qubit channels. The network inference uses its combination with unknown endpoints, the filter identity and sign consistency.

## 6. Construct every allowed list

Take any consistent sign assignment $`a_i,b_j\in\{-1,1\}`$ on the retained graph. Use an orthogonal matrix $A_i$ with determinant $a_i$ to specify the four real Bloch vectors $A_i S/\sqrt3$. Similarly take three projective measurement rows from an orthogonal $B_j$ of determinant $b_j$. Negative signs here label preparations and measurements. No physical reflection channel is being assumed.

For edge $ij$ choose the real cube root $\lambda=(a_i b_j v_{ij})^{1/3}$. The sign rule puts $\lambda$ in $[-1/3,1]$. A Pauli mixture with identity weight $(1+3\lambda)/4$ and weight $(1-\lambda)/4$ on each other Pauli scales all three coordinates by $\lambda$. Its volume with those endpoints is exactly $v_{ij}$. This proves sufficiency even with no loss.

For specified conditional tables $E_e=q_e O_e S/\sqrt3$ with $0\le q_e\le1$ and orthogonal $O_e$, the same test is sufficient for the entire tables. Use $T_e=q_e B_j^T O_e A_i^T$. A proper orthogonal part gives a rotation followed by a scaling. If the orthogonal part is improper, $q_e\le1/3$. Negate the orthogonal part to obtain a proper rotation and use scaling $-q_e$. The input and measurement choices are shared across all their links. The borderline $q=1/3$ genuinely permits the reversal.

## 7. What information crosses the link?

For a channel implemented by measuring the signal and preparing a new state, write its outcome probabilities as $p_i(1+m_i\cdot x)$ with $\sum p_i=1$, $|m_i|\le1$ and its output vectors as $n_i$ with $|n_i|\le1$. Then $T=\sum p_i n_i m_i^T$. Its sum of singular values is at most one by the triangle inequality. Thus a retained edge cannot be such a channel. The stronger criterion in [Square](Square.md) can certify this even on some edges with small volume. This certification assumes the stated qubit interface. It does not exclude a larger classical message.

[Lean checks](Loop.lean) cover the three-axis bound after the Bell inequality, attenuation, the signed scalar feasibility and completion on arbitrary indexed links, Pauli weights and four-edge multiplication. The matrix and channel reduction, path argument and physical implementation are written proofs. [Integer checks](loop.py) compare the sign test to all endpoint assignments for 625 squares. [The simulation](filter.py) uses actual Kraus maps and preparations.

## Relation to existing work

Determinants as dimension tests are developed in [Batle and Bednorz](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.105.042433). Unknown preparation and readout enter [Jackson and van Enk](https://arxiv.org/abs/1508.05633) and [Veitia and van Enk](https://arxiv.org/abs/1810.05945). Tetrahedral preparations also arise in [Tavakoli and colleagues](https://arxiv.org/abs/1811.12712). See [Wolf and Cirac](https://link.springer.com/article/10.1007/s00220-008-0411-y) on channel determinants, [Ruskai](https://arxiv.org/abs/quant-ph/0302032) on qubit channels that destroy entanglement, and [Horodecki, Shor and Ruskai](https://arxiv.org/abs/quant-ph/0302031) on their measure-and-prepare representation. These connections locate the problem. A priority claim would require a separate literature review.
