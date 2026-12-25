# When do uncalibrated switches reveal qubits?

**R166 · A test at zero time, followed by a measurement of hidden correlations**

[Overview](README.md) · [Checks](Checks.md) · [Replay](calibration.py) · [Results](calibration.txt)

Suppose the switches have names but no known matrix, strength, site or direction. Even the number of levels is unknown. Can a comparison that discards the phase tell whether these switches act as independent spin-one-half controls?

**Yes, within a specified finite quantum model.** First close the switch differences under brackets at the origin of time. Split this algebra into its smallest independent noncommuting parts. In each part test whether a fourth moment reaches its lower bound. When every part passes and the centre vanishes, each part has exactly three directions. They give the Pauli axes of one qubit. The number of such parts counts the visible qubits, with an arbitrary common multiplicity still possible.

Once those axes are identified, the same data separate the drift into contributions from individual nonidentity visible Pauli strings. They determine how strongly each one couples to the multiplicity, including correlations between strings of the same parity. One additional calibrated setting can recover every signed mean and the **whole covariance matrix**, including correlations between odd and even terms. Its rank gives a lower bound on the number of hidden levels.

## 1. Which data and which algebra?

Use the full trace experiment of [Visible](Visible.md) and the accompanying R165 study. A finite but unknown carrier has dimension $D$. A constant Hermitian drift $K$ and a finite list of fixed switch additions $A_j$ give settings $K+A_j$, with $A_0=0$. We have common time units, reproducible additive switching and ideal values of

$$
p=|\tau(e^{iTK}U)|^2,\qquad \tau=\mathrm{Tr}/D
$$

for forward histories $U$ of total duration $T$, compared with a baseline of the same duration. The full trace includes all active levels. This assumption can cost an entangled reference. The [two-sign experiment](Exchange.md) uses different resources and assumes the qubit factors at the outset.

Put $\mathcal V=\mathrm{End}(\mathbb C^D)$, $L_X(Q)=[X,Q]$ and $`\theta=\mathrm{Tr}_{\mathcal V}/D^2`$. Write $A_j^\circ=A_j-\tau(A_j)I$. We use **Hermitian** generators and real bracket $`\{X,Y\}=-i[X,Y]`$, equivalent to the skew-Hermitian convention in Visible. The algebra here is

```math
\mathfrak a=\mathrm{Lie}_{\mathbb R}\{A_j^\circ\}
```

at time zero. The larger moving algebra of Visible also uses $e^{isK}A_j^\circ e^{-isK}$ for all $s$. A drift coupling two register sites can enlarge that algebra. We keep the two questions separate.

### What a trace word measures

Conjugation by $V$ has normalized superoperator trace $|\tau(V)|^2$, by expanding on matrix units. Insert disjoint holds with independent small widths $u_k$ at ordered start times $s_k$, using baseline otherwise. Each width derivative at zero inserts $-iL_{A_{j_k}(s_k)}$, where $A_j(s)=e^{isK}A_j^\circ e^{-isK}$. Thus

```math
\left.\partial_{u_1}\cdots\partial_{u_r}p\right|_{u=0}
=(-i)^r\theta\big(L_{A_{j_r}(s_r)}\cdots L_{A_{j_1}(s_1)}\big).
```

The start variables extend analytically from the ordered open region. Taking them all to zero gives static words. Their separate first derivatives also give insertions $L_{i[K,A_j^\circ]}$. This is ideal analytic access, with no finite precision guarantee.

For traceless Hermitian $X,Y$, expanding left and right multiplication gives

```math
h(X,Y)=\tau(XY)=\tfrac12\theta(L_X L_Y),\qquad
L_{\{X,Y\}}=-i[L_X,L_Y].
```

Thus one can keep a list of linearly independent switch polynomials, test every new bracket against the list by its squared residual in $h$, and add it if that residual is positive. Once the list closes under brackets it spans $\mathfrak a$. Growth terminates because $D$ is finite. No numerical value of $D$ enters this stopping test. The coordinates of every original switch in the resulting orthonormal basis are measured, up to its invisible scalar.

### Separating the parts

Find the centre by solving the linear equations $`\{X,Y\}=0`$ for all basis elements $Y$. For the criterion below require zero centre and a nonempty algebra. A nonzero commuting direction already rules out equality of the *whole* static algebra with a sum of full local Pauli algebras. A restricted set of switches on actual qubits can fail this criterion.

