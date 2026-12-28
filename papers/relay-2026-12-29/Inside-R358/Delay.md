# What changes when a measurement is made halfway?

**R358 · Working proof following R357**

[Previous memory comparison](../Inside-R357/Cost.md) · [Four questions](../Inside-R357/Four.md) · [Construction](delay.py) · [Report](delay.txt)

For a balanced two-phase launch, every possible sequence of root signs through $m$ calls, with only a terminal location test, can be imitated exactly by **one fixed reversible update on the signal and $m+1$ hidden labels**. This works for all relative phase means $w$ in the closed unit disk. The bound improves the previous 420-label construction for 20 swap calls to 21 labels and also covers the nonreal target from R357. There is no claim that 21 is minimal.

The same machine fails a simple experiment with a location reading in the middle. For the target from R357 the chance of two successive returns is about 0.21967 instead of 0.055225. An observer can tell these two mechanisms apart by keeping a record that was absent in the first experiment.

## 1. Access and target

Choose the energy basis of the two modes, with input $|+\rangle=(1,1)^\mathsf T/\sqrt2$. Set $P=|+\rangle\langle+|$. A switch at home is $I-2P=-X$, where $X$ exchanges the two coordinates. In the independent model each step multiplies the second coordinate by a unit phase with expectation $w$. Hidden timing variables at different steps are independent.

For an equatorial state $(1,z)^\mathsf T/\sqrt2$ with $|z|=1$, the sign replaces its phase by $\bar z$ up to a common phase of the state. Consequently the ensemble mean phase $u$ starts at one. Replace $u$ by $\bar u$ whenever a sign is applied and multiply by $w$ at each step. Terminal return probability is $(1+\Re u)/2$. No intermediate position result enters this recursion.

## 2. Reversible device

Use labels $0,1,\ldots,m$, each carrying two amplitudes. Put $r=|w|$, $R=\mathrm{diag}(1,w/r)$ for $r>0$ and $R=I$ for $r=0$. Let $H$ be the normalized two-by-two Hadamard matrix. The input has only label zero. At every step apply the same map to the column of signals $\psi$,

```math
\begin{aligned}
\psi'_0 &= R(\sqrt r\,\psi_0-\sqrt{1-r}\,\psi_m),\\
\psi'_1 &= HR(\sqrt{1-r}\,\psi_0+\sqrt r\,\psi_m),\\
\psi'_{j+1}&=\psi_j,\quad 1\le j<m .
\end{aligned}
```

This is a real orthogonal mixing of two label slots, two local unitaries and a relabelling. It is unitary including its unused last column. The control and detector act identically on every label. Neither can inspect the label. There are no resets between steps.

Before step $m+1$ no signal has returned from label $m$ to zero. After $t\le m$ steps label zero has weight $r^t$. Its normalized motion when nonzero is the pure rotation $R$ and the actual switches. All its normalized states are equatorial. A signal entering label one is therefore a Hadamard image of an equatorial state. Its expectation of $X$ is zero because $HXH=Z$. Every future shift and permitted sign preserves this zero. Thus the full expectation of $X$ is exactly the expectation at label zero times its weight, namely $\Re u$. This gives the claimed agreement for **all** terminal sign words. At $r=0$ no amplitude remains at zero after a step and the same conclusion holds. For $r=1$ no extra label is needed.

For $r<1$ a fixed finite unitary cannot match forever even with no signs. Its return expectation is a finite sum of phase powers, equal to one at launch. Along times approaching the identity by compact recurrence the expectation approaches one again. The target expectation tends to zero. This does not establish a matching linear lower bound on the required label count at finite horizon.

## 3. What a single additional reading does

Now test $P$ projectively after one step and again after the next, with no signs. Let $p=(1+\Re w)/2$. The independent model gives $p^2$ for yes followed by yes. In the device, the first measurement leaves the label-zero branch at home with joint weight $r(1+\Re(w/r))/2=p-(1-r)/2$, interpreted as zero at $r=0$. The label-one branch at home has weight $(1-r)/2$.

For $m\ge2$ the former gets the usual probability $p$ at the next call, whereas the latter shifts to label two unchanged with certain return. Their outgoing labels are disjoint. Thus the device gives

$$
p^2+\frac{(1-r)(1-p)}{2}.
$$

The excess is positive at every $r<1$. For the R357 example $w=-0.53+0.21i$ this gives about 0.21966645 versus 0.055225. For the swap example $w=-1/3$ it gives $1/3$ versus $1/9$. A single extra type of observation can distinguish these particular devices. It does not certify that delays are independent against all other devices.

## 4. What remains

The [script](delay.py) checks unitarity, all 9,207 terminal sign instructions through ten steps across nine multipliers, and random twenty-step words. It also checks the two-return comparison. The proof covers arbitrary horizons with a different machine for each horizon. All numbers are model predictions.

[Access](Access.md) gives a partial classification between terminal signs and arbitrary replacement of a system. How much memory must one unitary supply if a detector can record and retain **any subset** of locations and can respond to them? If no outside record interacts between reads, and every read is modelled as the same projective instrument, a controlled comparison of record capacity and its physical origin becomes possible. The fully composable cost in R357 cannot simply be applied to this smaller class of users.
