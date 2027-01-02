# What can light reveal by disturbing a gas?

**Bounded Observer · R593 · 2 January 2027 UTC · Local research edition**

[Try three comparisons](R593-light.html) · [Technical guide](Draft-R593/README.md) · [Strict replay](R593-replay.txt) · [Previous step](Where-we-stand-R592.md)

Imagine two rooms filled with particles moving at the same speed. In one, the particles fly in every direction. In the other, they follow just four directions, pointing from the centre of a regular tetrahedron to its corners. Balance the populations. Both rooms have the same energy, no net push and the same pressure in every direction.

Now give each room an ideal instrument that can follow the expansion of space with unlimited precision. In the homogeneous, freely streaming model studied here, **even a perfect history of that expansion cannot tell the rooms apart**. The four preferred directions are real. They leave no trace in that reading.

## Where the information comes from

Put two equally bright beams travelling in opposite directions into each preparation. They carry energy while their momenta cancel. Their gravity makes the expansion slightly different along the beam axis. The moving particles respond differently depending on the directions in which they travel. That changes their stress, which changes the geometry and, in turn, the frequency of the light.

The observer gains information through a change the probe makes to the system. To interpret it, we have to include the probe's energy in the initial conditions. The instrument used to interpret the frequency is still idealized.

- **A finite example.** Rotate the four directions relative to the beam. In one calibration, the two frequency ratios first differ by $t^4/567$ in magnitude. At model time $1/8$ the [bounded calculation](Draft-R593/moments.txt) puts their gap between 0.211 and 0.216 parts per million of the initial frequency. The estimate includes the higher-order terms.
- **Reconstruction.** In a separate calibration, nine pairs of frequency histories and the known lower moments were enough to [recover all 15 fourth-order differences](Draft-R593/recover.txt) exactly. Six relations link those fifteen numbers. The inverse calculation received no particle directions. A [general argument](Draft-R593/Moments.md) extends this to all even orders with ideal repeated preparations and increasingly precise readings.
- **A limit.** Think of drawing a line through each particle's direction, then putting an arrow on it. The ideal experiment can recover the weighted lines. It can miss how many particles travel each way. Five different arrangements of the arrows, all with zero total momentum, give the same gravitational data in this setup. Turning up the brightness cannot resolve them.

These are mathematical experiments in a specified universe. They assume homogeneous matter on one known speed shell, a calibrated source and Einstein evolution. The ideal beams fill space in the model. The calculation does not predict a detectable effect from shining an ordinary laser into a box.

## How this fits the larger question

We need to know both what physics allows a measuring device to do and what the possible measurements imply about physics. Here the two directions have different evidence.

**From gravity to records.** A [finite collision device](Draft-R593/Elastic.md) produces seven different pressures at the same energy and momentum. Use these as initial conditions in a [separate gravitational calculation](Draft-R593/Seven.md). One frequency reading at a known time separates all seven within the stated error budget. In that example, leaving out the energy of the light shifts every answer by more than the smallest gap between answers. A [quantum test](Draft-R593/Return.md) bounds how much information can survive when one tries to restore the control program coherently.

**From records to gravity.** A [separate conditional theorem](Draft-R593/Fork.md) starts without fixing a stress–curvature law. With its four-dimensional geometry, conservation and repeatable pressure controls, departure from the Einstein form requires a specific alternative. Two independent stress readings must be able to change while all twenty curvature components stay fixed. Whether the controls exist and whether the alternative is possible in our universe remain open. The gas example assumes Einstein's equation and therefore cannot settle this question.

**The next decisive comparison** is to take two of the invisible arrow arrangements and specify a physical reader that can tell them apart. Include its reference direction, recoil, clock and memory in the same evolution. A mere change of coordinates applied to the whole experiment cannot build that reader.

## What was checked

All twelve computational transcripts replayed. Three Lean files checked twenty supporting declarations. The all-orders argument, the gravitational reduction and the physical availability of the preparations still require independent scrutiny. [Scope and reproduction instructions](Draft-R593/README.md#verification)
