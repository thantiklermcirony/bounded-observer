# Pay for the noise before the first tick

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Scale coupling](../Geometry/README.md) · [Meter](../Noise/README.md) · [Timing](../Feedback/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Streams.lean) · [Compiler](Lean-log.txt)

The [fluctuating source](../Noise/README.md) can be read with seven bits of advance information. Can the [moving system](../Geometry/README.md) actually pay for that source and still arrive? Merely switching on two extra layers creates a substantial obstruction when their instantaneous prices enter the processing Hamiltonian. There is a solution. The joint requirements of equal paths and unchanged total price force the extra prices to travel through each meeting to the opposite edge.

## 1. A test the separate constructions miss

Keep the balanced two-defect sector of [Feedback](../Feedback/README.md), either sign. First try adding the two layers of the separate Noise calculation directly to that controller. In units $s=1$ their uniform price is $b=0.00021$ per affected edge. Require these additional prices on the live cut also to enter the generator as diagonal energy. They are absent initially. On the unique final cut the two sides each touch an incoming and outgoing edge carrying $b+\phi$ and $b-\phi$. The total extra energy there is $4b$, for every allowed pair of positions. These are the four edges joining heights 16 and 17, or 17 and 18. The original feedback potential vanishes at both ends.

Let the initial state evolve into $\psi$ and let $\beta$ be its normalized projection onto the completed clock word, with probability $p>0$. Both the start and any normalized completed state have just one neighboring clock exchange. Its magnitude is $\Omega=B/2-5\nu/4$. Subtract a common scalar from the generator. Conservation gives mean zero and standard deviation $\Omega$ in $\psi$. In $\beta$ the mean is $4b$ and the standard deviation is again $\Omega$. Writing $\langle\beta,H\psi\rangle$ in terms of either mean, the two remainders are each bounded by $\Omega\sqrt{1-p}$ since centered vectors are orthogonal to their own state. Therefore
$$
4b\sqrt p\le2\Omega\sqrt{1-p},\qquad
p\le\frac{4\Omega^2}{(4b)^2+4\Omega^2}<0.575 .
$$

This holds at every time for that generator. The obstruction concerns switching an additional cost into a closed autonomous system. It does not apply to the conditional signal analysis of Noise in isolation. An outside power supply would change the question and require its own source accounting.

## 2. A local alternative is forced by two equalities

Let the actual incoming extra prices on $SL,SR$ be $l,r$. Let $u,v$ leave on $LN,RN$ respectively. No outside supply and no change to the total cost of this pair means $u+v=l+r$. Equality of the two paths means $l+u=r+v$. Hence
$$
\boxed{u=r,\qquad v=l.}
$$
If the prices are expressed as differences of an additional vertex potential, the same condition reads $\phi_N+\phi_S=\phi_L+\phi_R$. Thus an ordinary wave recurrence appears from local accounting. Conservation of the additional pair cost at every meeting is a physical assumption. Conserving one expectation over an entire run would be weaker.

## 3. Fit the fluctuating signal inside the old budget

Use the full 64-slot ring, the [36-slope clock](../Geometry/README.md), $B=1/1024$, $\nu=10^{-8}$ and the two choices of flux tested in [Receiver](../Geometry/Receiver.md). Deduct $b$ from each controller reserve and allocate that amount to a travelling neutral packet per slot. The differential meter still has $B/2$. Put
$$
C'=B/2-b-5\nu/4>0,\qquad
18\gamma'=C',\qquad T'=\pi/(2\gamma')<102000.
$$
A packet has price $b+\delta$ with $|\delta|\le b$. Its extra charge for the material clock is zero.

Prepare the shift labels of [Noise](../Noise/README.md). With $\Delta=1/400000000$, choose a common label $m_0\in[-32768,32768]$, a pilot $`j\in\{0,\ldots,127\}`$, and a residual $t\in[-8,8]$, all integers. Use $z_j=800j-50800$ and
$$
\phi_L=\Delta m_0,\qquad \phi_R=\Delta(m_0+z_j+t).
$$
The extreme absolute index is at most 83576. On edge slots numbered by their left endpoint, give the following four packets a nonzero deviation and all others zero deviation.

