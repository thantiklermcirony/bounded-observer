# Eleven momenta, seven pressure settings and a reversible controller

**R593 · An exact one-mass source for the pressure test**

[Finite replay](elastic.py) · [Transcript](elastic.txt) · [Pressure hypothesis](../Draft-R592/Pressure.md) · [Earlier free streams](../Draft-R591/Carriers.md)

Four identical massive packets start with total energy eight and zero momentum. By making at most **two elastic pair exchanges**, a local device can choose one of seven outputs with those same charges. Their spatial stresses form a six-dimensional simplex. The eleven distinct momenta in the bank are minimal for this fixed-charge kinetic task. Crucially, the **same** eleven momenta suffice for every timelike choice of slice normal in a continuum beam model.

The finite device, the continuum interpolation and gravitational response are distinct claims. We prove the device can cycle and give an exact pressure control on continuous beam data. Passing from one to the other needs a physical interpretation of continuous weights. No field equation is inferred solely from the finite cycle.

## 1. The bank

Use the kinetic rule of [Carriers](../Draft-R591/Carriers.md). In an orthonormal frame with signature $+---$ take unit mass. Each branch contains four packets with distinct occupied lanes. Here are the four-momenta in order from 0 to 10.

    0  (3,-2, 0,-2)     1  (2,-1,-1,-1)     2  (2,-1,-1, 1)
    3  (2,-1, 1,-1)     4  (2,-1, 1, 1)     5  (3, 0,-2, 2)
    6  (1, 0, 0, 0)     7  (2, 1,-1, 1)     8  (2, 1, 1,-1)
    9  (2, 1, 1, 1)    10  (3, 2, 2, 0)

For a branch $B$ in the listed frame define $S_B=\sum_{i\in B}\mathbf p_i\mathbf p_i^T/E_i$. Use component order $xx,yy,zz,xy,xz,yz$. These are the only binary configurations of four packets in the bank with total four-momentum $(8,0,0,0)$.

| Setting | Occupied lanes | Six times spatial stress | Path from setting 2 |
|---|---|---|---|
| 0 | 0 6 7 9 | 14 6 14 0 14 0 | 2 → 3 → 0 |
| 1 | 1 2 6 10 | 14 14 6 14 0 0 | 2 → 1 |
| 2 | 1 2 8 9 | 12 12 12 12 0 0 | stay |
| 3 | 1 3 7 9 | 12 12 12 0 12 0 | 2 → 3 |
| 4 | 1 4 7 8 | 12 12 12 0 0 0 | 2 → 4 |
| 5 | 2 3 7 8 | 12 12 12 0 0 −12 | 2 → 5 |
| 6 | 3 5 6 8 | 6 14 14 0 0 −14 | 2 → 5 → 6 |

Every arrow keeps two spectators. Removing them shows the remaining pair has the same total four-momentum before and after. A switch interchanges the two pair patterns on their four used lanes only, leaving all other patterns fixed. This is a reversible permutation even on inputs outside the table. Set $D_j=S_j-S_0$ for $1\le j\le6$, as rows. Exact elimination gives
$$
 \det D=-128/27.
$$
The trace changes because a pair of energies $2,2$ can become $1,3$. One also needs five independent shear and anisotropy controls. The determinant checks all six together.

## 2. Lower bounds

A bank of $m$ momenta with the number and four-momentum fixed has occupation contrast dimension $m-r$, where $r$ is the column rank of the entries $(1,p^\mu)$ across lanes. If $r<5$ then a nontrivial relation holds. Write a contrast as $\Delta$ acting on sums of one-particle quantities. If $aE+b\cdot\mathbf p=0$ for all lanes, then $b\ne0$ and $`\Delta S\, b=-a\Delta\mathbf p=0`$. Otherwise normalize to $1=aE+b\cdot\mathbf p$. Then

```math
 \Delta(\mathbf p/E)=\Delta S\,b,\qquad
 \Delta(1/E)=b^T\Delta S\,b,\qquad
 \mathrm{tr}(\Delta S)=-b^T\Delta S\,b
```

by unit mass. Either case loses a pressure direction. Hence $r=5$ and $m\ge11$. Seven settings are necessary for an affine dimension of six. These bounds concern the kinetic flux with no independent variable device stress.

In particular **two energy values never suffice**. On those values $1/E$ is affine in $E$ and its contrast vanishes. This is stronger than the two-speed requirement for the earlier Fourier experiment because here number and energy both stay fixed. One pair at fixed total $P$ also fails even with unlimited directions. Both its partners obey $2P\cdot p=P^2$, an affine relation of the kind just excluded. We do not claim minimal packet count.

