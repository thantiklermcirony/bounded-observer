# When the clock and the detector speed up together

**R376 · Coupled detector and source labels · Working proof and reproducible example**

[Calculation](pulse.py) · [Saved results](pulse.txt)

A qubit can speed up, slow down and even stop along with its clock. Every sign record at that clock's rings can match a constant-speed device. A second independently running copy gives a way to distinguish the two. Merge the streams and keep only the source of each ring. In the finite model below, **701 consecutive labels distinguish the examples with both error probabilities below 0.4%**. The test requires neither elapsed times nor restarting a clock.

## 1. The physical assumptions

In a finite clock, ordinary transitions have generator $Q$ reversible for a positive probability row $\pi$. Counted transitions have nonnegative rates $J$, possibly including self-events. Put $k=J\mathbf 1$ and assume $`\pi J=\pi\mathrm{diag}\,k`$. Counted flux balances at each state even if individual counted transitions are directional. The full generator is $`Q+J-\mathrm{diag}\, k`$. Assume $`K=\mathrm{diag}\,k-Q`$ is positive definite in the $\pi$ inner product. This excludes a permanently silent closed class. The mean rate is $b=\pi k$. Immediately after a typical ring the clock state has row $`p=\pi\mathrm{diag}\,k/b`$ by incoming flux.

At state $i$ let the qubit's generator on observables be $D_i$. Each generator in this calculation preserves the maximally mixed state. A change of clock state changes the generator without kicking the qubit. The clock does not depend on the qubit. Thus this is one-way coupling with a stationary product input, despite dependence of the subsequent motion and delays. A sharp reading of $A=\sigma_z$ has the Lüders update. The signed correlation $c_n$ compares a first read at a typical ring with a read $n$ rings later. Intermediate rings leave the qubit alone.

### Two implementations

The [script](pulse.py) computes the four joint sign probabilities in complex density-matrix coordinates. For the first sign $\pm$, the unnormalized input in state $i$ is $p_i(I\pm A)/4$. Each next ring applies

```math
 (J^T\otimes I)\left[K^T\otimes I-\bigoplus_i D_i^*\right]^{-1}
```

to these blocks, where $`D_i^*`$ denotes the trace dual. This integrates the propagation with no ring until the next counted transition. At the end the script checks positivity of the outcome probabilities up to rounding, both marginals and the signed product.

Independently it uses real Bloch coordinates for observables. In orthonormal clock coordinates weighted by $\pi$, suppress tensor identities, write $D=\bigoplus_iD_i$, and set

$$
 u=K^{1/2}(\mathbf 1\otimes A)/\sqrt b,\quad V=K^{-1/2}JK^{-1/2},
 \quad H=(I-K^{-1/2}DK^{-1/2})^{-1},\quad U=2H-I .
$$

The observable inner product is normalized trace. Then $c_n=u^T H(VH)^{n-1}u$, $`\|u\|=1`$, $Vu=V^Tu=u$. The weighted Cauchy–Schwarz inequality for $J$ and the dissipativity of $D$ make $V,U$ contractions. For $v=Uu,w=U^Tu$, put $r=Vv,s=V^Tw$, $P=r+s$ and $R=u+s+U(u+r)$. The calculation verifies the identity

```math
 8c_3+2=\tfrac12(\|P\|^2+\|R\|^2)
   +2-\|r\|^2-\|s\|^2
   +\tfrac12(\|u+r\|^2-\|U(u+r)\|^2).
```

Expand the two squares and use $Vu=V^Tu=u$ to obtain the identity. Since $u^TP=4c_1-2$ and $u^TR=4c_2$, it gives

$$
 c_3+\tfrac14\ \ge\ (c_1-\tfrac12)^2+c_2^2.
$$

