# Recovering an interaction network with permanent local contacts

**Daniel John Murray · Bounded Observer · R390 · 29 December 2026 · Written theorem with selected Lean steps**

[Graph theorem](Range.md) · [Algebra](Lag.lean) · [Checks](permanent.py) · [Results](permanent.txt) · [Guide](README.md)

Leave one sensor in contact with a system here. Leave a second contact in one of three states there. Do nothing during the wait. Read one bit here. How soon can the far contact affect the reading?

**For the networks specified below, the first nonzero power of that effect counts interaction links.** A second test at the same endpoint calibrates the far contact before it is used. Reversing the experiment relates the observers' local units. A local comparison of the two orientations of a contact distinguishes two networks that give identical probabilities for every tracial sequence of exchange signs.

This removes scheduled intermediate gates, including a timed gate at a distant endpoint. It retains two identical copies, initial preparation, local access, repeatable settings, small observation intervals and the ability to compare the resulting probabilities. Even the two copies are one of the main physical assumptions.

## 1. One constant generator

Take the two tracial copies, site exchanges $F_a,F_b$, free generator $G$ and superoperator $L X=-i[G,X]$ of [Range](Range.md). Site $a$ has a pointer qubit initially in $`|+_X\rangle`$ with a positive local scale $u_a$. Site $b$ has a three-state program with diagonal entries $-1,0,1$ in $Q_b$ and scale $v_b>0$. Use
$$
\mathcal H=G+u_a Z_{\rm pointer}F_a+v_b Q_b F_b . \tag{1}
$$
Labels on distinct factors imply tensor products. The program stays in its chosen eigenstate. The three bias settings use the **same Hamiltonian**. Additional control registers can select the endpoint, retain a copy of the initial setting, or select among a finite number of pointer amplitudes. No matrix element in the apparatus joins $a$ to $b$. All interactions between stations must traverse the tested system.

At the end read the pointer in the $X$ basis. It is an internal signal, available at inspection. It is not a permanent memory of the value at a past moment. Section 7 explains how to keep a copy with a separate clock if needed.

Use normalized trace $\tau$ on the doubled source and write $u=u_a$, $`w\in\{-v_b,0,v_b\}`$. The pointer coherence is governed by the two source generators $G+wF_b\pm uF_a$. Hence its mean $X$ is

```math
C_w(t)=\mathrm{Re}\,\tau\left(
 e^{-it(G+wF_b+uF_a)}
 e^{it(G+wF_b-uF_a)}\right).
```

In the Hilbert space of matrices define $M_b X=-i[F_b,X]$, $`A_a X=-i\{F_a,X\}`$ and $T_w=L+wM_b+uA_a$. These are skew-adjoint for the normalized Hilbert–Schmidt inner product. The two-sided evolution on the identity gives

```math
C_w(t)=\mathrm{Re}\,\langle I,e^{tT_w}I\rangle
=\sum_{k=0}^\infty\frac{(-1)^k t^{2k}}{(2k)!}\|T_w^k I\|_2^2 . \tag{2}
```

The generator remains fixed even if the pointer is disturbed by the source. The physical inputs need no spatial coordinate or chosen spin direction on any system site.

## 2. Counting links

For distinct $a,b$ put

```math
r=\min\{j>0:[F_b,L^j F_a]\ne0\},\qquad
\Gamma_{ab}=\tfrac14\|[F_b,L^r F_a]\|_2^2 .
```

These are exactly the symmetric order and mass of [Range](Range.md). For a network of qubits with pairwise couplings, $r$ equals shortest graph distance if at least one shortest path has interaction matrices of rank at least two on every bond. In particular this holds simultaneously for all pairs if every bond has rank at least two. In a general system it is an order of dynamical influence. Purely commuting links can conceal entire routes.

