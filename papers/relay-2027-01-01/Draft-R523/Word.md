# What it costs to make a finer tick

**R523 · One commuting pulse library · Written proofs**  
[Executable checks](word.py) · [Transcript](word.txt)

A clock can simulate a finer time grid while consuming **more** physical operations per point. In the example below, splitting one tick into $n$ equal intervals and actually replaying it costs order $n^2$ elementary pulses. This includes the option of learning the pulse angle from the apparatus itself, at fixed confidence. There is a sharp formula when the pulse is already known.

## A test with no fine reference clock

Use the two calibrated eigenspaces of the coarse operation in R522. In turns, set

$$
R(t)=P_+ + e^{2\pi i t}P_-,\qquad A=R(1/3).
$$

Identity on any partner is implicit. The allowed words use $A$, $B=R(\alpha/3)$ and their inverses, one call each. The operations share an axis. A word $W=R(t)$ has $t=(a+b\alpha)/3$ for integers $a,b$. Its shortest implementation at fixed net $b$ uses $|b|$ calls and at most one more for $a$ reduced modulo three.

Let $n=3^j$, $j\ge1$. Require the phase after **each** $r=1,\ldots,n$ identical words to be within $1/12$ turn of $r/(3n)$, measured on the circle. This selects the shortest forward interpolation of the coarse tick. Other windings are different specifications.

A balanced coherent superposition of one unit vector from each eigenspace returns to its starting state with probability $q(t)=\cos^2(\pi t)$. In four levels with equal multiplicities, the R522 mean return is $(1+4q)/5$. These are the only probability comparisons needed in this promised model.

* After $1,3,\ldots,n/3$ words, separately, require return at least $3/4$.
* After $n$ words followed by $A^{-1}$, require return at least $(2+\sqrt3)/4$.

**These tests are equivalent to the whole trajectory requirement.** They are also equivalent to the existence of $p\equiv-a\pmod3$ with

$$
\frac{3}{4n}\le b\alpha-p\le\frac{5}{4n}. \tag{1}
$$

Indeed the proper checkpoint phases lie within $[-1/6,1/6]$ in principal turns. Tripling one to obtain the next cannot wrap, since their difference after tripling has absolute value at most $4/6<1$ and is integral. The final target interval is $[1/4,5/12]$, still leaving $3/6+5/12<1$. Thus the initial phase is in $[1/(4n),5/(12n)]$, giving (1). Errors at every intermediate time are then at most $r/(12n)$. Conversely, whole-trajectory accuracy itself prevents winding of the error. Each consecutive difference of the principal errors equals the first error modulo one, with total ambiguity at most $3/12<1$. The first error is therefore at most $1/(12n)$ in magnitude. Proper checkpoint phases are bounded by $5/36<1/6$, proving both comparisons.

Checking only the first and last returns admits a shortcut. With the pulse below and $n=81$, $A^{-1}B^2$ passes both. Its phase after three words is about $0.2361$ turn, already outside the permitted range.

## Exact minimum for a fixed pulse

Take $\alpha=(\sqrt5-1)/2$, $\phi=1/\alpha$ and $F_0=0,F_1=1,F_{k+1}=F_k+F_{k-1}$. Let $k$ be the first positive index with $\alpha^k\le5/(4n)$. Then the minimum pulse count **per fine step** is

```math
L(n)=F_k+\mathbf1_{\{3\nmid F_{k-1}\}}.
```

Induction gives $F_k\alpha-F_{k-1}=(-1)^{k-1}\alpha^k$. Minimality gives $\alpha^k>5\alpha/(4n)>3/(4n)$. Choose $b=(-1)^{k-1}F_k$ and $p=(-1)^{k-1}F_{k-1}$. One coarse pulse or its inverse supplies the residue correction when needed.

For optimality, $b=0$ cannot pass (1). If $`0<|b|<F_k`$, express $(b,p)$ as an integer combination of $(F_k,F_{k-1})$ and $(F_{k-1},F_{k-2})$. Their determinant has absolute value one by induction. The second coefficient must be nonzero. If the first is nonzero the signs must oppose, so the alternating errors add in absolute value. Either way $|b\alpha-p|\ge\alpha^{k-1}>5/(4n)$. At $|b|=F_k$ the upper bound is below $1/2$, forcing the unique nearest integer and the sign giving positive error. This forces the correction cost. Finally $\phi^{k-2}\le F_k\le\phi^{k-1}$ for $k\ge2$, giving $L(n)=\Theta(n)$.

| Subdivisions $n$ | Minimum $L(n)$ | Calls for one replay $nL(n)$ |
|---:|---:|---:|
| 3 | 2 | 6 |
| 9 | 5 | 45 |
| 27 | 14 | 378 |
| 81 | 34 | 2,754 |
| 243 | 90 | 21,870 |

One independent execution of each checkpoint costs $L(n)(3n-1)/2+1$ calls. Each depth may recompile the earlier approximations. If a previously fixed word must admit $h\ge1$ further **exact** ternary subdivisions in this alphabet, necessarily and sufficiently $a=0\bmod3$ and $3^h\mid b$. Compare coefficients in $3^h(c+d\alpha)=a+b\alpha\bmod3$ using irrationality. This allows no indefinitely extendible nonidentity word.

## Static calibration cost

