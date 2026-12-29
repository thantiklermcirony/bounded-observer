# Two temperatures and one returning controller

**Bounded Observer · R373 supplement · Written mathematical argument for review**

An apparatus can exchange energy with a sample and still leave both mean energies unchanged at one temperature. Can it hide every such exchange at two temperatures? For the same apparatus, the answer is **no** if its entropy does not increase on the mixture of the two preparations.

The data needed are two changes of mean sample energy and an upper bound on one entropy change. They control the **mean square** energy jump even though neither experiment needs a measurement of that second moment. The bound allows a pure controller. Sections 5–7 give optimal constants, including when the controller must return exactly on the mixture. The sharpness argument allows arbitrarily large finite controllers and arbitrarily many idle steps.

## 1. Assumptions

Work in a finite sample space of dimension $d$, for instance one fixed charge sector. The same energy observable $H$ applies at both endpoints. Write $H|i\rangle=E_i|i\rangle$, listing degeneracies separately. Assume at least two distinct energies. Take two finite inverse temperatures $0<\beta_0<\beta_1$ and positive prior weights $\pi_s$ summing to one. Use natural logarithms and set $k_B=1$. Define

$$
\rho_s=\frac{e^{-\beta_s H}}{Z_s},\quad
p_{si}=\langle i|\rho_s|i\rangle,\quad
m=\sum_s\pi_s\rho_s,\quad m_i=\sum_s\pi_s p_{si}.
$$

For each choice $s$, the joint input is $\rho_s\otimes\sigma$. The same unitary $U$ acts on the sample and a finite controller. Include all records and discarded systems used by the operation in the controller. The apparatus receives no separate temperature label. There is no assumption that $U$ conserves bare sample energy. Write

```math
\omega_s=U(\rho_s\otimes\sigma)U^\dagger,\quad
\omega=\sum_s\pi_s\omega_s,\quad \tau=\mathrm{Tr}_{S}\omega,\quad
\Delta S=S(\tau)-S(\sigma).
```

Here $S(\cdot)$ is von Neumann entropy. The observed changes and their weighted combination are

$$
W_s=\mathrm{Tr}[(H\otimes I)\omega_s]-\mathrm{Tr}(H\rho_s),
\qquad B=\sum_s\pi_s\beta_s W_s.
$$

Each $W_s$ is a change of sample energy. An identification with externally supplied work would require a separate energy account. Individual $W_s$ may be negative. A reset performed later using an uncounted environment cannot certify $\Delta S\le0$.

## 2. The exact balance

Let $T_{ji}$ be the probability to obtain energy eigenvector $j$ after supplying $|i\rangle\langle i|\otimes\sigma$. Write

$$
F_{ij}=m_iT_{ji},\quad
\delta_{ij}=E_j-E_i,\quad
\ell_{ij}=\log(m_i/m_j),\quad
J=\sum_{ij}F_{ij}\delta_{ij}^2 .
$$

Thus $J$ is the second moment of the energy change for a pair of energy readings on the mixture. Resolving a degeneracy is unnecessary because all weights there agree. No actual initial read is needed since every input is diagonal in this basis. The transition statistics concern the bare energy at the endpoints.

The conditional probability of label $s$ given the input level $i$ is $r_i(s)=\pi_s p_{si}/m_i$. Set

$$
b_i=\sum_s r_i(s)\beta_s,\qquad
d_{ij}=D(r_i\Vert r_j)= b_i\delta_{ij}-\ell_{ij}.
$$

The last equality follows by taking the logarithm of the ratio of the two posteriors. Here $D$ denotes relative entropy, classical or quantum as appropriate. Then

$$
\boxed{\displaystyle
B+\Delta S
=\sum_s\pi_s D(\omega_s\Vert\rho_s\otimes\tau)
=\sum_{ij} F_{ij}d_{ij}
+D(\omega\Vert m\otimes\tau).}
\tag{1}
$$

