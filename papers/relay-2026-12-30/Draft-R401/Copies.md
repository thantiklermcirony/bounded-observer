# How many observers can find the same record?

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written derivation**

[Guide](README.md) · [Experiment and notation](Main.md) · [Calculations](copies.py) · [Results](copies.txt) · [A changing message](Prefix.md)

Two people opening separate drawers should each be able to see the entire answer. Even if they always open together, an encoding that requires one person's key to decipher the other person's letter fails this task. This is a test of local access to a common record. The dynamics preparing it may be global.

## 1. A universal reduction for one target

Use the setup of the main paper. Give one initial source letter a blank of dimension $bD$ and a disjoint joint success target of dimension $qD$. Here $`0<b\le1`$ and $q>0$. For a desired long time success at least $p$, define $C(b,q,p)$ to be the least initial deficit for this dimensional constraint, allowing arbitrarily fine integer approximations. Put $y_0=q/(b+q)$.

For $p\le y_0$ the answer is $-\log b$. For $`y_0<p<1`$ use a positive parameter $z$ and set
$$
 y=1-\frac{1-e^{-z}}{z},\quad
 x=q\frac{1-y}{y},\quad
 r=\frac{x e^z}{b-x+x e^z}.
$$
Choose $z$ so that $y>y_0$ and $yr=p$. Then
$$
 \boxed{\quad C(b,q,p)=r\log\frac{r}{x}+(1-r)\log\frac{1-r}{b-x}.\quad}
$$
The two terms count two portions of the blank. A fraction $x$ of the whole recorder takes part in the motion. A fraction $b-x$ never moves. Their preparation probabilities are $r$ and $1-r$. As $z$ rises from the value for $y_0$ to infinity, $y$ rises continuously to one, $x$ falls from $b$ to zero and $xe^z$ eventually grows without bound. Hence $yr$ connects $y_0$ to one. Any solution of the equation above gives the same optimum by the proof below.

### Why more complicated preparations cannot do better

Use the rows $a_i,v_i,w_i,h_{ij}$ of [the main proof](Main.md) for one letter. For $\lambda>0$ put $Z=D^{-1}\sum_i v_i e^{\lambda w_i}$. The same scalar divergence proof, with $z_i=e^{\lambda w_i}/Z$, gives
$$
 J\ge \lambda p-\log Z .
$$
On rows with $v_i>0$ let $t_i=w_i/(1-w_i)$. Their average with weights $v_i/(bD)$ is at most $q/b$. Let $f(t)=\exp(\lambda t/(1+t))$. Its second derivative has the sign of $\lambda-2(1+t)$. For $\lambda>2$, the tangent from $(0,1)$ touches at $`t_*>0`$ satisfying $`t_*f'(t_*)=f(t_*)-1`$. The left side minus the right starts at zero, rises, then falls below zero. The ratio $(f(t)-1)/t$ therefore attains its maximum there. Its line through $(0,1)$ majorizes $f$ everywhere.

Take $\lambda=z/y$. The equation for $y$ is exactly the contact equation for $`t_*=y/(1-y)`$, since $\lambda y(1-y)=1-e^{-z}$. Also $\lambda>2$, since $1-e^{-z}>z-z^2/2$ for $z>0$. The tangent bound gives

```math
 Z\le b+\frac{q}{t_*}(e^z-1)=b-x+xe^z.
```

Consequently $J\ge\lambda p-\log(b-x+xe^z)$, which expands to the displayed cost. Mix only the active blank and target by the Fourier construction of the main paper. This gives success $y$ on the active part and zero on the remainder. Uniform states within each part with the indicated probabilities attain equality. When $p\le y_0$, use the full blank uniformly and mix all of it with the target. The support entropy bound proves optimality. For approximations with $p<1$, slightly increasing the target success before rounding, or adjusting the active probability, suffices. At zero target dimension any positive requirement is impossible.

## 2. Several separate readers

There are $d\ge1$ disjoint readers, possibly with extra hidden space. Each has a blank and disjoint local answers. Initially every reader is blank. At the visit **all** must give the same correct letter and the source must meet its condition of rank $\ell$. Require long time success at least $p$ for **each** source letter. Preparations may be correlated or entangled.

