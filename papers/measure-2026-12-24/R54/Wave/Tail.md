# A tighter calibration from the same radius-40 sum

[Wave model](README.md) · [Saved intervals](results.txt) · [Rational check](tail.py) · [Output](tail.txt)

The existing sum over $|n|\le40$ gives
$$
\boxed{614.5675159<|D|<614.5675521}
$$
after bounding the omitted modes as follows. No larger lattice sum is needed.

For $k>400\pi>1256$ the [point calculation, §2](../Point/README.md) gives $k^4|I_1|\le2.9\times10^6+7.5\times10^9/k<8.9\times10^6$. Its temporal estimate applies at every real $k$ with this launch state, independently of the spatial period.

For the receiver put $s=z-2$, $Q=v+2$, $F=Q f/24$, and use primes for $s$ derivatives. Transferring the free equation $(Q^2g')'=-k^2 B g$ once, with $B=2v^{4/3}/Q^3$ and $F=F'=0$ at both ends, gives

```math
k^2 |I_2|=\left|\int_0^1(Q^2F')'g\,ds\right|
\le\frac1{24}\int_0^1
\big[(2Q Q'^2+Q^2 Q'')|f|+4Q^2 Q'|f'|+Q^3|f''|\big]ds .
```

Here $|g|\le1$, $`4<v<6.4`$, $Q'=3v/Q\le a=16/7$, $`0<Q''=18v/Q^3\le1/3`$. The three absolute pulse derivatives (orders 0, 1, 2) are symmetric about $1/2$, with integrals $1/8$, $4(6/7)^3/\sqrt7<1$, and $4+256/49$ by polynomial extrema. Each convex $Q^j$ lies below its secant. Against any of these weights its mean is therefore at most $H_j=(6.16^j+8.4^j)/2$ using $v(2)<4.16$. Thus
$$
k^2|I_2|\le\big[(2a^2H_1+H_2/3)/8+4aH_2+(4+256/49)H_3\big]/24<180 .
$$

The omitted fourth moment is below $15693968$ and $C_0>1.18$. Taking absolute values in the signed sum gives
$$
 |D-D_{40}|<
 \frac{4\cdot15693968\cdot180\cdot8900000}{1.18\cdot1256^7}
 <0.000017285 .
$$
Combining with $D_{40}=-614.567534\pm0.000000733$ proves the enclosure. For calibration denominator $d_0$, the angular error $\frac{\pi}{2}\left||D|/d_0-1\right|$ is below $4.61\times10^{-8}$ radians at $614.567534$, and below $1.34\times10^{-7}$ but strictly positive at $614.5675$.

Run `python -B tail.py` with NumPy. It rechecks the sender inequalities and uses the saved wave intervals as inputs. The [original certificate](check.py) establishes those intervals separately.
