# Measuring the score of a superposition one cannot prepare

**Daniel John Murray · Bounded Observer R552 · Written mathematics and a prospective test**

[Exact checks](sampling.py) · [Transcript](sampling.txt)

The sealed archive excludes one route. There is no archive entry common to all routes, so the exact pooling operation in the note after R551 has zero success coefficient. Yet every launch can contribute to the **number** that the full comparison would have produced.

For three routes, read the accessible archive first. It tells the observer which pair can interfere. On that pair let a plus-port acceptance count as $1$, a minus-port acceptance as $-1/3$, and either rejection as zero. The mean is the desired unnormalized accepted score. The negative weight is essential to this calculation. It gives no device that outputs the missing three-way superposition.

This paper gives the optimal worst-case variance among unbiased estimators under explicit access assumptions. It also turns the three-route inconsistency of R551 into a test with a fixed budget of 800 launches, allowing the common preparation to drift between launches.

## 1. Scores and access

For $m\ge3$ routes take unit data vectors $z_i$ and a common binary report with acceptance effect $0\le P\le I$. Write

```math
D_{ij}=\mathrm{Re}\,\langle z_i,z_j\rangle,\qquad
K_{ij}=\mathrm{Re}\,\langle z_i,P z_j\rangle,\qquad J=D-K.
```

The observer receives the report and may measure the label and accessible archive $A$. The protected archive $R$ and the remaining data are unavailable. The binary report is extra access beyond the exact preparation problem. Without it the same interference experiments measure $D$, and generally say nothing about $K$.

The launch state is
$$
\frac1{\sqrt m}\sum_i |i\rangle |\eta_i\rangle_{AR}|z_i\rangle,
\qquad
|\eta_i\rangle=\frac1{\sqrt{m-1}}\sum_{a\ne i}|a\rangle_A|a\rangle_R .
\tag{1}
$$
A fresh two-route launch restricts the outer sum to the chosen pair and normalizes it by $\sqrt2$, keeping these same tags. These are distinct input resources. The phases, equal amplitudes and factored form of each summand matter.

Write $a_0$ for the mean diagonal of $K$ and $b_0,s$ for the means of $K,D$ respectively over distinct ordered pairs. For the uniform **average** of the data vectors put
$$
y=\frac1{m^2}\sum_{i,j} K_{ij}=\frac{a_0+(m-1)b_0}{m},\qquad
d=\frac1{m^2}\sum_{i,j} D_{ij}=\frac{1+(m-1)s}{m}.
$$
Here $d$ is a squared norm, unrelated to representation dimension. For $d>0$ the conditional acceptance of a normalized coherent pool would be $y/d$. In the R551 test on a distinguished route and the average of the others, one may take this list to consist of the others alone when there are at least three of them. Its $d$ follows from the uniform-port probability and the covariance assumption there. In the specific three-route audit of section 4 the other two routes already form a pair. The inaccessible operation there would be the **full signed three-route combination**.

## 2. Three ways to collect the comparisons

Measure $A$ in its archive basis. The protected register has already removed coherence between different values of $A$. In (1) each archive entry occurs with probability $1/m$ and leaves an equal coherent list of the other $m-1$ labels with a common tag. An observer who can interfere only two labels at once can now select an unbiased pair **without losing any launches**. On a surviving list of length $k=m-1$ use a measurement with one operator
$$
\frac{|i\rangle\langle i|+|j\rangle\langle j|}{\sqrt{k-1}}
$$
for each unordered pair in the list. Their squared operators sum to identity on this list. The outcome is uniform over its pairs and leaves an equal superposition of those two. Each pair is uniform also after averaging over the archive.

For a fresh pair chosen uniformly in advance, the archive entry is compatible with both labels with probability $\mu=(m-2)/(m-1)$. Otherwise it identifies just one and gives an ordinary single-route report. Keep those trials. We have three protocols.

| Input and allowed interference | Probability $\mu$ of a coherent list | List size $L$ |
|---|---:|---:|
| Fresh pair chosen first | $(m-2)/(m-1)$ | $2$ |
| Pair selected after reading $A$ in (1) | $1$ | $2$ |
| Entire surviving list in (1) | $1$ | $m-1$ |

