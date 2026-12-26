# The same local tides, opposite energy verdicts

**Daniel John Murray · The Bounded Observer · R231 · Exact arithmetic example**

[Try the comparison](index.html) · [Proof of existence](Streams.md) · [Main theorem](Law.md) · [With recorder](device.txt) · [Dust alone](physical.txt)

## 1 · A concrete candidate that fails

Use a local inertial frame and the dimensionless units of the [recorder](Law.md). The proposed action is $F(R)=R+R^2/100$. This is a demonstration coefficient. Its physical dimensions would depend on the unit of curvature. The source convention is $G=T$ for the Einstein action.

Prepare fourteen positive dust streams and one expanding material recorder with fourteen real waves. The local Einstein solutions below have exactly the same full curvature tensor, first derivatives of curvature, central recorder stress and central stream energies. They differ in a fourth metric derivative and in density derivatives of the unobserved dust. We let a trial theory reassign that hidden matter. We require its energy to stay nonnegative.

| Fourth derivative parameter $L$ | Actual total energy | Total required by trial | Trial energy left for other matter |
| ---: | ---: | ---: | ---: |
| −100 | 1.116699 | −0.906211 | −1.147910 |
| 0 | 1.116699 | 1.093789 | 0.852090 |
| 100 | 1.116699 | 3.093789 | 2.852090 |

The first row rules out a fit even if the extra matter is unknown. A positive number in either other row passes only this one projection of a necessary condition. It does not establish a fit.

## 2 · How the geometry is made

Let $\eta=\mathrm{diag}(1,-1,-1,-1)$. Use the fourteen future timelike vectors $u_j$ in [stream.py](stream.py) with central weights $d_j=1/64$. The central stream energy is $14\cdot 4/64=7/8$ in this frame. The components of the metric have vanishing first derivatives at the marked event. The initial spatial velocities of the apparatus are $U^i=x^i/12$, with $U^0$ given by normalization. The initial number density is $1/8$. Use the wave data of [Streams §1](Streams.md) with $\epsilon=1/16$. The recorder contributes

$$
 \rho_r=495/2048,\qquad p_r=-1/768,\qquad \partial_0 n=-1/32 .
$$

Let $`C_{ab}=\sum_j d_j(u_j)_a(u_j)_b+(T^r)_{ab}`$ at the origin. Choose the following target metric through degree four,

```math
 \sigma=\tfrac14(\eta_{ab}\mathrm{tr}_\eta C/3-C_{ab})x^a x^b,\qquad
 g=e^{2\sigma}\eta+\frac{L}{24}(x^1)^4 dx^2\otimes dx^2 .
```

Here $dx^2$ is the coordinate one-form of the second spatial coordinate. The superscript on $x^1$ is the coordinate label. The conformal term makes $G(0)=C$. At the event $R=-1399/2048$. Increasing $L$ by one changes $\partial_1^2G^{00}$ by $1/2$ and $\partial_1^2G^{33}$ by $-1/2$, with no other changes through order two. This follows directly by retaining the two derivative terms of the linearized Ricci tensor at the leading changed degree. The scalar change has $\delta\partial_1^2R=-1$. Only a finite Taylor polynomial of the prescribed spacetime is used. The polynomial itself is not asserted to be an exact solution over a region.

## 3 · Exact stress and transport calculation

[The dust code](physical.py) works with degree-four [metric polynomials](jets.py) and degree-two stresses. The polynomial arithmetic uses rational numbers. Set the initial unnormalized spatial and temporal velocity components to the constants in the stream table. Solve for successive time coefficients of $u^\mu$ and $N=\sqrt{|\det g|}d u^0$ using

$$
 \partial_0u^\mu=-\frac{u^i\partial_i u^\mu+\Gamma^\mu_{ab}u^a u^b}{u^0},\qquad
 \partial_0 N=-\partial_i(N u^i/u^0).
$$

The spatial index $i$ ranges from 1 to 3. In the version without the recorder, first density derivatives can vanish and only the 84 quadratic entries need solving. [The output](physical.txt) gives the actual coefficients at $L=-100$. That control has $G_{00}=7/8$ and a trial energy about $-1.140$.

[The full calculation](device.py) uses the identical streams and adds the recorder to both the geometry and the source. It computes wave coefficients through degree three and fluid coefficients through degree two. For the diagonal target the spatial equation of motion is

$$
 U^a\nabla_a U^i=
 \frac{(g^{ia}-U^iU^a)(\partial_a p_f+n\partial_a W/2)}
      {\rho_f+p_f}.
$$

The wave and velocity equations are integrated as formal Taylor polynomials, with the number law in conservative form and $U^0$ from unit normalization. A finite number of substitutions suffices here. The program checks the resulting arrays solve the update equations exactly. It separately checks the number and wave equations and the divergence of the total recorder stress through degree one. The wave determinant without the time-time column is $\epsilon^{14}=2^{-56}$. That value tests nonzero rank. It is not a bound on the precision needed to invert these measurements.

Hold the initial stream velocities fixed. Solve the linear and quadratic spatial coefficients of all stream densities in turn using the [verified matrices](Record.lean). Evolve the transport equations again. The full Einstein tensor and the sum of all stresses now agree in all ten components through order two. Linear density coefficients are the same for all three settings. The constraint correction of [Streams §3](Streams.md) changes only higher Taylor degrees. The target chart here is diagonal and differs from Gaussian coordinates away from the centre. Transfer the target and the analytic matter data to Gaussian coordinates based on the initial slice for that argument. Equality through order two of the tensor residual is preserved. Transfer the resulting metric jet back.

Strict positivity and regularity persist on a sufficiently small patch for each fixed $L$. There is no certified common patch size. The exact solution extension is an analytical result. The script checks its Taylor input, not an infinite-time evolution.

## 4 · What the trial equation requires

The $R^2$ contribution at the event has rest energy

```math
 \mathcal E(R^2)_{00}
  =2R G_{00}+R^2/2-2\sum_{i=1}^3\partial_i^2 R
  =-\frac{19218227}{8388608}+2L.
```

This follows from $`2R\,\mathrm{Ric}_{ab}-g_{ab}R^2/2+2(g_{ab}\Box-\nabla_a\nabla_b)R`$ at a frame with vanishing first metric derivatives. Subtract the known apparatus from the candidate total. For a general coefficient $\beta$ the remainder is

$$
 S_{00}^{\rm trial}=\frac78+\beta\left(2L-\frac{19218227}{8388608}\right).
$$

Thus at $\beta=1/100$ the critical parameter is $L=-714784973/16777216\simeq-42.6045$. At $L=-100$ the remainder is $-962936627/838860800$. It is already strictly negative at a finite parameter. Taking arbitrarily large $|L|$ is needed only to make this argument work against arbitrarily small nonzero $\beta$.

The observable input is a history of phases in an idealized model. These energy numbers are inferred using different gravitational equations on that history. No negative physical mass is generated. The connection between the event test and finite readings is [explained here](Windows.md).
