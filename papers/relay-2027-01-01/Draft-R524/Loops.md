# When a loop changes the route but preserves the record

**R524 · Autonomous coherent transport · Written derivation**  
[Independent calculations](loops.py) · [Results](loops.txt)

A computation may wander backwards and repeat instructions. If a reverse move really undoes the instruction, every excursion on a line cancels. A loop is harder. Suppose the second of two routes swaps the carriers of an R523 relationship. An unobserved classical choice of routes can erase a message. A coherent clock can preserve **every superposition** of the same messages, even though the two routes apply different gates.

The distinction is between preserving a record at every intermediate location and recovering it at a specified terminal. The latter has a weaker condition. We derive it for a family of fixed Hamiltonians, including the cost of an ideal detector that needs no scheduled readout. The Hamiltonian uses continuous time as an input. The detector is a separate open-system assumption. Neither comes from boundedness alone.

## 1. What survives every walk?

Put the data in a finite quantum space. On a connected graph give edge $u\to v$ the gate $U_{vu}$ and its reverse $U_{uv}=U_{vu}^\dagger$. Use a time-independent Hermitian hopping matrix with off-diagonal blocks $J_{vu}U_{vu}$, one nonzero real weight per undirected edge, and scalar diagonal blocks. Include work registers in the data. A move that exports a record to a lost subsystem need not have such an inverse.

For a local test $P_v$ the observable $\sum_v |v\rangle\langle v|\otimes P_v$ is conserved precisely when $P_v U_{vu}=U_{vu}P_u$ on each edge, by the blocks of the commutator. Fix a root and transport the root test along a spanning tree. It extends to the whole graph if and only if the test commutes with every loop product at the root. Testing the non-tree edges in these frames suffices. Local changes of basis conjugate each loop at its base point. A nontrivial loop product is holonomy. This statement concerns a programme graph and presupposes no spatial metric or continuum curvature.

The same test distinguishes three levels of protection.

* A classical record with several alternatives survives on every walk exactly when all its sector projectors commute with the loop products. Within each sector the state can still change.
* Preserving all data observables requires every loop product to be scalar on the data. A scalar phase can still affect the probability of completing a route.
* A tree has no loop obstruction. In frames given by the cumulative programme gates the Hamiltonian factors into orbital motion times identity on the data. Backtracking cancels, even in coherent sums.

This is the all-location distinction behind R222. A terminal that sees only the combined amplitude of several routes cannot infer this condition from successful transmission alone.

## 2. The exact terminal condition

Take two programme positions, source $s$ and receiver $t$, each carrying the data space $\mathcal D$. Let the intermediate space be $\mathcal M$. Two isometries $A,B:\mathcal D\to\mathcal M$ give the source and receiver couplings. In units with $\hbar=1$, use

```math
\mathcal H=J\begin{pmatrix}
0&0&A^\dagger\\
0&0&B^\dagger\\
A&B&0
\end{pmatrix},\qquad J>0,\qquad C=B^\dagger A .
```

For several parallel routes take $`(Ax)_j=a_j x`$ and $`(By)_j=b_j U_j^\dagger y`$, where each list of real weights has squared sum one. Then $C=\sum_j a_j b_j U_j$. This describes one intermediate step per arm. Arbitrary graphs or detuned intermediate sites need a different calculation. Basis changes at source and receiver replace $C$ by $V_t^\dagger C V_s$, leaving its singular values unchanged.

**The terminal transmits every unknown input by one fixed unitary, with nonzero amplitude at some time and an input-independent arrival law, exactly when**

```math
C^\dagger C=c^2 I,\qquad 0<c\le 1 .
```

Transmission here means that the *unnormalized* transfer from source to receiver at every time is a scalar times the same unitary. The conclusion applies both to the closed device and to the passive detector below. It includes an input entangled with an untouched reference.

**Proof.** With dimensionless time $u=Jt_{\rm lab}$ put $g=0$ for closed evolution, or $g=\gamma/(2J)>0$ for a detector of rate $\gamma$. In the latter case add $-ig I$ on the receiver diagonal of $\mathcal H/J$ for evolution before the first detection. This models a jump that transfers the receiver data intact into an isolated output sector. The loss of squared norm per $du$ is $2g$ times the receiver probability. We assume no other environmental record of the route and no additional losses.

