# The same message through a much smaller machine

**R250 · What a prepared launch can and cannot reveal**

[Overview](README.md) · [Return test](Return.md) · [Simulation](reuse.py) · [Results](reuse.txt)

Imagine a receiver listening for a particular chord. It can reproduce that chord perfectly while routing the individual notes quite differently. A second listener who can play one note at a time can tell the devices apart. Here the chord is a spatial wave. The unknown information riding on that wave stays arbitrary.

## 1 · Exact minimum with free mixing

Let $F$ be the $W$ visible modes of a single excitation. Each of $n\ge2$ forward steps has prescribed fresh visible block $K_j$, a strict contraction. Select a $k$-dimensional subspace of launch profiles in $F$. Require that for **every** profile in it the visible amplitudes at **every** forward prefix agree with the fresh escape model, $K_{j-1}\cdots K_0 f$. The unobserved part is allowed to recombine. The comparison runs without intermediate measurements.

**The minimum final hidden dimension is $W+k$ if arbitrary rotations are allowed.** For the lower bound, after the first step the escaped part on the launch space has rank $k$, since $`I-K_0^*K_0>0`$. Its contribution to the visible output of the next step must vanish identically. In the padded unitary of the [main proof](Return.md), $`A_1 A_1^*=I-K_1 K_1^*>0`$. The kernel of $A_1$ has dimension $D-W$, so $D-W\ge k$.

For attainment take $W$ active hidden modes and $k$ storage modes. At each step mix the visible and active modes by a unitary completion of $K_j$, carrying the storage unchanged. On the programmed launch space the resulting hidden columns span at most $k$ dimensions. Apply a fixed unitary to the hidden output sending this span into storage. Thus the active modes start the next step empty on all these trajectories. Plan every rotation offline from the specified launch **space**. They are linear operations on all inputs. This proves the matching upper bound. For one step only, $W$ hidden modes suffice.

Even programming every spatial launch at the original entrance costs only $2W$ hidden modes with unrestricted mixing. Starting at different interfaces and checking for returns changes the question. For a fixed internal label all dimensions here count spatial modes. Tensoring the action by the identity carries an unknown qubit and any correlations with an untouched reference.

## 2 · A local construction for one launch

Take $K=(I+S_W)/2$ with the rightward clipped shift and alternate it with its adjoint. We now use $W$ storage modes, one at each site, in addition to the visible and active rails. The local design has $2W$ hidden modes. Local optimality is open.

First mix visible $f_j$ and active $g_j$ at each transverse index $j=1,\ldots,W$ into

$$
 a_j=A_j f_j+B_jg_j,\qquad b_j=B_j f_j-A_jg_j,\qquad
 A_j=\sqrt{(2j-1)/(4j)},\qquad B_j=\sqrt{(2j+1)/(4j)}.
$$

Set $`f'_1=a_1`$. For $2\le j\le W$ pair adjacent outputs as

```math
 f'_j=c_j a_j+d_j b_{j-1},\qquad h_{j-1}=d_j a_j-c_j b_{j-1},
 \qquad c_j=\sqrt{j/(2j-1)},\quad d_j=\sqrt{(j-1)/(2j-1)}.
```

Set $h_W=b_W$. These are orthogonal operations. With $g=0$ the two coefficients $c_j A_j$ and $d_j B_{j-1}$ both equal $1/2$, and $A_1=1/2$. Thus the entire fresh visible block is $K$. Reflect the transverse ordering to implement $`K^*`$. The combined step has bounded degree and range at most one transverse site.

For the real reference profile calculate the new active output $h$ and carried storage $r$ at each site. Apply the following precomputed rotation to **all** active and storage amplitudes at that site, using the identity when its denominator vanishes.

```math
 \frac{1}{\sqrt{h^2+r^2}}\begin{pmatrix}r&-h\\h&r\end{pmatrix}.
```

On the reference input it turns $(h,r)$ into $(0,\sqrt{h^2+r^2})$. Induction proves agreement on every visible prefix. On other inputs stored amplitudes can feed the visible rail later. No nonlinear norm operation is performed on an unknown state.

## 3 · Place it in the R249 receiver

For clarity, R249 used distinct layers $0,\ldots,M$, joined by isometries $U_j$ and the static Hamiltonian $`H=2I-\sum_j g_j(U_j+U_j^*)`$ on the one-excitation sector. At layer $j$ the evolving launch has scalar clock amplitude times the forward product applied to the launch. Indeed the adjoint of a layer map takes the next programmed state back to the preceding one. The span of these layer states is invariant and carries the same scalar tridiagonal clock. A port operation writes the accepted unknown label into one memory. Other outputs have blank memory. The argument includes backward hops of the uninspected clock.

Use the top right singular vector as the programmed flight input and collect its corresponding output. The compact construction changes neither that product on the visible rail nor the clock. Carry all hidden rails past collection without a write. The resulting channel at a single inspection is the same mixture of an intact label and a blank. There is no claim about repeated inspections, full hidden amplitudes or additional injection ports on the static machine.

For $W=269$, $n=256$, source depth 160 and $M=2308$, conditional fast acceptance is $\cos^{512}(\pi/539)=0.991340805\ldots$. R249's previously derived clock floor 0.998741802 on the interval $[336,577]$ gives at least 99.0093% intact success at any one such inspection in model units. This last number inherits the R249 clock proof. The present replay checks the flight and multiplication, without recertifying the earlier clock estimate.

| Layout | Hidden dimensions at flight exit | Spatial modes across separate layers |
|---|---:|---:|
| Fresh escapes | 68,864 | 139,735,775 |
| Local three rails | 538 | 1,751,687 |
| One programmed launch, arbitrary rotations | 270 | No local layout claimed |

Both counted layouts use $135^2+26$ modes through preparation. Each keeps $W$ visible modes per layer thereafter. The compact design adds $2W$ at every subsequent layer. The fresh design adds another $W$ at each flight step and retains these additions through the last layer. The count measures possible carrier positions, with one carrier present. It excludes control and diagnostic hardware.

**The geometry changed.** In the original layout a visible front advances two longitudinal units per forward step. An escape advances just one at departure and no future step can recover the deficit if it advances by at most two. Thus it cannot meet the same maximal front. Here both hidden rails travel alongside the front. The factor of 79.77 in the table measures the price of two different requirements. R249's lower bound for strictly slow routes remains intact.

## 4 · A second launch separates the designs

The [numerical check](reuse.txt) compares all visible prefixes on the programmed wave. The maximum difference in vector norm was below $2\times10^{-13}$. A middle-site launch **at the flight entrance**, followed by a count over all fast exits before collection, gave 3.52446% in the fresh layout and 25.61813% in the compact layout. The test changes both the preparation and what the observer reads. It is distinct from the [monitored return test](Test.md).

The original success probability alone cannot tell an observer how much of the hidden history remained available. A law about what can be distinguished must say which other preparations and checks are physically available to that observer.