The inner product $h$ is invariant, so the orthogonal complement of an ideal is an ideal, and the two commute. An abelian ideal would be central. Splitting until no further nonzero proper ideal remains therefore gives nonabelian simple ideals. These are intrinsic. A minimal ideal that brackets nontrivially with a summand has a nonzero intersection with it and must equal it. A minimal ideal commuting with them all would be central.

One algorithm solves for $h$-self-adjoint linear maps commuting with every adjoint action $`Y\mapsto\{X,Y\}`$. Their eigenspaces are ideals. If a proper ideal exists its orthogonal projection is such a nonscalar map. Split at a nonscalar solution and repeat on each summand. This needs only the measured structure constants.

## 2. A fourth moment forces three directions

For each traceless Hermitian $X$ in a single ideal define

$$
\Delta(X)=\theta(L_X^4)-2\theta(L_X^2)^2.
$$

The eigenvalues of $L_X$ are all ordered differences of eigenvalues of $X$. Averaging their squares and fourth powers gives $2h(X,X)$ and $2\tau(X^4)+6h(X,X)^2$ respectively. Consequently

```math
\boxed{\Delta(X)=2\|X^2-h(X,X)I\|_2^2\ge0,\qquad
\|M\|_2^2=\tau(M^\dagger M).}
```

**Criterion.** For a nonempty centre-free static algebra, $\Delta(X)=0$ throughout **each minimal nonzero ideal separately** if and only if, in some unitary coordinates,

```math
\mathcal H=(\mathbb C^2)^{\otimes n}\otimes\mathbb C^m,\qquad
\mathfrak a=\bigoplus_{j=1}^n
\mathrm{span}_{\mathbb R}\{X_j,Y_j,Z_j\}\otimes I_m
```

with the ordinary single-site Pauli axes. The dimension $D=2^n m$ and the integers $n,m$ need not be specified before the test. Only $n$ follows from this test.

**Proof.** Suppose one ideal passes. Polarizing the scalar-square identity gives

$$
AB+BA=2h(A,B)I
$$

within that ideal. Choose two orthonormal directions $A,B$, possible since the ideal is nonabelian. Both square to $I$ and they anticommute. Their bracket supplies $`C=-iAB=\{A,B\}/2`$ in the ideal. It is Hermitian, squares to $I$ and is orthogonal to both. These three obey the Pauli multiplication rules. A fourth vector orthogonal to the three would anticommute with all of them. Anticommuting with $A$ and $B$ makes it commute with $AB$, hence with $C$. Since $C$ is invertible the fourth vector vanishes. This proves dimension three without assuming it.

To split off the first factor, diagonalize $C$. Its two eigenspaces are interchanged unitarily by $A$. Choose a basis on the positive side and its image under $A$ on the negative side. Then $C=Z\otimes I$, $A=X\otimes I$ and $B=Y\otimes I$. A matrix commuting with the triple has zero off-diagonal blocks and equal diagonal blocks. Every other ideal therefore acts on the remaining factor. Repeat until only the multiplicity remains. Conversely every direction within a single Pauli ideal squares to its squared norm times identity. This proves both implications.

The tensor identification is relative to the observable operations. [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) give the broader algebraic background. Here the input is a family of trace comparisons and the criterion tests a particular representation. Axes within each ideal can be rotated with a consistent handedness. Ordering the ideals is a choice. Neither choice places a site in physical space.

### How many directions must be tested?

For an ideal of dimension $r$, test the basis and its pairwise sums, $r(r+1)/2$ directions. These tests give all the polarization identities. Testing basis vectors alone can fail. Four pairwise anticommuting Pauli strings can generate a ten-dimensional algebra with a basis of involutions. Sums of commuting basis elements then violate the test.

A shorter exact test uses **one generic linear combination per ideal**. For any fixed device choose coefficients from a joint density in each ideal. A nonzero polynomial $\Delta$ has a zero set of measure zero, as follows by induction on the number of variables using the univariate root bound. Thus with probability one every failing ideal is detected. This is a statement about an exact real draw and exact measurements on a fixed device. The deterministic basis-and-sums test avoids that qualification.