Start with data at the source. Eliminating the intermediate amplitudes gives

$$
x''=-x-C^\dagger y,\qquad y''=-Cx-y-g y',
\qquad (x(0),y(0))=(x_0,0),\quad x'(0)=y'(0)=0 .
$$

Thus the transfer starts with $-u^2 C/2$. If $C=0$ the receiver stays empty. Input independence of the receiver probability for all small times already forces $C^\dagger C$ scalar. Conversely write $C=cW$. In the receiver frame $W^\dagger$, the equations are identical scalar equations for every input component. Hence $y(u)=f_c(u)W x_0$. This proves the criterion. For $g=0$,

$$
f_c(u)=\tfrac12\big[\cos(u\sqrt{1+c})-\cos(u\sqrt{1-c})\big].
$$

For general $C$ each singular value $c$ propagates in its corresponding pair of singular-vector frames. A zero singular value gives no arrival. A fixed scheduled read at just one time could miss the difference between two singular values.

## 3. Arrival without a prescribed measurement time

With $g>0$, each positive singular value delivers the data with eventual detection probability one. To see this in its scalar channel, let $a,b$ be the normalized intermediate coupling vectors with $\langle b,a\rangle=c$. A mode of constant norm must have zero receiver amplitude. In an eigenmode with nonzero real energy the intermediate component would be proportional to $a$ times the source amplitude, which the receiver sees when $c>0$. A zero-energy undamped mode is orthogonal to the two coupling vectors and has zero source amplitude. These latter modes are unreachable. All excited modes thus decay in the finite matrix exponential. For $c=0$ the source and receiver sectors decouple. In general the total detection probability on a pure input is one minus its squared projection onto $\ker C$.

For positive singular values the arrival density is $2g f_c(u)^2$ in dimensionless time. Even if no human reads the arrival time, tracing out a distinguishable timing record need not preserve the data. After undoing the singular-vector frames, off-diagonal matrix entries between channels $c,d$ acquire the real factor

```math
\kappa(c,d)=2g\int_0^\infty f_c(u)f_d(u)\,du .
```

Each temporal waveform has unit norm after multiplication by $\sqrt{2g}$. Equality in Cauchy–Schwarz gives $|\kappa|=1$ only when $c=d$, by the initial quadratic coefficients. Thus even **perfect eventual arrival on every state** is insufficient to preserve quantum coherence. A mixture over unresolved detection times sends every state intact up to a fixed correction exactly under the terminal criterion in section 2.


### Which records survive a hidden arrival time?

On the positive singular subspace write $E_c$ for the eigenprojection of $\sqrt{C^\dagger C}$ at $c$. Undo the known polar unitary at the output. Every test commuting with these projections has the same statistics before and after transmission. Conversely these are **all** the tests whose statistics are unaltered on every input, since matrix elements between distinct singular values shrink by $\kappa(c,d)$ of modulus below one.

The largest dimension of a subspace carrying an **arbitrary quantum state** perfectly in one use, even allowing a general recovery on the received data, is

```math
\max_{c>0}\mathrm{rank}\, E_c .
```

The maximum is zero if there is no positive singular value. We require certain delivery with no side channel or prior correlated system. For proof, the temporal waveforms for distinct positive $c$ are linearly independent. Their Laplace transforms from section 2 are
$$
-\frac{c z}{(z^2+1)(z^2+1+gz)-c^2}.
$$
After dividing by $z$ they are simple fractions with distinct poles in the common polynomial variable $(z^2+1)(z^2+1+gz)$. A linear identity forces every coefficient to vanish. Thus their Gram matrix is positive definite. Factoring this matrix shows that the channel has diagonal Kraus operators whose span contains every $E_c$.

For a code isometry $V$ and recovery Kraus operators $R_j$, exact recovery forces every composite Kraus operator on the code to be scalar times identity. Each pure input must give back exactly its own line, and linearity on sums fixes the multiplier. Therefore $R_j E_c V=\alpha_{jc} I$. Summing the squared norms over $j$ gives $V^\dagger E_c V=(\sum_j|\alpha_{jc}|^2)I$. At least one scalar is positive, so that projection must have enough dimensions for the whole code. Its range also attains the bound by choosing a singular sector of maximum dimension. By contrast every member of a full singular-vector basis can carry an error-free **classical** label when all singular values are positive.