On a unit cubic mesh a common integer tick of six suffices since $6\mathbf p/E$ is integral. It is minimal under this rule for identical massive elastic pair gates. For a hop $r$ in $Q$ time units, $E=Q/\sqrt{Q^2-|r|^2}$. Write the denominator as $a\sqrt d$ with $d$ square-free and $1\le a\le Q$. In a pair equality different square-free classes must balance separately by linear independence of distinct square-free radicals over the rationals. This follows by expanding in products of distinct prime square roots, or by the independent sign changes in the multiquadratic extension. The latter follow inductively because an element with rational square is a simultaneous sign eigenvector, hence proportional to one radical monomial, so the next prime cannot already have a square root there. Two classes therefore give only identical energy multisets. Within a single class the unordered sums $1/a+1/b$ are distinct for $1\le a\le b\le5$ by enumeration. No shorter tick permits a trace-changing exchange.

## 3. A determinant for every timelike slice

For a future unit normal covector $n$ put $e_i=n_\mu p_i^\mu$ and express each momentum in the associated orthonormal frame, time component $e_i$ and spatial part $q_i$. Compute $D(n)$ using $q_iq_i^T/e_i$ in place of the original stresses. Then

```math
 |\det D(n)|=2^{14}\,n_0/\prod_{i=0}^{10} e_i >0,
```

where $n_0$ is the time component in the original frame. In particular the rank does not fail at a large finite boost. Uniform conditioning over unlimited boosts does not follow.

**Proof.** Form an eleven-row matrix, one row per lane, with columns $1$, the four original momentum components and the six new stress entries. The six differences of branch occupancy rows annihilate the first five columns. Complete those rows to a fixed invertible row operation using any five rows giving an invertible charge block. The ratio of determinants between normals equals the ratio of pressure determinants by block triangularity.

Change the four charge columns to the new frame. This preserves absolute determinant. Multiply each row by $e_i$. After the first column the ten remaining columns are the symmetric quadratic monomials of the transformed four-momentum. Return these ten to the original frame, again preserving absolute determinant since the symmetric square of a four-dimensional matrix has determinant the fifth power of its determinant, first on diagonalizable matrices and hence by polynomial identity. Only the first column, the vector of $e_i$, varies. The determinants with this column placed last and each original momentum component substituted in turn are $(131072,0,0,0)$ with lexicographic quadratic columns, checked by elimination. Thus the ratio is $n_0\prod_i E_i/e_i$. Insert the rest-frame determinant to obtain the claim. The script also checks 125 exact rational boosts.

**What varies with the slice?** The occupations here count particles crossing unit volume of the selected slice. A boost of a *fixed experiment* would also reweight the counts, and would generally change the measured energy contrast. Instead, for each normal perform a different preparation using the same momentum bank. Given positive initial continuum beam intensities $f_i$ with $T=\sum_i f_i p_i p_i^T$, the crossing densities are $w_i=e_i f_i$. For branch occupancy row $b_j$ change the intensities by
$$
 \delta f_i(x)=\frac{\sum_j u_j(x)b_{ji}}{e_i(x)},\qquad \sum_j u_j(x)=0 .
$$
This preserves number density and $Tn$ exactly. It does not require the spatial particle current to be unchanged. The contrast can be made about the same positive starting point for every chosen normal. Reserve a small positive equal amount of each branch from $w$, leave the remaining lanes untouched and reallocate the reserve. This is possible by strict positivity, uniformly over a compact patch and finite normal list. Smaller changes preserve positivity and permit the test again about the changed state, including in different orientations.

On the chosen slice the map from six independent coefficients to pressure is smoothly invertible by the determinant above. In a smooth local frame, multiply a prescribed finite spatial Taylor polynomial of stress by a smooth cutoff equal to one near the centre, solve using the pointwise inverse and scale to stay inside the reserve. This realizes arbitrary stress jets to first order while preserving all tangential derivatives of the four charges on the patch. The controller's stress is held fixed. These are matter data. Actual coupled solutions with fixed starting geometry require their own existence argument, as in [the original hypothesis](../Draft-R592/Pressure.md).

At the listed frame the largest centred component cube inside the simplex about the **equal-weight** mixture has radius $1/28$ in stress units. Indeed for a row change $s$ in stress, settings 1 through 6 change in weight by $sD^{-1}$, with the negative sum assigned to setting 0. The seven inverse column one-norms are $(3,3,4,4,3,4,3)$. A weight of $1/7$ withstands every component error at most $1/28$. Align the signs against a norm-four column to attain the boundary. A reserve of total size $c$ scales the radius by $c$.

### How much uncontrolled apparatus stress could erase a direction?

