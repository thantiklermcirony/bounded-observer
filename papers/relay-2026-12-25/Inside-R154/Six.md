# Can fourteen beam pairs predict the fifteenth?

[Threshold theorem](README.md) · [Input without the answer](fourteen.csv) · [Offline calculator](six.py) · [Replay](six.txt) · [Lean algebra](Pair.lean)

**R154 · An operational test with six beam settings.** No supplied angles or synchronized clocks are needed for the numerical prediction. This is a synthetic design. It tests the same threshold law that ordinary relativistic kinematics would give. Agreement would not distinguish the proposed origin of that law.

## 1. What to measure

Choose six distinct directions of one wave species, labelled 0 through 5. Use the same target reaction and the same per-ray momentum unit every time a ray appears. Only relative multipliers within a ray are required. A multiplier changes the momentum of an individual quantum, not the rate of arrivals.

For settings $i,j$, scan positive multipliers $a,b$ until the threshold for the same identified products. Enter $D_{ij}=1/(ab)$. Vary the division of the input between the two beams to test that the inferred $D_{ij}$ remains fixed. Reproducible directions, stable ratios along each ray, genuine threshold access and separate acceptance checks are critical. The model predicts no finite threshold for a positive ray against itself. Put $D_{ii}=0$.

Hold the 4–5 results completely out of the choice of settings, calibrations and analysis. Choose four independent reference rays before the final comparison. Use the six reference pairs and eight links from them to the other two. Publish the predicted interval before inspecting pair 4–5. If the training pairs already contradict the geometry, report that failure.

## 2. Why this works

Write $p_i$ for the momentum of one unit of beam $i$. In the notation of the [main proof](README.md), the tilt cancels by additivity. Squaring the threshold relation gives

$$
D_{ij}=\frac{2}{M^2}[c(p_i)c(p_j)-G(p_i,p_j)].
$$

These are the mutual products of future null vectors $u_i=\sqrt{2}(c(p_i),p_i)/M$ with product $[u,v]=u_0v_0-G(u_s,v_s)$. An unknown stable positive scale per ray merely rescales its row and matching column. The predicted last entry scales in the same way. A setting-dependent offset or pair-dependent calibration can invalidate the inference.

For an exact finite symmetric table with zero diagonal and strictly positive off-diagonals there is a direct existence test. Set $k=D_{01}$ and, on the remaining indices, form

$$
B_{ij}=\frac{D_{0i}D_{1j}+D_{1i}D_{0j}}{k},
\qquad J_{ij}=B_{ij}-D_{ij}.
$$

