# What the three proposed resolutions establish

**R566 · Independent audit · 2 January 2027**  
[Exact counterchecks](verdict.py) · [Output](verdict.txt)

The reader's script check_milestones_1_2_3_resolutions.py ran 3/3, with the transcript matching after outer whitespace removal. The copied source SHA-256 was 850fe6d51f63873b4b412a219b22de35801cacbd1cadcc3321beb856253abd26. The results below distinguish its calculations from the mechanisms they were meant to establish.

## M1. Photon dispersion under an assumed Maxwell law

For a nonzero difference vector $K_i=1-e^{-iak_i}$, the script constructs $`\|K\|^2 I-KK^\dagger`$. It has one null direction and two exactly equal transverse eigenvalues by projection. At zero momentum the whole matrix vanishes. The long-wave speed is isotropic in this harmonic model. For fixed direction $\hat k$ and unit limiting speed,

$$
\frac{\omega}{|k|}=1-\frac{(a|k|)^2}{24}\sum_i\hat k_i^4+O((a|k|)^4).
$$

The coefficient is $-1/24$ on an axis and $-1/72$ on the body diagonal. On a periodic cube of side six lattice units, momenta $(3,0,0)$ and $(2,2,1)$ in units $\pi/(3a)$ have equal length but $a^2\omega^2=4,7$ respectively. Degeneracy of polarizations is therefore compatible with directional dependence.

The test begins after choosing three dimensions, a gauge constraint and the quadratic kernel. Even an exact unitary rotor satisfying $[E,U]=U$ cannot fit into a nonzero finite dimension, since $U^\dagger E U=E+I$ contradicts the trace. A spin realization needs its own derivation. [Hermele, Fisher and Balents](https://arxiv.org/abs/cond-mat/0305401) obtain an emergent photon under specific microscopic and phase assumptions. Here the Coulomb phase, local modular generator, other matter speeds and conversion to physical units remain untested. The absence of a linear term in this kernel cannot settle an observational bound on the complete theory.

## M2. The extra symmetry behind the count of sixteen

The naive symbol $\sum_i\sigma_i\sin k_i$ has eight zeros on the continuous Brillouin torus. Four have either chirality. On a periodic grid only even side lengths sample the $\pi$ endpoint in each coordinate. Missing an exact grid zero does not eliminate a nearby continuum doubler. [Lüscher](https://arxiv.org/abs/hep-lat/9802011) exhibits a modified lattice chiral symmetry. [Wang and Wen](https://arxiv.org/abs/1809.11171) propose a construction for a specified Spin(10) representation. The eight-corner count proves neither the uniqueness of a regulator nor a symmetric mirror gap for this stack.

In all-left-handed notation, the five multiplets $Q,u^c,d^c,L,e^c$ carry $6Y=(1,-4,2,-3,6)$ with multiplicities $(6,3,3,2,1)$. The four tested hypercharge sums vanish **already for these 15 Weyl components**. The color cubic coefficient is $2-1-1=0$ and four weak doublets pass the ordinary Witten test. A neutral singlet changes none of these checks. For the ordinary spin-manifold gauge groups, see [Davighi, Gripaios and Lohitsiri](https://arxiv.org/abs/1910.11277).

The mod-16 test concerns additional symmetry data. With $X=5(B-L)-4Y$, the five charges are $(1,1,-3,-3,1)$, all one modulo four. Requiring a nonanomalous $\mathrm{Spin}\times_{\mathbb Z_2}\mathbb Z_{4,X}$ structure identifies the square of the extra generator with fermion parity. The unit-charge index adds over the **whole spectrum**. With only additional conjugate right-handed neutrinos of unit residue and any other sector contributing index $\nu_{\rm other}$, cancellation requires

$$
-N_{\rm gen}+n_{\nu^c}+\nu_{\rm other}=0\pmod{16}.
$$

See [García-Etxebarria and Montero, pp. 43–44](https://arxiv.org/pdf/1808.00009#page=43) and [Wang, eq. 2.9](https://arxiv.org/pdf/2012.15860#page=11). The reader inserts a neutral field before checking the count. One extra singlet is the smallest repair **if** a single generation must cancel separately and the only allowed repair is a unit-residue singlet. Its dynamical coupling still needs specification.

A countercheck on the inference uses three 15-component generations plus one colorless, $Y=0$ left-handed weak triplet of unit discrete residue. This adds three components. The displayed index vanishes, the continuous anomalies still vanish and the triplet adds $2T=4$ to the weak index, preserving both parity and the unit-instanton phase modulo four. This example addresses just these tests. It asserts neither full consistency of an extended gauge theory nor phenomenological viability. No unique neutrino assignment follows from the tested numbers.

## M3. A correct power difference in a different model

Use precisely the massless substitute determinant of [R563, Phase §1](../Draft-R563/Phase.md). With $N=N_W$, $k$ parts and $S_2=\sum_i n_i^2$, its exponent is

$$
E=\tfrac32 q^2-2N+\tfrac{N-1}{2}S_2+(\tfrac32N-1)k .
$$

At $q=6$ this gives $E_{321}=44+19N/2$ and $E_{222}=45+17N/2$. The difference $N-1$ is correct. For $g(n)=(N-1)n/2+(3N-2)/(2n)$,

$$
g(n)-g(2)=\frac{(n-2)[2n(N-1)-3N+2]}{4n}.
$$

For integer $N\ge2$ this is positive at every positive integer $n\ne2$, so the all-doublet partition uniquely minimizes the exponent at even size. The relative factor $\beta^{-(N-1)}$ is a **power** of the penalty. At odd size five and $N=2$ the partitions $(3,2)$ and $(2,2,1)$ tie, consistent with the logarithmic exception in R563.

These are cluster weights in a substitute model. A block size alone supplies no gauge dynamics. This test neither excludes color in the [whole stack](../Draft-R560/Microscopic.md) nor selects an internal algebra. The [Chamseddine–Connes reconstruction](https://arxiv.org/abs/0706.3688) uses further geometric assumptions including quaternion linearity. The task remains to derive a representation, its interactions and the required symmetry from the same underlying model.
