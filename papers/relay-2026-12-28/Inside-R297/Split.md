# Does splitting a packet measure the number of states?

Daniel John Murray · Bounded Observer · R297 · 27 December 2026 UTC

[Guide](README.md) · [Formal core](Record.lean) · [Calculations](split.py) · [Results](split.txt) · [Try the test](index.html)

A body can lose the same energy in one piece or two. If the odds multiply, are we really counting states? A single successful comparison can mislead us. The answer changes again when the interaction is allowed to vary between trials.

**Main results under the binary model below**

- With fixed interactions and strictly decreasing sector dimensions, the product rule at two and four contacts forces complete loss of the initial sector's influence on the next sector probabilities in one contact.
- With an unknown distribution of interactions, every averaged product comparison at every positive integer length can pass while each individual interaction retains some memory.
- If the split legs together use at most $m$ distinct positive squared memory factors, the first $2m+1$ even lengths suffice. This is sharp for the initial sequence of even lengths.
- Two additional paired observations at the level of population statistics remove the need to know $m$. Keep the same setting for two fresh runs and test for covariance on each split leg.

The motivation is an internal calculation on gravitational emission. The proof concerns what an observer can infer from a calibrated finite device. It does not identify a black hole with such a device.

## 1. Define the comparison before testing it

Take three mass levels with dimensions $d_0>d_1>d_2>0$. Each direct or split comparison uses a separate closed two-sector contact. A packet is resolved to one radiation state. For a contact let the initial sector have dimension $n$ and the other sector $`m'<n`$. Put $a=m'/n$. Thus the three ratios are

$$
 q=d_1/d_0,\qquad r=d_2/d_1,\qquad s=d_2/d_0=qr.
$$

Use the same energy-conserving unitary for successive contacts on that edge. Start uniformly in the initial sector. Keep the packet available for reabsorption. Between contacts remove cross-sector coherence and randomize uniformly **inside** each sector. There is no additional sector. These are explicit experimental controls. Sending out fresh packets, applying a coherent power of the same gate or averaging over an unknown environment would in general be different tests.

Let $E,A$ be the two single-contact transition probabilities. Unitarity and the trace count in [Balance](Balance.md) give $E=aA$. Take $E>0$. Write $x=1-E-A$, so $-a\le x<1$. The difference in final sector populations from the two possible initial sector populations is multiplied by $x$ in each contact. Starting with zero population in the packet sector gives

$$
 p_a(k)=\frac{a}{1+a}(1-x^k),\quad
 O_a(k)=\frac{p_a(k)}{1-p_a(k)}=a f_a(x^k),\quad
 f_a(h)=\frac{1-h}{1+ah}.
$$

Indeed $p_a(k+1)=E+xp_a(k)$. Every permitted $x$ is attainable. Rotate $m'$ disjoint pairs of basis states, one from each sector, with exchange probability $A=(1-x)/(1+a)$ and leave the rest fixed. These unitaries are within the finite one-law class via the trace of a unitary representation on words. Resets require fresh randomness or an explicit register. One law alone does not require them.

Write $x,y,z$ for the memory factors on edges $q,r,s$. The test compares **odds from three separate calibrations**,

$$
 D_k=O_s(k)-O_q(k)O_r(k).
$$

The product is not the probability of a sequential two-packet history. For a complementary measurement that uses an actual time-reversed operation, see [Balance](Balance.md).

## 2. Two lengths suffice for a fixed interaction

**Theorem.** $D_2=D_4=0$ if and only if $x=y=z=0$. More generally any even $k$ and $2k$ suffice.

Let $u=f_q(x^k),v=f_r(y^k),w=f_s(z^k)$. They are in $(0,1]$. Introduce

$$
 G_a(u)=\frac{2-(1-a)u}{1+au^2}.
$$

Direct substitution gives $f_a(h^2)=f_a(h)G_a(f_a(h))$. The first comparison requires $w=uv$. The second then requires $G_s(uv)=G_q(u)G_r(v)$. But

$$
 G_q(u)-G_s(u)=
 \frac{(q-s)u(1-u)^2}{(1+qu^2)(1+su^2)} .
