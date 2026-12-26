# When a small change in position matters

**Daniel John Murray · The Bounded Observer · R229 · Exact rank test**

[Interactive matrix](index.html) · [Construction](Event.md) · [Polynomial calculation](offset.py) · [Results](offset.txt)

In the initial data of [Event §1](Event.md), multiply the spatially varying part of $K$ by $s$. Leave the value of $K$ at the origin, the initial density and the initial wave values fixed. Use the positive velocity root specified there for each new slope. Thus the central reference velocity also stays fixed.

How many independent equations does the material neighbourhood supply at the centre for the ten quantities in [Action §3](Action.md)?

| Slope magnitude | Central rank | Consequence |
| --- | ---: | --- |
| 0 | 4 | The homogeneous preparation cannot probe the pseudoscalar sector. |
| Approximately 0.7141311165 or 3.4498550028, exactly as defined below | 9 | One linear combination is lost at that event. Nearby positions recover it. |
| All other positive magnitudes | 10 | Both curvature values vary independently and the local inverse applies. |

These ranks use the full noiseless derivatives. A rank-nine event need not admit a second consistent global law. It defeats this one pointwise inversion.

## Two isolated losses

Write $u=s^2$. At the centre the wave determinant remains $3/4096$ and the spatial invariant minor is $1536s^3$. The determinant of the response is

$$
 \det\mathcal M=\frac{4096}{9}s^{12} Q(s^2),
$$

```math
 \begin{aligned}
 Q(u)={}&1390257350641474747760640\,u^4\\
 &-32518093796281829879775232\,u^3\\
 &+240044086163699811849573376\,u^2\\
 &-616033225857408702474594336\,u\\
 &+255954352861412880856464897 .
 \end{aligned}
```

The script uses the Sturm chain over the rationals to count exactly two positive roots of $Q$. Evaluating at squared rational endpoints isolates their positive square roots inside $(0.71413111,0.71413112)$ and $(3.44985500,3.44985501)$. The nine-by-nine minor obtained by deleting the $01$ row and the Ricci column has constant greatest common divisor with $Q(s^2)$. This proves rank exactly nine at all four nonzero signed roots. At zero the script checks the nonzero columns and one four-by-four minor.

## A second location within the same initial preparation

For $s\ne0$ follow the initial line $y=z=0$ from $x=0$ to $x=-1/(2s)$. If $w=sx$ then $v^2=9-2w-4w^2$. It equals nine at both ends and stays positive throughout. The spatial pairs can be rotated in their internal planes at either point. The contractions used for gravity are independent of these phase rotations. The second matrix is thus computed by replacing $sx$ in the initial $K$ by $sx-1/2$ in coordinates centred at that endpoint. This is an exact translation. It does not change the law, preparation or stress prescription.

The offset determinant is a polynomial in $s$ of degree 20. Its greatest common divisor with $Q(s^2)$ is constant. Hence when the central rank is nine the offset rank is ten. For a fixed exceptional slope, the determinant varies analytically along the segment. Its value at the other end prevents it from vanishing on any initial subinterval. Consequently full rank occurs arbitrarily close to the centre. The curvature minor stays nonzero near the centre by continuity, and the wave rank persists. This last step matters because the endpoint test alone would not check the other two ranks.

## Why a finite computation proves the polynomial identities

Use a Taylor expansion centred at either endpoint. At preparation the constant metric and its first time derivative have degree zero in $s$. Nonconstant metric derivatives of total order $j$ through four have degree at most $j-1$ in $s$. To see this, spatial derivatives of $K$ are linear in $s$, the only spatially varying initial velocity has spatial coefficients of order $k$ of degree at most $k$ by its positive square root, and the metric at time zero is constant. In the recurrence for the next second time derivative, a spatial derivative costs at most one degree, products of first metric derivatives have the stated bound, and the displayed matter source through degree two has degree at most its Taylor order. Inverse metric and volume series use a constant initial matrix.

Consequently curvature derivatives of orders zero through two have degrees at most 1, 2, 3 and the corresponding bounds for $P$ are 2, 3, 4. The ten column bounds obtained by multiplication are
$$
 (0,1,3,4,5,4,5,6,7,0).
$$
Their sum is 35. Every determinant or minor used above has degree at most 35, so equality at the 36 distinct integers from $-17$ to 18 proves the identities. At $s=0$ the offset polynomial is evaluated by the translated local formula only. There is no finite physical offset of $-1/(2s)$ at zero.

## Interpretation

Moving through the room changes which combinations of the field equations are independent, even at fixed physical law. The ability to recover a local response does not increase monotonically with the size of the gradient. Conversely, $s^{12}$ makes the determinant small near the homogeneous limit in these coordinates. The determinant alone is not a condition number. The interactive matrix displays its entries after scaling columns and gives a separate sensitivity estimate. Neither quantity measures the noise level of an actual detector.