For finite $r$, the contrast formed by mixing equally the two biased settings and subtracting the zero setting satisfies
$$
\boxed{\displaystyle
D_{ab}(t)=\frac{C_{+v_b}(t)+C_{-v_b}(t)}2-C_0(t)
=\frac{(-1)^{r+2}16 u_a^2 v_b^2\Gamma_{ab}}{(2r+4)!}
 t^{2r+4}+O(t^{2r+6}).} \tag{3}
$$
If there is no such $r$, the contrast vanishes identically.

To prove this, $T_0 I=-2iu F_a$. Each term in $T_0^j I$ is a product of $L^k F_a$ factors up to scalars. The product rule implies that the highest possible derivative is $j-1$, occurring only in $-2iuL^{j-1}F_a$. All terms with another insertion of the anticommutator have fewer derivatives. Thus $M_b T_0^j I=0$ through $j=r$, and at $j=r+1$ it equals $-2iu M_b L^rF_a$. The three paths first differ in their vectors at $j=r+2$. They have the form $x$, $x+y$ and $x-y$ with $`\|y\|_2^2=16u_a^2 v_b^2\Gamma_{ab}`$. The parallelogram identity cancels the mixed term in (2). [Lag.lean](Lag.lean) formalizes this last recurrence and the even and odd norm identities over a real inner product space. Use the real part of the matrix inner product here.

The exponent has an operational cost. For adjacent sites the earliest effect is sixth order. For two links it is eighth order. A short wait suppresses the very signal needed to identify the order. For example, if each $`\|T_w\|\le B`$ the absolute remainder in (3) is at most $2(Bt)^{2r+6}/(2r+6)!$ by Taylor's theorem through the next odd degree and unitarity. Estimating a contrast of size $\delta$ to fixed relative precision from independent binary observations can require a very large experiment. A sufficient sample count per setting for absolute contrast error below $\delta/2$ with failure probability at most $p$ is $32\log(6/p)/\delta^2$, by bounding the three mean errors by $\delta/4$.

## 3. A local reference and an independently calibrated bias

Supply at each endpoint a companion pointer rotating under $u_a Z$ and prepared in the same plus state. The chance of minus after the wait is $z_a(t)=\sin^2(u_a t)$. Equivalently, use a calibration setting in which $F_a$ in the pointer contact is replaced by identity. Equality of those two local coefficients is an explicit calibration premise. It is sufficient for all comparisons below. No observer has to know $u_a$ in external units. For the leading power alone one can also use $(1-C_0)/2=z_a+O(t^4)$.

At each site repeat the even contrast locally by setting $b=a$. Write $`N_a=\|LF_a\|_2^2`$. Since $F_a^2=I$, $LF_a$ anticommutes with $F_a$, and $`\|M_a LF_a\|_2^2=4N_a`$. Equations (2) and the same first-difference argument give
$$
C_0-\cos(2u_a t)=\frac{u_a^2 N_a}{6}t^4+O(t^6),\qquad
D_{aa}=-\frac{u_a^2 v_a^2 N_a}{45}t^6+O(t^8).
$$
For the first formula use $T_0^2 I=-2iu_a LF_a-4u_a^2 I$. If $N_a>0$ the observer can infer the ratio

```math
q_a^2=\left(\frac{v_a}{u_a}\right)^2
=-\frac{15}{2}\,
\frac{\lim D_{aa}/z_a^3}{\lim(C_0-\cos(2u_a t))/z_a^2}. \tag{4}
```

A site with no motion visible to the exchange fails this calibration. Any finite influence order guarantees $N_a>0$.

## 4. A common scale from both directions

For deterministic repeatable waits the power of $z_a$ in (3) is $r+2$. Write $L_{ab}=\lim D_{ab}/z_a^{r+2}$ and set
$$
J_{ab}=\frac{(2r+4)!}{16q_b^2}|L_{ab}|=
\frac{u_b^2\Gamma_{ab}}{u_a^{2r+2}},
\qquad
\frac{u_b}{u_a}=\left(\frac{J_{ab}}{J_{ba}}\right)^{1/(2r+4)} . \tag{5}
$$

