# The clock can be built from small parts

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Relay construction](Relay.md) · [Lower bound](Paths.md) · [Numerical checks](wall.py) · [Transcript](wall.txt)

The first [sensor](Spin.md) allowed one site to hold arbitrarily many levels. Breaking that site into small parts and coupling the signal to every clock hop could charge the signal qubit more than its incident strength budget. Slowing those hops gave a quadratic cost. Here we remove that cost. Let a freely hopping clock see a **slope** controlled by a single qubit. A slope can be assembled from many small contributions whose strengths sum to a constant.

## 1. Result and limits

Take the same two signal bands and reading window as in [Relay](Relay.md). Fix $0<\delta\le1/8$. Each term in a time-independent Hamiltonian touches at most four sites. Each site has dimension at most three. The sum of the norms of terms touching any one site is at most $J$. Only the term $d(J/3)Z_S$ at one signal qubit changes. The reader measures a single distant flag. For $D\ge2$, the optimal worst-case time order is still

$$
 \boxed{JT=\Theta_\delta(D+\log(1/\epsilon)).}
$$

The lower bound already holds in the larger class in Relay. We prove the upper bound by replacing its sensor. All sites are qubits except for the traveling line's three-state sites. The **number** of weak interactions at the signal qubit grows. The signal term has growing rank on the occupied space. Bounded incident strength, bounded degree and bounded rank are distinct assumptions.

## 2. The clock Hamiltonian

Use odd $n$, $a=3/10$, $c=1/20000$, time variable $\tau=Jt/3$. In the symmetric representation of $n$ auxiliary spins let $L=\sum_j X_j/n$ and $M=\sum_j Z_j/n$. Both have norm one. In the normalized weight basis $|j\rangle$, $M$ has entries $1-2j/n$, and $L$ has hops $\sqrt{j(n+1-j)}/n$. The dimensionless sensor is

$$
 H(c)=H_0+cV,\qquad H_0=X_S+d Z_S,\qquad V=aL+Z_S M.
$$

Products between distinct registers suppress tensor identities. The physical Hamiltonian is $(J/3)H(c)$. Start at weight zero with the signal in the positive $Z$ state. Define $T_s=3\pi n/(2acJ)$. We will use the entire interval $7T_s/8\le t\le9T_s/8$.

The **physical** clock uses $n$ qubits in the legal subspace $|1^j0^{n-j}\rangle$. The operator $M$ is the same average of the physical $Z$ operators. To implement $L$, at position $j$ flip bit $j$ conditional on the left neighbor being one and the right neighbor being zero. Fix the virtual end bits to one on the left and zero on the right. Multiply by the hop above. Exactly the two neighboring hops, or just one at an endpoint, are enabled on a legal word. The subspace is invariant. Bit $(n+1)/2$ tells which half the clock occupies. The auxiliary symmetric representation is only for analysis. No transformation between encodings is performed during the experiment.

The signal qubit sees total strength at most $J(1+9/8+c)/3$. Each clock bit touches at most three hops with strengths bounded by $Jac/3$ each, one weak slope term of norm $Jc/(3n)$ and possibly the relay's sampling hop. The latter has norm at most $\pi(n+1)/(8T_s)$. All budgets hold. On the invariant clock space the norm is at most $J(1+9/8+1.3c)/3$ by the triangle inequality. The full many-site norm outside that space need not obey this last bound.

## 3. Isolate the two signal branches exactly

Set $\omega=\sqrt{1+d^2}$ and $v=d/\omega$. Let $P_\sigma$ be the two spectral projections of $H_0$, $\sigma=\pm1$. Compressed to a branch, $Z_S$ acts as $\sigma v$, so the linear approximation to the clock generator is $aL+\sigma v M$. We must control the error for times proportional to $n/c$. A direct first-order approximation in vector norm would not suffice.

Introduce a complex parameter $z$ in $H(z)=H_0+zV$. On $|z|\le 2c$ take the spectral projection $P(z)$ around $+\omega$ on a circle of radius $1/2$, using the contour integral of $(\zeta I-H(z))^{-1}$. The unperturbed resolvent there has norm at most two. Since $`\|V\|\le1.3`$, the Neumann series gives

```math
 \|P(z)-P_+\|\le\frac{2.6|z|}{1-2.6|z|}\le3|z|.
```

Define $S(z)=P(z)P_++(I-P(z))P_-$. Then
$S-I=(P(z)-P_+)(P_+-P_-)$, so $`\|S-I\|\le3|z|`$. It is invertible and sends each original branch to the corresponding invariant subspace. Consequently $B(z)=S^{-1}H(z)S$ is block diagonal with respect to $P_\pm$. These are elementary spectral projection identities. For a complex parameter the projections need not be orthogonal.

On branch $\sigma$ write $P=P_\sigma$, $D=PSP$ restricted to that branch. The identity $H(z)S=SB(z)$ gives

$$
 B_\sigma(z)=\sigma\omega I+z PVP+R_\sigma(z),\qquad
 R_\sigma(z)=zD^{-1}P\big[V(S-I)-(S-I)P V\big]P.
$$

Indeed $DB_\sigma=\sigma\omega D+zPVSP$. Thus
$`\|R_\sigma(z)\|\le |z|(1-3|z|)^{-1}(2\cdot 1.3)(3|z|)\le8|z|^2`$.

