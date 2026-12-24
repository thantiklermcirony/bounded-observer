# An ordinary count that runs both ways

[Guide](../README.md) · [Try the comparison](../Demo/index.html) · [Exact memory theorem](../Horizon/README.md) · [Composition in Lean](Ledger.lean) · [When it fails](../ReturnMap/ReturnMap.lean) · [Independent checks](check.py) · [Results](results.txt)

**Which information survives a change of coordinates?** Suppose an observer has counted all the possible visible histories of a one-bit device. Let $a$ count those ending at zero and $b$ count those ending at one. Include the initial bit. The two devices below each have two starting possibilities. They agree at the first step and disagree at the second.

| Commands | Update of $(a,b)$ | Initial | After one command | After two |
|---|---|---|---|---|
| Flip or clear | $(a+b,a)$ | $(1,1)$ | $(2,1)$ | $(3,2)$ |
| Hold or clear | $(a+b,b)$ | $(1,1)$ | $(2,1)$ | $(3,1)$ |

Count **distinct visible histories**, including the initial bit, once each. Multiple command histories giving the same visible history count as one. The [first theorem](../Horizon/README.md) shows that for flip or clear, $a+b$ is exactly the minimum state count for a reversible device required to work until this stopping horizon. For hold or clear the histories are nonincreasing. A clear followed by repeated clears either keeps an old zero or replaces a one. The same representative-history proof gives $h+2$ states at step $h$. A clear permutation cycling through $1,0_0,\ldots,0_h$ in that order, with identity for hold, attains the bound from $1,0_0$.

## 1 · Where the Euclidean square enters

Draw two histories from the list, in order, allowing repetition. Count the pairs whose final readings agree. The number is exactly

$$
D_h=a_h^2+b_h^2 .
$$

This is the ordinary squared Euclidean length of the count vector. It follows from counting pairs. No metric on physical space has been introduced. Equivalently $D_h/(a_h+b_h)^2$ is the agreement probability for two independent uniform draws from the list. Uniform commands need not induce uniform histories. A single observed bit does not reveal this population count.

For flip or clear put $J_h=2D_{h+1}-3D_h=a_h^2+4a_h b_h-b_h^2$. Direct substitution gives

$$
2D_{h+1}=3D_h+J_h,\qquad 2J_{h+1}=5D_h+3J_h,\qquad 5D_h^2-J_h^2=4 .
$$

The last equation holds initially and the first two equations preserve it. It is also the square of an integer identity, $5D^2-J^2=4(a^2-ab-b^2)^2$. Consequently the coordinates $(\sqrt5 D/2,J/2)$ lie on the unit hyperbola. This is a property of a count, with no assumed background curvature.

## 2 · A bounded reading, an additive reading, a return

Set $z_h=J_h/(\sqrt5 D_h)$, $v=\sqrt5/3$ and $\varphi=(1+\sqrt5)/2$. All the following identities are exact. The original Bounded Observer composition appears here with a particular step size,

$$
z_{h+1}=\frac{z_h+v}{1+z_hv},\qquad
z_h=\frac{z_{h+1}-v}{1-z_{h+1}v}.
$$

In the additive coordinate $r(z)=\tfrac12\log((1+z)/(1-z))$ the same step reads

$$
r(z_{h+1})=r(z_h)+2\log\varphi.
$$

Thus the ordinary shift in the additive coordinate, the integer counts and bounded composition describe the same sequence. The [Lean connection theorem](Ledger.lean) imports the original BoundedObserver.Einstein module and joins both directions to the [sharp horizon result](../Sharp/Sharp.lean). The extra theorem Ledger.reconstruct proves that equal exact readings in this family imply identical horizons and state counts. In fact

$$
D_h=\frac{2}{\sqrt{5(1-z_h^2)}},\qquad
h=\frac{r(z_h)-r(2/\sqrt5)}{2\log\varphi},\qquad
N_h=F_{h+3}.
$$

