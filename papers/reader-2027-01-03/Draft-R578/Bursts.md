# Can a preferred grid hide from the sky?

**R578 · A conditional transfer of published photon timing limits**  
[Published inputs and caveats](Sky.md) · [Data](sky.csv) · [Pair calculation](bursts.py) · [Checked enclosure](cover.py) · [Independent rotation search](Orientation.md)

A single flash can travel down a symmetry axis and reveal nothing about a grid. A second flash whose line is neither parallel nor perpendicular forces at least one of them off an axis. This allows an orientation-independent test even if the directions of all the grid axes are unknown.

**Conclusion under the hypotheses below.** The four central directions and the published 99.5% likelihood limits give a minimum allowed scale of about $2.68\times10^9$ GeV in this template. The uncertainty in the emission process matters far more than the last digits of the geometric calculation. These are existing measurements reinterpreted with a new angular factor. They do not establish a grid or confirm the programme.

## 1. What is assumed about photons

The [unitary walk](Front.md) has a low-frequency branch satisfying

$$
 \cos(2\omega)=\prod_{j=1}^3\cos(2k_j).
$$

**Additional physical hypothesis.** Both photon polarizations obey this dispersion relation near the same node, in a common cosmological rest frame with fixed physical energy scale $\Lambda$. Use $E=\Lambda\omega$, $p=\Lambda k$ and $c=\hbar=1$. The axes have a common orientation maintained along all comoving sightlines. Use standard energy redshift and line-of-sight weighting, negligible source lag and the deterministic leading-order propagation model used for the published total-dispersion limits. Assume the timing estimator and calibration apply separately in each direction. Unknown source, intervening or detector delays could invalidate the transfer. The hypothesis requires additional physics linking this particular walk to a photon. In particular the spin labels of a quantum walk do not themselves supply Maxwell theory.

With $K=|k|$ and $n=k/K$, expansion through fourth order gives

```math
 \omega=K-\frac{2}{3K}\sum_{i<j} k_i^2 k_j^2+O(K^5),
 \qquad f(n)=1-\sum_j n_j^4,
```

$$
 E=|p|\left[1-\frac{f(n)}{3}\frac{|p|^2}{\Lambda^2}
       +O((|p|/\Lambda)^4)\right],\qquad
 1-|v_g|=f(n)(E/\Lambda)^2+O((E/\Lambda)^4).
$$

The angular derivative contributes a transverse velocity of order $K^2$, affecting the speed only at fourth order. Replacing the wave normal by the ray direction in $f$ also changes the speed only at that order. The deficit ranges from zero on axes to $2(E/\Lambda)^2/3$ along body diagonals. The sign is subluminal. A reversal of the ray leaves the score unchanged.

Thus for a source at redshift $z$ the additional arrival time of a higher observed energy $E_h$ relative to $E_l$ is, to leading order,

```math
 \Delta t=\frac{f(n)}{\Lambda^2}(E_h^2-E_l^2)
 \int_0^z\frac{(1+z')^2}{H(z')}\,dz'.
```

