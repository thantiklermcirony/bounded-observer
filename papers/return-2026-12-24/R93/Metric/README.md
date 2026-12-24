# When does calibration fix the inertia ratio?

[Pair spectrum](../Pair/README.md) · [R91 Frame §4](../../R91/Frame/README.md) · [R91 Composition §§2–3](../../R91/Composition/README.md)

**A finite regrouping test fixes the price ratio. Turning that price into mechanical inertia requires a second hypothesis.** The distinction matters because identical rotors with additive energies can have any positive ratio.

Write $V=e^{i\theta}S$ with $S\in SU(2)$ and $-iV^\dagger\dot V=tI+\mathbf x\cdot\boldsymbol\sigma$. Thus $t=\dot\theta$ and $|\mathbf x|$ is the speed on the unit three-sphere. Fix these units by the implemented paths. Under internal conjugations a positive quadratic cost has the form

$$
Q=a t^2+b|\mathbf x|^2,\qquad a,b>0.
$$

This can be just the leading reversible cost measured near zero speed. Isotropy rotates $\mathbf x$ while fixing $t$, leaving both coefficients free. Diagonalize the active pair and put $r=|\mathbf x|$.

## Finite composition suffices

Assume a common calibration of the **ambient** modes. For a block diagonal infinitesimal drive, the cost is the dimension-weighted average of the separately centered block costs. Regrouping the same drive in a different calibrated basis preserves its cost. Apply this only to the splits below. The two-dimensional standard block at rate $z$ costs $\kappa z^2$ with $\kappa>0$ on the branch in question. A quadratic response at zero speed is enough. These are direct-sum experiments on generators. Simply adding the costs of two independent bodies gives no such rule.

* **Real four-mode implementation.** The two real rotation planes have rates $t+r,t-r$. Giving them the same calibration yields $Q=\kappa[(t+r)^2+(t-r)^2]/2=\kappa(t^2+r^2)$. Thus $b/a=1$.
* **Projective complex three-mode implementation.** The active rates relative to the reference are $t+r,t-r$. Removing the overall mean gives $z=(t/3+r,t/3-r,-2t/3)$. Put this centered triple beside its negative. The six-mode cost is $Q$ by quadratic reversal symmetry and block averaging. Regroup the same six rates into three traceless pairs $(z_j,-z_j)$. Their average cost gives

$$
Q=\frac{\kappa}{3}\sum_j z_j^2
=\kappa\left(\frac{2t^2}{9}+\frac{2r^2}{3}\right),\qquad b/a=3.
$$

No absolute phase, infinite family of apparatus sizes, or erasure test enters this restricted argument. R91 derives quadratic cost under broader composition hypotheses. Here the quadratic response is supplied. In the three-mode case the reference must participate in calibration. Treating the active pair in isolation removes the relative phase being priced.

## Smaller tests

Once the two-coefficient form holds, a single equality per branch suffices.

* In the real apparatus, compare co-rotation and counter-rotation of two unit-speed planes. Equal cost gives $a=b$. Reversing just one plane changes orientation and need not be an allowed internal symmetry.
* In the complex apparatus, apply a unit phase rate to one active mode alone, then to the reference alone. The respective costs are $(a+b)/4$ and $a$. Equal cost under this change of port gives $b=3a$. Internal rotations of the active modes do not exchange them with the reference.

There is also a test using the R91 return loss $L_v(X)=\lim_{s\to0}(1-|\langle v,e^{sX}v\rangle|^2)/s^2$ for skew generator $X$. Compare the unit central drive and the unit split drive with active rates $(1,1)$ and $(1,-1)$. Both losses are 1 for any real unit probe. For a complex probe with equal populations on the three ports, the variances of $(1,1,0)$ and $(1,-1,0)$ are $2/9$ and $2/3$. Requiring **the same measured cost per unit loss on these two drives** gives the respective ratios. This comparison needs no larger apparatus. Loss measurements alone cannot establish the equality.

## From price to the pair

Assume the kinetic energy of each material rotor is a common positive multiple of $Q$, with the same factor for both types of motion. Also assume two identical uncoupled kinetic terms. Then the one-rotor metric up to scale is $d\theta^2/\lambda+d\Omega_3^2$ with $\lambda=b/a$. For a prescribed relative velocity the two velocities, transported into a common frame, differ by that velocity. Conjugation preserves the norm. Minimizing their summed squares at fixed difference gives opposite half velocities, halving the metric without changing $\lambda$. On functions of the relative group element the two free Laplacians likewise contribute equally. The untwisted scalar quantization and the sector used in [Pair](../Pair/README.md) remain additional choices.

For a counterexample take $Q=t^2/2+|\mathbf x|^2$ on either implementation and add the two identical costs. This positive bi-invariant metric descends through $(\theta,S)\sim(\theta+\pi,-S)$, respects the internal symmetries and gives $\lambda=2$. It fails the corresponding ambient regrouping test. Even if the **calibration** passes every R91 test, the **material** could still have this kinetic energy unless the price-to-inertia hypothesis is imposed. A comparison of reversible work stored at small calibrated speeds, independent of the proposed spectral gaps, would test that hypothesis at the level of ratios.
