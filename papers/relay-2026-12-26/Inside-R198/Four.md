# Four settings recover the proposed massive law

**Daniel John Murray · The Bounded Observer · R198 · Inverse calculation**

[Guide](README.md) · [Response](Edge.md) · [Unknown unequal gains](Calibration.md) · [Formal ratios](Recover.lean) · [Adaptive step](Four.lean) · [Replay](recover.py) · [Results](recover.txt)

Suppose we know how to prepare a momentum, but the bare energy of the clock and the gain of every opposing detector pair are unknown. In this model, four momentum settings suffice to recover the full massive quadratic law. Two settings are chosen using earlier measurements. Each setting requires several angular readings and can take many launches. The result assumes exact angular coefficients. Individual photon detections must be accumulated to estimate them.

## 1 · Recover a velocity at one momentum

Use the [edge coefficient](Edge.md) or another validated source of the same angular law. If opposite rays have equal unknown gain, the difference of their square-root readings divided by the sum gives the projection $u\cdot v$. Gains can differ from pair to pair or from run to run if each pair stays balanced during its measurement. For a nonzero velocity the only blind pair is parallel to it. Use four ray pairs with representatives the three coordinate directions and the normalized sum of all three. Any three are independent. If all four calibrated pairs vanish, the model gives zero velocity, provided the gains and charge are nonzero.

Thus four settings use at most 32 exact directional coefficients in this design. The [calibration study](Calibration.md) gives a 72-coefficient alternative for unequal angular gains held fixed across preparations, under extra visibility conditions. The number of raw frequency samples or detection events is a different resource. [Detector](Detector.md) gives one model for obtaining bounded estimates.

## 2 · Why a single radius is dangerous

Assume $v(p)=d+A p/W_p$ with $W_p=\sqrt{m^2+p^TAp}$, $m>0$, $A=A^T>0$. Momentum labels are fixed covectors and velocities are vectors in the calibrated radiation frame. Their pairing is written with a dot. The radiation frame sets units and permits normalization of test directions. The matter form $A$ is unknown.

For isotropic $A=q I$ and fixed radius $R$, the radial velocity offset $g$ is $qR/\sqrt{m^2+qR^2}$. Any $q>g^2$ gives the same offset if $m=R\sqrt{q^2/g^2-q}$. This ambiguity survives measuring the entire sphere. Absolute energy origins are also invisible to gradient measurements. The reconstructed $m$ is the dispersion parameter, interpreted as rest energy only in the stated convention.

## 3 · An adaptive construction

Choose nonzero $p$ with the ball of radius $3|p|$ inside the usable subcritical region. The first two preparations at $p,-p$ give

$$
 d=\frac{v(p)+v(-p)}2,\qquad b=\frac{v(p)-v(-p)}2=\frac{Ap}{W_p},\qquad a=p\cdot b>0 .
$$

For two further independent basis directions completing $p$ to a basis, form $w=e-p(b\cdot e)/a$, rescale $w$ to length $|p|$ and choose $k=2p+w$. This construction makes $b\cdot w=0$, hence $p^TAw=0$. Both new momenta are within the ball, and together with $p$ they form a basis. Crucially,

$$
 p^T A k=2p^T A p>0,\qquad
 k^T A k=4p^T A p+w^T A w>p^T A p .
$$

For either new reading put $c=v(k)-d$, $B=k\cdot c$, $C=p\cdot c$. Symmetry gives $C W_k=2a W_p$. The ratio and absolute scale are

$$
 R=\frac{2a}{C}=\frac{W_k}{W_p}>1,\qquad
 W_p=\frac{R B-a}{R^2-1},\qquad m^2=W_p^2-W_p a.
$$

Indeed $W_p^2=m^2+W_p a$ and $W_k^2=m^2+W_k B$. Both preparations must give the same $W_p$. The three images $A p=W_p b$ and $A k=R W_p c$ for the two choices of $k$ determine the matrix by linear extension. Verify its symmetry, positivity, rest parameter and original readings. An indefinite fitted matrix is a failure.

[Four.determined](Four.lean) checks the scalar reconstruction, including strict separation. The choice of transverse vectors and angular inversion are derived here. [Recover](Recover.lean) also checks a fixed-direction alternative from two magnitudes. Along a unit vector $n$ with $q=n^T A n$, the signed radial offset $r$ satisfies $1/r^2=1/q+(m^2/q^2)/P^2$. This alternative needs no adaptive choice and uses more settings to recover all entries.

## 4 · Conditioning

The [simulation](recover.txt) uses 600 anisotropic cases with random rotations, rest parameters, drift and gain. It recovers all parameters to numerical error with exact input. A separate stress test puts relative noise of up to $10^{-7}$ on each positive coefficient. In one fixed example the median absolute error in the unit mass rises from about $8.3\times10^{-7}$ at initial momentum 0.30 to about 0.022 at 0.01. As the initial momentum shrinks, $R^2-1$ shrinks quadratically and the directional contrasts themselves become difficult to measure.

The design uses exact first-stage velocities to construct the two new momenta. With noise the orthogonality can fail. Use the actual measured cross ratio $R=(k\cdot b)/(p\cdot c)$ instead of substituting $2a/C$ in a general fit, and propagate uncertainties for the entire inference. The stress test intentionally retains the ideal formula to expose this sensitivity. It is not a confidence guarantee.

Finally, four preparations infer parameters **conditional on the functional form**. New directions, energies and detector arrangements must be held out to test the form itself. Agreement on these settings cannot establish it uniquely among all possible laws.
