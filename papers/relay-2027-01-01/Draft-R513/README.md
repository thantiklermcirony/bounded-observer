# Can many observers share one description?

**Daniel John Murray · Bounded Observer R513 · 31 December 2026 · Local research draft**

The question is whether a comparison made by one pair can keep its meaning when either partner changes. We use labeled two-level systems as the observers' records. Nothing in these notes identifies an observer with a qubit or presumes that performing a comparison creates a conscious experience.

## Results

1. [How to compare two descriptions](Orientation.md). Each pair can support ordinary complex quantum theory while its local coordinates differ by a reflection. Three axis comparisons and a neutral comparison bound how much disagreement a cycle with inconsistent signs must show. A separate traveling-qubit test requires a reference the traveler can leave behind.
2. [A network test](Network.md). With free calibration and finite dimension allowed to grow, one positive semidefinite matrix criterion is necessary and sufficient for upper bounds on the specified meeting costs under the pair hypotheses. Four original sites with six intermediate checks give a case in which every simple cycle can fit separately, but all together cannot. The sharp thresholds are $1/2$ and $2/3$.
3. [How much room agreement requires](Capacity.md). With the additional R510 assumptions and exact agreement for all pairs, the records jointly generate copies of the entire $n$-qubit algebra. A neutral input with self-comparison mean $b$ must satisfy $2^n b\le1$. This statement concerns a common instrument, access to all pairs, and a closed cone of available preparations.

## What enters the argument

These results take the R512 pair representation as input. In this review edition its required properties are stated in [Orientation](Orientation.md). No space coordinates, physical distances or simultaneous many-body tensor product are needed in the assumptions. The common comparison space, exact positivity of pair embeddings and reliability of cross-context comparisons are substantial inputs. The stronger cone result uses R512's face argument. A reader should consult the companion R512 review before using the conclusion. This paper does not select a universal dynamics or a model of matter.

## What was checked

[Inside.lean](Inside.lean) contains six supporting results. The first two are the four-vector and finite-vector lower bounds. The next two check the scalar inequality on the joint signs of the commuting involutions. The last two are the squared-norm bound for the mean of orthogonal records and the zero-cost consequence under scalar dominance. [Axiom reports](Inside-log.txt) use propext, Classical.choice and Quot.sound. The operator arguments, graph characterization, sufficiency construction, multi-site reconstruction, physical assumptions and measurement interpretation remain written mathematics.

[Cycle calculations](cycles.py) · [results](cycles.txt) · [Network calculations](network.py) · [results](network.txt) · [Replay program](verify.py)

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL --compare
~~~

Use a trusted extraction with assertions on and LF files. The first command checks the manifest, links and saved reports. The second also replays both scripts, using Python 3.11.9 and NumPy 2.3.3 in this edition. The third needs a working Lake project with Lean 4.37.0-rc2, built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, and leanexport, con-leche and con-ron in the Lean toolchain. These external dependencies are separate. Omit the last flag for compilation only. [Frozen statements](Questions.in) use temporary placeholders in the challenge export only. [compare.py](compare.py) checks the [six targets](comparator.json) and asks con-leche to reject a reversed four-vector bound.

AI assistance was used in deriving and reviewing the arguments, writing and coding. These are synthetic checks. No hardware data, priority claim, independent human review or claim of a completed theory of nature is implied.
