# What a finite reversible cycle can equilibrate

**R167 · A programmed rotor, an exact charge average and a local Gibbs limit**

[Overview](README.md) · [Chain](Chain.md) · [Equilibrium by rebuilding](Equilibrium.md) · [Checks](Checks.md) · [Lean](Rotor.lean) · [Replay](rotor.py) · [Results](rotor.txt)

Can a system give an equilibrium reading without repeatedly preparing its parts? Here is one finite construction. A controller turns by one position at each tick. The same joint unitary is used throughout. After a complete turn **every state returns exactly**. Yet averaging the register state over that turn gives equal weight to all configurations of the same total charge, with the original probabilities of the charges preserved.

This result holds for any initial controller phase, even for initial quantum correlations between the controller and the registers. When many registers share a sharply concentrated charge per register, any fixed number of them approaches a Gibbs distribution in the cycle average. The controller, the initial distribution of charge and the averaging operation all matter.

## 1. The charge and the allowed moves

There are $L\ge1$ registers, each a row of $n\ge1$ binary sites. Write $`b_{\ell i}\in\{0,1\}`$ for site $i$ of row $\ell$ in a basis configuration $b$. For the weights of the [chain](Chain.md) set

$$
h_1=h_2=1,\qquad h_{i+2}=h_i+h_{i+1},\qquad
H_j=\sum_{i=1}^j h_i,\quad H_0=0.
$$

Use the first $n$ weights. The charge operator is diagonal with eigenvalues

$$
Q_L(b)=\sum_{\ell=1}^L\sum_{i=1}^n h_i b_{\ell i}.
$$

Call the configurations of charge $E$ its shell. Write $P_E$ for the shell projection and $`N_L(E)=\mathrm{Tr}\,P_E`$ for its size.

Use a finite list $\mathcal S$ of the following reversible gates.

* Swap the same site between any two rows, independently for each column.
* Within a row exchange $10$ and $01$ in the first two positions.
* Within a row exchange $110$ and $001$ on any consecutive triple.
* At any one site apply the sign $Z$, multiplying a configuration by $-1$ if that bit is occupied and by $+1$ otherwise.

Each exchange fixes all other patterns on the mentioned sites. Omit gates that do not fit. Row moves on a single designated row suffice, since the column swaps can move any required entries to that row and back. The gates commute with $Q_L$. They generate a finite group $G$ of signed permutation matrices.

The charge ratios can also be derived from these gates. A sum of one-bit Hermitian terms commuting with every individual $Z$ is diagonal. Up to a scalar it assigns a cost to each occupied bit. Swapping rows makes the costs independent of the row. The first exchange equates the first two costs and the triple exchanges require each next cost to be the sum of the preceding two. Thus the conserved additive space on the bits is precisely the span of $I$ and $Q_L$. For one site only the first cost is needed. The unit and sign of charge remain free.

## 2. Why every shell is connected

Ignore signs for the moment. Let $u_i=\sum_\ell b_{\ell i}$ be the occupation of column $i$. Each $u_i$ is an integer from zero to $L$. Configurations with the same occupations are connected by the independent column swaps.

An allowed change of occupations can be carried out whenever the new counts remain in range. For example, to replace two occupations at adjacent sites by one at the next, arrange a one in each of the first two columns and a zero in the third on the designated row. This is possible independently in the three columns. Apply the triple exchange. The reverse change and the first two-site exchange work by the same reasoning.

**Interval fact.** For capacities $m_1,\ldots,m_j\ge1$ the attainable sums $\sum_{i\le j}h_i u_i$, with $0\le u_i\le m_i$, fill the integer interval from zero to $\sum_{i\le j}m_i h_i$. Start with $h_1=1$. At each new column the old interval is translated by successive multiples of $h_i$. The translates overlap or touch in integer steps because $h_i\le 1+H_{i-1}$ by the recurrence. The empty prefix represents only zero.

**Connectivity proof.** Induct on $n$ for the same arbitrary $L$. For $n=1$ a charge determines the occupation. For $n=2$ the allowed splits of $E$ into two occupations form an interval connected by the first exchange.

Now let $n\ge3$. At fixed $E$ separate the occupation vectors into layers $u_n=c$. The possible $c$ form a consecutive interval, since the exact requirements are

