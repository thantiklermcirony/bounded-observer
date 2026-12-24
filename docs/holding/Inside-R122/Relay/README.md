[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R122/Relay/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The message can arrive after the reply has become impossible

**Daniel John Murray · Bounded Observer R122 · 25 December 2026 · Research draft**

[Overview](../README.md) · [Action and force audit](Action.md) · [Echo inversion](Inverse.md) · [Numerical tests](../../../../papers/records-2026-12-25/Inside-R122/Relay/check.py) · [Certified bounds](../../../../papers/records-2026-12-25/Inside-R122/Relay/bounds.py) · [Lean](../../../../papers/records-2026-12-25/Inside-R122/Relay/Relay.lean)

A local source writes a sign. Another body reads the passing signal, keeps the sign and uses its own new memory to write a reply. If the second body's memory is disabled, the reply is blank. **There are solutions in which the receiver can read the sign but even an ideal light-speed acknowledgment of the source event can never return.** At a different carrier density all four operations finish. Simply increasing the available radiation eventually makes the exchange fail again.

This is an existence and optimization result for an explicit classical material model. The radiation and the bodies gravitate. Their internal labels are deliberately energy-degenerate. We pay for their carriers through the stress tensor and impose a bounded coupling per crossing. We assume the labels and the readout dynamics, including an initially prepared source. The quantum probability rule is not needed in this calculation.

## 1. A finite universe with local interactions

Take a flat expanding solution with three compact spatial coordinates, each of period 8 in calibrated initial length units. Write its metric as
$$
 ds^2=a^2(-d\eta^2+dx^2+dy^2+dz^2),\qquad a(0)=1 .
$$
No signal in the example can travel around the torus. There is a positive cosmological term, homogeneous pressureless material, and six null streams of equal density moving along the two directions of three orthogonal axes. In units $\kappa/3=1$, let the three present contributions to $H^2$ be $1,m,r$ respectively, with $H$ the ordinary proper-time Hubble rate. Initial material number density is one, particle mass $m$, and the initial energy of one radiation carrier is one. Thus each beam has number density $k=r/6$ initially. The streams together have vanishing net momentum and isotropic stress. For $s=1/a$ the constraint and available comoving travel length are
$$
 H^2=1+ms^3+rs^4,\qquad \frac{ds}{d\eta}=-H,\qquad
 L(r,m)=\int_0^1\frac{ds}{\sqrt{1+ms^3+rs^4}} .
$$
The entire comoving range available after preparation is less than one for $m,r>0$. Its endpoint is approached only at infinite proper time.

A body here is an independently addressable region of the material. The source spans $-a_0\le x\le0$ and the receiver spans $d\le x\le d+a_0$. The subscript in $a_0$ denotes a width, distinct from the scale factor $a(\eta)$. The construction first uses planar layers. The [action](Action.md) also admits compact transverse patches on an invariant set of initial data. Changing the locations or functions of the addressed patches leaves the material budget fixed. Increasing the entire radiation density changes the background. These are different interventions.

## 2. Local controls and speed limits

Every internal register is an angle with a conjugate momentum. A crossing writes the control angle $c$ into an initially blank target angle $q$. The interaction is proportional to

```math
 g\,f\sin c\,\sin p_q,\qquad 0\le f\le1 .
```

Here $p_q$ belongs to the target. The factor $f$ is a fixed function of material labels identifying the two crossing elements. It has no dependence on a distant state or on a clock outside the model. The complete equations include the conjugate reaction on the control. The control angle stays fixed during that operation. With $p_q=0$ and $c=\pm\pi/2$, the maximum angular writing rates are $g$ along the path of a null carrier and $kg$ along the path of a resting reader in conformal units. These follow by varying the same local action, with the beam's symplectic weight $k$ and dust's weight one.

A complete writing step in this protocol means rotation from zero to $\pm\pi/2$. It requires at least
$$
 a_0=\pi/(2g) \quad\hbox{of material width},\qquad
 b=\pi/(2kg)=6a_0/r \quad\hbox{of beam width}
$$
for writing a carrier and a resting memory respectively. The protocol below attains both bounds with rectangular gates. Rounded gates approach them from above. A partial angle may already carry information. The cost is for a full rotation with the stated control limits.

## 3. One complete round trip

Let the dust label be $X=x$ and the labels on right and left beams be $W_+=\eta-x$ and $W_-=\eta+x$. They are constant along their own material histories. Select an outgoing slice $I=[a_0,a_0+b]$ in $W_+$ and a returning slice $J=[j,j+b]$ in $W_-$, with
$$
 j=a_0+b+2(d+a_0).
$$
The right-going carriers are initially just behind the source. The left-going carriers are already travelling and have blank registers. The only couplings are the following four local crossings.

| Meeting | Control | Initially blank target | Labels that activate it |
|---|---|---|---|
| Source writes | Source sign | Right-going tag | Source and $I$ |
| Receiver stores | Right-going tag | Receiver memory | Receiver and $I$ |
| Receiver replies | Receiver memory | Left-going tag | Receiver and $J$ |
| Source checks | Left-going tag | Separate return memory | Source and $J$ |

For a label $W_+\in I$, the integrated source exposure is $a_0$ before the ray reaches the receiver. The right-going angle is then precisely the sign times $\pi/2$. For each receiver point the exposure to this complete signal lasts $b$, so every point has stored it by
$$
 t_B=d+2a_0+b .
$$
The earliest return carrier reaches the far face of the receiver at $j-(d+a_0)=t_B$. Every other receiver point has also finished writing by the time it acts as a control. Each left carrier receives the full sign, and the source's last point completes the confirmation at
$$
 t_A=j+b+a_0=2d+4a_0+2b=2t_B .
$$
Here $t_A,t_B$ are conformal times. The angle fields are thereafter advected unchanged. The reader did not simply reflect the first packet. With the second gate off, its memory stays at zero, the third gate imparts zero rotation, and the fourth memory stays blank. Turning off the third gate after successful storage also leaves the source blank. A missing reply by itself cannot identify the failed step.

These are finite spacetime regions. Each gate uses only its local incident registers. Both signs, both failure controls and completely blank runs have the same metric. Until the forward packet arrives the second body has identical local variables for the two signs. Its storage survives without continued signaling. The sign is present initially only on the source patch. The matched control pattern and blank carriers are common prior resources.

## 4. Sharp range in the stated protocol

Require the two complete writes through each layer, a packet that first enters the source at or after preparation, and a return packet that starts writing only after the far face has finished storing. For a rectangular source and receiver of lengths $a_S,a_B$, the outgoing start label must be at least $a_S$. With outgoing width $b_+$, the return start label must be at least $a_S+b_++2(d+a_B)$. The return tail of width $b_-$ must traverse the source too. Each length is at least $a_0$ and each beam width at least $b$. This proves the lower bound $2d+4a_0+2b$ and the construction realizes it. No universal lower bound for arbitrary coding strategies follows.

The full exchange therefore finishes at finite proper time exactly when

```math
 d<D(r)=\frac{L(r,m)-4a_0-12a_0/r}{2}.
```

Equality is an asymptote. In the same arrangement storage without confirmation needs only $d<2D(r)+2a_0+b$ since $t_B=d+2a_0+b$. More generally, for **any** luminal or slower method with source data first available at preparation and minimum gap $d$, if $2d\ge L$ even an immediate pointlike round trip is impossible. A prearranged prediction does not acknowledge a freely varied local sign.

**There is a unique globally best total radiation density.** Differentiate under the integral. Define

```math
 P(r)=-r^2 L'(r)=\int_0^1\frac{r^2s^4}{2(1+ms^3+rs^4)^{3/2}}\,ds,
 \qquad 2r^2D'(r)=12a_0-P(r).
```

For $s>0$ the integrand has positive derivative, proportional to $r s^4(4+4ms^3+rs^4)$. The function rises from zero to infinity, as is seen already on $1/2\le s\le1$. Hence $P(r)=12a_0$ gives the unique maximum. $D$ tends to minus infinity at zero and to $-2a_0$ at infinity by dominated convergence. Every positive attainable gap strictly below the maximum has a **bounded open interval** of working radiation densities. If gravity were held fixed while increasing the beam flux, this upper loss of range would be missed.

## 5. Numbers that separate the claims

Choose $m=1$, $g=50\pi$, $a_0=0.01$. The maximum lies near $r=2.12454$ with limiting gap $0.368196$. At $d=0.35$ the open interval runs approximately from $0.922162$ to $5.897286$. For the nominal rectangular construction,

| Radiation $r$ | Travel left $L$ | Complete storage $t_B$ | Complete reply $t_A$ | Outcome |
|---:|---:|---:|---:|---|
| 0.5 | 0.886588 | 0.490 | 0.980 | Storage fits, full reply misses the deadline |
| 2 | 0.836234 | 0.400 | 0.800 | Both finish |
| 12 | 0.695511 | 0.375 | 0.750 | Storage fits, even $2d=0.70$ is too long |
| 512 | 0.345120 | 0.370117 | 0.740234 | No signal can reach the near face after preparation |

At $r=12$ an observer with a working receiver and an observer with a disabled receiver can leave exactly the same history at the source. The receiver's later success cannot change that history. Both alternatives have material carriers with stress. The additional information has no extra stress in this engineered internal sector.

## 6. Finite margins

Use smooth masks whose integrated active widths are $a_0$ and $b$. Give the masks support widths at most $(1+\epsilon)$ times those quantities and nest each subsequent integration inside the fully written plateau of its control. For instance use a smooth spatial source bump of integral $a_0$, a smooth incoming packet of integral $b$ inside the outgoing write plateau, a smooth receiver bump of integral $a_0$ inside the store plateau, and a smooth returning packet of integral $b$ inside the reply plateau. The final read plateau can span the source core. Such masks exist by smoothing slightly narrower boxes with a unit-integral compact mollifier. Use the outer widths to schedule meetings, including the first entry and final tail, so $t_A$ increases by at most $\epsilon(4a_0+2b)$. Arbitrarily close schedules are smooth for any strict inequality.

There is also a finite tolerance for preparation errors in the planar solution. Suppose every target begins with angle and momentum of magnitude at most 0.01 and each integrated area has at most 1% relative error. The source angle is within 0.01 of its ideal value. Throughout a single write the target momentum is constant, even if it will later become a control. For input angle error $e\le0.03$ the output angle error is bounded by

```math
 0.01+\frac{\pi}{2}\left(0.01+
 1.01\,\frac{e^2+0.01^2}{2}\right)<0.03 .
```

This follows from $1-\cos z\le z^2/2$ and positive averaging. Induction covers all four writes. For this estimate allow the indicated calibration error in the integrated gate, separate from the sharp nominal speed budget. With angular separation close to $\pi$, the sign is robust to these preparation errors. This is not a nonlinear stability theorem for arbitrary perturbations of the cosmology.

[Reproduce the calculation](../../../../papers/records-2026-12-25/Inside-R122/Relay/check.txt) · [Integer enclosures](../../../../papers/records-2026-12-25/Inside-R122/Relay/bounds.txt) · [Selected scalar implications](../../../../papers/records-2026-12-25/Inside-R122/Relay/Relay-log.txt)

The setup is an explicit example of causal delivery and a counterexample to guaranteed feedback. It assumes cold streams, a supplied positive cosmological term, prepared degenerate registers and a chosen local interaction. It does not derive these from bounded observation. Nor does it give an optimum photon budget in our universe, a cost of erasure, or a proof of conscious awareness.
