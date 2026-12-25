# A strong clock reading must pay a second detector

**Daniel John Murray · The Bounded Observer · R190 · Conditional work test**

[Guide](README.md) · [Exact margins and finite contacts](work.py)

Prepare the same apparatus on fresh runs. In one group read the R189 bit. In the other give the apparatus a route to charge a small battery. The route acts only on the second matter label. It uses the same clock and the same incident energy window.

| Condition on the incident ensemble | Probability of charging the battery |
|---|---:|
| Energy allowance at or below the R189 base cap | Exactly zero |
| R189 memory flips with probability at least 0.955 | Above 0.07 |
| Specified density input with plus weight above 0.99998 | Above 0.14 |
| Ideal ring input and its larger-budget positive copy | About 0.1923 in the finite calculation |

**The proposed target itself fails a calibration that successfully enforces the low cap.** A measured release can falsify the cap. Absence of a release alone cannot establish a global floor. The prediction concerns a specified stationary apparatus with calibrated outgoing channels. No charging experiment is reported.

## 1. What the energy row actually says

Let $h$ be any self-adjoint clock operator, $E$ an energy reference, $U$ unitary and $m_0,m_1$ constants. A setting bit chooses $t=0,1/2$. In each setting the two matter labels have operator

```math
 G_t=(h-E)I+
 \begin{pmatrix}m_0&U\\ U^\dagger&m_1\end{pmatrix}+tQ,\quad
 Q=I-F,\qquad F=\frac15
 \begin{pmatrix}4I&2U\\2U^\dagger&I\end{pmatrix}.
```

The claim covers both signs of kinetic energy. The ring has $m_0=3/4$, $m_1=3$. A positive clock with floor zero has base cap $E=m_1+3/4$. For the negative kinetic constraint use $E=0$ and include the full negative term in $h$.

Take a unit incoming amplitude $w=(w_0,w_1)$ in the spectral window $[-\epsilon,\epsilon]$ of the two blocks together, $\epsilon=1/4096$. Write $w_i=(u_i,v_i)$, $a_i=U^\dagger u_i$, $Z=E-h-m_1$, $b_t=1-2t/5$. The second row has residual

```math
 e_i=b_t a_i-(Z-4t/5)v_i,\qquad \sum_i\|e_i\|^2\le\epsilon^2 .
```

At exact zero and $t=0$ alone this reduces to $a=Zv$. The normalized spectral measure $d\nu=(1+z^2)d\langle v,P_Z(z)v\rangle$ then gives

```math
 \langle F\rangle=\int \frac{(2z+1)^2}{5(1+z^2)}\,d\nu(z).
```

The integrand is precisely the R189 budget curve. However, $\nu$ includes the *rotated* upper component $U^\dagger u$. Physically rotating it can require work and even change its energy domain. In the perfect ring state the rotation takes the upper momentum $-1$ to $-2$, lowering the negative kinetic term by $15/4$. The detector below never performs this rotation. It tests the unchanged lower component.

## 2. A finite band of releasable energy

Write $`s=\tfrac12+\mathrm{Re}\,\langle w_0,w_1\rangle`$ for the plus probability and $`f=\sum_i\|Fw_i\|^2`$. The difference of the two setting equations gives

```math
 \tfrac12|\langle Qw_0,Qw_1\rangle|
 \le \|w_0\|\|G_{1/2}w_1\|+\|w_1\|\|G_0 w_0\|\le\epsilon.
```

Therefore $s\le1/2+f/2+2\epsilon$. The matter projection also gives

```math
 5f-4=\sum_i(4\mathrm{Re}\,\langle a_i,v_i\rangle-3\|v_i\|^2).
```