The first equality follows from unitary invariance of entropy, $\log\rho_s=-\beta_s H-\log Z_s$, and averaging the controller term against $\tau$. For the second, the same calculation with $-\log m$ in place of $\beta_s H$ gives

$$
D(\omega\Vert m\otimes\tau)=\Delta S+\sum_{ij}F_{ij}\ell_{ij}.
\tag{2}
$$

Also $B=\sum F_{ij} b_i\delta_{ij}$, which proves the claim. All joint outputs are supported on the sample times the support of $\tau$. A vector in the kernel of $\tau$ has zero weight for every positive-weight branch. Positivity kills the cross terms too. Thus no inverse or logarithm of a zero eigenvalue is used on occupied support.

**A direct probability proof.** Diagonalize $\sigma$ in basis $a$ with probabilities $\lambda_a$ and $\tau$ in basis $c$ with probabilities $\nu_c$. Let $P_{jc,ia}=|\langle j,c|U|i,a\rangle|^2$ in these two bases. The two normalized arrays

$$
L_{siajc}=\pi_s p_{si}\lambda_a P_{jc,ia},
\qquad R_{siajc}=\pi_s p_{sj}\nu_c P_{jc,ia}
$$

use the column and row sums of $P$. Their classical divergence is the middle expression of (1), by expanding the logarithm in the input and output eigenbases. Group by $i,a,j,c$ and apply the logarithm chain rule. The conditional label distributions are $r_i$ and $r_j$. The divergence of the grouped arrays is the last term of (1). The elementary inequality $\log x\le x-1$ gives its nonnegativity. This proof includes controllers of deficient rank.

## 3. What two means certify

The log odds $\log(r_i(1)/r_i(0))$ are a constant minus $(\beta_1-\beta_0)E_i$. Distinct energies give distinct posteriors. In particular

$$
c=\min_{\delta_{ij}\ne0}\frac{d_{ij}}{\delta_{ij}^2}>0,\qquad
\boxed{cJ\le B+\Delta S.}
\tag{3}
$$

For a threshold $a>0$ with some gap at least $a$, the jump probability at that threshold is at most $(B+\Delta S)/\min_{|\delta_{ij}|\ge a}d_{ij}$. These constants require no controller spectrum. The sample spectrum matters. A bound using only the extremes of a specified interval and the odds is also available. Extend $r(1|E)$ by the same logistic formula over the interval. The second derivative of $\log\sum_s\pi_s e^{-\beta_s E}/Z_s$ is $(\beta_1-\beta_0)^2r(1|E)r(0|E)$. Its tangent remainder from $E_i$ to $E_j$ equals $d_{ij}$. Thus one can replace $c$ by half the minimum second derivative, attained at an endpoint. Nearby temperatures or highly predictable labels can make the test insensitive.

The norm statement is

```math
J=\big\|[H\otimes I,U]\,(m^{1/2}\otimes\sigma^{1/2})\big\|_{\rm HS}^2 .
```

Consequently if $\Delta S\le0$ and **the one weighted combination $B$ vanishes**, the pulse cannot change energy on the occupied input support. Every $W_s$ then vanishes, $\Delta S=0$, and (1) gives $\omega_s=\rho_s\otimes\tau$ for both labels. No conclusion about unoccupied controller inputs follows. Faithful $\sigma$ gives full commutation. Even then a pulse can undo an earlier energy change. A generator conclusion needs additional timing hypotheses, as in the R372 single-system pulse test.

## 4. How to check the entropy condition

* A maximally mixed controller already has the largest entropy in its stated dimension. No controller readout is needed in this case.
* A calibrated full-rank $\sigma$ permits a single mean comparison on the mixture. For $K=-\log\sigma$,
  $$
  \Delta S=\operatorname{Tr}K(\tau-\sigma)-D(\tau\Vert\sigma)
  \le\operatorname{Tr}K(\tau-\sigma).
  $$
  A Gibbs controller therefore needs only the change of its mean energy times its inverse temperature. A rank-deficient input allows this formula on its support if leakage has independently been excluded.
