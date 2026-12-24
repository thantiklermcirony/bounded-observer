# Reconstruct a decay from a ring of clocks

[Map](../README.md) · [Try the ring](../Demo/index.html) · [Finite arms](../Signal/README.md) · [Eliminate the scale](../Bridge/README.md) · [Lean](Ring.lean) · [Log](Lean-log.txt) · [Code](check.py) · [Trials](results.txt)

**Theorem within the linear memory model.** A parent particle at rest decays into two photons and one massive daughter. In generic geometry a ring of stations on a great circle reconstructs both photon directions and their energy ratio from the two signed polarizations of the far-field memory. Seven stations suffice for a normalized signal. With an unknown common complex gain, nine suffice by linear fitting and eight in a regular octagon suffice with one further genericity condition. The daughter supplies the remaining mass fraction. No photon is intercepted. The interactive demonstration uses the initial eleven-station fit. Minimality is open.

The assumptions are strong. Use a common event, a known center and parent rest frame, equal or corrected ranges, synchronized comparisons and relative calibration. The result uses the leading classical memory coefficient in [Signal](../Signal/README.md). Replacing it by a finite noisy record changes the inverse. There is no claim that an individual microscopic decay provides the required signal.

## 1. Turn a direction into a complex number

Use units of the initial mass and $c=1$. Write the viewing direction on the ring as $\mathbf n=(\cos\phi,\sin\phi,0)$, $w=e^{i\phi}$ and $\mathbf e=(-\sin\phi,\cos\phi,0)$. Use the complex tangent vector $\mathbf m=i\mathbf e-\widehat{\mathbf z}$. Ordinary bilinear contraction gives $\mathbf m\cdot\mathbf m=0$ and $\mathbf m\cdot\mathbf n=0$. Complex notation stores two real readings.

For the signal $H$ defined in Signal, with $H_+=H_{zz}$ and $H_\times=H_{z e}$, set

```math
Y(w)=2w\,\mathbf m^\top H\mathbf m=4w(H_+-iH_\times).
```

Projection and trace subtraction drop out of this contraction. Write $p_\pm=p_x\pm i p_y$. For each particle put

$$
B(w)=p_+-2p_z w-p_- w^2,\qquad
D(w)=2Ew-p_-w^2-p_+.
$$

On the unit circle $`B=2w\,\mathbf m\cdot\mathbf p`$ and $D=2w(E-\mathbf n\cdot\mathbf p)$. Thus $Y=\sum B^2/D$ for the three products. The incoming body is at rest. The rational continuation off the circle is a calculation on measured data. No observer travels to complex space.

## 2. Separate the radiation from the matter

Assume the two photon momenta projected into the ring plane are linearly independent, and that neither photon is in that plane. These conditions hold with probability one for isotropic rotations of a fixed noncollinear event. They exclude the poles of the reference axis as well. Let

$$
a=\frac{p_+}{E+p_z},\qquad
\widehat{\mathbf p}=\frac{(2\Re a,2\Im a,1-|a|^2)}{1+|a|^2}
$$

for a photon. Setting $k=2E/(1+|a|^2)$ gives $B=k(a-w)(1+\bar a w)$ and $D=k(w-a)(1-\bar a w)$. Its contribution reduces to

$$
Y_\gamma(w)=\frac{2E}{1+|a|^2}
\frac{(w-a)(1+\bar a w)^2}{1-\bar a w}.
$$

There is one finite pole $b=1/\bar a$. Its residue is $-8E b(b-a)/(1+|a|^2)$, nonzero because $|a|\ne1$.

The massive daughter has energy $z$ and transverse momentum magnitude $p>0$. Its denominator has two roots

$$
w_\pm=e^{i\chi}\frac{z\pm\sqrt{z^2-p^2}}{p}
$$

where $\chi$ is the azimuth of its transverse momentum. They are distinct, on opposite sides of the unit circle, and satisfy $w_+\bar w_-=1$. A common nonzero root of $D,B$ would imply $z^2-p_z^2-p_+p_-=0$, impossible for a massive daughter.

The three projected azimuths are distinct by momentum conservation and the independence assumption. All four poles are simple and survive addition. Only the massive poles are a reciprocal conjugate pair. In particular the identification does not require knowing the photon energies.

## 3. Solve the finite inverse

A common denominator is the two linear photon factors times the massive quadratic. Its degree is four. The numerator has degree at most six, from a cubic times a linear times a quadratic, or a quartic times two linears. Normalize the denominator to be monic. For each measured $w_j$ solve

$$
\sum_{k=0}^6 c_k w_j^k-Y(w_j)\sum_{k=0}^3 d_k w_j^k=Y(w_j)w_j^4 .
$$

The true numerator $N$ and denominator $Q$ solve these equations. For any solution $N',Q'$, $NQ'-N'Q$ has degree at most ten and vanishes at the eleven distinct samples, hence vanishes identically. Even a proposed denominator zero at a sample cannot create another solution. The four true poles must be roots of $Q'$ by coprimality. Monicity then forces equality, also fixing the numerator. One can check additional stations without fitting them.

Set aside the massive pair. For each remaining root $b$, form

```math
a=1/\bar b,\qquad
E=-\frac{1+|a|^2}{8b(b-a)}\,\frac{N(b)}{Q'(b)} .
```

Here $Q'$ in the residue formula means the derivative of the recovered denominator. Use the stereographic inverse above for the direction. With exact normalized data these energies are positive real numbers. A common unknown factor is treated in [Bridge](../Bridge/README.md). Reject inconsistent roots, residues, closure, energies or additional samples before assigning a physical interpretation. A generic rational fit is insufficient evidence of this source class.

## 4. Use what the parent knew

