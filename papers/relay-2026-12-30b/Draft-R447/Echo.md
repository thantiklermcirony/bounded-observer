# Can a finite amount of control still reveal memory?

**Daniel John Murray · Bounded Observer R447 · Written result for review**

[Main result](Main.md) · [Two reference processes](../Draft-R446/Echo.md) · [Calculation](pulse.py) · [Output](pulse.txt)

Yes. One well-timed flip distinguishes the two reference processes. Even without a pulse selector, applying the **same small rotation** at every visit separates them with a control budget independent of the number of visits. These are tests of two specified models. The cost of simulating a whole family of possible experiments is a separate question.

## 1 · What the examiner sees

Use the no-warning setting of R446. The duration is one, divided into $N$ equal intervals. Write $\rho=e^{-2\lambda/N}$ with $\lambda>0$. At each visit the fresh process applies $Z$ independently with probability $(1-\rho)/2$. The static process draws one frequency $w$ per launch from the Cauchy density of scale $2\lambda$ and applies $\mathrm{diag}(1,e^{iw/N})$ each time. Its characteristic function is $e^{-2\lambda|t|}$. Every undisturbed channel agrees at every tick.

Prepare the port in $|+\rangle$ and read $|-\rangle$ at the end. Apply rotations $R_x(\theta)=\exp(-i\theta X/2)$ before visits. Every such rotation preserves the two $X$ outcomes. Each fresh $Z$ swaps them. Thus the fresh probability of minus for **every** schedule is
$$
 F(1),\qquad F(t)=\frac{1-e^{-2\lambda t}}2,\quad t\ge0 .
$$
The [action](Action.md) charged for a rotation is $`\|R_x(\theta)-I\|=2|\sin(\theta/4)|\le|\theta|/2`$.

## 2 · One scheduled flip

After $j$ free intervals use one rotation of angle $\pi+\eta$ before interval $j+1$. All other controls are identity. Let $b=j/N$. Without the rotation the static phase would accumulate for time one. The $X$ part of the rotation reverses the sign of the phase accumulated in the second part, leaving signed duration $2b-1$. Explicitly, with $\theta=\pi+\eta$, the minus probability at frequency $w$ is
$$
 \cos^2(\theta/2)\sin^2(w/2)
 +\sin^2(\theta/2)\sin^2(w(2b-1)/2).
$$
This follows by expanding $R_x(\theta)$ into $I$ and $-iX$. After removing the common free phase the two minus amplitudes are in quadrature. Averaging gives the **exact gap**, fresh minus static,

```math
 \cos^2(\eta/2)\,[F(1)-F(|2b-1|)] .
```

At an even horizon the ideal midpoint pulse $-iX$ has action $\sqrt2$ and leaves only a global phase in the static model. At $\lambda=1$ the two probabilities are **43.2332% and zero**. At an odd horizon use $j=\lfloor N/2\rfloor$, leaving duration $1/N$.

This schedule assumes access to the tick number. In the [closed laboratory](../Draft-R443/Inside.md) a cyclic selector with $N$ positions suffices to trigger one rotation and costs a factor $N$ in dimension. Charging the entire clock advance as a control changes the action budget. For this selector each tick takes a definite clock position to an orthogonal one and costs at least $\sqrt2$ in the full operator norm.

## 3 · A single repeated gate with no time selector

Instead use $R_x(\Omega/N)$ at every visit, with $0<\Omega\le2\pi$ and $N\ge2$. This requires only the port. The total action is $2N\sin(\Omega/(4N))\le\Omega/2$. The horizon sets the installed angle. The visits and terminal reading are still supplied by the model.

For every such $N$ the static minus probability satisfies
$$
 P_{\rm static}\le
 \frac{\tanh(\lambda/N)}
      {\tanh(\lambda/N)+\sin(\Omega/(2N))}.
$$

**Proof.** Put $x=\Omega/(2N)$, $s=\sin x$, $z=w/(2N)$. Up to overall phase each step is

```math
 e^{-izZ}e^{-ixX}=\cos z\cos x\, I
 -i(\cos z\sin x\,X+\sin z\sin x\,Y+\sin z\cos x\,Z).
```

Write $\cos\phi=\cos z\cos x$. Taking the $`N`$th power preserves the rotation axis. Only the $Y,Z$ parts connect plus to minus, so the conditional probability is
$$
 \sin^2(N\phi)\frac{\sin^2 z}{s^2+(1-s^2)\sin^2 z}.
