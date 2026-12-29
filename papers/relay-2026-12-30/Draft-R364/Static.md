# A perfect lap costs more with one constant generator

**R364 · Written proof · Eight dimensions · No timing or laboratory data**

[Interaction curve](Interaction.md) · [Exact repetition test](Adversary.md)

The eight successive labels are A = 00112233 followed by the starting symbol. The records 0, 1, 2 and 3 denote the bit pairs 00, 01, 10 and 11. Suppose the prescribed eight transitions after training have **probability one** under one repeated unitary and the same sharp projection measurement. A successful observed lap alone cannot establish this premise.

Free local control permits an integrated interaction cost of $\pi/4$ in the model of the interaction curve. What if the generator responsible for each wait is constant? With no extra clock levels, pulses or changes of partition inside the wait, let $J$ be the infimum over all such perfect realizations. Then

$$
\boxed{\quad \pi/4+10^{-5}\ \le J\ \le 1.40214\quad}
$$

The exact algebraic expression times $\pi$ for the upper bound is below. The gap estimate is deliberately conservative. The argument does not determine the optimum.

## 1. What is being charged?

Write $H$ for the physical Hamiltonian multiplied by the duration of a tick and divided by $\hbar$. Its tick is $U=\exp(-iH)$. For a **fixed** compatible split of the full space, charge

```math
\inf_{L}\|H-L\|_{\rm op},\qquad
L=A\otimes I+I\otimes B,\qquad A=A^\dagger,\ B=B^\dagger.
```

This is also the integral of the instantaneous distance from local sums over a unit interval for that constant generator. We optimize over compatible splits and over **all** Hermitian logarithms of the perfect tick. Local sums need not be bounded in advance. The measurements between waits are supplied. This price excludes the cost of the measuring devices and the initial state.

At most eight dimensions are allowed, and each bit is the result of a binary projective reading on its own factor. Each label occurs twice with different successors. The occupied supports at two occurrences of the same label are orthogonal because one unitary sends them into orthogonal sectors. Supports at distinct labels are already orthogonal. Thus the eight pre-transition supports are all lines and exhaust the space. The last image must close the cycle because it is orthogonal to the preceding seven images. By choosing phases of these basis vectors and removing one global phase, the tick becomes

$$
Se_j=e_{j+1\bmod 8}.
$$

The scalar phase is absorbed into a free scalar generator. A change of coordinates respecting the labels carries the set of allowed splits along with it. No product basis for the eight individual lines is assumed in the lower bound.

One factor must have dimension two, and its binary projections have rank one. Call its bit the small bit. If it is the left bit the other sequence is 00110011. If it is the right bit the other sequence is 00001111. In either case each $e_j$ is a product of a small-bit basis vector and a vector in the appropriate larger sector.

## 2. Speed and midpoint

Fix $H,L$ and suppose $`\|H-L\|_{\rm op}\le q`$, where $q$ is near $\pi/4$. Write

$$
V=e^{-iL},\quad P=e^{-iL/2},\quad W(t)=e^{itL}e^{-itH},\quad W=W(1),\quad M=W(1/2).
$$

Every unit vector $v$ follows the path $W(t)v$ at speed at most $q$ by differentiation. Use the real inner product $`\mathrm{Re}\,\langle x,y\rangle`$ on complex vectors. The real angle between endpoints of any unit-vector path is at most its length. Indeed, if $a(t)$ is the real inner product of the current vector with the starting vector, the perpendicular part of the starting vector has length $\sqrt{1-a(t)^2}$. Orthogonality of the velocity to the current vector gives $`|a'|\le\sqrt{1-a^2}\,\|\dot v\|`$. Integrate the derivative of $\arccos a$, or first use $\arccos((1-\epsilon)a)$ and then let $\epsilon$ decrease to zero. This also handles coinciding or opposite endpoints.

Put $c=\cos q$, $s=\sin q$, $g=\cos(q/2)$. The angle bound yields the operator inequality $`\mathrm{Re}\, W=(W+W^\dagger)/2\ge c I`$. On every basis vector,

```math
c\le \mathrm{Re}\,\langle Se_j,V e_j\rangle
\le |\langle Se_j,V e_j\rangle|\le s .
```

