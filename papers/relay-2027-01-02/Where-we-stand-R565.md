# R565 · Which differences can an observer actually read?

**2 January 2027 · Local research edition for independent checking**  
[Paper](Draft-R565/paper/Uniformity.pdf) · [Research index](Draft-R565/README.md) · [Independent reader audit](Draft-R565/Referee.md) · [R564](Where-we-stand-R564.md) · [Replay](R565-replay.txt)

## The main question has moved

Picture five clocks. Advancing every hand by the same amount makes no difference to the readings between them. Four independent relative angles remain. The previous calculation left a specific question open. When the register grows, do the preferred readings spread across all four angles, or can they stay bunched up?

For the model and limits in the paper, **they spread out uniformly**. This is a result about a particular rule for the weights of the readings. The calculation starts with the five choices. It still has to explain why nature would supply those choices, those weights and that growth regime.

| What was open | Where it now stands |
| --- | --- |
| Can a mode missed by every finite grid reverse the sign argument? | [The paper](Draft-R565/paper/Uniformity.pdf) treats all frequencies. Three exceptional families at low orders needed a separate proof. Two independent calculations agree on all 75 polynomial coefficients used to settle them. |
| How fully is the space covered? | [Geometry](Draft-R565/Geometry.md) bounds the largest hole up to constants. Increasing the number of labels sixteenfold changes the characteristic scale by a factor of two. This is an asymptotic order bound, with no exact finite-size ratio claimed. |
| Can an observer check the result without seeing the labels? | Repeat a yes/no return experiment with a protected reference. At intermediate times doubling the trips makes a return about four times less likely. Once the trip count reaches the square root of the register size the probability is of order one over the size. |
| Is the behavior automatic? | Reusing the same door outward and back gives a return every time. The sampling protocol, the equilibrium rule and the order of limits matter. |

The growth rate is stack height divided by the base-two logarithm of the consistency penalty. The coverage conclusion uses a rate from one eighth inclusive up to one quarter exclusive. The penalty becomes large at fixed register size first. Below one eighth the [previous ceiling on resolved groups](Draft-R564/Places.md) remains.

## The third reader's strongest lead

All 32 checks from the first report and 16 from four subsequent reports ran successfully. Several conclusions needed correction. In particular a blank pointer adds a fifth writable bit to a four-bit reservoir. A threshold for repeated local recording is different from a cosmological initial condition.

The most useful question was whether perfect agreement about a boundary also determines how information moves. [Two explicit models](Draft-R565/Transfer.md) have exactly the same quiet state, hence the same entropy for every cut. In one a signal cannot travel between pairs. In the other it travels perfectly. The difference becomes visible only after an intervention.

In the second model a receiver restricted to one pair can read an equally likely bit with optimal success of 50%, 80% and 100% at respective local mismatch budgets of 0, 2.4 and 12. Those are units of the proposed matching penalty. There is no physical calibration. The [full matrix calculation](Draft-R565/transfer.txt) checks both the signal and the silent control.

Three other results narrow the alternatives.

* [Eight spins](Draft-R565/Threshold.md) are necessary and sufficient to protect a logical qubit against losing any two known sites in the collective spin-zero setting. The code needs no proper singlet subblock. A reader of three sites can detect phases that every pair misses.
* [Exact matching](Draft-R565/Shapes.md) forces a unique maximally entangled state for equal spins. It still allows a complex with every shared tetrahedron paired and a singular point that prevents it from being a manifold.
* [A replacement curvature test](Draft-R565/Curvature.md) has a genuine interior length equation and four nonzero deficits. The original example had no interior edges. The replacement is a check within a supplied geometry.

## The next decisive question

Can the same five-door dynamics supply a physical set of independently occupiable registers, their interaction and the rule for sampling them? The five-door calculation selects a distribution in one model. The spin calculation characterizes a signal in another. Joining them requires a physical construction that predicts a response before the coupling is chosen to fit it.

The [verification summary](R565-replay.txt) covers two Lean files and twelve Python scripts. Lean checks recurrence propagation and scalar inequalities. The full analysis is a written proof with exact finite certificates awaiting independent review. There is no claim of a complete theory of nature or a physical measurement.