$$
Bound the first factor by one. With $u=(1-s)/(1+s)$, summing a geometric series gives
$$
 \frac{1}{s^2+(1-s^2)\sin^2 z}
 =\frac{1}{s}\left(1+2\sum_{l\ge1}u^l\cos(2lz)\right).
$$
The mean of $\cos(2lz)$ is $\rho^l$. For $s<1$ the mean of the probability's second factor is therefore
$$
 \frac{1-s(1+u\rho)/(1-u\rho)}{1-s^2}
 =\frac{1-\rho}{1-\rho+s(1+\rho)} .
$$
For $s=1$ it is $(1-\rho)/2$ directly. Both give the stated bound.

At $\lambda=1$ and $\Omega=\pi$, concavity of sine on $[0,\pi/4]$ gives $s\ge\sqrt2/N$, while $\tanh(1/N)\le1/N$. Thus **every $N\ge2$** gives a gap of at least $F(1)-1/(1+\sqrt2)>0.0181$. For $\Omega=2\pi$ the bound improves to $F(1)-1/3>0.0989$ at action at most $\pi$. The bounds are conservative. At $N=256$ and $\Omega=\pi$ the [direct calculation](pulse.txt) gives a gap of about 0.224.

## 4 · Giving the pulse a finite width

Return to a scheduled pulse. Put all its $X$ rotations inside an interval of width $\Delta$ centred at $1/2+\delta$, with $\Delta+2|\delta|\le1$. In the discrete model take interval boundaries on the tick grid. The total angle is $\pi+\eta$. The same bounds apply to a continuous extension with static drift $wZ/2$ or independent Poisson $Z$ flips at rate $\lambda$ during the pulse. Poisson parity on each free interval gives the discrete flip law. Continuous simultaneous operation is an extra modelling choice.

Compare with the same static frequency and the same control while omitting the drift only inside the pulse. The calculation in Section 2 gives the comparator probability
$$
 P_0=\sin^2(\eta/2)F(1-\Delta)+\cos^2(\eta/2)F(2|\delta|).
$$
The norm difference of the evolutions is at most $|w|\Delta/2$, by telescoping the free rotations or integrating the drift in the interaction picture. Use the centred phase convention $e^{-iwZt/2}$. The difference in **magnitudes** of minus amplitudes is also at most one. The Cauchy law has heavy tails, so integrate this capped estimate. With $v=\lambda\Delta>0$ and $y=|w|/(2\lambda)$,

```math
 L(v)=\mathbb E\min(1,w^2\Delta^2/4)
 =\frac{2}{\pi}\int_0^\infty\frac{\min(1,v^2 y^2)}{1+y^2}\,dy
 =\frac{2}{\pi}\big[v-v^2\arctan(1/v)+\arctan v\big].
```

Split the integral at $1/v$ and set $L(0)=0$. The triangle inequality for root mean squares gives

```math
 P_{\rm static}\le\min\{1,(\sqrt{P_0}+\sqrt{L(v)})^2\}.
```

Fresh minus remains $F(1)$ even for flips inside a continuous $X$ pulse.

For example, start the pulse at $t_0$ and use
$$
 H_c(t)=\frac{\pi+\eta}{2\Delta}
 \left[1-\cos\left(2\pi\frac{t-t_0}{\Delta}\right)\right]X
$$
inside the interval and zero outside. This continuously differentiable control has peak norm $|\pi+\eta|/\Delta$, independent of $N$ at fixed width. For $\lambda=1$, $\Delta=1/32$, $|\eta|\le0.02$ radians and $|\delta|\le1/256$, the static probability is at most 0.081410. A further calibrated absolute event error of 0.005 per model still leaves a gap above **0.3409**. A sufficient control-only error budget is a sum of operator norm differences at most 0.005, or the same integrated Hamiltonian norm difference in continuous time. Telescoping bounds the final state-vector error on each coupled noise realization, hence its event error. Preparation and readout errors would also have to fit the budget.

The [script](pulse.py) checks the discrete predictions by expanding the two port amplitudes as polynomials in $e^{iw/N}$. Products of powers $j,l$ average with weight $\rho^{|j-l|}$. The finite-width example integrates the envelope over each tick and applies that rotation before the noise. The calculation uses floating point and the assumed models. No physical measurement or calibration is claimed.

    python -B pulse.py
