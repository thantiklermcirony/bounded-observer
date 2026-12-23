# Predicting a driven response without knowing the clock speed

**R46 · Local calculation · 23 December 2026**  
[Clock variation](Variation.md) · [Exact arithmetic](exact.py) · [Physical matrix checks](physical.py) · [Outputs](results.txt)

Start two visible signs at $++$. With **no added field**, wait a nominal half unit and let $A$ and $B$ be the probabilities of $-+$ and $+-$ respectively. In a single retained hidden sector with one unknown common time scale, the chance of $--$ in a later experiment with the R43 field and a different nominal wait is

$$
\boxed{4AB(A+B).}
$$

The scale may be arbitrarily large or small. It need never be estimated. Even when the two signs reveal nothing about the hidden angle because neither ever flips, they predict a zero response. The cancellation assumes a common multiplier of both entire generators. Relative timing, field ratios, sign preparation and readout remain supplied.

| Available records | What they determine |
|---|---|
| Two sign probabilities at one half-unit wait | Exact driven response in one sector, with sharp stability bounds |
| One sign at half and one unit | Same response from two probabilities |
| Three half-unit reads with retained memory | Unbiased real-valued score for arbitrary mixtures, even when scale and sector vary together between blocks |
| At most two reads, with a choice of second wait | Another unbiased score using two wait settings |
| Independent redraws of the clock speed | Three waits determine the mean driven response in one sector. [The error law changes](Variation.md). |

## 1. Why the clock disappears

Use the finite Hermitian involutions $S,T$ and the interaction of [R45](../Earlier/Inside-Process-README.md). Write $P=(S+T)/4$, $Q=(S-T)/4$, $H_0=Z_1P+Z_2Q$. Each run starts with fresh visible qubits in the positive $X$ signs. An external reference may purify the hidden state. The physical evolution at nominal time $t$ is $\exp(2\pi i s t H)$ for an unknown $s>0$. Use

```math
H_{\rm learn}=H_0,\quad t_{\rm learn}=\tfrac12,\qquad
H_{\rm test}=H_0+g(X_1-X_2),\quad g=\frac1{2\sqrt3},\quad
t_*=\frac{\sqrt3}{2}.
```

This changes the learning field of R45 from $X_1/4$ to zero. It is a prediction of the specified double reversal. The broader R45 reconstruction of arbitrary interventions uses more information.

Because $PQ=-QP$ and $P^2+Q^2=I/4$, the operator $Q^2$ commutes with both. In its sector $q\in[0,1/4]$ let $z=4q$, $x=1-2z$ and $M=1-x^2=4z(1-z)$. On this sector $P^2=(1-z)I/4$ and $Q^2=zI/4$. The identity $H_0^2=I/4$ gives the field-free hidden amplitude operators from $++$ at nominal time $t$,

$$
K_{++}=\cos(\pi st)I,\quad
K_{-+}=2i\sin(\pi st)P,\quad
K_{+-}=2i\sin(\pi st)Q,\quad
K_{--}=0.
$$

Thus, putting $r=\sin^2(\pi s/2)$,

$$
A=(1-z)r,\qquad B=zr,\qquad 1-A-B=1-r.
$$

Whenever $r>0$, $x=(A-B)/(A+B)$. At $r=0$ the sector remains undetermined. The target is well defined throughout.

**Driven check.** The [R43 calculation](../Earlier/Inside-ConstantProbe-README.md) gives the driven double reversal $F=M r^3$. A direct derivation fixes the convention. In an interior sector set $v=\sqrt{1-z}/2$ and $w=\sqrt z/2$. For a normalized hidden vector $\psi$, use the four visible sign pairs $++,-+,+-,--$ accompanied by hidden vectors $\psi,P\psi/v,Q\psi/w,QP\psi/(wv)$. In this ordered orthonormal basis the driven matrix is

```math
D=\begin{pmatrix}0&v&w&0\\v&-2g&0&w\\w&0&2g&-v\\0&w&-v&0\end{pmatrix}.
```

Its characteristic polynomial is $(\lambda^2-g^2)(\lambda^2-9g^2)$ using $v^2+w^2=3g^2=1/4$. The entry from first to last vanishes in $I,D,D^2$ and equals $-4gvw$ in $D^3$. Interpolating the sine at the four energies gives a cubic coefficient $(\sin(3b)-3\sin b)/(24g^3)$ at $`b=2\pi st_*g=\pi s/2`$. The cosine uses only $I,D^2$. The resulting amplitude is $8ivw\sin^3 b$, with probability $M r^3$. The endpoints have a missing hop and zero probability. Substituting the two field-free rates proves the boxed identity for every $s$.

## 2. What must be retained