For the upper bound, both a stay and a flip occur. Each must have amplitude at least $c$ in the two-dimensional unitary factor of $V$. A two-by-two unitary has equal diagonal moduli and equal off-diagonal moduli. Their squares sum to one, so both moduli are at most $s$. This already forces $q\ge\pi/4$.

The midpoint controls more than the endpoint does. Let $\tau=\mathrm{Tr}/8$ and $`\|X\|_2=\sqrt{\tau(X^\dagger X)}`$. These are normalized Hilbert–Schmidt norms solely for the estimates. Define

$$
F=\frac{I+W}{2g},\qquad b^2=\frac{s-c}{1+c}.
$$

Then $`F^\dagger F-I=(\mathrm{Re}\,W-c I)/(1+c)`$ is positive with normalized trace at most $b^2$. Each half of the path has length at most $q/2$, so $`\mathrm{Re}\,\tau(M^\dagger F)\ge1`$. Expanding the square and using $F^2-W=W(F^\dagger F-I)$ gives

```math
\|M-F\|_2\le b,\qquad
\|F^2-W\|_2\le\sqrt8\,b^2 .
```

The second estimate uses the sum of nonnegative eigenvalues to bound the square root of the sum of their squares.

**Where constancy enters.** The two halves are generated by the same $H$ and the same $L$, hence

$$
V=P^2,\qquad W=P^\dagger M P M.
$$

With $[X,Y]=XY-YX$, this implies

```math
\|[P,M]\|_2=\|W-M^2\|_2
\le (1+1/g)b+\sqrt8\, b^2.
```

Here $`\|F\|_{\rm op}\le1/g`$. Using $[P^2,M]=P[P,M]+[P,M]P$ and $`\|[V,F-M]\|_2\le2b`$ gives

```math
\|[S,V]\|_2=\|[W,V]\|_2=2g\|[F,V]\|_2
\le12 b+4\sqrt8\, b^2.
```

At $q=\pi/4$ the midpoint is forced and $V$ would have to commute with $S$. A proof that equality is impossible would by itself leave a loophole for sequences of unbounded local logarithms. We use a uniform estimate instead. It needs no convergence of the generators or their eigenvectors.

## 3. An explicit exclusion interval

Take $q=\pi/4+10^{-5}$, which covers all smaller costs too. Elementary trigonometric bounds give

```math
c>.707,\quad s<.708,\quad s^2-c^2<.00002,\quad
b<.0029,\quad \|[S,V]\|_2<.0349 .
```

For example $s-c=\sqrt2\sin(10^{-5})$ and $s^2-c^2=\sin(2\cdot10^{-5})$. All decimal inequalities here are rounded outwards.

Average $V$ over the eight conjugations by powers of $S$ to get $C$. This is the orthogonal projection onto circulant matrices, the linear span of $I,S,\ldots,S^7$. In the Fourier basis of $S$ the average keeps the diagonal. Every off-diagonal entry in the commutator is the original entry multiplied by a difference of two distinct eighth roots of unity. The smallest modulus is $2\sin(\pi/8)>.76$. Thus

```math
\|V-C\|_2<.046.
```

In column $j$, call rows with larger bit different from the larger bit of $e_{j+1}$ forbidden. Since the small-bit amplitude is at most $s$ and the joint amplitude is at least $c$, the larger factor lands in the required larger sector with norm at least $c/s$. Thus the norm of all forbidden entries of $V$ in the normalized Hilbert–Schmidt metric is at most $\sqrt{1-c^2/s^2}<.0064$.

Keep in $C$ just the shifts that never hit a forbidden row. Call the result $D$. An offset $k$ is retained exactly when $k-1$ is a period of the larger bit sequence. In either sequence every discarded offset hits forbidden rows in at least two columns out of eight. Different offsets have disjoint entries. Therefore

```math
\|C-D\|_2<2(.046+.0064),\qquad
e^2=\|V-D\|_2^2<.046^2+4(.046+.0064)^2<.115^2 .
```

