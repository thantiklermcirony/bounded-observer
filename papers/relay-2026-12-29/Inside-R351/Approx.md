# How the original clock trades time for accuracy

**R351 · The original four-site clock**  
[Guide](README.md) · [Exact obstruction](NoGo.md) · [Reference convention](Continuous.md) · [Two-bit echo](../Inside-R350/Echo.md) · [Lean bound](Error.lean) · [Replay](approx.py) · [Output](approx.txt)

Keep the original $\pi/6$ tick. One signal can write the two R350 bits and return to its starting bond in **3,420 ticks with joint failure below 0.000002033**. A longer sequence lowers the certified bound to 0.000000001294. The clock, contact, signs and coherent recording operations are ideal. These are model bounds, with no measured hardware error included.

## Why only one column matters

Write $U=\exp(-i\pi H/6)$ for the incidence wave, $U^6=I$, and $R_j=I-2|j\rangle\langle j|$. Choose a marked bond $e$ and an incident vertex $h$. Put $`h'=-i\,\mathrm{sign}(B_{eh})h`$ and $w=(e+h')/\sqrt2$. The same named controls work across all markings. The coordinate convention requires no phase gate.

Use an actual unitary preparation $M$ with $u=Me$ near $w$. For the two questions use $M^\dagger A M$ and $M^\dagger Z A M$, where $A$ is the nine-tick R350 echo including the vertex sign and $Z=R_h$. Both are involutions because $Ah'=h'$ and $A$ is a self-adjoint involution. In the frame obtained by applying $M$, the return projector is onto $u$, the return sign reflects about its orthogonal complement and the two echoes are $A,ZA$. This frame remains valid when the first question fails to restore the signal.

At $w$ the two responses are $(c+1)/2,(c-1)/2$ with $c=-1,1,0$ for star, triangle, path. Cubic amplification $x\mapsto x(4x^2-3)$ makes each squared response zero or one. These are precisely the hypotheses of `Error351.echo_pair` for actual vector $u$ and ideal vector $w$. After copying each answer and undoing its amplification,

```math
\Pr(\text{wrong record or failure to reset})\ \le\ 216\,\|u-w\|^2.
```

Consequently no bound on the other columns of $M$ is required. Recombination uses its actual adjoint.

## Why this clock can approach the state

The bare tick gives $v=Ue=(3e+\sqrt3 h'+2r)/4$ for a unit vector $r$ perpendicular to $e,h'$. This defines the residual direction. The reflection $R_v=U R_e U^5$ uses six forward ticks. Together with $R_e,R_h$ it preserves the real three-dimensional space in those coordinates.

The rotations $R_eR_v$ and $R_hR_v$ have distinct axes perpendicular to $(e,v)$ and $(h',v)$ respectively. Their angle cosines are $2(3/4)^2-1=1/8$ and $2(\sqrt3/4)^2-1=-5/8$. Neither angle is a rational multiple of $\pi$. Otherwise twice its cosine would be a rational algebraic integer, hence integral, as the sum of a root of unity and its inverse. The powers of each rotation are therefore dense on its circle.

The closure contains both circles and, by conjugation, the circle about the second axis turned a quarter turn around the first. These three axes are linearly independent. The derivative of their three-angle product at zero has full rank, so the closure contains a neighbourhood of identity. Connectedness gives all of $SO(3)$. For every positive error tolerance there is a finite word meeting it. The required deadline can grow as the tolerance shrinks. Under the address and coefficient restrictions of [the deadline proof](NoGo.md), no finite word can guarantee zero classification error.

## Replay the words

Read left to right. Each letter begins with five ticks, a sign reversal on $e$ and one tick. Finish that letter by reversing $e$ for E, $h$ for H, or neither for I. To undo a preparation, reverse the letter order and place each suffix **before** the six-tick reflection. The reflection itself is unchanged.

| Word | Reflections | Total ticks | Distance below | Joint failure below |
|---|---:|---:|---:|---:|
| `EHEEEEHHHEHHEEEHEEHEEHI` | 23 | 3,420 | $9.7011\times10^{-5}$ | $2.033\times10^{-6}$ |
| `EEHHHEHEHEHEHHEEHEEEEHEEHHHHI` | 29 | 4,284 | $1.6644\times10^{-5}$ | $5.984\times10^{-8}$ |
| `EHEEEHEEHHEEEEEEHHHHEEEHHHEHHHEEHEHI` | 36 | 5,292 | $2.448\times10^{-6}$ | $1.294\times10^{-9}$ |

There are two questions, two passes per question for writing and undoing, three echoes per pass and two frame changes per echo. Thus the direct count for $k$ reflections per preparation is $12\cdot9+24\cdot6k$ ticks. No time optimality is claimed.

Store coefficients as $(x,\sqrt3 y,z)$. Each reflection subtracts $(3x+3y+2z)(3,1,2)/8$ from the rational triple $(x,y,z)$. For example the first word gives

$$
(x,y,z)=2^{-47}(99508288966069,\ 57460540088607,\ -7334041074).
$$

The squared distance is $2-\sqrt2 x-\sqrt6 y$. The [script](approx.py) bounds both radicals by integer square roots at 36 decimal places, checks all three inequalities exactly and independently replays every preparation on the ten physical coordinates with either incident vertex. The Lean theorem supplies the error bound. The word search and rational replay are separate computations.

Run `python approx.py` for the standard-library certificate. The optional `python approx.py --search` uses NumPy and SciPy to grow half-words forwards from $e$ and backwards from $w$, then match nearby vectors. Only E and H are searched internally with I at the end. A floating-point candidate must pass the same exact checks.