Let $H$ indicate a coherent list. On it project the label onto the uniform vector of that list or its orthogonal complement. Set $X=1$ on the uniform port and $X=-1/(L-1)$ on its complement. For $H=0$ put $X=0$. Let $B=1$ on acceptance and $-1$ on rejection.

Conditional on $H=1$ the list is uniform. Its mean uniform-port probability is $[1+(L-1)s]/L$, and its mean probability of both that port and acceptance is $[a_0+(L-1)b_0]/L$. These follow by expanding the squared sums and counting how often each entry appears. Consequently
$$
\mathbb E(X\mid H=1)=s,\qquad
\mathbb E(BX\mid H=1)=2b_0-s,\qquad \mathbb E B=2a_0-1.
$$
The last mean also holds separately on every occurring value of $H$.

**No prior calibration of $s$.** Put $c=(m-1)/(m\mu)$. A single unbiased reading of $y$ is

```math
Z_0=\mathbf1_{\{B=1\}}\left(\frac1m+c H X\right).
\tag{2}
```

Removing the indicator estimates $d$. On the entire surviving list the two weights in parentheses simplify to $1$ and $-1/[m(m-2)]$. On the pair protocols the weights can be larger. Average the readings before forming any ratio. The ratio of estimates need not be unbiased and is unstable at small $d$.

**Other R551 entries.** For a specified fresh pair $i,j$, $X$ on $H=1$ is a sign. The mean of $`\mathbf1_{\{B=1\}}HX/\mu`$ is $K_{ij}$. Pairing the distinguished route with a uniformly random other label thus estimates its cross term against their average. Using rejection gives $J_{ij}$. Ordinary single-route acceptances estimate the diagonal terms. These readings suffice for the compressed R551 matrices without creating either averaged output.

## 3. The exact cost when the mean overlap is known

Assume $`-1/(m-1)<s<1`$ known. At the endpoints the admissible tables can lose rank and the lower-bound argument below need not apply. Define
$$
V_L=\frac{(1-s)(1+(L-1)s)}{L-1},\qquad
W=d+cH(X-s),\qquad
C=d^2+\frac{(m-1)^2}{m^2\mu}V_L .
$$
Then $\mathbb E W^2=C$ since $V_L$ is the conditional variance of $X$. A better centered reading is
$$
Z=\tfrac12(d+B W).
$$
It is unbiased by section 2 and

```math
\mathrm{Var}\, Z=C/4-(y-d/2)^2 .
```

**Theorem.** For $N$ independent launches the minimum worst-case variance among estimators unbiased on all such tables is $C/(4N)$ in each row of the protocol table. The sample average of $Z$ attains it. For fresh pairs one may choose the next pair from earlier results. For the second row the observer first selects a pair as specified, retaining the classical labels. For the last row arbitrary measurements on the accessible registers after the fixed report are allowed. The three statements use the corresponding input resource on every trial. The theorem does not restrict an observer with direct access to the data to this precision.

**Proof.** The upper bound follows from the displayed variance. For the lower bound use the symmetric subfamily with $D_{ii}=1$, $D_{ij}=s$ off the diagonal, and

```math
K_\theta=D/2+\theta B_0,\qquad
(B_0)_{ii}=d,\qquad (B_0)_{ij}=sd+cV_L\quad(i\ne j).
```

This is physical for sufficiently small positive and negative $\theta$. Indeed $D$ is positive definite, so $K_\theta,J_\theta$ remain positive semidefinite. Their Gram factors in orthogonal summands give the vectors and a fixed report projection as in R551. The derivative of $y$ is $C$.

For a fixed archive entry and report, the accessible label matrix on its surviving list has constant diagonal and constant off-diagonal entries. Its eigenspaces are the uniform line and its complement, independent of $\theta$. Within each eigenspace the normalized state is independent of $\theta$. A private one-label case carries no extra information. Hence the classical values $H,X,B$ suffice on this subfamily. Any further measurement can be simulated by preparing the corresponding known sector states, even for collective readout. The law does not depend on which pair was chosen. Classical adaptation cannot increase the information here.

