# A two-step comparison with a three-state carrier

**R562 · Proposed test and exact density-matrix simulation · No hardware run**  
[Paper](paper/SharpLifetimes.pdf) · [Simulator](bench.py) · [Output](bench.txt)

The paper gives a channel with three physical levels. One step preserves an arbitrary qubit on a two-dimensional plane. After two steps all three classical letters still survive although no quantum code of dimension two remains. This is experimentally distinguishable from an alternative that gives the **same result on every input-side outward-and-back test** of the kind used in [R561](../Draft-R561/Lifetime.md).

## Specify the two channels before looking at data

In the basis $e_0,e_1,e_2$, let $P$ project onto $e_0$. Use $D(X)=PXP+(I-P)X(I-P)$. On every use draw a fresh uniform fifth root of unity and apply that phase only to $e_0$, forgetting the draw. This implements $D$ on average. For the rotating model follow that phase by $W^\dagger$, where

$$
 W e_0=e_1,\qquad W e_1=(e_0+e_2)/\sqrt2,\qquad W e_2=(e_0-e_2)/\sqrt2.
$$

For the aligned control leave out the rotation. These maps have identical $\Phi^\dagger\Phi=D$ and both have zero one-use ring cost. The diagnostic is two **forward** applications with no intervention. Keep all outcomes. A correlated phase choice or environmental memory would change the intended model.

## Read the record without undoing the rotation

Prepare the joint reference and carrier state $(|0\rangle e_1+|1\rangle e_2)/\sqrt2$. Carry only the three-level system through the channel. To measure the purity of the joint output, make two independently randomized copies and measure their whole-system swap. Its values are plus and minus one, with mean equal to the purity by the swap trace identity. No alignment of the output basis with the input is required for this test.

| Forward steps | Aligned purity | Rotating purity | Rotating probability of correct basis letter with calibrated readout |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 1 | 1/2 | 1 |
| 3 | 1 | 3/8 | 2/3 |

The last column uses uniform preparations of $e_j$, applies $W^n$ at readout and measures the original basis. It reports one chosen decoder. The first two columns refer to the reference experiment, with no decoder. A purity alone cannot certify quantum memory. A separate Bell projection after frame correction tests whether the reference remains entangled. Fidelity above one half suffices by the largest squared Schmidt coefficient. Fidelity at or below one half does not prove entanglement breaking. The paper's all-code conclusion follows from the exact channel structure.

## A comparison that tolerates specified noise

Assume independent depolarization of the carrier with probability $p$ per step, exact reference memory, initialization and measurements. Complete depolarization commutes with each channel, and sends this bipartite state to $I_6/6$. At step $n$ set $t=(1-p)^n$. For ideal purity $s$, the predicted purity is

$$
 t^2 s+(1-t^2)/6 .
$$

For $0\le p\le0.1$, the aligned two-step value is at least $0.7134166$ and the rotating value is at most $0.5$. A simple predeclared discriminator for a blinded choice between those two families is the midpoint $0.6067083$. With 1,000 independent swap readings, the one-sided Hoeffding bound for a wrong assignment is below 0.0034, since each outcome lies in $[-1,1]$. This needs 2,000 independent state preparations and 4,000 forward channel applications. It assumes the stated noise bound has been established separately. Uncertainty in preparation, swap calibration or reference storage requires a new budget. Data well outside both ranges should trigger model checking, rather than a forced choice.

For example, at $p=0.02$ the two predicted purities are about 0.93531 and 0.47412. The rotating Bell fidelity at one step is $1-5p/6$. The simulation also checks direct averaging of the five phase gates, trace, positivity and the two return maps. A pass would test a controlled realization of ordinary quantum dynamics. It would not select this realization as a law of nature.
