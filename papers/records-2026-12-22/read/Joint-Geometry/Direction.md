[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Direction.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Is the average clock blind to the orientation of its own marks?

**[D] Conditional selection test · 21 December 2026**  
[Guide](README.md) · [Four marks](Four.md) · [Local waves](Rods.md) · [Expanding frame](Expansion.md) · [Lean](../../collection/Joint-Geometry/Response.lean)

The four reference gradients have zero vector sum and isotropic total stress. A local wave experiment can still tell a vertex direction from a coordinate axis. Can this be detected by driving and reading only the average clock? Under the assumptions here two coefficients of that single response suffice. One coefficient alone misses a nonlinear example at exactly the common minimum of the graph.

## 1. A specified source and reading

Work at equal load $(q,W)$, with $g=\sqrt{2W}>0$, gradients $g u_i$ in the tetrahedral directions of [Four](Four.md), and the positive branch $h_{qq}>0$, $b=h_W>0$, $h_q b=q$. Freeze the metric in an orthonormal frame, choose unit lapse and zero shift, and use only the scalar principal part. Apply the same weak source $J$ to the $\dot q_i$ equation of each mark and read the average $T$. This specifies the forcing and excludes an extra directional input or filter. The transfer calculation neglects the dynamics of the source and any backreaction. A physical realization of this response requires additional work.

For a spatial Fourier mode with wavevector $k n$, $|n|=1$, and frequency $\omega$, put $s=\omega/k$, $\mu_i=u_i\cdot n$. Define
$$w=b h_{qq},\qquad e=g^2 h_{WW}/b,\qquad d=-g h_{qW}.$$
Differentiating the flux equation gives $h_{qW}=-q h_{WW}/b^2$ and $w=1+q^2 h_{WW}/b^3$. Thus $d^2=(w-1)e$. Eliminate $\delta q_i$ from the two linearized Hamilton equations in [Rods](Rods.md). The normalized response is
$$\mathcal R(s,n)=-\frac{k^2}{h_{qq}}\frac{\delta T}{J}
=\frac14\sum_i \frac{1}{(s-d\mu_i)^2-w(1+e\mu_i^2)}.$$
The normalization is common to the two directions, so it need not be known to test equality. This is an ideal rational response away from resonances. Expanding at large $|s|$ is an algebraic way to compare two such functions, without a requirement of physically infinite frequency.

## 2. Only two directions

For one denominator let $m=d\mu$, $r=w(1+e\mu^2)$. The coefficients of $s^{-2},\ldots,s^{-6}$ of the reciprocal are
$$1,\quad 2m,\quad 3m^2+r,\quad 4m^3+4mr,\quad 5m^4+10m^2r+r^2.$$
Compare $n=u_1=(1,1,1)/\sqrt3$ with $n=(1,0,0)$, keeping the marks fixed. The projected cosines are respectively $(1,-1/3,-1/3,-1/3)$ and two copies each of $\pm1/\sqrt3$. Their means and second moments agree, while their third and fourth moment differences are $2/9$ and $4/27$. For vertex minus axis the first three response coefficients therefore cancel. Using $d^2=(w-1)e$, the next two differences are
$$\boxed{\Delta_5=\tfrac89 d e(2w-1),\qquad
\Delta_6=\tfrac4{27} e^2(16w^2-20w+5).}$$

Suppose both vanish and $e\ne0$. The first requires either $d=0$ or $w=1/2$. In the first case $w=1$ by the constraint on $d$. The last polynomial is 1 at $w=1$ and $-1$ at $w=1/2$. Both contradict the second equation. Hence **both vanish exactly when $h_{WW}=0$ at the tested load**. For the converse $h_{WW}=0$ gives $d=e=0,w=1$, so the entire response is direction independent.

At the [common energy minimum](Expansion.md) with $q=g=1$, the nonlinear square-root law has $w=1/2$, $e=d=-1/2$. The odd test vanishes but the even difference is $-1/27$. The free law gives zero for both. This is why the leading directional effect alone cannot settle the question.

## 3. What this selects

On a connected open load range, passing both tests everywhere forces $h_{WW}=h_{qW}=0$, so $h_W=b$ is constant and
$$h=q^2/(2b)+bW+\text{constant}.$$
No calibrated absolute wave speed under load is used. A single passing load cannot imply a whole free law. Even the exact cosmic trajectory samples only a curve in load space. A fixed arrangement of scalar gradients can physically break rotation symmetry in its response despite isotropic pressure. Demanding directional equality for this composite clock is an **additional physical condition**. Nothing about bounded memory alone forces it.

[Algebra](../../collection/Joint-Geometry/Response.lean) checks the recurrence terms, substitutions and exclusion of the two exceptional values. [Numerical tests](../../collection/Joint-Geometry/expansion.py) compare the expressions with the recurrence for the four actual projections. The asymptotic coefficients are subject to model and resolution error in any experimental implementation.