Specifically $H,X$ have fixed law and direct substitution gives
$$
\Pr_\theta(B=1\mid H,X)=\tfrac12+\theta W .
$$
At zero the derivative of the log probability is $2BW$ with mean zero and second moment $4C$. For $N$ trials these derivatives add with second moment $4NC$. Differentiating the unbiased mean of any estimate at zero gives its covariance with that sum, namely $C$. Cauchy–Schwarz forces variance at least $C/(4N)$. This is the elementary score proof of the information bound. The parameter-independent simulation transfers it to all allowed measurements.

**Why the input matters.** At $s=0$ the target $d=1/m$ is small. The following entries give the worst-case variance times $N$ for estimating the normalized probability $y/d$.

| Protocol | $m=3$ | $m=8$ | Large $m$ |
|---|---:|---:|---:|
| Fresh pair | $9/4$ | $349/24$ | $\sim m^2/4$ |
| Pair selected after the archive | $5/4$ | $25/2$ | $\sim m^2/4$ |
| Entire surviving list | $5/4$ | $55/24$ | $\sim m/4$ |

The last improvement uses interference across the available $m-1$ routes. None of the three operations supplies the missing full output state.

**Allowing bias does not remove the order of the cost.** Still at $s=0$, choose $\theta=\pm\epsilon/(mC)$ in the subfamily, $0<\epsilon<1/2$. The normalized scores are $1/2\pm\epsilon$. Both choices are valid because the largest absolute eigenvalue of $B_0$ is its common row sum $mC$. The sum of square roots of paired probabilities for one observation under the two hypotheses is
$$
\mathbb E\sqrt{1-4\theta^2 W^2}\ \ge\ 1-\frac{4\epsilon^2}{m^2 C}.
$$
For $N$ independent observations these overlaps multiply. If the overlap is $u$, total variation is at most $\sqrt{1-u^2}$ by applying Cauchy–Schwarz to the differences and sums of square roots. A decision making both errors at most $\alpha<1/2$ therefore needs
$$
N\ge \frac{\log(1/[4\alpha(1-\alpha)])}
{-2\log(1-4\epsilon^2/(m^2 C))}.
$$
At fixed error risk and small gap this is of order $m^2 C/\epsilon^2$. The variance bound and Chebyshev's inequality achieve that order by thresholding the sample mean. The lower bound uses the same sufficient classical experiment as above.

## 4. A three-route audit that permits common drift

The three-label example from R551 proposes the rejection matrix

```math
J=\tfrac15\begin{pmatrix}1&2&2\\2&4&3\\2&3&4\end{pmatrix}
```

on labels $0,1,2$. Take $D$ with unit diagonal and off-diagonal $4/5$ and $K=D-J$. Every pair of these tables is possible. The count vector $(-4,1,1)$ has rejection score $-2/5$, which a common positive table cannot have.

**Null.** At each launch, conditional on all earlier records, one common set of data vectors, the tags (1) and one report effect govern all pairs. These objects may change between launches subject to the stated tag structure. Rejection vectors $v_i=(I-P)^{1/2}z_i$ then exist together. Conditional mixtures also obey the following linear bound.

**Alternative.** The three pair experiments have exactly the restrictions of the displayed $J$ and $D$, with the same archive frequencies as the null. This alternative is physically realizable if the data may depend on the archive entry. For each entry $a$ choose vectors $z_{i\mid a}$ for $i\ne a$ from Gram factors of that pair's $K,J$. Use orthogonal summands for the three realizations and a single projection onto all accepting summands. Prepare
$$
\frac1{\sqrt6}\sum_{a}\sum_{i\ne a}|i\rangle|a,a\rangle_{AR}|z_{i\mid a}\rangle.
$$
The computational route and archive frequencies have not changed. The required product of one tag and one fixed data vector per route can fail. The audit can therefore distinguish a specific preparation assumption using a fully lawful rival.

**A hit.** First read $A$ to obtain the surviving pair. Require rejection by the data report and a click in one predeclared label direction on that pair. The table gives conditional hit probabilities, including all launches of that pair.

| Pair | Unit direction | Conditional hit probability | Alternative |
|---|---|---:|---:|
| $12$ | $(1,-1)/\sqrt2$ | $`h_{12}=\|v_1-v_2\|^2/4`$ | $1/10$ |
| $01$ | $(-2,1)/\sqrt5$ | $`h_{01}=\|v_1-2v_0\|^2/10`$ | $0$ |
| $02$ | $(-2,1)/\sqrt5$ | $`h_{02}=\|v_2-2v_0\|^2/10`$ | $0$ |

