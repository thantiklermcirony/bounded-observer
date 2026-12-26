# Reproducing the recorder experiments

**Daniel John Murray · The Bounded Observer · R219 · Generated examples**

[Guide](README.md) · [Interactive recorder](index.html) · [Replay](Checks.md)

These four calculations use generated inputs. The launch and recording mechanisms are idealized. Numerical agreement tests the derivations and code. It supplies no measurements of nature.

## 1 · Recover a model from its final snapshot

[record.py](record.py) · [Output](record.txt) · [Clock theorem](Clock.md)

The forward calculation uses a recorder with damping $0.8$, oscillator coefficient $5$, recorder-to-wave coupling $1$, wave mass coefficients $8,7$, mixing magnitude $1$, string speed $4$ and velocity-gain product $1.2$. The actual duration is $0.02$. Spatial parameters are

$$
 \alpha_1=(0.12,-0.08,0.1),\quad \alpha_2=(-0.2,0.19,0.03),
$$

```math
 G_1=\frac1{10}\begin{pmatrix}12&1&0\\1&11&-1\\0&-1&10\end{pmatrix},
 \quad G_2=\frac1{10}\begin{pmatrix}22&3&-1\\3&27&2\\-1&2&19\end{pmatrix}.
```

Launch positions have a product density. Each component is a translated and scaled copy of the density proportional to $(1-x^2)^8$ on $[-1,1]$. Its first four centred moments are $0,1/19,0,3/(19\cdot21)$. The shifts are $0.11,-0.15,0.02$ and the widths $0.8,0.6,0.9$. This compact profile has seven continuous derivatives at the joins. Finite propagation and the moment ODE extend to these data by spatial $L^2$ approximation. The code uses the exact polynomial moments. The indicated matrices have positive laboratory gradient energy and positive augmented mass by strict diagonal dominance after the stated drift corrections.

**Forward model.** In elapsed-duration time coordinates on $[0,1]$, the moment ODE gives derivatives $y_{r,\alpha}$ at the start, including the initial launch and gain. If the written distance is $\ell$, integration of the displacement against $s^j$ gives

$$
 D_{\alpha j}=\ell^{j+1}\sum_{r\ge0}\frac{j!}{(j+r+1)!} y_{r,\alpha}.
$$

We use the 35 spatial coefficients of total degree at most four and $0\le j\le13$. Time truncations at degrees 44 and 58 differ by less than $10^{-88}$ in absolute report units. This is a convergence check at high precision, not a rigorous truncation certificate.

**Decoder.** Only the $490$ numbers enter the inverse routine. It estimates the written length from the first two unweighted spatial reports. The initial value is $0.0801118899543$. It fits the temporal mass response using polynomial projection and iterated correction of the higher Taylor terms. This recovers $\ell=0.08$. The method then fits first- and second-order directional responses by linear systems on three axes and three pairwise sums. Finally the code removes the spatial impulse response in ascending order of the launch moments.

The fit recovers the duration-scaled parameters and all 34 unknown spatial moments with maximum absolute error below $10^{-38}$ using 100-digit arithmetic. A new simulation with the recovered parameters agrees with the input reports within $10^{-48}$. The inverse code is for the two-wave family. Successful convergence here does not guarantee convergence from arbitrary starting values or demonstrate the hidden-field certificate for arbitrary data.

**Deliberate ambiguity.** Increase the duration by a factor of $2.5$ while decreasing all rates, speeds and initial velocity by $2.5$ and scaling the squared-rate coefficients accordingly. The code reproduces all 490 numbers to within $10^{-90}$. This is the exact rescaling of [Clock §4](Clock.md). The fitted time scale is internal to the trial.

## 2 · The difference made by one more field

[cost.py](cost.py) · [Output](cost.txt) · [Energy theorem](Price.md)

The interactive example is the spatially uniform mode on unit volume with periodic spatial boundary conditions, equivalently the Fourier multiplier at zero spatial frequency. The oscillator is index zero. All diagonal mass coefficients are three, all links have strength one and all off-diagonal entries for linked sites are minus one. Launch velocity at the oscillator, string speed, damping and gain are one. The initial energy is one half. This isolates the effect of successively deeper return paths. The calculation can be performed on this mode directly without a claim that an infinite homogeneous wave is finite energy in unbounded space.

Take the difference of the oscillator time series with the terminal link connected and disconnected **before** evaluating their small numerical differences. The recurrence is

$$
 q^{(j+2)}=-{\cal M}q^{(j)}-e_0e_0^Tq^{(j+1)} .
$$

The first differing power is $4n+1$. The code squares the difference polynomial and integrates each power exactly with rational coefficients before evaluating at selected durations. Two truncations at degrees 70 and 84 agree within relative error $10^{-13}$ at 400 points. The display independently uses degree 42, tested against the Python results.

At three links the displayed record distance at $T=0.50$ is about $2.4351\times10^{-15}$, against an upper bound of $2.6677\times10^{-15}$. At $T=0.01$ the distance is about $3.0863\times10^{-38}$, over $`99.86\%`$ of the corresponding bound. For a known pair of templates the worst-case error must stay below half the distance to guarantee a decision.

The leading power in [Price](Price.md) has the same short-time exponent as the reciprocal norm of the order-13 time weight in [Apparatus](Apparatus.md). This links the necessity and construction at the level of exponents. Their constants can differ enormously.

## 3 · Unknown temporal response and spatial blur

[blind.py](blind.py) · [Output](blind.txt) · [Window proof](Windows.md)

The script checks the 95-index count, all eight small interpolation matrices and the total of 970 scalar weights. It then uses the isotropic restriction, where a single coefficient of $(z\cdot z)^j$ specifies the entire homogeneous spatial term of order $2j$. The full anisotropic design is not simulated. Candidate wave speeds are one and two, the two mass coefficients are two and the coupling magnitude is one. In these units $P=48$, $T=1$.

Use an unknown uniform ball of radius $0.35$ and one pulse of weight $1.2$ delayed by $0.08$. Repeat with radius $0.62$ and two pulses of weights $0.21,1.42$ at times $0.03,0.49$. For each allowed time node use the integration recursion in [Windows §2](Windows.md). In the candidate equation (1) there, solve in increasing spatial degree for the apparent blur. A genuine fit requires the same blur at every available node. The numerical discrepancy is the maximum difference between these estimates and the first node estimate.

The correct law gives discrepancies below $10^{-60}$ in 82-digit arithmetic. Changing the hidden squared speed from four to three or five gives discrepancies above $10^{-6}$. Adding a third field of squared speed and mass coefficient three coupled only to the second with strength one gives discrepancies above $7\times10^{-10}$. Setting that last coupling to zero removes the discrepancy. These numbers are specific to these trials, the selected weights and normalization. An error allowance for real data must include division by the measured denominators.

## 4 · Independent algebra checks

[identities.py](identities.py) · [Output](identities.txt)

The exact integer and rational checks cover the four order-13 cases from [Apparatus §9](Apparatus.md), the trace determinant and dispersion entries from [Traces](Traces.md), and the seven test integrals, two condition numbers and first three delayed interactions from [Nonlinear](Nonlinear.md). They test the numerical identities, leaving the general proofs for mathematical review.
