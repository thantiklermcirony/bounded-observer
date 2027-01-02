# An allowed interaction at the recoil crossing

**R579 · A three-dimensional example and a finite box**  
[Recoil calculation](Recoil.md) · [Eight-state pencil](Neutral.md) · [Arithmetic and spin check](vertex.py) · [Results](vertex.txt)

An energy coincidence can have zero transition amplitude. In the coupled example from the recoil study, a spin-independent two-body interaction gives a nonzero matrix element. We also give a periodic box with finitely many momenta in which the same kind of transition is exactly resonant for the free generator.

## 1. States and interaction

Use the [eight-state model](Neutral.md) with $m=13$, $d=3$ and $\eta>0$. Label a momentum along the third axis by a signed number $p$. In the middle-spin projection $\sigma_z=\epsilon=\pm1$ the remaining four components have the real symmetric generator $h(\epsilon p)$, where

$$
 h(x)=Z\otimes(mI+dZ)+\eta I\otimes X+x X\otimes I.
$$

Write $r^2=d^2+\eta^2$, $R(x)=\sqrt{m^2 r^2+\eta^2 x^2}$ and $E_\pm(x)=\sqrt{x^2+m^2+r^2\pm2R(x)}$. The energies at a fixed spin are $\pm E_+,\pm E_-$. Consider the following transition between occupied single-particle modes, leaving all other occupations unchanged.

| Mode | Momentum | Middle spin | Energy | Internal wave |
|---|---:|---:|---:|---|
| Incoming extra carrier | $88$ | $+$ | $E_+(88)$ | $u$ |
| Initially filled level | $-s$ | $-$ | $-E_-(s)$ | $w$ |
| Outgoing extra carrier | $88-2s$ | $+$ | $E_+(88-2s)$ | $v$ |
| Newly occupied level | $s$ | $-$ | $E_-(s)$ | $z$ |

Assume an added spin-independent translation-invariant density interaction between pairs, with real even Fourier coefficient $\widehat V(k)$ nonzero at the relevant transfer. In the box convention take the matrix element between ordered product waves of equal total momentum to be $g\widehat V(k)$ times the product of their internal overlaps, where $k$ is the transfer to the first particle. The volume factor is absorbed in $g$. The interaction vanishes between different total momenta. This specifies a Hermitian two-body operator. One may choose $\widehat V=1$ on the finite set of transfers.

Antisymmetrizing the incoming and outgoing waves subtracts the term with the two incoming labels interchanged. In a determinant with spectator occupations, these are still the only two assignments that can connect the states because both changed occupations must be replaced. The exchange term contains $\langle v,w\rangle\langle z,u\rangle=0$ by orthogonal middle spins. Thus, up to determinant ordering sign, the matrix element is

$$
 g\widehat V(2s)\langle v,u\rangle\langle z,w\rangle .
$$

This calculation adds a specified coupling. The free pencil alone does not implement this transition.

## 2. Why the internal factor cannot vanish here

For $x>0$, $h(x)$ has nonnegative off-diagonal entries and a connected graph of positive entries, from $x$ and $\eta$. A real unit vector maximizing its Rayleigh quotient can be replaced by its componentwise absolute values without decreasing the quotient. A zero entry of the resulting nonnegative eigenvector would force every adjacent entry to vanish by the eigenvalue equation. Hence every entry is positive. The top level is simple within each spin. Choosing this orientation at the two positive carrier momenta gives $\langle v,u\rangle>0$.

For the particle and hole, let $a$ be a unit eigenvector of $h(s)$ at $E_-(s)$. Conjugation by $Z\otimes I$ sends $h(s)$ to $h(-s)$, and $Y\otimes Z$ anticommutes with $h(s)$. Dropping the common middle-spin factor, take $z=(Z\otimes I)a$ and $w=(Y\otimes Z)a$. Thus

$$
 |\langle z,w\rangle|=|\langle a,(X\otimes Z)a\rangle|
 =\frac{s m d}{E_-(s)R(s)} .
$$

To verify the last equality put

```math
 F=md\,I\otimes Z +m\eta\, Z\otimes X+\eta s\,X\otimes X .
```

Then $F^2=R(s)^2 I$, and $h(s)^2=(s^2+m^2+r^2)I+2F$. The rank-one projector onto $a$ is $(I-F/R)(I+h/E_-)/4$. The coefficient of $X\otimes Z$ in $Fh$ is $s m d$. The other terms of the projector have no such coefficient, so taking its trace against $X\otimes Z$ gives the claimed magnitude. This is strictly positive for these parameters.

## 3. The continuum crossing persists off the axis

At $\eta=4$ the [recoil root](Recoil.md) has $s\simeq21.290203833$. The absolute internal overlaps are about 0.996512 and 0.372456. Their squared product is about **0.137758**. This is a dimensionless factor in the matrix element squared.

The crossing is transverse. Define $G(s)=E_+(88-2s)+2E_-(s)-E_+(88)$. Its derivative is $2(E_-'(s)-E_+'(88-2s))$ and $E_\pm'(x)=x(1\pm\eta^2/R(x))/E_\pm(x)$. On $21.29\le s\le21.30$ the [rational bounds](vertex.py) give $G'(s)<-0.13$. To vary the momenta in three dimensions, take the filled momentum $a-s e_3$ and promoted momentum $a+s e_3+b$ for a small three-vector $a$ and transverse two-vector $b$, adjusting the outgoing carrier to conserve momentum. The implicit function theorem gives $s$ as a smooth function of these five small variations. The energy eigenspaces admit continuous local choices of internal vectors by projecting the original vectors and normalizing. For a continuous potential nonzero at the crossing, the antisymmetrized matrix element stays nonzero in a neighbourhood on this energy surface. There is no inferred numerical decay rate or observed event.

## 4. Exact resonance in a finite box

Take integer momentum labels along the chosen axis up to a cutoff of at least 88 in each sign, for instance Fourier modes on a periodic box of side $2\pi$ in the chosen units. Compress the interaction to the retained modes while keeping exact additive momentum selection. This is a finite spectral model. It carries no claim of an exact microscopic light cone after the cutoff.

Choose $s=22$. The resulting energy margin is

$$
 E_+(44)+2E_-(22)-E_+(88).
$$

As a function of $\eta$ it is positive at 3.90 and negative at 3.94. Outward rational enclosures of the square roots and continuity give an exact zero within the [bracket](vertex.txt) of width below $10^{-12}$ near $\eta=3.9377877398$. This is a **tuned second model**. The previous continuum example used exactly 4. The four labels $88,-22,44,22$ now match in free energy and total momentum. The squared overlap factor at the numerical root is about 0.135824. Its nonvanishing follows analytically from section 2 throughout the bracket.

For a finite collection of fermionic modes take the negative levels filled and add the incoming upper carrier. The final determinant replaces the two listed incoming occupations by the two listed outgoing ones. Let $H_0$ be the additive free generator and $H_{\rm int}$ the chosen pair interaction. The two determinants are orthogonal and the off-diagonal element of $H_0$ vanishes. Therefore

$$
 |\langle f|e^{-it(H_0+H_{\rm int})}|i\rangle|^2
 =t^2|g\widehat V(44)|^2|\langle v,u\rangle\langle z,w\rangle|^2+O(t^3).
$$

The Taylor coefficient alone would also be nonzero away from resonance. The extra consequence of exact free degeneracy is that the first-order interaction-picture integral between these two states has no oscillatory suppression and is proportional to $t$. This statement concerns a perturbative term. Degeneracies involving other modes, energy shifts at nonzero coupling, preparation and depletion matter for prolonged evolution. Whether this kind of instability occurs in nature remains open.
