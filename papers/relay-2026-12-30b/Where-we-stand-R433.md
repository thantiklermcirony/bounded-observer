# What can an observer establish with two counters?

**Daniel John Murray · Bounded Observer through R433 · 30 December 2026 · Local research after the R431 preview**

[Why it works](Draft-R433/Paths.md) · [What to keep](Draft-R433/Record.md) · [Proof scope and code](Draft-R433/README.md) · [Replay](R433-replay.txt)

Imagine an observer with a proposed law for how the spins around it interact. The observer wants to know whether something it cannot see could make those predictions fail later. After each test it can keep just two integers. One counts all scheduled trials. The other adds a plus one, a minus one or a zero.

Those two integers can support a confidence bound on **every later normalized trace response** of the identified spins in the model. They need not reveal which interaction caused a failure.

## How the question gets smaller

[R432](Draft-R432/README.md) restricted each comparison to at most two spins on either side. The full calculation can demand a huge number of trials. Here the observer permits the occasional larger comparison. It follows a randomly chosen sequence of proposed interactions to decide which input to prepare. A long sequence is unlikely. Under one design the intended input parity involves at most 1.443 spins on average per scheduled trial, including early stops. The observer waits for the last of a group of independent alarms and measures one spin. The experiment uses time without having to save a numerical timestamp.

One mathematical number controls the whole prediction error. If the mean deficit is $q$ for $n$ spins and the observation window lasts $h$, the trace response error at a time $T$ is at most
$$
 3\sqrt{n q}\max(1,|T|/h).
$$
Even one slowly rotating spin among many otherwise motionless ones can approach this bound at and beyond the window. The factor three there cannot be improved from this statistic alone.

## Why the result has a boundary

For ten spins and predictions one window ahead within 0.1, a conservative calculation gives about 4.59 billion ideal independent trials at 95% confidence. That is an upper bound on what would suffice, far from a practical demonstration. The two counters exclude the work to generate questions, reset the apparatus, prepare the states and calibrate the alarms.

The assumptions include a time-independent finite Hamiltonian, faithful normalized trace including the hidden system, a proposed pair law fixed before testing, controllable Pauli preparations and calibrated continuous waits. A finite list of digital delays can be fooled by arbitrarily fast hidden motion. The central question now is what physical system can support that timing contract. The mathematics makes that dependency visible. It does not establish a universal physical dynamics or a theory of subjective experience.
