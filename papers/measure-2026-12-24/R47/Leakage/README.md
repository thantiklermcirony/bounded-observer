# How much of the signal is already in the clock?

**R47 · A sharp constraint on stationary preparations**  
[An internal phase comparison](Phase.md) · [Clock calibration](../Physics/Calibration.md) · [Arithmetic](check.py) · [Output](results.txt)

In the [homogeneous constraint](../Background/Geometry.md) let two equally likely sources contribute squared loads 0 and $\Delta>0$. Both preparations have the same sharp squared expansion frequency $E$ in units of $\Omega^2$. The nonnegative body load $b$ and clock load $c$ satisfy

```math
 b+c=E-x\Delta,\qquad x\in\{0,1\}. 
```

The clock has $d$ relative rotor coordinates with integer momenta, so $c$ is a sum of $d$ integer squares. The two systems can be entangled. No product assumption or chosen clock measurement is needed for the bound.

Write $D_B,D_C$ for the total variation distances between the two body-load laws and between the two clock-load laws, respectively. Measuring a single load gives optimal equal-prior success $(1+D)/2$ from that load. Access to the whole subsystem can only help. The trace distances of the corresponding reduced states therefore obey the same lower bounds.

## The tradeoff

Let $R$ be the maximum length of an arithmetic progression with step $\Delta$ in the available clock loads in $[0,E]$. Then
$$
 \boxed{R D_B+(R-1)D_C\ \ge\ 1.}
$$
In particular if the body-load distribution is unchanged, the clock alone must identify the source with probability at least $\tfrac12+\tfrac1{2(R-1)}$. For $R=1$ the body-load supports are disjoint. The result limits a proposed clock whose very preparation is meant to conceal the source.

**Proof.** Partition the allowed clock loads into maximal chains at spacing $\Delta$. Define $g(c)$ to be the zero-based position within its chain. It takes values from 0 to $R-1$. For any body load that can occur, set
$$
 f(b)=2-g(E-b)\quad\hbox{if }E-b\text{ is allowed},
 \qquad f(b)=1-g(E-\Delta-b)\quad\hbox{otherwise}.
$$
When both values exist the expressions agree, since they refer to neighboring entries of a chain. The range of $f$ lies in $[2-R,2]$. Thus $f(b)+g(c)$ equals 2 for source zero and 1 for source one. Subtract the expectations. The difference for a bounded function is at most its range length times total variation, proving the claim. Coherences do not change this argument about commuting load measurements.

If the exact load equation fails with probabilities $\eta_0,\eta_1$ on the two preparations, apply the bound to their normalized restrictions to the correct event. Conditioning changes any marginal by at most $\eta_x$. Consequently the right side can be replaced by $1-(2R-1)(\eta_0+\eta_1)$, using the chains on the correct support. This conservative extension treats off-shell weight. A continuous change of the spectral levels requires a new support calculation.

## Sharpness

On a longest chain $c_0,\ldots,c_{R-1}$ take body values $b_i=E-c_{i+1}$ for $-1\le i\le R-1$, extrapolating the chain by one site. Use $E$ and a body spectrum that admit these nonnegative values. For the first preparation pair $b_i$ with $c_{i+1}$ and for the second with $c_i$, whenever those indices exist.

* With $i$ uniform on $0,\ldots,R-2$ for both, the body is identical and the two clock supports lose one endpoint each. Hence $D_B=0,\ D_C=1/(R-1)$.
* With the clock uniform on all $R$ entries for both, $D_C=0,\ D_B=1/R$.
* Mixing these two schemes in the same proportion in the two preparations gives every intermediate equality case. Equivalently use pure superpositions with square roots of those probabilities. Distinct loads on each side make the reduced states diagonal in the selected mode bases, so **no other single-subsystem test does better**.

These attainments require the companion levels to be available. The inequality alone is universal for the stated sharp-load model. It remains valid when the clock levels are degenerate. If $R$ is unbounded over an increasing family, the expansion budget must also grow since $E\ge(R-1)\Delta$.

## A threshold at fixed source separation 24

Use one source vector $(0,0,0)$ or $(2,2,4)$ and identical body-load laws. The following results refer to the number of **internal rotor coordinates** in the clock. They do not determine spatial dimension.

| Clock coordinates | Longest chain over arbitrarily large finite budgets | Least possible success from the complete clock alone |
|---:|---:|---:|
| 1 | 3 | $3/4$ |
| 2 | 13 | $13/24$ |
| 3 or more | Unbounded | Infimum $1/2$, approached with increasing budget |

**One.** The squares $1,25,49$ work. The classical [no-four-squares-in-progression theorem](https://dms.umontreal.ca/~andrew/PDF/amer.math.monthly.124.10.951.pdf#page=1) forbids a fourth distinct integer square for any nonzero step. This is an external result, not proved in the accompanying Lean file. For an odd step there cannot even be three, since squares modulo four are 0 and 1. In particular the two loads 0 and 105 of the earlier free detector, if implemented on this common stationary shell with one clock rotor and identical body populations, would be **perfectly distinguishable by clock momentum magnitude**.

**Two.** A sum of two squares divisible by 7 is divisible by 49. Checking square residues modulo 7 shows both components must vanish modulo 7. Among 14 terms spaced by 24, exactly two are divisible by 7, seven steps apart. Their difference $7\cdot24$ is not divisible by 49, so the chain must break. Thirteen work starting at 66986. The [witness list](results.txt) gives all 13 pairs of integers and the script verifies each exact sum.

**Three.** Every $1+24j$ is a sum of three squares by [Legendre's three-square theorem](https://isa-afp.org/entries/Three_Squares.html). Each chain has a compatible three-coordinate body using $b_i=1+24(R-i-1)$, with $E=c_0+24R+1$. Extra coordinates may be zero.

The arithmetic is sensitive to the specified separation. At step one, for example, a chain of eight three-square levels must contain a value 7 modulo 8 and hence is impossible. The statement about three coordinates is not independent of the question or spectral rule. In [the accompanying construction](Phase.md), the clock alone can be made almost uninformative while a joint reading succeeds with probability approaching one. The state is correlated at preparation.
