# What two clocks can learn from sparse label matches

**R581 · Daniel John Murray · Research draft**  
[Earlier label comparison](../Draft-R580/Labels.md) · [Calculation](events.py) · [Results](events.txt)

Suppose the two ends of an experiment log local counts. On one successful comparison the counters have advanced by 6 and 9. On the next they have advanced by another 12 and 18. Has the receiver found three of its ticks for every two on the sender? The answer depends on what a successful comparison tests, whether either system repeats, and what the counters measure.

We give a receiver-only test under which **perfect agreement at sparse, irregular pairs forces a common evolution at the matched counts**. In the absence of exact recurrences, every possible perfect match lies along a single rational line in the two counters. The smallest possible step along it can be hidden. With no model connecting the counters to elapsed time, physical rates remain unspecified.

## 1. The experiment

Take two complex signal spaces of equal finite dimension $N\ge2$. Each has an orthogonal decomposition into the same $b\ge2$ record labels. The two ranks for a given label may initially differ. Write $P_a$ for the receiver projections, $\mathcal A$ for the receiver block-diagonal algebra, and $S,W$ for the respective fixed sender and receiver unitary steps. A single nonzero completely positive trace-nonincreasing conversion, with Kraus operators $K$, acts between them. Its initial resources and rules are independent of the preparation and current setting. Acceptance precedes readout.

A comparison setting consists of local integer counts $(m,n)$. Prepare each basis vector under each sender label, apply $S^m$, convert, then read in the receiver basis advanced by $W^n$. A setting **passes** when every accepted wrong-label joint probability is zero. This is a statement about all the input probabilities. One observed agreement, or a list of lucky individual trials, cannot certify a pass. The pairs are supplied by the experiment. They may be irregular. No common duration per tick is supposed.

Take any finite set $E$ of passing pairs. Recenter its counts at a chosen pair $(m_0,n_0)$ and replace $K$ by $W^{-n_0}KS^{m_0}$. Thus $(0,0)\in E$. Signed powers in the analysis are legitimate because the steps are unitary. They need not be implemented as negative delays. Throughout the paper $K$ and the resulting conversion refer to these recentered coordinates.

## 2. A finite test on the receiver alone

Write $P_a(t)=W^tP_aW^{-t}$ and let

```math
 D=\mathrm{span}_{\mathbb C}\{P_a(n)-P_a:(m,n)\in E,\ 1\le a\le b\}.
```

Our sufficient test is

$$
 \dim D=N^2-N. \tag{1}
$$

It uses label transitions. Let $C_{ab}(t)=\mathrm{tr}(P_a P_b(t))$. Divide by the rank of $P_b$ to obtain the probability of reading $a$ after a uniform basis preparation under $b$ and a delay $t$. Negative delays use $C_{ab}(-t)=C_{ba}(t)$. The Hilbert–Schmidt Gram matrix of the differences has entries

$$
 G_{ai,bj}=C_{ab}(n_j-n_i)-C_{ab}(-n_i)-C_{ab}(n_j)+C_{ab}(0).
$$

Its rank equals $\dim D$. Drop zero and duplicate settings on the receiver. If the $M$-row Gram estimate uses simultaneous errors at most $\epsilon$ on each **unnormalized** $C$ entry, symmetrizing gives operator norm error at most $4M\epsilon$. An estimated $`(N^2-N)`$th largest eigenvalue above that margin certifies (1) on that error event, given the stated unitary model. Exact rank can be badly conditioned. The smallest positive eigenvalue for one six-dimensional example below is only about $5.91\times10^{-9}$. Rank certification and certification of perfect transfer are separate questions.

## 3. Sparse matching theorem

Use $X\sim Y$ for equality up to scalar phase. Under (1) the recentered conversion is $\rho\mapsto p U\rho U^\dagger$ with $`0<p\le1`$ and a label-preserving unitary $U$. Corresponding block ranks coincide. Set $A=USU^\dagger$. Both $A$ and $W$ have simple spectra and the same eigenlines. For **every** integer pair, including untested pairs,

$$
 (m,n)\text{ passes}\quad\Longleftrightarrow\quad A^m\sim W^n. \tag{2}
$$

**Proof.** The commutant of $W$ lies in $D^\perp$ by cyclicity of trace. Its complex dimension is the sum of the squares of the spectral multiplicities, hence at least $N$. Condition (1) forces equality, simple spectrum, and $D^\perp$ exactly the diagonal algebra in the eigenbasis of $W$. Thus $D$ contains all off-diagonal matrix units in that basis. Any matrix commuting with the whole of $D$ is scalar. In particular,

