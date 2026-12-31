# How far can a short calibration reach?

**Bounded Observer · R486 · Written results and synthetic calculations**

[Calculation](rank.py) · [Results](rank.txt) · [Earlier comparison test](../Draft-R485/Horizon.md)

An observer can sometimes establish how much memory a device **must** have. To guarantee predictions about the distant future the observer needs something else, a bound on how many independent ways the past can affect future observations.

The distinction can be tested. Given that extra bound, a short calibration limits the effect of a single unreported visit **regardless of how far in the future we look**. If a subsequent experiment exceeds this limit, the proposed bound or a calibration premise has failed. Comparing two slightly different devices over many visits has a different cost. Their discrepancy can grow linearly with the number of visits.

## 1. What the observer measures

Use a finite persistent register and fixed completely positive trace-preserving interactions with fresh carriers. Both compared devices start independently of the laboratory. Button choices are classical and may be adaptive. Histories are closed under concatenation and the specified insertion. Calibration suffixes have no information from the prefix beyond the conditional preparation. A calibration prefix is a record of selected outcomes from the common start. Its probability must be positive. Discard laboratory systems at the end of the prefix. Its conditional register state is $\rho_i$. A suffix test is a future experiment with a yes event, represented on the register by an effect $0\le E_j\le I$.

Choose $r$ prefixes and $r$ tests. Prefix 1 is the empty prefix, test 1 is certain. Measure
$$
 H_{ij}=\Pr(\text{test }j\mid\text{prefix }i)=\mathrm{Tr}(\rho_i E_j),\qquad
 S_{ij}=\mathrm{Tr}(G(\rho_i)E_j).
$$
Here $G$ is one specified extra operation on the register with no outcome retained. It could be the random button and discarded mixed carrier of R485. It acts independently of the laboratory memory. Apart from this visit the two schedules agree. Both first columns are exactly one.

The **predictive rank** is the rank of the entire array of past and future probabilities. Conditioning each nonzero row leaves its rank unchanged. This is often called Hankel rank. Equivalently take the real span of reachable hidden Hermitian matrices and identify two that give the same answer to every future test. Its dimension is the predictive rank. Since $H$ factors through this space,

```math
 \mathrm{rank}\,H\le\text{predictive rank}\le h^2
```

for hidden Hilbert dimension $h$. For a classical register of $q$ states the last bound is $q$. Thus a certified invertible minor of size $r$ forces at least $\lceil\sqrt r\rceil$ quantum levels or $r$ classical states. It need not force either minimum to be sufficient.

A mixture of exactly $k$ distinct fixed channel tables with positive weights has predictive rank **exactly $k$** under complete access. The upper bound follows by storing the table label. To see the lower bound, choose a randomized one-call yes test whose probabilities $p_i$ on the tables are all different. Take a distinguishing test for each pair and mix with generic positive weights. Equality on any pair excludes only a proper hyperplane of weights. For $a,b=0,\ldots,k-1$, the probability of $a+b$ consecutive yes outcomes is $\sum_i w_i p_i^{a+b}$. This matrix is a Vandermonde matrix times the positive diagonal of weights times its transpose and has rank $k$. Nearly equal probabilities can make the measurement impractical.

**Stronger dimension witness from a common measurement.** Suppose the $r$ calibration prefixes can each be followed by the same experiment with $r$ mutually exclusive guesses and no retained side information. Let $F_i$ be the corresponding effects. Then $`\sum_i\Pr(i\mid i)=\sum_i\mathrm{Tr}(\rho_i F_i)\le\sum_i\mathrm{Tr}\,F_i\le h`$. Diagonal success at least $1-\epsilon$ forces $h\ge\lceil r(1-\epsilon)\rceil$. This is the same physical bottleneck as the [counting experiment](Single.md). In particular $k$ distinct positive fixed tables require at least $k$ hidden levels. Classify two successive long blocks by empirical frequencies of the distinguishing one-call test above. Conditional on a given table the classification errors vanish by the law of large numbers. Each first-block label has a positive limiting probability, so the conditional success for the second block approaches one on every label. Apply the bound and take the limit. The ring in section 5 attains the same lower bound exactly.

**Extra premise for prediction.** From here through section 4 assume a separate upper bound of $r$ on predictive rank and an invertible $H$. The bound might come from a trusted construction, such as $r=h^2$ for a device with a known Hilbert dimension bound $h$. Otherwise treat it as a hypothesis. The rank applies to all interventions under discussion, including $G$. For arbitrary quantum memory between slots require complete access in the definition of rank. A finite spanning family of one-slot preparations and measurements suffices, since its linear combinations give all matrix entries of the open-slot process. With restricted classical probes only, apply the results to that class.

## 2. A bound on one hidden change

Put
$$
 C=H^{-1}(S-H)H^{-1}.
$$
For every possible past, even one selected by conditioning on positive-probability outcomes **before** the extra call, the total variation distance between the future records with and without that call is bounded by

