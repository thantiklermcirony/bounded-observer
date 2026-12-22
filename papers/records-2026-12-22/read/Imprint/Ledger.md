[All studies](../../ORDER.md) · [Original source](../../collection/Imprint/Ledger.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much can a passive record create?

[Guide](README.md) · [Gravitational constraints](Seed.md) · [Calculations](../../collection/Imprint/ledger.py) · [Numbers](../../collection/Imprint/ledger.txt)

**A small record can identify a macroscopic fluctuation that already exists. Producing a specified fluctuation starting from a uniform bath is another physical task.** A sign bit that is easy to read can label a temperature pattern that would be extraordinarily costly to obtain by sorting ordinary equilibrium noise. Organized compression has a much smaller cost as a fraction of the energy already present. These statements concern idealized thermal cells. They do not identify the observed sky temperature with an intrinsic gas temperature perturbation.

## 1. Thermal reference and a sharp cost for any profile

Use independent large cells at common temperature $T$ with blackbody photon energy $E_i$ and equilibrium state $\gamma_i$. Neglect surface terms, gravity and interactions over the operation. Put $N_i=E_i/(k_B T)$, $\gamma=\otimes_i\gamma_i$. For a recorded outcome $z$ let the final state $\rho_z$ have mean energy $E_i(1+d_{zi})$ in cell $i$, where $d_{zi}>-1$. Then in nats,
$$
 D(\rho_z\Vert\gamma)\ \ge\ \sum_i N_i f(d_{zi}),\qquad
 f(d)=d-\tfrac43[(1+d)^{3/4}-1].                 \tag{1}
$$
Indeed each target mean corresponds to temperature $T_i=T(1+d_{zi})^{1/4}$. Subtract the relative entropy to the product of Gibbs states at $T_i$. The difference of log Gibbs states is linear in the local energies plus a constant. Its expectation is the same as in that product. Use $S/k_B=4E/(3k_BT)$ for blackbody radiation to obtain (1). The remainder is nonnegative and vanishes exactly at that product. This proves sharpness over states with those means, irrespective of correlations among the cells. For the relative entropy and free energy connection see [Wilming, Gallego and Eisert](https://arxiv.org/abs/1702.08473). The large-cavity formula is the thermodynamic limit.

If the cells finish at fixed volume with equal and opposite **energy** contrasts $\pm d$, then the average of the two costs is $d^2/8+O(d^4)$ per $E/(k_BT)$, where $E$ is the total equilibrium energy. The physical energy total is unchanged. The resource is the deficit of entropy. Alternatively if an insulated gas is compressed adiabatically, $T_i/T=g_i^{1/3}$ where $g_i$ is the final entropy density relative to the initial one. Averaging at fixed total entropy gives an energy increase $\langle g^{4/3}-1-\tfrac43(g-1)\rangle$ with the final volume measure. This is precisely the positive term in [Seed (3)](Seed.md). The two operations have different endpoint constraints and the same leading cost $2(\delta T/T)^2$ for small balanced profiles.

## 2. Record outcomes cannot be counted twice

For a passive reading whose unconditioned state is still $\gamma$, positivity gives $p_z\rho_z\le\gamma$. Operator monotonicity of the logarithm gives $D(\rho_z\Vert\gamma)\le-\log p_z$. Thus an outcome with the profile in (1) has probability at most $\exp[-\sum_i N_i f(d_{zi})]$. Also
$$
 \sum_z p_z D(\rho_z\Vert\gamma)=D(\bar\rho\Vert\gamma)+
 \sum_z p_z D(\rho_z\Vert\bar\rho),\quad\bar\rho=\sum_z p_z\rho_z .
$$
The second term is the information about the classical label in the quantum ensemble. Copying a label to many places does not multiply this term.

For an active operation suppose a pure memory of dimension $m$ with degenerate energy is the only initial resource, with the gas and any ancillary bath in equilibrium. Suppose the operation preserves the joint Gibbs reference, with a final classical register on the same memory. Relative entropy to this reference cannot increase under the channel and discarding the bath. Hence
$$
 \log m\ \ge\ D(p\Vert{\rm uniform})+\sum_z p_zD(\rho_z\Vert\gamma)
 \ \ge\ \sum_{zi}p_z N_i f(d_{zi}) .
$$
For external work, another low-entropy reservoir or correlations already present one must include their resources. The inequality is not a universal bit count for a physical observer.

## 3. A numerical comparison

Take a region with present comoving volume $(147\ {\rm Mpc})^3$ split evenly in two. For photons at [2.72548 K](https://arxiv.org/abs/0911.1955) its $N$ is about $1.035\cdot10^{83}$. Under homogeneous adiabatic expansion $E\propto1/a$ and $T\propto1/a$, so that number stays fixed. The linear temperature estimate from the signed half-energy difference divided by $4E$ has equilibrium rms $1/(2\sqrt N)\simeq1.55\cdot10^{-42}$. Here $\mathrm{Var}(E_i)=k_BT^2\partial_T E_i=4k_BT E_i$ in the canonical state, from differentiating the partition function.

For $d=4\cdot10^{-5}$ the fractional price in (1) is about $2\cdot10^{-10}$. The two signs together define one binary message. For **each** sign the cost is about $2.07\cdot10^{73}$ nats for the region. A memory as sole resource would need at least about $2.99\cdot10^{73}$ pure binary degrees of freedom. This is an entropy comparison in the specified resource model, not a count of written astronomical records. In the product states attaining (1), the half-energy difference has mean $\pm dE$ and variance at most $4k_BT E(1+d)^{5/4}$. Reading its sign has error below $3\cdot10^{-74}$ by Chebyshev. A label can be easy to recover despite a large initial preparation cost.

For independent large thermal cells the long-wavelength limit of the comoving fractional energy power is white, $P_\delta=4 k_BT_0/(\rho_{\gamma0}c^2)$ in volume units, where $\rho_{\gamma0}$ is mass equivalent density. At $k=0.035$ inverse Mpc the rms linear temperature per log interval is about $4.08\cdot10^{-42}$. This is a scale comparison for equilibrium alone. Long-range primordial correlations, gravitational dynamics and nonequilibrium processes are outside this null model. The illustrative $10^{-5}$ intrinsic contrast is a trial value, not a conversion of a particular microwave map.

Run `python ledger.py` for the numerical comparisons. Decimal arithmetic keeps the cancellation in (1) resolved.
