# A source that turns between encounters

**Daniel John Murray · R480 · Reconstructing a qubit from a display with no timestamp**

[Guide](README.md) · [Exact arithmetic](turn.py) · [All window widths](every.py) · [Finite experiments](Short.md) · [Exact recovery](Cut.md)

## 1. Change only the source evolution

[R477](../Draft-R477/Main.md) uses a stationary source. Give that source a coherent two-state degree of freedom. In every tick apply the same controlled interaction $W$, then one fixed source rotation $M$. The combined step $U=(I\otimes M)W$ is constant throughout. In the explicit case take

```math
 M=\frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}.
```

The rotation is part of the assumed dynamics. A genericity result below makes its role testable. No argument here selects a rotation for nature.

The reference at vertex zero is positive. In a two-component carrier spin sector take $\chi=X,\alpha_4=Z$. The two display signs begin in the Bell state $(|++\rangle+|--\rangle)/\sqrt2$, the same superposition in the sign and flip bases. Measure the product of their final ordinary signs. Discard everything else. Each statistical trial has a fresh copy of the source with the same unknown initial density matrix
$$
 \rho=(I+r_x X+r_y Y+r_z Z)/2 .
$$
The integer age is drawn independently of the input and other trials. No intervention occurs during the run.

The conserved product $Z_z Z_a Z_b$ starts positive, so the display product has the statistics of the vertex sign $Z_z$. The two equal-flip sectors are related by conjugation with $Z_z$, which fixes the launch and commutes with $M$. It suffices to compute $Z_z$ in the positive equal-flip sector. The full [isometry argument](Cut.md) also preserves the answer for a reader with access to every output.

In that sector the four registers have sizes $5,2,2,2$ in the order route, spin, vertex, source. Let $V$ insert the route $v=(2,1,1,1,1)^T/\sqrt8$. With $D=\mathrm{diag}(1,1,1,-1)$ on vertex and source,

```math
\begin{aligned}
 S&=\mathrm{diag}\left(X,-X X_z,-X X_z,-X,(-2X+\sqrt5 ZD)/3\right),\\
 R&=2VV^\dagger-I,\quad W=(I-iR)(I+iS)/2.
\end{aligned}
```

Here unindexed spin matrices act on the carrier. Put $e_0=(1,1)^T/\sqrt2,\ e_1=(1,-1)^T/\sqrt2$ in this convention. At vertex zero use the three prepared spins
$$
             e_0,\qquad e_1,\qquad (e_0-i\sqrt5 e_1)/\sqrt6 .
$$
Call the corresponding input isometries from the source $J_j$. The three parity means for a uniform age in a window of length $N$ starting at $t_0$ have the form $y=\alpha_N+A_N r$. Row $j$ of the augmented coefficient table is half the trace against $I,X,Y,Z$ of
$$
 E_j=J_j^\dagger \left( N^{-1}\sum_{t=t_0}^{t_0+N-1} U^{-t} Z_z U^t\right) J_j .
$$

**Result.** For windows starting at zero the three means determine the initial density matrix exactly at the level of probability laws for **every $N\ge5$**. The rank is zero at widths one through three and one at width four. The limiting three means reconstruct the state for arbitrary starts. Reconstruction is an ensemble statement. The [single-copy inverse](Cut.md) fails at width fourteen.

## 2. A basis of twenty columns

Take the eight columns of $V$, their eight images under $S$, and the four coordinate vectors of route 4 at vertex one (routes numbered from zero). The space they span is invariant. The involution $S$ exchanges the first two sets and preserves the third. $R$ adds only columns of $V$ to a sign reversal. A turn of the source preserves the first and third spaces and its commutator with $S$ has image in the third. This holds for every source turn.

For exact arithmetic use the spin basis $e_0,\sqrt5 e_1$ and its metric $\mathrm{diag}(1,5)$. In that basis $\chi$ becomes diagonal and $\sqrt5\alpha_4$ becomes $`\left(\begin{smallmatrix}0&5\\1&0\end{smallmatrix}\right)`$. Let $G$ be the full metric. Form $B$ with the above columns, dropping the route normalization and using $3S$ for the middle group. The [integer solver](turn.py) constructs
$$
      L=(B^\dagger G B)^{-1} B^\dagger G,\qquad L B=I_{20}.
$$
It checks the inverse, invariance $BLUB=UB$ and preservation of the metric after restoring the common step denominator. Work with $O=LZ_z B$ and the step in these coordinates. The common factors used for integer powers are tracked separately. The metric matters when contracting the launch columns and when normalizing a recovery.

## 3. Exact average without fitting frequencies

Take any nonzero scalar multiple $T$ of the restricted step. For $i,j=0,\ldots,19$ form
$$
       H_{ij}=\mathrm{Tr}(T^{i+j}),\qquad b_i=\mathrm{Tr}(T^i O).
$$
The code solves $Hc=b$ by integer elimination with exact back substitution, checking the equality. All pivots are nonzero after row exchanges. If $z_k$ are the eigenvalues of $T$ counted with multiplicity, $H$ is the product of their Vandermonde matrix with its transpose. Invertibility certifies 20 distinct eigenvalues. In their eigenbasis the equation states precisely that $\sum_j c_j z_k^j$ equals the $k$-th diagonal element of $O$ for every $k$. Therefore the time average of $Z_z$ compressed to this space is $\sum_j c_j T^j$. Off-diagonal entries vanish by the finite geometric sum. Common scalar rescaling in the trace calculation affects the polynomial representation only.

The limiting coefficients, shown rounded down to nine decimals, are

