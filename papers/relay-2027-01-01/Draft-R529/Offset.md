# How much distinct information do three readers share?

**Daniel John Murray · Bounded Observer R529 · Mathematical research draft**  
[Physical cost](Three.md) · [Finite test](Trial.md) · [Prior art](Prior.md) · [Proof inventory](Kernels.md)

Agreement on a thousand questions could be one coin copied a thousand times. Here each trial returns just three signs. We give a lower bound on each reader's storage from the observed response as the relation between their questions changes. In the ideal case the responses determine the distribution of an entire common word. No independence of its letters is assumed.

## 1. Give related questions, without showing their relation

Prepare three separated readers $A,B,C$ jointly before questions are chosen. Each has a finite quantum system of unknown dimension. Include every accessible correlation, control register, clock and piece of shared randomness in that system. Measurements are arbitrary fixed local binary effects indexed only by the received label. Private independent randomness is free. There is no communication until answers are committed. Count every attempt. The population model uses the same state for all question distributions. Finite sampling below needs further conditions on repetition.

Use $N=2^n$ labels, all binary masks of length $n$. Addition is bitwise XOR. The labels specify the questions that the experimenter can ask. No memory of $n$ bits is supplied to the readers. Choose $s,t$ uniformly and independently of one another and of the state. For a chosen offset $v$ send $s+t+v,s,t$ to $A,B,C$ respectively. Do not reveal the offset or trial type locally. For sign answers define

$$
F(v)=\mathbb E_{s,t}\langle A_{s+t+v}B_s C_t\rangle,\quad
\beta=F(0),\quad Q=\frac1N\sum_v F(v)^2 .
$$

This $F$ is an offset response, distinct from the binary source label in the earlier papers. When $\beta<0$ one may reverse all answers at a fixed site in this test and adjust any associated scoring conventions. We use $\beta\ge0$ for the common-mass bounds. The dimension and agreement bounds use its fourth power.

**Theorem.** There is a local measurement at each site, with outcomes labelled by words $x$, such that

$$
\Pr[X_A=X_B=X_C]\ge\beta^4,\qquad
\boxed{\dim A,\ \dim B,\ \dim C\ \ \text{each at least}\ \ \beta^4/Q.}
$$

If $Q=0$ the dimension conclusion is vacuous. Dimensions count the systems before appending any fresh private ancillas. The measurements need not be the original sign measurements or be constructible from outcome frequencies alone. They are existence results for the actual devices.

At $\beta=1$ all three read the same word. Its law is

$$
p_x=\frac1N\sum_v (-1)^{x\cdot v} F(v).
$$

Thus $Q=\sum p_x^2$ is the probability of a collision between two independent samples of the word. A flat zero response off the origin forces all $2^n$ words to be equally likely. A single repeated fair bit gives $Q=1/2$ even if each of the $n$ individual letters looks fair. The formulas count physically accessible alternatives. They do not establish when a word was written or whether an external party already knows it.

## 2. Proof

Purify any mixed preparation onto a spectator. Give each sign observable its usual reflection dilation on the same enlarged local space with fresh fixed ancilla. A single isometry $V_A$ embeds the original state at $A$, and similarly elsewhere. We keep the original dimensions for the cost. Use $\chi_x(s)=(-1)^{x\cdot s}$ and normalized operator coefficients

$$
a_x=\frac1N\sum_s\chi_x(s) A_s,\qquad b_x,\ c_x\quad\text{likewise}.
$$

These are Hermitian contractions. At any fixed $x$ the three commute across sites. The coefficients at different $x$ at one site may fail to commute. Character orthogonality follows by pairing masks differing at a position where two words differ. Thus $\sum_x a_x^2=I$, and similarly for the other sites. The positive operators $a_x^2$ define a measurement, compressed to $`V_A^* a_x^2 V_A`$ on the original space. This is the [squared Fourier coefficient readout used in quantum linearity testing](Prior.md).

By expansion and character orthogonality,

$$
F(v)=\sum_x \chi_x(v)h_x,\quad h_x=\langle a_x b_x c_x\rangle,\qquad
Q=\sum_x h_x^2,\quad \beta=\sum_x h_x .
$$

In particular the off-origin data convey information beyond the usual additive test. The probability of a unanimous word $x$ is $w_x=\langle a_x^2 b_x^2 c_x^2\rangle$.

### Three-way agreement

For real $a,b,c,u$,

$$
4u^3abc\le (abc)^2+u^4(a^2+b^2+c^2).
$$

For $bc\ge0$ the gap equals $(abc-u^2a)^2+u^4(b-c)^2+2u^2bc(a-u)^2$. Otherwise negate $a,b$ simultaneously. Apply the inequality in the joint spectrum at each $x$ with $u=\beta$. Sum expectations to get $4\beta^4\le\sum_x w_x+3\beta^4$. No symmetry between readers was used. An [equality case](Prior.md) away from one checks this coefficient for the specified measurement.

### Original dimension

Let $`l_x=\mathrm{Tr}\, V_A^*a_x^2 V_A`$, $p_x^B=\langle b_x^2\rangle$, $p_x^C=\langle c_x^2\rangle$. Then $\sum l_x=d_A$, the original dimension. The compressed $a_x$ has norm at most $\sqrt{l_x}$ since its square is bounded by the compressed square. Apply Cauchy–Schwarz between $b_x\psi$ and $c_x\psi$, inserting the compressed $a_x$ between them. Those two vectors remain in the original support at $A$. This gives

$$
|h_x|\le\sqrt{l_x}k_x,\qquad k_x=\sqrt{p_x^B p_x^C},\qquad\sum k_x\le1.
$$