The sum of squares uses orthogonality of $V-C$ to all circulants. The coefficient $\alpha=\tau(S^\dagger V)$ has $`\mathrm{Re}\,\alpha\ge c`$ and $|\alpha|\le s$.

If the small bit is right, only shift 1 survives. Then $D=\alpha S$ and $1-e^2=|\alpha|^2\le s^2$, impossible.

If the small bit is left, the surviving offsets are 1 and 5. Write $D=\alpha S+\beta S^5$. Then

$$
|\alpha|^2+|\beta|^2=1-e^2,\qquad
2|\mathrm{Re}(\bar\alpha\beta)|\le e^2.
$$

For the latter, expand $0=\tau(S^4V^\dagger V)$. The cross terms with $V-D$ vanish because right multiplication by $S^4$ interchanges the two retained shifts. The remaining error is at most $e^2$ by Cauchy–Schwarz.

Put $h=1/\sqrt2$. We have $`|\mathrm{Re}\,\alpha-h|<.00001`$, $`|\mathrm{Im}\,\alpha|<.0045`$ and $|\beta|\le s$. Hence

```math
|\mathrm{Re}\,\beta|<\frac{.115^2/2+.0045\cdot.708}{.707}<.014,\qquad
\big||\mathrm{Im}\,\beta|-h\big|<\frac{.115^2+.00001+.014^2}{.707}<.020 .
```

Choosing the sign of the imaginary part of $\beta$, the unitary $V_0=h(S\pm iS^5)$ satisfies

```math
\|V-V_0\|_2^2<.115^2+.00001^2+.0045^2+.014^2+.020^2<.12^2.
```

Since $V_0^4=-S^4$, telescoping four unitary factors gives $`\|V^4+S^4\|_2<.48`$. Thus $`\mathrm{Re}\,\tau((-S^4)^\dagger V^4)>1-.48^2/2=.8848`$.

But $S^4$ flips the small left bit on every basis vector. Write $R$ for the small unitary of the product $V$, making its determinant one by a free scalar. With $`x=\mathrm{Re}\, R_{00}`$ the identity $R^2-2xR+I=0$ gives

```math
|(R^4)_{01}|=4|x|\,|2x^2-1|\,|R_{01}|<.78 .
```

Indeed $|x|,|R_{01}|<.708$ and the maximum of $4y(1-2y^2)$ on $[0,h]$ is $8/(3\sqrt6)$, while the small interval from $h$ to $.708$ gives a smaller value. Each term of the normalized overlap with the flip has modulus below $.78$. This contradicts $.8848$ and proves the uniform lower bound. The elementary identities here are also a direct equality obstruction in the limit $q\downarrow\pi/4$.

## 4. A constant generator that works

Choose the left qubit to count the upper half of the cycle and let the other register be phase $j=0,1,2,3$ with right bit 0011. Use $S$ to advance the phase and flip the left qubit on wrap. In the two eigenspaces of the left swap $X$, the four-state shifts have wrap signs $+$ and $-$.

For $\eta=0,1/2$, choose the four frequencies $\mu_m=(m+\eta)\pi/2$ for $m=0,1,2,3$, and orthonormal columns $f_m(j)=e^{i\mu_m j}/2$. Let $H_\eta=\sum_m\mu_m f_m f_m^\dagger$. Its exponential $e^{-iH_\eta}$ is the corresponding signed shift. The one constant generator is

$$
H=I\otimes (H_0+H_{1/2})/2+X\otimes(H_0-H_{1/2})/2.
$$

With $Q_{jj}=e^{i\pi j/4}$, we have $H_{1/2}=QH_0Q^\dagger+(\pi/4)I$. The scalar times $X$ can be removed locally. The remaining right matrix $G=(H_0-QH_0Q^\dagger)/2$ has zero diagonal and entries

$$
G_{jk}=-\frac{\pi}{4(1+e^{i\pi(j-k)/4})}\qquad(j\ne k)
$$

by a four-term geometric sum. A diagonal phase change makes $G$ equal to $-\pi/8$ times the real symmetric four-by-four matrix with zero diagonal and diagonals at distances 1, 2 and 3 equal to $a=\sec(\pi/8)$, $b=\sec(\pi/4)$ and $c=\sec(3\pi/8)$ respectively.

