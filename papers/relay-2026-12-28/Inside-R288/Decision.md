# An exact decision in 315 contacts

R288 · [Guide](README.md) · [Universal binary test](Boundary.md) · [Compressed reader](Reader.md) · [Small widths](Split.md)

## The promise

Use the charge-conserving reflection $U$ defined in [Intervention](Intervention.md). The two known alternatives are $U$ and $U D_\theta$, where $D_\theta$ multiplies **incoming** $k=10$ by $e^{i\theta}$ and fixes the other three letters. Set $\theta=1/100$ radian. A single alternative is fixed throughout. The experimenter knows the width $S\ge1$, controls the input and output carrier, never touches the hidden store, and has an independent preparation and calibrated phase conventions. Equal priors are used for imperfect decisions. A perfect decision must identify either alternative with certainty.

**In this ideal model the minimum number of contacts for a perfect decision is 315 at every positive integer width.** At $S\ge4$ a single two-state quantum control suffices between contacts, even with an arbitrary unknown initial store. At $S=1,2,3$ we give a larger finite reader. The number 315 comes from the chosen phase, not a constant of nature.

## Why fewer cannot work

Purify the hidden store and the observer, retaining all discarded systems. Even granting access to these systems, compare the two possible evolutions. The relative operation at a contact is $D_\theta$. Its expectation on any common input is on the segment from 1 to $e^{i\theta}$ and has modulus at least $\cos(\theta/2)$. The angle $\arccos|\langle x,y\rangle|$ between pure rays grows by at most $\theta/2$ per use, by inserting the common-input comparison and using the triangle inequality. All observer operations, including coherent versions of feedback, are common isometries after purification. Hence no strategy at $n\theta<\pi$ can exceed equal-prior success $(1+\sin(n\theta/2))/2$. Since $314/100<\pi<315/100$, even an unrestricted observer needs at least 315 contacts. This is the familiar angular bound for unitary discrimination. [Duan, Feng and Ying](https://arxiv.org/abs/quant-ph/0601150)

## The one-qubit construction

Write $t=(2+2\cos(\pi/(S+2)))^{-1/2}$ and define the normalized carrier direction

$$
 |d\rangle=\frac{t|h\rangle+(1-t)|k\rangle}{\sqrt{t^2+(1-t)^2}},
 \qquad \rho=\frac{2t(1-t)}{t^2+(1-t)^2}.
$$

The reflecting columns have their one-pair component parallel to $(1-t)|h\rangle-t|k\rangle$. Thus $U$ fixes the entire store tensored with $d$, and commutes with a phase on that carrier direction for **every** hidden state. The two input questions carried into the common output question $|d\rangle\langle d|$ are precisely the rays $d$ and $D_\theta^\dagger d$. Their angle obeys $\sin\chi=\rho\sin(\theta/2)$.

Use [the controlled phase construction](Boundary.md). It requires an input eigenvector of the two phase rotations, a controlled rotation before each call and one after it. No controlled call to the unknown device is required. The qubit separates from the hidden store and outgoing signal after each contact. Every carrier can be discarded immediately. Each contact deposits a controllable relative phase up to $2\arcsin(\rho\sin(\theta/2))$. Tune the same rotation on all 315 uses to deposit $\pi/315$ each time. The two control states then have overlap zero.

At $S\ge4$, $1/2\le t\le0.5177$ and $\rho\ge0.99745$. This gives $315\cdot 2\arcsin(\rho\sin(1/200))>\pi$. [The formal check](Record.lean) proves this threshold uniformly for real $S\ge4$. [The circuit check](echo.py) verifies the two branch maps, traces out successive carriers and tests the tuning. At smaller widths this particular construction is slower. [Splitting the retained record](Split.md) attains the lower limit there as well. It has different space and gate costs.

## How far can fresh inputs go?

Suppose the next input and its local reference are newly prepared, independently of the previous quantum systems given the classical record. Allow any classical feedback, joint processing of old outputs and ancillas, collective final measurements and unlimited computation. The observer may choose each new state using the record. A coherent operation coupling an old register into a new probe is outside this class.

Let $F$ denote root fidelity. Compare the full states including hidden memory, stored outputs and the same classical labels. On an individual history with weight in both states the next probe is identical before the phase. Applying the possible phase to that fresh input changes its root fidelity with the other input to at least $\cos(\theta/2)$, by the segment argument on a purification. Fidelity multiplies on tensor products and sums with geometric weights over common classical labels. The shared $U$ and subsequent common processing cannot reduce the resulting lower bound. Induction gives $F\ge\cos^n(\theta/2)$ and hence

$$
 p_{\rm fresh}\le\tfrac12\left(1+\sqrt{1-\cos^{2n}(\theta/2)}\right).
$$

This is a ceiling. No finite number of these fresh inputs can guarantee zero error. To reach 99% requires **at least 129,157** uses, compared with 315 for the coherent strategy. The distinction is coherent access across uses. Ordinary classical adaptation alone cannot remove the bound.

Now allow blocks of at most $b$ carriers prepared jointly at each classical decision, unentangled with earlier systems. Predetermine the inputs within each block, without returning an output or a retained system into later inputs. All block phase gates commute forward of the common interactions on earlier carriers, so the fidelity multiplier for $r$ uses is at least $\cos(r\theta/2)$ when $r\theta<\pi$. The same bound survives decisions about block size using classical history, by induction on remaining contacts using the smallest possible remaining product. Since $\log\cos x$ is concave on this range, the least product fills as many maximum-length blocks as possible and then one remainder. For $n=ab+c$, $`0\le c<b`$, $b\theta<\pi$, the overlap floor is therefore $\cos^a(b\theta/2)\cos(c\theta/2)$. [The enumeration](fresh.txt) verifies this against 2,520 finite recursions. At 315 contacts, 99% success in this class needs a block of at least 274. A streaming control can avoid holding hundreds of carriers simultaneously.

## A comparison at equal contact count

| Reader, five-level target | 314 contacts | 315 contacts |
|---|---:|---:|
| Fixed blank $h$ | 50% | 50% |
| Independent maximally entangled probes | At most 53.831% | At most 53.837% |
| Arbitrary fresh inputs with classical feedback | At most 54.422% | At most 54.429% |
| One retained qubit with tuned rotations | 99.999448% | Exactly 100% |
| Larger compressed two-branch comparison | 99.999984% | Use the separate final split for exact success |

The decimal values are rounded calculations. The two-branch comparison uses a maximally mixed initial store for its stated 314-use number. Exact discrimination uses analytic identities, not rounded outputs. [Fresh bounds](fresh.py) · [Qubit simulation](echo.txt) · [Larger reader](compress.txt)

## What would break the claim in a laboratory?

Known alternatives, phase stability, timing, a trusted interface and calibration all matter. For a worst-case operator-norm error at most $\delta$ per full controlled step, telescoping the pure-state evolutions gives a conservative outcome probability error of at most $n\delta$. Preparation and final readout errors must be added separately. A different, measurable mismatch promise has a [sharp bound](Boundary.md) for its first angular regime. These are distinct error models. No laboratory evidence is claimed.