Let $b$ be the dimensional fraction of the joint blank, and $q_s$ the dimension of the joint success subspace for $s$ divided by $D$, including the source factor $\ell$. If the local blank and answer fractions are $b_j,a_{js}$, then
$$
 b=\prod_j b_j,\qquad q_s=\ell\prod_j a_{js},\qquad
 b^{1/d}+\sum_s(q_s/\ell)^{1/d}\le1
$$
by Hölder's inequality. Therefore at least one letter has $q_s\le q(b)=\ell[(1-b^{1/d})/m]^d$. The proof in section 1 allows an upper bound in place of $q$, since the majorizing line has positive slope. This gives the sharp cost as a **single real minimization**

```math
 \boxed{\quad \inf_{0<b<1} C\left(b,\ell\left(\frac{1-b^{1/d}}m\right)^d,p\right).\quad}
```

Use identical local fractions $b^{1/d}$ and $(1-b^{1/d})/m$ for each letter. Choose the same active part of the joint blank for every letter. The Fourier blocks act in disjoint spaces as before. Inconsistent local answers are never populated. This proves the matching upper bound, with rational approximations as needed. For $d=1$ this optimization equals the convex envelope in [the main paper](Main.md). The latter even allowed averaging over the letters.

For a uniform preparation on its support of rank $k$, write $a=k/D$. We can use the actual support instead of the blank in the row argument. Jensen applied to $w/(1-w)$ gives $p\le q_s/(a+q_s)$ for every letter. Since $b\ge a$,
$$
 J\ \ge\ d\log\left[1+m\left(\frac{p}{\ell(1-p)}\right)^{1/d}\right].
$$
This is sharp for that class by mixing the full joint blank with each target. The cost for arbitrary states may be smaller. The script tabulates candidate constructions and tests the supporting inequalities. Numerical minimization is not needed for the proof.

## 3. Scheduled agreement and unscheduled absence

Now demand perfect joint success at the $n\ge1$ visits $T,2T,\ldots,nT$ for one unchanged message. Let $P_s$ denote the rank $k$ support of the initial state for letter $s$ and $U=e^{-iHT}$. Then $U^j P_s$ (image of the subspace) lies inside its target for $1\le j\le n$. These images and $P_s$ are mutually orthogonal. Translate any pair back by the smaller power of $U$ and the claim reduces to blank versus answer. Hence $q_s D\ge nk$ for every $s$. Hölder and $S(\rho)\le\log k$ give
$$
 \boxed{\quad J\ \ge\ d\log\left[1+m(n/\ell)^{1/d}\right].\quad}
$$
This lower bound holds for any spectrum of the preparation. It is attained in the dimension limit by identical readers whose joint blank has rank $k$ and each target at least $nk$. Indeed choose rational local fractions giving slightly more answer space when needed. In each letter block cycle the blank and $n$ orthogonal copies of its dimension inside the target. A generator diagonal in the Fourier modes of the cycle with phases $2\pi j/(n+1)$ over time $T$ does this. With uniform preparation and exact dimensions it reaches **both** the timed minimum and the uniform unscheduled optimum $p=n/(n+1)$. All answers return to blank at visit $n+1$ in this design.

## 4. Why a successful schedule cannot certify the record between ticks

At exact minimum, the rank and entropy inequalities force the preparation to be uniform, the blank to be filled and all target ranks to be exactly $nk$. The one step map takes the first $n$ onto the last $n$ in each cycle. The image of the last is orthogonal to all targets. This alone does **not** put the image back into that letter's blank. There can be spare space, including inconsistent answers. Even with no spare space it can return to a different source letter.

There is a further ambiguity even with the **entire** one step unitary known. Take $m=2,\ell=1,d=2,n=k=1$. Each reader has three levels, blank and the two letters. For a fixed source, exchange the double blank and the double correct answer at $T$. Use either a direct swap of these two states or simultaneous independent swaps on each reader between blank and correct. Choose exchange phases so that both send the blank to minus the answer and the answer to minus the blank. In the direct design implement the same minus swap separately on the two mismatches. Match every remaining state by a separate logarithm of the product evolution on their invariant complement. The one step unitaries now agree. Yet with $u=\pi t/(2T)$ the joint successes are $\sin^2 u$ and $\sin^4 u$, averaging $1/2$ and $3/8$. The latter misses by producing disagreements as well as blanks.