Omit zero $k_x$ terms, which have $h_x=0$. Another two applications yield

$$
\beta^2\le(\sum k_x)(\sum h_x^2/k_x)
\le \sum |h_x|\sqrt{l_x}\le\sqrt{Qd_A}.
$$

Permute sites. Uniform orthogonal labels with responses $\chi_x$ give equality, as do uniform labels on any subset with no extra storage. This is a bound on total local storage including classical correlations. Three classical agents can realize any perfect example here. There is no inference of a private random bit, nonclassicality or entanglement from the offset data alone.

### How much agreement survives noise?

At $\beta=1$, $\sum w_x=1$ and $h_x\le(\langle a_x^2\rangle+\langle b_x^2\rangle)/2$ by the scalar inequality at each $x$. The right side is a distribution $`p'_x`$ that also dominates $w_x$. Both totals equal one, hence $`h_x=w_x=p'_x`$. This proves the inversion claim.

More generally let $r_x$ be the probability that **all** sites from a larger collection output $x$, including these three using their specified measurements. Suppose $\sum r_x\ge L$. Define $z_x=\min(r_x,\max(h_x,0))$. Since $`r_x,h_x\le p'_x`$,

$$
\sum z_x\ge L+\beta-1,\qquad \sum z_x^2\le Q.
$$

For any $0<\tau\le L+\beta-1$ thin uniformly further to mass $\tau$. This describes a mathematical subset of the unanimous outcomes. The users need not know which ones. On this subset the common word has entropy at least $\log_2(\tau^2/Q)$ by the collision bound. No observed failures are deleted from the experiment.

For $k$ sites, total correlation of the quantum stores in bits is at least

$$
\tau(k-1)\log_2(\tau^2/Q)-h_2(\tau),
$$

or zero if this is negative. Indeed local measurements can only decrease total correlation by data processing. Condition the classical outputs on the thinning indicator. Marginal entropies dominate their conditional entropies, and the full entropy increases by at most the indicator entropy $h_2(\tau)$ above its conditional entropy. On the retained part all outputs coincide. On the complement conditional total correlation is nonnegative.

Each additional site has $d\ge\tau^3/Q$. For its original measurement effects $E_x$, pick a different reader with probabilities $p_x$. Then $`z_x\le p_x\mathrm{Tr}\, E_x`$, so $\sum\sqrt{z_x}\le\sqrt d$. Hölder gives $(\sum z_x)^3\le(\sum z_x^2)(\sum\sqrt{z_x})^2$. This extension needs the joint agreement estimate.

## 3. What the test can miss

* If everyone always says plus, $\beta=1$ and $Q=1$. The ideal additive score by itself requires only one state.
* Two readers can reverse all signs together without changing the offset response. It identifies the word at perfection while leaving answer conventions ambiguous. [The three-site combination](Three.md) handles that freedom.
* A uniform distribution on an unknown binary hyperplane has response zero except at the origin and one more mask. Checking just a few offsets can miss an entire bit of lost information.
* A common schedule outside the counted systems or disclosure of the offset changes the model. If shared classical randomness is free this dimension conclusion fails. Estimating $Q$ with pairs of attempts requires independent preparations conditional on the chosen offset. Duplicate outputs from one preparation estimate a different quantity.

[Statistical design](Trial.md) · [Numerical checks](offset.py) · [Expected output](offset.txt) · [Lean components](Kernels.md)

## 4. The entire response and a stronger bound

Put $S=\sum_x |h_x|$. The domination in section 2 gives $S\le1$ (apply it with a reversed sign for each negative coefficient). Conversely every array with $S\le1$ can be realized for the offset response alone. Share label $x$ with probability $|h_x|$, answer by the corresponding character, and reverse one answer when $h_x<0$. On the remaining mass return a fresh independent fair sign from one site. This description is consistent with the [multipartite hidden-input result of Linden et al., equation 26](https://arxiv.org/pdf/quant-ph/0610097#page=4). It matches the averaged products. It need not reproduce the underlying conditional probabilities of all individual answers. Compare [Wei and Sikora, equation 16](https://arxiv.org/pdf/1707.03125#page=5) for dimension bounds using the full behaviour.

With the sign of $h_x$ absorbed into $a_x$ in the scalar proof, the decoder agreement is at least $S^4$ and the thinning argument uses $|h_x|,S$ in place of $h_x,\beta$. Applying Hölder to $|h_x|\le\sqrt{l_x}k_x$ gives the stronger chain

$$
d_A\ge\left(\sum_x |h_x|^{2/3}\right)^3\ge S^4/Q\ge\beta^4/Q .
$$

The first comparison follows by exponents $3,3/2$ applied to $l_x^{1/3} k_x^{2/3}$. The second follows by exponents $4/3,4$ applied to $|h_x|^{1/2}|h_x|^{1/2}$. Restrict the original operators to the occupied support before dilation to obtain the same lower bounds on the marginal ranks.

**Exact even for an uneven word.** At $S=1$ we have $w_x=|h_x|$ by the same domination proof. Also $|h_x|\le\min(1,\sqrt{l_x}) k_x$. Since the $k_x$ sum to at most one, each nonzero coefficient requires $l_x\ge1$. Consequently the exact minimum local dimension to reproduce this offset response is the number of nonzero coefficients. The labelled classical construction attains it. For instance a distribution with probabilities 99%, 0.5%, 0.5% requires three local alternatives exactly, though a rounded collision estimate may suggest barely more than one. Exact support size is discontinuous under noise. The fourth-power bound remains a finite inequality.