$$

Also $G_s(u)G_s(v)-G_s(uv)$ equals

$$
 \frac{(1-u)(1-v)[2+2s(u+v)+suv(1-u)(1-v)+s^2uv(1+u+v-uv)]}
 {(1+su^2)(1+sv^2)(1+su^2v^2)}\ge0 .
$$

Since $`s<q,r`$ and all gains are positive, equality requires $u=v=1$. Hence $w=1$ too, and each factor is zero. The converse follows immediately. In particular the forward odds at **one** contact must equal the dimension ratios.

The strict decrease matters. If $q=1$, take $x=0,y=z\ne0$. The test passes for every length. An inactive edge with zero counts can also make products vacuous. Complete loss of coarse memory does not imply erasure of the original quantum state. A unitary can retain it in correlations or inside sectors.

**A false pass at two contacts.** Take $q=r=1/2$, $x=y=1/2$ and $z=1/\sqrt2$. The direct and split odds both give $1/9$ at two contacts. At four contacts they are $3/17$ and $25/121$. This is a strict counterexample to inferring true counts from a single successful comparison.

**Why start at two?** At one contact negative factors can overshoot equilibrium. Take $q=r=1/2$, $u=4/3$, and $v$ a root of $35v^3-38v^2+66v-60$ in $(0.96,0.97)$. Such a root exists by opposite signs. Put $w=uv$ and invert by $x=f_q(u),y=f_r(v),z=f_s(w)$, using that each $f$ is an involution. These factors lie in the allowed ranges. The polynomial is the numerator of the gain comparison up to a positive factor. Both one and two contacts pass with nonzero memory.

## 3. What averaging can conceal

At each fresh start draw a setting, fixed over all contacts within that run. It determines a memory factor $\lambda$ with the same dimension ratio. Use the same distribution regardless of the requested length. Pool probabilities first, then form odds. For a given edge,

$$
 O_a(k)=a f_a(\mathbb E[\lambda^k]).
$$

**Counterexample for every length.** Choose $q=r$ strictly between zero and one, $s=q^2$ and a fixed direct factor $`0<z<1`$. On each split leg draw $\lambda=z^K$ with the following distribution on positive integers. Generate a random tree starting at its root. Choose independently at each vertex according to the table, dividing all weights by $2(1+q)$.

| Children | Marks at this vertex | Weight |
|---:|---:|---:|
| 0 | 1 | $1+q^2$ |
| 1 | 1 | $2q(1-q)$ |
| 2 | 1 | $2q^2$ |
| 2 | 0 | $1-q^2$ |

The weights sum to the denominator. The probability $b$ that the tree is finite satisfies the offspring fixed point equation, which reduces to $(1+q^2)(1-b)^2=0$. Thus the tree is finite almost surely. Let $K$ be its total marks. Every finite tree has at least one marked leaf. Arbitrary finite chains occur with positive probability, giving unbounded support. This is a mathematical distribution. No single finite register has been assumed to store an unbounded tree.

For $0\le t\le1$ the generating function $B(t)=\mathbb E[t^K]$ satisfies

$$
 2(1+q)B=(1+q^2)t+2q(1-q)tB+2q^2tB^2+(1-q^2)B^2.
$$

Clearing denominators shows that this is exactly $f_q(B)^2=f_{q^2}(t)$. Thus $B(t)=f_q(\sqrt{f_{q^2}(t)})$. Substituting $t=z^k$ proves $D_k=0$ for **every** positive integer $k$. Yet every sampled interaction retains some sector memory. A collection of finite gates with unlimited setting variation has evaded the fixed-interaction theorem. The observer's loss of the setting label is decisive.

## 4. Exactly how long a finite mixture can hide

Let $X,Y,Z$ be the squared factors for the two split edges and the direct edge. They take values in $[0,1)$. Assume the union $S$ of the **positive** values on the split edges is finite with at most $m$ members. Zero is allowed separately. The direct distribution may be unrestricted. Take independent copies of the variables in products below, since the test multiplies separately calibrated averages.