## 5. A finite penalty for motion that must pass through disagreement

There is an obstruction beyond this example. At exact scheduled minimum, suppose no term of the Hamiltonian can couple a joint blank directly to a joint answer. In particular this holds if each term misses at least one reader. Let $W$ be the full energy width. Then for **each** letter,
$$
 \boxed{\qquad \bar p_s\ \le\ \frac n{n+1}
 -\frac{\pi^2}{2(n+1)^2(WT)^2}.\qquad}
$$
Here $T$ is the first perfect visit. This is a guaranteed penalty. We do not claim the sharp coefficient.

Fix a letter and write $P$ for its initial support, $F$ for its joint target, $M=P+F$, $L=I-M$. Use the energy basis from the main proof, $v_i=\langle P\rangle_i$, $w_i=\langle F\rangle_i$, $l_i=1-v_i-w_i$. Put $\alpha=n/(n+1),\ \beta=1/(n+1)$. The exact loss satisfies
$$
 k(\alpha-\bar p_s)=
 \sum_i\left[(\alpha v_i-\beta w_i)^2+
 l_i(\alpha^2v_i+\beta^2w_i)\right]
 \ge\beta^2\sum_i l_i(1-l_i).
$$
Expand the squares and use $\sum v_i=k,\sum w_i=nk$. On the other hand, in the same basis,

```math
 2\|LHM\|_2^2=\|[H,M]\|_2^2
 \le W^2\sum_{i\ne j}|M_{ij}|^2=W^2\sum_i l_i(1-l_i).
```

Here the subscript denotes the unnormalized Hilbert–Schmidt norm. These identities allow degenerate spectra.

Finally choose an orthonormal eigenbasis of $PHP$ in $P$. For a basis vector $\psi$ its energy standard deviation is $`\|LH\psi\|`$, since $FHP=0$. The unit vector curve $e^{-it(H-\langle H\rangle_\psi)}\psi$ has this constant speed and ends orthogonal to its start at $T$. Its length on the real unit sphere is at least $\pi/2$ by the great circle distance. Summing squares yields

```math
 \|LHM\|_2^2\ge\|LHP\|_2^2\ge k\pi^2/(4T^2).
```

Combining proves the result. This argument uses the elementary orthogonalization speed bound. The loss arises because the system must occupy states outside the initial and target subspaces. They need not literally be human disagreements.

A useful reading is that three attractive properties are jointly impossible at finite bandwidth in this setting. They are minimal initial order for a perfect schedule, maximal availability at independent visits for that uniform preparation, and interactions that always leave some reader untouched in each term. Testing just the schedule would miss the conflict. This pertains to given subsystems and a given Hamiltonian, without assuming distances in an ambient space. It does not determine why particular subsystems or couplings occur.

## 6. Near the minimum and irrational proportions

The exact minimum can require irrational dimension ratios. The penalty still has a useful limiting version. Keep perfect scheduled readings and $F_s H P_s=0$ for each letter. Set
$$
 J_0=d\log[1+m(n/\ell)^{1/d}],\quad
 h=\ell[(e^{J/d}-1)/m]^d.
$$
Then some letter obeys
$$
 \bar p_s\le\frac h{1+h}-\frac{\pi^2}{2(1+h)^2(WT)^2}
     +\sqrt{(J-J_0)/2}.
$$
Indeed $D/k\le e^J$. The volume inequality in section 2 supplies a letter with $n\le \dim F_s/k\le h$. For the uniform preparation on its initial support, section 5 applies with $n$ in its algebra replaced by $\dim F_s/k$, since only the first perfect tick is needed for the speed step. The bound increases with this ratio. The actual preparation differs in any effect probability by at most the total variation of its spectrum on the support from uniform. This is bounded by $\sqrt{(\log k-S(\rho))/2}\le\sqrt{(J-J_0)/2}$.

For completeness, group the eigenvalues above uniform against the rest. Convexity of $u\log u$ makes the divergence from uniform at least the binary divergence of these two groups. The binary divergence as a function of its first probability has second derivative $1/[u(1-u)]\ge4$ and value and slope zero at the reference. It is therefore at least twice the squared probability difference. Uniform or empty groups give the claim directly. The schedule still has to be exact. A few approximate visits do not certify a rank bound.