The quadratic group-speed coefficient in [Vasileiou and colleagues, equations 2–4](https://arxiv.org/pdf/1305.3463#page=3) is $3/(2 E_{\mathrm{QG},2}^2)$. With $L_i$ their lower limit on this energy parameter for source $i$, the corresponding individual lower limit is

$$
 \Lambda\ge L_i\sqrt{2f(Ru_i)/3},
$$

where $u_i$ are the [Fermi-LAT directions](https://www.openu.ac.il/personal_sites/yoni-granot/papers/LAT_catalog2013.pdf#page=23) and $R$ is one unknown rotation for the entire sky. This concerns the specified nonzero finite-spacing correction. The exactly affine [clock model](Rates.md) is a separate sector description. An exact all-energy affine law would be incompatible with a nonzero correction of this form for those very same modes.

## 2. Exact solution for any pair

For two unoriented lines let $\theta=\arccos|u_1\cdot u_2|$ and $\Delta=\min(\theta,\pi/2-\theta)$. Let $\alpha_i$ be the angle to the nearest coordinate axis. The line angle between those axes is zero or $\pi/2$, so the triangle inequality gives $\alpha_1+\alpha_2\ge\Delta$. Splitting the residual squared length between the other two coordinates gives

$$
 f_i\ge 2\cos^2\alpha_i\sin^2\alpha_i .
$$

For $\alpha_i\ge\pi/4$ also $f_i\ge1/2$, since no squared component exceeds $1/2$. The lower envelope is therefore nondecreasing if we cap the angles at $\pi/4$. To minimize the worse limit, distribute $\Delta$ between two angles $x$ and $\Delta-x$ and balance $L_1\sin(2x)=L_2\sin(2\Delta-2x)$. This gives the exact floor

$$
 \min_R\max_{i=1,2} L_i\sqrt{2f(Ru_i)/3}
 =\frac{L_1L_2\sin(2\Delta)}
        {\sqrt{3}\sqrt{L_1^2+L_2^2+2L_1L_2\cos(2\Delta)}} .
$$

It is attained with the rays in a coordinate plane. Place them on opposite sides of one axis for $\theta\le\pi/4$, or between two orthogonal axes otherwise. To allow angular errors of radii $\epsilon_i$, substitute $\max(0,\Delta-\epsilon_1-\epsilon_2)$ for a guaranteed lower bound within the specified circles. Parallel and perpendicular pairs correctly give zero.

The strongest central pair is **GRB 090510 and GRB 090926A**, about $41.71^\circ$ apart. The [calculation](bursts.txt) uses the rightmost positive-sign quadratic column of [Table IV](https://arxiv.org/pdf/1305.3463#page=15) consistently and checks the result on 150,000 rotated pairs.

| Input choice | Guaranteed floor using the strongest pair, in billions of GeV |
|---|---:|
| Published 99.5% limits and central directions | 2.666 |
| Each direction within its tabulated statistical radius | 2.664 |
| Subtract one last displayed unit per limit and allow one degree each | 2.570 |
| Omit GRB 090926A due to spectral evolution concerns, nominal central inputs | 1.396 |
| Method averages under the paper's intrinsic-lag model at 95%, sensitivity only | 4.300 |

Selecting pairs requires accounting for all four sightlines. If the four marginal one-sided timing procedures each attain at least 99.5% coverage under the physical assumptions, simultaneous coverage is at least 98% by a union bound. No independence is required. This statement is conditional on fixed directions, applicable marginal procedures and the published timing model. It does not give 98% coverage against astrophysical systematics, the tabulated localization uncertainties or arbitrary emission lags. [Details and primary sources](Sky.md). A lower limit after dropping one source is a sensitivity analysis. Arbitrarily chosen source lags can cancel the propagation shift entirely.

## 3. All directions together

For the four central printed inputs, minimize the largest of the four limits over the same rotation. An independent [constrained search](Orientation.md) found a nearly hiding orientation with three active bursts. We then obtained the following independent enclosure using outward integer intervals.

$$
 2.684700\times 10^9 < \min_R\max_i L_i\sqrt{2f(Ru_i)/3}
                      < 2.684750\times 10^9\ {\rm GeV}.
$$

The digits here specify the accuracy of the minimization for fixed table entries. They carry no extra observational precision.

**Verification.** Use units of $10^{10}$ GeV. A score below 0.269 places GRB 090510 within 0.04 radians of an axis by the inequality in section 2 with $L=6.4$. Rotate the labels of the axes to make that axis positive $z$. Start with an orthonormal frame whose third row is this source direction, and whose first row is the eastward tangent. Any remaining rotation can be written $R_z(c)R_y(b)R_x(a)$. The final $z$ component of that ray is $\cos a\cos b$, so in the local Euler chart both $|a|,|b|<0.04$. Cube symmetry reduces $c$ modulo $\pi/2$ to $|c|\le\pi/4<0.786$. Reflections need no separate search because the score is unchanged by coordinate sign flips.

[The enclosure code](cover.py) encloses $\pi$ via Machin's identity and alternating arctangent series. For sine and cosine it uses Taylor polynomials with Lagrange error below one integer unit at scale $10^{16}$ and expands centre values by the maximum distance to a box endpoint. Both derivatives have magnitude at most one. All interval products and divisions round outwards. For $x,y,z$ the three squared components, the score squared is $4L^2(xy+xz+yz)/3$. We also use $x(1-x)+yz$ whenever $x\le 1/2$ throughout a box, and similarly for the other coordinates. Each rejected box has at least one score above the proposed floor. The upper witness is one explicit Euler triple recomputed by interval arithmetic. [Run record](cover.txt). Neither optimizer convergence nor random sampling enters this enclosure.

## 4. A test that would discriminate

With a fixed nonzero effect, a new sample must obey one common amplitude and rotation, the definite energy sign, the redshift factor and the quartic angular pattern. More generally one can allow an isotropic quadratic delay and ask whether the direction-dependent residual agrees with the rotated fourth-degree harmonic implied here. The mean of $f$ on the sphere is $2/5$, so the anisotropic residual is $f-2/5$. The coefficient of its isotropic companion is fixed in the pure model. A prospective study should freeze the candidate and source-lag model before using other events and refit photon-level likelihoods. A null result can raise the lower limit without excluding arbitrarily large $\Lambda$. The sky measurements provide no evidence for the clock premise, no measured value of $\Lambda$ and no determination of the particles or interactions.
