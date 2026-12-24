# Recovering the R82 law without an entangled reference source

[Three-group test](README.md) · [R82 input theorem](../../R82/Synthesis/README.md) · [Combined Lean statement](Calibration.lean) · [Matrix checks](check.py)

The three-group test assesses the writer. A separate experiment can recover the earlier three-body statistic using ordinary spin preparations and any repeatable binary detector with a nonzero measured contrast. Even a detector that changes with the proposed physics can qualify.

## Replace the preparation

Let $S$ be the singlet projector and $T=I-S$. For a pair, choose a common axis uniformly from x, y, z and one sign uniformly. Prepare the two spins with either the same signs (ensemble $B$) or opposite signs (ensemble $A$). Average over the choices. The Pauli matrices give

$$
B=T/3,\qquad A=S/2+T/6,\qquad 2A-B=S.
$$

This is a linear combination of density matrices. It describes the prediction for a singlet through separate ensembles. It cannot put a physical singlet into an empty memory. The factor of two and subtraction cost precision.

## Calibrate the apparatus and test the interaction

1. At each setting inject $B$ and $A$ directly into the same two input ports of the readout device. Keep fixed the blank, readout and any additional resources. Record the binary rates $u,v$. A rotation-invariant pair of singlet weight $t$ has state $tS+(1-t)T/3$. By linearity its detector rate is $q(t)=u+2(v-u)t$. This holds for a nonsymmetric detector as well.
2. In the three-spin runs use the balanced source and order randomization in [R82](../../R82/Synthesis/README.md), with a mixed spectator. Use $B$ or $A$ on the chosen source pair. Send only the outgoing outer pair into the calibrated apparatus. Its state is rotation invariant by the source mixtures and exchange dynamics. Denote the two observed rates by $y_B,y_A$.
3. With independent apparatus preparation and no side information about the input, the rate for a virtual singlet source is $y=2y_A-y_B$. Thus the outer singlet weight is $t=(2y_A-y_B-u)/(2(v-u))$. A zero denominator means the apparatus is blind to this family. When it is small, report an interval or an inconclusive test.

For the sixteen-pulse writer with a mixed blank and single-pair z equality as the detector, the ideal rates are $u=7/12$ and $v=5/12$. The slope is negative. A simple direct pair equality readout also works. The writer is needed for the separate task of making two simultaneous records.

Let $b$ denote the calibrated baseline at that gap pair. It includes the unequal-gap correction from [Mirror](../../R82/Mirror/README.md). The raw residual is

$$
2y_A-y_B-u-2(v-u)b=2(v-u)(t-b).
$$

Use a measured, nonzero contrast at every tested setting. If the residual vanishes in expectation at **every** positive gap pair, then within the assumptions of [Synthesis](../../R82/Synthesis/README.md) the signed coherent exchange argument is proportional to the rapidity gap, and conversely. The theorem [Calibration.inside](Calibration.lean) imports R82 directly. It applies its equivalence with unit gain to the right side. It requires the continuous positive exchange odds, specified sector channel, supplied kinematics, correct baseline, independent encounters and sampling assumptions of that theorem. Linear response and the spin identities precede this scalar Lean argument.

Suppose $b\in[0,1]$ is known and the four measured rates each have simultaneous absolute error at most $e$. Coefficients on the two sample rates cost $3e$ and those on the controls cost $(|1-2b|+2b)e$. If $|\widehat v-\widehat u|>2e$, the magnitude $|t-b|$ is bounded by

$$
\frac{|\widehat{\rm residual}|+(3+|1-2b|+2b)e}{2(|\widehat v-\widehat u|-2e)}.
$$

Any uncertainty in the supplied baseline needs a further allowance. Reusing a calibration while the device drifts is a failure of this design.

## A cross-check even when spin symmetry is doubtful

There is a higher-variance method to estimate the writer's two sector successes directly on averaged inputs. Use product preparations $B\otimes(2A-B)$ for the triplet case and $(2A-B)\otimes(2A-B)$ for the singlet case. Expand each expression into separate runs, independently randomizing the two pairs. On the output choose new x, y or z axes, independently per pair and uniformly. Let $e_j$ be the within-pair equality bit. Averaging $3e_j/2$ gives the triplet probability. The complementary singlet estimator is $1-3e_j/2$. Multiply the two appropriate estimators and take the signed preparation average. This works because the averaged local equality effect is $2T/3$ and the axes are independent. The [symbolic check](check.py) verifies both preparation and measurement identities.

For any fixed four-qubit channel these give $F$ averaged over a mixed triplet input and $K$ on a singlet input. The estimates can lie outside the unit interval in a finite sample. With no spin conservation they do not certify the worst triplet orientation. A mismatch with the three-group bound beyond error bars would challenge the assumed symmetry, preparation, readout or stability.

None of these runs provides a clock, initial laboratory axes, autonomous control, a low-entropy reservoir, or observations of natural scattering. The next physical question is whether the calibrated controls and timed recontacts can themselves be realized under the same explicit dynamics.
