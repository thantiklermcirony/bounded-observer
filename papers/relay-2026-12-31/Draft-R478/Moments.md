# Two signals and the effect of a delay

**R478 · [Main theorem](Main.md) · [Exact moments](moments.py) · [Lag table](moments.txt) · [Physical cross-check](physical.txt)**

This note derives the signals used in the [finite reader](Read.md). Write $\chi=X,\alpha_4=Z$ and $K=(7X+\sqrt5 Z)/3$. The two constructions give binary observations with mean zero at every tick for opposite vertex labels. The [invariant subspaces](Direct.md) prove this for the first. The second follows from the [clock calculation](Clock.md) after exchanging the two spin eigenvectors in the launch.

## 1. Separate signs and a random spin label

For equal vertex labels the active spin matrices are $H_w=K-wX$, $w=0,2,-2$. Their eigenvalues are $\lambda=\pm\sqrt{L_w}$ with $L_w=6-14w/3+w^2$. Index these six choices by $i$. The weights are $d_0=1/2$ and $d_2=d_{-2}=1/4$. Put
$$
 P_i=\tfrac12(I+H_{w_i}/\lambda_i),\quad h_i=\lambda_i/8,\qquad
 x_i=(1+h_i)/2=\cos\theta_i,\quad s_i=\sin\theta_i>0,\quad a_i=(1-h_i)/s_i.
$$
Write $C_i=\cos(t\theta_i)$, $S_i=\sin(t\theta_i)$, $B_i=S_i/s_i$.

Start at vertex zero in route $v$ with displays $++$ and the two equally likely spins of [the direct test](Direct.md). Project on $++$ at the end. Position must be zero by the conserved product $Z_zZ_aZ_b$. Each flip-label pair has weight $1/4$ in the projected amplitude. Opposite flip labels give two identical vertex-zero terms with $w=0$. For equal flip labels the two vertex-flip eigenvalues have equal weights, giving $w=\pm2$.

By [the R477 plane calculation](../Draft-R477/Finite.md) the route component along $v$ of that amplitude is
$$
 T-iU,\qquad T=\sum_i d_{w_i} C_i P_i,\qquad
 U=\tfrac12\sum_i d_{w_i}(1-h_i)B_i P_i .
$$
Indeed projecting $SV$ along $v$ gives $h_i$ on the eigenvector. The route component perpendicular to $v$ is a real matrix times the common factor $(i-1)/2$, since the only remaining coefficients of $SV$ are $B_i$. Its squared norm is the same on the two conjugate input spins. Both $T$ and $U$ are real symmetric. The imaginary part of the effect is $UT-TU$. The difference of probabilities on $(1,\pm i)^t/\sqrt2$ is minus twice its upper-right entry. Expanding gives

```math
 D(t)=\sum_{i,j} H_{ij} a_j C_i S_j,\qquad
 H_{ij}=\frac{\sqrt5\,d_{w_i}d_{w_j}(w_i-w_j)}{6\lambda_i\lambda_j}.
```

The skew part $`(P_iP_j)_{12}-(P_iP_j)_{21}`$ supplies the factor involving $w_i-w_j$. This independently reproduces $D(3)=-7\sqrt5/4608$ and the [four-sign calculation](direct.txt). The binary observation used below is $r(2Y-1)$, where $Y$ indicates $++$ and $r$ is the random spin choice.

## 2. A correlated launch with one visible sign

Use the vectors $u,w$ of [the clock paper, section 3](Clock.md), now with the two spin assignments exchanged. Display $b$ is in the positive flip eigenstate. Prepare $a$ and the spin as
$$
 \tfrac1{\sqrt2}(|X_a=-1\rangle w+|X_a=+1\rangle u).
$$
Return the sign $Z_a$ alone. Let $i=0$ denote $\lambda_0=-\sqrt6$ in the zero-hop sector and take $j$ over the four terms with $w_j\ne0$. Define
$$
 c_j=-\frac{w_j\sqrt{5/54}}{4\lambda_j},\qquad
 \rho_j=\frac{5/2-h_0-h_j-h_0h_j}{4s_0s_j}.
$$
For equal vertex labels the sign mean is
$$
 F(t)=\sum_j c_j(C_0 C_j+\rho_j S_0 S_j).
$$
For opposite labels it is identically zero. To verify the formula, the two flip sectors differ on one route of weight $1/8$, so the product of their two route involutions compressed on $v$ is $3I/4$. The cross spin matrix element of the right spectral projection is $c_j$. In the plane overlap the real sine product coefficient before dividing by $s_0s_j$ is $(1-h_0)(1-h_j)/4+(3/4-h_0h_j)/2$. This yields the numerator above. For opposite labels the two initial spin eigenvalues remain in orthogonal sectors. [Direct reconstruction](physical.py) uses the original 160 by 160 matrices for both sources through tick 1,024.

Both spin assignments work, with different coefficients. The [three-clock proof](Clock.md) and [inverse calibration](Inverse.md) use $+\sqrt6$ on the left. The finite 384-group design and [population bound](Population.md) use $-\sqrt6$ on the left. Mixing the two choices would change the filter.

## 3. What two readers can recover

For two independent launches conditional on a common hidden time, let $f$ be either of the above equal-label means. Assign positive if the binary results agree. With the second reading delayed by $\ell$, the equal-prior success is $1/2+R_f(\ell)/4$, with
$$
 R_f(\ell)=\lim_{N\to\infty}\frac1N\sum_{t=0}^{N-1}f(t)f(t+\ell).
$$
This particular decoder is exactly at chance on the negative input. Fourier orthogonality on [the six independent circles](../Draft-R477/Angles.md) gives, for the first launch,
$$
 R_D(\ell)=\frac14\sum_{i,j} H_{ij}^2
 \left[a_j^2 C_i(\ell)C_j(\ell)+(1-h_i)(1-h_j)B_i(\ell)B_j(\ell)\right].
$$
The second summand comes from the reversed index pair and $H_{ji}=-H_{ij}$. For each $w$ the signs of its square root can be summed separately. For example $a_j^2=4(8-\lambda_j)/(24+\lambda_j)$ has mean $4(768/(576-L_{w_j})-1)$ over the two signs. Thus $R_D(0)=61481285/7623424416$. [Shared.lean](Shared.lean) checks the six rational contributions. [moments.py](moments.py) uses the pairs $a+b\sqrt{L_w}$ and the sine and cosine recurrences, with rational output at every lag.

For the second launch $R_F(0)=\sum_j c_j^2(1+\rho_j^2)/4$. More generally, the autocorrelation is the sum of the squared magnitudes of the Fourier coefficients times the corresponding cosines of the lag. [Integer enclosures](band.txt) check both launches.

| Lag | $R_D$ | $R_F$ |
|---:|---:|---:|
| 0 | 0.00806479 | 0.03152100 |
| 1 | 0.00764146 | 0.03067891 |
| 7 | 0.00072334 | 0.00981516 |
| 8 | −0.00048749 | 0.00556506 |
| 12 | −0.00328196 | −0.01003820 |
| 16 | −0.00296473 | −0.01689018 |

If the lag is known one may reverse the decision when the correlation is negative. The transition at eight ticks concerns this fixed decoder and preparation. The correlation is oscillatory. There is no general permanent cutoff at that lag.

Independent jitter on the two ages, uniform on $0,\ldots,L-1$, instead gives $[L R_D(0)+2\sum_{\ell=1}^{L-1}(L-\ell)R_D(\ell)]/L^2$. This is a mean square and tends to zero. Truly independent long hidden windows give identical limiting channels by [the clock theorem](Clock.md).
