# Who supplies the sign of a clock tick?

**R76 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Moving detector](../Meter/README.md) · [R75 law](../../R75/Orientation/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Symmetry.lean) · [Compiler](Lean-log.txt)

A movie of the clock played backwards distinguishes two possible meanings of the R75 phase term. If the measured scale transforms like its classical part, the term is forbidden by a particular reversal symmetry. A reference that changes sign with the movie allows the term. Then the [R75 clock](../../R75/Geometry/README.md) imposes a striking constraint on **which references can agree**. A chain of 34 of them must share a sign for the clock to finish. They can do so with no net preference for either sign.

All three conclusions are conditional. We specify the symmetry, the extra reversibility requirement, and what the reference can do. The signs here are separate from both the geometric slopes and the momentum labels of R75.

## 1. Reversing a label and reversing motion

Write the signed response for a positive price $P$ and an orientation $Z=Z^\dagger$, $Z^2=I$, as
$$
J^g_Z(P)=S+gC,\qquad S=(ZP+PZ)/2,\quad C=-i(ZP-PZ)/2 .
$$
The real gain $g$ is the R75 coefficient $\lambda$. Exchanging the names of the two directions negates both terms. Consider instead an antiunitary $\Theta$ which fixes the Hamiltonian, fixes the price, and takes $Z$ to $sZ$ with $s=\pm1$. It conjugates $i$ and reverses the processing evolution $e^{-itH}$. Thus

```math
\Theta J^g_Z(P)\Theta^{-1}=s J^{-g}_Z(P).
```

If the signed scale has the parity $s$ of its classical contribution, then $gC=0$. **Any direction-changing matrix element forces $g=0$ under those hypotheses.** Requiring the opposite parity forces $S=0$ instead. That kills both diagonal blocks of $P$, which by positivity kills all of $P$. Applying a separate relabelling changes the common sign and leaves this obstruction intact.

For states $\psi$ and $\Theta\psi$, the difference of the two reads after compensating the second by $s$ is $2g\langle C\rangle_\psi$. One must specify which physical part of the apparatus is held fixed to perform that comparison. A real clock Hamiltonian and real height in a stripped clock basis give the example $\Theta=K$ (complex conjugation), $s=1$. In particular $i[H,d]/4$ is odd there. A symmetry of that reduced clock does not prove that the complete lab, every local price or gravity has that symmetry. Reversing the state by itself need not exchange the two signs of the geometric slope.

## 2. What it costs to keep the term

Add a separate reference with a Hermitian conserved operator $A$, odd under its own time reversal. Take the joint law
$$
S\otimes I+C\otimes A .
$$
This has the classical parity under simultaneous reversal. In a reference eigenstate the effective gain is its eigenvalue. This construction assumes that prices preserve the reference sectors. For a joint price commuting with the reference, apply the formula separately in each sector. Without a normalization, any real multiple of $A$ works.

**One additional reciprocity postulate.** Use the same calibrated rule to decode a signed quantity with the reference reversed, holding the slope labels fixed. Demand exact recovery of every price. We use the linear extension on signed inputs, equivalently subtraction of two positive test inputs. This is an assumption about encoding and decoding. Merely undoing quantum time evolution does not imply it.

On a commuting block the two reads multiply by the same slope twice. On a changing block from sign $-a$ to $a$ the coefficient is $-iag$, and the second read multiplies by $iag$. Their product is $g^2$. Hence reciprocity on all reference sectors forces $A^2=I$ and conversely, provided each sector is tested on a nonzero changing block. A decoder allowed to use a different calibration can invert any nonzero gain and loses this selection.

Suppose the finite reference Hamiltonian is invariant under its reversal, and commutes with $A$. Each energy eigenspace then splits into two subspaces of equal dimension. Reversal sends an orthonormal basis of sign $+$ to an orthonormal basis of sign $-$ at the same energy. Consequently a stationary reference needs at least two states. A reference that also has **two distinct energies** needs at least four if the law applies to every energy sector. For example take the sign $Y_R$ on one qubit, the clock Hamiltonian $2(I-X_B)$ on another, and complex conjugation in the displayed basis. Here $X,Y,Z$ are Pauli matrices on abstract two-level registers.

A finite clock's own height velocity $i[H,d]$ cannot give a **conserved** nonzero sign. In an energy basis its entries are $i(E_j-E_k)d_{jk}$. Conservation kills entries of unequal energies and the formula kills all remaining entries. This leaves room for a separate stored sign or a time-varying reference.

## 3. The whole row has to agree