| Starting slot | Price change $\delta$ | Destination |
|---:|---:|---|
| −17 | $\phi_L$ | Left input |
| 16 | $\phi_R$ | Right input with pilot |
| −31 | $-\phi_L$ | Exterior balancing packet |
| 30 | $-\phi_R$ | Exterior balancing packet |

The two positive-index starting slots have the same orientation as one another. The two negative-index slots in this table also match one another. Both the unsigned and signed sums of deviations vanish. By the crossing rule this stays true for every cut. Integrate the initial signed deviations from a common anchor to initialize extra scale values. Every active hop replaces its bottom by the top determined by both paths. Idle moves do nothing to these labels.

This version requires the correlated initial packets and their compensators. Their labels can be computed reversibly on a prepared basis before launch. They also work in a coherent superposition with the probabilities in Noise. They are retained. The balancing records need not be erased to read the pilot-corrected signal. They **do** distinguish shifts and must be included if attempting the later conjugate-momentum interference test. We make no claim of achieving that separate test with distant packet copies left behind.

## 4. One generator and one joint estimate

The local share of timing, momentum and packet energy is now
$$
C'I+\nu p_e^2+\tfrac12(Y_i+Y_{i+1})+(b+\delta_e)I
$$
in a packet basis, with $\delta_e$ a diagonal label. The exchange includes the reversible packet crossing. The share is positive since the hopping norm contribution is at most $C'$. The sum of the deviations is identically zero on the prepared sector, so the total extra baseline is exactly the old one. This removes the endpoint energy jump. On each slot the additional signed contribution is $Z_e\delta_e$, a diagonal gradient by construction. [The formal composition](Streams.lean) imports the [geometry proof](../Geometry/Geometry.lean). **localAndGlobal** proves the zero signed period and recovery of each price after including such a potential. The construction of the packets supplies its consistency premise.

In the basis without the data gates, the moving generator is the same perturbed chain as in Feedback with the lower rate $\gamma'$. It is independent of the additional packet indices. The read comparison on the completed cut therefore has the original branch probabilities and raw contrast
$$
G_{\rm raw}=G+\nu(n_{-1}+n_0)+\Delta(z_j+t).
$$
Use the pilot to multiply one frequency reference by $\exp(-\Delta z_j)$ before normalization. This leaves two possible errors of at most $2\cdot10^{-8}$ apiece, from the momentum pattern and from the residual. Allow a further instrumental shift of $4\cdot10^{-9}$. Since the meter response is 1-Lipschitz, the total pre-phase allowance $4.4\cdot10^{-8}$ fits the [tighter receiver analysis](../Geometry/Receiver.md). Conditional failure is below $1.70\cdot10^{-18}$. Thus with one query at $T'$,
$$
\Pr(\text{absent, invalid or incorrect})\le(4\nu T')^2+2\cdot10^{-18}<17\cdot10^{-6}.
$$

This is a design bound in dimensionless units. The detector coupling, input preparation and leakage assumptions remain substantial. The seven-bit lower bound in Noise refers to its worst-case calibration task. It is not a claim that four physical launch labels alone need seven bits.

## 5. Tests that expose the mechanism

[The replay](check.py) follows the exact integer shift field in two computation orders for 27 choices testing the range and endpoints. It checks every signed increment and the total price on each active cut. A second check combines the actual nominal readings from the four field models and two flux signs with every pair of pilot and residual labels. The 17,408 cases all classify correctly with the pilot on the nearest-bin branch. Removing the pilot from that decoder yields 272 correct classifications. These are unweighted test cases. They are neither observed frequencies nor optimal no-pilot performance. The separate analytic bound uses the full meter distributions.

This construction physically costs a slower clock, additional packets and correlations established before launch. It does not derive the microscopic motor of the phase meter. The result also illustrates why combining two calculations requires testing the combined sources. The initially tempting localized prescription and the travelling prescription give the same corrected reading **on arrival**, yet the attainable arrival probabilities need not agree.