The three nonzero field-free outcomes have effects proportional to identity in each $q$ sector. They do not move the hidden state between sectors. Thus, conditional on one fixed $q,s$, successive reads with fresh visible pairs and the same hidden system are independent categorical draws with probabilities $A,B,1-A-B$. This remains true if the within-sector hidden state changes after each outcome. Different sectors contribute as a classical mixture because the operations commute with their projectors. In particular a prior over sectors changes to a posterior after a sequence of signs.

**One sector or shared history.** If $\bar A,\bar B$ are averaged across sectors at the same static scale, then

$$
4\bar A\bar B(\bar A+\bar B)-\mathbb E F
=4r^3\mathrm{Var}(z).
$$

The averaged single-read rates alone can overpredict by a full probability unit. At $s=1$, equal weights on $z=0,1$ give the same rates as $z=1/2$ and targets zero and one respectively. This is the relevant obstruction in the R42 fresh experiment. The model's source information must be retained somewhere.

**Three reads at a single wait.** Call an outcome active when just one sign reverses. Score $4/3$ if all three reads are active and both types occur, and zero otherwise. Conditional on any $q,s$, the event probability is $3A^2B+3AB^2$. Its expected score equals $F$. Averaging the identity works for any joint distribution of sector and scale shared throughout a block. To measure the prior average using many blocks one needs independent representative draws of the block conditions or a separately justified sampling rule. Repeating on a single retained sector instead estimates its conditional target.

This is a real-valued estimate of a probability. A score of $4/3$ is possible. It does not implement a binary event of that probability.

### Minimality even with unrestricted real scores

At the half-unit wait, the triangle $A,B\ge0$, $A+B\le1$ is fully attainable. The expected value of any score using at most $n$ such reads is a polynomial of total degree at most $n$ in $A,B$, by expanding the word probabilities. Early stopping can be padded with ignored reads. Extra randomness with finite conditional means changes only the coefficients. Thus $n\ge3$. The displayed score attains the bound.

**All single nominal waits.** For a fixed $t>0$, exact prediction from the two field-free sign probabilities for every $s>0$ is possible precisely when $t=1/(2m)$ for a positive integer $m$. The minimum number of same-wait reads for an unbiased real score is then exactly $3m$.

Indeed at $z=1/2$ the learning distribution repeats under $s\mapsto s+1/t$. The target $\sin^6(\pi s/2)$ must repeat too, forcing $1/t$ to be an even integer by its zero set. Conversely put $u=A_t+B_t=\sin^2(\pi st)$ and $D_m(u)=[1-T_m(1-2u)]/2$, with $T_m$ the Chebyshev polynomial. At an allowed wait $r=D_m(u)$. Since $D_m(0)=0$, the target is the polynomial

$$
4A_tB_t u\left(\frac{D_m(u)}{u}\right)^3,
$$

where the quotient is polynomial division. Its degree is exactly $3m$ and it vanishes at $u=0$. Each monomial $A_t^i B_t^j$ is the probability of a fixed word of $i$ first-type and $j$ second-type outcomes, with extra reads ignored. This provides a real score of the required length. The polynomial lower bound proves minimality. The half-unit wait is the unique one-setting choice attaining three reads under these assumptions.

### More readings and statistical error

For $n\ge3$ let $a,b$ be the two active counts. Average the three-read score over the unordered triples to obtain

$$
U_n=\frac{4ab(a+b-2)}{n(n-1)(n-2)} .
$$

This is the unique symmetric unbiased score at the half-unit wait. Indeed after expressing the expectation as a homogeneous polynomial of degree $n$ in the three category probabilities, equality throughout their simplex implies equality throughout the positive cone by scaling. All word-count coefficients then agree. Averaging an arbitrary unbiased score conditional on the counts cannot increase its variance, since arrangements with fixed counts are equiprobable. Thus $U_n$ has minimum variance among unbiased scores in this experiment.

For independent draws conditional on $q,s$,

$$
\Pr(|U_n-F|\ge h)\le2\exp[-9\lfloor n/3\rfloor h^2/8].
$$

Use a uniform random permutation, average the scores over $\lfloor n/3\rfloor$ disjoint triples and ignore leftover reads. Conditional on the data the permutation average is $U_n$. Jensen's inequality bounds its exponential moments by those of the independent block average, and Hoeffding's argument for range $4/3$ gives the result. This bound concerns finite sampling in the model. It does not account for drift between reads.

## 3. Sharp systematic-error bounds

Write $d$ for total variation between two three-category distributions. Here $d=\max(|\Delta A|,|\Delta B|,|\Delta(A+B)|)$. The exact modulus of the predictor over pairs within distance $\delta$ is

$$
\omega(\delta)=4h(1-h),\qquad h=\min(\delta,1/2).
$$