At $c_3=-1/4$ the identity forces $P=R=0$ and $`\|r\|=\|s\|=1`$. Thus $Ur=r-v-u$. Since $r-v$ is orthogonal to $u$ and $`\|Ur\|\le1`$, one has $r=v$ and $Uv=-u$. This proves the rotation statement in the transformed coordinates. These algebraic facts do not on their own imply constant speed relative to an outside clock.

## 2. Two clocks with identical sign histories

Label the clock states $0,1,2,3$. Choose uniform $\pi$ and

```math
 Q=\mathbf 1\mathbf 1^T/4-I,\qquad
 J=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&0&1&1\\0&1&0&3\end{pmatrix},
 \qquad k=(0,1,2,4)^T .
```

Thus $b=7/4$. Let the physical Hamiltonian in state $i$ be $k_i\sigma_x/2$, in units with $\hbar=1$. In state zero both hazard and rotation vanish. For the reference model keep $Q$ and use $J=(7/4)I$ and Hamiltonian $7\sigma_x/8$ everywhere.

Between events let the clock follow the ordinary chain and ring when the accumulated hazard $`\int k_{i(t)}\,dt`$ reaches an independent unit exponential threshold. At a ring choose the next state by $J_{ij}/k_i$ and draw a fresh threshold. The threshold is reached almost surely by the assumption on $K$. This realizes the specified generator. All Hamiltonians commute and the rotation angle over each interval equals that very threshold, including intervals with silent portions. Consequently the angles are independent unit exponentials even though physical delays need not be independent. For all $n\ge1$,

$$
 c_n=\mathrm{Re}\left(\frac{1+i}{2}\right)^n,\qquad
 \Pr(Y=y\mid X=x,n)=\frac{1+xyc_n}{2}.
$$

Because reading prepares a definite sign and the future thresholds are fresh, **all adaptive sign records based only on counts of intervening rings agree** between these devices. The two clocks each have mean interval $4/7$. For the variable clock the squared coefficient of variation is $309/118$, versus $1$ for the reference. Indeed the typical-event second moment is $2\pi K^{-1}\mathbf 1/b$. Here $`\sigma=\pi(I+\mathrm{diag}\,k)^{-1}\mathbf1=61/120`$, so $\pi K^{-1}\mathbf1=\sigma/(1-\sigma)$.

As a negative control, retain the original clock but put Hamiltonian $\sigma_y$ in the silent state. The angle no longer follows the accumulated hazard. Both numerical implementations give a three-ring match probability of about $0.38585517$ in place of $0.375$.

## 3. An independent clock can expose the variation

Take two identical **independent** copies of a stationary clock from section 1. Let $p_{\rm same}$ be the probability that the next ring in the combined stream is from the source that just rang, at a typical combined event. Call that source the first one. Its post-event law is $p$. The other clock has ordinary stationary law $\pi$ by independence. Define $`w_\lambda=\|P_\lambda\mathbf1\|_\pi^2`$ with $P_\lambda$ the spectral projections of $K$. These weights sum to one and have mean $b$. Let $L,M$ be independent draws from them. The survival seen at an ordinary time is $S(t)=\mathbb E e^{-Lt}$. At an event the survival is $G(t)=\mathbb E[L e^{-Lt}]/b$.

Integrating the density of the first source's next ring against the second source's survival and symmetrizing gives

```math
 p_{\rm same}=\int_0^\infty -G'(t)S(t)\,dt
 =\frac1b\mathbb E\frac{L^2}{L+M}
 =\frac12+\frac1{4b}\mathbb E\frac{(L-M)^2}{L+M}.
```

Thus $p_{\rm same}=1/2$ precisely when the spectral measure on $\mathbf1$ is a single atom. This says $K\mathbf1=b\mathbf1$, i.e. hazard is constant at every state. The test uses the balance of marked flux, reversibility between marks and independence of copies. It does not require independent successive waits within a copy.

### Quantitative interpretation