The inverse relies on the family, normalization and initial condition. Scaling all counts by the same factor leaves $z$ alone. An arbitrary point on a graph of $z$ cannot tell us its absolute scale.

| Horizon | Minimum states | Matching pairs $D$ | Reading to 9 decimals | Reading to 3 decimals |
|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 0.894427191 | 0.894 |
| 1 | 3 | 5 | 0.983869910 | 0.984 |
| 2 | 5 | 13 | 0.997630328 | 0.998 |
| 3 | 8 | 34 | 0.999653919 | 1.000 |
| 4 | 13 | 89 | 0.999949500 | 1.000 |
| 8 | 89 | 4,181 | 0.999999977 | 1.000 |

An observer given only the rounded value 1.000 cannot tell which of the last three situations applies. In a fixed known family an exact coordinate change loses nothing. Rounding or discarding a record does. The derivative $dr/dz=1/(1-z^2)$ explains the sensitivity. At horizon 8 this factor is already above 21 million. The [display](../Demo/index.html) lets the reader change the resolution.

## 3 · The test that could fail

Eliminate $J$ to obtain the ordinary forecast $D_{h+2}=3D_{h+1}-D_h$. Its first prediction from 2 and 5 is **13**. The hold-or-clear device yields **10**. Even the two matrices' singular values agree. Neither the first few numbers nor the bounded form alone justifies applying it to a different evolution.

There is an exact reason. Take any invertible real two-by-two map $M$ acting on a real column $u$, put $`x=\|u\|^2`$, $`y=\|Mu\|^2`$, $`w=\|M^2u\|^2`$, and let $s=\mathrm{tr}(M^TM)$ and $g=\det(M)^2$. Then

$$
w-sy+gx=(Mu)^T(M^TM-MM^T)(Mu).
$$

Therefore the recurrence holds **for every starting vector** precisely when the matrix is normal, meaning that it commutes with its transpose. Evaluation on two axes and their sum determines the symmetric quadratic form. Invertibility makes all three probes accessible. A single restricted orbit could accidentally pass.

If $r=\sqrt{s^2-4g}>0$ and $u\ne0$, define $Z(x,y)=(2y-sx)/(rx)$. It lies between −1 and 1 since $y/x$ is a weighted average of the eigenvalues of $M^TM$. It can attain an endpoint on a principal direction. With $y>0$ the exact composition test is

```math
Z(y,w)=\frac{Z(x,y)+r/s}{1+Z(x,y)\,r/s}
\quad\Longleftrightarrow\quad w-sy+gx=0.
```

For $r=0$ the two gains coincide, the squared length simply scales, and this normalized contrast is undefined. For both command models $s=3,g=1$. The first matrix is symmetric. The second is a shear. Its first recurrence residual is −3. [ReturnMap.lean](../ReturnMap/ReturnMap.lean) proves the criterion, the link to the bounded update and this counterexample. [Exact enumeration](results.txt) checks all 2,112 invertible integer matrices with entries from −3 to 3. Of those, 360 pass the all-starts test. This fraction depends on the chosen catalogue and has no probability interpretation for nature.

## 4 · What has actually been learned?

A Euclidean calculation can be indispensable. Here its very meaning is the number of agreements between pairs of histories. A hyperbolic relation follows when we compare those counts across horizons under a particular update. A physically meaningful interpretation requires us to specify how the counts are obtained and whether the dynamics belongs to the family. The same addition formula can arise from many mechanisms. Its appearance by itself cannot select gravity, a velocity, or the geometry of the cosmos.

The inverse recovers the required size of a device from an exact family reading. It cannot return a particular individual's erased history from the visible bit. That distinction matters even to an observer who knows the equations perfectly.

[Ledger proof log](Lean-log.txt) · [Normality proof log](../ReturnMap/Lean-log.txt) · [General rate](../Rate/README.md) · [Quantum error test](../Noise/README.md)
