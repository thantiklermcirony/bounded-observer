# Recovering motion when one side of the detector is brighter

**Daniel John Murray · The Bounded Observer · R198 · Angular calibration**

[Guide](README.md) · [Calculation](calibrate.py) · [Results](calibrate.txt)

A bright forward reading could mean motion or a more sensitive detector. Keep the same angular response while changing the moving state. **Three preparations and ten pairs of directions recover all three velocity vectors**, even with unknown forward versus backward bias, unknown overall strength on each run and collinear velocities. Two preparations suffice with a different design. In the massive quadratic model, four adaptive preparations recover the drift, rest energy and full spatial matrix under the visibility conditions below.

## 1 · The observable

Use three spatial dimensions in the coordinates calibrated by the massless waves. For a unit direction $u$ let the measured angular coefficient take the form

$$
 Y_i(u)=c_i h(u)\frac{|v_i|^2-(u\cdot v_i)^2}{(1-u\cdot v_i)^2}.
$$

Here $0<|v_i|<1$, $c_i>0$ is an unknown scalar and $h(u)>0$ is any common angular factor, including the squared source profile and directional efficiency. It may differ arbitrarily at $u$ and $-u$. Use distinct velocities and directions where every coefficient is positive. A rotation avoids the finitely many parallel directions if the angular coverage permits. Directions, their pairing, and the common gain across preparations remain physical inputs. The test requires resolved angular coefficients. A single integral over all angles cannot supply these data.

For two preparations with velocities $v,w$ form

$$
 t(u)=\tanh\left(\frac14\log\frac{Y_v(u)Y_w(-u)}{Y_v(-u)Y_w(u)}\right)
 =\frac{u\cdot D}{u^T H u},\qquad
 D=v-w,\quad H=I-\frac{v w^T+w v^T}{2}.
$$

The logarithm divided by four equals the difference of the inverse hyperbolic tangents of the two projections. The gains and both transverse numerators have canceled. The denominator $1-(u\cdot v)(u\cdot w)$ is strictly positive.

## 2 · A finite linear inversion

Use the three coordinate axes, the six normalized sums and differences of pairs of axes, and the normalized sum of all three. Every homogeneous cubic vanishing at these ten points vanishes identically. The axes remove the pure cubes, the sums and differences remove both mixed terms involving only two variables, and the last point removes the product of all three variables.

Solve the homogeneous linear equations $u\cdot D=t(u)u^THu$ for three components of $D$ and six entries of symmetric $H$. For any other solution $D',H'$ the cubic

$$
 (u\cdot D)(u^TH'u)-(u\cdot D')(u^THu)
$$

vanishes on the ten directions and hence everywhere. On the plane perpendicular to $D$ this forces $D'$ parallel to $D$ by positivity of $H$. Substitution forces $H'$ to have the same scale. Thus the matrix has rank eight.

The **middle eigenvalue** of the physical $H$ is one. Indeed $(vw^T+wv^T)/2$ has eigenvalues $0,(v\cdot w\pm |v||w|)/2$, straddling zero even for collinear vectors. Divide a null vector by the middle eigenvalue of its matrix part. This fixes both sign and scale.

## 3 · Three preparations fix the common motion

Take velocities $v_0,v_1,v_2$. From comparisons $01$ and $02$ set $`h_*=D_{01}-D_{02}=v_2-v_1`$ and $L=H_{01}-H_{02}$. Then

```math
 L=\frac{v_0h_*^T+h_*v_0^T}{2},\qquad
 v_0=\frac{2Lh_*}{|h_*|^2}-\frac{h_*(h_*^TLh_*)}{|h_*|^4},
 \qquad v_i=v_0-D_{0i}\quad(i=1,2).
```

Distinctness suffices. This is an inversion from 60 positive readings, with no prior reference velocity. As a consistency check, divide the readings by their reconstructed angular shapes. The result must have rank one across preparations and directions, with positive factors. A failure rejects the fitted law and gain assumptions together.

## 4 · The ambiguity with only two preparations

Opposite-direction contrasts alone give

$$
 mm^T=I+DD^T/4-H,\qquad m=(v+w)/2 .
$$

The alternatives are $(v,w)$ and $(-w,-v)$. They give precisely the same contrasts. The even part of the same data resolves the ambiguity if enough directions are available. Define

$$
 J_v(u)=\frac{|v|^2-(u\cdot v)^2}{1-(u\cdot v)^2},\qquad
 \sqrt{\frac{Y_v(u)Y_v(-u)}{Y_w(u)Y_w(-u)}}=
 \frac{c_v}{c_w}\frac{J_v(u)}{J_w(u)}.
$$

Reversing and negating the pair inverts the shape ratio. Both choices can fit with free positive scalar factors only if $J_v/J_w$ is constant over the sampled directions.

Use the 15 normalized directions proportional to $(1,i-1.5,j-1.5)$ for integers $i,j\ge0$, $i+j\le4$. Independent nonzero rescalings of coordinates and a common rotation are allowed. These points determine every homogeneous quartic. In the affine chart a degree-four polynomial vanishing at the grid vanishes on the first line of five points. Divide by that line's equation and repeat on four points, then three, two and one. The same grid determines cubics for section 2.

If $J_v=\lambda J_w$ there, clear denominators and replace constants in each quadratic by that constant times $|u|^2$. The resulting homogeneous quartic vanishes identically. Hence the proportionality holds on the entire sphere. Evaluation along $v$ forces $w$ parallel to $v$. For parallel velocities the ratio depends on the squared direction cosine through $(1-|w|^2 x)/(1-|v|^2 x)$ times a constant. Thus their magnitudes agree. Distinct velocities then imply $w=-v$, where the alternatives already coincide. This gives an exact two-preparation design with 60 readings.