$$
 \bigcap_{(m,n)\in E} W^n\mathcal A W^{-n}=\mathbb C I,
$$

since every element of the intersection commutes with all $P_a(n)$, including $P_a(0)$.

At each passing pair, $K_{m,n}=W^{-n}KS^m$ preserves labels by positivity of each summand in the forbidden probabilities. For any two Kraus operators $K,R$,

$$
 W^{-n}KR^\dagger W^n=K_{m,n}R_{m,n}^\dagger\in\mathcal A .
$$

Consequently $KR^\dagger$ is scalar. A nonzero $R$ is a scalar multiple of a unitary because $RR^\dagger$ is positive scalar and the total dimensions agree. Every $K$ is proportional to that same unitary $U$. At zero, $U$ preserves all labels. Orthogonality and surjectivity imply equal corresponding block ranks. Trace nonincrease gives the bound on $p$.

The passed comparisons now imply $A^mP_a A^{-m}=P_a(n)$, by equality of subspaces of equal dimension. Thus the commutant of $A$ also lies in $D^\perp$. The same dimension count forces equality of commutants, so $A$ commutes with $W$ and has simple spectrum. At **any** passing pair, $W^{-n}A^m$ lies in $\mathcal A$ and commutes with $W$, hence belongs to the scalar intersection above. Its being scalar is sufficient as well. This proves (2).

## 4. An explicit receiver for arbitrary gaps

Each additional distinct receiver count contributes at most $b-1$ differences since they sum to zero over labels. Condition (1) therefore needs at least $1+\lceil(N^2-N)/(b-1)\rceil$ distinct receiver counts. With $N$ rank-one labels, the bound of $N+1$ for **this certificate** is attainable for *every* choice of distinct integer counts.

Let $F$ be the normalized discrete Fourier matrix indexed from 0, $F_{aj}=N^{-1/2}\exp(2\pi i aj/N)$. Use the coordinate basis for labels and take

```math
 z=(3+4i)/5=(2+i)/(2-i),\qquad
 W=F\,\mathrm{diag}(z^{2^j})_{j=0}^{N-1}F^\dagger .
```

Choose any $N+1$ counts including the recentered zero. In the eigenbasis of $W$, the $jk$ entry of $P_a(n)-P_a$ is

$$
 \overline{F_{aj}} F_{ak}\left(z^{(2^j-2^k)n}-1\right).
$$

Fourier summation over $a$ separates the $N-1$ nonzero residues $k-j\bmod N$. Each residue selects $N$ ordered pairs. Their exponents $d=2^j-2^k$ are distinct. The sign, the highest power of two dividing $|d|$, and its remaining odd part $2^{|j-k|}-1$ recover the ordered pair.

For each residue it suffices to invert the $N$ by $N$ matrix $(z^{dn}-1)$ on the nonzero counts. Adjoin an exponent zero and the count zero. The determinant of $(x^{dn})$ on these enlarged lists, up to sign, is the desired determinant at $x=z$ by subtracting the zero-count column from every other column and expanding. Its unique highest Laurent power comes from pairing the sorted exponents with sorted counts. Any inversion strictly lowers the sum of products. Hence its leading coefficient is $\pm1$.

Multiply by a power of $x$ to clear negative exponents. For any resulting degree $L$ polynomial with leading coefficient $\pm1$, substitute $(2+i)/(2-i)$ and clear the denominator by $(2-i)^L$. Reduction modulo 5 with $i\mapsto 2$ is valid since $2^2=-1\bmod5$. Only the leading term survives and equals $\pm4^L\ne0\bmod5$. Thus the determinant does not vanish. This proves (1) for any such sparse sample. The same calculation for $x^h-1$ shows $z$ is of infinite order. The eigenvalues with exponents 1 and 2 then exclude projective periodicity of $W$.

## 5. What remains invisible

Equation (2) makes all passing pairs a subgroup $L$ of $\mathbb Z^2$ by taking powers, products and inverses. Before recentering they form a translate. Suppose there is a passing pair with both counts positive.