### Exact waiting time

For dimensionless detector setting $g>0$ the mean first-detection time satisfies

```math
J\,\mathbb E[\tau_c]=
\begin{cases}
2/g+g/c^2 & 0<c<1,\\
3/(2g)+g & c=1 .
\end{cases}
```

Here is a direct derivation. Write $b=c a+s_0 a_\perp$ with $s_0=\sqrt{1-c^2}$. Write the intermediate amplitude as $-i(pa+z a_\perp)$. The real equations for one normalized component are

$$
x'=-p,\quad y'=-c p-s_0 z-g y,\quad
p'=x+c y,\quad z'=s_0 y .
$$

Use brackets for integrals from zero to infinity, with $x(0)=1$ and all other initial values zero. Norm loss gives $[y^2]=1/(2g)$. For $`0<c<1`$ integrating the derivatives of $x^2,z^2,p^2,pz$ successively gives $[xp]=1/2$, $[yz]=0$, $[yp]=-1/(2c)$ and $[xz]=s_0/(2c)$. Integrating the derivatives of $xy,xz,xp,yp,yz$ then gives

$$
[xy]=[pz]=0,\qquad [x^2]=[p^2]=[y^2]+g/(2c^2),\qquad [z^2]=[y^2].
$$

The integrated surviving norm is the mean waiting time. At $c=1$ the $z$ component is absent and all other identities follow directly with $s_0=0$. The jump in the mean at exactly $c=1$ is real in this ideal model. For $c$ arbitrarily close to one from below, a weakly occupied, long-lived mode still contributes the full integral $1/(2g)$. At $c=0$ there is no detection.

### Coherence when detection times are ignored

For $c,d>0$, put $S=c^2+d^2$ and $D=(c^2-d^2)^2$. The overlap above is

$$
\kappa(c,d)=
\frac{4g^2cd[D+g^2 S(2-S)]}
{2g^2 S[2D+g^2 S(2-S)]+D^2}
$$

with $\kappa(1,1)=1$ by normalization. For a reproducible elimination, put $v_c=(x,y,x',y')^T$ from section 2 for a unit input, and

```math
M_c=\begin{pmatrix}
0&0&1&0\\0&0&0&1\\-1&-c&0&0\\-c&-1&0&-g
\end{pmatrix},\qquad
Z=[v_c v_d^T].
```

Integrating the derivative of the outer product gives $M_c Z+Z M_d^T=-e_1 e_1^T$. For $c\ne d$ write $Z_{22}=Y$, $Z_{12}=cL$, $Z_{21}=dL$ and $R=S/(2cd)$. With indices starting at one, the upper-left block sets $Z_{31}+Z_{13}=-1$, $Z_{32}=-Z_{14}$, $Z_{41}=-Z_{23}$ and $Z_{42}=-Z_{24}$. Comparing the two equations for $Z_{33}$ yields $c Z_{21}=d Z_{12}$. Comparing those for $Z_{44}$ gives $2gZ_{42}=-(c^2-d^2)L$. Substitution in the remaining equations yields

$$
g^2R(L+Y)+(R^2-1)cd L=g/2,\qquad
g^2R Y+g^2 R^2 cd L+(R^2-1)cd Y=g/2 .
$$

Solving gives the displayed $\kappa=2gY$. Equal singular values give one directly. The [checks](loops.py) independently solve the full linear system with rational arithmetic.

## 4. An R523 experiment with a sharp optimum

For a finite group of odd order $q$ the R523 pair states $\Psi_h=q^{-1/2}\sum_a |a,ah\rangle$ encode relative labels. Interchanging their two carriers by $F$ sends $\Psi_h$ to $\Psi_{h^{-1}}$. Both signs of $F$ occur for $q\ge3$. Use two equal arms, one applying identity and the other $e^{i\phi}F$. The relative path phase is a physical control. The non-scalar loop obstructs a common frame at all vertices for every $\phi$. Yet

$$
C=(I+e^{i\phi}F)/2,\qquad
c_\pm=\sqrt{(1\pm\cos\phi)/2}.
$$

