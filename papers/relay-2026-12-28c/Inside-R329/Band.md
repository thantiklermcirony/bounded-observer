# A sufficient energy interval, with a sharp endpoint

**R329 · Written proof, constructions and limits**

[Exact setup](Spectral.md) · [Interpolation](Weights.md) · [Calculation](band.py) · [Output](band.txt)

Use $B=H\tau/\hbar$ and $U=e^{-iB}$ as in the exact study. The width $W$ is the largest minus smallest eigenvalue of $B$ whose spectral projection acts nontrivially on the launch support $S$, in radians per tick. The origin of energy is immaterial.

The same fixed measurement gives the word $w$ with certainty on unprobed evolution. Its least overlap period is $p\ge2$. The first $p$ translates of $S$ are mutually orthogonal by the conflicting-letter argument. **Additionally assume** $U^p S=S$. R328 gives this if the first $p$ translates fill a sector that also contains the next translate. Merely repeating a letter cannot establish this.

**Theorem.** If $W<2\pi$, the probability of every symbol $a$ at every real time $s$ in ticks is

```math
 P_a(s)=\sum_{\substack{0\le j<p\\ w_j=a}}|c_j(s)|^2,\qquad
 c_j(s)=\frac1p\sum_{\ell=0}^{p-1}e^{-i(s-j)\theta_\ell},\quad
 \theta_\ell=\frac{(2\ell+1-p)\pi}{p}.
```

The payload can change. There is no minimum-variance assumption.

## Proof

Each active phase of $U$ has just one occupied energy representative because the width is strictly less than one turn. Projecting a launch vector onto a phase therefore projects it onto that one energy, even if inactive levels share the phase.

Decompose $S$ into orthogonal eigenspaces of the unitary $`U^p|_S`$. A vector $x_b$ in one of these spaces can occupy only the $p$ roots of its return phase. The first $p-1$ moments vanish by orthogonality. Fourier inversion gives squared norm $`\|x_b\|^2/p`$ at each root. Their lifts must be consecutive members of a grid of step $2\pi/p$ since they fit in a span of less than one turn. Write them in increasing order as $\theta_\ell+\beta_b$.

Fourier inversion at these energies gives

```math
 e^{-isB}x_b=\sum_{j=0}^{p-1}e^{-i(s-j)\beta_b}c_j(s)\,U^j x_b .
```

Different positions are orthogonal. Different return sectors at the same position are also orthogonal. The effect for the desired symbol acts as identity on positions with that symbol and zero on the others. Adding squared norms gives the stated answer for every superposition and hence any density matrix supported in $S$. The argument even permits different intervals provided each return sector has one consecutive run of $p$ representatives.

## Small tails

Keep the exact tick and return hypotheses but allow launch probability $\epsilon$ outside an interval narrower than $2\pi$. Extend that interval to a half-open one of width $2\pi$ and replace each energy by its unique representative therein. Finitely many representatives have span strictly below one turn. This auxiliary generator has the same tick. On a purification the two fractional evolutions differ in norm by at most $2\sqrt\epsilon$ because they agree inside the interval. This norm bounds the difference in probabilities of any effect $M$. Subtract the expectations of $2M-I$, use its norm at most one and divide by two. Maximizing over subsets gives total variation at most $\min(1,2\sqrt\epsilon)$. The relevant tail is probability mass in the launch.

## The endpoint fails

Use the centered three-position clock for 001, with the light on only at position 2. Include a fourth direction with the phase of the first energy $\theta_0=-2\pi/3$. Rotate that energy eigenvector and the fourth direction by $\pi/4$. Assign them energies $\theta_0$ and $\theta_0+2\pi$. Both lifts now have launch weight. The entire one-tick unitary is unchanged, the launch still returns at tick three, and the width is exactly $2\pi$. At half a tick the relative minus sign transfers the first root component into the fourth direction. The probabilities change from $(4,4,1,0)/9$ to $(1,1,0,1)/3$. The light now has zero probability of being on.

Dropping the return condition also causes trouble. Give a centered four-cycle labels 0010. Its first three letters meet the test and $W=3\pi/2$. At half a tick the on probability is about 0.0732233 instead of $1/9$. The [script](band.py) checks these two failures and 2,520 fractional readings on returning clocks with rank-three launches and positive excess variance.

## How narrow can the spectrum be without assuming return?

Let $b=\pi-\pi/p$ and center the occupied interval at zero. If the width is at most $2b$, the following polynomial in $\cos x$ of degree $p-1$ is nonnegative there.

```math
 Q(x)=\frac{1-(-1)^{p-1}\cos(px)}{\cos x-\cos b}.
```

The numerator has double zeros at $\pm b$, so the quotient extends by zero there. In the interval it vanishes precisely at the centered nodes. Its mean is zero because the first $p-1$ Fourier moments vanish, making that mean equal to its uniform node average. All weight must therefore lie on those nodes and Fourier inversion forces all $p$ of them. In particular the width must be at least $2\pi(1-1/p)$. At this minimum the fractional prediction holds automatically. [The next tick under a width bound](Width.md) treats intermediate widths without requiring a prior return.

The interval and any tail bound need separate physical evidence. Whole ticks alone cannot detect the extra turn in this example.
