[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Prediction.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Learn two numbers, then predict an entire angular curve

**Proposed constitutive test • No physical data used**  
[Guide](README.md) · [Joint proof](Together.md) · [Independent count](../../collection/Common-Cone/count.txt) · [Exact examples](../../collection/Common-Cone/angles.txt)

## A prediction at fixed canonical loads

The [relaxation test](Observables.md) explains which effects survive when those loads are released and why an isolated two-scalar system can hide the effect by changing variables.

Choose two scalar species $A,B$ in the normalized variables of [Together](Together.md). Keep the undifferentiated fields fixed. For a unit spatial axis $e$, determine from weak mixed loads the $2m$ numbers
$$
 r_s=\partial_{q_A}\partial_{k_e^B}\partial_{V_e^s} H(0),\qquad
 k_e^B=e\cdot k^B,\quad V_e^s=e\cdot V^s.
$$
Here $m$ is the number of gauge pairs. In particular there are **two numbers for one pair**. The derivatives use orthonormal spatial components after vacuum calibration. Formula (1) there gives $r=R_{AB}$. Measure the coefficients separately from the test below.

Set all canonical momenta and gauge fields to zero. Load just two gradients $k^A=a e,\ k^B=b f$ with $|e|=|f|=1$. Write $H(a,b)$ for this measurement. Subtract the two individual measurements and restore the common zero once. Then

```math
 \boxed{\Delta H=H(a,b)-H(a,0)-H(0,b)+H(0,0)
   =\tfrac12\|r\|^2 a^2 b^2[1-(e\cdot f)^2].} \tag{1}
```

This is an exact response on the specified connected branch. Higher powers of the two amplitudes cannot repair a failure while keeping the assumptions.

**Why.** The four-form shift in the momenta vanishes when only two scalar gradients are present. The induced gauge vector is $`\Omega_i=L_{AB}(k^A\times k^B)_i`$. Every contraction $k_i^C\Omega_i$ vanishes, so the shifted scalar momenta vanish too. The surviving mixed energy is $|\Omega|^2/2$, and $L_{AB}=Jr$ has the same norm as $r$. The formula therefore holds even with more scalar species, provided the remaining loads really vanish. It is a prediction about energy at fixed canonical loads. Holding velocities or physical electric fields fixed instead can give a different result.

For perpendicular directions the fourth derivative is $`2\|r\|^2`$. For aligned or opposite directions the excess vanishes at any amplitude in range. If $r=0$, a nonzero excess in this channel falsifies the same class. No fit to the angular curve enters the prediction.

### A small worked example

Take hypothetical calibrated values $(3/5,4/5)$, with $a=2,b=1$. The predicted excess in these units is zero for parallel gradients, $1/2$ at 30 degrees, one at 45 degrees and two at 90 degrees. These are illustrative inputs. The [calculation](../../collection/Common-Cone/angles.py) uses rational vectors, independent signed differences for the two cubic measurements and a control interaction that leaves those two measurements unchanged.

## What the finite linear computation establishes

For two scalar fields and one gauge pair there are 14 variables. Take the normalized identity Hessian as the starting point. [The count](../../collection/Common-Cone/count.py) enumerates every symmetric cubic and quartic component, with no assumed decoupling. It imposes the linearized active equations from six ordinary and diagonal directions. For each pair of active vectors $a,b$ it uses $W(a,K_n b)+W(K_n a,b)=0$ with the other slots frozen, where $K_n$ is the Hessian of $j_n$. A nonunit normal merely multiplies this equation by its norm.

| Unknown tensor | Independent entries | Rank modulo 1009 | Remaining homogeneous dimension over the reals |
|---|---:|---:|---:|
| Cubic | 560 | 558 | 2 |
| Quartic, after fixing the cubic | 2,380 | 2,380 | 0 |

An integer minor nonzero modulo 1009 is nonzero over the reals. Two explicit independent integer cubics solve all sampled linear equations, and the exact family from [Together §3](Together.md) realizes them for all directions. Full rank at order four means two solutions with the same cubic cannot differ at order four. The fourth derivative itself is generally nonzero. The count checks this small case by a separate calculation. The general proof also controls higher derivatives and finite amplitudes.

## A further limit at large loads

On perpendicular gradients restrict the energy to $`H_0+(a^2+b^2+\|r\|^2a^2b^2)/2`$. At $a=b=s$ the Hessian eigenvalue for the opposing amplitude change $(1,-1)$ is

```math
 1-\|r\|^2s^2 .
```

If $r\ne0$ and the branch reaches $`|s|>1/\|r\|`$, this restricted energy cannot be convex in both amplitudes. Thus **global** joint convexity in these canonical variables with unbounded gradients would force every mixed coefficient to vanish. Likewise with all $L=0$, the squared scalar momentum shift contributes $q\cdot b(k)$ to the energy. Positivity of the gradient Hessian for arbitrarily signed unbounded $q$ at each fixed $k$ would require $b''(k)=0$, killing the homogeneous cubic four-form shift as well. These are additional restrictions, not consequences of wave propagation. The opposed changes involve two spatial directions and need not be a single physical plane wave.

## What an experiment would need

First identify a system with the canonical fields, negligible higher derivatives in a reported regime, the required internal symmetries and access to the separate controls. Establish the normalized quadratic response and check the wave polarizations under load. Use opposite signed small settings of the three controls in each cubic derivative and test convergence as the step decreases. Reserve all two-gradient loads for prediction. Include repeated zero and single-gradient settings, cross-axis checks and reversals. Residuals should be assessed with calibration uncertainty and finite-resolution errors included.

For example if the calibrated vector estimate is $\hat r$ with deterministic Euclidean error at most $\eta$, the predicted squared norm lies between $`(\max(0,\|\hat r\|-\eta))^2`$ and $`(\|\hat r\|+\eta)^2`$. Use uncertainty intervals for the gradients, angle and four energies too. Disjoint predicted and measured intervals reject the joint assumptions in the tested regime. Agreement can also follow from ordinary field theories in this family. No claim of unique evidence for bounded observation follows.

No matching apparatus or dataset has been established here. The zero-load state can lie outside the usable rod chart. Access to this energy and its calibrated canonical variables is itself an experimental problem.
