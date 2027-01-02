# Removing a common additive variance with three sizes

**R573 · A six-bit extension of [the two-size test](Four.md).** Adding the same variance to every reading changes a variance ratio. It leaves a difference of variances unchanged. A third size lets us compare two such differences using binary readings alone. This correction needs controlled relative sizes and independent repetitions. It can lose nearly all its statistical power.

## 1. The extra operation

Compare three scaled copies of the same flat mesh. Keep the same sites, contrast, gain and coupling. Within one matched set require

$$
  W_y/W_x=W_z/W_y=r>0,\qquad R_i=A W_i^{-\alpha},\qquad A>0 .
$$

Here $W_i$ is volume and $R_i$ the variance of the centered Gaussian contrast before additive noise. For the scale law in [Four](Four.md), $\alpha=(d-2)/d$ with $d>2$. Write $a=r^\alpha$. The three recorded variances are

$$
  s_x=aR_y+f,\qquad s_y=R_y+f,\qquad s_z=R_y/a+f .
$$

Assume independent centered Gaussian noise with the same finite variance $f\ge0$ in every arm, independent of the signal. A common *variance* allows a fresh noise draw every time. A shared noise realization could correlate the arms. The parameters $A,r,f$ can vary between matched sets and can be related to one another.

Take two independent volume bits $B,B'$ with success probability $p=r/(1+r)$. In each of two blocks take an energy comparison $X$ between $x,y$ and another $Y$ between $y,z$. The bit is one when the first energy exceeds the second. Use two fresh squared Gaussian readings for each energy. **Read the middle size twice in each block.** Reusing one energy for both comparisons would correlate $X,Y$. All six bits are independent conditional on the matched set.

Each energy is exponential of mean $2s_i$. This follows by integrating a two-dimensional centered Gaussian outside a circle. Integrating one exponential survival function against the other density gives

$$
 q=\Pr(X=1)=s_x/(s_x+s_y),\qquad t=\Pr(Y=1)=s_y/(s_y+s_z).
$$

## 2. An exact cancellation

In one block set $U=(2X-1)Y$ and $V=(1-X)(2Y-1)$. Compute the single signed score

```math
 T_3=(2B'-1)\big[(1-B)U_1U_2-BV_1V_2\big]\in\{-1,0,1\}.
```

All expectations below first condition on the matched set. With $c=s_y/[(s_x+s_y)(s_y+s_z)]$,

$$
 \mathbb EU=(2q-1)t=c(s_x-s_y),\qquad
 \mathbb EV=(1-q)(2t-1)=c(s_y-s_z).
$$

The common floor drops out of both differences, giving $\mathbb EU=a\mathbb EV$ even at $r=1$. The two blocks are independent. No independence of $U,V$ within one block is required. Hence

```math
 \boxed{\mathbb E T_3=
 \frac{(r-1)(r^{2\alpha}-r)}{(1+r)^2}\,(\mathbb EV)^2.}
\tag{1}
```

The unknown noise still affects the magnitude. For $r\ne1$ and $\alpha>0$ the sign is exactly the sign of $2\alpha-1$, hence of $d-4$ under the stated scaling law. Reversing the size order gives the same sign. Arbitrary mixtures with a common exponent retain the sign if unequal sizes have positive probability. Equal sizes give zero in every dimension.

At $\alpha=1/2$ each nonzero score is a fair sign conditional on the matched set and on retention, since its two nonzero probabilities coincide. Independent matched sets allow a fair-coin test of the retained signs at fixed sample size conditional on the number retained. To check for opposing effects that could cancel in mixtures, repeat the **whole** six-bit design independently on the same latent triple. The mean of the product is the average of the squared conditional means. It is positive whenever a conditional mean is nonzero with positive probability.

## 3. Cost and ways to break the test

Put $h=f/R_y$. Exactly,

$$
 \mathbb EV=\frac{(1+h)(1-1/a)}{(1+a+2h)(1+1/a+2h)},\qquad
 \mathbb E T_3^2=(1-p)t^2+p(1-q)^2 .
$$

For a fixed unequal ratio and fixed $\alpha>0$ away from the null, the mean decays as $h^{-2}$ while the second moment tends to $1/4$. The trial count for a fixed ratio of mean to standard error therefore grows as $h^4$. Small size changes are expensive too. For fixed $h$ and $l=\log r$ near zero, (1) gives

```math
 \mathbb E T_3=\frac{\alpha^2(2\alpha-1)}{64(1+h)^2}\,l^4+O(l^5).
```

Outside the assumed variance law the exact answer is $(r-1)c^2[(s_x-s_y)^2-r(s_y-s_z)^2]/(1+r)^2$. A changing floor or unequal volume ratios can manufacture either sign. A spacing check uses independent volume bits on both adjacent pairs and a fresh repetition. The product of the two differences of bits has conditional expectation $(p_{xy}-p_{yz})^2$. This tests equality of the meter probabilities. Interpreting them as volumes still needs calibration. A common power error in the meter can survive that check.

## 4. Computational checks

Run `python floor.py` with NumPy. The [script](floor.py) enumerates all 64 bit outcomes in each of 120 rational controls, including both orientations and equal volumes. It also tests three energy races directly with Gaussian signal and noise. The five larger simulations sample aggregate counts from the enumerated three-outcome laws. Each uses six million synthetic matched sets with $r=2^d$, $R_y=1$.

| Setting | Population mean | Simulated mean |
|---|---:|---:|
| 3D, $f=1/4$ | −0.002756 | −0.002770 |
| 4D, $f=1/4$ | 0 | −0.000033 |
| 5D, $f=1/4$ | 0.004573 | 0.004469 |
| 5D, $f=10$ | 0.000225 | 0.000211 |
| 4D, $f=1/4$ except $f_y=3/4$ | −0.016353 | −0.016500 |

[Full results](floor.txt). For the five independent-trial sample means a simultaneous 99% radius is $\sqrt{2\log(10/0.01)/6{,}000{,}000}<0.001518$ by the signed-variable bound in [Record §5](Record.md). At the higher floor the 5D sign survives in the population but remains unresolved in this run. Changing only the middle floor produces a false low sign in 4D. These checks concern the synthetic observation model.