```math
 T_{\rm cl}=\frac12\max_{z_1=1,\ 0\le z_j\le1}\|zC\|_1
```

if the laboratory retains classical information. Here $z$ is a row and the norm sums absolute values. The maximum can be taken over vertices. A bound that needs no vertex search and allows the laboratory to keep arbitrary finite quantum memory is
$$
 T_{\rm q}=\frac12\sum_{j,i}|C_{ji}|.
$$
Either bound may be clipped at one. For $r=2$ the tighter $T_{\rm cl}$ works even with quantum memory. These bounds concern whole future distributions. Postselecting rare outcomes **after** the call can amplify conditional differences.

**Proof.** For a current hidden state with row of scores $z$, its coordinates in the prefix basis are $zH^{-1}$ modulo invisible differences. After the inserted call the change of coordinates is $zC$. Since $C\mathbf 1=0$, the largest change of a future event of probabilities $f_i\in[0,1]$ on the basis states is bounded by half the absolute sum of these coordinates. Adaptivity is included in the definition of a future event.

For a joint register and laboratory state $\sigma$, form the positive matrices

```math
 Z_j=\mathrm{Tr}_{\rm reg}[(E_j\otimes I)\sigma],\qquad
 0\le Z_j\le Z_1,\qquad \mathrm{Tr}\,Z_1=1 .
```

The same coordinates work entry by entry. Indeed expand the laboratory Hermitian matrices in a real Hermitian basis. At each call the hidden coefficients evolve by linear combinations of the one-slot probe maps, by expanding the carrier input and output in spanning Hermitian bases. Thus they remain in the reachable span, and any coefficient invisible to all suffixes gives zero in every continued experiment. This is where the full-access rank assumption matters.

With initial register $\rho_i$, an arbitrary common future protocol and event induce an effect $F_i$ on the retained laboratory state. The change in event probability is exactly
$$
 \sum_{j,i} C_{ji}\mathrm{Tr}(Z_j F_i).
$$
Replace $F_i$ by $F_i-I/2$ using the zero row sums. Each term before its coefficient has absolute value at most $1/2$, proving $T_{\rm q}$. When $r=2$, split $Z_1$ as $(Z_1-Z_2)+Z_2$. The two positive matrices weight the vertex rows $(1,0)C$ and $(1,1)C$ with traces summing to one. This proves the sharper statement.

**An example attaining the bound.** A hidden bit starts at zero. It can be read without change or set to one. Use the empty prefix and the command setting it to one, with the certain test and the test asking if the bit is one. Let the ignored operation set it to one with probability $p$, set it to zero with probability $q$, and otherwise leave it alone. Then

```math
 H=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
 C=\begin{pmatrix}-p&p\\ p+q&-p-q\end{pmatrix},\quad
 T_{\rm cl}=\max(p,q).
```

Prepare whichever bit is more likely to change and read once afterward. The attained change is $\max(p,q)$. Repeated future readings add no power to separate these two cases.

## 3. Intervals, sampling and the cost of conditioning

Matrix inequalities here are entrywise. If $|H-H_0|\le U$, put $R=|H_0^{-1}|$. A sufficient certificate is that the maximum row sum of $RU$ is less than one. The inverse series then gives
$$
 L=(I-RU)^{-1}R,\qquad |H^{-1}|\le L,\qquad |H^{-1}-H_0^{-1}|\le L-R .
$$
This certifies the rank **lower** bound even without the extra premise. Whenever $|S-S_0|\le V$, define $B_0=S_0-H_0$ and $C_0=H_0^{-1}B_0H_0^{-1}$. Expanding the difference gives
$$
 |C-C_0|\le W=(L-R)|B_0|L+R|B_0|(L-R)+L(U+V)L.
$$
Enforce the known first columns in the centers and intervals. Add $\sum_{ji}W_{ji}/2$ to the appropriate point bound. The [calculation](rank.py) checks all corners of the example with $p=0.02$, $q=0.08$ and radius $1/200$ on each nonconstant score. The bound rises from $0.08$ to $3086/27225$, about $0.1134$. If a later event has a certified change above this ceiling, at least one calibration premise or the rank-two cap fails. A failed inverse certificate on its own can mean that the test was too imprecise.

For $M$ binomial scores with $N$ independent accepted preparations per score, a simultaneous radius is $\sqrt{\log(2M/\alpha)/(2N)}$ at confidence at least $1-\alpha$ by Hoeffding and a union bound. This requires independent restarts and a fixed design, or new data after selecting the minor. With prefix probability $p_i$, reaching $N$ accepted copies costs $N/p_i$ starts on average. The proof does not supply such starts. Systematic calibration error needs its own allowance.

## 4. Predicting a sequence when every call can differ

Consider two physical models $A,B$ satisfying the same rank cap, each with a certified invertible calibration on the chosen prefixes and tests. The internal devices can differ. For button $a$ let $\mathcal M^a_{ij}$ be the visible one-carrier map after prefix $i$ with suffix success $j$, **without normalizing on that success**. Run the suffix on fresh carriers. These are completely positive trace-nonincreasing maps. Test 1 gives an ordinary channel.

