# A prior-art and proof audit of the two-qubit optimum

**R527 · Internal assessment · 31 December 2026**

The R526 paper argument survived this review. Its closest precedents are stronger than the original bibliography suggested. The six-edge result is already explicit for mixed states. The general optimum has an exact interpretation as a known function of an ellipse. A recent rigidity theorem for that function bears directly on the proposed inverse problem.

## 1. What the literature already supplies

* At four edges, the spin value is the [Horodecki criterion](https://doi.org/10.1016/0375-9601%2895%2900231-N). At six edges, [Zhang, Qiu and Chen, Appendix A, equation A1](https://advanced.onlinelibrary.wiley.com/doi/10.1002/adpr.202500105) give the mixed-state spin optimum from the two largest semiaxes. The paper also reports a photonic experiment on pure states. In our notation put $a=s_1$, $b=s_2$, $H=a^2+b^2$, $d=\sqrt{H^2-3a^2b^2}$. For $a>0$ their result is $M_6=2\sqrt3(H+d)/\sqrt{H+2d}$. The R526 solution agrees. One way to see it is to use the symmetric six-edge polar sequence $0,u,w,\pi/2,\pi-w,\pi-u,\pi$. Its conserved number gives $\sin w=(b/a)\cos u$. Stationarity at $u$ gives $\sin u=1-\cos w=b^2/(a^2+d)$. Substitution in the score gives A1. Semiaxes are nonnegative singular values. Allowing constant responses adds the classical option of 4.
* [Xiao et al., theorem 1](https://arxiv.org/pdf/2305.14084) give the ceiling $aL\cos(\pi/L)$ and a saturation analysis. Repeated leading singular values attain this spin bound. With $`0<b<a`$ increasing the transverse coupling strictly improves the pinned solution on its interior edges. Thus equality cannot hold there.
* The elliptic planar stationary family is precisely the one in [Lakshmanan and Saxena, equation 50](https://arxiv.org/pdf/0712.2503#page=15), up to reflection, phase and axis names. They credit earlier discrete-spin work. The relevant additional steps are global maximality under the signed closure, planarity from arbitrary directions and the treatment of general binary measurements.

## 2. The exact relationship to elliptic billiards

Let $\beta_{a,b}(\rho)$ use [Bialy's positive sign](https://arxiv.org/pdf/2209.12765#page=3) for the mean chord length of the periodic billiard polygon in an ellipse with semiaxes $a,b$ at rotation number $\rho$. The R526 spin maximum $M_L$ satisfies

```math
\boxed{\quad M_L=(L/2)\,\beta_{a,b}(1/2-1/L).\quad}
```

Here $a\ge b>0$. The limiting rank-one case is handled below. At $L=4$ this uses a rectangle and at $L=6$ a triangle. At $L=8$ the rotation is $3/8$, so replacing the orbit by an ordinary convex octagon would give a different answer.

To understand the factor, eliminate each odd vector by aligning it with its local field. In the optimal plane the result is the sum of $`\|T(n_{2j}+n_{2j+2})\|`$ with $T=\mathrm{diag}(a,b)$ and $n_L=-n_0$. These are chord lengths between the successive points $(-1)^j T n_{2j}$. If $L/2$ is even the path closes at the antipode and must be doubled. The identity below gives a direct check that selects the correct rotation and avoids assuming that a stationary orbit is globally optimal.

**Derivation.** Rescale to $a=1$, $V=b/a\in(0,1)$, and let $t$ be the first polar angle from R526. Put

$$
\lambda=V^2\cos^2 t,\qquad g=\sqrt{1-\lambda},\qquad
k=\sqrt{1-V^2}/g,\qquad \phi=\pi/2-t .
$$

Here $k$ is the elliptic modulus. Write $F,E$ for the standard Legendre integrals and $K=F(\pi/2,k)$. R526's coordinate becomes $g F_t(u)=K-F(\pi/2-u,k)$. Thus $F(\phi,k)/(2K)=1/2-1/L$, precisely the rotation formula of [Bialy, section 7](https://arxiv.org/pdf/2209.12765#page=12) for caustic parameter $\lambda$. With $p=2K/L$ and $u_j=K-jp$ the optimal vectors are $`(\mathrm{sn}\,u_j,\mathrm{cn}\,u_j)`$. The quarter-period identities give $`\mathrm{dn}\,p=V`$, $`\mathrm{sn}\,p=g`$ and $`\mathrm{cn}\,p=V\cos t`$.

Write $Z$ for Jacobi zeta. By the [addition identities](https://dlmf.nist.gov/22.8) and [zeta conventions](https://dlmf.nist.gov/22.16.iii), the contribution between parameters $u,u+p$ is

```math
\mathrm{sn}\,u\mathrm{sn}(u+p)+V\mathrm{cn}\,u\mathrm{cn}(u+p)
=V\mathrm{cn}\,p+g[Z(u)+Z(p)-Z(u+p)] .
```

The zeta differences vanish on summation because $Lp=2K$. The average edge contribution is $`V\mathrm{cn}\,p+gZ(p)=\cos t-gZ(K-p)`$. Using $Z(K-p)=E(\phi,k)-2\rho E(\pi/2,k)$ and the caustic perimeter $4gE(\pi/2,k)$ gives exactly half of Bialy's Corollary 2.2. Scaling restores $a$. The circular endpoint follows directly from equal spacing. This check uses the spin pattern in equation 50 of Lakshmanan and Saxena and evaluates the sign of the energy independently.

**Inverse consequence.** [Fierobe, theorem 1, March 2026 preprint](https://arxiv.org/pdf/2603.09439#page=2) proves that two distinct positive rotation numbers with matching Mather function values determine an ellipse up to isometry. Its convention for $\beta$ is the negative of Bialy's. Therefore **any two distinct exact spin maxima** of the same two-qubit state determine its two leading singular values in the nondegenerate ellipse regime. This application depends on the R526 bridge. It does not imply tomography of the full state.

For lengths $`m<n`$, the ratio $M_n/M_m$ depends continuously on $V$. On $`0<V\le1`$ it is injective by rigidity after scaling one ellipse to match the first score. The rank-one endpoint has ratio $(n-2)/(m-2)$, while the circular endpoint has $n\cos(\pi/n)/(m\cos(\pi/m))$. The latter is strictly smaller since $x\cos(\pi/x)/(x-2)$ decreases for $x\ge4$ by differentiation. Continuity and injectivity thus give strict decrease including the rank-one endpoint. Two zero spin maxima mean $a=b=0$. Scores censored at the constant strategy or achieved without any guarantee of optimality cannot be treated as those two maxima.

## 3. Counterexample to an overbroad reading of earlier work

[Bharti, Ray and Kwek, section 3.4, equations 19–27](https://www.mdpi.com/1099-4300/21/2/134) analyze the settings that maximize the unrestricted quantum violation. Their extremal eigenvalue condition must retain that setting qualification. It cannot be used as a test for violation when settings are tuned to the state.

Take the mixture of $|\Phi^+\rangle$ and $|\Phi^-\rangle$ with probabilities $3/5$ and $2/5$. Its extremal density eigenvalue difference is $3/5$, below the six-edge threshold $2/3$. Its $ZZ$ and $XX$ correlations are 1 and $1/5$, with zero cross terms. Take the consecutive observables, including the final relabelled endpoint,

$$
Z,\ Z,\ Z,\ (24Z+7X)/25,\ X,\ (-24Z+7X)/25,\ -Z .
$$

Their six signed correlations sum to $2+48/25+14/125=504/125>4$. The strict margin survives small perturbations making repeated settings distinct. Inserting any even number of extra initial $Z$ settings preserves the excess over the local bound. The ratio of score to length still tends to one.

## 4. Proof review and priority

The review checked the deterministic-setting reduction, vanishing local fields, zero entries in the strong coordinate, repeated singular values, phase translation and multiple winding. No fatal gap was found. In the phase translation argument a neighbour $b$ on the forward branch has $\partial_b K=f_a(b)<0$. The other neighbour has the opposite sign, which makes the angular gradient zero throughout the translation, including when a setting passes a pole. The negative-index step only constrains the two transverse columns at the axial comparison matrix. The displayed family in R526 is not a uniqueness claim about the experimental apparatus.

The search included chained Bell, multisetting CHSH, even-cycle correlation, ellipse perimeter, Poncelet billiards, Mather rigidity and stationary anisotropic spin formulations. It found no earlier general two-qubit Bell statement at every finite even length in the sources reviewed. Negative search results establish no priority. The six-edge formula, elliptic spin family, billiard action and two-rotation inverse rigidity all merit explicit credit. The part worth external review is the exact connection from the full fixed-state Bell optimization to that action, with the control and access assumptions stated.


[Independent quadrature script](billiard.py) · [42 comparisons](billiard.txt) · [Direct monotonicity proof](Inverse.md)