## 5 · A deterministic uncertainty test for the three-preparation design

Suppose each log reading has absolute error at most $\epsilon$. Include any multiplicative departures from the common gain in this allowance. Each $t$ changes by at most $\epsilon$ since the hyperbolic tangent has derivative at most one.

Pack a symmetric matrix with diagonal entries and $\sqrt2$ times its three off-diagonal entries, so vector length equals the Frobenius norm. For $N$ directions the measured linear matrix has rows $`(u,-\widehat t\,\mathrm{pack}(uu^T))`$. Its operator error is at most $\delta=\sqrt N\epsilon$ since each packed outer product has norm one.

Let $\sigma_8,\sigma_9$ be its two smallest singular values in decreasing order, and let $\widehat x$ be a unit right singular vector for $\sigma_9$. A necessary condition is $\sigma_9\le\delta$. The true unit null vector has measured residual at most $\delta$, so its component perpendicular to $\widehat x$ is at most $\delta/\sigma_8$. Up to sign the two unit vectors differ by at most $b=\sqrt2\delta/\sigma_8$.

Orient $\widehat x$ so the middle eigenvalue $\mu$ of its matrix is positive. If $\mu>b$, the true unit vector of the matching sign also has positive middle eigenvalue, within $b$ of $\mu$ by the symmetric eigenvalue bound. After division by the respective middle eigenvalues the combined error of $D,H$ in packed norm is at most

$$
 e=\frac{b}{\mu}\left(1+\frac{1}{\mu-b}\right).
$$

For the formula in section 3, the linear map sending $v$ to $(vh^T+hv^T)/2$ has least singular value $|h|/\sqrt2$, by direct expansion. The displayed inverse is its least-squares left inverse. Replacing $h$ by its measured value perturbs this map on the true $v_0$ by at most the error in $h$ since $|v_0|<1$. Thus a velocity error radius is

$$
 r_0=\frac{2(e_{01}+e_{02})}{|\widehat D_{01}-\widehat D_{02}|},\qquad
 r_i=r_0+e_{0i}.
$$

Here the sum of the vector and matrix errors for one comparison is at most $\sqrt2 e$. Small singular values and nearly coincident states can make the guarantee uninformative. A zero denominator or failed scale test supplies no certificate. The bound concerns the angular coefficients after extraction. It does not establish that finite-frequency data have the required accuracy.

## 6 · Recovering the full massive law with four or five preparations

Suppose $v(p)=d+A p/W_p$, $W_p=\sqrt{m^2+p^T A p}$ with $A$ symmetric positive definite and $m>0$. Use a basis $p_1,p_2,p_3$ and the extra momentum $-p_1$. The velocity average for the opposite pair gives $d$. Write $u_i=v(p_i)-d$ and $r_i=p_i\cdot u_i$. Symmetry gives

$$
 \beta=\frac{p_j\cdot u_i}{p_i\cdot u_j}=\frac{W_j}{W_i},\qquad
 W_i=\frac{\beta r_j-r_i}{\beta^2-1},\qquad m^2=W_i(W_i-r_i).
$$

The formula uses $W_i^2=m^2+W_i r_i$. It works with any nonzero cross term and $\beta\ne1$. If no pair qualifies, add $p_4=2p_1$ and use $i=1,j=4$. Positive definiteness guarantees a nonzero cross term and $W_4>W_1$. Now

$$
 W_j=(r_j+\sqrt{r_j^2+4m^2})/2,\qquad A p_j=W_j u_j .
$$

The basis gives the entire matrix. Check symmetry, positivity and every original reading. For unit basis directions and $A$ proportional to the identity, four preparations can leave a continuum of choices. If the measured radial offset is $r>0$, any $m>0$ with $A=r(r+\sqrt{r^2+4m^2})I/2$ gives that same offset. The doubled momentum resolves it. These counts assume the required velocities are nonzero and subluminal, angular readings remain visible, and the exact functional form is given.

## 7 · Four adaptive preparations with uneven gains

The first two preparations at $p,-p$ fix their velocities by section 4. They also fix the offset

$$
 o(u)=\tfrac14\log[Y_p(u)/Y_p(-u)]-\mathrm{atanh}(u\cdot v(p))
 =\tfrac14\log[h(u)/h(-u)] .
$$

For any later visible setting $k$, subtract that offset from its log ratio divided by four and apply the hyperbolic tangent. This gives $u\cdot v(k)$. Three independent previously measured axes suffice per new setting. If one is blind, switch to another independent triple with visible coefficients.

Use the adaptive geometry of [Four.lean](Four.lean). Set $b=(v(p)-v(-p))/2=A p/W_p$. For each of two additional basis vectors $e$ take $w=e-p(b\cdot e)/(b\cdot p)$, rescale it to length $|p|$, and prepare $k=2p+w$. Then $p^T A w=0$ and

$$
 p^T A k=2p^T A p>0,\qquad k^T A k=4p^T A p+w^T A w>p^T A p .
$$

Both adaptive settings therefore give valid mass comparisons in section 6. Together with $p$ they form a basis. The count is $2\times30+2\times6=72$ angular coefficients when the selected directions are visible. The design requires the same directional response at all four settings. Stability of the sign selection and of the later divisions must be checked separately with noisy data. Section 5 is a bound for the three-preparation design.

[The replay](calibrate.py) compares both angular designs, tests the uncertainty radii, reconstructs 100 model laws with a fixed choice of momenta and 100 more with adaptive choices. It also shows the effect of dropping the common-gain assumption. With independent angular gains per preparation, any other nonvanishing velocity shapes can be made to match by dividing each reading by its proposed shape. One preparation alone has the same problem. These are synthetic tests.