The test must be within ideals. Two commuting qubit axes $X_1,X_2$ generally fail it in combination because $(X_1+X_2)^2=2I+2X_1X_2$. Also a three-dimensional algebra by itself is insufficient. The spin-one generator $\mathrm{diag}(1,0,-1)$ fails the scalar-square test.

## 3. A finite-time meaning of equality

For nonzero centred $X$, write $v=h(X,X)$ and $a=|t|\sqrt v$. On the interval $`0<a\le\pi/2`$,

$$
\boxed{|\tau(e^{-itX})|^2\ge\cos^2 a.}
$$

Equality at **any one** such time is equivalent to $\Delta(X)=0$. This is the trace-state form of a quantum speed limit. For background on orthogonalization and saturation see [Levitin and Toffoli](https://arxiv.org/abs/0905.3417).

To prove the whole interval, the function $f(z)=\cos\sqrt z$ is strictly convex on $[0,\pi^2]$. Its second derivative for $x=\sqrt z>0$ is $(\sin x-x\cos x)/(4x^3)$, positive there since the numerator starts at zero and has derivative $x\sin x$. Its tangent at $a^2$ also lies strictly below $f$ beyond $\pi^2$, since it is decreasing and already below $-1$ at $\pi^2$. Hence for every $z\ge0$,

$$
\cos\sqrt z\ge\cos a-\frac{\sin a}{2a}(z-a^2)
$$

with equality only at $z=a^2$. Average over $z=t^2\lambda^2$ for eigenvalues $\lambda$ of $X$. The linear correction vanishes, giving $`\mathrm{Re}\,\tau(e^{-itX})\ge\cos a\ge0`$. Equality of squared magnitudes requires every $\lambda^2=v$. Centering then puts equal weight on the two signs, which also suffices for equality. At zero time every generator agrees.

A bracket polynomial $X$ is a **calculated generator**. Its exponential trace can be defined from the moments by the entire series $\theta(e^{-itL_X})$. This provides no physical gate for $X$. Even a raw constant hold compares $e^{itK}e^{-it(K+A)}$, which reduces to the exponential of the switch addition when $K$ and $A$ commute. Interpreting the bound as a direct measurement at one time requires access to the intended relative operation.

## 4. Isolating individual terms despite hidden multiplicity

Use the notation of [Leakage](Leakage.md). Put $d=2^n$, $D=dm$, $\widehat a=a\otimes I_m$ and expand the Hermitian drift as

$$
K=I_d\otimes B_I+\sum_{P\ne I}P\otimes B_P,\qquad
\mu_P=\tau_m(B_P),\qquad \tau_m=\mathrm{Tr}/m.
$$

Each $B_P$ is Hermitian. The previous steps identify visible axes. They do not supply a basis on the multiplicity. We will isolate the **derivation** $M_P=L_{P\otimes B_P}$ in trace words, for every nonidentity visible Pauli string $P$.

A reconstructed axis is a Lie polynomial in switch differences. Replacing all letters of that polynomial by their values at a common time $s$ conjugates the whole axis by $e^{isK}$. Differentiate at zero to obtain $L_{i[K,\widehat a]}$. Products of these expressions are available by separate start derivatives.

For a single-site Pauli $a$ define the action on derivations

$$
\mathcal D_a(M)=[L_{\widehat a},M],\qquad
\mathcal D_a(L_Y)=L_{[\widehat a,Y]} .
$$

At each site $j$ define

$$
\mathcal P_j=\tfrac18\sum_{a=X_j,Y_j,Z_j}\mathcal D_a^2,\qquad
\mathcal R_{j,I}=1-\mathcal P_j,\qquad
\mathcal R_{j,b}=\mathcal P_j-\tfrac14\mathcal D_b^2
$$

for a nonidentity letter $b$ at that site. The first map keeps every occupied letter. The last keeps just $b$ since double commutation by $b$ is zero on $b,I$ and four on either other Pauli. These are polynomials in brackets acting on **derivations**. In contrast, the commutant projection below acts on active matrices.

Choose an occupied site of $P$ and a local $a$ anticommuting with its letter. Then

```math
\boxed{M_P=\frac14\left(\prod_j\mathcal R_{j,P_j}\right)
 i\mathcal D_a\!\left(L_{i[K,\widehat a]}\right).}
```

Indeed $i[\widehat a,i[K,\widehat a]]=[\widehat a,[\widehat a,K]]$ contributes four times the desired term. The letter selectors remove every other term. This construction uses no isolated baseline generator and gives no analogous formula for $I_d\otimes B_I$.

### Size, squared mean and hidden variance

Let $E$ be the projection onto the commutant of the visible axes,

$$
E=\prod_j\left(1-\tfrac18\sum_{a=X_j,Y_j,Z_j}L_{\widehat a}^2\right).
$$

It keeps $I_d\otimes H$ and removes every nonidentity visible string. Two readings give

$$
q_P=\tfrac12\theta(M_P^2)=\tau_m(B_P^2),\qquad
v_P=\tfrac{d^2}{2}\theta(E M_P^2 E)=q_P-\mu_P^2.
$$

The first identity uses the tracelessness of $P\otimes B_P$. For the second, $M_P(I_d\otimes H)=P\otimes[B_P,H]$. Taking its mean squared norm over the input space of $E$ averages all squared gaps of $B_P$. The factor $d^2$ divides by the relative rank $1/d^2$ of $E$. Thus $q_P-v_P$ gives $\mu_P^2$ even if $B_P$ is far from scalar. The sum $\sum_{P\ne I}v_P=-C''(0)/4$ is precisely the total interaction strength in [Leakage, Section 3](Leakage.md#3-exact-interaction-strength). Here we can assign that sum to individual strings.

## 5. Correlations without observing a hidden basis

Throughout Sections 5 and 6 the means and covariance matrix concern only nonidentity visible strings $P,Q\ne I_d$. An additional independent hidden-only drift can change the mean and variance of $B_I$ without changing the comparisons. Define the real covariance matrix

$$
\Gamma_{PQ}=\tau_m(B_P B_Q)-\mu_P\mu_Q.
$$

It is the Gram matrix of the traceless parts of the $B_P$. The matrices need not commute. Cyclicity makes the entries real and symmetric.

Write $J_B(H)=BH+HB$ and $L_B(H)=[B,H]$ on hidden matrices, with normalized superoperator trace $`\theta_m=\mathrm{Tr}_{\mathrm{End}(\mathbb C^m)}/m^2`$. Direct expansion of left and right multiplication gives

$$
\theta_m(J_B)=2\tau_m(B),\qquad
\tfrac12\theta_m(L_B L_C)=\tau_m(BC)-\tau_m(B)\tau_m(C),
$$

$$
\tfrac12\theta_m(J_B J_C)=\tau_m(BC)+\tau_m(B)\tau_m(C).
$$

We can obtain these hidden traces inside the visible experiment. For a visible input string $A$, write $PA=\zeta A'$ with known phase $\zeta$. Then

```math
M_P(A\otimes H)=\zeta A'\otimes
\begin{cases}
 L_{B_P}(H)& PA=AP,\\
 J_{B_P}(H)& PA=-AP.
\end{cases}
```

The visible operators $L_{\widehat a}$ generate every matrix unit between visible strings with the same support, tensored with identity on hidden matrices. Locally the traceless projector is $\Pi=\sum_a L_a^2/8$ and the unit mapping $a$ to $b$ is $\delta_{ab}\Pi-L_a L_b/4$ on normalized Pauli letters. The identity projector is $1-\Pi$. Tensor these local choices.

Consequently, for a path of entries returning to the same visible support, insert such units between steps and from final output back to initial input. The visible matrix trace of the resulting selected path is one after the phases are divided out. The hidden maps multiply in order. Multiplying the measured $\theta$ by $d^2$ therefore gives their $\theta_m$. Each occurrence of a hidden map below denotes this scalar path calculation. No hidden gate or knowledge of $m$ is required.

**One-step paths.** Start with every visible site occupied and differ from $P$ at every site it occupies. The output still has full support. For odd support size this reads $J_{B_P}$, so $\mu_P$ is signed. For even support size it reads $L_{B_P}$. Concatenating any two such paths gives

```math
\Gamma_{PQ}=
\begin{cases}
\tfrac12\theta_m(J_{B_P}J_{B_Q})-2\mu_P\mu_Q
   & P,Q\ \text{odd},\\
\tfrac12\theta_m(L_{B_P}L_{B_Q})
   & P,Q\ \text{even}.
\end{cases}
```

These statements include **disjoint** visible supports. For two even strings sharing site $j$, one can also choose a full input agreeing at $j$ and differing on every other occupied site of the term. This drops $j$ and reads $J_{B_P}$. A reverse step for $Q$ restores $j$ and reads $J_{B_Q}$. Divide out the phases as before. The difference between the two half-traces gives $2\mu_P\mu_Q$.

Let $r_o,r_e$ be the ranks of the odd and even covariance blocks. The real space of traceless Hermitian hidden matrices has dimension $m^2-1$, hence

$$
m\ge \left\lceil\sqrt{1+\max(r_o,r_e)}\right\rceil .
$$

This bound uses correlations, even when every interaction is weak. Exact rank can be unstable under small errors.

## 6. A second baseline fixes the missing signs and mixed correlations

There is a genuine obstruction. Complex conjugation in a product basis followed by $Y$ at every visible site is an antiunitary $J$. The change $K\mapsto -JKJ^{-1}$ preserves the centred one-site control additions, takes $B_P$ to $`(-1)^{|\mathrm{supp}\,P|+1}\overline{B_P}`$ and conjugates the trace comparison. Every even mean and every odd-even covariance changes sign. The phase-free observations remain equal.

Now assume a **new resource**. Repeat the complete experiment after shifting both baselines by the known fixed even pattern $\sum_T c_T T\otimes I_m$ in the same identified frames, with the same switch additions. No such physical setting is implied by the Lie reconstruction. The new coefficient is $B_P'=B_P+c_P I_m$. A tagged term has signed mean

$$
\mu_P=(q_P'-q_P-c_P^2)/(2c_P).
$$

The following calculation covers both tagged and untagged even terms. Suppose the union of the nonzero tag supports touches at least $n-1$ sites. For each even $P$ choose a tagged $T$ meeting it, taking $T=P$ whenever $c_P\ne0$. A choice exists because every nonidentity even string occupies at least two sites.

Write $J_P=J_{B_P}$ here, $`J'_P=J_P+2c_P\,1`$. Take $Z$ to be the identity map or $J_{B_Q}$ for any odd $Q$. The two-edge drop and return of Section 5, with an optional odd full-support step, gives the difference of readings

```math
b_Z=\theta_m(Z J'_P J'_T)-\theta_m(Z J_P J_T).
```

The chosen $Z$ is unchanged by the tag. Expanding and subtracting gives

```math
\theta_m(Z J_P)=
\begin{cases}
 b_Z/(2c_T) & c_P=0,\\
 (b_Z-4c_P^2\theta_m(Z))/(4c_P) & T=P.
\end{cases}
```

The identity choice returns $2\mu_P$. The odd choice returns $2\Gamma_{PQ}+4\mu_P\mu_Q$. Thus **every signed mean and every mixed covariance** for these nonidentity strings follows with no division by an unknown coefficient. A vanished baseline term or exact cancellation under the tag causes no exception. The stronger dimension bound is now

```math
m\ge\left\lceil\sqrt{1+\mathrm{rank}\,\Gamma}\right\rceil .
```

The coverage condition is necessary for a universal guarantee of all signed means in this class of tags. If two sites are untouched, put one nonzero pair drift on just those sites and take the multiplicity trivial. All switch additions are sums of one-site terms up to scalars. Both experiments factor across those two sites and the rest. Spin reversal on the isolated pair changes its sign and leaves both squared trace comparisons unchanged. For $n=1$ there are no even terms to tag.

## 7. What remains unmeasured

The covariance gives inner products of hidden coefficients. It does not by itself determine their matrix products, their commutation rules or the hidden-only drift. An independent extra factor can still multiply every hidden dimension without changing the normalized trace readings. No inference of spatial geometry or particle species follows solely from finding Pauli triples.

Run the [replay](calibration.py) with Python 3.10 or later and NumPy, leaving assertions enabled. It tests an unknown basis, a higher-spin representation, a centre, a larger algebra whose basis alone passes, the speed inequality and the individual drift projections. With two visible sites the constructed examples have hidden dimensions three and four. Both examples give separate covariance ranks six and eight, hence $m\ge3$. After the tag the combined ranks are eight and fourteen. The second example now forces $m\ge4$. The exact bounds and inputs can be inspected in the [results](calibration.txt). These are mathematical examples with simulated matrices and no laboratory observations.