Each pair occurs with probability $1/3$. Write $h_0=(h_{01}+h_{02})/2$. By the parallelogram identity,

```math
10h_0-h_{12}=\tfrac14\|v_1+v_2-4v_0\|^2\ge0.
\tag{3}
```

The audit therefore tests exactly the problematic count direction, without estimating every entry.

**Predeclared decision.** Allow at most 800 launches. Stop at the first hit on $01$ or $02$, or at the seventeenth hit on $12$, whichever comes first. Reject the common-preparation hypothesis only if the seventeen hits on $12$ arrive first and within the budget.

Under the null, start a score at one. Multiply it by $6/5$ on a $12$ hit, by zero on either other hit, and by one otherwise. Its expected multiplier given the past is
$$
1+(h_{12}-10h_0)/15\le1.
$$
Freeze it at stopping. Iterating conditional expectations and using the score on rejection gives false rejection at most $(5/6)^{17}<0.04508$. No independence or stationarity across launches is needed for this bound. Under independent launches of the fixed alternative the power is the probability of at least 17 successes in 800 trials at rate $1/30$, greater than $0.98287$.

**An error budget.** For example assume every conditional hit probability is within $\delta=10^{-4}$ of its stated model value, still with uniform pair frequencies. The conditional null multiplier is at most $1+11\delta/15$. The same argument bounds false rejection by $(5/6)^{17}(1+11\delta/15)^{800}<0.04780$. Under the alternative the conditional probability of a favourable hit is at least $u=(1/10-\delta)/3$, and of an adverse hit at most $v=2\delta/3$. By assigning favourable outcomes to the bottom and adverse ones to the top of fresh uniform numbers, a conservative power lower bound is
$$
\sum_{j=17}^{800}\binom{800}{j}u^j(1-u-v)^{800-j}>0.93163 .
$$
This sufficient event excludes adverse hits even after the favourable threshold. The allowance is an assumption requiring separate justification. It is not an estimated apparatus error.

**If only fresh pairs are available**, randomly choose $12$ with probability $1/4$, and $01,02$ with probabilities $3/8$ each. Require $H=1$ in addition to the click and rejection, so every hit probability above is halved. Charge failures of this archive condition as no hit, keeping the entire attempt in the budget. Equation (3) still holds for the resulting rates. With multiplier $13/10$ on a favourable hit and zero on an adverse hit, the null conditional expectation is at most one. Use the first 12 favourable hits before any adverse one within 1,600 launches. Ideal false rejection is at most $(10/13)^{12}<0.04293$ and power at the specified alternative exceeds $0.97920$ at favourable rate $1/80$. Random pair selection must be independent of whatever state fixed the potential pair tables for that launch.

## 5. What stability would mean

The null requires one set of potential comparisons across pairs in a given launch. A source can drift between launches and still satisfy it. If pairs are scheduled in separate batches, drift can imitate the alternative. Interleave pairs with a private random choice whenever the apparatus uses fresh pairs. On the full launch the uniform archive frequencies follow from (1). An archive value dependent on the setting beyond (1) could invalidate the null even if marginal counts look uniform.

For a fixed number of launches, (2) still estimates the average of the conditional $y$ values under common drift. More precisely each reading minus its conditional target has conditional mean zero. The known-$`s`$ estimator additionally requires the stipulated mean overlap at each launch. The independent-launch variance and optimality results in section 3 concern a fixed table. Estimating time averages does not identify a single stationary preparation.

Count every attempt. For the decision one conservative treatment of a missing readout is an adverse hit, including a missing pair label. This can only hurt rejection. Power calculations require that losses are already covered by the alternative bounds. Uncontrolled filtering, phase drift between branches, access to the pair label by the response, and selection of the count direction after inspecting the data all require additional controls. A rejection challenges the joint assumptions. Passing this one direction does not certify stability in all others.

The interference idea is related to [Ekert et al. on direct estimation of state functionals](https://arxiv.org/abs/quant-ph/0203016). The sequential argument uses a nonnegative test supermartingale, as in [Ramdas et al. on anytime-valid inference](https://arxiv.org/abs/2210.01948). The finite budgets and matrices above are proposed examples. No measurements or priority claims are reported.