Split both components on the spectrum of $Z$ at $7/8$. On the low part $(z-4t/5)/b_t\le7/8$. The contribution to this sum is at most half the low $v$ weight plus $5\epsilon$, by the residual bound and $b_t\ge4/5$. On the high part use $`4\mathrm{Re}\,\langle a,v\rangle\le 2\gamma\|a\|^2+2\|v\|^2/\gamma`$. For $1/4\le\gamma<1/2$ the term $2\gamma$ covers the low coefficient $1/2$. With $r$ the high $v$ weight we obtain

$$
 10s-9-25\epsilon\le2\gamma+(2/\gamma-2\gamma-3)r .
$$

The row gives $`\big(\sum_i\|Zv_i\|^2\big)^{1/2}\le1+\epsilon`$ since $b_t^2+(4t/5)^2\le1$. Thus the part above 8 weighs at most $(1+\epsilon)^2/64$. The usable weight $R$ obeys

```math
 \boxed{\quad R=\sum_i\|1_{(7/8,8]}(Z)v_i\|^2
 \ge\frac{10s-9-25\epsilon-2\gamma}{2/\gamma-2\gamma-3}
       -\frac{(1+\epsilon)^2}{64}.\quad} \tag{1}
```

No upper bound on hidden energies entered this estimate. It also holds for ensemble means because the right side is affine in $s$.

## 3. Read the transfer through a positive contact

Add a third matter label with the same $h$ and load $m_1$, decoupled in free propagation. Its detuning is $-Z$. There is no incoming amplitude there. A head on $y\ge0$ has kinetic term $-\partial_y^2$ and fixed contact

$$
 \psi'(0)=L\psi(0),\quad L=\ell_0 I+(\ell_1-\ell_0)D,\quad
 \ell_0=16/5,\quad\ell_1=320 .
$$

Choose either of two experiments before launch.

* **Release.** In each setting $D$ projects onto $(0,q,-q)/\sqrt2$ for arbitrary clock vector $q$. This couples the second and third labels, acting identically on all hidden channels.
* **Memory.** Leave the third label unused. Couple the plus bit to a blank degenerate memory by $D=|+\rangle\langle+|\otimes(I-X_{\rm mem})/2$, with identities on the other factors. $X_{\rm mem}$ flips the binary memory.

Use the same blank memory in both experiments. The positive wall is independent of $h$. Let $G$ denote the internal detuning including the third label. The bare $h$ and the head with this wall act on separate factors. Their strongly commuting sum is self-adjoint, and the remaining load is bounded. At total energy $E+\kappa^2$ choose $1024\le\kappa^2\le1024+1/32$. The kinetic energy of a component with detuning $z'$ is $\kappa^2-z'$. As in R189 a spread of internal energies requires a correlated incoming head.

For completeness define $k=(\kappa^2-G)^{1/2}$ with the nonnegative real or positive imaginary root, and $`J=(\mathrm{Re}\,k/\kappa)^{1/2}`$. The boundary equation for the outgoing amplitude $v_{\rm out}$ is

$$
 (L-ik)v_{\rm out}=-(L+ik)w .
$$

Here $w$ includes blank factors. Both $L-ik$ and its adjoint have real part at least $\ell_0$, hence closed range and a bounded inverse on the whole space by the adjoint kernel test. The imaginary boundary form gives $`\|Jv_{\rm out}\|=\|Jw\|`$. Probabilities are velocity-weighted squared amplitudes divided by this common squared norm.

Set $r_j=-(\ell_j+i\kappa)/(\ell_j-i\kappa)$, $d=|r_1-r_0|/2$, $`v_*=[r_0 I+(r_1-r_0)D]w`$. Direct substitution gives $`0.98<d\le99/101`$. For $`c=\|[G,D]\|`$, $`\|Gv_*\|\le2c+\epsilon`$. Both contacts preserve the internal domain. In the release case the squared commutator norm in each block is $b_t^2/2+(4t/5)^2/4\le1/2$, obtained by applying $(I-D)GD$ to the antisymmetric pair. For memory it is at most $1/16$ since the only term changing the plus bit is the controlled $Q/2$.

