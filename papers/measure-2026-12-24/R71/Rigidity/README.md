# When a single comparison fixes an entire curvature profile

**R71 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [General inverse](../Inverse/README.md) · [Two-part reader](../Signal/Robust.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Rigidity.lean) · [Compiler](Lean-log.txt)

The [finite-data obstruction](../Inverse/README.md) allows departures in different parts of the field geometry to cancel. What if the curvature everywhere stays on one side of the hyperbolic value? This premise has to be justified independently. Under it, a single comparison has a stronger meaning.

## A one-sided rigidity theorem

Compare the radial metric $du^2+S(u)^2d\phi^2$ with the hyperbolic reference $H(u)=\sinh u$. Use unit spatial twist, speed $v=6$, response radius $R=1.3$ and the equations of [the inverse experiment](../Inverse/README.md). Let $K=-S''/S$ in these units. Suppose $-2\le K\le0$ and either $K\ge-1$ throughout the tested interval or $K\le-1$ throughout. Both poles are regular with $S(0)=0,S'(0)=1$. Assume the outward leg reaches $R$. The speed and units must be common.

Write $C_S$ for the scalar

```math
C_S=\tfrac12\int_0^R P(u/R)[\rho_S(u)-\rho_S(u/2)]\,du,
\quad P(y)=16y^4(1-y^2)^2,\quad \rho=ds/du .
```

Then $C_S=C_H$ forces $K=-1$ on the entire interval. If $K$ is less negative anywhere in the upper class then $`C_S<C_H`$. More negative anywhere in the lower class gives $C_S>C_H$. Equality means equality of the exact classical response. A finite quantum reading can only bound a deviation.

**Proof.** Negative or zero curvature gives $S\ge u$, $S'\ge1$ by integrating $S''=-KS$. Variation of constants yields

```math
S(u)-H(u)=\int_0^u \sinh(u-z)[-K(z)-1]S(z)\,dz .
```

The same identity with cosine hyperbolic gives the derivative difference. Both have the common sign of $-K-1$ when it does not change sign. For $W=S S'$ this implies

```math
|W_S(y)-W_H(y)|
=|H(S'-H')+S'(S-H)|\ge y\int_0^y z\,|K(z)+1|\,dz.
```

The travel-time equations are $s'=\rho$ and $\rho'=e^{2s}W\rho^3$ with common initial $(s,\rho)=(0,1/v)$. Increasing $W\ge0$ increases both solutions componentwise. For example, write the system as its two integral equations and iterate from the same nonnegative data on each short interval of existence. Monotonicity in both variables preserves the ordering at every iterate and in the limit. As $\rho\ge1/v$, the larger derivative exceeds the smaller by at least $v^{-3}|W_S-W_H|$.

Integrate that difference from $u/2$ to $u$ and then against $P(u/R)/2$. Interchanging nonnegative integrals gives
$$
|C_S-C_H|\ge\frac1{4v^3}\int_0^R z|K(z)+1|
\left[\int_z^R P(u/R)(u^2-\max(z,u/2)^2)du\right]dz .
$$
The weight is continuous and strictly positive in the interior. Equality of responses forces the continuous curvature gap to vanish there and hence at the endpoints.

For $b=R/2$, restrict to $z\le b$ and $b\le u\le R$. Both $z$ and $u/2$ are at most $b$. The term in parentheses is therefore at least $u^2-b^2$. For the radius-weighted mean departure

```math
D_b=\frac{2}{b^2}\int_0^b z|K(z)+1|\,dz
```

we get

```math
|C_S-C_H|\ge
\frac{b^2}{8v^3}\int_b^R P(u/R)(u^2-b^2)\,du\ D_b
=\frac{809047447}{17031168000000}D_b .
```

In particular a discrepancy of at most two millionths implies $D_b<0.0422$. The weight is the radius in the chosen coordinates. This does not bound the largest error at a point.

## What a finite memory can certify

For the quantum bound take a smooth even curvature profile on the whole radial line, $-2\le K\le0$, with $|K'|\le-K$. Use the odd extension of $S$ and the [constrained Hamiltonian](../Signal/Dynamics.md) with this $S$. The one-sided condition is needed only over the tested interval for interpreting the discrepancy.

The solutions are bracketed by the flat and $K=-2$ solutions. This follows from the same variation of constants with the corresponding fundamental functions. Thus the timing and size bounds of [the speed-controlled reader](../Signal/Robust.md) hold at speed 6. On the whole line the potential $W_{\rm pot}=e^{2s}S^2/2$ has second derivative $e^{2s}(S'^2-KS^2)>0$. Its third derivative is $e^{2s}(-4K S S'-K' S^2)$. Hence $|W_{\rm pot}'''|/W_{\rm pot}''\le2\sqrt2+1<4$. In the [relative energy proof](../Signal/Bound.md), use 4 instead of 3 in the Taylor remainder, and 32 instead of 24 in the differential bound.

Use $M=2^{104},V=2^{128}$, momentum half-widths $V2^{-80}$, and the even incoming state at speed 6. Use 14 rotor pairs with $`g_l=\pi\,800\,2^l`$ and the compensated response. The state coefficients are those of $(1+z+\cdots+z^{2047})^8$ normalized in squared norm, padded to length $N=2^{14}$. Here $G<42000000$ and $\eta=2^{-79}$. Replace the load term by $2100000000/M$ and $e^3$ by $e^4$ in the bound for $r$. The resulting state norm discrepancy is below $0.000026$.

Use the inverse Fourier readout with period $1/800$ and no extra bias. Outside a circular neighborhood of one millionth, the sine denominator is at least $0.0025$. Since the coefficient norm is at least $2048^8/\sqrt N$ by Cauchy, the Fourier error amplitude is at most $\sqrt N/(2048\cdot0.0025)^8<0.000272$. The resulting failure probability is below $9\times10^{-8}$. All coefficients are bounded [in the calculation](results.txt). The range is away from the circular seam by the flat and more negative comparison values.

Consequently the probability of both observing a value within one millionth of the hyperbolic reference and having $D_b\ge0.0422$ is below $9\times10^{-8}$ for each admissible fixed input. This is a bound on a false acceptance under the model assumptions. It is not a posterior probability that the geometry is hyperbolic. Finite empirical precision, reference preparation, apparatus calibration and external detection errors are not included.

## A smooth rival that defeats a single comparison

Take $K_c(u)=-1+(\cos(2u)-c)/4$ for $-1\le c\le1$. These smooth profiles meet the global derivative bound. At $c=-1$ the response is strictly below the reference and at $c=1$ strictly above. The ODE solutions vary continuously in $c$ and always reach the radius, so some nonconstant profile gives exactly the hyperbolic response. The code estimates $c$ near 0.445. The existence argument is independent of that numerical estimate. The equality concerns the leading scalar response. It does not guarantee equality of every quantum observable.

The Lean file proves the positive-weight implication for a continuous gap, its consequence under a weighted budget, the tolerance and probability algebra. The curvature comparison, integral transformation and quantum bounds require the written reasoning above. This is a conditional constraint on the internal field metric. It supplies no evidence that nature chooses one side of the curvature hypothesis.
