# Three particles can reveal the phase that two cannot

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Scattering models](Models.md) · [Conserved reservoir](Storage.md) · [Lean](Triples.lean) · [Test](triples.py)

## 1 · No spare particle

Can the hidden phase be measured without borrowing energy or momentum from an external reference? Take a single massive species in one space dimension with an elastic scattering multiplier equal to the product of a unit phase per pair. Compare two such laws. Write $e^{if(r)}$ for the ratio of their pair coefficients at relative rapidity $r\ge0$. Alternatively, in [the two-label model](Models.md) take the common factor between two laws with equal label ratio.

Use **one pass**, a fixed number of particles, no bypass particle, and only preparations and effects within the same total energy and momentum. We allow coherent preparation and joint readout within each such sector. The entire query participates in the collision. This removes the separate reservoir of [Storage](Storage.md) from the comparison. It retains an idealized analyser of the outgoing modes.

**Result.** With two particles every common phase is invisible. With three, in the real-analytic class obeying reflection unitarity, every nonconstant common phase is detectable. The distinction holds below **any** total energy ceiling strictly greater than $3m$, given unlimited precision and a choice of total energies within that ceiling. Only a constant sign remains undetermined if the sign at zero is unspecified. This is an identification result from a family of experiments. A nonzero signal can be arbitrarily small.

## 2 · Which motions have the same energy and momentum?

For an ordered pair of equal masses, total invariant mass squared in units of $m^2$ is $2+2\cosh r$. It fixes the nonnegative gap $r$. The common phase then multiplies the entire fixed-total state by the same number.

For three particles with successive gaps $x,y\ge0$ define

$$
 L(x,y)=\cosh x+\cosh y+\cosh(x+y),\qquad
 F(x,y)=f(x)+f(y)+f(x+y).
$$

Invariant mass squared in the same units is $3+2L$. The relative scattering factor is $e^{iF}$. Any two triples with equal $L$ can be brought by separate common boosts to the **same** energy and zero total momentum. Compare equal amplitudes on their two configurations. The output overlap between the two hypotheses has magnitude $|\cos(\Delta F/2)|$. The best equal-prior decision score is $|\sin(\Delta F/2)|$. A comparison in two calibrated quadratures gives $e^{i\Delta F}$.

Choose triples with gaps $(x,x)$ and $(0,z)$ at equal mass. Then

```math
 \cosh z=\cosh x+\sinh^2 x,\qquad
 z=2\mathrm{arsinh}\!\left(\sinh(x/2)\sqrt{1+2\cosh^2(x/2)}\right).
```

In particular $z/x\to\sqrt3$ as $x\downarrow0$. The zero gap is a limiting reference only. We address actual packets below.

## 3 · A direct test for every nonconstant analytic phase

The zero-free ratio along the real axis has a local analytic logarithm. Reflection unitarity means the ratio at $-r$ is its inverse at $r$. Thus its value at zero is a sign and $f(r)-f(0)$ is odd near zero. A nonconstant analytic ratio on the connected real axis has a first nonzero Taylor coefficient $b$ at some odd order $n$. A constant germ would give a constant ratio everywhere by analytic continuation. Subtracting the two triple phases yields

$$
 2f(x)+f(2x)-f(0)-2f(z)
 =b\big(2+2^n-2(\sqrt3)^n\big)x^n+o(x^n).
$$

The factor cannot vanish. Its first two terms sum to an integer and the last is irrational for odd $n$. [Triples.lean](Triples.lean) checks the algebraic obstruction. For sufficiently small positive $x$ this is nonzero and smaller in magnitude than $2\pi$. Both total energies can be as close above $3m$ as desired.

For the phase $B_A^2$ in [Energy](Energy.md), $f(r)=4\arctan(\sinh r/A)$. The score in this test behaves as $(8-4\sqrt3)x/A$ for small $x$ at fixed $A$. An arbitrarily precise experiment can separate any fixed $A$. There is no positive lower bound on the signal uniform in $A$.

## 4 · What the reflection assumption actually buys

Drop reflection unitarity. Suppose simply that $f$ is twice continuously differentiable on nonnegative arguments, with right derivatives at zero. There is an exact answer for which phases are invisible to all these three-particle comparisons.

$$
 \boxed{ f(r)=c_0+c_1\cosh r+c_2\log\cosh(r/2) . }
$$

For sufficiency the first two terms are constant at fixed $L$ after summing over the three pairs. The third uses

$$
 4\cosh(x/2)\cosh(y/2)\cosh((x+y)/2)=1+L(x,y).
$$

For necessity fix $z>0$. Vary the gaps as $(v(y)-y/2,y)$, requiring

$$
 2\cosh v(y)\cosh(y/2)+\cosh y=2\cosh z+1 .
$$

The solution near zero satisfies $v(0)=z$, $v'(0)=0$, and $v''(0)=-(\cosh z+2)/(4\sinh z)$. Invisibility says the exponential of the sum of phases is constant. By continuity the real sum is locally constant too. Differentiate

$$
 f(v(y)-y/2)+f(y)+f(v(y)+y/2)
$$

at zero from the right. The first derivative gives $f'(0)=0$. The second gives

$$
 f''(z)-\frac{\cosh z+2}{\sinh z} f'(z)=-2 f''(0).
$$

Subtract $f''(0)\cosh z$ from $f(z)$ to remove the forcing. The derivative of the remainder solves the homogeneous equation and hence equals $`C\sinh z\,\tanh^2(z/2)`$, by an integrating factor on $z>0$. A primitive is $C(\cosh z-4\log\cosh(z/2))$. This proves necessity. With an energy ceiling the same argument covers all gaps for which the boundary triple $(z,0)$ fits. This last restricted statement only concerns that interval.

These extra real-axis phases serve as counterexamples when the analytic scattering conditions are removed. No field-theory existence claim is made for them. The displayed kernel functions have even analytic germs. An odd analytic departure from the common zero-gap sign cannot occur in this kernel. The two proofs agree.

## 5 · Normalizable packets and what still has to be supplied

Work first at $x>0$ and move the second triple a small positive distance from the boundary along the constant-$`L`$ curve in §4. All three rapidities in each branch are distinct. Continuity preserves a strictly positive discrimination signal whenever the limiting one is positive.

In the ordered region use coordinates consisting of total invariant mass, common center-of-momentum boost and one gap. These are valid local variables since $\partial_x L=\sinh x+\sinh(x+y)>0$ there. Ordinary change of variables with the square root of the Jacobian absorbed identifies two disjoint branch neighborhoods with two sets of internal wave functions over a common open set of total energy and momentum. Choose identical smooth normalized envelopes for those totals and separately normalized disjoint narrow internal packets at each total. Use the equal superposition of the two branches. Symmetrizing across the ordered regions gives ordinary identical-particle states.

The relative phase averages on the packets approach the two central values uniformly as the neighborhoods shrink. The two-vector test can be made separately in each total sector, giving the stated limiting score with a measurement commuting with total energy and momentum. No delta-function state or measurement of phase between unequal totals is required. Conversely, if the relative multiplier is constant at every fixed total, it cancels from every such probability.

**Physical limit.** A passive momentum count still fails. Preparing and reading a coherent superposition of *different triples* on a common mass shell requires a device able to mix those motions. The argument establishes precisely which information is available to that class of devices. It leaves the production of that device inside a diagonal elastic theory open.

[Finite checks](triples.txt) · [Verification notes](Checks.md)