* For an initially pure controller in dimension $D_C>1$, test the projector onto the initial vector. At failure probability $e$, $\Delta S\le h_2(e)+e\log(D_C-1)$, with $h_2$ binary entropy in nats. This is the entropy of the diagonal reference state with mass $1-e$ on that vector and the remainder uniform on its complement. Relative entropy against that state proves the bound. For an upper limit on $e$ maximize the right hand side over the allowed interval. Without a dimension or equivalent restriction, a small nonzero leakage can hide large entropy.

These are sufficient certificates. The entropy used is that of the **unlabelled final mixture**. Averaging the two final entropies omits the information the controller can retain about the label. Upper confidence limits on $B$ and $\Delta S$ can replace their exact values in (3) if their joint coverage is justified.

## 5. The sharper constant when the controller returns

For $\Delta S\le0$, equation (2) gives $\sum F_{ij}\ell_{ij}\ge0$. Define

```math
c_{\rm ret}=\min\left\{
\sum f_{ij} b_i\delta_{ij}\ \middle|\ 
f_{ij}\ge0,\quad
\sum f_{ij}\delta_{ij}^2=1,\quad
\sum f_{ij}\ell_{ij}\ge0\right\}.
\tag{4}
```

The sums here run over directed pairs of different energies. This is a finite linear program with $c_{\rm ret}\ge c$. For every such apparatus

$$
\boxed{c_{\rm ret}J\le B.}
$$

To evaluate it, put mass $f_{ij}\delta_{ij}^2$ on the points $(\ell_{ij}/\delta_{ij}^2,b_i/\delta_{ij})$. Take the lowest ordinate in their convex hull at nonnegative abscissa. Test single points and intersections of line segments with the vertical axis. With an entropy upper bound $u$ of either sign one can instead impose $\sum F_{ij}\ell_{ij}\ge-u$ before normalizing the flows.

**Sharpness.** Allow arbitrary finite controller sizes. The best uniform constant in (3) is $c$. The best uniform constant for $B/J$ subject to $\Delta S\le0$ is $c_{\rm ret}$, even if one requires $\tau=\sigma$ exactly. Here sharp means an infimum over $J>0$. A device approaching it may have a very small jump probability. The construction below concerns ratios. It gives no guarantee on the number of repetitions needed to detect them.

## 6. A permutation that singles out a directed jump

Choose any ordered pair $i,j$ of distinct energies. Use controller states $a_l,b_l$ for $0\le l\le L$, with diagonal probabilities $Cq^l/m_i,Cq^l/m_j$, respectively, where $`0<q<1`$ and $C$ normalizes. Cycle the joint basis vectors in this order, fixing everything else,

$$
(i,a_0)\to(j,b_0)\to(j,b_1)\to\cdots\to(j,b_L)
\to(i,a_L)\to(i,a_{L-1})\to\cdots\to(i,a_0).
$$

The only jumps have masses $C$ forward and $Cq^L$ backward. Along the first and last changes of system label the joint mixture probabilities at source and destination agree. The two ladders otherwise contribute opposite log ratios. Hence

$$
0\le D(\omega\Vert m\otimes\tau)
\le D(\omega\Vert m\otimes\sigma)
= C(1-q^L)\log(1/q).
$$

The difference of the last two divergences is $D(\tau\Vert\sigma)$. Take $q=e^{-1/h}$ and $L=h^2$ for integers $h\to\infty$. Relative to the forward mass, both the backward mass and the residual divergence vanish. Apply (1) to a pair minimizing (3). This proves sharpness of $c$.

To realize a finite list of desired nonnegative relative flows $f_{ij}$, use orthogonal controller blocks for their ladders. Choose the probability of each block proportional to $f_{ij}/C_{ij}$. The unitary preserves the block name. The forward masses are then $A f_{ij}$ with common $A>0$ and the residual divergence is $o(A)$. By (2), if $\sum f_{ij}\ell_{ij}>0$ these finite devices have **strict entropy decrease** for sufficiently large $h$. Equality in the flow constraint can be approached by perturbing toward any uphill pair, since $m_i$ decreases strictly with energy. This proves optimality in (4) under the entropy condition alone.

