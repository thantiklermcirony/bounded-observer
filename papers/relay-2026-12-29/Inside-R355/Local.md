# When a moving angle records the energy and when it cannot

**R355 · A limit on passive geometry and an active measurement**

[Surface rule](../Inside-R354/Surface.md) · [Pulse](../Inside-R354/Motion.md) · [Integer checks](local.py) · [Output](local.txt)

Two waves can give identical probabilities for **every arrangement of the triangles at every time**, yet carry very different energies through the same cut. On a route of 64 steps even the best estimate of the energy carried across can miss by 96.875% of the spectral half-width. The obstruction survives arbitrary choices for how to divide a bond's energy between its endpoints.

One extra operation changes what can be learned. Apply a known phase depending on position, let the same wave propagate and read the triangles. On a specified family of states the position now measures the original Hamiltonian energy exactly. This gives a test of what the geometry can record under two different experimental protocols.

## 1. Ask about changes first

Work in a finite one-excitation sector. Write $N_x$ for the orthogonal projection onto position $x$, including all internal records there, and $P=\sum_{x\in A}N_x$ for being in a region $A$. Use $\hbar=1$, a time-independent self-adjoint Hamiltonian $H$ and $U(t)=e^{-itH}$. Write $\Delta_t O=U(t)^\dagger O U(t)-O$.

In the [surface model](../Inside-R354/Surface.md), the change of the angular deficit summed over layers in $A$, in units of $\pi/3$, is $\Delta_t P$. In each sector the background is fixed. The proposed stronger identification would require a **single** conversion $\alpha$ such that

$$
\langle \Delta_t E_A\rangle=\alpha\langle\Delta_t P\rangle
$$

for every input state, time and region, where $E_A$ is a regional energy. Only the changes are being compared. A component of $E_A$ that is constant in time can escape this test.

First assign each hopping term equally to its endpoints,

$$
E_A=(PH+HP)/2 .
$$

This gives $H$ for the whole system, adds on disjoint regions and is the derivative at $s=0$ of $e^{sP/2} H e^{sP/2}$. It specifies a way to perturb the rates locally. Regional terms need not be positive individually. Section 3 relaxes this prescription.

**Exact criterion.** Put $K_\alpha=H-\alpha I$. The change law holds for all states and times for $A$ precisely if

$$
[K_\alpha^2,P]=0.
$$

Indeed equality of expectations for every state is operator equality. For $C=E_A-\alpha P=(PK_\alpha+K_\alpha P)/2$, vanishing change at all times is equivalent to $[H,C]=0$ by differentiation and exponentiation. But $[H,C]=[K_\alpha^2,P]/2$.

If this holds at every site, $K_\alpha^2$ is block diagonal in position. All even powers stay in the starting block. All odd powers have at most one final hop. Thus $N_y U(t)N_x=0$ at every time whenever $x\ne y$ and $N_y H N_x=0$. **No amplitude can reach a site beyond the direct neighbours.** A two-site system with $K_\alpha$ a single real hopping bond does pass this test. On the pulse of length $L\ge2$, two forward hops have nonzero matrix elements which no choice of $\alpha$ can cancel.

### A quantitative test without differentiating measured data

Let $Q$ project onto destinations with $QP=QHP=0$. Use the operator norm and write $`\epsilon(t)=\|\Delta_t C\|`$, the worst absolute mismatch over all input states. Then

```math
\|Q U(t)P\|\le 2\int_0^t\epsilon(s)\,ds\qquad (t\ge0).
```

To prove it set $V(t)=e^{-itK_\alpha}$, $F=QVP$, and $D=PK_\alpha P$. From $QC=0$ and the equation of motion,

$$
iF'+FD=2QVCP=2Q(VC-CV)P .
$$

Multiply on the right by $e^{-itD}$ and integrate from $F(0)=0$. The commutator norm equals $\epsilon(t)$ and the scalar phase between $U$ and $V$ drops out. In particular, certain arrival outside the direct neighbourhood at time $T$ costs at least $1/(2T)$ in time-averaged worst mismatch. The input attaining the worst mismatch can vary with time.

### Wider local assignments still limit the range

Drop the equal split. Suppose $H=\sum_x E_x$, each Hermitian $E_x$ acts only between positions in the radius-$`R`$ ball of $x$ for some fixed interaction graph, and $E_A=\sum_{x\in A}E_x$. For disjoint position sets $X,Y$ at distance greater than $2R$, take $A$ to be the radius-$`R`$ neighbourhood of $X$. Write $P_X,P_Y$ for the projections onto those sets. With $C=E_A-\alpha P$ as before,

$$
CP_X=K_\alpha P_X,\qquad P_Y C=0.
$$

Indeed every term that can act on $X$ is included and none can act on $Y$. Therefore

```math
i\,\frac{d}{dt}(P_Y V P_X)=P_Y V C P_X=P_Y(VC-CV)P_X,\qquad
\|P_Y U(t)P_X\|\le\int_0^t\|\Delta_s C\|\,ds .
```