To prove it, order the higher-response point as $a\le b$. Its smallest possible neighbor response within distance $\delta$ comes from taking up to $\delta$ out of $a$ into the inactive category. Both partial derivatives of the predictor are nonnegative, so increasing either coordinate cannot help the minimization. At fixed total decrease the product is minimized by reducing the smaller coordinate first. For $\delta\le a$, the difference is $4\delta b(2a+b-\delta)\le4\delta(1-a)(1+a-\delta)\le4\delta(1-\delta)$. If $a<\delta\le1/2$, the original value is at most $4a(1-a)\le4\delta(1-\delta)$. The pair $(h,1-h),(0,1-h)$ attains the bound. In particular the sharp Lipschitz constant is four.

If only the two active probability errors are each bounded by $\eta$, without a separate inactive bound, the sharp modulus is $1-(1-2h)^3$ with $h=\min(\eta,1/2)$. For $a,b\ge h$, the smallest response subtracts $h$ from each. With $u=a+b$ the difference is $u^3-(u-2h)^3-2h(a-b)^2$. It is maximized at $a=b=1/2$. If the smaller coordinate is below $h$, use $4h(1-h)\le 1-(1-2h)^3$. A balanced pair and its simultaneous reduction attain equality. Both claims assume feasible probability vectors.

For empirical frequencies from $n$ independent reads of a fixed sector, all three category errors are at most $\delta$ except with probability at most $6e^{-2n\delta^2}$. Applying the cubic to the empirical frequencies gives an estimate in $[0,1]$ with error at most $\omega(\delta)$ on that event. This estimate can be biased. The unrestricted score above addresses unbiasedness.

## 4. Two useful reductions

### One visible bit at two waits

Let $A$ be the first-bit flip probability at $1/2$ and $C$ that at $1$. For a fixed sector and scale, $C=4A(1-r)$. If $A>0$, set $r=1-C/(4A)$. The target is

$$
4Ar(r-A)=4A-4A^2-2C+AC+\frac{C^2}{4A}.
$$

At $A=0$ it is zero. The feasible set $0\le A\le1$, $0\le C\le4A(1-A)$ is convex. The derivatives with respect to $A,C$ at $A>0$ are $4[2r-r^2-A(1+r)]$ and $A-2r$. Since $A\le r\le1$, their absolute values are at most four and two. Thus the predictor is uniformly 6-Lipschitz for maximum coordinate error, extending continuously to the origin. The constant is sharp by taking interior points $A=u,r=1-u$ as $u$ decreases to zero and perturbing in direction $(1,-1)$. Estimating $r$ separately can be unstable even where the prediction remains stable.

### Two retained reads if the second wait may change

With both signs available, let $O(t,u)$ denote the probability of opposite active types on two retained reads of durations $t,u$. Conditional on a fixed sector and common scale, $O(t,u)=2z(1-z)\sin^2(\pi st)\sin^2(\pi su)$. Hence

$$
F=2O(1/2,1/2)-\tfrac12 O(1/2,1).
$$

The identity survives mixing over shared block conditions. An adaptive version starts with a half wait. If the first outcome is $-+$, wait another half with fresh data and score four on $+-$. If the first outcome is $+-$, wait one unit with fresh data and score minus one on $-+$. All other scores are zero. The conditional expectation is the displayed expression.

One field-free read at any chosen time gives only affine dependence on $z$ at fixed $s$ and cannot suffice. Two reads at one deterministic preselected pair of waits also fail as an unbiased score for every scale. Only two-active words can supply the quadratic coefficient in $z$, and it would be a constant times $\sin^2(\pi st)\sin^2(\pi su)$, of order four at $s=0$ for nonzero fixed waits. The required nonzero coefficient has order six. The adaptive choice or a mixture of two different schedules permits the needed cancellation.

## Relation to earlier work and checks

[R42](../Earlier/Inside-SharedLaw-README.md) established a fresh-channel ambiguity and a retained intervention. R43 gives the driven $M r^3$ law and preservation of its hidden bias. [R44](../Earlier/Inside-Flags-README.md) studies different late-reading devices. [R45](../Earlier/Inside-Process-Prediction.md) predicts a calibrated response from one-bit data under a nonzero learning field, including arbitrary hidden mixtures on fresh preparations. The present calculation uses matched nominal durations and zero learning field to eliminate a common unknown multiplier. The price for mixtures is access to repeated outcomes on the same hidden sector. This distinction is necessary for consistency with R42.

Run these commands here under Python 3.12 with assertions enabled. The first uses the standard library. The second requires NumPy. Neither reads another package's implementation.

~~~text
python -B exact.py
python -B physical.py
~~~

The proofs are mathematical calculations in a fixed quantum model. The programs check examples and identities. No Lean proof, experimental validation or claim of priority is implied.
