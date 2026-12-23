# When does an internal clock leave correlations?

**R48 · Finite quantum theorem under explicit reduction and measurement assumptions**  
[Local matter law](Current.md) · [Collective inversion](Collective/README.md) · [Causal boundary](Access.md) · [Numerics](pair.py) · [Output](pair-results.txt) · [Lean](Pair.lean)

## 1. One reduction, two types of time evolution

Start with the homogeneous sector of the [current action](Current.md), with only that material and the cosmological term. Write $H_0$ for the vacuum expansion rate, $\alpha=\log(a/a_i)$, $z=e^{-3\alpha}=V_i/V$, $h=H/H_0$. Select the expanding flat FLRW branch. Lapse variation gives $6K(H^2-H_0^2)=\rho$. The gravitational kinetic term $-6KV\dot\alpha^2/\mathcal N$ in arbitrary lapse $\mathcal N$ gives $p_\alpha=-12KVH$. Use the positive root $-p_\alpha$ to generate evolution in $\alpha$ before quantizing. This adopts the time choice used in R47. It is one quantization prescription.

The conserved amount $N=nV=KH_0 V_i$ is now chosen to be an integer at least two. With $\xi=(\sqrt{1-x},e^{-i\varphi}\sqrt{x})$ the integrated matter kinetic term is $Nx\dot\varphi$ up to the potential boundary term. Represent this compact spin degree of freedom in $\mathrm{Sym}^N(\mathbb C^2)$ with $Nx$ replaced by the number operator $\hat k=\sum_i P_i$, $P_i=|1\rangle_i\langle1|$. For example the coherent product $\xi^{\otimes N}$ has this Berry term and $\langle\hat k\rangle=Nx$. Take nonlinear functions **by spectral substitution**. This is an additional ordering choice. The expectation of $(\hat k/N-1/2)^2$ in that product exceeds $(x-1/2)^2$ by $x(1-x)/N$. Different choices for a microscopic interaction can change finite predictions.

On a weight-$`k`$ component put $x=k/N$, $d=x-1/2$. Then
$$
 h(z,x)^2=(1+z)^2+2z^2d+\lambda\frac{z^4d^2}{(1+z)^2},\qquad
 i\partial_\alpha\psi=R\psi,\qquad R_k=12Nh(z,k/N)/z .
$$
The $N$ logical factors give a useful representation. A single symmetric mode alone does not confer separate access to each factor. Pair entanglement below uses the tensor product interpretation. Collective moments are operators already on the symmetric sector.

Prepare the product $|+\rangle^{\otimes N}$ with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. In the string basis the final amplitudes are $2^{-N/2}e^{-iF(k)}$ with

```math
 F(k)=4N\int_{z_f}^1\frac{h(z,k/N)-h(z,0)}{z^2}\,dz .
```

The common phase has been removed. Every relative phase converges even at $z_f=0$, understood as a limit. No spacetime point at zero density is required for the finite-radius result.

## 2. The second derivative is the dividing line

Let $\delta_k=F(k+1)-F(k)$, $`0\le k<N`$. Each step is the average of

```math
 \Phi(x)=4\int_{z_f}^1\frac{h_x(z,x)}{z^2}\,dz
```

over one cell $[k/N,(k+1)/N]$. In particular $\theta=\Phi(1/2)=4\log[2/(1+z_f)]$ agrees with the material clock. Set $L=(1-\lambda)(1-z_f^3)$. Direct differentiation gives
$$
 h_{xx}=-(1-\lambda)\frac{z^4}{h^3},\qquad
 \frac{L}{9}\le-\Phi'(x)\le\frac{L}{2}.
$$
To see the bounds, $1+2z\le h^2\le81/16$ on this box. Hence $4z^2/h^3\ge z^2/3$. Also $h^3\ge1+3z\ge4z$ by convexity, so the integrand without $1-\lambda$ is at most $z$. Integrate and use $1-z_f^2\le1-z_f^3$. Thus
$$
 L/(9N)\le\delta_k-\delta_{k+1}\le L/(2N),\qquad
 |\delta_k-\theta|\le L/4 .
$$

