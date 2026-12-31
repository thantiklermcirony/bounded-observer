# How many copies does a blind reader need?

**Daniel John Murray · Bounded Observer R538 · Paper theorem**  
[Blind comparison](Blind.md) · [Numerical checks](cost.py) · [Transcript](cost.txt)

The reader has to distinguish many possible ratios. Each ratio leaves a different pattern of interference, yet most occupations can have almost no partner with which to interfere. Counting how much information survives gives a bound on **every measurement** of the supplied blocks, including a joint measurement of the whole collection.

## Model and result

Two labelled positive gaps have unknown ratio $a/b=p/q$, with $p,q$ positive coprime integers and $p+q\le D$. A block of size $K$ contains $K$ balanced two-level copies of each gap. All copies in one block undergo a common translation averaged so that precisely the coherences between unequal total energies disappear. Distinct blocks undergo independent averages conditional on the ratio. In the symmetric occupation basis $z=(x,y)$, write

$$
b_x=2^{-K}\binom Kx,\qquad P_z=b_xb_y,\qquad s(z)=px+qy.
$$

Extend the weights by zero outside the support. The supplied state is

```math
\rho_{p,q,K}=\sum_s |v_s\rangle\langle v_s|,\qquad
v_s=\sum_{z:s(z)=s}\sqrt{P_z}\,|z\rangle .
```

The list of positive block sizes $K_i$ is fixed in advance. The cost is $C=2\sum_i K_i$ two-level copies. Allow any measurement independent of the unknown answer, with quantum memory, processing of earlier results and collective access to all blocks. The reader has no extra sample of the dynamics, record of the averaging times or access to the system that removed the coherences. The measured states contain all the available information about the ratio.

For an integer $D\ge4$ and error tolerance $0<\delta\le1/4$, the minimum cost ensuring worst-case error at most $\delta$ obeys

```math
\boxed{\displaystyle C_{\min}=\Theta\!\left(D^2\big(\log D+\log(1/\delta)\big)\right).}
```

Logs are natural. For the upper bound, [the blind measurement](Blind.md) uses two blocks of size $K=2D^2$ per trial. One outcome scores the entire list of fewer than $D^2$ candidates. Each cosine score lies in $[-1,1]$, has mean at least $1/4$ for the true ratio and mean zero for every other reduced candidate. Thresholding empirical means at $1/8$ takes at most $\lceil128\log(D^2/\delta)\rceil$ independent trials by a one-sided Hoeffding bound and the union bound. Correlation between scores from the same trial is allowed.

Two lower bounds explain the two logarithms. One counts the information about a list of alternatives. The other asks how reliably even two alternatives can be separated.

## 1. Information about a whole list

Choose a random label $Q$ uniformly from $\lceil D/2\rceil,\ldots,D-1$, giving $N=\lfloor D/2\rfloor$ possible ratios $1/Q$. All are in the promised class. Write $H$ for classical entropy and $S$ for von Neumann entropy. For one block and a fixed $Q=q$, the nonzero eigenvalues of $\rho_{1,q,K}$ are the sector masses $d_s=\sum_{s(z)=s}P_z$, since the vectors $v_s$ are orthogonal. Thus $S(\rho_{1,q,K})=H(s(Z))$ with $Z$ distributed as $P$. Every candidate has the same occupation probabilities.

