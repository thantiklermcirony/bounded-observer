# The closest three-state copy of a five-tick histogram

**Research edition · follow-on to R574 · A sharp distance at perfect coherence**  
[Exact certificate](three_gap.py) · [Recorded output](three_gap.txt)

Count misses until the first click, censoring at five ticks. Bins $0,1,2,3,4$ mean a first click on ticks one through five. Bin $5$ means five misses. The perfectly coherent R574 monitor, started just after a click, gives the probability vector

$$
 p=(256,64,400,196,9,99)/1024 .
$$

To reproduce these probabilities, start the unnormalized missed sector at $(u,v,w)=(1/2,1/4,-1/2)$. Read $u+v$ as the probability of surviving one tick without a click. Replace the triple by $(v/2,u/2+v/4-w/2,(v-w)/2)$ and repeat for each subsequent tick. The resulting five tails are $(3/4,11/16,19/64,27/256,99/1024)$. Differences from the preceding tail, starting at one, give the five click probabilities. The last tail gives bin five. A click resets the ideal experiment.

Allow any classical hidden Markov model with at most three hidden states, fixed nonnegative miss and click matrices $A,B$, $(A+B)\mathbf1=\mathbf1$, and an arbitrary initial probability row $\alpha$. The output labels the transition. Irreversible transitions are allowed. Distances are total variation, half the sum of absolute probability differences.

**Theorem.** The minimum distance from $p$ to the six-bin law of any such model is

$$
 \boxed{\delta=0.035338123357789\ldots},\qquad
 6144\delta^3-6800\delta^2+2072\delta-65=0,\qquad 0.035<\delta<0.036 .
$$

The unique closest histogram moves $\delta$ probability from a first click at tick four to a first click at tick five. For the full distribution of the 32 five-tick words the minimum distance lies **strictly above** $\delta$ and at most $5\delta/4$. The lower bound below includes a finite exact-arithmetic certificate. The result concerns one fixed ideal law. A four-state irreversible model copies all five ticks exactly.

## 1. A directly observable inequality

For any six bins $q$ let $s_j=\sum_{k=j}^5 q_k$, $v_j=(s_j,s_{j+1},s_{j+2})^\top$ for $0\le j\le3$. Write

$$
 [abc]=\det(v_a,v_b,v_c),\qquad D=[012],\quad E=[013],\quad F=[023].
$$

For a three-state model $s_j=\alpha A^j\mathbf1$. Pad smaller models with unreachable states. Write the characteristic polynomial of $A$ as $X^3-tX^2+bX+c$. Cayley–Hamilton gives $v_3=tv_2-bv_1-cv_0$. Hence $E=tD$ and $F=bD$, including at $D=0$. The coefficient conventions give $t=\mathrm{tr}(A)$ and $2b=t^2-\mathrm{tr}(A^2)$. Nonnegativity implies $\mathrm{tr}(A^2)\ge\sum_i A_{ii}^2\ge t^2/3$. Consequently every candidate obeys

$$
 E^2-3DF=D^2(t^2-3b)\ \ge\ 0.
$$

At the ideal point $(D,E,F)=(-3/32,-5/128,-5/256)$, the expression is $-65/16384$. Equivalently the matrix

```math
 M(q)=\begin{pmatrix}-3D&E\\ E&-F\end{pmatrix}
```

is positive definite there. No three-state histogram can have this property. The sign is an exact population test. Substituting frequencies without controlling the sampling error does not give a calibrated decision.

## 2. The exact exclusion radius

Let $e_i$ be the bin unit vectors and $q(x)=p+x(e_4-e_3)$. Only $s_4$ changes, by $x$. Substitution gives

$$
 D=-3/32+x/8,\quad E=-5/128+7x/32,\quad F=-5/256+31x/64-x^2.
$$