Give each edge an independently addressable reference. The reference signs commute, are conserved, and the hop preserves them. Work in one joint sign sector. For an active hop with nonzero matrix element $h$, suppose the two incident edges pay shares $l+r=h$ and no other edge pays for this hop. The two edge directions flip and are mutually opposite on each side of the transition. The vanishing signed loop then requires

```math
a_L l=a_R r,\qquad a_L,a_R\in\{-1,+1\}.
```

If the signs disagree the residual is $a_L h$, even allowing arbitrary complex shares. Hence **the signs must agree** and the shares must be equal. If equal shares are imposed from the start, even two unrestricted real gains must agree at an active hop. These statements concern direction changes. An idle hop imposes no such constraint.

In the original 36-slope clock the physical height at $j$ must go from $j\bmod 2$ to $18-|j|$ for $-16\le j\le16$. Every one of these 33 sites must rise. The 33 required adjacencies connect the 34 slots numbered $-17$ through $16$. A sign disagreement disables every active exchange at that site, so the final state cannot be reached from the original start by the allowed moves. A clock with inconsistent nonzero hops would violate the premises. In a consistent clock that can disable hops, at every time
$$
\Pr(\text{complete})\ \le\ \Pr(\text{all 34 signs agree at launch}).
$$
Indeed the sign sectors are orthogonal, conserved, and any blocked sector has zero amplitude at completion. The same argument works for a coherent initial superposition with the clock at its start.

For independent unbiased signs this bound is $2/2^{34}=2^{-33}$, about one chance in 8.59 billion. A common reference or correlated preparation changes the bound. In particular the real state
$$
\big(|y_+\rangle^{\otimes34}+|y_-\rangle^{\otimes34}\big)/\sqrt 2,\qquad
|y_s\rangle=(1,is)^T/\sqrt2
$$
is perfectly aligned, although each sign is individually unbiased. The equally weighted classical mixture of the two product branches also works. Alignment removes this obstruction. It does not guarantee clock transfer. The analysis concerns an extension with local reference registers. R75 itself used a fixed coefficient on every edge.

### How quickly can the references agree?

On a 34-site line or the full 64-slot ring take a product input, disjoint nearest-neighbor two-site gates per layer and no pre-shared randomness or postselection. Require unbiased sign marginals after preparation. Under these assumptions the **largest possible weight on aligned sectors** after depth $d$ is exactly
$$
2^{1-k},\qquad k=\left\lceil\frac{34}{\max(1,2d)}\right\rceil.
$$
This bounds readiness from above. It measures the cost of alignment alone.

**Upper bound.** At depth zero the 34 signs are independent. For $d\ge1$ select the sites $0,2d,4d,\ldots$ up to 33 after numbering the active interval from zero. There are $k$ such sites. On the ring the wraparound gap is at least 32 because the last chosen index is even. Hence whenever $k\ge2$ the selected sites have pairwise graph distance at least $2d$ on either graph.

Pull a single-site readout at each chosen site backwards through $d-1$ layers. Each support has grown by at most $d-1$ in radius. The supports still have pairwise distance at least two. In the last backward layer no single gate can meet two supports. Since those gates are disjoint, even after that layer all the supports are disjoint. The input product state makes the selected outcomes independent. All $k$ unbiased signs agree with probability $2^{1-k}$, an event required for full alignment.

**Attainment.** For $d\ge1$ split the 34 sites into intervals of length $2d$ and one possibly shorter remainder. All nonempty lengths are even. Start every qubit at $|0\rangle$. The real symmetric two-site gate
$$
U=(I\otimes Z+Y\otimes Y)/\sqrt2
$$
sends $|y_s\rangle|0\rangle$ to $|y_s\rangle|y_s\rangle$. These two sign states are orthogonal. The gate squares to identity, so a positive generator $\pi(I-U)/2$ implements it in one time unit. Apply it across the middle pair of each interval, then copy outwards from the two outermost aligned sites into their unused neighbors in parallel. An interval of length $2b$ takes $b$ layers. This prepares one coherent aligned state per interval. The $k$ independent interval signs agree with probability exactly $2^{1-k}$.

| Depth | Independent signs needed in the bound | Maximum alignment probability |
|---:|---:|---:|
| 0 | 34 | $2^{-33}$ |
| 1 | 17 | $2^{-16}$ |
| 2 | 9 | $1/256$ |
| 4 | 5 | $1/16$ |
| 8 | 3 | $1/4$ |
| 16 | 2 | $1/2$ |
| 17 | 1 | $1$ |

