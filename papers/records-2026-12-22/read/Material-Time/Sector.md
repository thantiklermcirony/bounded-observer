[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Sector.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A constrained sector that can be evolved directly

[Guide](README.md) · [Reduction](Reduction.md) · [Variation argument](Response.md) · [Code](../../collection/Material-Time/sector.py) · [Results](../../collection/Material-Time/sector.txt)

A check on the gravity and clock signs should start from the reduced Hamiltonian itself. Use a homogeneous unit coordinate cell with winding rods and $\gamma=e^{2l}I$, momentum $P=2\mathrm{tr}(\pi\gamma)$ conjugate to $l$. Keep one signal pair $(u,p)$ and the active clock $(T,b)$. For this check replace the spatial switch and probes by a homogeneous potential $\tfrac12 f(T)u^2$ with

```math
 f(t)=\exp[1-1/(1-(2t-1)^2)]\quad(0<t<1)
```

and zero elsewhere. The two-clock and gravitational part retains the convention and normalization of [Reduction](Reduction.md). With unit volume the Hamiltonian is $-\sqrt{2\Delta}$ where
$$
 \Delta=H^2P^2/6-b^2-p^2-3e^{4l}-e^{6l}f(T)u^2 .
$$
There is no explicit material time in this Hamiltonian. Launch at $(l,P,T,b,u,p)=(0,-6/H,0,1,a,0)$, so $\Delta=2$. The script uses the full Hamiltonian vector field, retaining the factor $\sqrt{2/\Delta}$ in the velocity and force equations. It checks that $\Delta$ stays within $10^{-10}$ of two at all stored integration steps. This is a numerical test of constraint reconstruction and drift.

Independently put $l' = H\sqrt{(1+e^{4l})/2}$ on the background and solve
$$
 U''=-e^{6l}f(s)U,\quad U(0)=1,\quad U'(0)=0,\qquad
 W''=-\tfrac12e^{6l}f'(s)U^2,\quad W(0)=W'(0)=0 .
$$
The reduced solution predicts $(T(3)-3)/a^2=W(3)+O(a^2)$. At $H=0.04$ the separate variational calculation gives $W(3)\simeq-0.587413811$. In the nonlinear evolution this ratio moves from $-0.606964533$ at $a=0.2$ to $-0.587432281$ at $a=0.00625$. The last column of error coefficients in the [replay](../../collection/Material-Time/sector.txt) approaches a finite number.

Finally perturb the launch at zero signal. Since $\dot T=b\sqrt{2/\Delta}$, its initial linear perturbation is $3\delta b/2+H\delta P/2+3\delta l$. It stays constant in this zero-signal sector. This agrees with [Noise](Noise.md) because $`\delta P=2\mathrm{tr}\,\delta\pi-12\delta l/H`$. For the direction $(0.1,0.2,-0.3,0.4,0,0)$ the predicted time-three variation of $T$ is $2.412$. The symmetric difference in the last test gives $2.412003148$.

This computation deliberately keeps a homogeneous interaction active across space. It tests the orders in amplitude and the gravitational contribution to initial clock velocity. It cannot reproduce the three-dimensional departure of the direct wave or certify the $H^3$ tail in that different design.