Exact agreement in every region would forbid travel beyond $2R$ for any duration. This uses support in the single-excitation position space after removing a static background. Local operators in a general many-body space need not have this support.

## 2. Two experimentally indistinguishable records

Use [the autonomous route](../Inside-R354/Motion.md) of length $L$ with $k$ layers, tag and marker moves of strength $g>0$, and position $J=\sum_{j=0}^L jN_j$. Allow a specified uniform energy per excitation $\mu$. Write

$$
H=\mu I+K,\qquad a=g\sqrt k,\qquad B=aL,\qquad T=\pi/(2a).
$$

Here $K$ is the real hopping matrix, $`\|K\|=B`$. The offset changes the total energy assigned to an excitation without changing the path probabilities. One can choose $\mu>B$ to keep the entire spectrum strictly positive. Such an offset relative to a vacuum has to be supplied physically.

Let $S=(-1)^J$. Every hop changes position by one, so $SKS=-K$. Complex conjugation in the arrangement basis followed by $S$ sends $\psi$ to a second state $\psi'=S\overline\psi$. Then

```math
e^{-itK}\psi'=S\,\overline{e^{-itK}\psi},\qquad
\langle K\rangle_{\psi'}=-\langle K\rangle_\psi .
```

The states have identical probabilities for every configuration at each time. This includes position, the full list of marker settings, and any function of the angular deficits. Even successive measurements with real diagonal outcome operators interleaved with free flights preserve the relation on each branch. Their entire joint probability laws coincide by induction, including adaptive choices based on previous outcomes. Such measurements can change the flight. Their records still cannot distinguish the original inputs. Coherent interventions with other phases fall outside this class.

The special R354 launch is itself invariant under this pairing up to phase. For it, the expectation of $(PK+KP)/2$ vanishes at every time for every position region. Its equal-split regional energy tracks $\mu\langle P\rangle$ exactly. Repeating that launch alone could miss the obstruction completely.

## 3. The exact worst error for a whole packet crossing the middle

Restrict to the uniform shell states $|j\rangle$, a normalized equal sum over all configurations at position $j$. Counting moves gives the symmetric tridiagonal matrix with bond $a\sqrt{(j+1)(L-j)}$ between $j$ and $j+1$. Identify $|j\rangle$ with the equal sum over strings of $L$ bits having $j$ ones, normalized to length one. In this representation $K=a\sum_i X_i$, where $X_i$ flips bit $i$. This is algebra on the uniform subspace. It assumes no independence for the microscopic marker settings.