The preparation takes place **before** sign conservation is required. It needs a schedule and energy outside the subsequent clock budget. A common global register, a biased initialization or nonlocal operations change the assumptions.

## 4. Measuring a relative sign with real preparations

The following finite detector tests a two-level input price. The [moving detector](../Meter/README.md) addresses feedback from the price of the coupled hop. Here we keep the **bare** price $P=I+X_S/2$ as the input to the scale rule. We use a reference $R$, meter $M$ and timing bit $B$. Tensor identities are implicit. With $|g|\le 2$ put
$$
D_g=Z_S+\frac g2 Y_SY_R,\qquad
H=3I+X_S+(I+D_g)X_M+2(I-X_B).
$$
The factor $g$ tests the strength of the coupling to a unit sign. Reciprocity would require $|g|=1$ in a perfectly calibrated apparatus. All terms together are real in the computational basis. The sign $Y_R$ is conserved. The bare term $3I+X_S=2P+I$ keeps the original exchange running during the read. Since $D_g^2=r^2 I$, $r^2=1+g^2/4$, and $X_S D_g=-D_g X_S$, the bottom energy is $2-\sqrt{1+r^2}>0$.

Initialize $M,B$ at zero. Use four real preparations of $S,R$,
$$
\rho_\pm=(I\pm Y_SY_R)/4,\qquad
\rho_{\uparrow,\downarrow}=(I\pm Z_S)/4 .
$$
The first two have identical maximally mixed individual states. Each is an equal mixture of two real Bell states selected by the sign of $Y_SY_R$. Neither preparation singles out an absolute direction. The controls give opposite classical readings.

Let $p$ be the chance of reading one on $M$ at duration $t$. Write $\omega=\sqrt{1+r^2}$, $c=\cos(\omega t)$ and $u=\sin(\omega t)/\omega$. In the two $X_M$ sectors the evolutions, omitting common phases and the independent clock, are

```math
U_\pm=e^{\mp it}\,[cI-iu(X_S\pm D_g)] .
```

For a real density matrix $\rho$, the real skew-symmetric product $X_S D_g$ has zero expectation. Expanding $`p=(1-\mathrm{Re}\,\mathrm{tr}(\rho U_-^\dagger U_+))/2`$ gives
$$
p=\frac{1-(1-2r^2u^2)\cos(2t)}2+cu\sin(2t)\langle D_g\rangle .
$$
The four ideal expectations are $g/2,-g/2,1,-1$. Consequently
$$
\boxed{\displaystyle g=\frac{2(p_+-p_-)}{p_\uparrow-p_\downarrow}}
$$
whenever the control difference is nonzero. The same formula holds after a common mixture of durations or a common affine change of readout. The timing bit flips at $\pi/4$. Conditioning on this independent bit can reweight a common time distribution. It does not itself trigger or store a read.

| Gain | $p_+$ | $p_-$ | $p_\uparrow$ | $p_\downarrow$ |
|---:|---:|---:|---:|---:|
| 0 | 0.500000 | 0.500000 | 0.781320 | 0.218680 |
| 1 | 0.617851 | 0.382149 | 0.735702 | 0.264298 |
| 2 | 0.617946 | 0.382054 | 0.617946 | 0.382054 |

These are model probabilities at $t=\pi/4$. The first pair nearly confuses gains one and two. The controls separate them. If all four probabilities have absolute error at most $\epsilon$, the ratio error is at most $8\epsilon/|\tilde p_\uparrow-\tilde p_\downarrow|$ for a nonzero measured denominator. This follows by bounding both contrast errors by $2\epsilon$. A vanishing denominator makes the test inconclusive.

**What this cannot decide.** An independent pickup multiplying only the $Y_SY_R$ channel by $k$ makes the entire generator identical to the one with gain $kg$. The controls cancel common response, while a different response to the two channels remains unidentifiable. Sign conventions also have to be held fixed. This finite example assumes its coupling and an initial preparation. It provides no empirical evidence for a gravitational sign or its calibration.

## Checks

[The 23 formal statements](Symmetry.lean) cover conjugation, reciprocity, conserved velocity entries, propagation of agreement along a row, sector pairing for an involutive reversal, portions of the preparation and detector algebra, and the ratio error. Orthogonality, energy counting, circuit support, clock reachability and the full unitary evolution also use written arguments. [The numerical checks](results.txt) include 72 reversal cases, 72 direct 16-state evolutions and their reverses, a six-site state and the complete schedule of 34 sites. The large clock bound uses the graph argument above. No laboratory observations enter these results.
