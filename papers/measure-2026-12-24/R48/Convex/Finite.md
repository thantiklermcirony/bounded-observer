# A finite test for the convex clock

**R48 · All ensemble sizes and all nonzero observation intervals**  
[Convexity and response](README.md) · [State, axes and pair reduction](../Pairs.md)

The balanced clock follows the same classical trajectory as before. For the convex realization below, **one measured correlation reverses sign**. An entanglement test also succeeds for every $N\ge2$ without optimizing the measurement axes for that size. The proof accounts for the actual phases of the finite quantum state. Convexity alone allows phase wrapping, as the last section demonstrates.

## 1. Claim

Take the homogeneous quantization and balanced product preparation of the [pair calculation](../Pairs.md). Put $x=k/N$, $q=z(x-1/2)$ and
$$
 f(z,q)=2z+(z+q)^2,\qquad h^2=1+2z+z^2(x+1/2)^2 .
$$
Use $0\le z_f<1$, where zero is a limit, and define
$$
 D(v)=4(\sqrt3-\sqrt{1+2v}),\qquad D=D(z_f)\in(0,3).
$$
Use the same axes $X_\theta,Y_\theta,Z$, with $\theta=4\log[2/(1+z_f)]$, and the same two-factor means $T_{ab}$. Reverse the sign of the cross term in the earlier witness,
$$
 W_+=T_{xx}+\tfrac35(T_{yy}-T_{zz})+\tfrac45(T_{yz}+T_{zy}).
$$
Then for all the stated endpoints and sizes,
$$
 \boxed{\displaystyle T_{yz}=T_{zy}\ge\frac{D}{8N},\qquad
 W_+\ge1+\frac{2D}{25N}.}
$$
Every separable pair has $W_+\le1$. Indeed the matrix multiplying the two Bloch vectors has orthogonal rows of unit length, so the product bound follows by Cauchy–Schwarz and extends to mixtures. For the earlier one-parameter law the same $T_{yz}$ was strictly negative below $\lambda=1$ and zero at $\lambda=1$. This comparison assumes identical sign conventions, known phase calibration, and the specified initial state. A positive $T_{yz}$ alone is not an entanglement criterion.

## 2. No phase ambiguity for this particular law

Each action increment $\delta_k$ is the average of $\Phi$ over $[k/N,(k+1)/N]$, with

```math
 \Phi(x)=4\int_{z_f}^1\frac{x+1/2}{h}\,dz,\qquad
 \Phi'(x)=4\int_{z_f}^1\frac{1+2z}{h^3}\,dz .
```

At balance $\Phi(1/2)=\theta$ and $`\Phi'(1/2)=4\int_{z_f}^1(1+2z)/(1+z)^3\,dz`$, which equals $5/2$ in the limiting case. The phases used by the detector are **residuals** about $\theta$. From $h^2\ge1+2z$ we have $\Phi'\le D$, so $|\delta_k-\theta|\le D/2<3/2<\pi/2$. Thus the sine is increasing throughout the relevant range even though the unrotated phase can be much larger.

A useful lower bound on the derivative is
$$
 \left(0.43+0.045D\right)D\ \le\ \Phi'(x)\ \le\ D . \tag{1}
$$
To verify it, relative to the measure $`4\,dz/\sqrt{1+2z}=-dD(z)`$ the derivative integrand is at least

```math
 R(z)=\left(1+\tfrac94\,u\right)^{-3/2},\qquad u=\frac{z^2}{1+2z}\le\tfrac13 .
```

The tangent to this convex function of $u$ at $1/3$ gives
$$
 R(z)\ge(4/7)^{3/2}\left[1+\tfrac{27}{14}(1/3-u)\right].
$$
Now $1/3-u=(1-z)(1+3z)/[3(1+2z)]\ge(1-z)/3$ and $D(z)=8(1-z)/(\sqrt3+\sqrt{1+2z})\le3(1-z)$. Since $(4/7)^{3/2}>0.43$, we obtain $R(z)\ge0.43+0.09D(z)$. Integration proves (1).

## 3. Averaging over the finite ensemble

Let $J\sim\mathrm{Bin}(N-2,1/2)$, $a=\delta_J-\theta$ and $b=\delta_{J+1}-\theta$. The spectator reduction gives
$$
 T_{yy}=\mathbb E\sin^2((a+b)/2),\quad
 2T_{yz}=\mathbb E(\sin b-\sin a),\quad T_{zz}=0,\quad T_{xx}=1-T_{yy}.
$$
By (1), $b-a\ge(0.43+0.045D)D/N$. To bound the squared phases, choose either of the two cells with probability $1/2$, then a uniform point in that cell. The random coordinate is $(J+I+U)/N$ with an independent fair bit $I$ and uniform $U$ on $[0,1]$. Its mean is $1/2$ and its variance is $c_N/N$, where $c_N=1/4-1/(6N)$. The bound on $\Phi'$ and Jensen's inequality inside each cell give
$$
 T_{yy}\le\mathbb E[(a^2+b^2)/2]\le D^2 c_N/N.
$$
Using the worst cosine at every population would lose much of the signal. Instead integrate the slope of the sine,

```math
 \sin b-\sin a=(b-a)\int_0^1\cos((1-v)a+vb)\,dv .
```

The integral is positive. Bound the difference below using (1), then use $\cos r\ge1-r^2/2$ and convexity of the square in the integral. This yields
$$
 2T_{yz}\ge(0.43+0.045D)\frac D N
 \left(1-\frac{D^2c_N}{2N}\right).
$$
The parenthesis is at least $5/8$ since $D<3$ and $c_N/N\le1/12$ for $N\ge2$. This proves the first claim.