## 7. Why exact return on the mixture has the same optimum

Here is a conversion of any finite device with $`S(\tau)<S(\sigma)`$ into a sequence with **exact marginal return on the mixture** and ratios $B/J$ approaching the original ratio, for $J>0$. This argument exploits the absence of a controller size bound. Each final device uses just one unitary on one fresh sample and the controller. We design the controller by calculating its state at the phases of an auxiliary periodic schedule driven by independent samples from the same mixture.

**Preparatory fact.** Suppose two diagonal probability distributions $a,b$ on the same finite alphabet satisfy $`S(a)<S(b)`$. For large $N$, a sequence of controller operations using fresh samples, all preserving each sample energy, can convert $a^{\otimes N}$ arbitrarily closely to $b^{\otimes N}$ in trace distance.

To see this, fix $\eta>0$ less than one third of the entropy difference. With probability tending to one the input strings have self-information at most $N(S(a)+\eta)$, and the target strings have self-information at least $N(S(b)-\eta)$. This follows by the law of large numbers on positive-probability symbols. Condition each distribution on its indicated set. The first has support of size at most $M=\lfloor e^{N(S(a)+\eta)}\rfloor$. Every entry of the second is at most $1/M$ for large $N$, even after conditioning.

Rearrange the first distribution into $M$ slots. Averaging all permutations of these slots produces the uniform distribution there. Any target with entries at most $1/M$ is a convex combination of uniforms on $M$ slots. Indeed two coordinates strictly between $0$ and $1/M$ can be split in opposite directions until one hits an endpoint, and a single strictly intermediate entry is impossible. Thus a doubly stochastic transformation exists between the conditioned lists.

For implementation, any descending list $x$ with partial sums at least those of the target $y$ of equal mass can be taken to $y$ by permutations and two-coordinate averages of adjustable weight. Choose $k$ with $x_k\ge y_1\ge x_{k+1}$, leaving a constant list unchanged. Mix this pair into $y_1$ and $x_k+x_{k+1}-y_1$. Set aside the first output. For prefixes of length below $k$ the remaining original entries each exceed or equal $y_1$. For longer prefixes subtract $y_1$ from the corresponding original prefix of length one greater. These are exactly the required partial-sum inequalities for the remaining list. Induct. The partial-sum premise follows for the distributions above since convex averaging of permutations cannot increase a sum of the largest entries.

An adjustable two-coordinate average is a rotation of that pair followed by removal of its off-diagonal term. For the latter use a fresh sample to apply a sign to one coordinate conditional on one energy eigenvector of mixture probability $p\in(0,1)$. Tracing out that sample multiplies the coherence by $1-2p$. Repetition approximates its removal as closely as desired. These controlled phases and controller-only rotations preserve the sample energy exactly. The number of averages for a given $N$ is finite. Choose each approximation error small enough that the sum is arbitrarily small. Trace distance cannot increase under a common unitary followed by discarding a subsystem, as follows by maximizing the probability difference over effects $0\le M\le I$. This controls all intermediate errors, including the omitted atypical mass. Basis changes before and after treat arbitrary states with the stated entropy gap.

**A reset and a repeatable schedule.** Let the original controller dimension be $s$. Choose an integer $r$ large enough that the controller fits inside $r$ sample registers with $L=\lfloor d^r/s\rfloor$ identical copies of its space. Pad the controller to dimension $d^r$ using $\zeta=\sigma\otimes I_L/L$ on the copies and zero elsewhere. Apply the original device on each copy and the identity elsewhere. Its output on the mixture is $\xi=\tau\otimes I_L/L$ with the same padding. Since $S(m)<\log d$, we can ensure

```math
rS(m)<S(\zeta),\qquad S(\xi)<S(\zeta).
```

Use $N$ such padded registers. One schedule consists of the following phases.

