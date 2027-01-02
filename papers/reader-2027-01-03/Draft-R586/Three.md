# Three readings test whether a free law is actually present

**Bounded Observer R586 · Exact test for a finite quantum apparatus**  
[Numerical check](three.py) · [Output](three.txt) · [Ring identities](Three.lean) · [Log](Three-log.txt) · [Hidden preparations](Hidden.md)

A switch can display a sum of five frequencies for two very different reasons. Every specimen could contain all five modes. Or each specimen could have just one active mode, selected from a list. Every one- and two-reading probability can coincide. An intervening measurement can expose the difference.

We give a necessary and sufficient test for a **common scalar anticommutator law** on the moving questions themselves. It determines when a quadratic generator describes every observed question, up to a commuting remainder. It does not decide whether an arbitrary system has some representation by free particles. In particular, a failure can come from an ordinary classical mixture of sectors.

## 1. One switch and one interruption

Assume finite-dimensional complex quantum mechanics, a fixed drift $H$, reproducible binary Lüders measurements and a reproducible *faithful* initial state $\rho$. Full rank matters. No dimension bound, tracial state, equilibrium, isolated energy lines, subsystem assignment, stationarity or pre-existing metric is required. As usual an exact procedure counts settings and uses ideal probabilities. It does not infer exact identities from a finite number of noisy observations.

Take Hermitian signs $A,B$ in the Heisenberg picture. For a measured sign $A$ retaining its outcome as a multiplier acts on a later effect by $J_A(D)=(AD+DA)/2$. Forgetting its outcome acts by $P_A(D)=(D+ADA)/2$. These follow by expanding the two projectors. Define

$$
 C=J_A(B),\qquad g(A,B)=\mathrm{tr}(\rho C).
$$

Two readings give $g$ as their mean product. Suppose that the same Heisenberg operator $A$ can be read again after $B$. Make the three readings and multiply just the first and last outcomes. The mean is

$$
 h(A,B,A)=\mathrm{tr}(\rho J_A P_B A)=\mathrm{tr}(\rho C^2).
$$

Indeed $P_B A=BC$ and $C$ commutes with both signs. The [ring calculation](Three.lean) checks the identity after clearing denominators. Therefore

$$
 \boxed{h(A,B,A)-g(A,B)^2=\mathrm{tr}\rho(C-gI)^2\ge0.}
$$

The difference vanishes exactly when $AB+BA=2gI$. A measurement of the earlier operator later in time is justified in section 2. Applying the same button later without accounting for the drift need not work.

There is a direct meaning. With $P_s=(I+sA)/2$, $P_sBP_s=sP_s C$. In the scalar case the chance of reading $b$ after $s$ is $(1+bsg)/2$ whatever state was retained inside the eigenspace. This holds even with a correlated spectator if we condition on the ordinary preceding outcomes and apply only these ideal readings. With the scalar law for every pair, the transition probabilities predict arbitrary sequences of these signs once the first means are given. They do not prescribe the outputs of more general coherent interventions.

## 2. How to test an entire motion from positive times

Allow several labelled signs $Q_i$. The data $g(A,B)$ for any two translates are the Gram matrix for the real inner product $\mathrm{tr}\rho(AB+BA)/2$. Positivity and nondegeneracy follow from full rank. For a nonstationary preparation measure at both **absolute** times. Order them chronologically, using symmetry of $g$. Choose two positive delays $u,v$ with irrational ratio. At depth $k$ take all labels at all times $au+bv$ for integers $a,b\ge0$, $a+b\le k$.

Stop the first time two successive Gram ranks agree. This must occur in finite dimension. The earlier span is invariant under the two forward shifts. Both are injective and hence onto on that span, even though they need not preserve this state-weighted inner product. The group of integer combinations of the two delays is dense on the line. Continuity and finite-dimensional closedness give the entire orbit. With one delay the same proof gives only the sampled clock.

