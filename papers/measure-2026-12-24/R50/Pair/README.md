# Two independent signs in one gravitating solution family

**R50 · Classical four-way control**  
[Clock and action](../Clock.md) · [Early causal control](../Control/README.md) · [Collector](../Counts/README.md) · [Check](check.py) · [Run](results.txt)

Choose $`d,e\in\{-1,1\}`$ independently. One fixed channel of a receiver in the [clock model](../Clock.md) can have the two frozen readings
$$
\frac{R^2}{I}(X_1(x),X_2(x))=340(d,e)\cos x_1
$$
for **all four choices with exactly the same spacetime and total stress tensor at every event**. The first frozen record, even as a whole spatial field, gives no information about the second sign for fair independent inputs. This claim concerns the selected channel. Earlier time traces and other channels could distinguish the preparations.

## Two quadratures with their gravity included

Use the same homogeneous matter, clock and gates, with vanishing pointer momenta, blank records and $C=6$. Take $`0<R\le1/2`$, $T=0.6R$, $I=0.32R$, and even $N\ge 2\cdot10^{10}(0.5/R)^4$. The two nonnegative gates $G_j$ have area $I$ in reference time $u$, supported on $[0,T]$ and $[2.6-T,2.6]$. Actual conformal time $s$ obeys $ds/du=B/b$.

Replace the six wave fields by thirteen with identical kinetic normalization. Use periodic real lifts with zero winding. For the six-component vector $h=(\cos x_1,\sin x_1,\ldots,\cos x_3,\sin x_3)$ take the initial solution in the form

```math
\Phi=M(f(s)h,\,g(s)h,\,0),\qquad M=4096/R^2,\qquad
F=\begin{pmatrix}f&g\\ f'&g'\end{pmatrix},\qquad F(0)=\mathbf 1_2 .
```

The last scalar starts blank and will allow a unit channel to have any projection in the closed unit disk. The two sextets have the same spatial frequency and start respectively in displacement and velocity. Their integrated wave charges vanish. As in the clock solution, each sextet has pointwise isotropic stress with zero flux. The wave energies and pressures add. In particular, for $z=b^{-3}$, prime denoting $d/ds$,

```math
 y''+2(b'/b)y'+y=0\quad(y=f,g),\qquad
 b'=b^2 h_{\rm exp}/w,\qquad
 h_{\rm exp}^2=(1+z)^2+\frac{wM^2}{4Nb^2}\|F\|_{\rm F}^2 .
```

Here $`\|\cdot\|_{\rm F}`$ denotes the Frobenius norm. These are coupled equations. No unperturbed metric is substituted into the wave equation.

For every initial vector, $(y^2+y'^2)'=-4(b'/b)y'^2\le0$. Thus $`\|F\|_{\rm op}\le1`$, $`\|F\|_{\rm F}^2\le2`$. On the expanding branch, $0\le h_{\rm exp}-(1+z)\le wM^2/(4N)<0.108$ using $w<32$. In dimensionless proper time $\sigma$, the reference logarithmic expansion rate $1+B^{-3}$ decreases with $\log B$. Scalar comparison gives
$$
0\le\log(b/B)\le0.108\sigma .
$$
Through $u=\pi$, $\sigma<0.14$ and $B<1.26$, hence $1\le b<1.28$ and $`0.98<ds/du\le1`$. Boundedness closes continuation of the expanding solution.

The [conditional routing budget](../Counts/README.md) needs $0.540104$ of actual conformal time after freezing, a separate requirement. For $N\ge 2\cdot10^{11}(0.5/R)^4$ the same comparison gives $ds/du>0.9984$ and hence $s(\pi)-s(2.6)>0.9984(\pi-2.6)>0.5407$. The weaker bound at the lower $N$ suffices for the two records alone.

## Why the two gates cannot be redundant

Let $r(s)=(f'(s),g'(s))$. For any early and late times $`s<t`$ in the gates, $1.96\le t-s\le2.6$, so $\sin(t-s)>0.51$. Let $Z$ solve the oscillator equation with $Z(s)=1,\ Z'(s)=0$. Propagating from $s$ to $t$ and using $\det F(s)=1/b(s)^2$ gives

```math
\det\begin{pmatrix}r(s)\\r(t)\end{pmatrix}=-Z'(t)/b(s)^2 .
```

To bound the numerator, $(bZ,bZ')$ follows unit-frequency rotation plus $\mathrm{diag}(b'/b,-b'/b)$. Its norm is at most $b$ by contraction. Variation of constants bounds the deviation from pure rotation by $\int_s^t b'(\xi)d\xi=b(t)-b(s)$. Consequently, writing $a=b(s)$,
$$
-\frac{Z'(t)}{b(s)^2}
\ge \frac{1+\sin(t-s)}{b(s)b(t)}-\frac{1}{b(s)^2}
> \frac{1.51}{1.28a}-\frac1{a^2}
\ge \frac{1.51}{1.28}-1 .
$$
The last function of $a$ is increasing on $[1,1.28]$. Form the normalized gate matrix $D$ by rows

```math
D_j=I^{-1}\int G_j(u)\,r(s(u))\,\frac{ds}{du}\,du .
```

Each row has norm at most one. By bilinearity the determinant is a positive weighted double integral of the pointwise determinants, hence
$$
\det D>0.98^2(1.51/1.28-1)=0.172571875.
$$
This uniform separation of the two responses is the key. It survives both gate averaging and the change in geometry.

## Programming the source while leaving the receiver fixed

Take $c=(340/4096)D^{-1}(d,e)^\top$. Its norm is below $0.964$ since the adjugate has Frobenius norm at most $\sqrt2$. Mix just the two cosine-$`x_1`$ fields and the blank scalar by the constant orthogonal matrix

```math
O=\begin{pmatrix}
\mathbf 1_2-cc^\top/(1+\delta)&-c\\
c^\top&\delta
\end{pmatrix},\qquad \delta=\sqrt{1-c^\top c}.
```

Apply this to the initial data and keep reading the last scalar. The metric, wave equation, summed stress and material equations with zero pointer momenta are invariant under this operation. The exact rotated solution therefore uses the very same $D$ used to prepare it. This is a construction on lifts. A general orthogonal map need not preserve a compact target's identification lattice in winding sectors.

The last scalar is $M(c_1 f+c_2 g)\cos x_1$. Integrating its derivative writes the two claimed records. For the ball weight of [Counts](../Counts/README.md), the cosine average is at least $1-R^2/22\ge87/88$. A coefficient error of Euclidean norm at most $0.001$, completed to another orthogonal source rotation, leaves both signed ball readings above $(340-4.096)87/88>332$ in scaled units. Their pointwise magnitudes stay below $345$. Exact equality of the first records across late signs requires exact calibration. A systematic error could leak the late bit.

The [script](check.py) checks the rational margins and independently replays coarse calibrations at twice the resolution. For $R=1/2,\ N=2\cdot10^{10}$ the numerical determinant is about $0.618$ and $b(u=\pi)\simeq1.26468$, compared with the reference $2^{1/3}$. The proof uses neither estimate.

This example establishes independent classical records in a common self-gravitating background. The inputs have been deliberately set. The result does not hide the second bit from every early local observable, establish a quantum variance law on the coupled geometry, or supply an amplifier.
