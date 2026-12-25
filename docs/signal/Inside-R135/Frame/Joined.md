[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Frame/Joined.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A single implication from moving frames to the energy zero

**R135 · Guide to Frame.joined**

[Source](../../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame.lean) · [Lean log](../../../../papers/signal-2026-12-25/Inside-R135/Frame/Frame-log.txt) · [Worked universe](../../../../papers/signal-2026-12-25/Inside-R135/Frame/witness.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R135/Frame/witness.txt) · [Frame assumptions](README.md) · [Quantum and gravity limits](../Charge/README.md)

A change in the number of objects can expose an offset paid once per object. It cannot expose a charge that has followed the material into the new object. This is why a second kind of observation is worth considering.

## The theorem

Use common units with the beam speed set to one. For every species $s$ in a finite list apply the same directional calibration model to one measured nonzero motion and its reflection. Each species has positive inferred scale $M_s=K_s/(T_s-1)$ from that motion. Let $m_s$ be the still unknown rest energy and $\mu_s=m_s-M_s$. This sign for the offset is the negative of $d$ in the [molecular model](../Evidence/README.md). A shift in $m_s$ is invisible to fixed-species differences.

Here are the extra observations and physical assumptions.

1. Every anchor passes the rest-energy reciprocity check, has $T_s>1$, nonzero $X_s$, positive $K_s$ and unit product of the two directional gains. The motion conclusions are made only for rows passing reciprocity with the reference and those two anchors.
2. One complete conversion has signed body counts $\nu_s$ with a nonzero mechanical rest contrast $Q=\sum_s\nu_s M_s$. All disputed offsets in the process are included. All carriers, binding and radiation contribute to conservation. The offset-free signed totals of the **whole process** are $E,P$. They need not equal the matter-only contrast $Q$.
3. Energy and momentum balance in the reference lab. A second moving lab measures momentum balance with the common linear transfer rule for all of these participants. Thus $E+\sum_s\nu_s\mu_s=0$, $P=0$ and $TP-XE=0$ with $X\ne0$.
4. Matched weak-field tests give one common acceleration $g$. Assume the same source factor $G\ne0$ and that the force couples to **the disputed rest energy**, with inertia $M_s$. In these units $Gm_s=gM_s$. The number $G$ here names a common field factor, not Newton's constant.

Then the **same theorem** returns $m_s=M_s$ for every species and, for every checked motion of each species,

$$
K=m_s(T-1),\quad P=m_s X,\quad T^2-X^2=1,\quad
(m_s+K)^2-P^2=m_s^2,\quad (m_s+K)T-PX=m_s .
$$

The mechanism is short. Momentum balance in the two labs forces $E=0$. The surviving shifts obey $\sum\nu_s\mu_s=0$. Equal fall with the stated coupling makes every $\mu_s$ the same fraction of $M_s$. Multiply the conversion equation by the field factor. The result is $(g-G)Q=0$. The nonzero contrast forces the fraction to vanish. The Lean proof takes the balance equations as measurements or hypotheses. It does not derive the interaction or prove the existence of such a reaction in every system.

## Can the premises coexist?

[The example](../../../../papers/signal-2026-12-25/Inside-R135/Frame/witness.py) uses two stationary particles of scale 10, one product of scale 19, and two opposite outgoing rays of energy 1/2 each. The signed material contrast is 1. The mechanical energy balance including both rays is zero. The complete totals agree in seven frames. This is an algebraic witness. It provides no microscopic transition amplitude. The model has no missing source of momentum.

Change the two rest energies by $t$ and $2t$. The conversion and all motion differences still agree. With force proportional to the disputed rest energies the two accelerations differ when $t\ne0$. With force proportional to $M_s$ they agree for every $t$. If the product has scale 20 and no energy is released, even the proposed rest-energy coupling leaves the ambiguity. A real constraint needs independently measured forces, momenta and energy changes.

## Precision

Suppose $|\sum\nu_s\mu_s|\le e$ from the [two-frame budget](README.md). A fall comparison with its stated force law bounds $|m_s/M_s-z|\le f_s$ for a common unknown $z$. Then

$$
|m_j/M_j-1|\le f_j+\frac{e+\sum_s|\nu_s|M_s f_s}{|Q|}.
$$

This follows by inserting $m_s/M_s=z+\epsilon_s$ and applying the triangle inequality. The test script checks 27 combinations. When the binding contrast is tiny, force and calibration errors can overwhelm it. The absolute-error statement about $f_s$ needs a calibrated scale or a separate bound on $z$. Relative acceleration data alone give relative ratios. [Charge](../Charge/README.md) develops that case. No such joint laboratory inference is claimed here.

The answer changes if the field cannot see the charge. This remaining physical question is distinct from proving a differential equation for gravity. In a theory with an arbitrary force law or an uncalibrated field response, this theorem does not close the energy zero.
