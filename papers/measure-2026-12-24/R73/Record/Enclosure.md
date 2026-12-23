# How the first turn is bounded

[Main result](README.md) · [Ball arithmetic](check.py) · [Output](results.txt) · [Independent ring](ring.py)

At the advancing edge of the 64-site preparation, only one of the two side vertices has a nonzero turn. The earlier vertex and the other side are on the unperturbed trajectory. Other disturbances cannot reach this vertex first. This is a domain-of-dependence statement for the chosen local recurrence.

Write $s=S_q(u)$ and $c=C_q(u)$ for the free radius's functions. About the current free point $M$ choose a radial unit tangent $e_1$ and transverse unit tangent $e_2$. Represent the perturbed side by

$$
R M+X e_1+Y e_2,\qquad R=\sqrt{1-q(X^2+Y^2)}.
$$

Here $R$ is a component in the moving frame. Initially $u=0.15+hv/(1+h/2)$, $X=sc(\cos(\alpha h)-1)$ and $Y=s\sin(\alpha h)$. The radially moving reference has just crossed a free step of length $\delta=u-0.15$. Set $s_d=S_q(\delta)$ and $c_d=C_q(\delta)$.

In this frame the two side points have normalized midpoint with half-sum norm $H=\sqrt{(1+R)/2}$. The previous free point is $c_d M-s_d e_1$. Its inner product with that midpoint is $C=[c_d(1+R)-qs_dX]/(2H)$. The [projected rule](../Diamond/README.md) multiplies the **sum** of the side points by

$$
g=\frac{\sqrt{1-\rho^2(1-C^2)}+\rho C}{2H}
$$

and subtracts $\rho$ times the earlier free point. Here $\rho=(127+2n)/(129+2n)$ at step $n$. The new free step has $s_d'=\rho s_d$, $c_d'=\sqrt{1-q(s_d')^2}$. Update $(s,c)$ by the sine and cosine addition identities. With $p=gX$, $Y'=gY$ and $C_N=\sqrt{1-q[(s_d'+p)^2+(Y')^2]}$, the radial component in the next frame is

$$
X'=c_d'p+s_d'\frac{q[2s_d'p+p^2+(Y')^2]}{c_d'+C_N}.
$$

The fraction is $c_d'-C_N$ rationalized to avoid cancellation. At $q=0$ the affine formula is the same with $R=C_N=H=C=1$. The regular branch follows by continuity from the incident data. At each step both relevant sides are within 0.1 of the common earlier point. The next free point and the new front are each within 0.1 of the unperturbed side. Their mutual distance is below 0.2, on the positive branch for the spherical case.

The polar angle at a station is $\arctan z$ where $z=Y/(sR+cX)$. The code checks both arguments positive and below 0.02. In the ratio of the two angles we evaluate $Y_{16}/Y_8$ as the product of the eight $g$ factors. For the other factors use $1-z^2/3\le\arctan(z)/z\le1$. This retains the common launch amplitude inside the two correlated measurements. At 160 bits the code covers 32 speed and two launch-strength cells. It widens the ideal ratio by $(1+\epsilon_2/\phi_{16})/(1+\epsilon_1/\phi_8)$ over the stated error intervals.

The [second implementation](ring.py) uses full arrays in a fixed frame with all 32 diamonds in every layer. For each label it checks the center, four corners and 251 seeded interior launches. Sixteen-bit records use nearest bins in the nominal run. Separate runs force the first word to 0, 1, half scale and the largest word, including outcomes outside the good-reading event. Each checks the clock charge, positivity of clock increments, equality of the two routes and the full-field contrast. Omitting one carrier is a deliberate negative control. Floating-point agreement supports the implementation. The uniform guarantees follow from the local identities and interval calculations.
