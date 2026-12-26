# When the detector changes the exponent

**R220 · Three distinct memories at the same end of the chain**

[Guide](README.md) · [Port model](Return.md) · [Exact reference readout](Reference.md)

In the direct escape model the emitted amplitude is already nonzero at the initial instant. What if a detector must first fill up? Keep the same hidden chain and compare what the observer actually receives. All rates below are angular-frequency parameters in fixed units.

## A single stored mode

Remove the escape term. Place one new memory site $M$ with zero detuning next to site zero, coupled by a real $\gamma>0$. The only measured signal is the state of $M$ at the deadline. The one-particle map is a finite unitary followed by a split into this scalar component and everything else. Remove the common phase $-i$ of the memory amplitude. The shortest path from zero to $M$ has one step, while a path visiting the last link and reaching $M$ needs $2n+1$ steps. Thus

$$
 f_b=\gamma T+O(T^3),\qquad
 f_1-f_0=\frac{(-1)^n\gamma K T^{2n+1}}{(2n+1)!}+O(T^{2n+3}).
$$

The scalar overlap is real positive at short times. Here $d^2\sim\gamma^2 K^2 T^{4n+2}/((2n+1)!)^2$, $p\sim\gamma^2T^2$ and $\eta=1$. The same purification and passive split give $`N_{\min}\sim-\log[1-(2P_*-1)^2]/d^2`$. The conditions in [Gap](Gap.md) continue to hold. The strict separation between waveform and count in [Curve](Curve.md) disappears for a single mode with no reference.

## A finite response rate before emission

Now couple site zero to a resonant filter mode $M$ with amplitude damping $B>0$ and coupling $\gamma=\sqrt{\kappa B/2}$. The memory is **only** the radiation emitted from $M$, whose amplitude is $\sqrt{2B}$ times its amplitude. Neither $M$ nor site zero can be read out. This is still an ideal escape model downstream of a filter. It does not impose a hard cutoff on all frequencies.

Write $x_b(t)$ for the return amplitude at zero. Eliminating the filter and dropping the common $-i$ gives

```math
 f_b(t)=\sqrt\kappa\int_0^t B e^{-B(t-u)}x_b(u)\,du .
```

The resolvent recursion in [Return](Return.md) now has $\gamma^2/(z+B)$ replacing $\kappa/2$. Its causal kernel has integral at most $\kappa/2$ on every time interval. The full dynamics including $M$ are contractive by the norm derivative. Each hidden diagonal response is $1+O(T^2)$ on $[0,T]$. For the two site-zero responses the filter term contributes at most $\kappa T/2$ to the change after integrating the equation once. The hidden neighbour contributes at most $g_1^2 T^2/2$ by Duhamel applied to the driven hidden subchain. Consequently all the $2n+1$ convolution factors differ from one by $O(\kappa T+G^2T^2)$ for fixed $n$ and $G=\max |g_j|$, uniformly even as $B$ varies. The simplex argument gives the signed leading return difference with this relative error at every $`0<t\le T`$. The positive filter kernel preserves that relative estimate.

Put $z=BT$ and define

```math
 L_k(x,z)=\int_0^x z e^{-z(x-y)}y^k\,dy,\qquad
 A_n(z)=(4n+1)\int_0^1 L_{2n}(x,z)^2\,dx .
```

For the same $C$ as the direct port this proves the uniform crossover law

$$
 d^2=C T^{4n+1} A_n(BT)[1+O(\kappa T+G^2T^2)] . \tag{7}
$$

Here $`0<A_n(z)\le1`$, since $L_k(x,z)\le x^k$. With an exponential random variable $E$ of unit rate, $`L_k(x,z)=\mathbb E[(x-E/z)_+^k]`$ for $k>0$. It increases to $x^k$ as $z\to\infty$. Dominated convergence and direct expansion at zero give

$$
 A_n(\infty)=1,\qquad
 A_n(z)\sim\frac{(4n+1)z^2}{(2n+1)^2(4n+3)}\quad(z\downarrow0).
$$

For fixed $B$ the new deadline power is therefore $4n+3$. For $BT\to\infty$ the power and constant of the direct port reappear. Uniformly, $p$ has leading form $\kappa T\int_0^1 L_0(x,z)^2dx$, and $L_{2n}\le L_0$ implies $d^2/p=O(T^{4n})$. Together with $\delta^2\le pd^2$ by Cauchy–Schwarz these facts suffice for the cap and reference construction even if $B$ varies. Changing $B$ with $T$ also changes the coupling and is a family of devices.

## A test that can fail

With independently calibrated links, filter and escape rate, compare the two emitted amplitude templates and integrate their squared difference. Fit no new link strength at each deadline. Plot $d^2/(CT^{4n+1})$ against $BT$ and compare with (7). For small fixed $T$ one can instead vary $B$ with the stated coupling relation. A consistent failure outside calibration and finite-time error would challenge this model of the chain and detector. A test of the template law alone cannot establish that a real collective measurement attains the excitation bound.

The three exponents describe three kinds of accessible evidence. Even a perfect fit would not show that bounds on observation alone choose one detector or one microscopic equation.