The scalar estimates $|k-\kappa|\le |G|/\kappa$ and $|J-1|\le |G|/\kappa^2$ hold in the spectral representation, including closed channels. The residual of $`v_*`$ in the boundary equation has norm at most $A=(2c+2\epsilon)/\kappa$. The real and negative imaginary parts of the error equation give $`\|v_{\rm out}-v_*\|\le A/\ell_0`$ and $`\|J(v_{\rm out}-v_*)\|^2\le A^2/(\kappa\ell_0)`$. Hence

```math
 \|Jv_{\rm out}-v_*\|\le A/\sqrt{\kappa\ell_0}+(2c+\epsilon)/\kappa^2 .
```

This is below 0.006 for release and 0.0021 for memory. Also $`|\|Jw\|-1|<10^{-6}`$. These are stationary flux estimates. The contact supplies no timed gate or kinetic kick on the clock coordinate.

## 4. Store one half unit

On the third outgoing label accept kinetic energies in $[1024+13/16,1024+8+1/16]$. This includes all of $(7/8,8]$ in $Z$ for every incident energy allowed above. A two-level battery of gap $1/2$ starts empty. In energy-normalized outgoing coordinates exchange $|K,0\rangle$ and $|K-1/2,1\rangle$ for every accepted $K$, and act identically elsewhere. This is a unitary commuting with the sum of free head and battery energies. It assumes an energy-selective output instrument. An exact finite-duration implementation of the sharp band is not supplied.

On a charged run the remaining head energy exceeds **every** allowed incident kinetic energy. All other runs count as zero. If $E-\inf\sigma(h)\le m_1+3/4$, no accepted channel exists since $K\le1024+1/32+3/4$. The argument also excludes any base-cap interpretation relying on a scalar change of energy origin that shifts $E$ and $h$ together.

For matched launches the two contact estimates give

$$
 \sqrt{p_{\rm flip}}\le
 \frac{(99/101)\sqrt{s}+0.0021}{1-10^{-6}},
 \qquad
 \sqrt{p_{\rm charge}}\ge
 \frac{0.98\sqrt R-0.006}{1+10^{-6}} .
$$

The auxiliary release amplitude in the third channel is exactly $-(r_1-r_0)v_i/2$ in each block. The bounds also hold on the same mixture of launches with $s,R$ replaced by means, by the triangle inequality on root mean squares. If $p_{\rm flip}\ge0.955$ then $s>0.989$. In (1) choose $\gamma=1/3$. This gives $R>0.278^2$ and $p_{\rm charge}>0.07$. For $s>0.99998$ choose $\gamma=9/20$ to get $R>0.39^2$ and $p_{\rm charge}>0.14$.

## 5. What a work test can settle

On the ring take $U=e^{ix}$, $`w_*=e^{-2ix}`$ and equal selector weights on $`(2Uw_*,w_*)/\sqrt5`$. With $h=-5p^2/4$ and $E=0$, the two-label detuning on this mode pair is $(t-5/2)Q$ and the third label at $`w_*`$ has detuning $-2$. With $h=(15/4)(p+2)^2$ and $E=5$ all three detunings and both contacts agree exactly on the invariant channels. The larger-budget clock pays the same battery. [The check](work.py) solves the finite boundary equations and checks flux independently.

An observed charge gives a lower bound on accessible energy above a floor when such a floor exists. It cannot certify that no still lower states exist. Even a repeated discharge test fails to certify the floor without an independent guarantee that the test reaches every relevant lower state. A high flip rate together with a vanishing release rate would instead challenge the common loading, input matching or detector assumptions of this whole comparison, including the negative kinetic model.

Finally, successful shots alone do not measure net work per cycle. Other shots can cost energy. If the source, head, controls and all other degrees of freedom except the battery return to their initial marginal energies, the interactions vanish at both endpoints and all expectations are finite, conservation of the mean energy forces zero mean battery gain. An apparatus that charges repeatedly must account for what changes on reset.