Momentum conservation removes two more unknowns. Energy conservation fixes two others when the amplitude is calibrated. Put $u=p_+$, $v=p_-$ and $h=p_z$ for each outgoing particle. The exact identity

$$
 B^2=[-u+(4h-2E)w-vw^2]D
       +4w^2[(E-h)^2-uv+2hvw]
$$

shows that $Y=-2w+O(w^2)$ at zero. Here $\sum u=\sum v=\sum h=0$ and $\sum E=1$. All transverse momenta are nonzero, so every $D(0)$ is nonzero. Replacing $w$ by $1/w$ and multiplying each term by $w^2$ exchanges $u,v$ and negates $h$ in the original expression for $B^2/D$. Therefore $Y=-2w+O(1)$ at infinity as well.

* **Nine directions, unknown common gain.** Let the measured signal be $CY$, with one nonzero complex $C$ shared over stations, allowing a common polarization rotation. Fit $Z=CY/w=P/Q$ with $Q$ monic of degree four. The numerator has degree at most four. Nine samples suffice since the cross-difference has degree at most eight. Read $C=-P_4/2$ and check $P_0=P_4 Q_0$, where subscripts denote coefficients in ascending order.
* **Seven directions, normalized signal.** Fit $(Y/w+2)/w$ instead. The constant and leading coefficients of the numerator of $Y/w+2$ both vanish. Dividing by $w$ leaves degree at most two over the same quartic. Seven samples suffice. The cross-difference has degree at most six.

Both arguments use the same pole and interpolation reasoning as in section 3. In either case rebuild $Y$ before applying the residue formula. In [numerical tests](results.txt), both reductions recover 600 out of 600 noiseless examples with photon errors below $10^{-9}$. They also predict the signals at 19 additional directions in each case. These comparisons use the same forward law for the additional stations.

## 5. Eight directions and an unknown gain

A regular octagon also suffices **generically**, with an additional algebraic exception. Set $W=w^8-1$ and use the true $Z=P/Q$ of section 4. A competing fit $N/H$ with a monic quartic denominator, the same eight samples and the same form of endpoint constraint must satisfy

$$
NQ-PH=cW,\qquad c=N_4-P_4,\qquad cQ_0 H_0=-c.
$$

The last equation comes from the constant coefficient using $N_0=N_4 H_0$ and $P_0=P_4 Q_0$. If $c=0$, coprimality gives the original fit. A fit with both degrees at most three already has cross-difference of degree at most seven, so cannot be a different answer.

Otherwise take the polynomial $A$ of degree less than four with $A=-W/P$ modulo $Q$, possible by coprimality. Then

$$
H=Q+cA,\qquad c=\frac{-1/Q_0-Q_0}{A_0}
$$

when $A_0\ne 0$. There is at most one other candidate. For a physical competitor the two massive poles must still be reciprocal conjugates. Hence $H$ must share a factor with $H^\sharp(w)=w^4\overline{H(1/\bar w)}$.

**An exact example excludes this coincidence generically.** Take a first photon of energy $1/4$ in direction $(4,0,3)/5$ and a second of energy $175/528$ in direction $(0,4,-3)/5$. The daughter mass is $1/4$. The [exact replay](eight.py) constructs both fits over the Gaussian rationals. They agree at all eight stations, and both satisfy their endpoint conditions. Yet $\gcd(H,H^\sharp)=1$ for the other fit. [Output](eight.txt)

Why can one example establish genericity? Parameterize each direction by two real stereographic coordinates. Given the first energy $x$, angle $\theta$ between the rays, and daughter mass fraction $m$, the second energy is $[(1-m^2)/2-x]/[1-x(1-\cos\theta)]$. All coefficients and their conjugates are then rational in real parameters. The common gain cancels from $cA$. The excluded zeros of $A_0$, the relevant denominators and the resultant of $H,H^\sharp$ lie in proper algebraic subsets after clearing denominators. The example shows they do not fill parameter space, even on the slice $m=1/4$. This does not imply genericity for every fixed shape sampled only by rotation.

In the [eight-station solver](../Bridge/check.py), set the unknown leading coefficient to $L$. The linear equations give the other coefficients as affine functions of $L$ on the nonsingular set. Impose $P_0=L Q_0$ and solve the resulting quadratic. Select by the reciprocal-pair test. [Bridge](../Bridge/README.md) independently obtains the amplitude modulus from the momentum of the recoil. The quadratic can be ill-conditioned, and an approximate reciprocal pair provides no universal confidence threshold.

## 6. An exact inverse can be very fragile

The [independent solver](check.py) builds the transverse traceless matrix directly, then compares with the rational formula. It does not use the discrete table to choose candidate answers. For 600 noiseless orientations of the R94 examples, recovered energies and direction vectors agree to $10^{-9}$ or better after the best swap. The median matrix condition number is about 780 and the 99th percentile is $1.81\times10^6$.

In a separate synthetic test add independent Gaussian noise of standard deviation $10^{-8}$ in each normalized quadrature of $Y$ for the 6 and 9 event. For 100 rotations a full circle recovers both energies and directions within an absolute error of 0.01 every time. A 60-degree arc succeeds zero times. Even without added noise the 15-degree arc is poorly resolved in double precision. These are results for one unregularized algorithm. They do not bound all estimators.

A photon exactly in the plane loses its off-circle pole. Projected collinear directions can confuse the pole labels. The replay includes a rank-nine example. Additional planes, stronger source priors or a different observable are separate experiments.

The formal file checks the expansion and conservation identities, the octagon constant-term constraint, polynomial uniqueness for equal rational samples, transfer of poles, photon reduction, residue algebra and the common-root obstruction. The physical projection, full genericity argument and inference from real instruments use the written arguments. [Noise](../Noise/README.md) and [Quantum](../Quantum/README.md) assess two independent limits on access to those measurements.
