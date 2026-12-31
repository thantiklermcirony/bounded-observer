# How should a finite reference spend its levels?

**Daniel John Murray · Bounded Observer R538 · Paper theorem**  
[Exact arithmetic checks](ladder.py) · [Transcript](ladder.txt)

A record has two levels. Their separation is one of the integers from $1$ to $M$ in the units of a calibrated reference. We can choose the reference once, before learning which gap we face. What choice makes the weakest observable signal as large as possible?

At the minimum usable width $M$, the answer gives more weight to both ends of the ladder. For example, with three levels the optimal populations are $(4,1,4)/9$. The same reference works equally well for gaps one and two. Putting everything at the ends would make gap one invisible.

## 1. What counts as a signal

Let the record levels be $0,g$ and the reference levels $0,\ldots,m$. Each block starts with equal record amplitudes and real reference amplitudes $a_s\ge 0$ with $\sum_s a_s^2=1$. Average over a uniform phase common to the record and its own reference. In the basis $|i,s\rangle$ the resulting density matrix is

```math
 \rho_g(a)_{is,jt}=\tfrac12 a_s a_t\,\mathbf{1}_{gi+s=gj+t}.
```

Use **two independently averaged blocks**. The control has the same populations, with every off-diagonal entry removed in each block. Both blocks have the same gap. The two reference amplitude lists may be chosen separately.

The binary effect must commute with total energy for every value of the unknown gap. Equivalently it must preserve both the total number of excited records and the total reference index. This follows by subtracting the generators for two different gaps. We impose these two symmetries even for the single-candidate case. We allow all effects obeying these symmetries, with access to the stated basis and its relative phase conventions.

Our score is the difference in yes probability between the prepared pair and its diagonal control. Fix a preparation. For each candidate $\ell$ we may use a separate binary test, specified in advance. We seek the largest possible worst-case difference when testing the true candidate. This score concerns sensitivity to a departure from the control. It does not give the probability of identifying an unknown gap in one shot.

Define the shifted overlap

$$
 f_\ell(a)=\sum_{s=0}^{m-\ell}a_s a_{s+\ell},
$$

with an empty sum equal to zero. For amplitude lists $a,b$ the optimal probability difference at $g$ is exactly

$$
 \Delta_g(a,b)=\frac{f_g(a)f_g(b)}4.
$$

**Proof.** An allowed effect only sees matrix elements within the two conserved totals. Removing the control leaves disjoint pairs of basis vectors. For the true gap $g$ these pairs take the form

$$
 |0,s+g\rangle|1,t\rangle,\qquad
 |1,s\rangle|0,t+g\rangle,\qquad 0\le s,t\le m-g.
$$

Each pair gives a two by two matrix with zero diagonal and both off-diagonal entries equal to $a_s a_{s+g} b_t b_{t+g}/4$. Its eigenvalues are that number and its negative. A positive contraction can collect at most the positive eigenvalue. Summing proves the bound.

For each candidate $\ell$, let $W_\ell$ exchange the two displayed vectors with $g$ replaced by $\ell$, and vanish elsewhere. The effect $(I+W_\ell)/2$ preserves both totals for **every** actual gap. It collects every positive eigenvalue for $g=\ell$. Its probability difference is zero for every other gap. Consequently a width below $M$ cannot cover the requested range with any positive worst-case score in this model.

Identical preparations suffice. Put $r_s=\sqrt{(a_s^2+b_s^2)/2}$. Cauchy–Schwarz applied at each pair of indices gives

$$
 f_\ell(r)\ \ge\ \frac{f_\ell(a)+f_\ell(b)}2
 \ \ge\ \sqrt{f_\ell(a)f_\ell(b)} .
$$

Thus using $r$ in both blocks simultaneously matches or improves every candidate score.

## 2. If only one gap matters

For a fixed target gap $g>0$ the sharp maximum of $f_g(a)$ is

```math
 \cos\!\left(\frac{\pi}{\lfloor m/g\rfloor+2}\right).
```

