# Identical gravitational moments, opposite phase records

Use the relative rotors and [volume time](Geometry.md). Write $Q=\sum_i k_i^2$ for the squared signal momentum, $m$ for the pointer momentum, and $E/\Omega=\sqrt{Q+m^2}$ for dimensionless expansion momentum. Test the states on the same volume slices. The matter density is proportional to $E^2$ there.

## Small exact case

Take $s=4$, with three signal pairs and the same independent pointer $(|4\rangle+|16\rangle)/\sqrt2$. Each hypothesis uses two source vectors.

| Hypothesis | Weight | Signal vector | $Q$ | $E/\Omega$ on the two pointer modes | Gap |
|---|---:|---|---:|---|---:|
| A | $2/5$ | $(0,0,0)$ | 0 | 4, 16 | 12 |
| A | $3/5$ | $(4,5,8)$ | 105 | 11, 19 | 8 |
| B | $7/8$ | $(2,2,5)$ | 33 | 7, 17 | 10 |
| B | $1/8$ | $(2,10,13)$ | 273 | 17, 23 | 6 |

The table can describe mixtures or squared amplitudes of pure source superpositions. Each column of two energies is equiprobable given the source. In both cases
$$
\langle E/\Omega\rangle=13,\qquad
\langle (E/\Omega)^2\rangle=199,\qquad
\mathrm{Var}(E/\Omega)=30.
$$
The third moments are 3289 and 3367. Thus the two models agree on mean expansion, variance and mean energy density at every common volume. The complete laws differ. At $x=\Omega\Delta\alpha=\pi/2$, both A gaps return the plus sign and both B gaps return the minus sign. This is a difference in exact quantum evolution invisible to the stated summary of geometry.

**Five-pair extension.** For two pointer coordinates, replace a magnitude $m$ by any of $(\pm m,0),(0,\pm m)$ with the same sign and axis convention for either magnitude. A superposition over the sign and axis also factors through unchanged if initially independent of the magnitude. The table remains valid in units $\Omega=\sqrt{960K/\kappa}$ for $s=5$ in place of $\sqrt{768K/\kappa}$ at $s=4$. The phase time is unchanged, while the volume ratio is different. The degeneracy by itself writes nothing into sign or axis. Using the phase to drive either needs an interaction beyond the free diagonal evolution.

## Matching any finite number of moments

Fix $r\ge1$, set $N=r+2$, and choose an integer $D>2N^3$ divisible by $1,\ldots,N$. Put
$$
m_-=D/N-N,\quad m_+=D/N+N,\quad
a_z=D/z-z,\quad b_z=D/z+z,\quad z=1,\ldots,N.
$$
Use the equal plus superposition of $m_-,m_+$. Pick source vectors with
$$Q_z=a_z^2-m_-^2=b_z^2-m_+^2\ge0.$$
These are nonnegative integers. A finite construction uses $\max Q_z$ source pairs with $Q_z$ unit entries and all other entries zero. Alternatively the four-square theorem of elementary number theory allows four source pairs at the cost of large momentum values. The proof does not need that compression.

The possible frequencies are $a_z,b_z$. At $x=\pi/2$ the pointer phase is $(-1)^z$. The intervals $[a_z,b_z]$ are strictly ordered since $D/[z(z+1)]>2z+1$ for $`z<N`$. Split the labels into even and odd $z$.

Consider the $(r+1)\times(r+2)$ matrix with columns $M_{jz}=(a_z^j+b_z^j)/2$ for $j=0,\ldots,r$. Every maximal minor is nonzero and has the same sign. By multilinearity it is the average of Vandermonde determinants picking one endpoint from each selected interval, all strictly ordered in the same direction. The signed vector of deleted-column minors is in the null space by cofactor expansion and alternates signs. The constant row gives equal total weight to the two signs. Normalize the positive and negative parts separately. Their power moments agree through order $r$ while the readouts are orthogonal. The next moment differs by applying the same determinant argument to the square matrix with one more row.

The [check](check.py) constructs the exact rational weights through order ten. The moment test is not uniform in energy, number of modes or required calibration. Frequencies can be very large. Matching an arbitrary fixed finite checklist does not yield a pair agreeing on all checklists.

## Complete-law converse

Suppose a source and the same apparatus start independently, with the same model parameters and positive expansion branch. The full distribution of $E$ fixes the law of $E^2/\Omega^2=Q+M$, where $M$ is the apparatus squared momentum. The Laplace transform of that sum is the product of the transforms of $Q$ and $M$. The known transform of $M$ is strictly positive at every positive argument, so the transform of $Q$ is fixed. For integer-valued momenta, equality of generating functions on $(0,1)$ determines all coefficients.

Tracing the source gives a mixture of apparatus evolutions indexed only by $Q$ with precisely these weights. The same conclusion holds for adaptive tests confined to the apparatus, since the free evolution never changes $Q$ and source coherences vanish in the trace. Thus the **full** initial expansion law fixes all such apparatus histories under these assumptions. The converse need not hold with initial correlations, altered couplings or an intervention on the signal. It is a statement about ensemble laws and gives no guarantee that a single measurement of expansion can replace the pointer.
