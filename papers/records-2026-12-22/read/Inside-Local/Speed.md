[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Speed.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What speed selects when laboratories stay apart

[Unrestricted speed criterion](../Inside-Reuse/Principle.md) · [Independent composition](../Inside-Reuse/Composite.md) · [Interaction test](../Inside-Reuse/Travel.md)

Two laboratories may share a circuit, and that circuit may temporarily entangle the background. If the preparations remain sufficiently separated, even this freedom cannot improve on parallel local rotations. At the minimum cost the **whole later return sequence** is fixed on the original preparations. Hidden states away from this experiment can still behave differently.

This is an analytical result for a class of local circuits. The separation below is sufficient. The proof uses neither an ambient Euclidean metric nor a product assumption on the circuit at intermediate times.

## 1. Experiment and result

Use a finite graph of finite quantum systems. Laboratory $j$ has a localized code of dimension $d_j$ at a vertex, or within a region treated as one local system. Pick an orthonormal basis labelled $r=0,\ldots,d_j-1$, with 0 the reference state. Outside the labs take an arbitrary fixed pure product background. Denote the all-reference vector by $\Omega$, the product code embedding by $J$ and its dimension by $D=\prod_j d_j$. The only initial spatial independence used here is the product preparation of these basis states.

A pulse $U(t)$, with $U(0)=I$ and $U(\tau)=W$, consists of $n\ge1$ successive layers of disjoint one-site or adjacent two-site gates. Each gate follows a piecewise smooth local unitary path. Thus **both** a partial pulse and its remaining suffix grow support by at most $n$ graph links. A superficial circuit decomposition of the endpoint with an unrelated intervening Hamiltonian would be insufficient. Assume one of the following separation conditions.

* For arbitrary code dimensions and any number of laboratories, require every pair to be more than $6n$ links apart.
* For two binary codes with $a=a_{11}$ and $b=a_{21}$ strictly between zero and one, separation at least $4n$ suffices. Section 4 gives the sharper argument.

Prescribe just the first complex return matrix

$$
J^\dagger WJ=\bigotimes_j A_j,\quad
A_j|r\rangle=a_{jr}|r\rangle,\quad 0\le a_{jr}\le1,\quad a_{j0}=1.
$$

The reference is fixed by the pulse endpoint, $W\Omega=\Omega$, because its overlap is one. It may move during the pulse. Set $\theta_{jr}=\arccos a_{jr}$. Charge the [same energy spread](../Inside-Reuse/Principle.md) with $\hbar=1$, mixing both uses before taking the variance. For $P=JJ^\dagger$ and $i\dot U=HU$,

```math
\rho(t)=U(t)\frac{P+WPW^\dagger}{2D}U(t)^\dagger,\qquad
L=\int_0^\tau\sqrt{\mathrm{tr}(\rho H^2)-(\mathrm{tr}\,\rho H)^2}\,dt .
```

**Theorem.** The cost obeys

```math
L^2\ \ge\ L_*^2:=\sum_j\frac1{d_j}\sum_r\theta_{jr}^2.
```

If the local spaces and allowed gates permit the rotations described below, this bound is sharp. Every pulse meeting equality satisfies, at every integer $k\ge0$,

$$
\boxed{J^\dagger W^kJ=\bigotimes_j T_k(A_j),\qquad T_k(\cos\theta)=\cos(k\theta).}
$$

At a pointwise spread cap $B>0$, the minimum time is $`L_*/B`$ when the rotations are available, $`L_*>0`$ and there are no further timing restrictions. A zero cost allows arbitrarily short periods under this cap.

## 2. Why temporary entanglement cannot reduce the cost

Let $B_j(s)$ denote the radius-$`s`$ ball about lab $j$. An operation preparing one local label from $\Omega$, conjugated by $W$, is supported in $B_j(n)$. These balls are disjoint. Acting on the fixed product $\Omega$ shows that a clean tuple $x$ ends at a product $Wx$ of local outputs $z_{jr}$ on $B_j(n)$ and the original background elsewhere. Their phases are fixed by the corresponding single-lab preparations. The overlap of each $z_{jr}$ with the initial local vector, including its ready neighbourhood, is $a_{jr}$.

Subtract the mean energy by putting $`V(t)=e^{i\int_0^t\mathrm{tr}(\rho H)\,ds}U(t)`$. For each tuple use the two paths

$$
\psi_0(t)=V(t)x,\qquad \psi_1(t)=W^\dagger V(t)Wx .
$$

Both start at $x$ and end at $e^{i\beta}Wx$ for the same integrated phase $\beta$. The constant left unitary on the second path preserves speed. The root mean square of the $2D$ vector speeds is exactly the charged spread.

For this tuple let $Q_j$ project onto its initial local vector on $B_j(n)$, with identity outside. At every time, on **each** of the two paths separately,

$$
\langle Q_i Q_j\rangle=\langle Q_i\rangle\langle Q_j\rangle \quad(i\ne j).
$$

For the first path, pull the projectors back through $U(t)$ to the product $x$. Each support lies in $B_j(2n)$. For the second, pull the projectors through $W^\dagger U(t)$ to $Wx$. The operator $U(t)^\dagger W Q_j W^\dagger U(t)$ has support in $B_j(3n)$. Here the order matters, since $W^\dagger U(t)$ need not equal the inverse suffix. The initial state for this calculation, $Wx$, is product across these larger balls because each output block lies inside just one of them. This proves the required factorization for the $6n$ separation even for entangled states partway through the gates.

Let $p_j=\langle Q_j\rangle$ and $\xi_j=\arccos\sqrt{p_j}$. The unit tangent directions

$$
\frac{(Q_j-p_j I)\psi}{\sqrt{p_j(1-p_j)}}
$$

are orthogonal by the factorization. The real component of the velocity along each is $-\dot\xi_j$. Hence $`\|\dot\psi\|^2\ge\sum_j\dot\xi_j^2`$. The angle is distance to the unit sphere in the range of $Q_j$, so is absolutely continuous along the path. Its derivative vanishes almost everywhere on its extreme level sets, where the corresponding direction can be omitted.

Each angle goes from zero to $\theta_{jr}$. Consequently the squared length of **each** tuple path is at least $\sum_j\theta_{jr}^2$. The integral of the root mean square of the speeds dominates the root mean square of the path lengths by the triangle inequality. Averaging the tuple bounds proves the claimed cost.

To attain it, assign one orthogonal auxiliary direction to each local label with $a_{jr}<1$. Rotate each label and its assigned direction through $\theta_{jr}$ at constant speed in parallel, leaving the remaining directions fixed. These independent gates require sufficient local space and controls. On each basis input and on its first image the generator has zero mean, with variance $\sum_j\theta_{jr}^2/\tau^2$. This gives equality. Any unused layers may be identities.

## 3. Equality and a finite error estimate

Here is a quantitative version which also proves uniqueness of the returns at equality. Let $`\epsilon=L^2-L_*^2`$. Take the subset $\mathcal S$ of tuples comprising $\Omega$ once and all tuples with one nonreference label. For $x\in\mathcal S$ write $a_x$ for its first value, $M=\sum_{x\in\mathcal S}a_x\ge1$, $V=V(\tau)$ and $c=\cos\beta$. Define

```math
r'_x=\|(V+V^\dagger-2ca_x I)x\|,\qquad
r_x=\|(W+W^\dagger-2a_x I)x\|.
```

For each $x\in\mathcal S$ replace its pair of trajectories in the speed accounting by $V(t)$ acting on $(x\pm Vx)/\sqrt{2(1\pm ca_x)}$, with squared weights $1\pm ca_x$. Constant transformations on either original path can first be removed without changing speed. The parallelogram identity preserves the sum of the two squared speeds. Keep all other tuples and their bounds as in section 2.

For clarity, put $q=ca_x$. The real endpoint overlaps of the replacement paths are $`q\pm(r'_x)^2/[4(1\pm q)]`$. Their weighted mean is $q$. The squared spherical angle $\phi(q)=\arccos^2 q$ has $\phi''\ge2/3$ and $\phi'\le-2$ in the interior, as derived in [the speed criterion](../Inside-Reuse/Principle.md). The resulting weighted mean squared length is at least $`\phi(q)+(r'_x)^4/[48(1-q^2)]`$. At $|q|=1$ the residual vanishes and the zero-weight term is omitted. The same integral triangle inequality then gives

```math
D\epsilon\ \ge\ 2M(1-c)+\frac1{48}\sum_{x\in\mathcal S}(r'_x)^4.
```

The two vectors $Wx-a_xx$ and $W^\dagger x-a_xx$ have norm $\sqrt{1-a_x^2}$. Removing their phase factors therefore gives the uniform bound

```math
r_x\le r'_x+2\sqrt{1-a_x^2}\,|1-e^{i\beta}|
\le (48D\epsilon)^{1/4}+2\sqrt{D\epsilon/M}=:\eta .
```

For a single label with angle $\theta>0$, define $`y=(Wx-\cos\theta\,x)/\sin\theta`$ and $g_k=\cos(k\theta)x+\sin(k\theta)y$. These unit vectors differ from the reference only inside $B_j(n)$. The exact one-step error is

```math
Wg_k-g_{k+1}=\frac{\sin(k\theta)}{\sin\theta}\,(W^2x-2\cos\theta\,Wx+x).
```

Its norm is at most $k r_x$ by the sine addition formula and unitarity. At $\theta=0$ take $g_k=x$, with zero error. Also $J^\dagger y=0$ from the first matrix, so $g_k$ has the desired clean projection.

For an arbitrary tuple form the product of its respective local $g_k$ vectors. Any such product can be prepared from $\Omega$ by unitaries in the disjoint $n$-balls. Conjugating these preparations by $W$ puts them inside disjoint $2n$-balls. Because $W\Omega=\Omega$, applying $W$ to the product gives the product of the separate images. The triangle inequality on unit tensor factors now bounds the one-step error by $k$ times the sum of the corresponding single-label residuals. Iteration and projection give, for $m$ labs,

```math
\frac{\left\|J^\dagger W^kJ-\bigotimes_jT_k(A_j)\right\|_F}{\sqrt D}
\le \min\left\{2,\binom{k}{2}m\eta\right\}.
```

At equality every residual is zero. The independent return law then follows for all times even though only the first two uses were charged. The estimate can be weak at large dimension or long times.

## 4. Two binary laboratories at separation greater than $4n$

Here a variance identity gives a tighter distance requirement. Use labels $i,j=0,1$ and index the two uses by $u=0,1$. At a time inside layer $\ell$, let $R_{ij,u}$ and $\mu_{ij,u}$ be the variance and mean of $H$ in the pure state $U(t)W^u|ij\rangle$. We claim

$$
R_{00,u}+R_{11,u}=R_{10,u}+R_{01,u}.
$$

Indeed the instantaneous state is $A_i(t)B_j(t)\Omega(t)$, where $\Omega(t)=U(t)\Omega$ and the preparation operators are obtained by conjugating localized input flips by $U(t)W^u$. Their forward gate cones lie within radii $un+\ell$ about the two ends. Count the whole current layer in these cones, even for partly executed gates. The disjoint instantaneous generators in that layer split into three groups. Those in the left cone depend after conjugation only on $i$, those in the right only on $j$, and the remainder on neither. In the variance of this sum only the covariance between the two end groups could depend jointly on $i,j$.

That covariance vanishes. Write $W=S(t)U(t)$. The reference obeys $\Omega(t)=S(t)^\dagger\Omega$. Push the two end groups, already conjugated by the input preparations, forward through $S(t)$ to the product $\Omega$. The unfinished gates in the current layer cannot enlarge the two cones because the whole layer has already been counted. The remaining $n-\ell$ layers expand each radius to at most $(u+1)n$. Those balls are disjoint. This proves the identity while allowing the middle gates to entangle and disentangle the reference.

Average the variances over the four inputs for fixed $u$. The identity gives $(R_{10,u}+R_{01,u})/2$. The total mixed spread squared also includes the variance of the eight means. Put $\bar\mu=\mathrm{tr}(\rho H)$. Dropping only the mean deviations from rows 00 and 11 gives the pointwise bound

```math
\mathrm{Var}_{\rho}(H)\ge
\frac18\sum_{x\in\{10,01\}}\sum_{u=0}^1
\left[R_{x,u}+\left(R_{x,u}+(\mu_{x,u}-\bar\mu)^2\right)\right].
```

The first term in brackets is squared projective speed. Its integrated square root is at least $\theta_x$ for each use because the ray endpoint overlap has modulus $a_x$. The parenthesis is the squared speed of the common-phase paths used in section 3. Apply the same pair substitution to these latter speeds only. Taking the integral triangle inequality as before gives

```math
L^2\ge\frac14\sum_{x\in\{10,01\}}
\left[\theta_x^2+\phi(ca_x)+\frac{(r'_x)^4}{48}\right]
\ge\frac{\arccos^2 a+\arccos^2 b}{2}.
```

This proves the sharp bound. The stability proof in section 3 now applies with $D=4$, $`\mathcal S=\{10,01\}`$ and $M=a+b>0$. The reference has zero unphased residual by construction. The last tensor step needs only the disjoint $2n$-balls, so the full return law and error estimate follow at this distance as well.

### A sharper boundary for disjoint gate layers

For these circuits $d\ge4n$ suffices for the two binary codes. There is also a more useful version for a particular device. Keep $d>2n$. Let $C_A,C_B$ be regions, each containing its clean site, within which its isolated output differs from the product blank. For example take the full $n$-balls, or use smaller regions when the output permits. If $\mathrm{dist}(C_A,C_B)\ge 2n$, then the same minimum and exact all-time return formula follow. Output radii at most $h$ suffice at $d\ge 2(n+h)$ subject to $d>2n$.

Indeed $W|ij\rangle$ is the product of the two isolated outputs on the fixed background, by disjointness at the first pulse. For the second use we may thus prepare these vectors by independent unitaries on $C_A,C_B$. It is the states at the start of each use that determine their subsequent speeds. No implementation of those extra preparations is charged. Start the two forward gate cones from these regions for either use. Before layer $\ell$ their distance is at least $2n-2(\ell-1)\ge2$. A single gate cannot touch both cones and the gates in the layer are disjoint. Thus the enlarged cones are disjoint even **after** the last layer. The argument pushing both groups of generators through the suffix uses these actual cones. It gives exactly the same variance identity. The one-step product argument for $g_k$ in section 3 can now be replaced with the [backward local basis](Centered.md), which needs only $d>2n$. This gives the same equality conclusion, with normalized error at most $`\min\{2,k(k+1)\eta\}`$ for the binary case.

The [boundary test](../../collection/Inside-Local/charge.txt) includes 32 circuits at $d=4n$. This sharpening uses the matching structure of a layer. The abstract support rule alone allows an overlap at equality.

### A test for any proposed faster pulse

For $`2n<d<4n`$ one can constrain what a counterexample must do. Let $`v=\sqrt{\mathrm{Var}_{\rho}H}`$ at each instant and set
$$
\Delta=\sum_{u=0}^1\left[R_{00,u}+R_{11,u}-R_{10,u}-R_{01,u}
+(\mu_{00,u}-\bar\mu)^2+(\mu_{11,u}-\bar\mu)^2\right].
$$
The sum of the single-input squared speeds on the right of the pointwise bound above, including its factor $1/8$, equals $v^2-\Delta/8$ even without separation. Divide by $v$ and integrate, defining zero contributions where $v=0$ since all these terms then vanish. For each speed $f$ use $(\int f)^2\le L\int f^2/v$. The pair substitution preserves its weighted sum of squares pointwise, so the same endpoint bounds give

```math
L^2\ge\frac14\sum_{x\in\{10,01\}}
\left[\theta_x^2+\phi(ca_x)+\frac{(r'_x)^4}{48}\right]
+\frac L8\int_0^\tau\frac{\Delta(t)}{v(t)}\,dt .
```

A faster device would therefore need a strictly negative weighted integral large enough to offset the excess over the independent cost.

A pointwise nonnegative sign cannot be assumed. In the [five-link circuit](../../collection/Inside-Local/charge.py), take endpoint mixing angles $\pi/4$ and reserve an interval of the first layer for the middle generator $\mathrm{diag}(0,1,1,0)$ alone. On use zero all means and variances vanish on this interval. On use one, 00 still has zero mean and variance, while each other input sees a Bernoulli half with mean $1/2$ and variance $1/4$. Thus $\bar\mu=3/16$ and $\Delta=-1/4+3(3/16)^2+(5/16)^2=-3/64$. This lowers the instantaneous expression. Adding full $2\pi$ phase turns makes the integral arbitrarily negative while increasing the total cost and leaving the endpoint unchanged. The sign alone is insufficient for optimality.

## 5. Scope

This optimum and the [unrestricted joint optimum](../Inside-Reuse/Composite.md) describe different accessible interactions. Here separated laboratories can attain their own optima simultaneously. A joint saturated law on the same clean code would instead require a signal by the second pulse when two changing modes are present. The [timing theorem](../Inside-Reuse/Travel.md) excludes it already for separations greater than $2n$. The argument here does not decide the optimal cost throughout the intermediate range $`2n<d<4n`$. It also does not charge preparation, supply a physical clock scale, or select the graph.