Indeed the quadratic form has entries $1/2$ between indices separated by $g$. Its components are paths indexed by the residue modulo $g$. A path of $n$ vertices has eigenvectors with entries $\sin(\pi jr/(n+1))$ at positions $r=1,\ldots,n$, for $j=1,\ldots,n$. The sine addition rule gives the corresponding distinct eigenvalues $\cos(\pi j/(n+1))$. The longest path has $\lfloor m/g\rfloor+1$ vertices. Its first sine vector, normalized and extended by zeros, attains the maximum. This includes the zero optimum when the gap exceeds the width.

For $m=g>1$ the two endpoints with equal populations attain this single-gap optimum. Their shifted overlap at gap one is zero. A preparation chosen for the largest separation alone can therefore do poorly on the whole question.

## 3. All gaps at the minimum width

Now take $m=M\ge 1$. Define

$$
 c_i=\frac{\binom{2i}{i}}{4^i},\qquad
 h_i=c_{\min(i,M-i)},\qquad
 Z=\sum_{i=0}^{M}h_i^2 .
$$

**Theorem.** The optimal common preparation has amplitudes $h_i/\sqrt Z$, hence populations $h_i^2/Z$. The exact bounds are

```math
 \max_{a\ge0,\ \|a\|_2=1}\ \min_{1\le g\le M}f_g(a)=\frac1Z,\qquad
 \max_{a,b}\ \min_{1\le g\le M}\Delta_g(a,b)=\frac1{4Z^2}.
```

Both amplitude lists in the second maximum are nonnegative unit vectors.

**Attainment.** The coefficients of $(1-x)^{-1/2}$ are $c_i$. Squaring the series gives $\sum_{i=0}^d c_i c_{d-i}=1$. The sequence decreases strictly, so $h_i\ge c_i$. Reflection of $h$ now gives

```math
 f_{M-d}(h)=\sum_{i=0}^d h_i h_{d-i}\ \ge\ 1
 \qquad (0\le d<M).
```

Equality holds for every $d\le k=\lfloor M/2\rfloor$. Normalizing gives the claimed score.

**Upper bound.** For $0\le i\le k$ put $\gamma_i=2$ except at $2i=M$, where $\gamma_i=1$. Choose weights backwards from $i=k$ to zero by solving

$$
 \sum_{d=i}^k w_d c_{d-i}=\gamma_i c_i .
$$

Every $w_i$ is positive. At the last index this follows from $c_0=1$. At any earlier index the tail with $d>i$ is at most $\sum_{d=i+1}^k w_d c_{d-i-1}=\gamma_{i+1}c_{i+1}<\gamma_i c_i$ by induction.

Let $A$ be the symmetric matrix with quadratic form $x^\top A x=\sum_{d=0}^k w_d f_{M-d}(x)$. Each edge of length $M-d$ has weight $w_d/2$. For a left index $`i<M/2`$, its neighbors have entries $h_{i+M-d}=c_{d-i}$ for $i\le d\le k$. Thus $`(Ah)_i=h_i`$ by the recursion. At the central index of an even width there are two reflected contributions of equal size, accounted for by $\gamma_k=1$. Reflection handles the right half. Hence $Ah=h$.

Since every $h_i$ is positive, expanding squares gives for all real $x$

```math
 \|x\|_2^2-x^\top A x
 =\sum_{i<j} A_{ij}h_i h_j
 \left(\frac{x_i}{h_i}-\frac{x_j}{h_j}\right)^2\ \ge\ 0 .
```

Substituting $h$ gives $\sum_d w_d=Z$ because all the selected overlaps are one. For any unit $a$, the smallest overlap is bounded by the weighted mean $a^\top A a/Z\le 1/Z$. This closes the proof. The equality case for a common nonnegative amplitude list is unique. The selected edges join every left index to $M$, every right index to zero and the endpoints to each other. Vanishing of all the squares fixes a single ratio $a_i/h_i$.

## 4. Size of the effect

For $M=2$, we get $h=(1,1/2,1)$ and $Z=9/4$. Both overlaps are $4/9$. The worst-case probability difference is $4/81$, about 4.94 percentage points. Uniform populations would give only $1/36$, about 2.78 points. The score compares a yes probability with its control value of $1/2$.

