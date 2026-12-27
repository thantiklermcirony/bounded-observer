# A clock, two turns and a local memory in one spacetime

**Daniel John Murray · The Bounded Observer · R239 · Analytical manuscript for review**

[Overview](README.md) · [Transport and gravity](Rigidity.md) · [Test the receiver](index.html) · [Replay](turns.py)

## 1 · The experiment

Two separated senders each launch a localized turn of a circle-valued field. A mark can turn clockwise or counterclockwise. One material station has to say whether the two turns agree. Its clock, both signals and the station itself supply stress in the **same** Einstein equations. The answer must reach a local memory by propagation and remain there after the waves leave.

Use the scalar target derived under the transmission requirement in [Rigidity](Rigidity.md), with two angular identifications added. Write $\theta_s=\theta_s(t-sz)$ with the derivative of each lift supported in a pulse, $\Delta\theta_s=2\pi m_s$ and $m_s=\pm1$. At $t=1$ put one pulse on each side of $z=0$ with both moving inward. The data at the receiver agree for all four cases. No lift is available to the device. It couples to the local differential $d\theta_s$, well defined on the circle.

The two signals cost stress proportional to their squared angular speeds. Each finishes at its original angular value. A last photograph misses the answer. A physical object that evolved through both passages can keep it.

## 2 · The apparatus is matter

Use a future timelike vector density $j^a$ of weight one, an independent potential $\phi$, and a complex internal amplitude $Z$ per fluid element. Set $J=j/\sqrt{-g}=nU$ with $U^2=1$. In addition to gravity and the three scalars take the action density

```math
 \mathcal L_d=j^a\left[\partial_a\phi+
 \frac{i}{2}(Z^\dagger\partial_a Z-\partial_a Z^\dagger Z)
 - Z^\dagger \mathcal A_a Z\right]
 - e\,\frac{g_{ab}j^a j^b}{\sqrt{-g}},\qquad e>0 .
```

This is a particular first-order fluid with an internal state. The free internal levels are exactly degenerate. Fix $`\|Z\|=1`$ initially. In units of action one, use

```math
 \mathcal A = a G(d\theta_++d\theta_-)+Q\,d b(y).
```

Here $G$ acts by $\sigma_z$ on the first of two internal two-state factors. Let $S=(|01\rangle-|10\rangle)/\sqrt 2$ and $T=GS=(|01\rangle+|10\rangle)/\sqrt 2$. A third factor is a flag, initially in state 0. On the pair and flag set $Q=(1-|S\rangle\langle S|)\otimes\sigma_y$ with the usual complex Pauli matrix. Write identities on spectator factors implicitly. Prepare $Z=S\otimes|0\rangle$ throughout the material. The internal labels can also be regarded as fixed levels of a classical complex amplitude. No physical spin particles have been derived.

The smooth function $b(y)$ is zero below a chosen clock reading and rises once to $\pi/2$. The scalar field $y$ is dynamical. The action contains no prescribed function of spacetime position. Its prepared solution $y=\log t$ supplies a monotone clock. Choose the onset after both passages at the station, or over a finite slab of stations for a bounded range of arrival times. This requires a deadline. No synchronized external action at that deadline is needed.

The benefit of this choice is that the comparison and the copying operation can both be included in the variation. The two generators do not commute on the working subspace. A premature copy is a real error.

## 3 · Check the full variation

Variation of $\phi$ gives $\partial_a j^a=0$. Varying $Z^\dagger$ gives $i j^a\partial_a Z=j^a\mathcal A_a Z$ and preserves the norm. Variation of $j$ equates the square bracket to $2enU_a$. Metric variation gives

$$
 T^d_{ab}=e n^2(2U_aU_b-g_{ab}) .
$$

The whole first term is independent of the metric at fixed density and internal fields. In particular the medium has pressure and density $en^2$. Its internal rotations have no additional metric stress in this specific model.

One must still check the scalar source and the fluid motion. The real linear subspace

$$
 Z=S\otimes v-iT\otimes w,\qquad v,w\in\mathbb R^2
$$

is preserved by both infinitesimal evolutions. In real notation, along a material path the signal rotates $(v,w)$ according to $`dv=-w\,d\alpha,\ dw=v\,d\alpha`$ with $d\alpha=a(d\theta_++d\theta_-)$. The clock rotates $w$ by $db$ in its own plane and leaves $v$ unchanged. Thus identically

$$
 Z^\dagger G Z=Z^\dagger Q Z=0,\qquad Z^\dagger dZ=v\cdot dv+w\cdot dw=0 .
$$

The last equality follows from unit norm for spatial as well as temporal derivatives. These identities hold even where a copy overlaps a passing wave. Varying a signal would give a source proportional to $\partial_a(j^a Z^\dagger GZ)$, and varying $y$ gives $b'(y)\partial_a(j^a Z^\dagger QZ)$. Both vanish. This is a special preparation. Dropping the sources before variation for arbitrary states would give an invalid argument.