The table is realizable in $d$ spatial dimensions if and only if $J$ is positive semidefinite of rank at most $d-1$. Indeed, the first two rays span a plane with product matrix having diagonal zero and off-diagonal $k$. The projected vectors $(D_{1i}u_0+D_{0i}u_1)/k$ have products $B$. The remaining transverse space is negative definite, so its ordinary Gram matrix is $J$. Conversely, start with such a plane, subtract the transverse Gram products and use the zero diagonal to obtain null vectors. Positive products against the first two ensure the same time orientation. Equivalently, the full table has one positive eigenvalue and at most $d$ negative ones. This uses standard indefinite Gram geometry. For related background with timelike rows see [Keller-Ressel and Nargang](https://doi.org/10.1093/comnet/cnaa002).

The smallest possible spatial dimension of the recorded directions is $`1+\mathrm{rank}\, J`$. The measurements cannot rule out additional unprobed directions. They leave overall scale, choices of frame, linear tilt and any unrelated dynamics undetermined.

### Three spatial dimensions

Let $C$ be the two by two block of $J$ for indices 2 and 3. If it is positive definite, the remaining transverse vectors in three spatial dimensions have to lie in their span. Write $r_i=(J_{2i},J_{3i})^T$. Check $J_{ii}=r_i^TC^{-1}r_i$ for $i=4,5$ before predicting

$$
\boxed{D_{45}=B_{45}-r_4^TC^{-1}r_5.}
$$

The transverse determinant and prediction are checked in [Pair.gram, Pair.omitted and Pair.fifteenth](Pair.lean). If the diagonal equalities hold exactly, the transverse residuals have zero length. Adding spatial dimensions cannot change that prediction. If the diagonal residuals are positive in a higher dimension, Cauchy–Schwarz bounds the unknown additional product by the geometric mean of the two residuals.

## 3. A synthetic design

The [fourteen entries](fourteen.csv) give $C=I$, $r_4=(3/5,4/5)$ and $r_5=(-3/5,4/5)$. Both required diagonal values are one. Here $B_{45}=17/8$, and the missing reciprocal product must be $17/8-7/25=369/200$. The corresponding threshold product is **$200/369$**, approximately 0.54200542. The input file has no row for this pair. To test the calculation we generated the table from known vectors. This is a withheld calculation on constructed data, not a scientific blind measurement.

The standard-library calculator accepts rational numbers and finite decimal strings. The two bounds in each row apply directly to the reciprocal product. If $a,b$ have strictly positive lower and upper limits, a conservative enclosure runs from $1/(a_{\rm high} b_{\rm high})$ to $1/(a_{\rm low} b_{\rm low})$. Include systematic effects. Work in a copy of the archive or keep new inputs elsewhere.

~~~text
python -B six.py --input fourteen.csv
python -B six.py
~~~

The first command checks exactly fourteen pairs, without the last one. The second checks the constructed example, all 720 permutations with ray rescalings, malformed or incompatible tables and error allowances. The reference inversion uses rational interval operations. If a determinant interval reaches zero, choose a better separated reference in a fresh design or improve precision. An interval surviving the checks does not certify a joint fit.

## 4. A stronger error check that leaves dimension open

For any real coefficients $s$, let $Q(s)=s^T D s$. For $t=(1,1,0,0,0,0)$, $Q(t)=2D_{01}>0$. The component of the vector sum for $s$ perpendicular to the timelike sum for $t$ has nonpositive square in **every** spatial dimension. Thus

$$
Q(s)\le\frac{(s^TDt)^2}{Q(t)} .
$$

The right side needs none of the withheld pair. This gives a linear bound on $D_{45}$ through its coefficient $2s_4s_5$ on the left. Choose the following vectors from the reference representation to cancel their nominal transverse and longitudinal residuals.

| Bound | Coefficients in beam order | Coefficient of the unknown |
|---|---|---:|
| Upper | $(-9,-9,0,-32,20,20)$ | 800 |
| Lower | $(-3,27,-24,0,20,-20)$ | −800 |

Multiply out the symmetric off-diagonal sums once per pair. Bound the left contributions from the fourteen known entries below, the absolute mixed sum above and the positive denominator below. This gives a conservative enclosure by rational arithmetic. Different settings can need different coefficients for useful precision. The program keeps these two fixed for reproducibility. The inequalities remain valid even when the coefficients are inefficient.

| Common relative half-width on training entries | Interval for the withheld reciprocal product, rounded outwards |
|---:|---:|
| 0 | 1.845 exactly |
| 0.01% | 1.84410 to 1.84556 |
| 0.05% | 1.84051 to 1.84778 |
| 0.10% | 1.83603 to 1.85055 |

At 0.10% a measured last central value **1% higher or lower** than 1.845, with the same 0.10% half-width on that measurement, is incompatible in either direction. These are deterministic error allowances. They describe this design and error convention only. There is no estimate of how easily a detector can achieve them. The [acceptance study](Evidence.md) shows one reason to be cautious.

For the exact identities above a single extra dimension cannot hide a failed last pair. In a noisy trial the simpler three-dimensional interval inversion can be wider than these two direct bounds because it reuses uncertain quantities. Comparing the two intervals alone does not identify a dimension.

**Boundary of the test.** Even exact finite null geometry does not establish a linear map from all physically added wave momenta to those reconstructed vectors. Independently check addition, ray homogeneity and the response to reweighting. Measurements of the product alone cannot determine how the two particles divided the final momentum. That takes a [separate comparison](Split.md).