The polynomial in the theorem equals $16384(E^2-3DF)$. It changes sign from negative to positive on $(0.035,0.036)$ and has strictly positive derivative throughout that interval. At $x=\delta$, $D<0$ and $\det M=0$, so $M(q(\delta))$ is positive semidefinite.

**Why no other perturbation reaches the boundary sooner.** Work on all real six-vectors, allowing signed coordinates for this calculation. Keep $s_0=\sum_i q_i$ when the input is unnormalized. Each minor $L=[abc]$ has a symmetric trilinear form

$$
 \mathcal L(q_1,q_2,q_3)=\frac16\sum_{\sigma\in S_3}
 \det\big(v_a(q_{\sigma(1)}),v_b(q_{\sigma(2)}),v_c(q_{\sigma(3)})\big).
$$

Using these forms in $M$ gives $\mathcal M$ with $\mathcal M(q,q,q)=M(q)$. If $q$ is a convex combination of vectors, $M(q)$ is the convex combination over **all ordered triples** with product weights. A mixture of positive semidefinite matrices with some positive weight on a positive definite matrix is positive definite.

For $r>0$ consider the 31 vectors consisting of $p$ and all $p+r(e_i-e_j)$ with $i\ne j$. Every probability vector at TV distance at most $r$ belongs to their convex hull. Indeed if $q-p$ has positive and negative parts of common mass $a>0$, divide both parts by $a$ to obtain probability vectors $u,v$. Use coefficients $(a/r)u_i v_j$ on the moves and $1-a/r$ on the center. For $a=0$ use the center alone. Some vertices can have negative coordinates. Including them only enlarges the hull.

**Integer certificate.** At the rational radius $r=9/250=0.036$, call $p+r(e_4-e_3)$ the distinguished vector. Among the $\binom{33}{3}=5456$ unordered triples with repetitions, exclude just three copies of that vector. All other 5455 triples have

$$
 -\mathcal D>3/50,\qquad 3\mathcal D\mathcal F-\mathcal E^2>1/4000 .
$$

The [script](three_gap.py) checks both inequalities using integers. Scale the center by 128000 and use moves of 4608 in those units. For each minor sum the six column determinants to get an integer with common denominator $6\cdot128000^3$. The smallest values are $32578797/500000000$ and $67343682563/256000000000000$ respectively. A second evaluation cross-checks every triple by cubic finite differences,

$$
 6\mathcal L(u,v,w)=L(u+v+w)-L(u+v)-L(u+w)-L(v+w)+L(u)+L(v)+L(w).
$$

Now reduce every move to radius $\delta$. Each new vertex is a convex combination of the center and its old vertex. A triple containing the center or any nondistinguished vertex expands entirely into the certified positive definite cases. The one remaining triple is the boundary matrix $M(q(\delta))$ already evaluated. Thus every $q$ within distance $\delta$ has $M(q)$ positive definite unless $q=q(\delta)$. By §1, only that boundary vector could be achieved. This argument uses a convex cone of matrices. No convexity of the hidden Markov model class is assumed.

## 3. A three-state machine on the boundary

Take the tails of $q(\delta)$ and put

$$
 \lambda=\frac E{3D}=\frac{5-28\delta}{12(3-4\delta)},\qquad
 u=s_1-\lambda,\quad v=s_2-2\lambda s_1+\lambda^2,\quad
 w=s_3-3\lambda s_2+3\lambda^2 s_1-\lambda^3.
$$

Use initial state one and miss matrix

```math
 A=\begin{pmatrix}
 \lambda&u&0\\
 0&\lambda&v/u\\
 w/v&0&\lambda
 \end{pmatrix}.
```

Set $B=(\mathbf1-A\mathbf1)\alpha$ with $\alpha=(1,0,0)$. The interval for $\delta$ implies $0.11<\lambda<0.12$. Substitution gives $`0.63<u<0.64`$, $`0.51<v<0.54`$ and $`0.05<w<0.11`$. Thus all entries are nonnegative and each row of $A$ has sum below one.