Choose a basis of actual readings from the earlier list. For each ordered-in-time pair $A,B$ in that basis choose a jointly translated copy of the basis strictly later than $B$, denoted $D_j$. It remains a basis. Solve $A=\sum c_j D_j$ using just the measured Gram entries. Since the final slot of $h(A,B,D)$ is linear in $D$, the measured sum $\sum c_j h(A,B,D_j)$ implements the desired return. Only probabilities are combined, with no reversed time, extra pointer, or physical implementation of signed weights.

**Conclusion.** A pass on all basis pairs is necessary and sufficient for the scalar law on the full orbit by bilinearity. An arbitrary number of settings can be needed. Each uses at most three reads. [R397](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R397/Order.md) used the finite-span idea to check centrality of a different lifted family with commuting input questions, tracial preparation and up to six readings. Our scalar condition on the original questions is different and excludes mixtures R397 can permit. For related temporal measurement work see [Budroni et al.](https://arxiv.org/abs/1302.6223) and [Das et al.](https://arxiv.org/abs/2110.01041).

## 3. What actually follows from a pass

Choose an orthonormal basis $\gamma_a$ of the resulting real space of dimension $r$. Then $`\{\gamma_a,\gamma_b\}=2\delta_{ab}I`$. The inner product is now fixed by the operators alone. Any state assigns the same value. Evolution acts by a real orthogonal group $R(t)$, determined in these coordinates by the images of the basis. The two calibrated shifts fix the continuous group uniquely by density, including its skew generator $K$, using the convention $\dot\gamma_a=\sum_b K_{ab}\gamma_b$.

In units $\hbar=1$ define

$$
 H_{\rm vis}=\frac i4\sum_{a,b} K_{ab}\gamma_a\gamma_b .
$$

The identity $[\gamma_a\gamma_b,\gamma_c]=2(\delta_{bc}\gamma_a-\delta_{ac}\gamma_b)$ gives $i[H_{\rm vis},\gamma_c]=\sum_b K_{cb}\gamma_b$. Hence $H-H_{\rm vis}$ commutes with every observable in the algebra they generate. This includes interactions outside the observable algebra if there are spectators. The exact group is fixed mathematically. Robust frequency recovery from noisy shifts requires more information, for example an anti-alias bandwidth bound.

For $r=2n$ pair the signs. The $n$ signs $-i\gamma_{2j-1}\gamma_{2j}$ commute. A single member of pair $j$ flips its occupation while preserving the rest. Thus every joint sector has equal multiplicity and the total dimension is a multiple of $2^n$. Removing the earlier occupation prefixes makes commuting Pauli pairs on the respective bits, giving the matrix algebra on $n$ modes tensored with identity on a multiplicity space. For odd $r$, the first $r-1$ directions give that construction and the phased product of all $r$ is a central sign. The last direction is determined on each central block. Neither the block weights nor the physical origin of the signs are determined here.

### A direct finite test for the R585 dynamics

Suppose the exposed lab has two sign buttons $X,Y$. The proposed table of overlaps between $(X(s),Y(s))$ and $(X(t),Y(t))$ is that of the rows

```math
 X(t)=5^{-1/2}\sum_{j=0}^4(\cos(\lambda_j t)\,x_j+\sin(\lambda_j t)\,y_j),\qquad
 Y(t)=5^{-1/2}\sum_{j=0}^4(-\sin(\lambda_j t)\,x_j+\cos(\lambda_j t)\,y_j)
```

with formal orthonormal $x_j,y_j$ and $\lambda_j=1+2\pi j/5$. This is a target for **measured overlaps**. It need not be postulated as the form of the unknown operators.

1. Check the ten buttons at times $0,1,2,3,4$ for orthonormality in the measured Gram matrix. Orthogonality of the target follows by summing the fifth roots of unity.
2. Check each of those ten translated by $1$ and by $\sqrt2$ against each original direction using the proposed table. Its projected norm squared is already one. Thus there is no remaining component outside the span. This identifies both shifts, hence the full clock on that span.
3. For all 45 distinct basis pairs, measure the interrupted return of section 1 and check zero. In step 2 the five-tick shift is now known. The earlier sign is an explicitly known combination of the two buttons five ticks later, allowing two chronological settings per pair.

These **exact** checks force the observable dynamics to have the displayed ten-dimensional rotation law on actual Majorana signs. With $c_j=(x_j+iy_j)/2$ the visible Hamiltonian is $\sum_j\lambda_j(c_j^\dagger c_j-I/2)$. The endpoint has equal spectral weights. Orthogonalizing $1,\lambda,\ldots,\lambda^4$ in that weighted spectrum yields the [tridiagonal chain](../Draft-R585/Chain.md). This constructs a representation adapted to the observed port. Other interior basis choices are possible. Neither a physical chain of five spatial sites nor a particular preparation follows. The [remaining preparation test](Hidden.md) is separate.

## 4. Two reads are insufficient in general

On a completely mixed qubit let $A(t)=(Z+X\cos\pi t+Y\sin\pi t)/\sqrt2$. Compare it with a completely mixed four-level system split equally into two blocks having signs $Z$ and $X\cos\pi t+Y\sin\pi t$. Both are ordinary unitary motions. Each first mean is zero and every two-read law is fixed by

$$
 g(s,t)=(1+\cos(\pi(t-s)))/2 .
$$

At times 0, 1, 2 the first and last readings agree with probabilities $1/2$ and $1$ respectively. Seven independent three-read specimens all agreeing chooses the block mixture with false-positive probability $1/128$ and zero ideal miss in this two-model comparison. No set of one- or two-reading statistics on this switch distinguishes them. A spectator can make their ambient dimensions equal.

The same issue affects the five-frequency table. Place a qubit in one of five static sectors, uniformly, rotating at the corresponding frequency. Use a completely mixed qubit in each. Both buttons match the entire tracial two-reading table of the 32-level construction using only ten levels. For $X(0),X(1)$ the sector anticommutator takes the values $\cos\lambda_j$. Their average is zero and their mean square is $1/2$. The free model gives zero for both quantities. The [code](three.py) also compiles the return into strictly later readings using only the single $X$ switch.

## 5. A finite-error version for a tracial source

Noisy rank equality is a poor stopping rule. Here is a test for a specified finite list of pairs with normalized trace as the preparation. Allow a chosen later linear combination $D$ approximating $A$. The squared error $`e^2=\|D-A\|_2^2`$ is a two-read Gram calculation. Set $g=g(A,B)$ and

```math
 h_0=h(A,B,D)-g\,g(B,D),\qquad x=\|P_B A-gB\|_2 .
```

The map $P_B$ is an orthogonal projection in the trace inner product and $P_B B=B$. Hence $h_0=\langle P_B A-gB,D\rangle$ and $x^2=\langle P_B A-gB,A\rangle$. Also $x^2=\tau(C-gI)^2$. Cauchy-Schwarz gives $x^2\le h_0+ex$, so $x^2\le2h_0+e^2$. Use simultaneous upper confidence bounds on the right. For $F$ prespecified means of signs with $r$ independent specimens per mean, simultaneous errors at most $\sqrt{2\log(2F/\alpha)/r}$ hold with probability at least $1-\alpha$ by Hoeffding and a union bound. Use independent data to validate any combinations trained from observations, or propagate a uniform interval over all raw means.

For a fixed sequence of reads, the total variation error from predicting every next sign by the scalar transition rule is at most $\tfrac12\sum x$ over successive pairs. Indeed the absolute conditional mean error after the previous sign is bounded by the square root of the retained expectation of $(C-gI)^2$ by compression and Cauchy-Schwarz. Averaging over all past outcomes gives at most $x$, since an unconditioned fixed sequence preserves the tracial state. Telescope the conditional probabilities. This bound covers ordinary scheduled reads. It does not justify arbitrary coherent controls, a noisy exact dimension inference, or a claim that the underlying state is tracial.
