# Same questions, different equipment

R289 · [Main guide](README.md) · [Real probe](Build.md) · [Reproduce](Checks.md)

The comparisons below change the equipment. They should not be combined into a single performance claim.

## Exact deadlines in a discrete laboratory

Use a single qubit. The known questions have rays at $0,\chi$. The unknown device either returns the signal unchanged or rotates it by $-\chi$. Retain the output. The laboratory can use basis permutations, zeros, basis readout, classical randomness and canonical reversible XOR readers of those two questions. There is no extra source of amplitudes. A finite preparation may announce failure before contact. After contact the decision always counts.

For $\chi=k\pi/(2N)$, $`1\le k<N`$ and $\gcd(k,4N)=1$, the first exact deadline is $N$ calls. The reason is arithmetic. Each unnormalized branch amplitude is a polynomial in the sine and cosine. A field embedding sends these to those of angle $\pm\pi/(2N)$ while preserving all zeroes and nonzeroes. The same circuit would succeed there. But fewer than $N$ contacts leave a positive overlap by the angle triangle inequality. Conversely the repeated rotation on a single recycled zero reaches the orthogonal state in $N$ contacts.

At $3\pi/8$ this gives four contacts. With unrestricted rotations two suffice. For instance coherently combine a path making two forward turns with a path reversing one turn by bit flips. Their overlaps against identity are $\cos(2\chi)$ and one. Set the first path probability to $1/(1-\cos(2\chi))$ and project back onto the prepared input. One contact still has positive overlap. The gap grows without bound at $k=N-1$ with even $N$.

[Full proof and integer checks](floor.py) give a positive lower bound on equal-prior error below the deadline for at most $r$ canonical Q-reader gates per accepted branch, including preparation. It is $2^{-1-2d(2r+n)}$ at $n$ calls, $d=\varphi(4N)/2$. This bound can be tiny. A claim about zero error need not imply any useful limit on practical accuracy. Transcendental half-angle tangent excludes every finite exact circuit in this model. [Exact synthesis](https://arxiv.org/abs/1206.5236) also depends on the gate alphabet, with a different task and different resources.

## A one-contact contrast test

[Restricted preparations](restrict.py) considers a different problem. A meter may release just a classical flag. At $\chi=\pi/4$ use R288's circular-input calibration and mismatch ceiling $\sin^2\zeta$. Assume the two conjugations, synthetic flag replay and storage specified there. Write $\beta$ for the best deterministically prepared expectation of $Z-X$ and $h=\min(\zeta,\pi/8)$. The supremal guarantee is

$$
 \frac12+\frac{\beta}{4}(\cos 2h-\sin 2h).
$$

An adversarial pair of rotated flag meters turns any strategy into a preparation by simulating each possible output on the retained memory. With zero mismatch, stabilizer operations give $\beta=1$ and 75%. Arbitrary preparations give $\beta=\sqrt2$ and 85.355%. Both laboratories have the same returns on their shared instructions. Toffoli in the [real probe](Build.md) exceeds the stabilizer menu.

Being able to stop a pure two-qubit pointer pulse at a reproducible intermediate time can close the gap in the supremum. The proof in the script extracts a state beyond the stabilizer boundary and applies [Reichardt's distillation result](https://arxiv.org/abs/quant-ph/0411036). A hidden record can keep the same populations and destroy the coherence. Reversal of the endpoint gate alone supplies no such intermediate access.

## What if angles vary, or the phase has to be stored?

[Two returns with dispersion](dispersion.py) gives sharp finite-rank extrema and a probe that uses a purification and controlled filtering. Those are extra operations. The worked three-contact guarantee of 87.67% applies only with the calibration and control allowances there. Two lists with the same first and second moments can have informed one-contact optima of 100% and 93.30%.

[A reusable phase register](router.py) starts with an already prepared state and uses only permutations to apply a rational phase while returning the register. For common denominator $q$ in turns, joint control requires $q$ positions. If every permutation sees only one of two read-only bits and has no other workspace, the minimum is $q$ for odd $q$ and $q+2$ for even $q$. These are counts of positions. The second restriction excludes a spare conjunction bit. Neither bound includes preparing the reference.
