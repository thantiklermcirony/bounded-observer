# A clock that looks random

**Daniel John Murray · The Bounded Observer · R268 · 27 December 2026 UTC · Local research edition**

[Interactive experiment](index.html) · [Fixed-clock theorem](Shell.md) · [Two signals](Meeting.md) · [How to reproduce](Checks.md)

A signal travels on a line. If it moves one site per tick it alternates between even and odd sites. Give it a coherent chance to pause. At the end ask whether its displacement is still in step with the ticks.

After a long flight either answer appears about half the time, even in each ordinary speed bin. Now mark the screen according to a phase calculated from the first two ticks of separate calibration runs. At the measured endpoint, compare the mark with the answer. In one simulated walk the agreement is **79.2% at tick 131,072**. That is a correlation between two functions of a recorded endpoint. The observer does not know the endpoint in advance.

## What the calculation separates

**How far the signal spreads** and **how its phase advances** have different parameters. The walk can stay fixed throughout the experiment. After calibration at rest, different carriers can share a phase law on their common speeds even if they produce very different-looking records.

Write $M$ for the rest angle per tick and $v$ for speed in links per tick. The phase in the signal is twice the tick count times

$$
A_M(v)=\arcsin\frac{\sin M}{\sqrt{1-v^2}}-
v\arcsin\frac{v\tan M}{\sqrt{1-v^2}} .
$$

For small positive $M$, the ratio $A_M/M$ approaches $\sqrt{1-v^2}$. For every allowed nonzero speed and positive rest angle it is strictly smaller. The [Lean source](Record.lean) checks the derivative of this actual function and the strict inequality. The calculation with stationary phases identifies the formula in a statistical measurement. That argument remains on paper.

The associated sine coordinates give a familiar discrete Dirac dispersion relation exactly. [Shell §4](Shell.md) explains the precedent and why substituting those coordinates directly into the phase gives a different prediction. A change of variables can preserve an equation and change what a particular instrument would read.

## Four studies

| Question | Finding | Replay |
|---|---|---|
| [Can the walk stay fixed?](Shell.md) | A phase chosen using the short counts recovers nonzero correlation. Any other fixed rest setting in the specified family loses the correlation in the long run. | [shell.txt](shell.txt) |
| [What remains without the screen pattern?](Fixed.md) | The mean parity fades, but exact late means still determine the individual settings through their frequencies and amplitudes. This assumes an ideal infinite sequence. | [fixed.txt](fixed.txt) |
| [How much must the reader remember?](Recover.md) | In a separate limit of weakening pauses and growing exposure, optimal binary agreement tends to 81.8%. The resolution and digital calibration cost grow. | [recover.txt](recover.txt) |
| [What survives a meeting?](Meeting.md) | Under vanishing stay, even two fast matched clocks average independently at a wide detector. Same-site selection can hide half the events. The finite samples still show size effects. | [meeting.txt](meeting.txt) |

## What has been assumed?

A [finite route to the two directions](Basis.md) uses the return law and extra support conditions. This study assumes that update rule is homogeneous and unitary on a line with shared ticks and preserved coherence. A long flight needs a large enough room. The [local measurements](Counts.md), [earlier finite-exposure argument](Parity.md) and [first-contact calculation](Contact.md) are included.

There is no empirical determination of a microscopic tick, no evidence here for a discrepancy in real clocks and no derivation of universal spacetime dynamics. A key question is whether an independent physical clock can supply the reference used by the observer without being assigned the answer in advance.