$$
0\le c\le L,\qquad 0\le E-c h_n\le L H_{n-1}.
$$

Within each layer the first $n-1$ columns are connected by induction. It remains to connect any two adjacent nonempty layers $c,c+1$.

Set $S=E-ch_n$. Their feasibility gives $`c<L`$ and $h_n\le S\le L H_{n-1}$. Reserve one occupation in each of columns $n-2,n-1$, at total cost $h_n$. The remaining sum satisfies

$$
0\le S-h_n\le L H_{n-1}-h_n .
$$

The two reserved columns have remaining capacity $L-1$ and the earlier columns have capacity $L$. When $L\ge2$ these are all positive and the interval fact applies. When $L=1$ the two reserved columns are full and the remaining capacity is exactly the prefix of length $n-3$, again an interval. This includes the empty prefix at $n=3$.

We have found an occupation vector in layer $c$ with both required ones and an available zero in column $n$. Arrange them on the same row and use $110\to001$. This joins the layers and proves transitivity on every shell.

In particular the full algebra of operators commuting with the gates consists of functions of $Q_L$. The individual sign gates force such an operator to be diagonal and transitivity makes its entries constant on each shell. Only the additive part of this algebra was counted in Section 1.

## 3. A fixed step with no privileged starting phase

Draw the directed Cayley graph with vertices $h\in G$ and one labelled edge $h\to gh$ for every $g\in\mathcal S$. It is strongly connected since the generators are involutions. At each vertex the in-degree and out-degree both equal $s=|\mathcal S|$. Consequently there is a closed tour using every edge exactly once. For instance, follow unused edges until returning to the start, then splice in further closed trails wherever edges remain. Balance prevents an open trail from getting stuck except at its start, and connectivity ensures a splice is available until all edges have been used.

Write the successive group elements as $R_j$, keeping $h_i$ for the site weights. The tour is

$$
R_0=I,\quad R_{j+1}=g_j R_j,\quad R_J=I,\qquad J=s|G|.
$$