Substituting into $W_+=1-(2/5)T_{yy}+(8/5)T_{yz}$ gives
$$
 \frac{N(W_+-1)}D\ge
 \tfrac45(0.43+0.045D)\left(1-\frac{D^2 c_N}{2N}\right)
 -\tfrac25 D c_N .
$$
This polynomial is concave on $0\le D\le3$. At zero its value is $0.344$. At three it is
$$
 0.152-\frac{0.3085}{N}+\frac{0.339}{N^2}>0.08
$$
by completing the square in $1/N$. The second claim follows. The terminating decimals in the proof are rational constants.

## 4. A collective comparison

Define the orthogonal axes $P=(Y_\theta-2Z)/\sqrt5$ and $Q=(2Y_\theta+Z)/\sqrt5$, and let $S_A$ sum the signed outcomes along axis $A$. The witness matrix is the identity on $X_\theta,Q$ and minus the identity on $P$. The three-setting statistic
$$
 \mathcal R=\frac{\langle S_{X_\theta}^2\rangle+\langle S_Q^2\rangle
                         -\langle S_P^2\rangle-N^2}{N}
$$
is $(N-1)$ times the excess of the **average ordered-pair** witness over one. This follows by separating out the $N$ diagonal terms in each square. Thus $\mathcal R\le0$ for all states whose pairs are separable, even without permutation symmetry. For the specified model,
$$
 \mathcal R=(N-1)(W_+-1)\ge D/25,\qquad
 \frac{\langle S_P^2\rangle}{N}=1-\frac{N-1}{2}(W_+-1)\le1-D/50 .
$$
The second identity uses the model's $T_{xx}+T_{yy}+T_{zz}=1$. The first test can be used without assuming that identity. At $z_f=0$ the guaranteed collective witness margin exceeds $0.117$. The fixed-axis moment $\langle S_P^2\rangle/N$ tends to $5/16$ as $N$ grows, by the smooth-phase limit of the pair calculation with $s=\Phi'(1/2)/2=5/4$. At finite $z_f$ substitute the corresponding $s$ to get $1+(s^2-4s)/5$.

**A single-axis discrimination experiment.** For the original one-parameter family the very same $P$ gives $1+(N-1)(T_{yy}-4T_{yz})/5\ge1$ since $T_{yz}\le0$. The two predictions therefore differ by at least $D/50$ in the second moment of one fixed observable. At $z_f=0$ the gap is at least $0.0585$. Distinguishing the two stipulated models needs less information than testing the entire separable class.

Here is a conservative repetition bound under either prediction. In both families $|\Phi'|\le D$ since $h^2\ge1+2z$ and the earlier family's numerator in $|\Phi'|$ is $4(1-\lambda)z^2\le4(1+2z)$. Apply the [amplitude-multiplier method](../Collective/README.md) with the sign of the $Z$ term changed. Put $m=2k-N$, $a_k=\delta_k-\theta$. Multiplying the string amplitude by $f(k)$ turns the action of $S_P$ into the rule
$$
 (\mathcal A f)(k)=
 \frac{-2m f(k)+i(N-k)e^{-ia_k}f(k+1)-ik e^{ia_{k-1}}f(k-1)}{\sqrt5}.
$$
Drop absent terms at the endpoints. The adjacent cells touching $k/N$ have mean distance at most $(|m|+1)/(2N)$ from $1/2$. The relevant residuals are thus bounded by $D(|m|+1)/(2N)$ and consecutive residuals differ by at most $D/N$. Writing $G=\mathcal A 1$, comparison with zero residuals gives $|G|\le2.5|m|+1.5$. Subtracting adjacent rows gives $|G(k+1)-G(k)|\le(6+D)/\sqrt5<7$. In $\mathcal A G-G^2$ only these differences remain. Hence
$$
 |\mathcal A^2 1|\le(2.5|m|+1.5)^2+7N\le10(m^2+N).
$$
The string probabilities are uniform. Squaring this inequality and using $\mathbb E m^2=N$, $\mathbb E m^4=3N^2-2N$ gives $\mathbb E[(S_P^2/N)^2]\le600$. On $M$ independent preparations, comparing the average to $1-D/100$ gives error probability at most $\min(1,600\cdot10^4/(M D^2))$ by Chebyshev. This loose bound is independent of $N$ at fixed endpoint. It applies only to discrimination of the two specified families.

The sums require matched preparations, a common phase reference and access to the entire ensemble or equivalent collective observables. A fixed number of accessible factors loses the uniform margin. The tensor interpretation is needed to describe entanglement between factors.

## 5. Where the generalization fails

For a broader convex law keep the balanced trajectory and replace the density by
$$
 f_\eta(z,q)=2z+z^2+2zq+\eta q^2,\qquad \eta\ge1 .
$$
The Hessian in $(z,q)$ is positive semidefinite. Along each composition ray this is $2z+c z^2$ with $c=(x+1/2)^2+(\eta-1)(x-1/2)^2>0$, so the adiabatic sound speed squared $cz/(1+cz)$ remains below one. Larger $\eta$ increases the composition curvature without changing the balanced clock.

Take $N=2$ at any fixed $`0<z_f<1`$. Its two-factor product condition is $\Delta^2 F=F(2)-2F(1)+F(0)\in2\pi\mathbb Z$ because all four string amplitudes have the same magnitude. Here

```math
 \Delta^2 F=8\int_{z_f}^1
 \frac{h_\eta(z,1)+h_\eta(z,0)-2(1+z)}{z^2}\,dz,\qquad h_\eta=\sqrt{1+f_\eta}.
```

At $\eta=1$ this difference is positive and below $D/2$ by (1). It grows continuously and strictly to infinity with $\eta$. In particular some jointly convex, subluminal member gives exactly $2\pi$ and a product output at that endpoint. Convexity constrains the unwrapped response. The finite observable theorem above also needs control of the phase range.