For a measurement result $Y$, the [Holevo bound](https://www.mathnet.ru/php/archive.phtml?jrnid=ppi&option_lang=eng&paperid=903&wshow=paper) limits $I(Q;Y)$ by the entropy of the mean input state minus the average input entropy. The mean state has diagonal $\bigotimes_i P^{(i)}$ in the occupation basis. Its entropy is at most that of this diagonal, since dephasing averages diagonal unitary conjugations and entropy is concave. Each conditional input is a product over blocks. Write $s_q(x,y)=x+qy$. Subtracting the average input entropy gives

```math
I(Q;Y)\le \frac1N\sum_{q=\lceil D/2\rceil}^{D-1}
\sum_i H\!\left(Z_i\mid s_q(Z_i)\right),
```

since $H(Z_i)-H(s_q(Z_i))=H(Z_i\mid s_q(Z_i))$ for each deterministic sector map.

### Sector entropy from overlap

Fix one block and $q$. In a sector of mass $d_s>0$, the conditional weights are $r_z=P_z/d_s$. Jensen's inequality gives $H(r)=2\sum_z r_z\log(1/\sqrt{r_z})\le 2\log\sum_z\sqrt{r_z}$. A second application across sectors gives

```math
\begin{aligned}
 H(Z\mid s(Z))
 &\le\log\sum_s\left(\sum_{z:s(z)=s}\sqrt{P_z}\right)^2\\
 &=\log\left(1+2\sum_{j\ge1}h_{jq}h_j\right),\qquad
 h_t=\sum_x\sqrt{b_xb_{x+t}} .
\end{aligned}
```

The identity counts all ordered pairs in a sector. Their displacement is $j(q,-1)$ for an integer $j$. The diagonal contributes one, and the two directions contribute equally.

For $t\ge0$, multiply the two factors under the square root by $e^{-\lambda(x-K/2)}$ and its reciprocal. Cauchy–Schwarz on the full integer line yields

$$
h_t\le e^{-\lambda t/2}\cosh(\lambda/2)^K
 \le e^{-\lambda t/2+K\lambda^2/8}
 =e^{-t^2/(2K)}\quad\text{at }\lambda=2t/K .
$$

Here $\log\cosh u\le u^2/2$ follows by integration of $\tanh u\le u$ for $u\ge0$. Using $\log(1+x)\le x$ and $e^{-x}\le 1/(ex)$ for $x>0$ gives

$$
 H(Z\mid s(Z))\le 2\sum_{j\ge1}e^{-j^2q^2/(2K)}
 \le \frac{4K}{e q^2}\sum_{j\ge1}\frac1{j^2}
 =\frac{2\pi^2}{3e}\frac{K}{q^2}.
$$

This estimate applies even when the blocks have different sizes. Since $q\ge D/2$, the total accessible information is at most $4\pi^2 C/(3eD^2)$ nats.

### Information needed by the reader

On this list the average probability of decoding error is at most $\delta$. The error flag costs at most $\log 2$ nats. Given a correct guess the label is known, while an error leaves at most $N-1$ alternatives after guesses are restricted to the list. These are the steps of Fano's inequality. They give $H(Q\mid Y)\le\log 2+\delta\log N$, and hence

$$
\boxed{\displaystyle
C\ \ge\ \frac{3eD^2}{4\pi^2}
\left((1-\delta)\log\lfloor D/2\rfloor-\log 2\right).}
$$

The bound can be vacuous for a short list. It proves the $D^2\log D$ cost for large $D$ at fixed error.

## 2. Reliability even for two choices

Take $1/(D-1)$ and $1/(D-2)$ and put $L=D-2\ge2$. In each block, restrict attention to the central stripe $G$ with $`|x-K/2|<L/2`$. Both sector maps are injective on this stripe. Two different occupations in the same sector would need their first coordinates to differ by at least $L$.

For either map, the vector $\sum_z\sqrt{P_z}|z\rangle|s(z)\rangle$ purifies the block when distinct sector names are orthonormal. Relabel the auxiliary names in the two purifications so that they agree on every $z\in G$. This is possible by injectivity on $G$. Use disjoint names for the remaining sectors. The overlap of these purifications is at least $g_K=\Pr(Z\in G)$.

For completeness write $u=K/L^2$. The stripe has mass

$$
g_K\ge e^{-4u}.
$$

* If $u\le1/2$, Chebyshev's inequality with variance $K/4$ gives $g_K\ge1-u\ge e^{-2u}$.
* If $u\ge1/2$, the central interval of radius $\sqrt K$ has mass at least $3/4$ and at most $3\sqrt K$ integer sites. The stripe lies inside it and contains at least $L-1\ge L/2$ sites. The binomial weights decrease away from the centre. Hence $g_K\ge L/(8\sqrt K)=1/(8\sqrt u)\ge e^{-4u}$. The last inequality follows because $4u-\log(8\sqrt u)$ is positive at $1/2$ and increasing thereafter.

Tensoring these purifications gives overlap at least $\exp(-2C/L^2)$. For any measurement let $A,B$ be the two outcome distributions. Cauchy–Schwarz on each measurement effect and the triangle inequality give $\sum_y\sqrt{A_yB_y}$ at least the absolute overlap of the purifications. Another Cauchy–Schwarz application to $|A_y-B_y|=|\sqrt{A_y}-\sqrt{B_y}|(\sqrt{A_y}+\sqrt{B_y})$ gives

$$
1-2\delta\ \le\ \mathrm{TV}(A,B)
\ \le\ \sqrt{1-e^{-4C/L^2}} .
$$

The first inequality follows by looking at the decision event for the first candidate. Thus

$$
\boxed{\displaystyle
C\ \ge\ \frac{(D-2)^2}{4}\log\frac1{4\delta(1-\delta)}.}
$$

Together the two lower bounds give the stated order, including the confidence term. They bound the number of input copies. The clock time, preparation cost, storage and gate accuracy are separate resources.

## 3. What changes with an engineered occupation distribution?

Suppose each gap instead supplies an equal coherent superposition of the symmetric occupation states $0,\ldots,K$ before the common average. This requires a different preparation. The overlap becomes $`h_t=(1-t/(K+1))_+`$ for $t\ge0$, where the subscript takes the positive part. With $K=2D$ the true moment is at least $1/4$ since $h_ph_q\ge1-(p+q)/(K+1)$. The same blind reader therefore uses $O(D(\log D+\log(1/\delta)))$ copies.

**This order is sharp even allowing arbitrary joint preparations before the averages.** Retain the fixed list $K_i$ and the independent common translations of the blocks. Allow a ratio-independent input entangled across gaps and blocks, together with any untouched auxiliary system. The reader may also have its purification. Decompose that pure input into orthogonal components according to the entire occupation tuple $`\mathbf z=(z_i)_i`$. Each nonzero component has the form $\sqrt{P_{\mathbf z}}|\eta_{\mathbf z}\rangle$ for a normalized direction that can include all degeneracies and auxiliary degrees of freedom. These directions are common to every hypothesis. After the independent averages, each joint sector with label $`(s_q(z_i))_i`$ is again pure when normalized.

In the first lower bound the common diagonal has entropy $H(\mathbf Z)$. Conditional on a joint sector, there are at most $\prod_i(1+\lfloor K_i/q\rfloor)$ possible tuples, since the first occupation in block $i$ moves in steps of $q$. Thus the same entropy argument gives

$$
I(Q;Y)\le\max_{q\ge D/2}\sum_i\log(1+K_i/q)\le C/D .
$$

For the two-choice lower bound, partition each first coordinate into consecutive sets of length at most $L$, using $\lceil (K_i+1)/L\rceil=1+\lfloor K_i/L\rfloor$ sets. One product of these sets has probability at least

$$
\prod_i (1+\lfloor K_i/L\rfloor)^{-1}
\ \ge\ e^{-\sum_i K_i/L}=e^{-C/(2L)} .
$$

Both joint sector maps are injective there. Matching auxiliary names on this product, as in section 2, proves $C\ge L\log(1/[4\delta(1-\delta)])$. Neither argument needs independent occupations across blocks. Together with the uniform preparation this gives order $D(\log D+\log(1/\delta))$ for the best joint input. The gain comes from spreading the occupations over a width of order $K$ before the comparison. Preparing that spread may itself be expensive.

These results assume the exact common average within each block and independent averaging times across blocks. An observer given a reference that undergoes the same translation, a tunable evolution or correlations between averaging times has another statistical experiment. The scaling laws here apply to the stated input families. They do not derive the energy spectrum or the averaging mechanism from boundedness.