The reversed run can use entirely different local delays. The equality follows from symmetry of the mass. Along a connected network all rates follow up to one common factor. Around each loop the directed ratios must multiply to one. Each link then gives $\Gamma_{ab}$ in this common unit. There is no synchronization of clock origins here.

**Unknown timing fluctuations.** In a given comparison allow any positive random wait supported in $(0,\eta]$ with $\eta\downarrow0$, common to local replicas in the run. The schedule must be independent of the initial quantum preparations and randomized settings. Each outcome may depend on the wait. Repeat all settings in a contrast with the same schedule law. Replace each limit of a ratio of order $k$ by the ratio of the averaged numerator to $\mathbb E z_a^k$. Obtain the denominator by using $k$ noninteracting reference pointers and counting the event that all give minus. Conditional on the wait they are independent. This needs a shared readout event at a single station.

The relative remainder of a nonzero leading term is $O(\eta^2)$ uniformly, so the limits are unchanged. For an unknown order the ratio $|\mathbb E D_{ab}|/\mathbb E z_a^k$ tends to zero for $`k<r+2`$, a positive finite constant at equality, and infinity for $k>r+2$. This follows by comparing successive moments using $z_a\le u_a^2\eta^2$. These are limits across measurement settings. A small reading caused by an unknown whole turn cannot be substituted for a genuinely short wait.

## 5. The sign of a leaf interaction

Suppose a leaf $a$ has one bond $`g\,\sigma_a^\top O\sigma_c`$ with $O\in SO(3)$ and there are no onsite fields. Use simultaneous frame changes across the copies to set $O=I$. Compare the two bias signs at that **same** site. The odd difference is
$$
\boxed{\displaystyle C_{+v_a}(t)-C_{-v_a}(t)=
\frac{16}{15} u_a^2 v_a g^3 t^6+O(t^8).} \tag{6}
$$
Thus its sign at short times determines the sign of the bond relative to a known sense of exchange bias. From the coefficient divided by $z_a^3$ and (4) it gives $g/u_a$ by a real cube root.

Here is the coefficient calculation. Through order two the vectors in (2) are independent of $w$. At order three they are
$$
-2iu_a\left(L^2F_a-4u_a^2F_a+wM_a LF_a\right).
$$
Use $`\{F_a,LF_a\}=0`$. The term proportional to $F_a$ is orthogonal to $M_a LF_a$. Only the incident bond contributes to $\langle L^2F_a,M_a LF_a\rangle$, because a bracket reaching a further site leaves a traceless factor there. For clarity, write $A=F_a$, $R$ for the sum of the two swaps along the incident bond in the separate copies and $Z=[R,A]$. The doubled bond is $2gR$ up to a scalar. Hence the cross term is

```math
8g^3\,\tau([R,Z][A,Z])=-48g^3 .
```

The finite trace is $-6$ on four qubits. It can be obtained by ordinary permutation multiplication with trace $`2^{\#\mathrm{cycles}-4}`$ per permutation, or by the [integer matrix calculation](permanent.py). The difference of the two squared third vectors is $16u_a^2v_a$ times this cross term. Multiplying by $-1/6!$ gives (6).

This is a distinct operation from unassisted sign projections. If all exchange biases are reversed together with the tested dynamics, the global orientation remains a convention for these real readouts. The sign information comes from maintaining a reference across the two explanations.

## 6. Recovering the tree without an external clock display

The [tree reconstruction](Range.md) uses leaf distances, path products and moments of the leaf exchange autocorrelations. The first two are supplied by (3) and (5). Here is how to get the moments from (1). With the bias off, vary the pointer strength among known nonzero multiples $c$ of $u_a$. From (2) the coefficient at degree $2k$ in ordinary duration is a polynomial of degree at most $2k$ in $c$. Its quadratic term is