1. Swap out all $rN$ elementary registers against fresh samples. For the mixture this resets the controller register to $m^{\otimes rN}$ regardless of its previous state. These steps can change the sample energy.
2. Use the preparatory fact to put the controller within trace distance $\epsilon$ of $\zeta^{\otimes N}$, using only steps that preserve the sample energy.
3. Perform $N$ active steps, one original padded device per register with its own fresh sample. From the ideal start the controller would become $\xi^{\otimes N}$. Before the next batch use the preparatory fact again to map this ideal output within $\epsilon$ of $\zeta^{\otimes N}$. Run $T$ active batches in all, omitting the final recovery.

For fixed $T$, choose $N$ sufficiently large for both conversions and choose their finite implementations. The controller error before each active step is bounded by $T\epsilon$ compared with that step in the ideal batch, by trace-distance contraction. Both the weighted mean and the jump second moment therefore differ per active step by $O(T\epsilon)$, with constants depending only on the sample energies and temperatures. This remains true when computing the present step for either label since its controller input is independent of that fresh label.

**One unitary and one initial state.** Include an orthogonal clock with as many labels as there are elementary schedule steps. At clock label $t$ apply that step's unitary and advance cyclically by one. This block shift is a unitary. Supply a uniform mixture over labels, with the associated controller state immediately before each step, calculated using the mixture. A periodic list of such states exists exactly. Start just after the swaps, propagate the actual finite schedule and then perform the swaps again. They return the register exactly to the starting state. The clock and register marginal therefore returns exactly in one application of the block shift, including all approximation errors. For each fresh label the initial distribution of clock and register is the same.

The total number of elementary phases divides both $B$ and $J$ and cancels in the ratio. The conversion steps contribute zero to both. The $rN$ reset steps contribute bounded amounts per step versus $TN$ active steps. Taking $T\to\infty$ with $T\epsilon\to0$ recovers the desired ratio. First do this for each fixed strict entropy-decrease device, then take the ladder limit of Section 6. No infinite controller or exact finite entropy conversion is needed at any stage. This proves the sharpness assertion for **mixture return**. Return for each label separately, a dimension cap or a minimum required signal would be stronger restrictions.

## 8. Controls and failure cases

* **One temperature.** Prepare a same-size controller at the same Gibbs state and swap. The controller returns exactly and the energy mean is unchanged. The two measured energies are independent draws. Their squared difference averages to twice the Gibbs energy variance.
* **Two temperatures.** Prepare the controller at $m$ and swap. It returns on the mixture. If $`e_s=\mathrm{Tr}\,H\rho_s`$, then $B=\pi_0\pi_1(\beta_1-\beta_0)(e_0-e_1)>0$. For just two distinct energies separated by $g$, (4) gives $c_{\rm ret}=(b_{\rm low}-b_{\rm high})/(2g)$. The two directions have opposite equal log gaps, so their optimal masses are equal. This swap attains that bound exactly.
* **Two means without entropy control.** Use four energies $0,1,2,3$ and let $x_s=e^{-\beta_s}$. Choose a small positive multiple of the polynomial $(x_0-x)(x_1-x)(1-x)$ with coefficients $g_i$ of absolute value below one. They have signs $+,-,+,-$. At input $i$ jump one step in the indicated direction with probability $|g_i|$, otherwise stay. Then $W_s=\sum_i g_i x_s^i/Z_s=0$ for both labels, although $J>0$. A pure controller realizes this by coherently recording the input and the jump choice in orthogonal states. The images of the four input vectors are orthonormal, so the map extends to a unitary. By (3) the controller must gain entropy.

R340 studied a different obstruction using coherence during an exchange. R372 tested a pulse acting directly on the sample. The present test allows unobserved coherent dynamics of the apparatus but charges its change of entropy on a specified mixture. It assumes independent inputs and a common unitary with every output counted. It supplies no experimental evidence that a physical apparatus satisfies those assumptions.

[Numerical checks](heat.py) · [Reference output](heat.txt). The code checks finite examples, the directed ladders and the closed formulae. The large-controller limiting construction is an argument on paper.
