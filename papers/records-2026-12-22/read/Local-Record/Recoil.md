[All studies](../../ORDER.md) · [Original source](../../collection/Local-Record/Recoil.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The cost of accessing the surviving momentum

[Guide](README.md) · [Shrinking regions](Aperture.md) · [Noise threshold](Resolution.md) · [Checks](../../collection/Local-Record/aperture.py)

The optimal contrast of [Resolution](Resolution.md) allows any local effect. A real observer must implement an instrument. The following additional limit is a bound on the squared field disturbance, in energy units, for arbitrary sufficiently regular local instruments. For an important class of position readings it is **exactly the mean increase in free field energy**. For general operations it is not the same as work or net energy.

## 1. Cost definition

Use the free stage with weight $W^2$ and $\phi$ one receiving field. Its canonical momentum density is $\Pi=W^2\partial_t\phi$. At the reading slice take a region of length $w<\pi/2$ containing the causal footprint of the measurement, including reflected data if relevant. Use an instrument represented on this field and any other measured fields by local Kraus operators $K_j$, with $\sum K_j^\dagger K_j=I$. The index includes all outcomes and any discarded environment indices. Integrals replace sums for continuous outcomes. This describes terminal operations supported in that region. It also applies to an interaction-picture instrument whose relative evolution lies in that algebra.

For a normalized input $\psi$ at the reading, allowing purification, define the disturbance to this field as

```math
 {\cal D}(\psi)=\frac12\sum_j\int
   \left(W^{-2}\|[\Pi(x),K_j]\psi\|^2+
         W^2\|\partial_x[\phi(x),K_j]\psi\|^2\right)dx .
```

The integrand means squared norms of commutators as vector-valued functions, not squares of field distributions. Require the indicated commutator distributions to have these regularities, with weak differentiation, and the integrated zero-mode generators to have the common domains needed below. Otherwise no finite cost is assigned by this definition. The same expression follows from the change of each field operator under an apparatus unitary on a ready ancilla, expanding the norm of its difference on that initial state in a final pointer basis. Mixing Kraus indices by a fixed isometry does not change the sum. Only the disturbed field is charged here. An expensive input preparation or a memory outside the field can cost more.

## 2. A bound on the best decision

Compare a path of preparations generated at $T$ by displacing the **uniform momentum** by $s$ while leaving position fixed. The generator up to a sign in the final variables is

```math
 G=H P-Q(t)=\frac{1}{\sqrt\pi}\int\big(H\Pi(x)-\phi(x)\big)\,dx ,
```

where $H=\int_T^t W^{-2}$, $B=WH$, and $Q(t)$ is the uniform position coefficient. The generator is the negative of the original position. It is the same for every measurement time when pulled back to the end of the writing phase. This displacement path is a comparison of preparations, not a requirement to make a global intervention in the late region.

By local commutation, the two commutators with the field variables vanish off the footprint. A vector-valued function supported there has $L^2$ norm at most $w$ times the norm of its spatial derivative by integrating from an exterior end and Cauchy–Schwarz. This applies even if the other end touches a reflecting boundary. Cauchy–Schwarz on the region and on the two terms then gives

```math
 \sum_j\|[G,K_j]\psi\|^2
 \ \le\ \frac{2w}{\pi}\left(B^2+\frac{w^2}{W^2}\right){\cal D}(\psi). \tag{1}
```

Let $p_s$ be the probability of answering yes on this path. For an outcome group the square root of its probability is the norm of the column $`(K_j\psi_s)_j`$. Conjugate the column back along the displacement so its norm is unchanged. Its derivative has components given up to phase and unitary factors by $[G,K_j]\psi_s$. Thus the two-vector $(\sqrt{p_s},\sqrt{1-p_s})$ has speed bounded by the square root of (1). This argument requires strong absolute continuity along the path, automatic for the explicit smooth instruments below. The length on the positive quadrant of the unit circle is at least the angle between its endpoints. Write $d>0$ for the displacement range. A final Cauchy–Schwarz inequality gives

```math
 \boxed{\quad
 \frac1d\int_0^d{\cal D}(\psi_s)ds\ \ge\
 \frac{\pi\,|\arcsin\sqrt{p_d}-\arcsin\sqrt{p_0}|^2}
      {2d^2 w (B^2+w^2/W^2)} .\quad} \tag{2}
```

One may replace the angle by the absolute probability difference for a weaker bound since $|(\sin^2 x)'|\le1$. If both endpoint error probabilities are at most $\delta<1/2$, the angle is at least $\pi/2-2\arcsin\sqrt\delta$. This charges the mean cost over intermediate inputs or, consequently, the worst input. A large intermediate cost need not occur at either endpoint. The result is insensitive to a change of sign convention for the generator.

There is also a version without special message preparations. For any sequence of binary instruments on shrinking regions with $wB^2\to0$, suppose their disturbances are uniformly bounded along each fixed finite uniform momentum translation of each fixed smooth input in a dense linear subspace, for every receiving field. A uniform integral bound on each of those paths suffices. Apply (2) and polarization. Every weak limit of effects in the representation at $T$ commutes with all translations of each $P$. By [Aperture §2](Aperture.md) the limits already are functions of $P$ for $W=1$. For $W=\sqrt t$ the same holds in the subcritical case by [Resolution §§2–3](Resolution.md), with the vacuum auxiliary factors compressed back to the original representation. At critical scaling this compression still gives a function of $P$, by averaging it over the independent Gaussian. At infinite scaling it is a scalar. Every sequence admits a subsequence with a limit of the extended noise parameter. Hence all such effects have vanishing contrast for any two fixed normal states. The cost premise here is a uniform requirement on a family of inputs. It is stronger than knowing the cost on a single chosen message.

## 3. A matching instrument and three distinct regimes

For $`L=\sqrt\pi\,\phi(f)/H`$ let $f$ be a real smooth unit-integral profile scaled to a window of length $w$. Read $L$ with a Gaussian pointer of position variance $v>0$, zero mean momentum and momentum variance $1/(4v)$. Its coupling is the unitary generated by $L$ times pointer momentum. The field is unchanged in position. The momentum kick is $\pm\sqrt\pi f$ times pointer momentum divided by $H$. In this case the mean free field energy increases by precisely

```math
 {\cal D}=\frac{\pi}{8vB^2}\int f^2\,dx
        =\frac{\pi\|f_{\rm unit}\|_2^2}{8v w B^2}.
```

The cross term vanishes by independence and centering. The same identity between disturbance and mean added energy holds for real differentiable multiplication Kraus operators depending on a field position smearing with $\sum_j K_j^2=1$. The first-order terms cancel by differentiating that normalization. These statements concern the free Hamiltonian with a fixed subtraction at the reading. They do not include the construction of a causal device to collect regional information.

For displaced Gaussian momenta of fixed variance and $d>0$ in the subcritical regime, a fixed finite $v$ followed by a midpoint decision gives a contrast bounded away from zero. Equations (1)–(2) and this construction match in **scaling** as the delay grows. For $w=B^{-\alpha}$ with $\alpha>0$ the short-wavelength noise in Resolution vanishes in the normalized reading. The cost of any fixed positive endpoint contrast is bounded below in order by $B^{\alpha-2}$ on the stated path, and the Gaussian comparison costs that order. It decreases for $\alpha<2$, stays finite at $\alpha=2$ and diverges for $\alpha>2$. These are statements about a family of preparations and instruments. If $wB^2\to\infty$, one may even let $v\to0$ slowly to recover the ideal momentum experiment at bounded disturbance.

The classical exponential shrinkage of [Aperture §4](Aperture.md) has $wB^2\to0$ and $\log(1/w)/B^2\to0$. It sits in a revealing intermediate regime. The mathematical measurement algebra can still resolve the momentum distribution. A family of instruments with bounded disturbance over the specified calibration paths cannot sustain that discrimination. This is a model where operational access depends on what the observer is able to pay even before the extra stress of the measuring apparatus is restored.

The quantity in (1) is a deliberate choice. A general feedback instrument can return energy to the field, extract energy from the incoming preparation, or have correlations with the input. Its net energy change also has interference terms. Nothing here identifies (2) with a universal lower bound on work, entropy production or gravity.