* **Incompatible slopes force exact cycles.** For any two passing pairs let $\delta=m_1n_2-m_2n_1$. Raising (2) to the opposite receiver counts and dividing gives $A^\delta\sim I$. Exchanging sides gives $W^\delta\sim I$. If $\delta\ne0$ both projective periods divide $|\delta|$. Thus one may exclude this particular inconsistency with a finite check of $W^\delta$.
* **The periodic case has an exact test.** If $W$ has a finite projective period $h_W$, the positive match also forces $A$ to have some period $h_A$. For the least such periods, $L$ is the union of the passing residue pairs modulo $(h_A,h_W)$ translated by $(h_A\mathbb Z,h_W\mathbb Z)$ in the two coordinates. For instance, with two coordinate labels, let $R(x)$ be real plane rotation by $x$, $W=R(\pi/5)$, $S=W^2$, $U=I$. The counts $(0,0),(1,2),(2,9)$ pass and give determinant 5. The three distinct rotated rank-one projectors lie on a circle and are affinely independent there, giving $\dim D=2$. All pairs with $n\equiv 2m\bmod 5$ pass.
* **Without exact cycles there is one rational slope.** If no positive power of $W$ is scalar, all determinants vanish. Reduce the positive pair to $(u,v)$ with $\gcd(u,v)=1$. Every passing pair is an integer multiple of $(u,v)$, by coprimality. Since $A,W$ commute, a multiplier $k$ works exactly when $(A^uW^{-v})^k\sim I$. Its least positive such $k$ exists by the positive match. Call it $d$. Division with remainder gives $L=\mathbb Z(du,dv)$. In particular $d$ divides the gcd of the observed multipliers, and this gcd being one guarantees the primitive match. Even then a value $u>1$ gives only a power of the sender step.

**Every hidden divisor is attainable.** For the Fourier receiver of section 4, set $\beta=\arg z$, $U=I$ and choose

```math
 S=F\,\mathrm{diag}\!\left(
 \exp i\left(\frac{v\beta 2^j}{u}+\frac{2\pi j}{du}\right)
 \right)_{j=0}^{N-1} F^\dagger .
```

Then $S^uW^{-v}$ has consecutive eigenvalues $\exp(2\pi i j/d)$ and projective period exactly $d$. All multiples of $(du,dv)$ pass. Taking $N+1$ such pairs gives (1), so the preceding argument excludes every other pair. This realizes every $d$ dividing the observed gcd with identical passed labels and the same receiver. When $u>1$, multiplying a single sender eigenvalue by a nontrivial $`u`$th root of unity also preserves every passed comparison. A test of the failed candidate pairs or additional sender measurements can resolve some of these ambiguities. With just the **order** of successful comparisons and their agreed labels, the construction permits every positive rational slope by choosing the unobserved counts accordingly.

**Physical rate requires a clock model.** As an additional example suppose $n_i=\lfloor\gamma m_i+\eta\rfloor$ with positive rate $\gamma$, unknown constant phase $0\le\eta<1$, and a straight record $n_i=(v/u)m_i$ spanning $0\le m_i\le H$ with both endpoints present and $H>0$. The sharp compatible interval is

$$
 |\gamma-v/u|<1/H,\qquad \gamma>0.
$$

Indeed $0\le(\gamma-v/u)m_i+\eta<1$ at the two endpoints is necessary and sufficient by linearity. Choose $\eta=\max(0,-(\gamma-v/u)H)$ in the stated interval. An unbounded sequence under this same assumption fixes the rate. Without a clock model or with arbitrary drift and latencies there is no such conclusion about elapsed time.

## 6. An observable penalty for a slipped count

Exact passes require ideal probabilities. Here is a separate finite score that uses only two rank-one labels and **no** rank or aperiodicity test. Choose one of three settings

$$
 (0,0),\quad (r,s),\quad (2r,s+t)
$$

with $r,s,t$ positive integers, independently of a fresh uniform bit. The sender repeats the same interval while the receiver advances first by $s$ then by $t$. Keep both bit and setting hidden from the converter except through the signal. The recentered zero can stand for any chosen initial pair. Let

```math
 \phi_j=\arccos |(W^j)_{00}|,\qquad
 \Delta=|\phi_s-\phi_t|\le\pi/2 .
```

The receiver can estimate these angles from its own two return probabilities. For any fixed sender step and any nonzero accepted conversion, the probability of a correct label **given acceptance** obeys

| Setting probabilities | Upper bound |
| --- | --- |
| $1/4,\ 1/2,\ 1/4$ | $\cos^2(\Delta/4)$ |
| $1/3,\ 1/3,\ 1/3$ | $(3+\sqrt{5+4\cos\Delta})/6$ |

The bounds are best possible as functions of $\Delta$ alone. A zero angular difference gives no exclusion. Two different counts can have the same return probability.

**Proof.** The average input at each setting is $I/2$. The acceptance probability is therefore $`\sum_K\|K\|_{\rm HS}^2/2`$ for every setting. Stack all Kraus matrices and normalize in Hilbert–Schmidt norm to give a unit vector $x$. At setting $i$ let $Q_i$ project, in every Kraus summand, onto the span of the two orthonormal matrices

$$
 W^{n_i}|a\rangle\langle a| S^{-m_i},\qquad a=0,1 .
