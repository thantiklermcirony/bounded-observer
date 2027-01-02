# Can the ring grow while its two particles stay close?

This is a finite-time calculation for R556. The unmarked smooth-time ring, multiplicity convention, three potentials and large-ring two-particle dispersion proposal come from the join-scout draft *Does pull hold it?* (1 January 2027). The code below implements the two-gap rules directly. The choice of a joint event and the error analysis concern this particular test.

## Replay

Run **python pair.py** with NumPy and SciPy installed. The [program](pair.py) uses no other files, data or network. Compare with the [example output](pair.txt). Add the flag **--details** for individual numerical residuals. The reference run used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Floating-point residuals vary across systems.

## What is measured

Start two adjacent particles on a ring of circumference $L=35$. At time $t$, read both circumference $V$ and the shorter gap $d$. Count a success if

$$
  V\ge 35+t/10,\qquad d\le4.
$$

Thus the last reading asks for at least six more places while the shorter gap is still at most four. The entries are squared norms of projections in separate evolutions with the same start. There is no intermediate measurement. With $h=1,\ m=0.5$ and zero price, caps 90 and 110 give the same displayed probabilities.

| Potential $gf(d)$ | $t=20$ | $t=40$ | $t=60$ |
|---|---:|---:|---:|
| $3d$ | 0.413343 | 0.420248 | 0.417070 |
| $7\log(1+d)$ | 0.394653 | 0.395390 | 0.393069 |
| $-14/(1+d)$ | 0.260337 | 0.260042 | 0.263106 |

The speed threshold $0.1$, gap cutoff 4 and start 35 are illustrative choices. The long-time argument supplies no such numerical constants. Every fixed cap gives finite-dimensional recurrent motion.

## Hamiltonian from the moves

Use an orthonormal basis indexed by two positive integer gaps $(x,y)$ with $x\le y,\ x+y=V\le M$. The ring has two identical particles and no marked origin. Exchanging the gaps is immaterial. There are $\lfloor M^2/4\rfloor$ coordinates, and $d=x$. In each coordinate, consider **both** choices of one gap $s$ and the other gap $b$, even when they coincide.

1. For $s>1$, either endpoint can hop inward. Count two directed hops to the sorted pair $(s-1,b+1)$.
2. For $s=1$, insert a place to give $(2,b)$ when $`V<M`$. For $s=2$, remove a place to give $(1,b)$. Count each such choice once, sorting the result.
3. For each move type separately, if the counts from $i$ to $j$ and back are $n_{ij},n_{ji}$, give that matrix the entry $\sqrt{n_{ij}n_{ji}}$. Keep loops. An inward hop in $(1,2)$ gives a diagonal hop entry 2. The hop link $(2,2)\leftrightarrow(1,3)$ has weight $\sqrt8$, and the make link $(1,1)\leftrightarrow(1,2)$ has weight $\sqrt2$.

Call the matrices $A,B$, respectively. With $\hbar=1$, the evolution is

```math
  H_M=hA+mB+\mathrm{diag}\{g f(d)+e V\},\qquad
  \psi_M(t)=\exp(-itH_M)|1,L-1\rangle .
```

The program uses SciPy's sparse exponential action. It checks a small case against dense diagonalization. At $h=0$, only $(1,34)$ and $(2,34)$ are accessible, so every displayed success probability must be zero. The code also checks the nontrivial transfer oscillation $m^2\sin^2(\Omega t)/\Omega^2$, with $\Omega^2=m^2+(\Delta/2)^2$ for the diagonal difference $\Delta$.

## A bound on truncating circumference

There is a useful error bound even when the diagonal grows. Write $w(V)=\max(V-4,0)$. Above size 4 the only links changing $w$ are

$$
 (1,V-1)\longleftrightarrow(2,V-1),\qquad V\ge4 .
$$

Each has strength $m>0$. They are pairwise disjoint since their shorter gaps differ at each end. With $W=\exp(\alpha w)$, $\alpha>0$, the Hermitian part of $-iWH_MW^{-1}$ consists of two-dimensional blocks with eigenvalues $\pm m\sinh\alpha$ and zeros. All links preserving $w$, as well as the diagonal, drop out of this Hermitian part. Differentiating the squared weighted norm gives

```math
\|W\psi_M(s)\|\le e^{\alpha w(L)+m s\sinh\alpha}\quad(s\ge0).
```

Embed the capped solution in the uncapped space by zeros. For $M\ge L\ge4$, its equation differs from the exact one only at the outgoing link from $(1,M-1)$. The residual norm is $m|\psi_M(s;1,M-1)|$, bounded by $m e^{-\alpha(M-L)+m s\sinh\alpha}$. Unitarity and integration of the residual give the state error uniformly through $T$,

```math
\sup_{0\le t\le T}\|\psi(t)-\psi_M(t)\|
\le e^{-\alpha(M-L)}
  \frac{e^{mT\sinh\alpha}-1}{\sinh\alpha}.
```

The uncapped operator has bounded motion plus a real diagonal on its natural domain. The embedded finite solution has finite support throughout, so the residual integral applies also to an unbounded potential. In these examples take $\alpha=\mathrm{arcosh}((M-L)/(mT))$, since $M-L>mT$. At $T=60$ the bounds are below $6.53\times10^{-10}$ for cap 90 and $2.88\times10^{-22}$ for cap 110. Twice the state error bounds any projection probability error by Cauchy–Schwarz.

This bound concerns the cap in exact arithmetic. It says nothing about roundoff or the error of a matrix exponential routine. In the reference run, the maximum state distance between caps was $1.28\times10^{-11}$ after zero padding. The maximum joint probability change was $5.76\times10^{-12}$. The program checks normalization, energy, probability in the largest three levels and both cap comparisons. These diagnostics do not give a validated floating-point enclosure.

## A separate check of the spectral calculation

At the wide end the regular hopping amplitude is $a=2h$. Making a place adds a second path between separations 1 and 2 with a one-unit change in size. Fourier transformation in size and a phase change give a tridiagonal matrix with diagonal $gf(d)$, first link $-r$ for $r=|a+me^{-iK}|$, and later links $-a$. The normalized real ground vector $u$ gives

```math
  E'(K)=\frac{2am\sin K}{r}\,u_1u_2 .
```

For each potential the check takes 17 equally spaced pitches from 0.2 to 2.9 radians. At separation cut 180, the largest discrepancy against a central difference with step $10^{-4}$ was about $1.2\times10^{-9}$. Comparing cuts 90 and 180 changed the ground energies and slopes by less than $10^{-12}$ on this run. The minimum sampled slope is a property of this grid. The code also checks one zero-pull example with $m=1.25,\ K=0.45$, where $`r>\sqrt2\,a`$ and $E=-a(z+z^{-1})$ with $z=a/\sqrt{r^2-a^2}$.

The separation cuts here are independent of the circumference caps in the time evolution. The latter uses the actual folded ring at every size. Neither finite calculation establishes a many-particle threshold, an internal clock, a gravitational force law or cosmological expansion.