For a fixed compiled word to pass for every pulse parameter in $[\alpha-\eta,\alpha+\eta]$, the same $p$ must work throughout by continuity and the disjoint intervals in (1). Hence $\eta\le1/(4n|b|)\le1/(4nF_k)$ at the golden pulse. Conversely choose the first index with $\alpha^k\le99/(80n)$ in the same construction. Then $|b|\le\phi^{k-1}<80n/99$ and $`61/80<99\alpha/80<n\alpha^k\le99/80`$. An uncertainty of $1/(80n^2)$ still fits (1). Thus the static tolerance has exact order $n^{-2}$.

## Can the observer learn the angle at this cost?

Yes, with a stable pulse, independent fresh probes, an exact coarse operation and coherent repetition. Write $`\|x\|`$ for distance to the nearest integer. The following sufficient promise ensures success.

```math
\|b\alpha\|\ge\frac1{3b}\qquad(1\le b\le32n).
```

The golden pulse qualifies. For nearest integer $p$, the product of $b\alpha-p$ and its quadratic conjugate is a nonzero integer. The other factor has magnitude at most $\sqrt5 b+1/2<3b$. The same promise implies $|b|\ge4n/15$ for any passing word by (1), so the quadratic replay bound holds throughout this class.

**Calibration.** At $r=3^h$, $h=0,\ldots,H=2j+5$, observe balanced returns from $B^r$ and $B^r A^{-1}$. Their probabilities give $q(r\alpha/3)$ and $q(r\alpha/3-1/3)$. If $x,y$ are twice these probabilities minus one, the true phase vector is $(x,(2y+x)/\sqrt3)$. Estimate both probabilities within $1/64$ and round them to the nearest multiple of $1/64$. Even $1/32$ error in each moves this vector by at most $1/8$. Its direction changes by at most $\arcsin(1/8)<\pi/16$. Rounding the direction to the nearest of 32 sectors adds at most $1/64$ turn, leaving total error below $1/16$ turn. A fixed finite table suffices for this conversion.

Lift each new estimate to the branch nearest three times the preceding lifted value. This is correct since $(3+1)/16<1/2$. Dividing the last lift by $3^{H-1}=81n^2$ recovers $\alpha$ modulo three to within $1/(1024n^2)$. The remaining multiples of three have no effect on the pulse.

**Compilation.** For the resulting estimate $\widehat\alpha$ search $1\le b\le32n$ for an integer $p$ with

$$
|n(b\widehat\alpha-p)-1|\le1/8 .
$$

For existence let $Q=32n$. Among $Q+1$ residues $0,\alpha,\ldots,Q\alpha$ modulo one two occupy the same one of $Q$ equal bins. Subtraction and fraction reduction give coprime $u,v$ with $1\le v\le Q$ and $|v\alpha-u|\le1/Q$. The promise gives $v\ge Q/3$. Choose a point $bu/v$ of this grid nearest $1/n$ modulo one, $1\le b\le v$. Then for suitable $p$,

$$
|b\alpha-p-1/n|\le1/(2v)+1/Q\le5/(64n).
$$

The calibration adds at most $1/(32n)$ on a common lift, so a candidate passes. Every accepted candidate has $|n(b\alpha-p)-1|\le5/32$, comfortably within (1). Supply $a=-p\bmod3$. Without the promise a found candidate still has this guarantee on successful calibration. A failed search warrants no conclusion about a different alphabet.

**Confidence and memory.** For each of the two estimates at level $h$, write $\ell=H-h$. Reserve risk $\delta/2^{\ell+2}$ per estimate. Bernoulli variance is at most $1/4$. By Chebyshev, $\lceil4096\cdot2^\ell/\delta\rceil$ fresh samples per estimate suffice for error at most $1/64$ with those risks. The union bound costs at most $\delta$. Total calls are $O(3^H\sum_{\ell\ge0}(2/3)^\ell/\delta)=O(n^2/\delta)$. This argument favors the longest coherent runs by allowing them the largest individual risk.

For a fresh independent verification, proper phases have magnitude at most $5/36$ and final error at most $5/96$. Both probabilities clear their thresholds by a constant. Use the same geometric risk allocation on the checkpoints, now comparing lower confidence bounds to the thresholds with fixed error below half that margin. This costs the same order again. Split a fixed total risk between the two stages. The replay lower bound and this procedure give **$\Theta(n^2)$ calls for fixed risk**, including calibration and a successful demonstration. The constants from Chebyshev are conservative.

For fixed risk, counters, estimates, classical compilation and sampling require $O(\log n)$ writable bits with reuse. An isolated deterministic controller issuing a word and marking its first end without feedback or an external count needs at least $L(n)$ distinct pre-pulse configurations. A repeated configuration would repeat indefinitely. Thus the bit order also matches under this control assumption. The argument charges calls and working memory. It gives no universal energy budget for resets or cost for keeping the apparatus coherent.

## Scope

This is a simulation of one selected continuous trajectory with a finite set of commuting operations. The readout uses a known balanced probe and the shared-axis promise. Unobserved sectors, general noncommuting synthesis, coherent parallel controls and drift during a run require separate analysis. A longer sequence of primitive operations need not occupy a shorter physical interval. If every primitive takes at least a fixed positive time, replay on this serial device actually slows down with requested resolution.

The [checks](word.py) compare exact quadratic-integer inequalities and exhaustive word searches at small depths. Synthetic calibration examples exercise bounded distortions, with no claim of experimental data.
