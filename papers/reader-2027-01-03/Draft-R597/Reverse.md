# A second calculation from the reading back to the source

**R597 · Interval enclosure of all physical response coefficients on a band**

[Source](adjoint.py) · [Numerical enclosures](adjoint.txt) · [Forward system](Spatial.md) · [Use in the record test](Band.md)

All intervals printed hereafter in [the transcript](adjoint.txt) have integer endpoints in units of $10^{-12}$. The calculation uses internal units $10^{-32}$. An interval over $l$ includes every real frequency in that interval, even though a particular finite torus has a discrete list.

Let $Z$ be a perturbation vector and append the constant source $A$ with zero time derivative. Write the linear evolution as $\dot Z=B(t)Z$ and the reading rate as $s(t) Z$. Instead of evolving every column, integrate the adjoint row from zero terminal data backward. In reverse time $\tau=t_f-t$ the equations are
$$
 \frac{d\lambda}{d\tau}=\lambda B+s,\qquad
 \frac{dY}{d\tau}=-F(Y),
$$
where $Y$ is the background with forward dynamics $F$. The derivative of the pairing with a forward solution verifies the formula including its sign. Pull the terminal value of this reverse calculation through the two launch constraints. The resulting row is $(\ell_l,K_l)$ on independent initial variables.

## How to reproduce the computation

1. Run the [R595 interval solver](../Draft-R595/fluid.py) to the active cutoff. Its enclosures include the time and full central state. Append two transverse squared scale factors, reciprocal reader enthalpy and reciprocal density, with the derivatives of those identities. Thus only polynomial operations with rational coefficients are needed for the evolution.
2. Choose a real cosine source. Reflection symmetry keeps diagonal metric and expansion variations real, off-diagonals imaginary and axial reader displacement and momentum imaginary in complex Fourier notation. For each sign of the product of gas momenta retain the stream with both transverse launch components positive. Its partner has the negative complex conjugate longitudinal displacement and momentum. Radiation uses the same reduction. The 25 real entries in the code are four entries of $g^{-1}\delta g$, the axial metric variation, four entries of $\delta K$, the axial expansion variation, twelve real stream entries, reader displacement, reader momentum and the level source.
3. Build the real linear arithmetic graph of the equations and transpose it by the product rule. At most one factor in a product depends on a perturbation. The graph includes the variation of the proper-time action. It uses $L_{12}=1-g_{22}/g_{11}$ and $L_{21}=g_{11}/g_{22}-1$ in the background. The variation of this connection uses the full spatial derivative. Treating it as only a change in the two diagonal entries loses a shear response.
4. Integrate the combined 49 variables backward with step $1/64$ until the final fractional step. On every step enlarge the initial box until the starting box plus $[0,h]$ times the derivative range lies strictly inside. This first-exit check bounds the solution on the slab. Enclose normalized Taylor coefficients through degree eight at the initial box and degree nine over the slab. Horner evaluation with outward rounding gives the next box by Taylor's theorem. Use the R595 time interval for the last fractional step. Each step allows a full interval of frequencies. At launch check inclusion of every known central value.
5. For each paired stream use the canonical norm. If one representative's raw displacement is $u+iv$ and its partner's is $-u+iv$, the real response is $a u+b v$. The complex row coefficients are $(a-ib)/2$ and $-(a+ib)/2$. After scaling the displacement by the square root of the individual weight, the squared norm contribution is $(a^2+b^2)$ divided by the combined weight. Use the same rule for momentum. A missing group contributes zero.

## What is enclosed?

For an isotropic packet of scaled canonical covariance $I/2$ define

```math
 C_l=(\Omega/4)\|\ell_l\|^2,\qquad \Lambda_l=-\Omega K_l/2 .
```

Throughout $2\le l\le2.001$ all six cases obey

```math
 5\,900\,000<C_l<6\,000\,000,\qquad 471000<\Lambda_l<472000.
```

For $-1/2,-1/3$ the chirps are both in $(471310,471770)$. For comparison the homogeneous $C_0$ of R596 is below 504, with $\Lambda_0$ between 51027 and 51041. The spatial number depends on how the canonical state is prepared. More than 5.8 million of the spatial coefficient in this chart comes from the reader displacement alone. This rules out interpreting the full result as a measurement of gravitational radiation.

The reverse calculation also pairs gradients of the two extreme gas preparations on $2\le l\le2.00001$. Use the same canonical labels in the two launches. The phases of the transverse momenta are fixed and the longitudinal sign is reversed for each matched group. Shape, gas, axial light and reader terms are summed in that order in the transcript. For example the plus gas quartet has total weight four at one endpoint, and the matched minus quartet has weight four at the other. The symplectic product of their unscaled real rows is divided by four. The narrow interval calculation gives
$$
 \frac{\Omega}{4}\Re(\ell_{-,l} J_{\rm can}\ell_{+,l}^{\dagger})>13 .
$$
At $l=2$ it lies between 19.21 and 19.22. The reader term and the terms from other fields partly cancel. Squaring each term separately would miss the cancellation.

The programs verify bounds within the equations stated in [Spatial](Spatial.md). They cannot check that the canonical model is realized by a physical material or that higher spatial terms are negligible.