Now set $j^a=(1,0,0,0)$ in the coordinates of the metric, $\phi=2e\log t$, $U=e^{-\sigma}\partial_t$ and $n=e^{-\sigma}/t$. The density is conserved and $`2enU^\flat=2e\,dt/t=d\phi`$. This checks the current variation even where $\sigma_z\ne0$. The trace-reversed stress is $`2e\,dt^2/t^2`$ as used in [the Einstein solution](Rigidity.md). This constructs an exact classical solution of the combined action, including the read operation throughout the medium. It establishes neither stability under arbitrary perturbations nor global existence for arbitrary initial states.

## 4 · The answer at one event

Before the copying window the sole relevant integral at the station is $\alpha=a\int(d\theta_++d\theta_-)$. No clock precision within the overlap of these signals is needed. After both turns and the copy, the local state and flag population are

```math
 Z_f=\cos\alpha\,S\otimes|0\rangle-i\sin\alpha\,T\otimes|1\rangle,\qquad
 p_1=\sin^2\alpha,\qquad \alpha=2\pi a(m_++m_-).
```

Opposite turns give zero for any common gain. Like turns give one precisely when $a=(2k+1)/8$ for an integer $k$. Use $a=1/8$. Then $p_1=(1+m_+m_-)/2$. Reversing both turns preserves the bit. Changing the common internal axis rotates the triplet basis and leaves the singlet test intact if both senders use the same generator. Two independent uncalibrated axes would be another instrument.

After the copy, $G$ acts on the pair alone. It commutes with the flag projector, so further waves, even later passages around a periodic space, cannot change the flag population. The ideal memory lasts as long as this solution and action apply. No decoherence model or cost of resetting it has been derived.

The device does not need a distant sample of a spatial integral. At every material point the record at an event uses only its own timelike history and the two incoming null signals. Before one signal arrives that history is independent of its sign. With equal independent priors no estimator from this history can then beat one half on agreement. The prescribed read window is after both complete turns. If the entire copy finishes between the first and second turns, the flag instead reads one half for both hypotheses.

## 5 · Why a quarter rotation keeps returning

On the input circles before copying, transport is locally removable by changing internal basis. The removal would have to be single valued around each circle. A closed turn acts by $U=\exp(-2\pi i aG)$ and its inverse for a reversed turn. At the stated gain neither is a scalar on the active pair. The remaining operation around a loop is called holonomy. The noncommuting copy reads it. The clock and interaction axes define an internal convention, and any change of basis must transform the copy and final effect too.

There is a small converse independent of the fluid construction. Suppose the two inputs use the same two-level unitary $U$ on one half of a normalized singlet, with reversed turns using $U^{-1}$. Opposite signs return the singlet. Perfect deterministic distinction requires the two like-sign outputs to be orthogonal to it. The reduced state on one half is $I/2$, hence the condition is $\mathrm{tr}(U^2)=0$ and its complex conjugate. Equivalently the ratio of the two eigenvalues of $U$ is $+i$ or $-i$. This is a projective order-four operation. A singlet test then suffices. For general phase gap $\gamma$ the error on an equal mixture of like and opposite signs for this test is $\cos^2\gamma/2$. The number four also appears in the [static array](Network.md). Both devices process an additive signed input. This explains the common arithmetic without identifying their material laws.

A distinct physical assumption would erase it. If the angular channel is replaced by a contractible field domain and the connection extends smoothly and flatly across the contraction, all the corresponding loop operations are identities. A continuous real lift restricted to return to the same real value also gives zero integrated signal. The compact identifications and a nontrivial coupling are separate choices beyond the local curvature theorem.

For separate accumulated angles $m_s(\pi/4+\epsilon_s)$ the exact error on either sign pair is $\sin^2(m_+\epsilon_++m_-\epsilon_-)$. It is at most $(|\epsilon_+|+|\epsilon_-|)^2$. A common relative gain error of 5% gives about 0.616% error for like turns and zero for opposite turns. Arbitrary changes of speed and shape that preserve the two windings and finish before the copy give zero ideal error. A change in winding, a failed copy or a changed axis need not be small.

## 6 · What is quantum here?

The first-order internal equation on the given classical solution is also a finite-dimensional unitary evolution. Treating the internal factors at one site as a quantum system with the usual measurement rule gives the flag probabilities above. Its final two alternatives are orthogonal. The preparation, exact degeneracy, use of a local flag basis and the unitary law are inputs. The coupled spacetime and field solution uses classical amplitudes and their currents. It does not quantize local geometry, impose the operator constraints of quantum gravity, show the absence of stress fluctuations or realize the R238 delocalized charge as these new circle pulses.

The exact stress independence depends on a first-order coupling and the invariant real sector. It is meaningful that the algebra remains consistent with the field equations. It would be an additional physical claim to assign this medium to nature. No observed particle, clock or biological system has been identified with it.

For background on variational fluids see [Brown](https://arxiv.org/abs/gr-qc/9304026). For distinct physical settings with loop-dependent phases see [Aharonov and Bohm](https://journals.aps.org/pr/abstract/10.1103/PhysRev.115.485) and [Zanardi and Rasetti](https://arxiv.org/abs/quant-ph/9904011). Here the path lies in matter field space and the finite rotation follows directly from an assumed derivative interaction. There is no adiabatic approximation.

[Run the numerical examples](turns.txt) · [Compare the alternative clock](Control.md) · [Check the timing assumption](Delay.md)
