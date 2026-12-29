# Can a room of clocks agree without being told how to move?

**Daniel John Murray · R396 · Mathematical draft**

[Guide](README.md) · [Contact estimate](Contact.md) · [Checks](agreement.py) · [Output](agreement.txt)

No frequency, generator, axis of free motion or correct travelling clock is supplied in this experiment. Pick two sites in one finite quantum system, make a small change to how they meet and watch what becomes of a mark on just one of them.

**If even one pair has no joint term in the free generator**, exact agreement on a connected set of comparisons forces the sites to run under copies of a single one-site Hamiltonian. If every pair may interact, exact agreement allows a collective motion as well. One such motion has extensive interaction strength yet hides perfectly at the inspection time. A second incommensurate delay removes that ambiguity. Approximate agreement has a quantitative bound involving the comparison graph's spectral gap.

## 1. Experiment in a single system

Let $N\ge2$ distinguishable two-level sites have unknown constant generator $H$. There is no distinguished source or reader register. For each trial choose an edge $e=ij$ of a connected simple comparison graph, with $i$ its marked endpoint. Include both orientations. The graph specifies **permitted tests**. The free interactions need not respect it. Fix a duration $T>0$ and a contact magnitude $0<\lambda\le1/16$.

Every site starts tracial except $i$. Mark $i$ by preparing one of the six signed Pauli directions at a common nonzero polarization $r\le1$. Evolve with one of
$$
 U_b=\exp[-i(TH+bW_e)],\qquad b=0,\lambda,-\lambda ,
$$
where $W_e$ exchanges the two tensor factors. Measure one Pauli direction on $i$ at the end. Use independent repetitions. The same preparations, frames and integrated contact scale are required across settings. The free terminal rotation is **unknown**. There is no opening of the system between preparation and reading.

Write $\tau$ for normalized trace, $`\|D\|_2^2=\tau(D^\dagger D)`$. From oriented input differences divided by $2r$ in output **means**, determine the real $3\times3$ response matrices

```math
 M_b[a,c]=\tau(P_{i,a} U_b P_{i,c} U_b^\dagger),\quad a,c\in\{X,Y,Z\}.
```

Define

```math
 \zeta_i=3-\|M_0\|_F^2,\quad
 Z_e=\tfrac14(1+\langle M_0,(M_\lambda+M_{-\lambda})/2\rangle_F),
 \quad Z_* =1-\tfrac34\sin^2\lambda .
```

Test for $\zeta_i=0$ and $`Z_e=Z_*`$ on every oriented edge. Separate rotations of the preparation and measurement coordinate frames cancel from these statistics if common to all three settings. The chosen physical swap still identifies the two local spaces. Inconsistent identifications around loops are a different problem.

## 2. What the local records certify

With $\Pi_i$ the tracial orthogonal projection on the three traceless single-site Pauli operators,

```math
 \zeta_i=\sum_c\|(1-\Pi_i)U_0 P_{i,c}U_0^\dagger\|_2^2 .
```

Thus $\zeta_i$ measures loss to nonlocal operators at the endpoint. In the interaction picture of $H$, let $J(v)=e^{ivTH}W_e e^{-ivTH}$. Define

```math
 V_e=\tfrac12\int_0^1\!\!\int_0^1\|J(v)-J(w)\|_2^2\,dv\,dw.
```

The measurements enforce

```math
 \boxed{ V_e\le B_e :=
 \frac{2}{\lambda^2}\left(Z_e-Z_*+\frac{\sqrt{3\zeta_i}}4\right).} \tag{1}
```

Use either orientation, or the smaller of their upper bounds. These expressions refer to exact means. With finite samples, confidence limits on the input and output means must be propagated before exclusion.

**Proof.** In the tracial operator inner product the full responses satisfy
$$
 \sum_c\langle U_0P_{i,c}U_0^\dagger,U_bP_{i,c}U_b^\dagger\rangle
 =\sum_c\tau(P_{i,c}(U_0^\dagger U_b)P_{i,c}(U_0^\dagger U_b)^\dagger).
$$
Using only their projected inner product omits at most $\sqrt{3\zeta_i}$ by Cauchy–Schwarz, since each full response has squared norm one. Averaging signs, adding one and dividing by four gives the interaction-picture Bell return within $\sqrt{3\zeta_i}/4$ of $Z_e$ by [the Bell identity](Contact.md). Here one purifies the tracial input on every site, including the marked one. On this vector, $J(v)$ has expectation $1/2$ because the normalized trace of a two-qubit SWAP is $1/2$. Its vector variance is exactly $V_e$. Apply the general contact lemma, which allows the tested site to interact with the rest even in the absence of the contact. The Bell return is at least $`Z_*+\lambda^2 V_e/2`$. This proves (1).

