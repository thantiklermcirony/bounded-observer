# How a finite system reads its own record

**Daniel John Murray · Bounded Observer · R476 · 31 December 2026 · Research draft**

[Guide](README.md) · [Try the two displays](Inside.html) · [Counting the clock](Clock.md) · [Which comparisons are possible?](Resources.md)

## Abstract

A record can survive in a relation between two cells even when reading their individual labels tells almost nothing. In [R475](../Draft-R475/Main.md) we supplied an entangled detector and a joint comparison at the end. Here all the stationary signs start in a product state. A finite device builds the comparison into its motion and puts the same answer on two signs. With 36,261 ticks per call [both displays are correct with probability above 99.1%](Visible.md) for either input. One tick more or less on each call takes both inputs below 78%. At the chosen time the probability of both signs being right **and** of restoring the detector, four reader probes, source and mirror, with the writer back in a protected region, exceeds 97.5% for either input. At a much later setting it exceeds 99.8%. Every failure counts.

The construction uses extra paths and a clock. We also give a [two-encounter calculation](Twice.md) on the original ring, a [short read](Small.md) of the earlier record and a [general obstruction](Sectors.md) to reading a phase without a suitable reference. These are results about a stipulated finite quantum dynamics.

## 1. The experiment

Imagine making a comparison twice, once before a signal travels and once after it returns. Flip both displays whenever the comparison gives the positive result. Two identical answers cancel. A changed answer leaves both displays flipped. In this calculation keeping the first comparison coherent is essential to the recovery argument. There is no separate measurement between the two calls.

Use the [R474 tick](../Draft-R474/Main.md) $W=(I-iR)(I+iS)/2$, in its phase convention. Supply the following registers.

* **Writer.** Take [the exact R475 packet and pair geometry](../Draft-R475/Finite.md) on 2,597 cyclic positions with the same spin and route modes. At positions 1280 through 1284 place $a,b,0,\sigma,0$, then 32 positive mirror cells. All other cells are blank. The source is a definite unknown $\sigma=\pm1$. Here $a,b$ start at $+,-$. Use $T_1=T_2=I$. The rightward $T_3$ negates the departure sign, its inverse negates on arrival, and $T_4$ multiplies by $\exp(i\mu s_z)$ with $\cos\mu=2/3$ and $0<\mu<\pi/2$. The writer runs for 16,384 ticks.
* **Readers.** Add two ordinary pointer signs $c,d$, initially $+,+$. For each call on pointer $j$ use a distinct prepared carrier with vertex zero, route $v_0=(2,1,1,1,1)^t/\sqrt8$ and spin $\chi=+1$. Use [three parallel bonds](Loop.md) with $T_1=X_zX_a,T_2=X_zX_b,T_3=X_zX_j,T_4=I$. Here $X$ exchanges the basis labels of the named register. Each call lasts $t$ ticks. All inactive carriers are parked. The pointers are never reset between calls.
* **Order.** Call $c$ then $d$, run the writer, then call $c$ and $d$ again. Four carriers are supplied in advance. A [finite cyclic clock](Clock.md) can perform the schedule without learning the input. No probe is reset during the run.

These are specified couplings. To view the shared signs as bonds, identify the two outer endpoints of the consecutive writer bonds as one vertex, with two distinct writer modes there. The inner endpoint is the other vertex. The two writer modes keep the cyclic routing, while the private reader routes see parallel bonds. This changes the graph available to the readers. An unchanged one-dimensional chain has a [different restriction](Sectors.md).

**Test.** Ask whether the pointers are both $\sigma$. For a stronger joint event also require $a,b=+,-$, the unchanged source and mirror, the writer at a position in $129,\ldots,1150$ on the restored branch, and all four reader carriers back in their launch states. These conditions can be tested together at the end. In particular, projection onto a launch state is a way of lower bounding the probability, never a condition on trials admitted to the sample. The writer need not recover its original packet shape.

## 2. Why two comparisons work

Let $Q=X_aX_b$, $\Pi_\pm=(I\pm Q)/2$ and
$$
 \Psi_\pm=(|+-\rangle\pm|-+\rangle)/\sqrt2,\qquad
 \Phi_\pm=(|++\rangle\pm|--\rangle)/\sqrt2 .
$$
The ideal loop operation on $j$ is $F_j=\Pi_- -X_aX_j\Pi_+$. Its product satisfies
$$
 F_dF_c=\Pi_-+X_c X_d\Pi_+ .
$$
The pair is unchanged on either parity branch. The first two ideal calls turn the ready signs into
$$
 (\Psi_-|++\rangle+\Psi_+|--\rangle)/\sqrt2.
$$
The writer can preserve or exchange these parities. The second two calls record the change and bring the branches together. Measuring the first comparison would remove coherence between them.

To quantify the statement let $w_{xy}$ be the returning carrier vector for initial pair $xy$, restricted to the guarded left interval and restored source and mirror. Dependence on $\sigma$ is suppressed. On that interval the first sheet has the original signs. The second sheet reverses the source, so it is excluded. The restricted writer is diagonal in the initial sign basis with vector entries $w_{xy}$. Put
$$
 A=(w_{+-}+w_{-+})/2,\quad D=(w_{+-}-w_{-+})/2,\qquad
 A'=(w_{++}+w_{--})/2,\quad D'=(w_{++}-w_{--})/2 .
$$
In the ordered $\Psi_+,\Psi_-$ pair the writer has diagonal $A$ and off-diagonal $D$. The corresponding entries on $\Phi_+,\Phi_-$ are $A',D'$. In particular $`\|A\|^2+\|D\|^2\le1`$ and $`\|A'\|\le1`$. For the ideal loops the restored detector gives output vectors $A$ for two positive pointers and $D$ for two negative pointers. The [earlier integer calculation](writer.txt) supplies

