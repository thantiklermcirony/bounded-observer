[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Branches/Spin.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A three-way junction on one central qubit

[Classical obstruction](../Inside-Collisions/Selection.md) · [Three-sign law](../../collection/Inside-Branches/Fork.lean) · [Wave sector](../Inside-Collisions/Waves.md) · [Calculation](../../collection/Inside-Branches/spin.py) · [Transcript](../../collection/Inside-Branches/spin.txt)

**A central qubit and three flag qubits suffice for a branching wave.** The three coherent responses of the centre must anticommute if a calibrated contact always leaves exactly one flag flipped, under the local Hamiltonian below. Even the weaker test that the three flags never all return to blank forces the same result. Leaving the other ends of the arms connected produces two frequencies in one local measurement. Their ratio predicts the missing three-sign coefficient of the classical junction if both devices use the same comparison.

The observables have changed. The classical reader still needs a joint statistic. The coherent device closes a linear system of operators, some of which are strings of spins. No claim about the geometry of space or the existence of fundamental fermions follows.

## 1. What actually forces the algebra?

Let $A_1,\ldots,A_d$ be Hermitian signs on one finite complex register, so $A_j^2=I$. A response linear in **real** amplitudes has $R(c)=\sum_j c_j A_j$. Asking for $R(c)^2$ to be scalar for every $c$ only makes the anticommutators scalar. The resulting quadratic form may have cross terms. For instance $X,(X+Y)/\sqrt2,Z$ on a qubit give a scalar square with a nonzero cross term. Reversing any one amplitude without changing the square eliminates each cross term by testing two ports at a time. This gives

```math
\{A_i,A_j\}=2\delta_{ij}I,\qquad R(c)^2=\Big(\sum_j c_j^2\Big)I .
```

Here $X,Y,Z$ are Pauli matrices. The independent sign reversals are a physical assumption. These identities neither require spatial axes nor hold for an arbitrary complex superposition with the square replaced by $R^\dagger R$. Independent arbitrary phases in that stronger condition would force $A_i^\dagger A_j=0$ for distinct unitaries.

**Size.** For $q=\lfloor d/2\rfloor$, the register dimension must be a multiple of $2^q$. The commuting signs $iA_{2j-1}A_{2j}$ split the space into joint eigenspaces. Acting by $A_{2j-1}$ flips just sign $j$, so all $2^q$ spaces have equal dimension. The bound is attained on $q$ qubits by $Z_1\cdots Z_{j-1}X_j$ and $Z_1\cdots Z_{j-1}Y_j$ for $1\le j\le q$, adding $\prod_j Z_j$ for odd $d$. For $d=1$ the sign can simply be $I$. Three responses fit on one qubit. Requiring a fourth local sign reversing all three raises the minimum to two qubits. This counts the central register only. Its three signs cannot be read simultaneously as independent sharp bits.

## 2. A test that does not assume a metric on the amplitudes

Give each port a separate flag qubit, initially $|0\rangle$ in the $Z$ basis. The contact is

$$
F=\frac1{\sqrt d}\sum_{j=1}^d A_j X_j,\qquad U=\exp(-i\pi F/2).
$$

Here $X_j$ acts on flag $j$, and $A_j$ acts on the centre. Equal amplitudes and calibrated time are inputs. Use a maximally mixed centre and denote the probability that **all** flags return to blank by $P_0$. Within this family the following are equivalent.

1. $P_0=0$.
2. The $A_j$ anticommute pairwise.
3. Every input at the centre leaves exactly one flag flipped with certainty.

To see the difficult direction, write $\tau$ for normalized trace, $`\|B\|_2^2=\tau(B^\dagger B)`$, and $K=\langle 0^d|U|0^d\rangle$ on the centre. The blank is uniform in the joint flag $X$ basis. Hence $`P_0=\|K\|_2^2`$, $`\mathrm{Re}\,\tau(K)=\tau(\cos(\pi F/2))`$, and $\tau(F^2)=1$. For every $x\ge0$,

$$
f(x)=\cos(\pi\sqrt{x}/2)\ \ge\ \pi(1-x)/4,
$$

with equality only at $x=1$. This is the tangent at one. On $[0,4]$ the function is strictly convex, since with $z=\pi\sqrt{x}/2$ the second derivative is $(\pi/2)^4(\sin z-z\cos z)/(4z^3)>0$ by continuity at zero. Beyond four the tangent is below $-1$.

Applying this inequality to $F^2$ shows that zero return forces $F^2=I$. Moreover,

```math
\|F^2-I\|_2^2=\frac1{d^2}\sum_{i<j}\|\{A_i,A_j\}\|_2^2,
```

because the flag products $X_iX_j$ are mutually orthogonal in normalized trace. Thus every anticommutator vanishes. Conversely $F^2=I$ gives $U=-iF$ and exactly one flip. The latter implication is immediate for an arbitrary initial centre state. Testing only a single pure state could miss a defective orthogonal block.

**Earliest time and the formal proof.** In units with $\hbar=1$, take the three-port generator $(v/2)\sum_j A_jX_j$ and elapsed time $t\ge0$. Its eight flag blocks come in opposite pairs with representatives $D=A_1\pm A_2\pm A_3$. A maximally mixed centre and the blank flags give equal spectral weights. If the return probability is zero, the real mean amplitude is zero, hence the sum of cosines of the absolute block eigenvalues multiplied by $vt/2$ is zero. This implication uses the measurement model. The converse would require care for a general generator.

[The spectral proof](../../collection/Inside-Branches/PortPulse.lean#L74) starts at this cosine sum. Equal weights on the four representatives suffice since cosine is even. Their average squared eigenvalue is three, by cancellation of all cross terms. The [strict tangent inequality](../../collection/Inside-Branches/Earliest.lean#L6) forces $3(vt/2)^2\ge\pi^2/4$. At or below that budget every absolute eigenphase must equal $\pi/2$. Thus each Hermitian block satisfies $D^2=3I$. Taking signed differences of the four squares isolates each anticommutator and forces it to vanish. This proves that the pulse cannot finish earlier than $t=\pi/(v\sqrt3)$ for $v>0$, and that only the stated algebra reaches the bound. The Hamiltonian, independent flag operations and readout remain physical assumptions.

**Finite error.** Put $`c_d=\min\{\pi^2/128,(\pi/4-1/3)/(\max(d,4)-1)\}`$. On $[0,d]$ the gap above the tangent is at least $c_d(x-1)^2$. On $[0,4]$ use $`(\sin z-z\cos z)/z^3=\int_0^1 r^2\mathrm{sinc}(rz)\,dr\ge1/\pi^2`$ with $\mathrm{sinc}(z)=\sin(z)/z$. For $x\ge4$ use $f(x)\ge-1$. Since $`\|F\|\le\sqrt d`$, Cauchy–Schwarz now gives

```math
\frac1{d^2}\sum_{i<j}\|\{A_i,A_j\}\|_2^2\le\frac{\sqrt{P_0}}{c_d}.
```

A finite experiment needs a statistical upper bound on $P_0$ and control of timing and coupling errors. This is a trace-average test. For commuting signs, simultaneous diagonalization instead gives independent flag rotations and $P_0=\cos^{2d}(\pi/(2\sqrt d))$. At $d=3$ the commuting model leaves exactly one flip with probability $0.268281$, versus one for the Clifford model. Three independent trials all showing one flip have probability below $0.020$ under the ideal commuting model. Keeping only the blank-return bit requires 54 independent trials without a blank return to get below $0.05$ under that model. A globally constrained single-excitation apparatus such as the [earlier stacked flags](../Inside-Collisions/Waves.md) can enforce a single flip by different means. The theorem relies on the specified sum of independent local couplings.

## 3. A bounded spin Hamiltonian on a graph

Subdivide each link of a connected finite simple graph with one flag site. After deleting pinned endpoints treat each remaining component separately. Call original sites inputs. Choose a direction on each original link and form an incidence matrix $B$ with row entries $-v,1$ at tail and head, $`0<v<1`$. A fixed exterior endpoint is deleted from its column space, leaving a one-entry row. Directions and endpoint rules are supplied. At every site $a$ assign a distinct anticommuting sign $\Gamma_{ae}$ to each incident half-link $e$. For $e=(x,f)$ joining input $x$ to flag $f$, put

$$
Q_e=\Gamma_{xe}\Gamma_{fe},\qquad H=\tfrac12\sum_{e=(x,f)} B_{fx}Q_e.
$$

Each term acts on at most two sites, has norm at most $1/2$ and needs only bounded register size at bounded degree. Two terms anticommute precisely when the half-links share one endpoint. At a degree-two flag take $X,Y$ in tail and head order. A leaf input needs only $I$. These are the spin-bond relations of [free-fermion graph constructions](https://arxiv.org/abs/2003.05465). Compare [Jordan–Wigner transformations on trees](https://www.nature.com/articles/s41598-018-38128-8) and [Kitaev's spin model](https://arxiv.org/abs/cond-mat/0506438).

**Explicit operator proof.** Choose a degree-two flag root $r$ and set $\chi_r=Z_r$. Along a spanning tree, from an assigned site $a$ to a new site $b$ put $\chi_b=-i\chi_a Q_e$ if $a$ is an input and $\chi_b=i\chi_a Q_e$ otherwise. The root flip anticommutes with exactly the incident bonds. Multiplication by $Q_e$ toggles this set to precisely the bonds at $b$, since $Q_e$ anticommutes with all other bonds incident at either end. The new $\chi_b$ is a Hermitian sign. It anticommutes with $\chi_a$ and with every earlier $\chi_c$ because $Q_e$ commutes with the latter for $c\ne a$. Thus the $\chi$ are Majorana operators. A tree with no degree-two flag can instead start at a site with a spare anticommuting sign, adding a qubit if necessary.

For each tree bond $Q_e=i\chi_x\chi_f$. On a remaining bond put $W_e=Q_e(i\chi_x\chi_f)$. Both factors flip exactly the endpoint Majoranas and have the same commutation signs against every bond. Thus $W_e$ is a Hermitian sign commuting with every $\chi$, every $Q$ and every other $W$. Work in a joint sector by multiplying the corresponding entries of $B$ by their signs. All sign choices occur equally often here. Conjugating by the **other** Pauli at the degree-two flag of a non-tree bond flips only that bond. It can also reverse the root and hence every $\chi$ together, leaving their bilinears unchanged. This pairs the two sectors for each independent sign. A loop sector must be selected or averaged over.

With that signed $B$, the exact Heisenberg equations are

```math
\dot\chi_{\rm in}=B^\top\chi_{\rm flag},\qquad
\dot\chi_{\rm flag}=-B\chi_{\rm in},\qquad
\ddot\chi_{\rm in}=-B^\top B\,\chi_{\rm in}.
```

The first derivatives follow from $i[H,\chi]$ and the anticommutators. On a consistently directed line with fixed ends $B^\top B$ has diagonal $1+v^2$ and off-diagonal $-v$. This is precisely the [earlier normalized squared wave frequency](../Inside-Collisions/Waves.md). We recover this effective sector. The full many-body square $H^2$ generally contains products of disjoint bonds. The linear equations refer to operator motion, with nonlocal strings away from the root.

Keep $x=1/n,y=1/m$, $v=2xy/(x^2+y^2)$ and $g=2(x^2+y^2)$ from the comparison. Multiplying $H$ by $\kappa g/\sqrt2$ matches the earlier frequency units. The two entries of $gB$ are $-4xy$ and $2(x^2+y^2)$. Replacing $x,y$ by the [neutral probe operators](../Inside-Cycles/Probe.md) uses fixed products of exchanges plus a supplied strength $\kappa$. Local source copies on each link preserve bounded support at the cost of those preparations. Sharing one distant pair throughout would require additional connectivity. No physical assignment of directions, spacetime metric or universal clock follows from these entries.

## 4. A frequency ratio predicts the missing third-order term

Point three links out from the centre. The flag-side matrix is $G=BB^\top=I+v^2\mathbf1\mathbf1^\top$. The transverse and symmetric frequencies are $1$ and $\sqrt{1+3v^2}$. Their squared ratio $R=\omega_{\rm low}^2/\omega_{\rm high}^2$ is independent of a common gain. The [classical zero-field junction](../../collection/Inside-Branches/Fork.lean) with $\tanh J=v$ has mean after redraw

```math
\tanh(J\textstyle\sum_i\sigma_i)
=\ell\sum_i\sigma_i+c\,\sigma_1\sigma_2\sigma_3,\qquad
\boxed{\frac{\ell}{v}=\frac{1+2R}{3},\quad \frac{c}{v}=\frac{2(R-1)}3}.
```

Indeed $R=(1+3v^2)^{-1}$. For sums $1,3$ substitution gives $v$ and $(3v+v^3)/(1+3v^2)$, and oddness gives the rest. Equivalently $`c=2v(G^{-1})_{12}`$ and $`\ell=v[(G^{-1})_{11}+(G^{-1})_{12}]`$. At $n=3,m=4$ the predicted ratio is $0.26561836$ and $c=-0.47000425$. For neighbours uniform at fixed sign product, the central mean at product $+1$ minus that at product $-1$ is twice $c$. This is a cross-check of a common $v$ and the chosen orientation. It does not identify the classical redraw with the quantum evolution.

Reversing every link preserves the directed line spectrum with fixed ends. At the junction it gives $G=v^2 I+\mathbf1\mathbf1^\top$ and $R=v^2/(3+v^2)$. Thus the branch distinguishes the two orientations left ambiguous by the line spectrum.

### Read one local flag

In dimensionless time $H=\tfrac12\sum_j(Y_j-vA_j X_j)$. Disconnecting the terminal $Y_j$ terms in a separate calibration realizes section 2 up to sign at $t=\pi/(v\sqrt d)$. With the terminals present, prepare flag $j$ in $Z_j=+1$ and all else maximally mixed. Its mean is $C_j(t)=\tau(Z_j(t)Z_j)$, the diagonal entry of $\cos(t\sqrt G)$ by the root equations. For the three-arm device,

$$
C_j(t)=\tfrac23\cos t+\tfrac13\cos(t\sqrt{1+3v^2}).
$$

For commuting central signs each flag independently precesses around a transverse field of magnitude $\sqrt{1+v^2}$. Its mean is $\cos(t\sqrt{1+v^2})$. The initial curvature agrees. At $t=2\pi/\sqrt{1+v^2}$ the commuting value is one, while the three-arm Clifford value at $v=24/25$ is $-0.38852836$.

**A converse with the terminals attached.** Even for arbitrary Hermitian signs, direct commutation gives

```math
\ddot Z_j=-(1+v^2)Z_j+\frac{iv^2}{2}\sum_{l\ne j}[A_l,A_j]X_lY_j,\qquad
C_j^{(4)}(0)=(1+v^2)^2+\frac{v^4}{4}\sum_{l\ne j}\|[A_l,A_j]\|_2^2 .
```

The second equality uses $`\|\ddot Z_j\|_2^2`$ and orthogonal flag factors. For signs the commutator and anticommutator squared norms sum to four. Hence the maximal fourth moment on every arm forces pairwise anticommutation. The finite quantity $2[C_j(2h)-4C_j(h)+3]/h^4$ is a lower bound on that moment. In the energy basis the autocorrelation is a positive mixture of cosines, each contributing $16\sin^4(\omega h/2)/h^4\le\omega^4$. At $h=0.6$ the predicted bound $4.38721$ exceeds the commuting ceiling $3.69255$. Two measured means each within $0.008$ of the ideal still exceed the ceiling, assuming exact gain and $v$. This test excludes commuting ports within the model. A tilted noncommuting example in the transcript also exceeds the ceiling.

Run `python spin.py` with NumPy for the [numerical checks](../../collection/Inside-Branches/spin.txt). They cover the pulse, moments, all eight classical sign assignments, a pinned line, three and four arms, and three graphs with loops. The script constructs the spin matrices explicitly and checks every loop sector against the operator equations and local return. No experimental data are used.