Let $D\ge|H_A-H_B|$. Let $\delta^a_{ij}$ bound the trace-norm change between the two short maps on any unit-trace positive input, including a retained reference. A usable bound is the carrier input dimension times the trace norm of the difference of the normalized-input Choi matrices. Indeed any pure carrier-reference input is obtained from a normalized entangled pair by a matrix on the reference with squared operator norm at most the carrier dimension. Mixed inputs follow by convexity. For classical observations use the sum of absolute probability differences over the one-step outputs for that choice of input.

Let $c_i$ bound column $i$'s absolute sum in $H_A^{-1}$ and $b_j$ bound row $j$'s absolute sum in $H_B^{-1}$. The matrices $L$ above provide these directly. Define $m_i=\max_a\sum_j\delta^a_{ij} b_j$. For any $n\ge1$ calls and the same adaptive laboratory protocol the total variation between complete records obeys

```math
 \boxed{\displaystyle
   \mathrm{TV}_n\le
   \min\left\{1,\frac{m_1+(n-1)c^\top(m+Db)}2\right\}.}
```

This compares two physical processes compatible with the short observations. A noisy array propagated by formal inversion alone need not produce probabilities. The bound avoids multiplying a poorly conditioned inverse at every step. Conditioning and the cost of obtaining enough data can still be severe.

**Proof by changing one cut at a time.** For $B$ set $`Q_j=\sum_i(H_B^{-1})_{ji}\rho_i^B`$. This signed matrix has scores equal to unit row $j$, trace $\mathbf 1_{j=1}$ and trace norm at most $b_j$. At a cut after an $A$ prefix, represent its joint state in the $A$ prefix basis by laboratory coefficients $`\Lambda_i=\sum_j (H_A^{-1})_{ji} Z_j`$. Then $`\|\Lambda_i\|_1\le c_i`$ by positivity of $Z_j$.

Define an intermediate prediction by running $A$ to this cut, replacing its hidden state by the signed $B$ representation $\sum_j Q_j\otimes Z_j$ preserving every chosen score, and running $B$ thereafter. This is an algebraic interpolation. It need not be preparable. At the final cut the laboratory marginal is unchanged because only $Q_1$ has nonzero trace.

Compare moving the cut across one call. Before that call the signed replacement is

```math
 \sum_i \rho_i^B\otimes\Lambda_i+
 \sum_{ij}(H_A-H_B)_{ij}\,Q_j\otimes\Lambda_i.
```

The second sum contributes trace norm at most $c^\top D b$ under the subsequent physical evolution. For the first sum, taking the step in $A$ and replacing afterward versus taking it in $B$ changes the output at test $j$ by the difference of the short maps. Expand the result on the $Q_j$. If $\mathcal P_a$ prepares the next carrier and laboratory memory on branch $a$, then $`\sum_a\|\mathcal P_a(\Lambda_i)\|_1\le\|\Lambda_i\|_1`$ by trace-norm contraction of a flagged instrument on Hermitian inputs. Each short-map bound extends to signed Hermitian inputs by taking positive and negative parts. The short-map contribution therefore costs at most $\sum_i c_i m_i$ in trace norm. Invisible remainders have no effect on later records by the argument of section 2.

For the first step compare directly with the true $B$ start, which is prefix 1. There is no initial signed replacement cost, giving $m_1$. Summing the $n$ differences and dividing by two for total variation proves the bound. On a rank-one source, always zero versus independent rare clicks of probability $\eta$ gives actual distance $1-(1-\eta)^n$ against the bound $n\eta$. The linear slope cannot be reduced uniformly.

## 5. What finite observations can never certify by themselves

For any chosen $m\ge2$ take a hidden ring of $m$ independent fair bits. A reversible button flips the passing qubit if the first bit is set, then rotates the ring. Start the register maximally mixed. Through $m$ calls the entire visible process agrees with a rank-one source of fresh fair flips. The agreement includes entangled probes. At $m+1$ the first flip repeats. Send zero bits, insert an ignored call strictly between the first and last of $m$ observed visits, and ask whether their two endpoint results agree. The probability rises from $1/2$ to one.

Reading the first $m$ outputs identifies the whole word. The next $m$ outputs repeat it. Those conditional rows and exact-word tests give a $2^m$ identity minor. The ring is a mixture of $2^m$ deterministic sequences, so its predictive rank is exactly $2^m$. It has a stationary full-rank start and a time-independent joint unitary. A long stretch of perfect short agreement alone cannot supply the upper bound needed in section 2.

The rank method belongs to the literature on [observable operator models](https://doi.org/10.1162/089976600300015411), [quantum process identification](https://doi.org/10.1088/1367-2630/ab3598) and [stability of predictive representations](https://arxiv.org/abs/2209.14990). These arguments are offered for review without a priority claim. [The synthetic checks](rank.txt) cover finite examples. They supply no measurement of nature's hidden dimension.
