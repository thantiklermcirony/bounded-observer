# The second probe and the original bounded addition law

**R76 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [One meter](../Meter/README.md) · [Paired measurement](../Pair/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Bridge.lean) · [Compiler](Lean-log.txt)

A single probe flips once in five completed runs in the nominal design. Add an identical second probe. We predict that the two equal-axis correlations measured along x and z become exactly equal. The prediction uses neither a precise clock rate nor a known phase strength. More generally, a change of **minus the logarithm of two** in the original framework's additive coordinate connects these two experiments.

## 1. A directly testable identity

Use the axis conventions and input states of the [paired test](../Pair/README.md). On one-probe completions record $z=1-2f$, where $f$ is the fraction of flips. With two probes record readiness $R$ and mean products $E_x,E_z$, **counting missing pairs as zero** in these means. Randomize the two matched measurement settings. Provided the denominator is positive, form the bounded contrast
$$
w=\frac{E_z-E_x}{2R-E_x-E_z}.
$$
Since $|E_x|,|E_z|\le R$, its range is $[-1,1]$. The proposed relation is
$$
\boxed{w=\frac{z-3/5}{1-3z/5},\qquad (R-E_z)(1+z)=4(R-E_x)(1-z).} \tag{1}
$$
Use the second equation to avoid dividing by a noisy number. A vanishing denominator makes the comparison uninformative even when the equation holds. The stronger paired check is $E_x+E_z=P_0$ with $P_0$ the independently measured unprobed readiness. A sum above $R$ witnesses entanglement under trusted measurements using just **two real axes**. Indeed $x_1x_2+z_1z_2\le1$ on each product state. The three-axis test in the paired paper also checks the y prediction.

## 2. Where the factor four enters

Let $t=k\lambda$ and take the [one-meter solution](../Meter/README.md). Its two conditional amplitudes have ratio $t$, so $f/(1-f)=t^2$. For two probes put $\theta=\arctan(2t)$. In the computational basis the unnormalized completed state is

```math
\frac12\left[(|00\rangle+|11\rangle)u+
\{\cos\theta(|00\rangle-|11\rangle)+\sin\theta(|01\rangle+|10\rangle)\}v\right].
```

Here $u,v$ include all other degrees of freedom and have squared lengths $P_0,P_r$. These vectors need not agree or be orthogonal. Both equal-axis products are diagonal on the three displayed Bell components. Therefore
$$
2E_x=P_0-P_r\cos(2\theta),\quad
2E_z=P_0+P_r\cos(2\theta),\quad
2R=P_0+P_r.
$$
The difference divided by $P_r=2R-E_x-E_z$ recovers $w=\cos(2\theta)$. With $P_r>0$,
$$
\frac{R-E_z}{R-E_x}=\tan^2\theta=4t^2=4\frac{f}{1-f}.
$$
In particular the factor four comes from adding two equal amplitudes before squaring. The timing probabilities cancel, even under a common distribution of query times for the paired settings. The single-probe time distribution can be different. The magnitude of $t$ must remain fixed across the two experiments. A shared random sign is harmless. Independent signs can destroy the effect.

| One-probe flip rate $f$ | One-probe $z$ | Predicted paired contrast $w$ |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1/17 | 15/17 | 3/5 |
| 1/5 | 3/5 | 0 |
| 1/2 | 0 | −3/5 |
| 4/5 | −3/5 | −15/17 |

## 3. An import from the original programme

The original [Einstein composition file](BoundedObserver/Einstein.lean) defines $a\oplus b=(a+b)/(1+ab)$ and the additive coordinate $\mathrm{rap}(a)=\frac12\log[(1+a)/(1-a)]$ on the open interval. Algebra gives
$$
w=z\oplus(-3/5),\qquad \mathrm{rap}(w)=\mathrm{rap}(z)-\log 2 .
$$
At zero input strength the algebraic identity extends to $z=w=1$ but the rapidities are not finite. For a positive strength multiplier $a$ the same calculation, if the amplitude ratio scales by $a$, gives a shift $-\log a$ and the bounded step $(1-a^2)/(1+a^2)$. The numerator and denominator in (1) are experimentally different operations. Neither is defined using the output of the other.

The [Lean theorem doubleProbe](Bridge.lean) uses the R76 phase and correlation hypotheses, the spin identity inherited through Pair and Meter, and the actual **rap_eadd** theorem from the earlier project. The [three source files](BoundedObserver/Law.lean), including [Tactics](BoundedObserver/Tactics.lean), were copied unchanged from the project's local checkout at commit be1fad6e40dbe25b524e06bca1401be8d64fb842 with the [license](BoundedObserver/LICENSE). These are precisely the definitions used in the proof. The Pauli reduction and the dynamical explanation of the amplitudes are written arguments.

## 4. How much physics does it select?

A bounded coordinate alone cannot force the factor four. For a negative phase $-\phi(t)$ take a continuous branch near zero with $\phi(0)=0$. A conjugate pair of equal-magnitude amplitudes and a transparent canceling sector give the same derivation with $\tan^2\phi(t)$ replacing $t^2$. The observed law then requires $|\tan\phi(2t)|=2|\tan\phi(t)|$. If this holds at all smaller dyadic strengths and $\phi$ is differentiable at zero, iteration yields

```math
|\tan\phi(t)|=2^n|\tan\phi(t/2^n)|\ \longrightarrow\ |\phi'(0)|\,|t|.
```

Continuity fixes the sign on a connected positive interval with no poles and a nonzero slope, up to the initial convention. One measured doubling cannot establish the whole function. Without zero-strength regularity, a positive periodic multiplier of $\log_2|t|$ with period one gives alternatives.

This selects a **phase family** under stated regularity. The bare block $I-itY$ and the reciprocal block $(I+itY)^{-1}$ have the same phase, with opposite changes in magnitude. They both pass (1). The [relay](../Relay/README.md) realizes the same phase using a linear microscopic interaction. Exponential rotation and two successive half-strength reciprocal factors give different predictions. [Direct calculations](results.txt) test all four, including 2,001 exact algebraic cases and 320 numerical evolutions. Passing (1) would support this phase relation. It could not by itself establish a gravitational response, a physical curvature of space, or the full programme.
