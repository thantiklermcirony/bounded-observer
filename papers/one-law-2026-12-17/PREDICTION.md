# Where the inside view differs from standard physics

Draft for The Bounded Observer, 15 December 2026. Marks: **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet.

> **Downgraded, 15 December 2026.** This prediction depends on I3 holding between *disconnected* regions. [`LOCAL_CHARTS.md`](LOCAL_CHARTS.md) replaces I3 with a local version that ordinary fermions satisfy, so the prediction no longer follows from the programme's principles. It is kept here as a conditional result: if I3 holds in its strong form, then the conclusions below follow.

**Predictions as of 15 December 2026** (for the bets that stand now, see [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 16). Two others replace this one. Neither is unique to the programme. Gravity can entangle masses: [`GEOMETRY_FROM_INSIDE.md`](GEOMETRY_FROM_INSIDE.md). Interferometers will find no length fluctuation of the $\sqrt{\ell_PL}$ kind: [`WHY_LOOPS_AGREE.md`](WHY_LOOPS_AGREE.md).

## 1. Result

Principles I1–I4 of [`WHY_QUANTUM.md`](WHY_QUANTUM.md) give exactly quantum theory for the systems they cover. No ordinary laboratory statistic can therefore tell them apart. A difference can appear only in *which* quantum systems nature is allowed to contain.

It does appear, at the electron:

> **[H, conditional on strong I3] Prediction.** No fermion in nature is completely neutral. Every one, including the neutrino and the neutron, carries at least a hidden two-valued gauge charge. Its field has string-like flux lines. Any fermion carried once around such a line changes sign, and no boson does.

The Standard Model gauge group does not contain this charge. Wang and Wen reached the same prediction earlier from the idea that particles arise from qubits ([arXiv:1809.11171](https://arxiv.org/abs/1809.11171)). It is therefore not unique to this programme.

## 2. Electrons break I3 as usually described [P]

I3 says the whole is nothing beyond how its parts' records overlap. Take two places, each able to hold one fermion. Standard theory allows only readings that preserve whether the total number is even or odd.

- Each place alone has one yes-or-no reading: occupied or empty. Jointly these give **4** independent readings.
- The pair has **8**.

The missing four include the hopping between places. The pure states $(|01\rangle+|10\rangle)/\sqrt2$ and $(|01\rangle-|10\rangle)/\sqrt2$ agree on every joint local reading, yet hopping gives $+1$ for one and $-1$ for the other. The whole carries something its overlaps do not show. This failure is known in the literature ([arXiv:1307.7902](https://arxiv.org/abs/1307.7902)).

Electrons exist, so there are only two choices:

| Choice | Consequence |
| --- | --- |
| Weaken I3 to allow fermions as basic | Standard physics, and no new prediction |
| Keep I3 | Fermions cannot be basic local objects |

The prediction comes from the second choice. This is a real fork, and the programme has to pick a side.

## 3. What keeping I3 requires

**Step 1 [P].** Suppose separate regions combine as I3 requires, with the standard tensor product. Nonzero operations $a$ in one and $b$ in the other satisfy $ab=ba\ne0$. Operations that create fermions at separate places satisfy $ab=-ba$. Both cannot hold. So no operation confined to one region can create a single fermion.

**Step 2 [H, with strong models].** A fermion must then be the end of something extended, as an electric charge is the end of its field lines. In known models built from qubits, fermions appear exactly this way, as ends of strings, and carry a gauge charge. That the charge must always be detectable by a flux line is expected from the theory of such models. It is not proved here.

**Step 3 [P, given Step 2].** The Standard Model alone is not enough. Combine a lepton doublet $L$ with the Higgs doublet $H$. The result $LH$ contains a state with no hypercharge, weak charge or colour, and it is a fermion. If a gauge element acted as $-1$ on every fermion and $+1$ on every boson, it would act as $-1$ on $LH$. But $LH$ is neutral, so every Standard Model gauge element acts on it as $+1$. The needed element is missing.

**What would supply it.** An added two-valued ($\mathbb Z_2$) gauge charge would. The larger group Spin(10) already contains it: a full rotation acts as $-1$ on the 16 known-type fermions, including a right-handed neutrino, and as $+1$ on the usual Higgs in the 10. On Standard Model fields it equals $(-1)^{3(B-L)}$. The group SU(5) alone does not work, because three of its fermion fields can combine into a neutral fermion. A fundamental scalar in the 16 of Spin(10) would also spoil the pattern.

## 4. Why this follows the theme

A basic fermion has a feature, its oddness, that no combination of local records reveals. The inside view says that nature has no such hidden feature: **if a property is real, something inside nature must be able to register it.** The flux line is that something. It registers fermion oddness from far away.

## 5. How it can lose

1. **A truly neutral fermion.** A fermion is shown to be unaffected by every kind of gauge flux that exists.
2. **A failed construction.** It is proved that the known left-right asymmetric fermions cannot arise from any system obeying I3. This is the nearest real test, and it is theoretical. Wang and Wen propose such a construction but state that parts of it are not rigorously proved.
3. **Fermions shown to be basic.** Two separate regions are shown to share a fermionic link that involves nothing in the space between them.

Finding a string that flips every fermion and no boson would be strong support. It would support qubit-origin and gauged-parity theories generally.

**Its main weakness.** The energy scale is not predicted. If it is very high, the strings may be too rare or heavy to find, so a failed search would not refute the prediction. It says what must exist, but not where to look. Until the scale is fixed, its experimental bite is limited.

## 6. Other places considered

| Candidate | Verdict |
| --- | --- |
| Different results in ordinary quantum experiments | Impossible: I1–I4 reproduce quantum theory |
| No fundamental collapse at any size | A real bet, but standard quantum theory agrees |
| No true information loss | Likewise shared by many physicists |
| Finite capacity alters $[Q,P]=i\hbar$ | A real deviation, since that relation is impossible in finite dimension; its size depends on an unknown capacity |
| **Every fermion is charged** | **Differs from the Standard Model in what exists** |

## 7. Next step

The strongest move is to turn weakness into number: find whether inside completeness fixes the string's energy scale. Without that, the theoretical test in section 5 is the one to pursue.

## 8. Checks

[`check_fermions.py`](check_fermions.py) confirms the counts 8 and 4, the two indistinguishable pure states, the charges of $LH$, and the Spin(10) signs and their match to $(-1)^{3(B-L)}$. The Wang–Wen statements on neutral fermions, the larger gauge group and the new string were read in the paper's text. The effect of that string on fermions and bosons follows from its definition as fermion-parity flux. Applying I3 to regions of space is an added assumption.
