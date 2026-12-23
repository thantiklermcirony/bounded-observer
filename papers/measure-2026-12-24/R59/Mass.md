# A small mass can erase access or make the sign return

**R59 · Control experiments on the same two backgrounds**  
[First experiment](Writer.md) · [Readout theorem](Volume.md) · [Calculation](Signal/check.py)

Do the two spatial shapes alone determine what the observer can know? No. The evolution of the memory matters even if everything through the final writing slice $T$ is identical. The following are alternatives to the free stage with geometry, launch state, writing interaction and proper laboratory size held fixed. The mass terms are specified physical inputs. The backgrounds do not respond to these test fields.

## 1. Any constant positive proper mass removes the limiting advantage

At $T$ give the memory a fixed mass $m_0>0$ however small. Match field and momentum continuously. The scaled oscillator in [Volume §2](Volume.md) now has
$$
 \Omega^2=k_n^2+(2\pi|j|a/\sqrt t)^2+m_0^2 a^2,\qquad j\in\mathbb Z^2.
$$
The extra $1/(4t^2)$ stays outside $\Omega^2$. The same phase reparametrization works for **every** mode including the spatial mean. Write the frequency squared as a sum of three nonnegative terms. Each term has first and second derivatives bounded by a polynomial times itself. Therefore the ratios $|\Omega'/\Omega|$ and $|\Omega''/\Omega|$ have polynomial bounds uniform in index, and $\Omega\ge m_0 a$. The integrated perturbation and both shears are bounded as before, with constants allowed to depend on $m_0$. At $T$ the changed frequency norm is equivalent to the old one, including the finite uniform pair.

Fix $j$ and finitely many longitudinal modes. Set $\kappa^2=(2\pi|j|a/\sqrt t)^2+m_0^2 a^2$. Then $\kappa\to\infty$ even for $j=0$. Applying the longitudinal cutoff in [Volume §4](Volume.md) to any such displacement costs squared norm $O(w+1/\kappa)\to0$. No balancing of its mean is needed. All weak limits of local effects are scalar. **Every pair of fixed normal states gives limiting success 50% on both backgrounds.** The argument also covers any fixed smooth turn-on reaching that mass in finite time by bounded transport over the transition.

The two limits of small mass and late observation can disagree. The massless average read on the linear background beats chance at late times. For that fixed smeared test and any fixed observation time the linear wave equation depends continuously on $m_0^2$ by the bounded perturbation estimate. For the Gaussian launches taking the mass to zero first recovers the original limiting advantage. Any fixed positive mass loses it eventually. No bound uniform down to zero mass was used.

## 2. When one rotating combination survives

Let $s=1+\log(t/T)$ and choose instead
$$
 m^2(t)=\frac{\nu^2}{a^2 t^2 s^2}=\frac{\nu^2[-(\partial C)^2]}{(1+C-\log T)^2},\qquad \nu\ge0.
$$
This clock-dependent law makes the additional potential in the area-time oscillator $\nu^2/(t^2s^2)$, which is integrable. All nonuniform-mode bounds in Volume continue to hold. For longitudinal modes add this potential divided by $|k_n|$ to the rotating perturbation. For transverse ones add it divided by $\Omega$ to the bound on the time-integrated perturbation.

With $Q=\bar M(T)$ and $P=\int T M_t(T)$ the uniform solution satisfies
$$
 \frac{d^2\bar M}{ds^2}+\frac{\nu^2}{s^2}\bar M=0,\qquad
 \bar M(1)=Q,\quad \bar M'(1)=P .
$$
Here $P$ labels initial data and generally ceases to be conserved. Write $\bar M=R(s)\cdot(Q,P)$. In each case below $|R|\to\infty$, $R=O(s)$ and $R'=O(1)$. Suppose $R/|R|\to e$ along a subsequence.

**Result.** Along that subsequence the optimal local contrast on the linear background tends to the total variation distance of the laws of $e\cdot(Q,P)$, a single quantum quadrature. On the quadratic background the contrast tends to zero without passing to a subsequence.

To see the lower bound divide the box average by $|R|$ instead of $H$. On the linear background the nonuniform squared error is $O(1/|R|^2)$. For the upper bound choose any displacement whose uniform data $\delta$ obey $e\cdot\delta=0$. If the finite nonuniform longitudinal value in $Y$ at the center is $u_t$, replace the uniform data by
$$
 \delta_t=\delta-\frac{R}{|R|^2}\left(R\cdot\delta+\frac{u_t}{\sqrt t}\right).
$$
The change vanishes and the center shift is exactly zero. The uniform velocity of $Y$ stays bounded since it is $(R/2+R')\cdot\delta_t/\sqrt t$. The remaining commutation argument of [Volume §4](Volume.md) is unchanged. In the quadratic case any center value of order $`\sqrt t\,s`$ can be canceled with vanishing norm by the harmonic sum. These two bounds apply to an arbitrary normal pair, without assuming a Gaussian distribution.

## 3. A transition at one half

* For $0\le\nu<1/2$ put $p_\pm=(1\pm\sqrt{1-4\nu^2})/2$. Then
$$
 \bar M=\frac{s^{p_+}(P-p_-Q)+s^{p_-}(p_+Q-P)}{p_+-p_-}.
$$
The accessible quantity in the linear case is $P-p_-Q$ up to scale. At zero this gives exactly the massless result.
* At $\nu=1/2$ the solution is $\sqrt s[Q+(P-Q/2)\log s]$. The accessible quantity is $P-Q/2$.
* For $\nu>1/2$ put $\beta=\sqrt{\nu^2-1/4}$, $u=\beta\log s$. Then
$$
 \bar M=\sqrt s\left[Q\cos u+(P-Q/2)\frac{\sin u}{\beta}\right].
$$
The bracket has coefficient vector tracing a nonsingular ellipse. Its norm has a positive minimum, so the growth and derivative bounds of §2 hold. It visits every direction, and $u$ grows without bound. The preceding cases have the claimed bounds by their explicit leading terms.

### The same apparatus can repeatedly lose and recover the same sign

For the writer's two opposite coherent preparations the initial mean vectors are $\pm(q,p)$ with $p\ge0.000854$. They have a common covariance. Choose phases at which the coefficient of $Q$ in the bracket vanishes. Along these times the optimum becomes the high-accuracy momentum decision in [Writer §4](Writer.md). Choose instead phases where the bracket's coefficients are perpendicular to $(q,p)$. The two Gaussian laws then agree and **even the optimal single-region decision tends to chance** along those times. The orthogonal combination is still present in the global canonical data. Separate trials are compared, with no earlier diary. Measuring along one sequence gives no free second trial on the same history.

At a phase $u_0$ modulo $\pi$ the area times satisfy
$$
 \log(t_n/T)=\exp((u_0+n\pi)/\beta)-1 .
$$
This is an extremely slow recurrence. It is not a practical calendar prediction. The contrast result is about local access to a field in a designed spacetime. The threshold $1/2$ is the repeated root of the Euler equation for the supplied mass profile. There is no argument that nature selects this profile or constant.

These controls identify the two ingredients of the original comparison. Local access requires growth of a distinguishable combination of the uniform data, and that growth has to outpace the noise admitted by the geometry. Changing either ingredient can overturn the conclusion.