```math
 \|A\|^2>B_+=0.99877666\quad(\sigma=+1),\qquad
 \|D\|^2>B_-=0.99801183\quad(\sigma=-1).
```

We have used the older singlet result to determine coefficients of a linear map. No singlet is installed in this device.

## 3. Four finite calls

In the common flip basis of the [loop calculation](Loop.md), count $m$ negative transports among the three bonds. Write $x_m=(4+m)/8=\cos\theta_m$. The amplitude of returning to the prepared route in that sector is

```math
 z_m=\cos(t\theta_m)+i\,\frac{m-4}{8}\frac{\sin(t\theta_m)}{\sin\theta_m}.
```

Projecting the vertex onto zero averages the two opposite position flip eigenvalues. Hence with
$$
 p=(z_0+z_3)/2,\quad q=(z_1+z_2)/2,\quad u=(q+p)/2,\quad v=(q-p)/2
$$
the projected call is $K_j=q\Pi_-+(u-v X_aX_j)\Pi_+$. The target values are $q=v=1,u=0$. Each probe is unused outside its own call, so its final projection can be commuted back to the end of that call.

Apply these two projected calls on each side of the writer. Using $X_a\Psi_+=\Phi_+$ gives the two exact vector amplitudes for a restored detector

```math
 \begin{aligned}
 Y_{++}&=\tfrac12(q^4+u^4+v^4)A+(uq)^2D+(uv)^2A',\\
 Y_{--}&=(qv)^2D+(uv)^2(A+A').
 \end{aligned}
```

[Pointer.lean](Pointer.lean) expands these expressions coordinate by coordinate. Its ready and recovery maps omit the two factors of $1/\sqrt2$, so the formal identities give twice these amplitudes. [A direct matrix calculation](audit.py) checks both vectors for two sources and six times.

With $`[z]_+=\max(z,0)`$ the reverse triangle inequality gives the lower bounds

```math
 \begin{aligned}
 P_+&\ge\left[\tfrac12|q^4+u^4+v^4|\sqrt{B_+}-|uq|^2\sqrt{1-B_+}-|uv|^2\right]_+^2,\\
 P_-&\ge\left[|qv|^2\sqrt{B_-}-|uv|^2(1+\sqrt{1-B_-})\right]_+^2 .
 \end{aligned}
```

These are separate guarantees for the two possible sources. There is no average over inputs.

## 4. Reproducible bounds

| Ticks per call | Total serial ticks | Positive source | Negative source |
|---:|---:|---:|---:|
| 765 | 19,444 | 0.853006118 | 0.854091180 |
| 24,816 | 115,648 | 0.970386215 | 0.971316216 |
| 36,261 | 161,428 | 0.975328497 | 0.975752040 |
| 158,124 | 648,880 | 0.982432034 | 0.982886992 |
| 1,782,816 | 7,147,648 | 0.991166591 | 0.990947124 |
| 5,154,063 | 20,632,636 | 0.997595313 | 0.996831473 |
| 4,488,951,669 | 17,955,823,060 | 0.998771195 | 0.998006739 |

The entries are truncated lower bounds for the **joint** event. The times were selected by search. There is no optimality claim. [The full table](complete.txt) retains the adjacent times. For $C_j=\cos(j\theta)$ the identities $C_{2j}=2C_j^2-1$ and $C_{2j+1}=2C_j C_{j+1}-x$ give [integer enclosures](gate.py) on a grid of spacing $2^{-192}$. Use $(C_{t-1}-xC_t)/(1-x^2)$ for the sine ratio. [Rational intervals](complete.py) enclose the remaining operations, including square roots by integer comparisons.

A second, coarser check uses $\delta^2=2(1-\min_m s_m C_t(x_m))$, where $s=(-1,1,1,-1)$. The squared distance of an actual call from its ideal output on a fresh probe is bounded by $\delta^2$ by the real part of their overlap. Telescoping the four calls and projecting onto failure gives $P_\sigma\ge 1-(\sqrt{1-B_\sigma}+4\delta)^2$ when positive. [Results](gate.txt) include several long waits.

### Timing failure on the visible signs

A low lower bound alone cannot demonstrate a failure. We therefore calculated [two-sided bounds](Visible.md) on the probability a reader would actually see **two correct signs**, keeping all probe and writer outcomes. The [unprojected floating-point replay](audit.txt) provides a separate numerical check.

| Ticks on each call | Positive source | Negative source |
|---:|---:|---:|
| 36,260 | 0.603455649 to 0.603479978 | 0.721482811 to 0.721507140 |
| 36,261 | 0.991051430 to 0.991075759 | 0.992517218 to 0.992541547 |
| 36,262 | 0.671304843 to 0.671329173 | 0.772635911 to 0.772660240 |

The perturbation changes the duration of **each** of four calls by the same one tick. It leaves the writer duration fixed. This is a reproducible timing test of a programmed model. A different timing error or free evolution after the read is a different experiment.

## 5. What this establishes

The model can generate the needed entanglement internally and leave two readable copies of a basis sign. The earlier blindness result concerned a snapshot with a different set of accessible operations. A new path and coherent preparation change that question. The [reference calculation](Resources.md) measures one consequence of choosing those paths in advance.

The model still assumes quantum evolution, a particular graph, prepared wave and probes, known routing, a clock and a final read in a named basis. The display can be held for a specified finite time by additional clock settings. No process here explains the birth of the apparatus, selects the physical law of nature, or identifies a felt experience.