Every Taylor coefficient of order $j$ in $S,S^{-1}$ and $R_\sigma$ is a sum of signal matrices times words of length at most $j$ in $L,M$. The contour expansion inserts one $V$ per order, the zero-order projections act only on the signal, and series products and inverses at an invertible constant preserve the degree bound. No commutation of $L,M$ is used.

## 4. Why the neglected terms cannot turn a good record into a bad one

For each sign put

$$
 K_\sigma=\sigma\omega I+c(aL+\sigma v M),\qquad
 U_\sigma^0=e^{-i\tau K_\sigma}.
$$

Here $c$ is **fixed** during the next Taylor expansion. Let $\iota_\sigma$ embed a clock vector into branch $\sigma$ using a fixed signal eigenvector. On the full space define

$$
 F_\sigma(z)=S(z)\iota_\sigma e^{-i\tau(K_\sigma+R_\sigma(z))}
               \iota_\sigma^\dagger S(z)^{-1}
               (I_S\otimes U_\sigma^{0\dagger}).
$$

At $z=c$ the exact propagator is the sum of $F_\sigma(c)(I_S\otimes U_\sigma^0)$ over the two signs. For $|z|\le2c$,

```math
 \|F_\sigma(z)\|\le 2e^{32c^2\tau}\le 2e^{0.010 n}.
```

This follows by passing to the interaction picture for the fixed Hermitian $K_\sigma$ and bounding the ordered exponential by the series of its norms. Use $`\|S\|\|S^{-1}\|<2`$ and $\tau\le9\pi n/(16ac)$.

Crucially, the order-$`j`$ coefficient of $F_\sigma$ has **weight bandwidth at most $j$**. Here is the detail. Insert $U_\sigma^{0\dagger}U_\sigma^0$ between the perturbed exponential and the remaining inverse change of basis. The exponential times $U_\sigma^{0\dagger}$ has a Dyson series of products of time-rotated $R_\sigma$ coefficients. The remaining factor uses $S^{-1}$ conjugated on the clock by $U_\sigma^0$. Conjugation by any unperturbed rotation sends each of $L,M$ to a linear combination of $L,M,\sum_j Y_j/n$, since it is the same one-spin rotation on each auxiliary spin. Every factor moves the weight by at most one. At Taylor order $j$ each product contains at most $j$ such factors in total, including the factors from $S$ and its inverse. This proves the bandwidth assertion. In particular we never bound a long sequence of spin flips by treating the two generators as commuting.

Truncate each $F_\sigma(c)$ at degree $\lfloor n/8\rfloor$ in $z$. Cauchy's estimate on $|z|=2c$ bounds the discarded norm by $4e^{-(\log(2)/8-0.010)n}$ and the retained norm by $4e^{0.010n}$. The retained operator moves the clock by at most $n/8$ labels.

## 5. A finite angular margin

The linear clock evolution distributes the weight as a binomial with single-spin flip probability

```math
 p=\frac{a^2}{a^2+v^2}
    \sin^2\!\left(\frac{\tau c}{n}\sqrt{a^2+v^2}\right)
```

for either branch. In the low band $v^2\le1/65$. Over the stated interval the angle differs from $\pi/2$ by less than $0.35$, using
$7\pi/16\le\text{angle}\le(9\pi/16)\sqrt{1+100/(9\cdot65)}$. Hence $p\ge (1-0.35^2/2)^2/(1+100/(9\cdot65))>3/4$. In the high band $v^2\ge49/113$, giving $p\le0.09/(0.09+49/113)<1/4$.

Thus **lower** clock weights now indicate **higher** signal. Use the complement of the middle bit as the gate condition in [Relay](Relay.md). A bad answer after the retained operator acts requires at least $3n/8$ errors in the linearly rotated state before it acts. The norm of that tail is bounded by the square root of $(1.25/2^{3/8})^n$, by taking the expectation of two to the number of errors. Combining the two branches by the triangle inequality bounds the wrong amplitude by

$$
 8e^{-(\log(2)/8-0.010)n}
 +8e^{-[(3/16)\log 2-(1/2)\log(1.25)-0.010]n}
 \le16e^{-0.008n}.
$$

The binomial law is used for the ideal linear rotation only. The estimate covers the true entangled evolution. The two branches are never added as classical probabilities.

## 6. Send it to the reader

The comparison in Relay uses the good sensor estimate only for $|t-T_s|\le T_s/8$. Our circuit has exactly that guarantee. Use the same traveling line, with peak time $T=2T_s$ and the same $k=D-2$ delay. Its sampling term touches just the middle clock bit and the two adjacent line sites, plus the flag if $k=0$. The changed term touches only $S$. A slope term connects $S$ directly to the middle bit. There is no common term connecting $S$ directly to the traveling line. Thus the overlap distance is $D$. The full error estimate becomes

$$
 [2\sin^{3/4}(\pi/8)]^n
 +\frac{\pi(n+1)}{2}
 \left(16e^{-0.008n}+\sqrt2 e^{-(n-1)\pi^2/1024}\right).
$$

Each base decays exponentially in $n$, and $JT=3\pi n/(ac)$. Taking an odd $n\ge8(D-2)$ sufficiently large for the required error proves the result. The read window is $[3T/4,T]$ for the complete device. The clock's good window occurs earlier, when the traveling register samples it.

The [calculation](wall.py) checks the legal subspace against direct bit flips, compares the exact and linearized generators, tests the full flag in small instances and evaluates the conservative resource bound. The proof uses increasingly many weak couplings to one signal qubit. The [marked particle construction](Flow.md) attains the same time order with at most three terms incident at any site.