| Spin | Offset | $X$ | $Y$ | $Z$ |
|---|---:|---:|---:|---:|
| 1 | −0.024299782 | 0.024994030 | 0.026804960 | 0.018745522 |
| 2 | 0.007563322 | −0.002704144 | 0.017081876 | −0.002028108 |
| 3 | 0.002252805 | −0.001809798 | 0.018702390 | 0.006396852 |

The determinant of the three response columns is in $(0.0000038726,0.0000038727)$ and the maximum absolute row sum of $A^{-1}$ is below 268. Both use the exact rationals, independently of the printed rounding. Thus $r=A^{-1}(y-\alpha)$ is unique. The [full motion comparison](motion.py) tests the 320-component device against the compressed calculation through tick 512. It independently checks both turns by numerical spectral decomposition.

## 4. Why the angle is not a single coincidence

Modulo a global phase a source turn is proportional to $aI-i(bX+cY+dZ)$ for a nonzero real quadruple. Use this unnormalized matrix in $T$. Its entries are linear in these parameters. The determinant of $H$ is homogeneous of degree $2\sum_{j=0}^{19}j=380$. When column $j$ is replaced by $b_i$ in the linear solve, the degree drops by $j$. Multiplying by $T^j$ restores degree 380. Clearing $\det H$ thus gives polynomial entries of degree 380 for the response, whose three-column determinant numerator has degree 1140.

Both required polynomials are nonzero at $(3,0,4,0)$. Their common good set has full measure on the sphere of unit turns. On the real one-parameter family $(a,0,c,0)$ the two projective root counts together are at most $380+1140=1520$ with multiplicity. This is an upper bound on possible exceptions. At a spectral degeneracy this particular calculation can fail even though another read may succeed. No good conditioning follows from generic rank.

Two exceptions are instructive. A stationary source gives the [R477 blindness result](../Draft-R477/Time.md). If the turn exchanges the two basis states deterministically, each initial basis path has a different final source label. Tracing that label removes all dependence on initial source coherence, at every age. For $M=-iY$ the [exact calculation](turn.txt) leaves a nonzero $Z$ response at spin three and no $X,Y$ response. Its rank is one.

## 5. From the limit to every width

For the explicit turn let $z_1,\ldots,z_{20}$ now be the normalized unit phases of the restricted step. The mean-square mass of all off-diagonal age averages for a test length $m$ is

```math
 L_m=\sum_{i\ne j}\left|\frac1m\sum_{a=0}^{m-1}(\bar z_i z_j)^a\right|^2
 =\frac{400m+2\sum_{a=1}^{m-1}(m-a)|\mathrm{Tr}\,U_{\rm active}^a|^2}{m^2}-20 .
```

The exact moments give $L_{171}<0.145$. If two phases have chord distance $d$, their one squared average is at least $1-(m^2-1)d^2/12$. Indeed $|z^a-z^b|\le |a-b||1-z|$ on the unit circle. Sum the squared differences over both indices using the variance of consecutive integers. Both orderings contribute. A distance at most $0.019$ contradicts the bound.

For a window of length $N$ starting anywhere, every off-diagonal entry in an orthonormal eigenbasis is attenuated to at most $2/(0.019N)$ of its modulus. The compressed observable has Frobenius norm at most $\sqrt{20}$. Each parity mean therefore differs from the limiting prediction by less than $471/N$, uniformly over all input states. The error in each row of $A_N$ has Euclidean length at most $471/N$, by considering inputs with opposite Bloch vectors. The absolute row-sum norm of $A^{-1}(A_N-A)$ is below $268\sqrt3\cdot471/N$, strictly below one for $N\ge220000$. Hence $A_N$ is invertible there. A fixed unknown start is a nuisance parameter for exact finite inversion. The uniform error bound needs no knowledge of it.

For $t_0=0$ the [integer rank test](every.py) covers all widths through 220,000. It propagates the ket and conjugate columns separately with $i$ mapped to opposite roots of $-1$. It tests the determinant of the unnormalized cumulative three response columns in two prime fields. No division by the window length is used, including when a length is divisible by the prime. Row normalizations are immaterial. The two zero lists intersect only at 1, 2, 3 and 4. A nonzero reduction certifies a nonzero determinant over the rationals. The [short calculation](Short.md) checks the ranks at these first four widths and supplies an independent rational test through 64. This completes the all-width result.

## 6. Finite costs and prior work

For independent signs the exponential bound used in [R479](../Draft-R479/Seven.md) gives one-sided sampling error below $\exp(-n t^2/2)$ for a deviation $t>0$. At widths of at least 100,000, distinguish the two signed $Y$ inputs by comparing the first spin's mean with its limiting offset. The margin exceeds $0.0268-471/100000>0.022$. Thus 45,000 trials give error below $1/50000$ separately for each sign. For widths at least ten million use 300 million trials per spin and the limiting inverse. The union bound for six tails at deviation $0.00032$ is below $1/50000$. The component error is then below $268(0.00032+471/10^7)<0.1$. These conservative bounds allow arbitrary starts. The [zero-start test](Short.md) uses substantially fewer trials for its two fixed alternatives. [Synthetic data](motion.txt) include both explicit hidden ticks and binomial draws from computed finite means.

Dynamical tomography has substantial precedents. [Kech](https://arxiv.org/abs/1605.06786) studies a fixed measurement at selected evolution times. [Chantasri and colleagues](https://arxiv.org/abs/1805.11807) study inference from continuous measurements with controls. Here the timestamp is discarded, three probe preparations are available, and only a single parity per independent run enters the estimate. The model assumes the turn, the probe and the sampling law. It gives no reconstruction of an arbitrary unknown trajectory from one life history.
