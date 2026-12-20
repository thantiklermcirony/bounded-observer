# Does light have to keep up with matter?

[Joint law](JointLaw.md) · [Reversals](Reversal.md) · [A curved example](MixedWave.md) · [Checks](MatterLight.py) · [Results](MatterLight.txt)

The light test in the joint theorem asks about the same two polarizations at the speed calibrated by massive carriers. It is an extra test. Here are alternative conditions under which that test follows. They use one fixed background at a time. Nothing requires scattering probabilities to be symmetric.

## 1. A finite comparison of wave and material recoils

Use energy and spatial momentum labels $(\omega,\mathbf p)$ in a matter frame. Convert to wave covectors with the appropriate spatial sign. A weak wave carrying such a label is assumed to have the same wave normal in common units. At fixed $R,F,H$ the principal potential matrix is the map

$$
 B(k)a=D_HJ[k\otimes(k\wedge a)].
$$

It has entries homogeneous quadratic in $k$, with $B(k)k=0$ in covector notation. A physical potential amplitude outside this gauge line requires rank at most two. Every three by three minor is a homogeneous polynomial of degree six. Assume there is some normal on the time and chosen direction plane at which this matrix has rank three, for example pure temporal. Thus this plane is not wholly characteristic. We use the optical principal response of [JointLaw](JointLaw.md), with no independent material polarization constitutive term of equal order.

**[P] Seven material reversals along the wave direction and seven connected wave scales per reversal suffice to force a wave onto the matter cone.** Here are the access conditions. For one species and one direction, let $Y=(\omega,p)$ have positive frequency and nonzero spatial momentum in that plane. Use positive multiples $rY$ for seven distinct $r$. The wave labels belong to one connected set under allowed elastic meetings $P+K=P'+K'$ with the same massive species. Other waves can be intermediate vertices of this graph. For each of seven distinct material velocities $v$ along this axis, $|v|<1$, require a single partner-independent reassignment of the wave labels which

* preserves every indicated balance with the *same* material reversal as in [Reversal, section 4](Reversal.md), and
* sends these waves to physical characteristic waves in the **same** background, with nonzero frequency.

A passive transformation which also changes the background is insufficient. This is a restrictive statement about which scatterings the material can take part in. The material center shift cancels for a fixed species. Its linear reversal on the plane is

$$
 L_v(\omega,p)=\frac{((1+v^2)\omega-2vp,\ 2v\omega-(1+v^2)p)}{1-v^2}.
$$