On vectors even and odd under reversal this last real matrix reduces to the two matrices

```math
\begin{pmatrix}c&a+b\\a+b&a\end{pmatrix},\qquad
\begin{pmatrix}-c&a-b\\a-b&-a\end{pmatrix}.
```

Their largest and smallest eigenvalues together are

$$
\lambda_+=\frac{a+c+\sqrt{(a-c)^2+4(a+b)^2}}2,\qquad
\lambda_-=\frac{-a-c-\sqrt{(a-c)^2+4(a-b)^2}}2.
$$

Subtract the spectral midpoint of $G$ as a further local multiple of $X$. The resulting interaction has norm $\pi(\lambda_+-\lambda_-)/16$, approximately $1.402134$. This construction gives the upper bound and supplies no extra clock register.

The extra price is specific to one time-independent generator on the same eight directions with a fixed division and supplied measurements. Allowing a larger clock or independent local pulses changes the optimization. Section 5 gives a separate stability estimate for imperfect sources.

## 5. How close is near certainty?

Here is a quantitative extension. Its scale is too conservative to recommend as an experiment. Use the ordinary Frobenius norm for the next paragraph. For a source with the target ranks and conditional probability $p>0$ of $K$ consecutive exact laps, set $r=-\log(p)/K$. There is a label-adapted shift $S$ up to a global phase such that

```math
\|U-S\|_{\rm op}\le3\sqrt{3r}.
```

Indeed take a pure component with probability at least $p$ and a lap whose eight losses sum to at most $r$. In the notation of [the calibration proof](Calibration.md), the orthonormal columns $W_t$ lie within $\sqrt r$ of $V_t$, and $UV_t$ is within $\sqrt r$ of $V_{t+1}$. For the first seven columns, $V_{t+1}$ is the same as $V_t$ shifted by one column. Thus the summed squared error of the first seven images under $U$ relative to their intended columns of $W_t$ is at most $9r$. By unitarity the squared projection of the final image outside the remaining first line equals the sum of squared components along that line from the first seven images, also at most $9r$. Choosing the final phase to maximize real overlap gives squared distance at most $18r$, by $1-a\le1-a^2$ for overlap modulus $a$. The full Frobenius bound follows. Redistribute the phase around the cycle and remove a global scalar as before.

**Consequence.** Let a constant generator in a compatible split have cost at most $\pi/4+8\cdot10^{-6}$. Its conditional chance of $K$ exact A laps is at most $\exp(-3\cdot10^{-14}K)$. A wrong rank list is already covered by the stronger $(8/27)^K$ bound. For the correct list suppose the proposed bound fails. Then the chord distance above is below $9\cdot10^{-7}$, giving angle below $10^{-6}$ on every unit vector. Set $q=\pi/4+8\cdot10^{-6}$, $q'=q+10^{-6}$. We can use a minimizing local sum in the finite-dimensional closed subspace of local sums.

Repeat sections 2 and 3 with $U$ in place of $S$ in the path, so $W=V^\dagger U$. The overlap of $S$ with $V$ on each basis vector is at least $\cos q'$ in real part by the angle triangle inequality. The small factor amplitudes are bounded above by $\sin q'$. Thus $`\mathrm{Re}\,\tau(W)\le\sin q'+10^{-6}`$. In the midpoint estimate take

```math
b^2=\frac{\sin q'+10^{-6}-\cos q}{1+\cos q}
\le\frac{\sqrt2\,(9\cdot10^{-6})+10^{-6}}{1.707}<.0029^2 .
```

The commutator bound applies to $[U,V]$. Passing to $[S,V]$ adds less than $2\cdot10^{-6}$ in normalized Hilbert–Schmidt norm, still giving less than $.0349$. The forbidden-entry and circulant estimates of section 3 now use $q'$ and the same rounded margins. The same contradiction follows.

At twelve laps this last probability ceiling is almost one. It would take about $1.54\cdot10^{14}$ consecutive laps to get the ceiling below one percent. This gives a mathematically positive separation from the variable-control model, with no practical distinction at the proposed tape length.

[Independent arithmetic and construction checks](static_check.py) · [Output](static_check.txt)