Each bit flips at $T$ up to phase $-i$. Consequently the whole shell chain reflects, $j\mapsto L-j$, up to a common phase. This uses the familiar [perfect transfer chain](https://arxiv.org/abs/quant-ph/0309131).

Put $r=\lfloor(L-1)/2\rfloor$. Admit any shell input supported on $0,\ldots,r$. At $T$ it lies wholly in the receiving region $`A=\{L-r,\ldots,L\}`$. For the receiving energy allow **any** Hermitian assignment satisfying

$$
P E_A P=P H P,\qquad (I-P) E_A (I-P)=0 .
$$

These say that states entirely inside contribute all their energy and states entirely outside contribute none. The crossing matrix elements can be arbitrary. A time-independent scalar background can be subtracted first. The energy gain on the unperturbed flight equals the initial expectation of $H$, by support at both endpoints and conservation.

**Theorem.** Given access to the exact probability laws of the passive records in Section 2, the smallest possible worst absolute error in estimating this mean gain is

```math
b=\|K_{0:r}\|,\qquad
\max(0,L-2)a\le b\le B ,
```

where $K_{0:r}$ is the leading shell block through $r$. For even $L$, $b=(L-2)a$.

**Proof.** Always guessing $\mu$ costs at most $b$. The block is bipartite, so choose a unit eigenvector at $+b$ and its partner from Section 2 at $-b$. They give the same record laws and exact gains $\mu+b$ and $\mu-b$. Any common estimate misses at least one by $b$. The same lower bound holds for worst expected absolute error with randomized estimates by the triangle inequality. The target throughout is the gain on an uninterrupted flight. Data on identically prepared repetitions can include the real filters of Section 2.

For the size formula, the full shell eigenvalues are $a(L-2m)$, $m=0,\ldots,L$. Indeed one may symmetrize bit strings in the $X$ eigenbasis with $m$ negative signs. Reflection is the product of all flips, with eigenvalue $(-1)^m$. The highest antisymmetric eigenvalue is $(L-2)a$. For even $L$ antisymmetric vectors vanish at the middle site, so restriction to the left half, multiplied by $\sqrt2$, identifies the antisymmetric operator with $K_{0:r}$. For odd $L$ the same restriction gives $K_{0:r}$ **minus** the central bond strength on the last diagonal, because across that bond the reflected amplitude changes sign. Removing that subtraction can only raise the largest eigenvalue. The upper bound is compression of $K$.

| Steps $L$ | 2 | 3 | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $b/B$ | 0 | $1/\sqrt3$ | 1/2 | 3/4 | 7/8 | 15/16 | 31/32 | 63/64 |

The zero at two steps concerns this particular complete crossing with only one admissible launch site. Section 1 tests a larger set of inputs and times. The two results are compatible.

**What an approximation would need.** Under equal splitting, for any input density matrix $\rho$ and proposed coefficient $\alpha$,

```math
|\langle\Delta_t E_A-\alpha\Delta_t P\rangle_\rho|
\le \sqrt{\mathrm{tr}\,\rho(H-\alpha I)^2}
\sqrt{\mathrm{tr}\,\rho(\Delta_t P)^2}
\le \sqrt{\mathrm{tr}\,\rho(H-\alpha I)^2}.
```

Use Cauchy–Schwarz on the real part of the product, since $H$ is conserved and the difference of two projections has norm at most one. A narrow common energy band therefore suffices for small absolute error. Each extremal packet above has variance at most $B^2-b^2\le4a^2(L-1)$ for $L\ge2$. Each separately admits a good approximation in units of $B$ at large $L$, yet their required coefficients differ by $2b$. Restricting preparation to a common band is a substantive assumption.

## 4. One phase makes the missing energy measurable

Apply $D=e^{-i\pi J/2}$ to the state of interest. This operation gives neighbouring positions a relative quarter turn in phase. The experiment requires an additional control with a specified sign. In the known sector one can read $J$ through the total angular deficits after subtracting their fixed background. This requires access to the relevant counts or equivalent readings resolving the position.

**Each cut, on the entire microscopic component.** Let $P_{>r}$ indicate positions above $r$ and let $K_r$ keep just the two directions of hopping between $r$ and $r+1$. Then

$$
D^\dagger i[K,P_{>r}]D=K_r .
$$

For a row at $j$ and column at $\ell$, the multiplier of the hopping entry is $i^{1+j-\ell}(\mathbf1_{\ell>r}-\mathbf1_{j>r})$. It equals one for either direction across this cut and zero on every other hop. Thus the initial slope of the probability above the cut **after the phase** gives the expectation of that bond's hopping energy **before the phase**. In particular the equal-split energy at $j$ is $\mu\langle N_j\rangle$ plus half the two neighbouring slopes, omitting missing bonds. It is possible to estimate a slope from repeated short flights. For example a forward difference with duration $h>0$ has absolute bias at most $2 B^2h$, since the double commutator with $K$ has norm at most $4 B^2$. Sampling error comes in addition.

**A finite readout on the uniform shells.** Let the phase be followed by free propagation for $T/2$. On this invariant subspace,

$$
D^\dagger U(T/2)^\dagger J U(T/2) D
=\frac L2 I+\frac{K}{2a}.
$$

For each bit the phase is $\mathrm{diag}(1,-i)$, followed by $(I-iX)/\sqrt2$ up to a scalar. Conjugating the one-bit occupation by the combined operation gives $(I+X)/2$. Sum over bits. It follows by spectral projection that reading position $j$ measures the original energy $\mu+a(2j-L)$ with the correct probability, even for a coherent superposition. This is a use of a known change of basis for the Krawtchouk chain, related to [Groenland and Schoutens](https://arxiv.org/abs/1707.05144). The finite-time formula is restricted to the uniform shells.

**Recover the regional mean.** On one ensemble measure the energy by that procedure, obtaining a value $Y$. On a second, identically prepared ensemble first ask whether the position is in $A$ by a two-outcome projective measurement that preserves coherence inside each answer. Record $\sigma=+1$ inside, $-1$ outside. Then use the same energy procedure, obtaining $Y'$. Keep both outcomes. The equal-split regional energy on the original input has expectation

$$
\langle E_A\rangle=\frac{\mathbb E Y+\mathbb E(\sigma Y')}{2}.
$$

Indeed the signed second expectation measures $PHP-(I-P)H(I-P)=PH+HP-H$. Resolving the exact site before this second energy measurement can destroy internal coherence and spoil the identity. The procedure measures a mean over preparations. It need not preserve the original flight.

## 5. Reproduction and scope

Run `python local.py` with the standard library. The [checks](local.py) build seven microscopic components, verify the cut phases and two-step amplitudes, and use integer symmetric powers through $L=16$ for reflection, the energy measurement and 968 regional comparisons. They also check the paired inputs after an intermediate real filter. The shell calculation uses unnormalized sums, so the inner product weights are $\binom Lj$. For the [table of worst errors](local.txt), positive definiteness of a trial scalar minus the leading chain is checked by integer leading determinants, with exact zeros tested separately for even lengths.

A passive read of these angles can fail to see almost the entire hopping energy scale. An active experiment can recover it from the same set of possible readings by changing the phase beforehand. A physical theory of gravity would still need a dynamical reason why energy, including its phase-sensitive part, drives geometry without an experimenter choosing that control. The result here concerns a finite one-excitation model and explicit energy prescriptions. It imposes no such restriction on all possible gravitational theories.
