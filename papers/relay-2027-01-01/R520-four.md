# A four-button experiment with a 47-block decision rule

**Bounded Observer R520 · Proposed classical demonstration · No apparatus results**

[The general theorem](Draft-R520/Settings.md) · [Exact enumeration](R520-four.py) · [Calculated outputs](R520-four.txt)

A physical device could have four buttons labeled A+, A−, B+, B−. On each press it echoes the chosen letter and returns a plus or minus sign. Call the input sign $x$ and the output sign $y$. The mean of $y$ is $x a$ for letter A and $x b$ for letter B. The two contrast directions are differences of input distributions within the two letters. Their gains are $a,b$. Each setting fixes the gains for four uses. All draw instructions below concern a proposed simulator or blinded instrument.

* **Loss.** At each block choose one letter uniformly to have gain zero. Give the other gain $+1$ or $-1$ by a fair draw.
* **Retention.** Give the two letters independent fair signs and gain magnitudes $1/\sqrt2$.

The hidden draws are independent between blocks. Generate fresh independent responses conditional on the draws. In either case output plus with probability $(1+x a)/2$ on A, and analogously on B.

## Why any three uses are blind

Both models have zero mean gains, zero mixed second moment and second moments $1/2$ for each gain. Every third moment vanishes by sign symmetry. Each transcript probability through three presses is a polynomial of degree at most three in these gains. Even a choice of the next button based on the preceding output cannot separate the models. [The script](R520-four.py) checks the paths directly. Dividing out the known input sign reduces all four buttons to two letter choices.

This example also attains a limit on how **strong** a two-direction alternative can be while staying hidden. For a singular two-dimensional contraction the sum of squared singular values is at most one. If both singular values of every full map exceed $1/\sqrt2$, that sum exceeds one and a second-moment comparison already separates the alternatives. This argument requires contraction in the calibrated Euclidean norm of the two contrast coefficients. For the diagonal example it follows immediately from the signed probabilities.

## Freeze this rule before seeing any results

1. Draw one hidden hypothesis and keep it for all 47 independent blocks. Mask its identity and all gain choices from the reader. Keep a separate log of the draws to check compliance after scoring.
2. Use A+, A+, B+, B+ within each block, or permute the four presses independently of the gains and track the two pairs. Require the same hidden gains for all four. Log every output, including inconvenient blocks.
3. Mark the block if the two A answers disagree **and** the two B answers disagree.
4. After 47 complete blocks, report retention if at least one block was marked. Otherwise report loss. If a press is missing or the setting changes inside the block, record a protocol failure and do not score this run under the stated guarantee.

| Do the two pairs agree? | Loss | Retention |
|---|---:|---:|
| Both agree | 1/2 | 9/16 |
| Only A agrees | 1/4 | 3/16 |
| Only B agrees | 1/4 | 3/16 |
| Neither agrees | 0 | 1/16 |

In the ideal loss device one letter is deterministic throughout the block. Under retention each pair disagrees with probability $(1-a^2)/2=1/4$, independently given the gains. Thus **188 presses** suffice for this rule. False retention is impossible under ideal loss. False loss has probability $(15/16)^{47}\simeq0.04816$. The number 47 is the minimum for this particular one-event rule at 5%, with no claim of optimality over other procedures.

**Noise allowance.** Independent symmetric sign flips at rates at most 0.001 per press leave the fair letter fair. Under loss, both pairs disagree with probability at most $(2\cdot0.001)/2=0.001$ per block by a union bound on the deterministic letter. Over 47 blocks false retention is at most 0.047. Under retention, independent symmetric flips attenuate each pair's positive correlation, so the detection probability stays at least $1/16$. Systematic bias, dependencies between presses, omitted outcomes or unstable gains need different analysis.

**A control that should break the result.** Redraw the gains before each press. Both models then give independent fair answers. Double disagreement occurs with probability $1/4$ in either model. This control illustrates how grossly the inference can fail when the duration of the hidden setting is assumed incorrectly.

**What this would establish.** It demonstrates a sharp loss of information in a controlled classical instrument. It does not establish a new physical interaction or validate the entire Bounded Observer programme. For an unknown device, a marked block could also expose a bad assumption about switching or detector errors. A genuine transfer to an unengineered system needs independent evidence for the duration of settings and a prediction fixed before examining the decisive data.

## Run a simulation

The [demonstration](R520-demo.py) uses standard Python 3.11. It generates synthetic signs under a masked choice, passes only the signs to the decision function and reveals the generator after scoring. It supports a broken-setting control. This is a reproducible demonstration of the rule inside one program. It supplies no independent blinding or physical evidence.

~~~text
python -B R520-demo.py
python -B R520-demo.py --seed 520
python -B R520-demo.py --seed 523 --control
python -B R520-demo.py --seed 521 --csv trial.csv
~~~

[Four replay examples](R520-demo.txt) use consecutive seeds 520 to 523 with the last used for the control. The CSV option creates a new file and refuses to overwrite an existing one.