Every group element occurs precisely $s$ times in the list $R_0,\ldots,R_{J-1}$, counted by departing edges. The use of an Euler tour for group averaging has precedent in [Viola and Knill's work on dynamical decoupling](https://arxiv.org/abs/quant-ph/0208056).

Give the controller $J$ orthogonal positions, with indices read modulo $J$. Define one fixed step on controller and registers by

$$
W(|j\rangle\otimes\psi)=|j+1\rangle\otimes g_j\psi .
$$

This is unitary and commutes with $I\otimes Q_L$. Extend the tour periodically. Products telescope to give

$$
W^t(|a\rangle\otimes\psi)
=|a+t\rangle\otimes R_{a+t}R_a^{-1}\psi,\qquad W^J=I .
$$

For any starting position $a$, as $t$ runs from zero to $J-1$ the relative elements $R_{a+t}R_a^{-1}$ again visit each group element $s$ times. A cyclic shift permutes positions and right multiplication permutes the group.

### The full quantum average

Take any initial joint state $\Omega=\sum_{a,b}|a\rangle\langle b|\otimes\Omega_{ab}$ and let $`\rho=\mathrm{Tr}_{\rm rotor}\Omega=\sum_a\Omega_{aa}`$. At each tick the partial trace kills every block with $a\ne b$, since the shifted positions remain distinct. Each surviving block has the same uniform group average just proved. Hence

```math
\begin{aligned}
\frac1J\sum_{t=0}^{J-1}\mathrm{Tr}_{\rm rotor}
 (W^t\Omega W^{-t})
&=\frac1{|G|}\sum_{g\in G}g\rho g^\dagger\\
&=\boxed{\sum_E\mathrm{Tr}(\rho P_E)\,\frac{P_E}{N_L(E)}} .
\end{aligned}
\tag{1}
```

Only nonempty shells enter. For an off-diagonal matrix unit $|b\rangle\langle b'|$, choose a site where the two configurations differ. Right multiplication of the group sum by that site's $Z$ negates the input unit and leaves the sum unchanged, so the average vanishes. For a diagonal unit, transitivity gives each target configuration in the shell equally often. The signs disappear on its projector. Linearity proves the second equality.

The stronger identity for correlated initial conditions concerns the **reduced average**. The controller need not return uncorrelated at intermediate steps. There can be additional conserved quantities of $W$ on the enlarged space, and the whole joint state recurs exactly.

## 4. What a few registers see

The number of configurations on a shell is the coefficient

$$
N_L(E)=[z^E]\prod_{i=1}^n(1+z^{h_i})^L .
$$

Use zero for an impossible charge and $N_0(0)=1$. For the uniform shell state $\sigma_{L,E}=P_E/N_L(E)$, any specified row $b$ of charge $q(b)$ has probability

$$
\Pr(b\mid E)=\frac{N_{L-1}(E-q(b))}{N_L(E)} .
\tag{2}
$$

For $k$ specified rows replace $L-1$ by $L-k$ and subtract their total charge. This is counting on the output of (1). In a mixture of shells one must average (2) with the original shell probabilities.

Fix a finite real parameter $\beta$ and the one-row distribution

$$
\gamma_\beta(b)=Z_\beta^{-1}e^{-\beta q(b)},\qquad
Z_\beta=\prod_i(1+e^{-\beta h_i}).
$$

Every configuration on the same shell has the same product probability under $\gamma_\beta^{\otimes L}$. Thus conditioning that product on $Q_L=E$ gives exactly $\sigma_{L,E}$. Write $p_{L,E}=\Pr_{\gamma_\beta^{\otimes L}}(Q_L=E)$. Using natural logarithms,

$$
D_{\rm rel}(\sigma_{L,E}\Vert\gamma_\beta^{\otimes L})=-\log p_{L,E}.
$$

Divide the rows into $\lfloor L/k\rfloor$ disjoint blocks of size $k$ and a possible remainder. Relative entropy to a product dominates the sum of the block relative entropies, by entropy subadditivity. Drop the nonnegative remainder. Permutation symmetry makes all full blocks equivalent. For $1\le k\le L$, Pinsker's inequality gives

$$
\boxed{
\mathrm{TV}(\sigma_{L,E}^{(k)},\gamma_\beta^{\otimes k})
\le\sqrt{\frac{-\log p_{L,E}}{2\lfloor L/k\rfloor}} .
}
\tag{3}
$$

Here the superscript means a marginal and total variation is half the sum of absolute probability differences. All these states are diagonal. This is a bound on a specific ensemble average. [Goldstein et al.](https://arxiv.org/abs/cond-mat/0511091) address a different question, the reduced states of typical pure vectors in an energy shell.

### Four sites per row

For $h=(1,1,2,3)$ and $\beta=\log 2$, the one-row probabilities are $128/(405\cdot 2^{q(b)})$. The four bit occupations are independent, of means $1/3,1/3,1/5,1/9$. Their weighted sum is $7/5$. Choose $E=7L/5$ when integral. The [replay](rotor.txt) uses exact integer coefficients and rational probabilities for the total variations. The bound uses the actual event probability in (3).

| Rows $L$ | Charge $E$ | One-row total variation | Bound from (3) |
|---:|---:|---:|---:|
| 5 | 7 | 0.05635846 | 0.45750646 |
| 45 | 63 | 0.00568091 | 0.18753498 |
| 90 | 126 | 0.00282493 | 0.13964751 |
| 180 | 252 | 0.00140862 | 0.10349522 |

For $45\mid L$ each column has an integer expected occupation. This count is a mode of its binomial distribution, as follows by comparing successive probabilities. A mode has probability at least $1/(L+1)$. All four counts are independent, and taking each at its mean gives the required charge. Therefore $p_{L,E}\ge(L+1)^{-4}$. In this case (3) is at most $\sqrt{2\log(L+1)/\lfloor L/k\rfloor}$, which tends to zero for any fixed $k$.

### Exact shell preparation is unnecessary for the local limit

For fixed $n$, let the initial measurement distribution of $Q_L/L$ concentrate in probability at some $\mu$ strictly between $0$ and $H_n$. The input can have coherence. There is a unique finite $\beta$ with

$$
\mu=\sum_i h_i p_i,\qquad p_i=(1+e^{\beta h_i})^{-1},
$$

since the right side decreases continuously from $H_n$ to zero with derivative $-\sum_i h_i^2p_i(1-p_i)<0$.

For any sequence $E/L\to\mu$, round $L p_i$ to a nearest integer $u_i$ for $i\ge2$ and set $u_1=E-\sum_{i\ge2}h_i u_i$. This works because $h_1=1$. Then $u_i/L\to p_i$ for every $i$, so all counts are feasible eventually. Write $r_i=u_i/L$. A binomial distribution with parameter $r_i$ has a mode at $u_i$. Changing its parameter to $p_i$ multiplies the probability of this count by $\exp[-L D_{\rm bin}(r_i\Vert p_i)]$, where $D_{\rm bin}$ is relative entropy of two Bernoulli distributions. Independence yields

$$
-\frac1L\log p_{L,E}
\le\frac{n\log(L+1)}{L}+\sum_i D_{\rm bin}(r_i\Vert p_i)\longrightarrow0.
$$

It follows from (3) that the $k$-row marginal converges to $\gamma_\beta^{\otimes k}$ along every such sequence. This also proves convergence for the original mixtures in (1). Indeed, for any fixed tolerance there is a neighbourhood of $\mu$ and a sufficiently large $L$ beyond which every shell in that neighbourhood meets the tolerance. Otherwise a sequence of violating shells could be chosen with $E/L\to\mu$. The remaining shells carry vanishing probability, and total variation is convex in the first input.

For example independent copies of any row state with mean charge $7/5$ in the four-site model meet the concentration hypothesis by the variance bound for independent bounded outcomes. The initial state need not be Gibbs. A mixture retaining substantial mass near two different charge densities need not give a single Gibbs limit. Equal weights on the all-empty and all-full configurations persist unchanged and give perfectly correlated bits.

## 5. What the construction spends

* **A finite program.** The schedule is encoded in the step $W$. Its controller uses $J=s|G|$ positions, and $|G|\ge 2^{nL}$ already from independent signs. This is an existence construction with no efficiency or minimality claim.
* **A choice of observation.** The mean is over integer ticks covering a complete cycle. For $T$ consecutive ticks the trace distance of the reduced average from (1) is at most $(T\bmod J)/T$, by separating complete turns from the remainder. A uniformly sampled tick on independent repetitions also has mean (1). Repeated invasive measurements during a single run can alter the orbit. No device for choosing a tick or reading an undisturbed state is derived here.
* **A time convention.** With unit tick duration and $\hbar=1$, choose eigenphases $W=\sum_\theta e^{-i\theta}R_\theta$ and put $K=\sum_\theta\theta R_\theta$. Then $K$ is time-independent, commutes with $I\otimes Q_L$ and reproduces every integer step. The logarithm can be highly nonlocal. The calculation of (1) is stroboscopic, with no assertion about the continuous-time mean between ticks.
* **An input distribution.** The step preserves every shell probability. Concentration chooses the parameter in the local limit. The gates alone do not select a charge density, a temperature or a preferred sign for energy.

The [rebuilding experiment](Equilibrium.md) changes how inputs are prepared between steps. Here the closed motion stays reversible and periodic, and the averaging operation produces the equilibrium reading. An individual basis configuration starting with a definite controller position remains a basis configuration up to sign at every tick. Its time average can be uniform on a very large shell.

## 6. Verification

[The Lean file](Rotor.lean) checks the scalar recurrence, multiplication of successive relative steps, invariance of finite sums under a change of base, transitive orbit averaging and the full-cycle identity given a schedule with uniform visits. For the signed group the action in that orbit statement is on basis labels, ignoring the signs. Connectivity, the tour construction, the quantum channel and the local limit are written arguments.

Run **python -B rotor.py** with NumPy and assertions enabled. The [script](rotor.py) checks all 123,018 occupation vectors for $2\le n\le7$, $1\le L\le4$ and evaluates the four shell examples above. For **one** register of three sites it enumerates 64 group elements and a period of 320. For four sites it finds 3,072 elements and a period of 21,504. It checks all directed edges, uniform visits, four starting phases per tour and the group average on every matrix unit. The [saved results](rotor.txt) concern finite constructed models only.