For $k=2j$, $D_k=0$ becomes a linear identity in the integrals of $p(t)=t^j$,

```math
\begin{aligned}
 (1+q)\mathbb E p(X)+(1+r)\mathbb E p(Y)
 &= (1-s)\mathbb E p(XY)+(1+s)\mathbb E p(Z)\\
 &\quad+ q(1-r)\mathbb E p(XZ)+r(1-q)\mathbb E p(YZ)\\
 &\quad+2s\mathbb E p(XYZ).
\end{aligned}
```

This follows by expanding the three denominators. All coefficients are positive. Passing the first $2m+1$ even lengths extends the identity by linearity to

$$
 p(t)=t\prod_{a\in S}(t-a)^2 .
$$

The left side vanishes. So does every nonnegative term on the right. If $S$ is nonempty, the first moment identity requires $Z>0$ with positive probability, since $(1-s)\mathbb E[XY]$ alone cannot cover the left side. Pick the smallest positive split value, say on $X$. With positive probability $XZ$ lies strictly between zero and that value. There $p(XZ)>0$, a contradiction. Hence $X=Y=0$ almost surely, and the first comparison forces $Z=0$ as well.

**Sharpness.** For each $m\ge1$, start with the all-length example. Let $\mu$ be the distribution of $z^{2K}$. It has infinite support inside $(0,z^2]$. Replace it on both split legs by the positive [Gauss–Radau rule with endpoint zero](https://www.cs.purdue.edu/homes/wxg/selected_works/section_08/164.pdf#page=1) with $m$ interior nodes. This keeps all moments through degree $2m$.

Here is the construction. The monic polynomial $P_m$ orthogonal to lower degrees under $`t\,d\mu`$ has $m$ distinct roots inside $(0,z^2)$. Otherwise multiplying by the factors for its interior sign changes gives a lower-degree polynomial whose product with $P_m$ has constant sign and nonzero integral. Use the roots and zero as nodes and integrate their Lagrange basis functions for weights. Divide a polynomial of degree at most $2m$ by $tP_m$. The quotient has degree at most $m-1$, so the multiple of $tP_m$ integrates to zero and vanishes at the nodes. The remainder is integrated exactly by interpolation. Applying this to squares of basis polynomials proves strict positivity of every weight. Constants give total weight one.

Take the square roots of the nodes as memory factors. Now the first $2m$ even tests pass. The next must fail. In fact $tP_m(t)^2$ has a strictly positive integral and zero quadrature sum, so the split moment of order $2m+1$ is underestimated and the corresponding split odds are too large. Each finite example uses finitely many allowed unitary contacts. The bound is on the number of different squared factors in the calibration, which need not follow from the dimension of the body alone.

## 5. A shorter way to find the hidden variable

Keep the setting unchanged across **two fresh, conditionally independent starts**, each at two contacts. Measure a binary emission on each. For an edge of ratio $q$, writing $\mu_X=\mathbb E X$,

$$
 C_q=\Pr(1,1)-\Pr(1)^2
     =\left(\frac q{1+q}\right)^2\mathrm{Var}(X).
$$

The same applies to $r$. Vanishing covariances make the two split squared factors constant almost surely. On the direct edge $\mathbb E Z^2\ge(\mathbb E Z)^2$, so its fourth-contact odds can only be **smaller** than the fixed prediction at the same second-contact odds. Section 2 shows that with $D_2=0$ the split prediction is already at least as large as the direct fixed prediction. Equality at four contacts and $C_q=C_r=0$ therefore force all three factors to vanish almost surely.

Redrawing the setting independently for each start makes covariance zero even under the counterexample. Sharing the setting while leaking state from one trial to the next invalidates the conditional independence. Neither condition follows from observed means. The paired check asks for a specific experimental capability.

**Finite precision.** Put $u=f_q(\mu_X), v=f_r(\mu_Y), w=f_s(\mu_Z)$ and $H_a=(1+a)^3C_a/a$ for the split edges. Then

```math
 s(q-s)u^2v\,\mu_X^2
 \le 4\big[-D_4+2|D_2|+rH_q+qH_r\big].
```

Exchange the two split legs for the companion inequality. Moreover $\mu_Z\le(1+q)\mu_X+(1+r)\mu_Y+|D_2|/s$.

To verify the first bound, the gain differences in Section 2 give

$$
 (q-s)u(1-u)^2\le4[G_q(u)G_r(v)-G_s(uv)] .
$$

Here $G_s(v)\ge1$. Multiply by $suv$, using $1-u\ge\mu_X$. Replacing $uvG_s(uv)$ by $wG_s(w)$ costs at most $2|D_2|$ after multiplication by $s$, because the derivative of $tG_s(t)$ on $[0,1]$ is $2(1-t)(1+st)/(1+st^2)^2\in[0,2]$. The deficit of the measured fourth-contact odds below their fixed prediction is

$$
 q\frac{(1+q)\mathrm{Var}(X)}
 {(1+q\mu_X^2)(1+q\mathbb E X^2)}\le H_q .
$$

The product deficit is therefore at most $rH_q+qH_r$. The direct deficit has favorable sign. Finally $\mu_Z\le1-w\le (1-u)+(1-v)+|D_2|/s$, yielding the second claim.

For fixed contacts this bounds the fourth power of the memory factor. The poor sensitivity is real. Put $y=0$ and tune $z$ to pass the second-contact comparison with $x$ small. The gain difference is proportional to $u(1-u)^2$ and the fourth-contact discrepancy is of order $x^4$. Weak exchange and nearly equal dimensions also reduce sensitivity.

## 6. An example and the gravitational question

For $q=r=1/2$ and $z^2=0.8$, the first finite example uses two split settings. Their squared factors are zero and $0.7049134486$, with the latter chosen about $`69.7160\%`$ of the time. Both the two- and four-contact product checks pass. At six contacts the split odds exceed the direct odds by about $0.00526555$. By eight positive settings the first discrepancy, at 34 contacts, is only about $2.37\times10^{-14}$. The held-setting covariance stays at $0.01165668$ throughout. The [numerical replay](split.txt) uses high-precision arithmetic. The existence and impossibility statements come from the arguments above.

For a simple prospective test of this example, use two independent groups of $N$ pairs on one split edge. Hold the setting in the first group, redraw independently for the two starts in the second. Count double emissions. The expected difference in fractions is $C_q$ versus zero under a fixed interaction with independent preparations. With independent pairs and ideal detection, choosing the varying model above half the specified gap gives each directional error at most $\exp(-N C_q^2/4)$ by the one-sided bounded-sum inequality. At $N=210000$ per group the bound is below $0.001$. The test compares these specified models. A double-emission difference could also reveal uncontrolled correlation. No laboratory data have been used.

**What the midpoint formula requires.** If a separate physical argument supplies $\log d(M)=4\pi M^2+\mathrm{constant}$ in natural units, then the equilibrium ratio is

$$
 \log\frac{d(M-a)}{d(M)}=-8\pi a(M-a/2).
$$

For a finite spectrum use actual integer dimensions or explicitly allow an approximation. Compare the back-reaction term in [Parikh and Wilczek](https://arxiv.org/abs/hep-th/9907001) and the emission correlations discussed by [Zhang and colleagues](https://arxiv.org/abs/0906.5033). The finite argument identifies **which probability ratios** recover such an input. It does not derive the area dependence, establish a microscopic model of the horizon, or infer recovery of quantum messages from a product law.

[Balance](Balance.md) obtains true ratios by a matched reverse experiment and also gives a simpler fixed-edge test where that calibration is available. [Together](Together.md) compares coherent and serial ways of normalizing the full output. [Order](Order.md) asks how much phase information survives between histories with identical final mass. Together they answer three questions raised by the project's separate work on radiation back-reaction.

The [Lean file](Record.lean) checks the scalar fixed-contact theorem, gain inequalities, polynomial and tree identities, finite signed-sum support argument and the paired moment implication. The probability model, tree distribution, continuous-measure argument, quadrature, experimental design and physical interpretation have paper proofs or specifications. We make no priority claim.