For large $M$, Stirling's formula gives $c_i^2\sim 1/(\pi i)$, hence $Z\sim (2/\pi)\log M$. The optimized probability difference decreases as $\pi^2/(16\log^2 M)$ to leading order. Uniform populations at this same width give $1/[4(M+1)^2]$ in the worst case. Allowing more width changes the problem. For example, a uniform ladder of width $2M-1$ already has $f_g\ge 1/2$ over the whole range.

## 5. A consequence for two adjustable ladders

The [copy budget](Cost.md) concerns balanced two-level copies. Changing the available preparation changes that budget. Here is a separate guarantee for the same ratio question when both occupations can be engineered.

Take two positive gaps with unknown ratio $p/q$ in lowest terms, $p+q\le D$. Give each ladder width $M=D-1$ and the same amplitude list $r$. Each block contains both ladders with product amplitudes $r_x r_y$ before averaging over equal total energies $px+qy$. Supply two independently averaged blocks. A relative phase reading across the two copies of each ladder gives a simultaneous score for every reduced candidate $(p',q')$.

For clarity, choose $L>2M$ angles $\theta_j=2\pi j/L$. On the two copies of one ladder, in each sector of fixed total occupation $N$, use effects

$$
 \frac{|\chi_{N,j}\rangle\langle\chi_{N,j}|}{L},\qquad
 |\chi_{N,j}\rangle=\sum_{s:\ 0\le s,N-s\le M}
 e^{\mathrm i s\theta_j}|s,N-s\rangle .
$$

Summing these effects over $j$ gives the identity on the sector by the finite Fourier sum. Let $\theta,\psi$ be the two ladder outcomes. The mean of $\cos(q'\theta-p'\psi)$ is zero unless $pq'=qp'$. Indeed the Fourier sum selects the displacement $(q',-p')$ in one block and its opposite in the other, or the reverse. The bound on $L$ prevents wraparound. Independent averaging retains this term precisely when its energy displacement vanishes. At the true ratio, summing the surviving products of amplitudes gives $f_q(r)^2 f_p(r)^2$.

Now take $r_s^2=(h_s^2/Z+1/(M+1))/2$, with positive amplitudes. The same two-coordinate Cauchy–Schwarz bound as before gives $f_g(r)\ge 1/(2Z)$ for every gap, and $f_g(r)\ge 1/4$ when $g\le D/2$ from the uniform half. At least one of $p,q$ is this small. Thus the weakest true mean is at least $1/(64Z^2)$. For any fixed common amplitude list it is at most $1/Z^2$, since the candidates $(1,q)$ cover every $q$ and $f_1\le1$.

This gives the order of the worst signal for this particular cosine measurement with engineered ladders. The exact constant proved in section 3 applies to the single-gap binary comparison. Width alone does not count the work of preparing the engineered amplitudes.

## 6. What would invalidate the inference?

* **Shared origin across blocks.** If one common phase is averaged across both blocks, every displayed exchange preserves that phase. Even a wrong candidate $\ell$ then gives $f_\ell(a)f_\ell(b)/4$. A globally stationary source can produce a false signal. The separate preparation condition does essential work.
* **No coherence within blocks.** Merely preparing the optimal level populations as a diagonal mixture gives zero difference for every gap. The prescribed amplitudes and phase relationships are resources. Independent ordinary two-level systems need not provide the optimal ladder state.
* **A different energy scale.** With a noninteger gap and an integer ladder the equality $gi+s=gj+t$ has no solution for $i\ne j$ in a single block. Every tested signal here vanishes. The argument assumes a calibrated reference unit, commensurate levels, the given additive generator and the stated access to invariant operations.

The result optimizes a particular two-block design. It leaves open the cost of preparing the reference, the optimum over all simultaneous measurements, and what could select this generator physically.

Run **python -B ladder.py** to reproduce the [transcript](ladder.txt). The script checks exact finite certificates for widths 1 through 100, path decompositions and determinant polynomials through width 24, and separate enumerations of visible density entries and Fourier scores through width 8. The general results above are paper arguments.