$$

The conditional correct-label probability at this setting is $`\|Q_i x\|^2=\cos^2\alpha_i`$, with $0\le\alpha_i\le\pi/2$. Between adjacent settings, the matrix of overlaps within one summand is the entrywise product of $W^j$ and $\overline{S^r}$ for $j=s$ or $t$. Its largest singular value is $\cos(\phi_j-\theta)$, where $`\theta=\arccos|(S^r)_{00}|`$. Indeed row and column phases reduce either two-dimensional unitary to a real rotation of its respective angle by making the first column real nonnegative and using orthogonality for the second column. After removing the product phases, the overlap matrix has diagonal $\cos\phi_j\cos\theta$ and positive or zero off-diagonal $\sin\phi_j\sin\theta$. Direct sums leave the norm unchanged.

The two normalized projections of $x$ onto adjacent ranges have overlap of modulus at least $\cos(\alpha_i+\alpha_{i+1})$ by decomposing along $x$ and bounding the perpendicular parts by Cauchy–Schwarz. If a projection vanishes the next inequality is automatic. The overlap norm bound therefore gives $\alpha_i+\alpha_{i+1}\ge|\phi_j-\theta|$. Summing,

$$
 \alpha_0+2\alpha_1+\alpha_2\ge\Delta .
$$

Scale the angles down to equality for an upper bound on either score. Put $a=(\alpha_0+\alpha_2)/2$ and $c=\alpha_1$, so $a+c=\Delta/2$. The mean endpoint score is at most $\cos^2 a$, by the cosine addition formula and $\alpha_0+\alpha_2\le\pi/2$. For weights $1/4,1/2,1/4$, maximize $(\cos^2 a+\cos^2 c)/2$ at $a=c=\Delta/4$. For uniform weights, $(2\cos^2 a+\cos^2 c)/3$ equals

$$
 \frac12+\frac16\mathrm{Re}\left[e^{2ia}(2+e^{-i\Delta})\right],
$$

giving the second bound.

**Attainment.** For $t>s$ and $0\le t b_0\le\pi/2$, take $W=R(b_0)$, $S=R((s+t)b_0/(2r))$, $K=R(-a)$. The three errors in rotation angle are $-a,\Delta/2-a,-a$. Choose $a=\Delta/4$ or $a=\tfrac12\arctan(\sin\Delta/(2+\cos\Delta))$ for the respective bounds. Every $0\le\Delta<\pi/2$ is available with $s=1$ and large enough integer $t$, taking $b_0=\Delta/(t-1)$. For $\Delta=\pi/2$ choose $r=s=1,t=2$, $W=R(\pi/2)$, $S=R(\pi/4)$, $K=R(a)$. The three errors modulo $\pi$ are $a,a-\pi/4,a$, giving both bounds with the corresponding choices of $a$.

**An example with finite trial counts.** Take $r=s=1,t=5$ and $b_0=\arctan(7/24)$. This receiver has no exact projective cycle. The leading-term argument in section 4 applies to $e^{ib_0}=(7+i)/(7-i)$ by the same reduction modulo 5. Under the first setting weights the cap is exactly $576/625$. The probability of reaching 57 accepted trials with all of the first 57 correct is at most $(576/625)^{57}<0.01$. With the maximal angular discrepancy example the cap is $(2+\sqrt2)/4$, giving a bound below 0.01 for 30 out of 30.

These statements require fresh hidden settings, bits and resources obeying the model on each attempt, including after conditioning on previous outcomes. The acceptance count can vary. Conditional on each history, the probability of an accepted hit is at most the cap times the probability of acceptance. Sum over the possible waiting times to the next acceptance and iterate. Predeclare the target, retain all attempts, count a shortfall as inconclusive and never restart after a miss. If calibrations are uncertain, use a simultaneous lower bound for $\Delta$ and include the calibration error probability. Exceeding a cap challenges the experimental model as a whole, including the assumed steps and setting isolation.

## 7. Reproduction and scope

Run `python events.py` with Python 3 and NumPy. The script checks integer determinant coefficients, compares Gram matrices from probabilities and from explicit projectors, verifies sample aliases, and optimizes both scores by largest eigenvalue on 420 seeded pairs of complex qubit steps. It also checks equality examples and the finite trial thresholds. [Saved output](events.txt) records simulations. The mathematical arguments here are written proofs, with no physical device data or claim of formal verification.

The input already includes finite complex quantum dynamics, a fixed transfer, matched record labels and access to repeated, paired comparisons. What follows is a restriction on the relative steps compatible with those records. Whether such comparisons are physically unavoidable for observers remains open.
