[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/TwoMeasurements.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Separating curvature in the rods from curvature in the room

[Guide](README.md) · [Target metric](Target.md) · [Flat-target test](Clock.md) · [Checks](Checks.md)

The scalar fields have a metric specifying the energy cost of changing their values. Its curvature $\kappa$ need not be the spatial sectional curvature $k_c$ measured from small spheres around the observer. This note identifies which combination a single measurement would confuse.

## 1. Central expansion with a curved field metric

Use [Target](Target.md) with $S(f)=f-\kappa f^3/6+O(f^5)$, and work in any smooth rotationally symmetric launch with the same initial $nT=w,\ n\phi=0$ and uniform $J=a^3$. At the centre write
$$
 r=\ell-k_c\ell^3/6+O(\ell^5),\qquad
 f=a\ell(1+d\ell^2+O(\ell^4)).
$$
The invariant volume condition is $S(f)^2 f_\ell/r^2=a^3$. It gives $15d=\kappa a^2-k_c$. In the spherical action the angular and magnetic energy is
$$
 \mathcal W(f,r)=S(f)^2/r^2+g^2 W(f)^2/(2r^4),\qquad W'=S^2 .
$$
The ordinary gauge field can stay zero, and the scalar acceleration at launch is
$$
 n(n f)=f_{\ell\ell}+2\frac{r_\ell}{r} f_\ell-
      \frac{2SS'}{r^2}-\frac{g^2 W S^2}{r^4}.
$$
The lapse has no spatial gradient on this initial slice. Substituting the expansions and cancelling the regular radial singularities gives
$$
 \lim_{\ell\to0}\frac{n(n f)}{f}
    =10d+\frac43(\kappa a^2-k_c)-\frac{s^2}{3a^2}
    =2(\kappa a^2-k_c)-\frac{s^2}{3a^2}.
$$

At the centre $K$ is isotropic. The constraint there reads $3k_c+\theta^2/3=\rho_0$. The clock equation and Raychaudhuri equation give $n\log Z=-\theta$ and $n\theta=-\theta^2/3-w^2$ there at launch. In coordinates transported along clock normals the angular pair of labels and the radial derivative of $f$ contribute three times the displayed central ratio to $w^2\partial_T^2\log J$. The spatial volume contributes $-n\theta-\theta^2$. We obtain for **every such spherical launch**

```math
 \boxed{D_c=-w^2\partial_T^2\log J\big|_c
       =3a^2+s^2/a^2-6\kappa a^2.} \tag{1}
```

The centre must be regular. The derivative uses the internal clock and the invariant density. The flat-field result is [Clock (3)](Clock.md). This test alone confounds the magnetic source with the curvature of the field metric.

## 2. Remove the degeneracy on a minimum preparation

In addition assume the spatial metric attains the calibrated matter minimum. Equation (4) of [Target](Target.md) then gives $k_c=\kappa a^2-5s^2/(27a^2)$. Set $Q=s^2/a^2$ and $C=\kappa a^2$. The two tests are linear in these unknowns. Solving gives
$$
 \boxed{ Q=9(3a^2-D_c-6k_c),\qquad C=k_c+\frac{5}{27}Q .} \tag{2}
$$
In particular $D_c+6k_c\le3a^2$. Violation beyond all errors would reject at least one hypothesis of the joint test. For $a=w=1$ a flat material metric with $|s|=\sqrt7$ and a hyperbolic one with $\kappa=-1, |s|=1$ both give $D_c=10$. Their central spatial curvatures at the minimum are respectively $-35/27$ and $-32/27$. The second reading resolves this ambiguity. Neither reading gives the sign of $s$.

This is a poorly conditioned subtraction when $Q$ is small. Absolute error bounds $\epsilon_A,\epsilon_D,\epsilon_k$ on $a^2,D_c,k_c$ imply an error at most $9(3\epsilon_A+\epsilon_D+6\epsilon_k)$ on $Q$, and $\epsilon_k+5\epsilon_Q/27$ on $C$. The central expansion gives a consistency check through $w^2(\partial_T\log J)^2=3\rho_0-9k_c$. This last equality already follows from the centred Hamiltonian constraint. It is not a third independent measurement of the mixed law.

## 3. What counts as an independent test?

The density $J$ is measured using calibrated label volume. Its normalization and the clock must be known along the actual preparation. Inferring $k_c$ from the same assumed energy curve would be circular. Use a separate small-sphere area or volume measurement. Determine whether the configuration is a minimum from the strain and flux conditions, ideally using independent calibrations. A comparison with $g$ from the derivative of the mixed coefficient and with $\kappa$ from the field kinetic metric then overdetermines the two equations. This is a proposal for testing a specified model, not evidence that real laboratory clocks or cosmological scalar fields supply these controls.