Assume the four conserved charges still match. Allow each measured branch pressure, including apparatus effects, to differ independently from its predicted entry by at most $\epsilon$ in each of the six listed components. In these units and in the listed frame, **the exact distance to loss of affine rank is $1/24$**.

Write $K$ for the six-by-seven inverse allocation matrix just described, so any contrast $s$ has weights $sK$ summing to zero. The seven gains sum to 24, hence $`\|sK\|_1\le24\|s\|_\infty`$. If the seven pressure error rows form $E$, the observed contrast is $s+sK E$. Its maximum absolute entry is at least $`(1-24\epsilon)\|s\|_\infty`$. Conversely choose $s=(1,1,1,1,1,-1)$. Exact multiplication gives $`\|sK\|_1=24`$. Set the error at setting $j$ to $`-\mathrm{sign}((sK)_j)s/24`$. Then the measured contrast vanishes. This sharp limit concerns independent additive spatial errors. Failure to conserve the four charges would invalidate the pressure test even at smaller errors.

## 4. One finite reversible device, including its mass

Use a periodic cube of $L^3$ sites. At each site there are eleven binary moving slots, including a possible stationary slot 6. A second stationary slot, in a distinct internal state of the **same** unit mass, contains the controller. Its internal label is a setting $j$ and a counter modulo $2L$. Thus it costs one particle and one energy unit per site, has zero momentum and zero kinetic pressure, and requires $14L$ accessible internal states. The model assigns the same rest energy to all those labels. No new momentum value is needed.

One tick uses the following fixed rule.

1. At local counter zero, apply the switches for path $j$ in the table in order. At counter $L$ apply them in reverse order. Otherwise do nothing to the occupations.
2. Advance every controller counter by one, preserving its setting.
3. Translate the eleven binary lanes by $6\mathbf p_i/E_i$ on the periodic cube.

Every operation is invertible on the entire state space. At launch all counters are zero and the moving slots at every site are in setting 2. The control labels may be any spatial pattern. Immediately after the gate the total including the controller is **five packets and four-momentum $(9,0,0,0)$ per site**, equal for all settings. On that section even discrete spatial differences of these charges agree to every order. Pressure differs as in the table. For arbitrary patterns local charges can change during transport. The total is conserved. Each packet returns to its site after $L$ shifts. The inverse switches act then, and another $L$ shifts return the entire configuration including counters and command labels. A repeated trial retains the program. Changing the program or retaining an accumulating history would require an additional resource.

At the level of a ballistic interpolation, the distributional stress of a link is the integral of $p^ap^b/E$ against coordinate time on its worldline. Its divergence tested against a smooth covector equals the incoming endpoint contribution with opposite sign to the outgoing one by integration by parts. Each gate conserves the sum of four-momenta at its event, so these contributions cancel, including the stationary line. The kinetic model treats each switch as pointlike, with two consecutive switches permitted at one vertex. It supplies no particular scattering cross section, physical clock Hamiltonian, extended supports or finite-duration forces. Any such terms affecting the pressures would have to be included in a realization. The lattice picks a frame even though section 3 tests an invariant family of continuous beam controls.

**Finite weights.** In $N$ independent copies with branch counts adding to $N$, energy and momentum still agree exactly at launch. The mean stress approximates any convex mixture by rounding counts down and distributing the deficit to the largest remainders. Each probability error is below $1/N$, so each mean stress component differs by at most $49/(3N)$ using the largest absolute entry $14/6$ of the table. This bound is deliberately loose. Both packet and memory costs scale with $N$. The smooth construction in section 3 is exact for continuous weights. A fixed finite population supplies a grid. Replacing an actual local stress in a nonlinear gravitational law by a statistical or spatial average has not been justified.

A different exact finite description uses a superposition of the seven orthogonal controller settings with amplitudes $\sqrt{w_j}$, $\sum w_j=1$. The permutation rule on basis states extends to a unitary. The launch pressure expectation is the mixture above, and the number and four-momentum are sharp. Reading and saving a branch generally destroys coherent reset. A single trial need not display the expectation, so an independent coupling law would be required here too.

## Replay and scope

Run **python -B elastic.py** with assertions enabled. Only the Python standard library is needed. The script checks every setting on every binary local input, the pressure inverse and determinant, boosted frames and two whole cycles with a nonuniform program. The 11 momenta and seven settings are minimal under the kinetic restrictions of section 2. The controller storage, active particle count and torus volume are sufficient examples, with no claim of minimality. These results solve a source design problem under explicit assumptions. They do not derive Lorentz geometry, a law relating matter to curvature, or a continuum from a finite number of records.
