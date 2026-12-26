# Can one observer make both kinds of measurement?

**R192 · Joint test and its failure conditions**

[Guide](README.md) · [Geometry](Current.md) · [Positive counts](Components.md) · [Numerical check](joint.py)

The hardest step in connecting two derivations is showing that the instruments can talk about the same thing. A scalar signed flux cannot generally be a positive count. Yet the **same positive detector** can supply both the count and a signed derivative. Here is a joint criterion, including a converse and the extra calibration it costs.

## One record, two readings

Consider a finite family of stationary waves. Use full phase covectors $k_i=(E_i,-p_i)$ so the phase is $-i k_i(x)$. First leave the choice of rest coordinates open. Group polarizations at the same label. The detector registers

```math
 P=\left\|\sum_i z_i u_i\right\|^2 .
```

Individual mode vectors can be normalized. Assume calibrated real bias slopes $v_i$ in the dual phase space, common within a label. Bias the amplitudes in direction $\xi$ by $\exp[\lambda v_i(\xi)/2]$. The derivative at zero is a **signed** current $K(\xi)$. Its matrix element between $i,j$ is

```math
 K_{ij}(\xi)=u_i^\dagger u_j\,(v_i+v_j)(\xi)/2 .
```

This formula also follows when the first-order changes of the individual amplitudes are pure real gains of that size. Polarization rotations and phase shifts at first order can invalidate it. At every dark setting the derivative vanishes. One can implement relative gains on a finite list by scaling all transmissions down before either sign of bias. Addressability of the input modes before recombination is assumed.

**Test A.** Require the spacetime divergence of $K$ to vanish for all coherent combinations. On any pair of labels whose subspaces are not mutually orthogonal, choose polarizations of nonzero overlap. Coefficient comparison gives

$$
 (v_i+v_j)(k_i-k_j)=0 .
$$

This is equation (3)'s precursor in [the geometry proof](Current.md), with $e=0$. There is no need to make two orthogonal polarization vectors cancel. It suffices to have nonzero overlap on the anchor pairs and on the pairs to each further label. If a pair is invisible it supplies no constraint. The unchanged linear-algebra argument gives a common quadratic shell on the observed span. A rest point, centering, sign and access conditions still have to be supplied or checked. The bias response is more restrictive here than bare positivity. It is not a deduction from the original echo law.

**Test B.** On the unbiased record require positive density $P$ with bounded spatial currents $j_a$ and continuity on all coherent combinations. By [the positive port theorem](PositivePort.lean) these measurements produce an affine Hermitian evolution on the resolved components. Its density-current vector $J=(P,j)$ need not agree with the bias derivative on interference terms.

**Test C.** Compare the direction of the two flows on *one label at a time*, including every superposition of polarizations at that label. Require a positive bias time component and

$$
 j_a/P=v_i^a/v_i^0 .
$$

In a rest frame of the reconstructed positive shell, the right side is $p_{i,a}/E_i$ in normalized units. This is the velocity condition in [the five-setting theorem](Components.md). With the measured half-rank condition, rest and the four specified beams force the free Dirac algebra. A controlled test would determine the shell and the calibration on a separate set of modes, then reserve the reversed beam. Choosing $v$ from the fitted dispersion and using it to declare Test A successful would instead be circular.

### An alternative to assuming the directions agree

There is a continuum version. Assume the same shell is accessible along every small coordinate displacement through the selected momentum, with each tested polarization $u$ continuable to a nearby wave vector $u_h\to u$. Pairwise positive-current continuity gives

$$
 u^\dagger A_a u_h=\frac{E(p+h e_a)-E(p)}{h}u^\dagger u_h .
$$

Taking the limit gives Test C. No differentiability of the polarization is required. Access to nearby states is a substantial replacement for a finite measurement. For finite $h$ and unit vectors with $`\|u_h-u\|\le\delta`$, the discrepancy from $p_a/E$ is bounded by

```math
 (\|A_a\|+1)\delta + |h|/(2m)
```

on the exact positive shell, since the secant has magnitude at most one and the second derivative is bounded by $1/m$. Absolute errors $\eta$ on the two frequencies can add $2\eta/|h|$ to a measured secant. An arbitrarily short step can therefore make the test worse.

## Compatibility in the opposite direction

In any massive Hermitian Dirac block, use all positive-energy waves at finite momenta. Choose $v_i=(E_i,p_i)$ with the common phase conventions above. Then $`\mathrm{div}\,K=0`$ follows from equality of the squared masses. The bounded positive current is $J=(P,\psi^\dagger A_a\psi)$, with continuity from the pencil. The anticommutator of $A_a$ with $H(p)$ equals $2p_a I$. Compressing to the positive eigenspace proves Test C. Every positive eigenspace is half the total rank. Two such subspaces at distinct momenta are graphs over the positive rest block with lower graph norms $|p|/(E+m)<1$. Their overlap matrix in graph coordinates is $I+T_i^\dagger T_j$, invertible by the strict norm bound. The required beats exist in this class. This establishes mathematical coexistence of the readings.

## The remaining choice

Even all three tests can hold with a non-Dirac local equation. The [four-component extra-channel example](Components.md) has one positive polarization at each momentum. Choose the same $v_i$ as above. Its positive vectors $(E+m,p)$ have nonzero mutual overlaps by the same strict inequality. The eigen-equation gives the bounded current and its expectation is $2(E+m)p/[(E+m)^2+|p|^2]=p/E$. The same signed current test passes. **Only one of the four dimensions is available at a fixed positive momentum.** That breaks the half-rank premise.

[A further frame comparison](Frames.md) closes this particular loophole if the entire positive current transforms consistently between moving observers. With only the three tests here the outstanding question is why a local record should use exactly half its accessible dimensions on one massive branch. Positivity, transport, coherence, a stable shell and equality of the two velocities are insufficient. A useful next measurement is how many independent local records remain after fixing momentum, compared with the rank seen when all preparations interfere. Hidden sectors with zero overlap cannot be excluded by this measurement.