* With zero phase, the antisymmetric sector is dark. For $q=3$ the identity label arrives with certainty, either other label arrives with probability one half, and the normalized difference of those two words never arrives. The two individual nonidentity labels yield the very same state when detected.
* With a quarter turn, $\phi=\pi/2$, both singular values are $1/\sqrt2$. The known correction $W^\dagger=(I-iF)/\sqrt2$ recovers the entire input on every click. No arm measurement, timed pickup or selection of early arrivals is needed.
* Over all relative phases and detector rates for these **balanced arms**, the worst-case mean detection time has minimum $4/J$. For full delivery, $`0<c_{\min}^2\le1/2`$ and the worst mean times $J$ is $2/g+g/c_{\min}^2\ge 2/g+2g\ge4$. Equality requires $\cos\phi=0$ and $g=1$, or $\gamma=2J$. We count time until detection. Implementing the output correction, keeping the isolated output and resetting the detector have additional costs.

The correction works even without knowing small phase drifts. Throughout $0<\phi<\pi$ the polar unitary of $C$ differs from the quarter-turn $W$ by a common phase. Ignoring the time and applying that same correction gives exactly

$$
\rho\longmapsto (1-e)\rho+ e F\rho F,\qquad
e=\tfrac12[1-\kappa(c_+,c_-)] .
$$

This follows by decomposing into the two signs of $F$. It leaves each sign-sector record perfect. Coherence between signs can be lost. For an inverse pair such as $\Psi_4,\Psi_7$ at $q=3$, $e$ is precisely the recovered label error. At $g=1$ and $\phi=\pi/2+\epsilon$, it is $3\epsilon^2/4+O(\epsilon^4)$. At $\phi=\pi/3$ both signs still arrive with certainty, while $e$ is about 0.147. A pure arrival counter would miss that discrepancy.

In the $q$-dimensional span of R523 words, away from the quarter turn but still with $0<\phi<\pi$, the largest perfectly preserved quantum subspace has dimension $(q+1)/2$, the larger swap eigenspace. The original ordered words permit just $(q+1)/2$ perfect classical choices because each inverse pair has overlapping output supports. Changing to a swap eigenbasis permits all $q$ classical labels. At the quarter turn the entire $q$-dimensional quantum subspace survives. This jump concerns zero error. Small nonzero errors vary continuously there.

**Control experiment.** Choose either nonidentity word with equal probability. In a rival implementation that picks just one arm with equal probabilities and keeps no route label accessible to the receiver, both inputs give the same mixture of the two words. No decoder beats half success there. The ideal coherent quarter-turn device gives perfect recovery. This comparison distinguishes two implementations within quantum mechanics. It makes no claim against every classical model with memory or side information.

## 5. What the terminal assumptions cost

**Real couplings.** The quarter-turn control can be traded for a two-level flag. Replace $iF$ on one arm by $R\otimes F$, where $R$ is the real map $|0\rangle\mapsto|1\rangle$, $|1\rangle\mapsto-|0\rangle$. Its transpose is its negative. The loop is real, noncentral and skew orthogonal, giving $C^\dagger C=I/2$ on flag and data together. A real orthogonal output correction restores both, including the initial flag. Thus the coherent hopping part can have a real symmetric Hamiltonian. The prepared source, passive detector and stored record still supply a direction to the experiment.

**Closed alternative.** An absorbing detector is unnecessary for a perfectly scheduled single transfer. For example, choose real path weights $(a,b)$ at the source and $(b,a)$ at the receiver, with $a^2=(5+\sqrt7)/10$ and $b^2=(5-\sqrt7)/10$. Keep the same two arm gates. Then $C=ab(I+iF)$ and $c=3/5$. The closed formula gives $f_c=1$ at $u=\pi\sqrt{5/2}$, since the two cosine arguments are $2\pi$ and $\pi$. This transfers all data at that instant, after the known correction. The receiver empties again. This construction spends a timing reference and supplies no permanent stopping rule.

**Scope.** A lossless unknown environment, imperfect reversals, a time-dependent relative phase during a run or an arm-resolving detector changes the model. The passive result assumes an irreversible first event with coherent data handoff. It does not explain the origin of the detector or the arrow of time. The closed result makes plain which other cost can replace that assumption. These are written deductions and finite checks. No hardware observations have been made.