At $\lambda=1$ the root is exactly $1+z+d z^2/(1+z)>0$. Every spin rotates by exactly $\theta$, independently. At $\lambda<1$ every nontrivial interval leaves a negative second difference of action. This is a general feature of a nonlinear spectrum. Spin twisting and the use of collective correlations to detect entanglement are established ideas, see [Kitagawa and Ueda](https://doi.org/10.1103/PhysRevA.47.5138), [Sørensen and Mølmer](https://arxiv.org/abs/quant-ph/0011035) and [de Vicente](https://arxiv.org/abs/0705.2583). The calculation here concerns the particular constrained Hamiltonian and a matched family of matter laws.

**Converse across system sizes and intervals.** For any smooth homogeneous $h$ of this form of evolution, assume that the output of the balanced product factors for every endpoint and every $N\ge2$. Each two-bit minor with fixed spectator string must vanish. Thus $\Delta^2 F(k)$ belongs to $2\pi\mathbb Z$. Continuity and zero duration force zero throughout. Differentiate in the endpoint. Adjacent differences of $h(z,k/N)$ are constant in $k$ on every grid. Since each grid contains 0 and 1, continuity in $x$ gives $h(z,x)=h(z,0)+x[h(z,1)-h(z,0)]$. Conversely this affine law gives a product at every endpoint. Equivalently the **total squared rate must be the square of an affine function** with the positive sign on the interval. At a single chosen endpoint, phase wrapping or a cancellation in time can hide a nonlinear law.

## 3. Two-factor theorem

Take $Z=\mathrm{diag}(-1,1)$, $Y_{01}=i$, $Y_{10}=-i$ with zero diagonal, and $X$ the swap. Rotate the readout axes to $X_\theta=X\cos\theta+Y\sin\theta$ and $Y_\theta=Y\cos\theta-X\sin\theta$. Write $T_{ab}$ for a two-site Pauli mean in this frame. Define
$$
 W=T_{xx}+\tfrac35(T_{yy}-T_{zz})-\tfrac45(T_{yz}+T_{zy}).
$$
**Any separable pair has $W\le1$.** On a product it is the dot product of one Bloch vector with an orthogonal transformation of the other. Both vectors have length at most one. Average over mixtures. This includes arbitrary shared randomness controlling independent rotations of initially uncorrelated spins.

For the model state let $J\sim\mathrm{Bin}(N-2,1/2)$, $a=\delta_J-\theta,\ b=\delta_{J+1}-\theta$. Conditional on the spectator string the four amplitudes in the rotating frame are $(1,e^{-ia},e^{-ia},e^{-i(a+b)})/2$ up to common phase. Direct multiplication gives
$$
 T_{zz}=0,\quad T_{xx}=1-T_{yy},\quad
 T_{yy}=E\sin^2((a+b)/2),\qquad T_{yz}=T_{zy}=\tfrac12 E(\sin b-\sin a).
$$
For $L>0$ put $r=L/N$. Throughout this angle range $\cos t\ge17/18$. The phase step bound yields $T_{yz}\le-17r/324$. To bound $T_{yy}$, take an independent fair bit $D$ and independent uniform $U$ on $[0,1]$. The mean and variance of $(J+D+U)/N$ are $1/2$ and $1/(4N)-1/(6N^2)$. Jensen's inequality for the cell average and the derivative bound imply
$$
 T_{yy}\le E[(a^2+b^2)/2]\le
 \tfrac{L^2}{4}\left(\frac{1}{4N}-\frac{1}{6N^2}\right)\le r/16.
$$
Consequently
$$
 \boxed{W=1-\tfrac25 T_{yy}-\tfrac85 T_{yz}\ \ge\ 1+\frac{(1-\lambda)(1-z_f^3)}{18N}.}
$$
This holds for **every** $N\ge2$ and every $0\le z_f<1$. Equality with one occurs exactly at $\lambda=1$ within this family. No detector noise is included. If the same two-site preparation passes through independent depolarization of each Bloch vector by a factor $v$, then $W$ becomes $v^2 W$. The small pair margin can disappear.

[Pair.lean](Pair.lean) checks the scalar slope bounds, separation given the moment inputs, the product-state and mixture bounds, and selected algebra of the action and controls. The continuum variation, the Hilbert space reduction, the trigonometric correlator identification and the probability arguments are written derivations. The [simulation](pair.py) compares the analytic reduction with full state vectors for 165 choices, then scales the binomial calculation to 16,384 spins.

## 4. A population looks classical while collective fluctuations persist

For $J'\sim\mathrm{Bin}(N-1,1/2)$ the normalized unrotated single-spin coherence $2\rho_{01}$ is $E\exp(i\delta_{J'})$. Its distance from $\exp(i\theta)$ is at most $L/(4\sqrt N)$ by the same variance bound. On the other hand let

```math
 s=\tfrac12\Phi'(1/2)=-2(1-\lambda)\int_{z_f}^1\frac{z^2}{(1+z)^3}\,dz .
```

Then $N T_{yz}\to s$ and $N T_{yy}\to s^2$. For the former, the averaged difference of consecutive phases times $N$ converges to $\Phi'(1/2)$ in probability, with a uniform bound. The cosine from the sine difference tends to one. For the latter, $(a+b)/2$ is the average of $\Phi-\theta$ over an interval of width $2/N$ centered at $(J+1)/N$. Subtracting the linearization about $1/2$ leaves an error bounded by a constant times $((J+1)/N-1/2)^2+N^{-2}$ by bounded second derivative. The centered binomial fourth moment is $[3(N-2)^2-2(N-2)]/16$. Thus the error is $O(1/N)$ in RMS, and replacing $\sin^2 t$ by $t^2$ costs $O(N^{-2})$ in expectation. The limit follows.

For $m$ accessible factors, the matrix of symmetrized **raw** second moments of the sums of $Y_\theta,Z$ divided by $\sqrt m$ is exactly

```math
 I+(m-1)\begin{pmatrix}T_{yy}&T_{yz}\\T_{yz}&0\end{pmatrix}.
```

For $m/N\to f$ it tends to $`I+f\left(\begin{smallmatrix}s^2&s\\s&0\end{smallmatrix}\right)`$. At $\lambda=z_f=0$ the full ensemble has limiting smaller eigenvalue about 0.87268 in units of the independent-spin level. A fixed number of sites loses this contrast. See [access and sample requirements](Access.md) and the [fixed-axis collective theorem](Collective/README.md).

A nonlinear interaction added directly to an ordinary spin ensemble can reproduce these phases. This experiment tests a spectrum under controlled inputs. It has no unique interpretation as evidence for quantized gravity.