## 3. The exact ambiguity

When all tests pass, (1) forces $J(v)$ constant by continuity. Hence $[H,W_e]=0$ for every tested edge. Transpositions on a connected graph generate every permutation, so $H$ is permutation invariant.

Also $U_0$ maps every one-site matrix algebra onto itself since $\zeta_i=0$ for all $i$. Every automorphism of a full matrix algebra is inner. After removing those one-site unitaries the remaining operator commutes with every local matrix, hence is a scalar. Thus $U_0$ is product, and permutation invariance makes the local actions identical up to phases. Conversely if $H$ is permutation invariant and $U_0$ is product, the free local projection loses nothing and the contact is constant SWAP in the interaction picture. The observed tests pass. Therefore **the exact solution set is**
$$
 [H,W_e]=0\ \text{for every tested edge},
 \qquad e^{-iTH}=e^{i\phi}u^{\otimes N}.
$$

Suppose at least one pair of sites is absent together from the support of every nonzero Pauli word of $H$. A word of weight at least two would have a permutation carrying two of its sites to that missing pair. Its coefficient must be the same, a contradiction. Only one-site words and the scalar remain. Thus
$$
 \boxed{H=cI+\sum_{j=1}^N h_j,\quad h_j\text{ the copy of one common traceless }2\times2\text{ Hermitian }h.} \tag{2}
$$
The missing pair need not be known by name. Its existence is an extra physical premise. Equation (2) permits $h=0$. Nontrivial observed free motion excludes that case given calibrated input and output axes. One delay does not determine the branch of the logarithm.

**Counterexample.** Let $D=\sum_j(I-Z_j)/2$, the excitation number. The generator
$$
 H=\frac{2\pi}{T}\left|D-\lfloor N/2\rfloor\right|
$$
is permutation invariant and returns exactly to identity at $T$. Its values on the two extreme words and a central word cannot all be approximated by an affine function of $D$ to $o(N/T)$. Symmetrizing any additive approximation and taking its sign-basis diagonal cannot increase operator error. This generator with an extensive nonadditive part passes exactly. Adding the same one-site $Z$ field everywhere gives examples with nontrivial free endpoint motion.

**Two waits.** If the tests hold at $T_1,T_2$ of irrational ratio, $e^{-itH}$ is product at every integer combination of the waits, including negative combinations. These times are dense and the product-unitary set is compact. Thus all real times preserve each one-site algebra. Differentiate at zero. The commutator of $H$ with every one-site operator stays on that site. In a Pauli expansion each nonidentity pattern off that site must have a local coefficient commuting with every local matrix, hence scalar. This eliminates all multi-site terms. With permutation invariance we recover (2) without the missing pair. With calibrated input and output axes the two exact free rotations fix the common traceless generator since their dense products fix the continuous action on the entire one-site algebra. No finite precision claim about irrational timing follows.

## 4. Approximate records and the geometry of comparison

Assume the Pauli expansion has order at most $k$ and the absolute sum of coefficients touching a site is at most $J$ there. Scalars do not count. Let $\mathcal S H$ be the permutation average, $\gamma$ the second eigenvalue of the **unnormalized** Laplacian of the comparison graph and $b=2J\sqrt{(k+1)(2k)}$. Then

```math
 \boxed{\|H-\mathcal S H\|_2^2\le
 L:=\frac{10(1+b^2 T^2)}{\gamma T^2}\sum_e B_e .} \tag{3}
```

Use one bound per undirected edge. The graph here describes the observer's ability to compare, not a prior metric on space.

To prove this, the tracial spectral representation of $V_e$ weights each squared matrix element of $W_e$ by $1-\mathrm{sinc}^2((E_j-E_l)T/2)$, with $\mathrm{sinc}(x)=\sin(x)/x$. Its second frequency moment is $`\|[H,W_e]\|_2^2`$. The commutator is supported on words of weight at most $k+1$. The Pauli row and column bound of [Rigidity, section 3](Rigidity.md) gives operator norm at most $b$ for the commutator map on those words. Thus the fourth moment is at most $b^2$ times the second. Using the same scalar inequality and Cauchy–Schwarz as there gives

```math
 \|[H,W_e]\|_2^2\le20(1+b^2 T^2)V_e/T^2.
```

