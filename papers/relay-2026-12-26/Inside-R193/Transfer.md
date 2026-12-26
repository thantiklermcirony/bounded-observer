# One exchange seen from several frames

**Daniel John Murray · R193 analytical result · 26 December 2026 · Main physics**

[Previous theorem](README.md#free-sector-input) · [Replay](transfer.py) · [Results](transfer.txt)

Two kinds of matter might each have internally consistent clocks, yet give different answers about geometry. The numerical agreement of their rest energies would tell us very little. Instead take one event in which the first system gives the second a nonzero amount of energy or momentum. Can they retain different frame rules if both must account for the same transfer?

**Conditional answer.** The two rules agree exactly if one transfer is conserved across a finite family of repeated changes of observer of length at most three, specified below. No scattering amplitude or common limiting speed is assumed. The cost is common transfer accounting and a repeatable family of frame comparisons. A single collision as seen in one frame does not suffice.

## 1 · State what can be compared

Use a common vector space of calibrated energy and momentum differences. This requires linear addition and common units for the exchanged quantities. It does not require a metric. At one local event let the change in the first record be $q\ne0$ and in the second $-q$. Include every recoil and store of energy, or demonstrate that the omitted net transfer vanishes. A third independent sink can invalidate the conclusion.

Assume the two sectors use invertible linear maps $T_i$ and $R_i$ for the same named frame changes. Include the inverse of each change. Maps compose on the matched changes in their stated order. Do not assume that $T_i=R_i$. The first sector satisfies the conclusion of R192 in spatial dimension $d\ge2$. Thus in its own rest units the $T_i$ are boosts along independent unit directions $n_i$ spanning the spatial phase space, which need not be orthogonal. Write $c_i=\cosh t_i$, $h_i=\sinh t_i$, $h_i\ne0$, with spatial inner product supplied by that sector. Then

$$
 T_i(\tau,v)=\left(c_i\tau+h_i v_i,\ v+[(c_i-1)v_i+h_i\tau]n_i\right),
 \qquad v_i=\langle n_i,v\rangle .
$$

The second record can initially use completely different maps. Accounting for the event after a word $w$ of the chosen changes means $T_w q=R_w q$. The same $q$ is being redescribed. No physical acceleration of the participants is required.

## 2 · A finite spanning lemma

**Claim.** The images of any nonzero $q=(\tau,v)$ under words of length at most two span the entire energy and momentum space. Length one suffices if $\tau\ne0$. Include the unchanged reading.

For each direction, subtract the inverse transformed record from the forward one and divide by $2h_i$. Also sum them, subtract twice the original and divide by $2(c_i-1)$. These combinations give

$$
 (v_i,\tau n_i),\qquad(\tau,v_i n_i).
$$

If $\tau=0$, at least one $v_i$ is nonzero. The first combination gives the pure time axis. Apply the same differences once more to that axis to obtain every $n_j$. All these linear combinations involve words of length at most two.

If $\tau\ne0$, the first combinations are independent and span the graph $x\mapsto\langle v,x\rangle/\tau$, with $x$ denoting the spatial component. A second combination is outside the graph unless $v_i^2=\tau^2$. If that equality holds for every $i$, then $`\|v\|>|\tau|`$. Equality of the norms would require $v$ parallel to every independent $n_i$. Thus $q$ itself is outside the graph. This also explains why the one-dimensional null-ray exception needs separate treatment.

## 3 · Transfer fixes every frame map

Choose any $d+1$ independent images $x_j=T_{w_j}q$ from the lemma. Require agreement on these words and on their extensions by one forward generator. Then

$$
 R_i x_j=R_i R_{w_j}q=T_i T_{w_j}q=T_i x_j .
$$

Thus $R_i=T_i$ for every generator. In three spatial dimensions, once a basis has been chosen using the first sector, there are at most four basis readings and twelve extensions to compare in the second, including any repeats. With several physical transfers already spanning the space, composition is unnecessary.

If the second sector has a nondegenerate invariant symmetric form, it now agrees with the first up to scale. To see this, sandwich the bilinear form between the two null vectors $(1,\pm n_i)$ of a boost and any fixed transverse vector. The two boost eigenvalues differ from one, so each such cross term vanishes. Each of the two null vectors has zero square for the second form as well, since its eigenvalue squared differs from one. Adding and subtracting gives a vanishing time-space term along $n_i$, and the spatial row along $n_i$ is minus the time coefficient times the original spatial row. The directions span. A shared normalization fixes the scalar, and the null cone already agrees without it.

This is a statement about compatible *kinematics*. No term of an interaction Hamiltonian, coupling strength, particle mass or gravitational field equation was derived.

## 4 · Finite errors and a counterexample

Collect the transfer readings after the basis words into the columns of $X$ and $Y$ for the two sectors, using the sign convention that the second sector's change has been negated. Extra columns are allowed. If $X$ has full row rank, then

```math
 \|T_i-R_i\| \le
 \frac{\|T_i X-R_iY\|+\|R_i\|\,\|Y-X\|}{\sigma_{\min}(X)} .
```

This follows by multiplying $(T_i-R_i)X=(T_iX-R_iY)+R_i(Y-X)$ by a right inverse of least operator norm. Norms use declared calibration coordinates for errors. Independent bounds on map gains and all registration errors are needed. Tiny relative motions or ill-conditioned transfers can make the test uninformative.

Take three orthogonal spatial directions in the first sector. Choose equal rapidity $t=0.7$ on each. Set $C=\mathrm{diag}(1,1,2,3)$ and $R_i=C^{-1}T_i C$. The second geometry is invariant under its own maps but differs in the transverse directions when expressed in **common** units. For $q=(0,1,0,0)$ every single generator and inverse gives exactly the same transferred vector in the two sectors. First changing along $x$ and then $y$ produces a discrepancy $\sinh^2(t)/2$ in the $y$ component. In one spatial dimension a null transfer can stay on an invariant line forever.

The [script](transfer.py) checks 800 synthetic transfers, including null transfers and oblique cases, recovers 160 one-dimensional spaces of invariant symmetric matrices and keeps both counterexamples. It assumes the transformation rules. It does not simulate a microscopic collision.

## 5 · Boundary of the claim

Repeated comparison means the **same** maps can be applied with the intermediate frames identified, including the axes after a composition. One cannot quietly replace a succession of nonparallel boosts by a single boost. If the instruments carry a memory of the path or change basis, that memory or rotation must be handled. Independently moving each system, permitting sector-dependent exchange units in every frame, or silently dropping the field that carries momentum would invalidate the inference.

The theorem supplies a route between the [earlier closed-apparatus test](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R174/Assembly.md) and the new frame argument. It trades a preparation and cycle assumption for repeatable comparisons of a conserved transfer. The open step is to obtain the common additive pairing from a physical interaction, with its mediating field and observer included. The open step is addressed under different assumptions in [the order comparison](Delay.md) and [the explicit collision](Apparatus.md).

## 6 · Three steps are sometimes necessary

[Transfer.lean](Transfer.lean) checks the spanning argument and the proportionality of invariant symmetric forms. It also gives a stronger failure example for zero initial energy transfer. Work in common basis coordinates with a spatial Gram matrix that has diagonal one, zero $xy,xz$ entries and $yz$ entry $b$. Compare $b=0$ to $b=1/2$. These are positive spatial forms and have different unit cones. Use pure boosts along the three coordinate directions with $c=5/4$ and $h=\pm3/4$, including the correct oblique longitudinal projection in each case.

On $q=(0,1,0,0)$ the two frames agree exactly for every word through length two. The first nontrivial change must be along $x$ and a second change can introduce a $y$ or $z$ component. A third step can probe its projection on the other direction. The positive $x,y,z$ sequence gives a time-component difference of $27/128$. See the [proof report](Transfer-log.txt) for **twoStepsAgree** and **thirdSeparates**. This lower bound concerns a single specified vector transfer in the full comparison problem. A nonzero starting energy and further independent transfers change the design.
