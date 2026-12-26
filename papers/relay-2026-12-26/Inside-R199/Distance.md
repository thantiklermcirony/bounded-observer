# Hyperbolic velocity geometry in a model with the wrong particle law

**Daniel John Murray · The Bounded Observer · R199 · What two field records have in common**

[Guide](README.md) · [Window theorem](Window.md) · [Particle test](Velocity.md) · [Calculation](distance.py) · [Results](distance.txt)

Imagine the field surrounding a moving charge as a record of its motion. Compare two such records without first converting either one to a speed. What kind of distance do they encode?

**In this model it is a monotone function of hyperbolic distance in velocity space.** With ordered collinear preparations one can even calibrate the unknown overall strength. Yet the [same dynamics](Velocity.md) can violate the relativistic energy law. This is a specific reason why the geometry of an observation and the dynamics of its source must be derived separately.

The angular factor has a history. Related formulas occur in the [massive cusp calculation of Korchemsky and Radyushkin](https://arxiv.org/pdf/hep-ph/9203222#page=6) and [Carney and colleagues on infrared quantum information](https://arxiv.org/pdf/1706.03782#page=3). We derive the normalization for the shell record, then consider calibration and an independent consistency test.

## 1 · The observable

Use the massless spectral windows of [Window](Window.md). Compare two charges of the same coupling in different preparations, with dressed velocities $v,w$. Fix the log width $T=\log(R/\rho)>0$. Take $R$ to zero, $\rho=R e^{-T}$ and energy window $\eta=o(\rho)$. Identify the two transverse mode spaces in the same charge-relative convention. For the two reduced shell states $\sigma_v,\sigma_w$ consider the comparison

$$
 P_{vw}=\mathrm{Tr}(\sigma_v\sigma_w).
$$

This is a swap expectation on independently prepared copies. It needs coherent access to two field records with common phase and mode conventions. The antisymmetric outcome has probability $(1-P_{vw})/2$. Counting individual photons at a distant detector is a different operation. Holding $T$ fixed prevents all distinct pairs from simply going to zero overlap.

Each shell state approaches a coherent state in trace distance by (1) of Window. Its comparison with any fixed density operator changes by at most that distance, since a density operator lies between zero and the identity. Hence the total additive error is at most $L_v+L_w$ in that notation. In the limit

$$
 P_{vw}\longrightarrow \exp[-T C(v,w)],\qquad
 C(v,w)=|g|^2\int_{S^2}\left|\Pi_u\left(
 \frac{v}{1-u\cdot v}-\frac{w}{1-u\cdot w}
 \right)\right|^2d\Omega .
$$

Here the radiation speed is one, $\Pi_u=I-uu^T$, and $g$ is constant below the cutoff. No transformation law for the particle energy has entered. When the limiting overlap is tiny, recovering its logarithm can be very expensive. For absolute error $`\epsilon<P`$ in an ideal overlap $P$, the inferred negative logarithm has error at most $\epsilon/(P-\epsilon)$ by the mean value theorem. One can shorten the log width if necessary.

## 2 · Integrating over directions

Define $\gamma_v=(1-|v|^2)^{-1/2}$, $U=\gamma_v(1,v)$, $W=\gamma_w(1,w)$ and the bilinear form $[a,b]=a_0b_0-\mathbf a\cdot\mathbf b$. These are convenient algebraic variables in the already radiation-calibrated coordinates. They make no assumption that boosts are symmetries of the Hamiltonian. With $N=(1,u)$, define

$$
 J=\frac{U}{[U,N]}-\frac{W}{[W,N]},\qquad
 \cosh\chi=[U,W]=\gamma_v\gamma_w(1-v\cdot w).
$$

Since $[J,N]=0$, the squared transverse magnitude in the integrand is $-[J,J]$. Direct polar integration gives $\int d\Omega/[A,N]^2=4\pi/[A,A]$ for $A_0>|\mathbf A|$. Thus each diagonal integral is $4\pi$. For the cross term use the elementary parameter integral for the product of two positive denominators,

$$
 \int_{S^2}\frac{d\Omega}{[U,N][W,N]}
 =4\pi\int_0^1\frac{dt}{1+2t(1-t)(\cosh\chi-1)}
 =4\pi\frac{\chi}{\sinh\chi}.
$$

The last step sets $y=2t-1$ and uses $\mathrm{atanh}(\tanh(\chi/2))=\chi/2$. The result including the two cross terms is

$$
 C(v,w)=8\pi|g|^2 f(\chi),\qquad f(x)=x\coth x-1,\quad f(0)=0.
$$

The distance $\chi$ is that of the unit future hyperboloid. The derivative of $f$ is positive for $x>0$ since $\sinh x\cosh x>x$. Locally $f(x)=x^2/3+O(x^4)$. To second order the distance between $v$ and $v+dv$ has square

$$
 d\chi^2=\frac{|dv|^2}{1-|v|^2}+\frac{(v\cdot dv)^2}{(1-|v|^2)^2}.
$$

At low speed ordinary squared differences approximate this expression. Farther out the same difference in speed can have a larger effect. Along one axis the velocities $0,\tanh(0.5),\tanh(1)$ differ by 0.462117 and 0.299477. Both steps have distance 0.5 and the same ideal field comparison. This result concerns velocity space. Neither the spatial geometry of the universe nor cosmological curvature follows from it.

## 3 · Calibrating the unknown strength

Suppose three distinct velocities are known to be collinear in velocity coordinates and ordered, with equal comparisons between successive neighbors. For example a rotation-symmetric apparatus could supply the axis while independent preparations scan the middle point. Accessibility of such a triple is a separate condition. Write $D_{ij}=-\log P_{ij}$ for ideal limiting values at common width. Strict monotonicity forces equal rapidity gaps $x,x$. Then

$$
 \frac{D_{13}}{D_{12}}=\frac{f(2x)}{f(x)}
 =1+\frac{x\tanh x}{f(x)} .
$$

This ratio decreases strictly from 4 to 2. To check, differentiate $f(x)/(x\tanh x)=\coth^2 x-\coth x/x$. After multiplication by $x^2\sinh^3 x/\cosh x$ the derivative is $\sinh^2 x+x\tanh x-2x^2>0$. The inequality follows from $\sinh^2 x>x^2+x^4/3$ and $\tanh x>x-x^3/3$, the latter by comparing derivatives using $`\tanh x<x`$. The endpoint limits follow from the series at zero and $\coth x\to1$ at infinity.

Thus a compatible ratio fixes $x$ uniquely, then $D_{12}/f(x)$ fixes $8\pi |g|^2T$. It also gives a test without fitting any mass. A ratio outside $(2,4)$ is incompatible with the assumptions for a finite nonzero gap. Both endpoints are poorly conditioned. Unequal calibration across comparisons or an unverified ordering can spoil this inference.

## 4 · A comparison to withhold

For additional preparations use the inferred scale $k=8\pi|g|^2T$ and form the matrix $G_{ij}=\cosh(f^{-1}(D_{ij}/k))$. In three spatial dimensions $G$ has rank at most four with at most one positive and at most three negative eigenvalues. This follows immediately by writing it as the Gram matrix of the $U_i$ for the displayed bilinear form. If four anchors have nonsingular Gram matrix $G_A$, two further records must satisfy

$$
 G_{56}=G_{5A}G_A^{-1}G_{A6}.
$$

This predicts a comparison not used to reconstruct either record. The four anchors span the four-dimensional ambient space, so the equation follows by expanding record 6 in that basis. Changing all anchors by one common future-preserving Lorentz transformation leaves every comparison unchanged. Conversely, two full spanning configurations with the same comparisons are related by such a transformation since the linear map taking the first basis to the second preserves the Gram matrix.

[The numerical study](distance.txt) checks 120 non-collinear direct angular integrations and common boosts, recovers 180 synthetic spacings and coupling scales, and predicts 148 withheld comparisons using well-conditioned anchors. The comparisons are synthetic. The paper establishes a conditional test of a record geometry. To obtain a physical relativity principle one must still show why the transformations of **record comparisons** extend to translations, interactions and the motion of a material clock. The counterexample in this same package demonstrates the gap.