```math
\frac{(-1)^k4u_a^2}{(2k)!}\|L^{k-1}F_a\|_2^2 .
```

Indeed $T_0^k I$ starts at degree one with $-2icu_a L^{k-1}F_a$. A finite list of $2k+1$ distinct amplitudes suffices to interpolate. Smaller menus may suffice.

To extract the duration coefficients without numerical timestamps, use the reference probability $z=\sin^2(u_a t)$. Each even analytic response $C$ is analytic in $z$ near zero. Once coefficients $b_0,\ldots,b_{j-1}$ are known, recover

```math
b_j=\lim_{\eta\downarrow0}
\frac{\mathbb E C-\sum_{i<j} b_i\,\mathbb E z^i}{\mathbb E z^j}.
```

The next term relative to the denominator is uniformly $O(\eta^2)$. This includes deterministic waits. Substitute the power series for $z$ as a function of $u_a t$ to recover duration coefficients in that unit. Equation (5) relates the units. Interpolation then gives every required exchange moment. The method requires exact probabilities or controlled extrapolation and can be badly conditioned.

Consequently, in the tracial, two-copy model with these additional local controls one can recover an entire hidden isotropic tree from its leaves, up to site frames and one scale, in either of the following cases.

* For one common bond sign, arbitrary hidden chains are allowed. The leaf sign readout selects the common sign.
* For mixed signs, no hidden degree-two vertices and generic magnitudes, the relative signs come from the moment argument in [Range](Range.md). A single oriented leaf test selects the remaining common reversal.

This does not solve mixed signs on every tree or distinguish arbitrary networks with identical boundary data. In particular the commuting-chain examples in [Range](Range.md) lack the required rank condition. Contrast exponents count links of the assumed tensor interaction graph. A metre, a universal speed and a Lorentzian metric have not been inferred.

## 7. Can the record wait?

In (1) the pointer is read once at an uncertain short time. The [autonomous reader](Inside.md) can instead copy that pointer into a local memory with a single controlled gate. The clock can be attached entirely at $a$. The program at $b$ remains fixed. This adds no interaction between endpoints. The resulting answer is available for a later inspection window. This implementation uses a supplied scale and a bound on the total drift.

For a fixed network, let the desired copy time $s$ tend to zero, keep the inspection window fixed and measure times in one fixed unit. In the bound of [Inside](Inside.md) the margin can be $s$. Choose the packet width $h=O(s^{r+4})$. The probability error is
$$
O\big(h^2/s+h^{5/2}/s^{7/2}\big)=o(s^{2r+4}).
$$
Thus for each finite order a sequence of finite, strictly endpoint-attached readers preserves the leading signal. The equipment grows as the wait shrinks. This is a family of experiments, with no claim that one fixed finite reader reaches arbitrarily fine times. A known upper bound on the relevant orders can replace $r$ in the design. This argument for delayed records uses deterministic appointments. It is separate from the shared random-wait argument.

## 8. Numerical and experimental scope

[The script](permanent.py) checks 12 exact endpoint cases, the odd sign coefficient, the remote mass and the quadratic extraction for the second moment. It directly diagonalizes the two conditional evolutions for a three-site chain with weights 1 and 2 and pointer rates 1 and 2 in both orientations, taking each local bias scale equal to its pointer rate. The remote prediction is $D/t^8\to32/105$. The two local odd coefficients tend to $16/15$ and $1024/15$. [Results](permanent.txt) are synthetic. Powers as high as eight make the test sensitive to uncontrolled instrument drift and require a precision analysis before experimental use.

Related approaches include [Chen and Lucas on operator growth and graphs](https://arxiv.org/abs/1905.03682) and [Burgarth and Maruyama on indirect Hamiltonian identification](https://arxiv.org/abs/0903.0612). Here the observable is the change in the reading of a local pointer under a fixed, remote exchange bias. The tracial preparation, controls, references and two-copy assumption should accompany the result whenever quoted.