Put $d=p_{\rm same}-1/2$. Cauchy–Schwarz gives $\mathbb E|L-b|\le\mathbb E|L-M|\le b\sqrt{8d}$. The opposite ordering of $L$ and $e^{-Lt}$ gives $S\ge G$. The difference is bounded by $`\mathbb E[(b-L)_+]/b\le\sqrt{2d}`$. Since $S'=-bG$ and $S(0)=1$,

$$
 0\le S(t)-e^{-bt}\le\sqrt{2d}(1-e^{-bt}),\qquad
 |G(t)-e^{-bt}|\le\sqrt{2d}.
$$

If $\lambda_{\max}$ bounds the eigenvalues of $K$, then $`\mathrm{Var}_\pi k=\mathrm{Var}\, L\le4b\lambda_{\max}d`$. No bound on the size of this raw variance follows from the displayed estimate without a rate bound.

For the four-state example direct rational solution gives

$$
 p_{\rm same}=(p\otimes\pi)(K\otimes I+I\otimes K)^{-1}(k\otimes\mathbf 1)
 =\frac{2869245}{4546528}\simeq0.631084863.
$$

The constant clock gives $1/2$. With 400 independent stationary pairs, choosing the variable model at 227 or more repeated labels gives errors at most $0.003985$ and $0.004424$ by exact binomial tails at $1/2$ and $0.63$. Consecutive pairs from the variable clock share information. The next test accounts for this directly.

## 4. One uninterrupted stream

Collect 701 consecutive source labels. For the two specified models choose the variable clock if **at least 386 of the 700 adjacent pairs** have equal labels. The comparison needs the previous label, a repeat counter and a sample counter.

For the constant model the future winning labels are independent fair bits. Given the first label, the map from future bits to repeat indicators is bijective. The upper tail is therefore $2^{-700}\sum_{j=386}^{700}\binom{700}j<0.003621$.

For the variable model put the source that just rang first in the ordered pair of hidden states $(i,j)$. Let $F$ exchange the two coordinates and define the tilted transition on functions by

$$
 T(z)=(K\otimes I+I\otimes K)^{-1}
       [z(J\otimes I)+(I\otimes J)F] .
$$

A repeat multiplies the path weight by $z$. A different source swaps the coordinates. For $N$ repeats in the next 700 transitions the vector of conditional expectations of $z^N$ is $T(z)^{700}\mathbf1$. The [rational certificate](pulse.py) verifies $T(z)h\le r h$ entrywise at $z=81/100$, $r=88313/100000$, for the following positive vector in row-major order,

```math
 h=\mathrm{vec}_{\rm row}
 \begin{pmatrix}
 110940&118120&118115&117965\\
 107772&123347&127900&131508\\
 103669&122016&128802&134582\\
 100000&119242&127355&134927
 \end{pmatrix}.
```

Its largest entry divided by its smallest is below $1.35$. Positivity and Markov's inequality give, for **every** starting pair of hidden states,

```math
 \Pr(N\le385)\le1.35\,r^{700}/z^{385}<0.003810 .
```

The vector was found by numerical power iteration. The bounds use rational arithmetic. This is an error guarantee for these two models under the stated observation protocol. A repetition rate alone does not identify an arbitrary variable clock.

## 5. What can defeat this test?

If both clocks share a hidden speed process, their intensities may always rise and fall together. For example, drive two conditionally independent Poisson streams at the same nonconstant, strictly positive bounded exogenous rate. Given the rate path the labels remain independent fair bits. Averaging over that path preserves this law. A common change of time can be physically invisible to the available records. Independent copies are a physical premise of the test.

## Reproduction

Run `python -B pulse.py` with Python 3.11 and NumPy 2.3.3. The [saved report](pulse.txt) checks the exact four-state comparison and the two finite error calculations. It also compares both implementations at eight event counts for 480 seeded qubit-clock systems, including directional transitions, silent states and noncommuting Hamiltonian, dephasing and depolarizing terms. The random cases test the matrix formulas at finite precision. The qubit example and source argument are written proofs for review. No physical data were collected.