Subtract the two balances. The assigned difference of any two connected wave labels is $L_v(K-K')$, with the full spatial reversal on other components. Consequently on the seven selected scales the assigned labels equal $rL_vY+d_v$ with a single possibly out-of-plane offset. This exploits the same comparison as [MixedWave, section 5](MixedWave.md), now using minors of the unknown field equation itself.

For any minor $P$, the polynomial $P(rL_vY+d_v)$ has seven roots and degree at most six. Its leading coefficient $P(L_vY)$ vanishes. If $Y$ is not null, both of its light coordinates $\omega\pm p$ are nonzero. On reversal their ratio becomes

```math
 \frac{\omega'+p'}{\omega'-p'}=
 \left(\frac{1+v}{1-v}\right)^2\,\frac{\omega-p}{\omega+p}.
```

The seven distinct velocities give seven distinct projective points on the plane. A nonzero binary form of degree six has at most six such roots. This contradicts rank three somewhere on the plane. Hence $\omega^2=p^2$. The rank test does not require knowing which minor is nonzero in advance.

**What is finite here?** Once the matter maps are established this is a finite test per input wave and fixed background. The seven scales can be $1,\ldots,7$. If a branch with the same positive phase speed $s=\omega/|p|$ exists in the opposite direction, the opposite wave at scale three connects all seven by spacelike differences for $`0<s<2`$. Indeed $`|s(r-3)|<r+3`$ for each scale. Any spacelike difference of two wave labels can be carried by two future momenta on the same massive shell. In the frame of zero transfer energy choose equal energies and opposite spatial momenta of half the transfer. This checks kinematics only. A nonzero transition amplitude and the ability to use the same assignment in every reaction remain physical conditions.

## 2. Do the waves have the right polarization?

Require two independent real field amplitudes to be available for each of the seven directions in [JointLaw](JointLaw.md). Each must pass the preceding test, retaining independence after scaling to a common frequency. Require that rotating an allowed electric perturbation by a quarter turn around its normal produces an allowed perturbation at the same background and normal. The electrical components of $k\wedge a$ parametrize amplitudes modulo gauge when frequency is nonzero, and closure fixes the magnetic part.

Two independent polarizations cannot both be longitudinal. From one with a nonzero transverse component subtract its half-turn, using the quarter-turn condition twice. The difference is purely transverse. Its quarter-turn supplies a second independent transverse amplitude. Thus the kernel contains all transverse waves. It is not necessary to exclude a third polarization for this implication. A quarter-turn of the coordinate frame with the field also rotated is not the required operation. An anisotropic medium can lose this property.

## 3. Two simpler limiting tests

One speed alternative needs no matrix-minor assumption. For the chosen positive-frequency wave assume no material observer can see a stationary phase front or a negative frequency, and that its phase speed in the launch frame is at most the matter speed. The first condition forces $\omega\ge|\mathbf p|$ by choosing a velocity along the momentum. The second gives the converse. The phase-speed ceiling is separate. A bound on signal propagation in a dispersive medium does not by itself bound phase velocity. With observers available only to speed $b<1$ the first test can at most give $\omega>b|\mathbf p|$ assuming access at the endpoint.

A polarization alternative uses a calibrated test charge at rest in each frame. Consider a fixed null sinusoidal perturbation on a homogeneous patch. In a boost along the wave, frequency and transverse electric field both scale by $t=\sqrt{(1-v)/(1+v)}$. The longitudinal electric component is invariant. To first order in the perturbation, on an unperturbed inertial trajectory the kick per unit charge over a positive half-cycle is $2E'/\omega'$ componentwise for a sine wave. Suppose this **linear coefficient** is bounded across all chasing observers. Then $2|E_\parallel|\le C t\omega$ for every $`0<t\le1`$, forcing zero longitudinal component. [FieldLaw.chase_bound](FieldLaw.lean) proves the limiting implication. The half-cycle takes arbitrarily long in the chasing frame. This test requires an extended wave, subtraction of background motion and unrestricted access in boost and time. At finite access it is only a bound, and one must take the derivative before the long-time limit.

## 4. A loss condition without arbitrarily fast observers

At scales $1,\ldots,7$ the sixth finite difference eliminates the unknown offset in the leading coefficient. For a fixed normalization of a given minor, if the seven residuals have absolute value at most $\epsilon$, then

$$
 |P(L_vY)|\le \frac{64}{720}\epsilon .
$$

The 64 is the sum of absolute binomial weights. For a proposed non-null wave let $\ell_i$ be the six-factor projective interpolation weights at a separately calibrated noncharacteristic covector $Z$ in the plane,

$$
 \ell_i=\prod_{j\ne i}\frac{\det(Z,L_{v_j}Y)}{\det(L_{v_i}Y,L_{v_j}Y)}.
$$

They interpolate every homogeneous form of degree six since they have the required seven values. Hence $|P(Z)|\le(4/45)\epsilon\sum_i|\ell_i|$. A lower bound on the left exceeding the right rejects this joint assignment. Include momentum errors and residuals accumulated along connecting collisions, and verify that no denominator interval contains zero. Near the null cone the weights can grow rapidly. A test unable to resolve the assignment is inconclusive. [The arithmetic](MatterLight.py) uses a trial polynomial, checks the rank condition on the Maxwell example and verifies all seven transfers without treating a calibrated nonzero minor as free data from nature.

Together the collision and polarization tests imply the optical condition (4). They supply a different set of operational premises for that theorem. The [nonlinear optical example](ConeLight.md) and the [curved example](MixedWave.md) explain specific circumstances in which extending the same reversals would fail.
