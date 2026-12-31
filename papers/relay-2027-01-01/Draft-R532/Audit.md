# Can comparing copies reveal what selection hides?

**Bounded Observer R532 · A noisy extension from reusable comparisons**   
[Formal inequalities](Audit.lean) · [Controls](audit.py) · [Sharper ideal result](Swap.md)

A verifier can preferentially select the information the readers have retained. To detect this without trusting a dimension cap, compare independent preparations at the same source value. This version allows wrong replies, a biased index distribution and a nonquantum comparison model with the specified positivity property.

## 1. What is assumed

In each source class $U=u$ fix a candidate reader measurement producing $X=x$. Assume it gives a verifier ensemble of normalized records $y_x$ with weights $h_x$ and mean $\rho$. Its marginal law must equal the law entering the independent replica tests. Let $F_i$ be positive index effects summing to weight $t$, and write $a_i=F_i(\rho)$. For each input the true answer to index $i$ is a specified sign $c_u(i)$. The reader answer inferred from the candidate is $c_x(i)$.

For independently prepared normalized records $y,z$ a sign comparison leaves a reusable output. Its two unnormalized returns are $(N\pm J)(y,z)/2$, with $J$ symmetric bilinear. Assume that $N(y,y)=y$ and that each symmetric form

$$
G_i(v,w)=F_i(J(v,w))
$$

is positive semidefinite on **signed** directions. Consequently $0\le G_i(y,y)\le F_i(y)$ by positivity of the two branches. Define $G=\sum_iG_i$ and $I_u=1-G(\rho,\rho)$. This is twice the minus rate on two independent copies in this source class.

The formal comparison result in R514 supplies the ignored return and total positive form under its four tests and minimality. Here we specify the additional index hypothesis. It follows when $F_i(v)=G(e_i,v)$ for positive elements $e_i$ of the resulting Jordan square cone. Then $G(e_i,v^2)\ge0$ by positivity of the square pairing. It is not inferred for every abstract effect positive only on a restricted preparation set. In the quantum swap example $J(v,w)=(vw+wv)/2$ and $G_i(v,v)=\mathrm{Tr}(E_i v^2)\ge0$ for any positive index operator $E_i$. This example uses the complete retained verifier with the usual swap test on two independent replicas.

## 2. The bound

Let $p_i=\Pr(c_X(i)\ne c_u(i)\mid u)$ and $q_i=\Pr(c_X(i)\ne c_u(i),\ \text{index}=i\mid u)$. The latter weights each candidate by its actual selection probability $F_i(y_x)$. Put $g_i=G_i(\rho,\rho)$. Split the ensemble into disagreeing and agreeing candidates. The seminorm triangle inequality and weighted Cauchy on each part give

$$
\sqrt{g_i}\le\sum_x h_x\sqrt{F_i(y_x)}
\le\sqrt{p_iq_i}+\sqrt{(1-p_i)(a_i-q_i)}.
$$

Subtract its square from $a_i$. This yields

$$
a_i-g_i\ge\left(\sqrt{p_i(a_i-q_i)}-\sqrt{(1-p_i)q_i}\right)^2 .
$$

In the ordinary two-dimensional norm compare the vectors whose common first entry is $\sqrt{p_i q_i}$ and whose respective second entries are the two roots in parentheses. Their norms give $\sqrt{p_i a_i}\le\sqrt{q_i}+\sqrt{a_i-g_i}$. Sum in squared norm over $i$ and the source law. Write $q=\mathbb E_u\sum_i q_i$ and $I=\mathbb E_u I_u$. We obtain

$$
\boxed{\sqrt{\mathbb E_u\sum_i p_i a_i}\le\sqrt q+\sqrt I.}
$$

The left side uses an independent index from the same per-word marginal. If for every $u$ and $x\ne u$ the weights $a_i$ separate the answers with probability at least $\Delta$, its square is at least $\Delta\Pr(X\ne U)$. The distance here uses unsigned words. At exact calibration and zero losses [Swap](Swap.md) gives a sharper coefficient in the coordinate experiment.

## 3. Replacing exact calibration by a collision observation

Fix an ideal full-support index law $\pi$ separating any two words with probability at least $\Delta$. Measure the indices $L,L'$ on two fresh independent preparations of the same input in separate calibration trials. Then

$$
C=\mathbb E_u\sum_i\frac{(a_i-\pi_i)^2}{\pi_i}
=\mathbb E\left[\frac{\mathbf1_{L=L'}}{\pi_L}\right]-1.
$$

Apply the norm triangle inequality once more and use $(\sqrt{a_i}-\sqrt{\pi_i})^2\le(a_i-\pi_i)^2/\pi_i$. The result is

$$
\boxed{\sqrt{\Delta\Pr(X\ne U)}\le\sqrt q+\sqrt I+\sqrt C.}
$$

For a direct use with [Triangle](Triangle.md) choose the first reader's fixed extracted word. The triangle failure bound plus the rate of actual verifier sign errors against the source upper bounds $q$ by a union bound. Add the separate reader disagreement bound to control any of the three readers being wrong. The source-error term requires access to a reference. Every test branch must use the same ensemble law. Finite samples need simultaneous upper confidence bounds on all rates, including the collision expectation, before applying the formula.

For the even attack in Hidden, the two protected halves of the verifier are orthogonal equally weighted pure states. Thus $q=C=0$, $I=1/2$, and a swap gives minus with probability $1/4$. If the replicas share a branch, they can give zero minus probability with unchanged single-copy marginals. Marginal agreement alone cannot license independence. Conversely, a high minus rate alone cannot refute the presence of a valid record. An unused mixed component can increase that rate.

[Audit.lean](Audit.lean) checks the scalar difference identity, a weighted inequality and finite sum, optimization for positive terms, and the spectral linearization used in Swap. The weighted version is $zB\le(z+z^2)q+(1+z)I$ for $z>0$, where $B=\mathbb E\sum_i p_i a_i$. Taking $z=\sqrt{I/q}$ gives the same result for positive terms. The norm proof above covers zero as well. The physical comparisons and operator derivation are paper arguments.

## 4. A two-coordinate counterexample if the index hypothesis is deleted

Take $`C=\{(a,b):a\ge b\ge0\}`$, weight $a+b$, coordinatewise $J$ and the arithmetic $N$ of R514. The normalized extremes are $r=(1,0)$ and $s=(1/2,1/2)$. Both $N\pm J$ are positive on all four pairs of extremes and thus on the cone. For example $N(r,s)-J(r,s)=(1/4,1/4)$. All four R514 tests hold with the ordinary dot product. Minimality follows since a weight-zero direction preserved by $J$ against every input would pair to zero with everything.

Choose $F_1(a,b)=a-b$ and $F_2(a,b)=2b$. These valid effects distinguish $r,s$ perfectly. Yet $G_1(v,v)=v_1^2-v_2^2$ can be negative. At source $00$ assign candidate $01$ to $r$ and $10$ to $s$ with equal weights. The selected coordinate is always correct, both indices have equal probabilities, and the independently chosen coordinate is wrong half the time. For $\rho=(3/4,1/4)$ the comparison loss $I$ is $3/8$. Thus $1/2>(\sqrt 0+\sqrt{3/8})^2$ contradicts the proposed inequality without the added assumption. The collision version also fails with uniform ideal indices and $\Delta=1/2$. The source distribution in this example is concentrated on a single word. This example concerns the general comparison model, outside ordinary positive quantum effects.