The first two miss probabilities as tails are $\lambda+u=s_1$ and $\lambda^2+2\lambda u+v=s_2$. Since $(A-\lambda I)^3=wI$, the third is also correct. The target's $D$ is nonzero, so its three recurrence equations uniquely determine $t=E/D=3\lambda$ and $b=F/D=3\lambda^2$ by the boundary identity. The first equation fixes $c=-\lambda^3-w$. These are precisely the coefficients of $(X-\lambda)^3-w$. The fourth and fifth tails therefore agree too. The boundary vector is attained, proving the minimum and uniqueness of the histogram. State labels and transition matrices need not be unique.

## 4. Keeping the rest of each word

Denote the minimum TV distance on all 32 words by $d_{\rm word}$. Grouping words into six bins cannot increase TV. Suppose equality $d_{\rm word}=\delta$ were possible. The fitted bins would have to be $q(\delta)$. Within each unchanged bin every individual word probability must then match, by equality in the triangle inequality. In particular all words beginning with a click must match exactly.

Let $\beta=\alpha B/(1-s_1)$ be the classical distribution just after such a click. The ideal click resets to the port. Therefore $\beta A^j\mathbf1$ must equal the ideal survival for $0\le j\le4$. For $j=0,1,2$ those values also equal $\alpha A^j\mathbf1$. The columns $\mathbf1,A\mathbf1,A^2\mathbf1$ are independent because their matrix is the right factor of the nonsingular Hankel matrix with determinant $D$. Thus $\beta=\alpha$. This contradicts the change in the fourth survival. The space of stochastic models with three states, including padded smaller models, is compact and the word law is continuous. Its minimum is attained, proving $d_{\rm word}>\delta$.

In the reset machine of §3, the single words with a first click on tick five or with five misses contribute the corresponding bin differences. A first click on tick four leaves one tick whose conditional law agrees. A first click on ticks two or three leaves at most three ticks and again the conditional laws agree. An immediate click leaves four ticks, whose TV distance is $\delta$ since only the all-miss and last-click words change. The immediate click has probability $1/4$. Thus

```math
 \delta<d_{\rm word}\le5\delta/4=0.044172654197236\ldots .
```

The exact optimum on all 32 words remains open here.

## 5. A prespecified finite-sample test

For **14,400 independent repetitions** of the five-tick experiment from the same initial law, reject the class of at most three hidden states if empirical TV from $p$ is at most $7/400=0.0175$. Under the ideal law the probability of failing to reject is below 1 percent. Under any one fixed law in the comparison class the probability of rejection is below 1 percent. Indeed $\delta>2(7/400)$. Either error requires empirical TV from the true histogram to reach at least $7/400$. TV is the largest one-sided discrepancy among the 62 nonempty proper subsets of the six bins. Applying the one-sided Hoeffding bound to each and summing gives

$$
 62\exp\big(-2\cdot14400(7/400)^2\big)<0.01.
$$

For each subset its indicator has centered log moment generating function zero at zero with zero derivative there. The second derivative is a Bernoulli variance under exponential weighting, at most $1/4$. Integrating twice bounds the function by $t^2/8$. Independence and the exponential Markov inequality at $t=4(7/400)$ give the single-subset bound used above.

The guarantees concern the specified ideal alternative and a fixed state budget. They assume independent shots, a common time-homogeneous law and the stipulated observation protocol. They give no uniform guarantee under drift, arbitrary mixtures of machines, optional stopping, or uncalibrated readout errors. No hardware measurement was used.

Run **python -B three_gap.py** with assertions enabled. The certificate uses the standard library. Its separate check of the all-coherence threshold formulas evaluates the polynomial identities after clearing denominators at 15 distinct rational points, exceeding their maximum degree of 12. The sign arguments for that threshold belong to the companion five-tick memory proof. No formal verification of the present distance result is claimed.
