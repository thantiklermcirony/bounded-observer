# Checking the reader with truth after the guess

[Device](device.py) · [Transcript](device.txt)

The $32\times8$ isometry acts on the full four-site signal and unit-gap reference. It appends four zero-energy flags $(y,\ell)$. Both settings $t_P=\cos\theta_P$ are chosen before the sign arrives. The pair projector and flag readout commute with energy.

For one pair let $Q=1-P$, $a^2=Ps$, $h^2=Q(1-s)$, $b^2=P(1-s)$, $f^2=Qs$, $A=a^2+h^2$ and $d=2bft_P$. Write $z=b+xyf e^{-i\theta_P}$. Given $x$, the two unnormalized reference vectors for this pair and guess $y$ are
$$
 \ell=0:\quad \frac a2(1,z/\sqrt A),\qquad
 \ell=2:\quad \frac h2(z/\sqrt A,x).
$$
Their squared norms sum to $(1+xyd)/4$, including the pair probability. Zero vectors contribute no mass. After committing to $y$ and learning $x$, apply $\mathrm{diag}(1,u)$ or $\mathrm{diag}(u,x)$ respectively, with $u=\bar z/|z|$ for $z\ne0$ and $u=1$ otherwise. The corrected amplitudes are real and nonnegative. The population $A/(1+xyd)$ occupies level $0$ or $1$ respectively. No swap is required.

For either sign, conditional on the pair and averaged over its flags, the corrected state has

```math
 \rho_{00}=a^2+h^2(1-A)/A,\qquad
 \rho_{01}=\tfrac12\sqrt A\,(\sqrt{1+d-A}+\sqrt{1-d-A}).
```

Average these expressions equally over both pairs. The code checks this marginal and every positive-mass branch at absolute tolerance $3\times10^{-12}$. It also propagates the actual corrected vectors for three turns at full contrast. That example tests a fixed policy without optimizing it.
