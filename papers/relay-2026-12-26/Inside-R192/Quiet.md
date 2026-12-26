# A local source cannot hide behind a quiet clock

**R192 working derivation · Check alongside the endpoint proposal and R191. No physical validation or priority claim.**

The rapid-mixing counterexample suggests a way to close the loophole. Ask for a comparison of the *unloaded clock with itself*, measured on the same record over the same window. The source must either affect the visible experiment differently from a scalar load, or make use of a baseline that is visibly far from quiet. A silent scalar offset of that baseline costs nothing.

## Model and two observations

Write $`\|A\|_2^2=\mathrm{tr}(A^\dagger A)/n`$, $U(t)=e^{-itX}$, $V(t)=e^{-it(X-sB)}$, $X,B$ Hermitian. Put $Z(t)=U(t)^\dagger V(t)$, $L=\lambda_{\max}(B)-\lambda_{\min}(B)$, $u=sT$. Define

```math
 D(t)=1-|\mathrm{tr}\,U(t)/n|^2,\qquad
 E(T)=\tfrac12\|Z(T)-e^{iu}I\|_2 .
```

Then $E(T)^2$ is exactly the calibrated R191 dark probability relative to the global phase tag at time $T$. The second statistic $\bar D$ averages $D(t)$ for a uniform duration $t\in[0,T]$. It can be obtained by a maximally entangled pair survival measurement with $U$ on one half, or by a normalized trace experiment with a separately established reference. It ignores any overall energy origin. A grid of idle checks does not constrain motion between ticks without another physical bound.

## Exact operational tradeoff

For a source affecting rank at most $r$,

```math
 \boxed{E(T)+\tfrac12 |u|L\sqrt{\bar D}
      \ \ge\ \sqrt{1-r/n}\,|\sin(u/2)| .}
```

There is no bound on $`\|X\|`$ or on $`\|[X,B]\|`$. The source strength, upper spectral width and support are independent physical inputs. No approximation in $s$ was used.

Proof. The interaction evolution obeys $Z'=is U^\dagger B U Z$. Comparing to the constant $e^{istB}$ by Duhamel and unitary invariance costs at most $`|s|\int_0^T\|[B,U(t)]\|_2\,dt`$. In a basis diagonalizing $B$, each matrix entry of this commutator is an eigenvalue difference times the corresponding entry of $`U(t)-(\mathrm{tr}\,U(t)/n)I`$. The latter matrix has squared norm $D(t)$. Thus the total error is at most $|u|L\sqrt{\bar D}$ by Cauchy–Schwarz. On the kernel of $B$ the constant evolution is identity while the target has phase $u$. These $n-r$ directions alone cost $2\sqrt{1-r/n}|\sin(u/2)|$ in normalized distance. Apply the triangle inequality.

The stronger known-profile right side is
$\sqrt{\sum_i\sin^2(u(b_i-1)/2)/n}$. For $B=(n/r)P$ and $P$ a rank-$`r`$ projection, all eigenvalues are known. For $B=2P$ on half the record this gives

$$
 E(T)+|u|\sqrt{\bar D}\ \ge\ |\sin(u/2)|.
$$

In particular $u=\pi$ and $\bar D\le 0.01$ force a dark probability at least $(1-\pi/10)^2>0.470$. A true global load $B=I$ always gives zero. In the two-level counterexample $X=\Omega\sigma_x$, $B=I+\sigma_z$, the idle statistic is $1/2-\sin(2\Omega T)/(4\Omega T)$ and tends to one half. Rapid averaging avoids this lower bound only because the idle test shows it.

## Phase-free version

Distance to the complex scalar line, $`d(A)=\|A-(\mathrm{tr}\,A/n)I\|_2`$, is 1-Lipschitz in this norm. Hence

$$
 d(Z(T))+|u|L\sqrt{\bar D}\ge d(e^{iuB}) .
$$

Use the simplex measurement in the companion R192 idea note to upper bound $d(Z(T))\le\sqrt{n\ell(T)}$ and $\bar D\le n\bar\ell_{\rm idle}$. This drops a reference phase at the price of a dimension factor and cannot identify the scalar part. For a scaled projector $B=P/f$, $f=r/n$, the right side becomes $2\sqrt{f(1-f)}|\sin(u/(2f))|$. Taking $f=1/2$ choose $u=\pi/2$ for unit contrast. A global load, including zero, gives identically zero relative discrepancy, distinguishable from this particular local alternative if the idle term is sufficiently small.

## Required attacks

1. Give a finite tick version using a physical split step $V=Ue^{iu B/M}$. A continuous simultaneous source sampled only on a digital grid can be aliased. Exhibit an exact or arbitrarily close failure before offering a test.
2. Improve the quiet bound using the actual orbit of the support projector for the same two observations. Determine the extremizers. Check whether preparing the probes and idle phase reference violates the common energy constraint.
3. Control uniform-time randomization error and hidden alternatives. Separate tested dimension from a known lower bound on the omitted support. A cutoff asserted by an observer is insufficient.
4. Compare with primary work on decoupling, Loschmidt echo bounds, channel certification, average fidelity and quantum speed limits. Establish prior art before claiming novelty.

## Exact digital alias for a simultaneous source

A uniform menu of complete ticks cannot substitute for the idle integral. Let $\tau$ be one tick and choose $\Omega=2\pi m/\tau$ for any positive integer $m$ large enough that $|s|\le 2\Omega$. On a qubit use

```math
 X=\sqrt{\Omega^2-s^2/4}\,\sigma_x+(s/2)\sigma_z,\qquad
 B=I+\sigma_z .
```

The traceless part of $X-sB$ is the same vector with its $z$ component reversed. Both lengths are $\Omega$. Hence at every integer $j$,

$$
 U(j\tau)=I,\qquad V(j\tau)=e^{ijs\tau}I.
$$

Even in a fully phase-referenced experiment with all possible input states, both arms have exactly the data of a quiet baseline and a global load on that grid. The rank-one load is localized on half the record. At $T=j\tau$, $\bar D=1/2$ exactly. The continuous inequality remains valid. In particular varying the number of ticks, improving timing at the same integer settings or including every clock port cannot resolve this ambiguity. Test a second load of independent strength or durations off the lattice. Then consider the bandwidth-free quantitative limitations of both choices.

## Digital version when the applied step is genuinely split

Suppose the two controls are given independently as $U$ and $V=U\exp(iu B/M)$, where $U$ is the fixed free evolution for one tick. In the interaction picture after $M$ ticks the product has factors $\exp(iu U^{-j} B U^j/M)$ for $j=0,\ldots,M-1$ (later factors on the left). Compare each with $\exp(iuB/M)$ by Duhamel and telescope. The same tradeoff holds with the idle integral **replaced** by the exact mean of $1-|\mathrm{tr}(U^j)/n|^2$ over those $M$ ticks. This digital statement requires the split dynamics as a physical assumption. The simultaneous-source alias has just shown why it matters.
