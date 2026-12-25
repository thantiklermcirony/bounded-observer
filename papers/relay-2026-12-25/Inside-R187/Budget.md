# What changes the two signs?

[Guide](README.md) · [Three-register comparison](Three.md) · [Rational bounds](phase.py) · [Transcript](phase.txt)

## 1. Matter and control costs

For the R186 profile, $|b'|\le4$, $|b''|\le24$. This follows by writing $b=(1-y^2)^3$ with $y=2t-1$. In a window ending at $x_{\max}$ put $q=x_{\max}/w$ and bound the absolute dimensionless matter perturbation by $s_0 b$. Then $|xr_{\rm mat}'|\le4 q s_0$ and $|x^2r_{\rm mat}''|\le24q^2s_0$. For the three windows $(q,s_0)$ can be taken as $(2,10^{-5}),(3/2,1/36),(4,10^{-5})$. Each satisfies
$$
 s_0(4+16q+24q^2)<4,\quad
 s_0(8+4q+24q^2)<8,\quad s_0(1+4q)<1 .
$$
Hence the pressure is positive and the frozen-state longitudinal derivative in Three lies between zero and one. This does not check every coupled field mode.

Let the actual generator scale be $h\lambda$ with fixed $0.999\le h\le1.001$, keeping the matter amplitudes at nominal settings. Replace each control by the first-order term of its generator around the identity. Its operator phase error is at most
$$
 w h\lambda B_2 s_0^2/[8N(1-s_0/N)^{3/2}]
$$
since both control observables have norm one. The summed error for the two controls is below $`2\,10^{-6}`$ in vector norm. This bound propagates through the linear reduced evolution by unitarity. In the nonlinear mean rule a small initial error need not remain small. Here the control generators are **exactly** the linear terms in that rule because the preparation begins with zero mean $Y_A$ and the blank pointer has zero mean $Y_{\rm pointer}$, conserved within the respective windows.

The intended first rotation becomes $h\theta$. The intended copy sends a negative sign to the flipped pointer with probability $\sin^2(h\pi/2)$. Ignoring this last miscalibration costs at most $2(0.001\pi/2)^2$ in a sign mean. The preceding population change must be retained.

## 2. Why a repeatable error differs from drift

With $r=0$ the transverse visibility after preparation is $\sin(h\pi/2)$. The reduced phase of $T$ is exactly $h$ times the third difference for the linearized controls. Its distance from $-\pi$ is below 0.027 radians. Including the four visibility factors still gives $`\mathrm{Re}\,T<-0.999`$. With $r=\pm1/43$, write $a=\arcsin(1/43)$ and $d=(h-1)\pi/2$. The two actual mean populations in the $Z$ convention are $r_\pm=-\sin(d\mp h a)$. Both have magnitude below 0.025. Their difference is $2\cos d\sin(ha)$, within 0.11% of $2/43$. This uses $a<0.024$ and the Lipschitz bound for sine.

In the reduced case these two preparations give the same phase, so $`\mathrm{Re}\,L>0.999`$. In the mean rule their phase difference is $h[g(r_+)-g(r_-)]$. For $|m|\le0.025$,

```math
 g'(m)=\lambda\eta^2\,\int_0^1 b^2(1+\eta b m/3)^{-3/2}dt/3
```

lies between 0.9996 and 1.0004 times $\lambda\eta^2 B_2/3$. Thus the phase difference is between 3.12 and 3.15, giving $`\mathrm{Re}\,L<-0.999`$ after the two visibility factors.

**Failure case.** Let the middle generator alone have independent multipliers $1\pm\delta$ with equal probabilities, where $\delta=\pi/(2|d(0)|)$ and $d(0)$ here denotes the unwrapped reduced gap in Three. It is about 19,524 radians in magnitude. The averaged off-diagonal data coherence is multiplied by $\cos(\delta d(0))=0$. This erases the ideal $u+v=0$ contrast at a fluctuation between 80.45 and 80.46 parts per million. The fixed pointer read then has no access to that lost phase. An unknown but fixed common factor and fluctuations between trials have different consequences.

## 3. Second-order quantization through the operations

Start from $x^{-p}(x^p\psi')'+\omega^2\psi=0$ in an eigenchannel, with $\omega=Nh\lambda k$, $k=\sqrt{1+s b O/N}$ using the scalar eigenvalue of $O$. Rescale $U=x^{p/2}\psi$ so that $U''+(\omega^2+c/x^2)U=0$, $c=p(2-p)/4$. Assume $|c|\le1/4$ throughout. This is the second-order convention after multiplying the classical constraint to isolate $p_x^2$. Other orderings are possible.

The profile bound gives $k>0.98$, $|k'|<0.03$, $|k''|<0.09$, by differentiating twice. All channels have common frequency at joins and $k'=0$ there. A change of eigenbasis is the same unitary on both propagation directions. There is no mixing due to the basis change. Define $`\xi=\int\omega\,dx`$ and $U=\omega^{-1/2}v(\xi)$. Then
$$
 v_{\xi\xi}+(1+f)v=0,\quad
 f=(c/x^2-Q)/\omega^2,\qquad Q=k''/(2k)-3(k'/k)^2/4 .
$$
Since $|Q|<0.05$, a window of width $w_i$ has $D_i=\int|f|d\xi\le1.05w_i/(0.98Nh\lambda)$. The sum $D$ of these bounds is below $`1.7\,10^{-6}`$.

At a join, normalized amplitudes are $(v\pm i v_\xi)/2$. For a forward input the integral equation is $v=e^{-i\xi}-\int_0^\xi\sin(\xi-t)f(t)v(t)dt$. Hence $|v|\le1/(1-D_i)$. Combining with its derivative, each outgoing amplitude differs from free propagation by at most $D_i/[2(1-D_i)]$. Complex conjugation gives the other column. In operator norm the two-direction transfer differs by at most $D_i/(1-D_i)$. Orthogonal direct sums use the largest such bound. Composing the three windows gives total error at most $\prod_i(1-D_i)^{-1}-1\le D/(1-D)=\epsilon$ from the ideal block diagonal propagation.

Write the four transfer blocks as $A,B,C,D_0$. Conserved current means the matrix preserves $\mathrm{diag}(I,-I)$, by polarizing the constant Wronskian. Compare with ideal forward propagation $V$.

* **Transmission.** Require zero backward wave at the exit. Then the transmitted map is $A-BD_0^{-1}C$. The inverse has norm at most one since $D_0^\dagger D_0=I+B^\dagger B$. The transmitted map differs from $V$ by at most $\epsilon+\epsilon^2$. Reflection probability is at most $\epsilon^2$. Include reflection in a fixed outcome instead of conditioning on success. For any selected sign event, its probability differs by at most $2(\epsilon+\epsilon^2)+\epsilon^2<4\epsilon$.
* **Positive-current Cauchy data.** Launch zero backward amplitude and use the unitary polar part of the exit evaluation $A+C$. This matrix is within $2\epsilon$ of $V$, so each singular value is within $2\epsilon$ of one. Its polar unitary is within $4\epsilon$ of $V$, bounding event probability error by the same amount.

Both give $`4\epsilon<7\,10^{-6}`$. Combining this conservative probability allowance, the control vector error and the pointer calibration, the complex error is below $`2\sqrt2(4\epsilon+2\,10^{-6}+(0.001\pi/2)^2)<0.00004`$. The result concerns these boundary and measurement assumptions. It does not give a unique quantization or handle random variation outside the stipulated margins.
