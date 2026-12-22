[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/One-comparison.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One comparison across nearby preparations

**21 December 2026 · Research note · [D] analytic argument with exact arithmetic checks**

[Return to the audit](README.md) · [Rank check](../../collection/Referee-Audit/one_probe.py) · [Local apparatus check](../../collection/Referee-Audit/pair.py) · [Original joint theorem](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/JointLaw.md)

## The question the reviews exposed

The original local selection argument asked for mechanical comparisons on twenty normals, plus two light polarizations on seven directions. How many *different instructions* does one laboratory need if it can repeat an instruction under varying background conditions? This differs from the question of how many observations identify an unrestricted response at one event.

Within the original smooth covariant class there is a surprisingly short answer. Use **one paired change, always with the same components in the laboratory frame**. Require it to be possible on an open set of backgrounds. The paired change can even be specified with unknown, fixed positive speed ratio $s$. If the electric current is nonzero somewhere, the only consistent ratio is $s=1$. The same response constraints used to select the Einstein and Maxwell equations then follow.

This is a reduction in the number of distinct test shapes. It makes a substantial physical demand on the preparation of backgrounds. It is not a one-shot experiment, a proof of experimental feasibility or a derivation of the class from exchange positivity.

## 1. What goes in

Retain the hypotheses of the linked paper on the local functions, differentiability, covariance and force balance. Use a four-dimensional Lorentzian metric in an inertial frame calibrated by matter, signature $(+---)$, Levi-Civita connection, one field $F=dA$, and $H=\nabla F$. Keep the connected open domain of accessible triples $(R,F,H)$ in their algebraic spaces. In particular every triple admits compatible data through the derivative of the stress equation. Write

```math
 T=P(g,R,F),\qquad j=J(g,R,F,H),\qquad
 \nabla_\mu T^{\mu\nu}=F^\nu{}_\rho j^\rho .
```

$P$ is symmetric and $C^3$, $J$ is $C^1$. The response has no additional preferred vector, memory or unmeasured field. Equivariance holds when the arguments and their sufficiently small Lorentz transforms are within the domain. Assume some $j\ne0$. A nondegenerate gravitational response is needed later to define a gravitational coupling.

**Replace both directional test lists** with the following single access assumption. Fix calibrated units, $s>0$, and

$$
 t=(1,0,0,0),\quad x=(0,1,0,0),\quad \ell=(s,0,0,1),\quad a=x .
$$

Here $s$ is the frequency to spatial wave number ratio of the prescribed field pattern in matter units. A local derivative pattern need not be a freely propagating wave. Use the linearized curvature symbol

```math
 Q(k,h)_{abcd}=k_a k_c h_{bd}-k_b k_c h_{ad}-k_a k_d h_{bc}+k_b k_d h_{ac}.
```

At each background there are two compatible local preparations with **identical** $g,R,F,j$ at the event and the following differences, in a common frame,

```math
 \Delta\nabla R=u\,t\otimes Q(t,x\otimes x),\qquad
 \Delta H=u\,b\,\ell\otimes(\ell\wedge a),\quad u\ne0 .
```

The nonzero relative scale $b$ is fixed with the necessary units. The overall size $u$ may vary. The condition only needs to hold across an open set of $R,F$ covering the target domain's projection. The two points need not have identical $H$. The stress is the same because its specified arguments are fixed. Current equality is an actual restriction. The same components must work on nearby rotated and boosted **background data**, with the lab convention held fixed. Simply changing coordinates on one solution would supply no additional information.

## 2. How a single mixed change separates

Subtract force balance at the two events. Since the coefficients $P_R,P_F$ are identical there, the chain rule gives an exact equality, even for finite differences in the gradients,

$$
 A^\nu+bB^\nu=0,\quad
 A^\nu=t_\mu P_R[Q(t,x\otimes x)]^{\mu\nu},\quad
 B^\nu=\ell_\mu P_F[\ell\wedge a]^{\mu\nu}.
$$

At a fixed background apply the same test at nearby transformed backgrounds and transport the identity back by equivariance. Equivalently the linear functional of the paired change vanishes on the orbit of the displayed pair for all group elements close to the identity. It vanishes on the whole connected proper orthochronous Lorentz group. Indeed its entries are polynomials in the transformation matrix acting on these fixed tensors, hence real analytic on that connected group. This step needs no analyticity of $P$ in its arguments and no accessible large boosts.

Rotate by a half turn about the third spatial axis. $t,\ell$ stay put, $x$ and $a$ change sign. $A$ is unchanged and $B$ changes sign. Adding and subtracting shows $A=B=0$. Applying any further transformation to both test tensors yields the two separate identities throughout their respective orbits. This separation would be unjustified if the relative scale were allowed to vary arbitrarily with the background.

**Metric part.** Rotations fixing $t$ send $x\otimes x$ to the squares of all unit spatial directions. Their linear span contains all symmetric spatial strains. The other strain components have the form $t\otimes z+z\otimes t$ and give zero $Q$. Boosts and homogeneity give the same identity for every timelike normal. For each fixed strain it is a cubic polynomial in the normal. Vanishing on the open timelike cone gives

$$
 k_\mu P_R[Q(k,h)]^{\mu\nu}=0
$$

for every $k,h$. This is equation (5) of the original argument.

**The speed is forced in this class.** Suppose $s\ne1$. The covector $\ell$ is non-null. Its stabilizer moves $a$ through a set spanning $\ell^\perp$. In a timelike rest frame this is the span of spatial rotations. In a spacelike frame a rotation gives the two transverse spatial axes and a boost adds the time axis. Adding any multiple of $\ell$ to $a$ changes no wedge. Lorentz motion and homogeneity then give

$$
 k_\mu P_F[k\wedge v]^{\mu\nu}=0
$$

for every $v$ on an open cone of normals and hence for every $k$, by polynomiality. The coefficient array of $P_F$ is symmetric in the first two indices and, by polarizing this identity, antisymmetric in the first and third. Such an array is zero. Indeed the two words $(12)(13)(12)$ and $(13)(12)(13)$ implement the same transposition but give opposite signs.

Thus $P_F=0$. The curvature contribution to the divergence vanishes by the preceding metric identity, since symmetric third derivatives are spanned by cubes. It follows that $`F^\nu{}_\rho J^\rho=0`$ throughout the open domain. Full-rank antisymmetric fields are dense there. Continuity forces $J=0$ everywhere, contradicting nonzero current. Hence **$s=1$**.

**Optical part.** For $s=1$ spatial rotations send the ray to any spatial direction, and rotations about the ray supply both transverse polarizations. This gives equation (7) for all the required optical directions. It is a statement about the first derivative of stress. The argument does not assume that all independent experimental polarizations have already been prepared.

## 3. What follows, and what was checked

The [original elimination](../../collection/Referee-Audit/JointLaw.py) gives a ten-dimensional space of curvature derivatives and a six-dimensional space of field derivatives. Mixed derivative symmetry leaves one second-derivative direction among 416 coefficients. Constancy on the connected domain and frame equivariance give

$$
 T=\alpha G+\beta g^{-1}-c S,\qquad j^\nu=c\nabla_\mu F^{\mu\nu}.
$$

Here $S$ is the usual Maxwell stress. Only if $\alpha c\ne0$ do these define the nondegenerate Einstein–Maxwell system. The strengths and the cosmological term remain free. Both the velocity unit and the local Lorentz group came from the supplied matter metric. This does not derive special relativity or all signal velocities from boundedness.

[The rational calculation](../../collection/Referee-Audit/probe-results.txt) independently generates the linear span of the mixed test by applying three rotation and three boost generators to its tensor slots until the span stops growing. For $s=1,b=1$ the successive ranks are $1,7,27,60,73,76$. Of these 76 directions, 60 are curvature gradients and 16 are field gradients. The linear response has 260 coefficients.

| Tests on those coefficients | Rank |
|---|---:|
| Original metric part | 190 |
| Original optical part | 54 |
| Both original lists | 244 |
| Orbit of the single combined shape | 244 |
| Old and new equations stacked together | 244 |
| Rotations only, no boosts | 78 |
| Same test but a null metric normal along the light ray | 200 |

Matching the stacked rank establishes equality of the linear row spaces for the tested tensors. At $s=1/2,99/100,101/100,2$ the rank is 250, leaving just the ten curvature freedoms. The argument above covers all positive $s$. Exact equality can be poorly conditioned. The rank jump near unity is a reason to retain the more redundant measurements for noisy instruments.

## 4. Can an apparatus do this?

The [compact instrument calculation](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/clock-control-2026-12-20/ClosedRoom.md) supplies a local compatibility check *after* choosing the Einstein–Maxwell equations. Set their nonzero coefficients to unity. For the prescribed change at $s=1$, the photon contribution has vanishing Maxwell contraction and satisfies the cyclic identity. The necessary change in material stress gradient is

$$
 X=t\otimes DG[Q(t,x\otimes x)]-\ell\otimes DS_F[\ell\wedge a].
$$

Both contractions vanish. After lowering the output indices the room's inverse formula returns four real matter Hessian changes. [The check](../../collection/Referee-Audit/pair-results.txt) recovers $X$ exactly, verifies symmetry and the trace constraints on the Hessians, and covers the zero field and six independent field directions. This is sufficient for the affine dependence of $X$ on $F$. This local test uses the target equations deliberately. It establishes compatibility, with no claim that an actual apparatus can realize the preparation, that the global evolution has been solved for this pair or that the initial trace theorem selects it.

## 5. A near miss that exposes the cost

Let $q=F_{ab}F^{ab}/4$ and $f(q)=q+q^2/4$ in fixed units. Replace the field response by

```math
 S_f^{\mu\nu}=-f'(q)F^{\mu a}F^\nu{}_a+f(q)g^{\mu\nu},
 \qquad J^\nu=\nabla_\mu(f'(q)F^{\mu\nu}).
```

The cyclic identity gives $`\nabla_\mu S_f^{\mu\nu}=-F^\nu{}_\rho J^\rho`$ by the product rule. Use $P=G-S_f$. At each background one can choose a transverse polarization with $`F^{ab}(\ell\wedge a)_{ab}=0`$, one linear restriction on a two-dimensional plane. The ordinary null contraction and the extra derivative of $f'$ both vanish for this polarization. The paired variation therefore passes the local identities if its polarization is chosen *after* seeing the field.

It fails the fixed prescription. At $F_{01}=1$ with all other independent components zero and $\ell=(1,0,0,1)$, the $y$ polarization gives no change of current, while the fixed $x$ polarization gives $\Delta J^1=1/2$ at unit amplitude. The exact script checks both. This counterexample concerns the local response identities. It makes no claim about full instrument access for the nonlinear theory. The useful question is whether the same comparison survives changes of background, including ones that move the apparatus away from its favourable alignment.

The scope is classical. [ATLAS observed photon scattering](https://arxiv.org/abs/1904.03536) in a high-energy setting. A classical source-free linear field law cannot serve as the full photon sector at all energies. Deriving a controlled range of validity and the response beyond that range is a further task.