The [interchange spectral gap theorem of Caputo, Liggett and Richthammer](https://arxiv.org/abs/0906.1238) implies

```math
 \gamma\|H-\mathcal S H\|_2^2\le
 \tfrac12\sum_e\|H-W_e H W_e\|_2^2.
```

Apply the theorem to the matrix-valued function on permutations given by conjugating $H$, one real coefficient at a time. Right transpositions have the same difference norm at every permutation. Since $`\|H-W_e H W_e\|_2=\|[H,W_e]\|_2`$, this proves (3).

Let $\rho$ be the fraction of unordered site pairs that occur together in some term of the *free* generator. If $\rho<1$, the squared distance to (2) is at most $L/(1-\rho)$. Indeed in any permutation orbit of words of weight at least two, the fraction that can have a nonzero coefficient is at most $\rho$. Choose two uniformly distinguished positions in a word's support before permuting. Their images must be one of the allowed pairs. Cauchy–Schwarz then bounds the squared norm of the orbit average by $\rho$ times the squared orbit norm. The one-site part has exactly its common-field average as its symmetric projection. This explains why just one missing pair is enough for exact equality but can give a poor stability guarantee.

## 5. One sufficiently short wait removes the collective loophole

There is a different way to exclude the counterexample without a missing pair or a claim of perfect irrational timing. Retain the order and incident bounds and let $b_0=2J\sqrt{k(2k-1)}$. If $(b_0+2J)T\le1$, then

```math
 \boxed{\displaystyle
 \inf_{c,h}\|H-cI-\sum_i h_i\|_2^2
 \le L+\frac{\sum_i\zeta_i}{4T^2}.} \tag{4}
```

Here all $h_i$ are copies of the same $h$. In particular exact agreement forces the common additive law at one such wait. With calibrated frames the local generator then has $`\|h\|_{\rm op}T\le JT<\pi/2`$, so even the branch ambiguity is absent.

**Proof.** Split $H=D+V$ into scalar and one-site terms $D$ and all higher terms $V$. For each marked site let $Y_c(s)=[V,e^{-isD}P_{i,c}e^{isD}]$ and use the square sum of tracial norms over the three axes. The stack $Y(s)$ is an orthogonal rotation of the stack at zero. Its norm $a_i$ satisfies

```math
 a_i^2=8\sum_{\alpha:\ i\in\mathrm{supp}\,\alpha,\ |\alpha|\ge2}v_\alpha^2,\qquad
 \|Y(s)-Y(0)\|_{\rm stack}\le2Js\,a_i.
```

Each incident word anticommutes with two of three axes. The rotation speed comes from the one-site field. All words of $Y$ have weight between two and $k$. The $D$ evolution is local. Variation of constants expresses the difference from it as the integral of $-iY(s)$ evolved for a further $T-s$ under $H$. Replacing that evolution by identity costs at most $(T-s)b_0 a_i$ in the integrand by the restricted commutator norm. Replacing $Y(s)$ by $Y(0)$ costs at most $2Js a_i$. Project off the local algebra. The leading term $-iT Y(0)$ survives unchanged and the errors cannot grow, so
$$
 \sqrt{\zeta_i}\ge T a_i[1-(b_0+2J)T/2]\ge T a_i/2 .
$$
Every nonlocal term is counted at least twice. Hence $`\sum_i\zeta_i\ge4T^2\|V\|_2^2`$. Bound the dispersion of the one-site terms by (3) and add the orthogonal squared errors.

These bounds use **normalized tracial** error. They need not bound the maximum error on rare configurations without further assumptions. For fixed local bounds and duration, converting mean edge error to error per site costs a factor $|E|/(N\gamma)$ in (3). The complete graph keeps this factor bounded. It grows quadratically on a path. This is a property of the available comparisons. It does not establish the spatial dimension of nature.

## 6. What has been supplied?

The type of generator in (2) was a reference input in [Return](Return.md). Here the form follows from exact records and one of three conditions, namely a missing interaction pair, two incommensurate waits or a sufficiently short calibrated wait under bounded interactions. The axis and frequency can be inferred from the resulting rotations when their frames and logarithm branches are fixed. The test does not require a preferred free rotation in advance.

The finite tensor factors, available SWAP, clock for setting the wait, tracial preparations, repeatability and ability to compare records are still given. The test is conditional and could fail. No reason has been given that the universe must prepare the observed extremum. No general interaction law for the world, matter content, geometry or consciousness follows. [The numerical checks](agreement.txt) use small synthetic systems only.
