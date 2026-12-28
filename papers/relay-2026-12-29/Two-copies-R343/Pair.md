# Let two copies supply each other's calibration states

**Daniel John Murray · Bounded Observer · R343 companion · 28 December 2026 · Paper argument and exact checks**

[Four-launch proof](../Inside-R343/Locate.md) · [Why a whole curve can be ambiguous](../Inside-R343/Depth.md) · [Run the check](pair.py) · [Results](pair.txt)

The original test asks the experimenter to supply two extreme states to the reader. A participant inside the apparatus might have no source for those states. **Two ordinary preparations can supply them to one another** if the participant can count excitations without destroying the selected states and exchange one whole bank between devices.

## One comparison

Use the same 60 signal and 60 reference spins per device as in the [minimum model](../Inside-R343/Depth.md). Prepare two independent copies of the same input. Use two independent matched readers, with no side channel from the initial count or choice of branch. They can be run one after the other if the second input can be preserved and the reader restored. The signal phase does not change populations. Write the extreme strings as

| String | Signal count | Reference count |
|---|---:|---:|
| $O$ | 0 | 0 |
| $F$ | 60 | 60 |
| $A$ | 60 | 0 |
| $B$ | 0 | 60 |

1. Record the ordered pair of extreme strings when present. Any other input pair gives a failure for this trial. Use a nondestructive measurement on these one-dimensional alternatives. A reversible copy into mutually orthogonal record states followed by reading the record suffices.
2. Exchange the two reference banks. This is a fixed permutation. It preserves the combined signal count and combined reference count separately. In particular it uses no absolute phase and no incoming excitation.
3. Read both devices. Count a first-kind success if the initial pair was $O,F$ in either order and both readers returned yes. Count a second-kind success if the pair was $A,B$ in either order and both returned yes. Normalize each by **all pairs launched**, including every failure.

The permutation takes $(O,F)$ to $(B,A)$ and $(A,B)$ to $(F,O)$ and similarly in reverse order. Independence and the rank-one projections therefore give exact rates

$$
r_1=2\rho_{OO}\rho_{FF} E_{AA}E_{BB}=2P,\qquad
r_2=2\rho_{AA}\rho_{BB} E_{OO}E_{FF}=2Q.
$$

The input count record must survive until it can be compared with the answers. If both orders share a single flag, measurement of the two strings separately or dephasing between orders is necessary for this derivation. A coherent projection on the two-dimensional subspace by itself could retain a cross term.

If the state has positive partial transpose between the banks then $r_1>0.008558$. If the yes effect has positive partial transpose then $r_1<0.002528$. For $r_2$ the roles reverse. The [scalar inequalities](../Inside-R343/Locate.lean) are symmetric under exchanging the roles of $P$ and $Q$ in the budget. These implications can require one or both operators to be nonseparable. Failure to flag the other operator cannot prove it separable.

## A smaller prospective test

Fix the first rate in advance. Use 6,000 independent identically distributed pairs, or 12,000 input preparations in total. Assume the full absolute bias of the group rate is at most 0.0004. This is the same 0.0002 allowance on $P$ after division by two as in [the original design](../Inside-R343/Locate.md). These tolerances need experimental support.

* With a positive-partial-transpose yes effect, the probability of 30 or more first-kind successes is at most 0.00423949.
* With a positive-partial-transpose state, the probability of fewer than 30 first-kind successes is at most 0.00140247.

The [standard-library check](pair.py) computes both binomial tails with exact integers at the adverse endpoints. It also checks the exchange on all 16 extreme ordered pairs and the rate identities on 405 examples with rational entries. Run **python -B pair.py** in this directory with assertions enabled. The general exchange identity is a paper proof. The two rates share trials and are not independent. A joint statistical claim using both would need its own analysis.

## What changed for the observer?

The two unusual inputs no longer have to be supplied on demand. They appear on the relevant branches of a count-preserving exchange. One isolated copy with no external excitation store cannot turn a vacuum or fully occupied state into a half-filled state by a count-preserving operation. This explains the role of the second copy in this protocol. It does not prove two copies are necessary for every discrimination strategy.

The remaining assumptions include the supply of independent preparations, a reliable count record, control over a whole bank, matching of the readers and restoration between trials. The computation is conditional on the same retrospective curve fit as R343. Neither a device implementing this protocol nor a new laboratory result is claimed.
