# Four arrivals that test the update without fitting its speed

**Daniel John Murray · R262 · A prospective test for phase history**

[Guide](README.md) · [Input and detector model](Spectrum.md) · [Path counts](Optimum.md) · [Replay](ratio.py) · [Generated controls](ratio.txt)

A device can pass every test of where a single link sends probability and still send a complete wave to the wrong place. We give a way to check this using four time bins. It does not need a numerical value for the coin speed or absolute calibration across bins. All results here are calculated. No apparatus was run.

## 1 · A prediction with no adjustable speed

Use the same local, reversible, homogeneous, two-way update at two initial receiver distances, $L=2,3$. Assume $`0<c<1`$, a fixed source site, one excitation, no intermediate dephasing and permanent removal into fresh receiver modes after each tick. The two measured times are $4,8$ for the first distance and $6,10$ for the second. Keep the removal at every scheduled tick even when only one bin is being read.

Each bin is a row of amplitudes mapping a two-component launch to one outgoing amplitude. Normalize each row to unit length. Let $D_L$ be the squared magnitude of the inner product between the first and second normalized rows for distance $L$. This overlap is also the trace of the product of their two normalized rank-one effects on the source. Unknown phases of individual rows and a common unitary rotation of both input directions at that distance leave it unchanged.

From the [two-time transfer matrix](Optimum.md), put $n=2L-1$. In an orthonormal input basis the first row is proportional to $(1,0)$ and the second to $(ns^2c^2,sc^3)$ where $s^2=1-c^2$. Thus

$$
D_L=\frac{n^2s^2}{n^2s^2+c^2},\qquad
\frac{D_L}{1-D_L}=n^2\frac{1-c^2}{c^2}.
$$

The ratio of the second distance's odds to the first is exactly $25/9$. For testing, use the form with no divisions

$$
\boxed{\quad E(D_2,D_3)=9D_3(1-D_2)-25D_2(1-D_3)=0.\quad}
$$

The speed, phases and source orientation have disappeared. The prediction still depends on the class of updates, the integer geometry, the timing and the collection protocol. Zero signal or an uncalibrated source is inconclusive.

## 2 · A deliberately deceptive competitor

Just after tick two, multiply the left component everywhere by $-1$. The modulus squared of every one-step matrix entry stays exactly the same. The first arrival has no left step. For the second arrival there is exactly one left step. Among the $n$ equal contributions after an initial right step, exactly one now has the opposite sign. The other contribution started left and is unaffected. Replace $n$ by $n-2$.

At $c=3/\sqrt{10}$ the prediction changes as follows.

| History | $D_2$ | $D_3$ | Odds ratio | $E$ |
|---|---|---|---|---|
| Same update every tick | $1/2$ | $25/34$ | $25/9$ | 0 |
| Left phase reversed once | $1/10$ | $1/2$ | $9$ | $14/5$ |

The second protocol adds a clocked intervention. A gauge change applied consistently to the full walk would keep the overlap fixed. A failure could also indicate drift, dephasing, geometry or detector error. It would challenge the joint model. Agreement cannot establish it uniquely.

## 3 · Measuring an overlap from local counts

For each distance and time bin use each of three orthogonal Pauli axes. Choose the plus or minus eigenstate on that axis by an independent fair draw for each trial. Use the same physical axes for both times at one distance. Hardware may rotate that frame as a whole by an unknown unitary. No phase reference between different arrival times is needed.

For an ideal rank-one effect with Bloch vector $\mathbf b$, the two click probabilities on axis $i$ are proportional to $(1\pm b_i)/2$. Conditional on a click, the probability that the source sign was plus is $(1+b_i)/2$. This cancels any positive multiplier shared by the two signs for that group, even if the multiplier varies by time, distance and axis. This includes uniform attenuation accumulated along all paths to the same bin. Path-dependent attenuation within a bin can change the effect itself. Additive backgrounds, unequal sign preparation or state-dependent loss do not automatically cancel.

For each of the 12 groups estimate $b_i$ by twice the clicked plus fraction minus one. For each distance estimate the overlap by

```math
\widehat D_L=\mathrm{clip}_{[0,1]}
\frac{1+\widehat{\mathbf b}_{1,L}\cdot\widehat{\mathbf b}_{2,L}}{2}.
```

Use raw vectors and clip only the final result. The experiment needs preparations along three known mutually orthogonal axes, including a relative phase on one axis. The squared overlap is invariant under a common rotation.

## 4 · A conservative decision rule

This is a prospective design. For each group use the first 120,000 clicks with at most 10,000,000 launched trials. Give no verdict if any group falls short. Use separate groups with independent fresh launches, an unchanged rule and stable response. Require a separately validated bound of 0.001 on the absolute bias of every conditional plus probability, including preparation, alignment and detector effects. No such calibration data are supplied here.

With independent trials, the signs at successive clicks in the conceptual uncapped run are independent Bernoulli draws with the corresponding conditional probability. A false verdict in a capped run is contained in a failure of the uncapped confidence bounds. By [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound the chance that any of the 12 empirical proportions differs from its own conditional mean by more than 0.006 is at most

$$
24\exp(-2\cdot120000\cdot0.006^2)<0.004246 .
$$

Including the allowed bias gives component errors at most 0.014. With $\eta=\sqrt3(0.014)$ the dot-product formula gives overlap error at most $\eta+\eta^2/2<0.025$. Form the two intervals by adding and subtracting 0.025 and clipping to the unit interval. The residual decreases with $D_2$ and increases with $D_3$. Use the two opposite corners. Reject the fixed-rule prediction only if the residual interval excludes zero.

The probability of a false rejection under the joint assumptions is bounded unconditionally for one planned run. Running both histories as a pair doubles the conservative family bound to less than 0.008492. The phase control is separated even if each interval extends 0.05 from its true centre after both estimation and interval construction. Its minimum possible residual is 1.38. Passing is possible only if enough clicks are obtained. This calculation gives no guarantee that a particular apparatus will reach the quotas.

## 5 · Practical costs and limitations

The larger test asks for 1.44 million accepted clicks per history. At unit efficiency the ideal uncapped expected launch counts for the displayed settings are about 13.4 million and 22.8 million with separate groups. A low-efficiency device can time out. A [smaller test](Shots.md) instead assumes three specified candidate speeds and reliable absolute calibration.

Time-multiplexed optical walks with controlled loss are an experimental precedent. [Nitsche and colleagues](https://arxiv.org/pdf/1803.04712#page=7) demonstrated 36 steps using optical pulses, with losses and detector limitations. Their experiment did not perform this comparison. A coherent-light intensity test would require its own noise analysis before using the single-excitation confidence rule above.

The [replay](ratio.py) uses independent propagation with complex coins, randomized basis rotations and common gains within each group. It checks both histories for 256 settings. The [Lean file](Record.lean) checks the overlap algebra from the two rows, elimination of the unknown factor, interval arithmetic inequalities and the specified sign control. This is a test of a physical realization of a walk. It is not a test of whether all of nature runs that walk.
