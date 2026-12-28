# How much can a finite reader certify?

**R333 · Consequence of the [rotation identity](Calibration.md) · Written derivation**

Suppose the probe distribution in three real dimensions uses at most $M$ axes, with arbitrary positive weights summing to one. Then the smallest possible right-angle root mean square error has order $M^{-3/4}$. This is a limit on the number of probe settings, independent of the dimension of any underlying quantum device.

## Lower bound

Let $L=\lceil2\sqrt M\rceil-1$. Square the polynomial $\sum_{l=0}^L(2l+1)P_l(t)$, divide by $(L+1)^2$ and average the resulting function at $t$ and $-t$ to obtain $K(t)$. This even polynomial is nonnegative, has spherical mean one by orthogonality and $K(1)\ge(L+1)^2/2$. In its expansion $\sum b_n(2n+1)P_n$ each $|b_n|\le1$ by $|P_n|\le1$. By the addition theorem, retaining the diagonal for the lower estimate and using the coefficient bound for the upper gives

```math
2\le\frac{(L+1)^2}{2M}\le\iint K(x\cdot y)d\mu(x)d\mu(y)
\le 1+\sum_{2\le n\le2L,\ n\ {\rm even}}\|\mu_n\|^2 .
```

Here the weights have sum of squares at least $1/M$. The recurrence of $c_j$ gives $c_j\le 1/\sqrt{j+1}$ by induction. Thus $A_n\ge8/((n-1)(n+1)(n+2))\ge 8/(3n^3)$. Since $1-P_n(0)\ge5/8$, the rotation identity gives

$$
D_{\pi/2}^2\ge \frac{5}{24\pi^2(2L)^3}>\frac{5}{1536\pi^2 M^{3/2}}.
$$

## Construction

Project the boundary of the cube $[-1,1]^3$ radially onto the sphere. Subdivide each face into $m^2$ equal squares. Draw independently once from uniform spherical area within each cell and give it weight equal to its spherical area fraction. Each weight is at most $1/(\pi m^2)$ because the area Jacobian is at most one. The estimate is unbiased. A great circle cuts the interior of at most $2m$ squares per face, since its plane meets a face along at most one line. Two such boundaries on six faces affect at most $24m$ cells. Only those cells contribute variance. Thus

$$
\mathbb E D_{\pi/2}^2\le 6/(\pi^2 m^3).
$$

Some fixed choice attains this bound or better. Use $m=\lfloor\sqrt{M/6}\rfloor$ for $M\ge6$ and the calibration inequality for the same choice at all separations. This proves the matching rate, with loose constants and unequal weights allowed.

## Measuring it without an angle scan

For each independent uniform orthogonal frame take two fresh independent probes from the same law, holding the frame fixed. Record disagreement flags $Z,Z'$ and keep $Y=(2Z-1)(2Z'-1)$. Conditional independence gives $\mathbb E Y=4D_{\pi/2}^2$. A single unpaired flag averaged over frames has expectation half for **every** reader. Reusing one probe twice instead gives $Y=1$ regardless of calibration.

On $N$ independent trials a simultaneous upper bound for every separation with confidence at least $1-\alpha$ is

```math
D_\theta^2\le\frac47\max\{0,\overline Y+\sqrt{2\log(1/\alpha)/N}\}.
```

This is the one-sided bounded-variable Hoeffding inequality for $Y\in[-1,1]$. Certifying small RMS error with this protocol can cost order error to the power minus four. The test assumes controllable frames, common probes within a flag, fresh probes between flags and a fixed reader law. A failure can therefore diagnose the apparatus. No such measurement is reported here. The [two-face test](Orders.md) uses the complementary design of deliberately retaining a single probe across faces.
