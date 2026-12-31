# Two finite experiments, two different conclusions

**Daniel John Murray · R468 · [Target](Pair.md) · [Rational comparisons](design.py) · [Results](design.txt)**

Both tests are designs for a controlled device. Neither has been performed in a laboratory. In each test the noise allowance is one percentage point of absolute error in each indicated ideal probability, per trial. Use fresh independent runs of a fixed device, fixed thresholds, and no selection of a preferred subset after seeing outcomes. The bounds compare two possible laws under these conditions. They are not estimates of the probability that a law describes nature.

## A. A phase-insensitive winding test

Let the unknown step $W$ act unitarily on exactly two closed states with determinant one. Assume its angular speed as a map into the unit quaternion sphere is at most one along each coordinate. This can follow from a shift allowance of one per axis. An independent bound on the speed itself also suffices. The target $g$ satisfies it by [the norm identity](Pair.md). Test the whole null class of degree different from one under this speed and closure promise.

At $k=(\pi/4)n$, take all $n$ in $`\{0,\ldots,7\}^3`$ whose parity triples belong to
$$
 000,\quad 100,\quad 110,\quad 111.
$$
There are 256 settings. Feed one member of a maximally entangled two-state pair through the step. Project onto the pair that would result from $g(k)$. The ideal success probability is

```math
 p(k)=|\mathrm{tr}(g(k)^* W(k))/2|^2.
```

An overall phase at a setting cancels. Preparing the reference pair and performing its projection require calibrated gates.

**Why a bad setting must exist.** The relative quaternion $g^{-1}W$ has angular speed at most two in each direction by the triangle inequality and rotation invariance. If all sampled probabilities exceed $1/2$, the relative quaternion is at distance strictly less than $\pi/4$ from one of $+I,-I$ at each setting. Adjacent sampled vertices differ by $\pi/4$ along one coordinate. Their signs cannot disagree, since the path through the two endpoints would then bridge antipodes with length strictly below $\pi$. The sample graph is connected. One can travel by two lattice steps in the first coordinate using $000,100$, in the second using $100,110$, and in the third using $110,111$, then retrace the connecting parity steps. Thus a single sign works throughout.

The $000$ points are the corners of cubes of side $\pi/2$ and the $111$ points are their centers. For any point take distances $x,y,z$ to the nearest corner along each coordinate. The coordinate path to the corner has length $x+y+z$ and that to the center has length $3\pi/4-(x+y+z)$. One is at most $3\pi/8$. The relative quaternion stays within $\pi/4+2(3\pi/8)=\pi$ of the chosen sign, strictly because of the sample margin. It therefore avoids the opposite point everywhere. Its image contracts inside the sphere with that point removed. Multiplying by $g$ gives a homotopy to $\pm g$, both of degree one.

Hence any null device has a setting with probability at most $1/2$. The test requires **at least 20 successes in 24 launches at every setting**, 6,144 launches total. At the one bad setting even the noisy probability is at most 0.51. This bounds false certification by the binomial upper tail there, below 0.107%. At $g$ every noisy probability is at least 0.99. A union bound on the 256 lower tails gives detection above 99.90%. Falling short is inconclusive about degree. The power claim is for $g$, not every degree-one law.

## B. Count every trial, including losses

This test excludes a limited frequency range without requiring two-state closure. On the line $k=(x,\pi,0)$ launch the first basis state and score an observed flip into the second state. Keep the launch and detector maps fixed in this representation. Count a loss, a failed herald or transfer to any other state as **no flip**. The null requires the full launch-to-output amplitude to have frequencies in $-1,0,1$ along $x$. This includes any finite-dimensional shift product with total coordinate allowance at most one, including any phase-dependent preparation and readout cost. Constant ancillas and a fixed event projection are allowed. All samples must use the same device and the model's same designated outcome.

The unconditional flip probability has trigonometric degree at most two by squaring and summing the amplitudes. Its even part $P_e(x)=(P(x)+P(-x))/2$ is $a+b\cos x+d\cos(2x)$. Write $p=P_e(\pi/4)$, $q=P_e(3\pi/4)$, $r=P(0)$, $t=P(\pi)$ and $c=1/\sqrt2$. Then $p-q=c(r-t)\le 3r/4$. The target has
$$
 P(x)=\frac{\sin^2 x}{5-4\cos x},\qquad r=t=0,\quad p-q=4c/17.
$$
This violates the identity. [The hidden-state example](Selection.md) demonstrates why normalization by successful trials would invalidate the test.

On each launch draw a fresh uniform integer from 1 through 11. For a signed setting choose a fresh fair sign.

| Draw | Value of $x$ | Score one for |
|---|---|---|
| 1–4 | $\pm\pi/4$ | A flip |
| 5–8 | $\pm3\pi/4$ | No flip |
| 9–11 | $0$ | No flip |

The ideal pooled probability $(4p+4(1-q)+3(1-r))/11$ is at most $7/11$ under the null and above 0.6968 under the target. [Lean](Twist.lean) checks the algebra using $0.707<1/\sqrt2<0.75$. Include the noise allowance by shifting the null bound up by 0.01 and the target bound down by 0.01.

Reject the frequency-limited null at **2,267 or more scores in 3,400 launches**. The [exact binomial calculations](design.txt) give false rejection below 0.66% and detection above 99.42% for the target. The proof uses monotonicity of the upper tail, obtained by coupling to common uniform draws. These are two separate tests. Using both as alternatives for a single decision requires a multiple-test analysis.

This second test cannot by itself determine winding. A higher-bandwidth step of degree zero could also violate the tested relation.
