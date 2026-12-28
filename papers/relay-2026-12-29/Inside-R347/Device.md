# Can one physical memory bind four separate records?

**Daniel John Murray · Bounded Observer · R347 · Proposed experiment**

[Move the setting](index.html) · [Simulation](device.py) · [Output](device.txt) · [Scalar checks](Signal.lean) · [General theorem](Paper.md)

An ordinary clock might give four probes a secret common timetable. With trusted record measurements there is a way to exclude **every purely classical connection between the first two probes and the last two**, even a connection that responds to previous inputs. It requires fresh independent probes, no extra carrier crossing the cut, and no shared entanglement. This calculation supplies an explicit test in a number-conserving model. No apparatus has been built.

## The prediction before the mechanism

Measure each bit as a sign. $Z$ is the occupied rail and $Y$ is the occupied rail after a fixed quarter-turn exchange. Use separate identically prepared runs for incompatible measurements. Let

$$
u=\langle Y_1\rangle,\quad C_1=\langle Y_1 Z_2 Y_3\rangle,\quad C_2=\langle Y_2 Z_3 Y_4\rangle .
$$

The specified interaction predicts $C_1=C_2=(1-u)^3$ without fitting another parameter. A classical link implies $|C_1+C_2|\le 1$. Thus $u<1-2^{-1/3}$ is the predicted region of violation. The test is to measure the correlations separately after estimating $u$, with a fixed protocol. The value of $u$ on its own cannot establish a violation. The curve is insensitive to the sign of the interaction and periodic in its strength.

**Why a classical link stops at one.** Across $12|34$, a classical message with arbitrary prearranged randomness leaves a convex mixture of product states. On the first pair $Y_1 Z_2$ and $Y_2$ anticommute and square to identity. So do $Y_3$ and $Z_3 Y_4$ on the second pair. For either pair, every real unit linear combination of the two observables squares to identity. Its expectation has magnitude at most one. Hence each two-component vector of expectations has length at most one. For a product state the sum is their dot product. Mixing preserves both bounds. Untrusted readout settings or a direct connection between the two halves invalidate this argument. This is an entanglement witness, not a device-independent Bell test.

## Build the sequence from the same bond

Use twelve sites arranged into six pairs numbered 0 through 5. Occupying the low or high rail of a pair represents a bit. Put four probe bits in pairs 0 through 3, a two-state memory in pair 4 and leave pair 5 vacant. Work in the five-particle sector of dimension 792. Every switched bond has generator, in exchange units,

$$
h_{ij}=|10\rangle\langle01|+|01\rangle\langle10|+\Delta n_i n_j .
$$

Use positive durations and switch other bonds off. The same $\Delta$ occurs everywhere. Each probe starts in the low rail, then receives $R=(I-iX)/\sqrt{2}$ by running its bond for $\pi/4$. The memory begins at $I/2$. The following three operations make one step.

1. Couple the high rail of pair 0 to the high rail of pair 4 for $\pi$. A single occupation returns with sign $-1$. Two occupations acquire $\alpha=e^{-i\pi\Delta}$.
2. Turn the memory by $R$.
3. Move the entire pair encoding through the vacancy in order $0\to5,\ 1\to0,\ 2\to1,\ 3\to2,\ 5\to3$. Each move exchanges corresponding rails for $\pi/2$. Each target is empty. The phase is common to both rails and independent of $\Delta$.

After four steps the original order is restored and every probe has met the memory once. End the run here for the witness. A further $R$ before an occupation measurement gives $R^\dagger Z R=Y$.

Each bond preserves total occupation and hence a bare energy proportional to occupation. This leaves the timing, switching work, prepared probes and final reading as supplied resources. The calculation does not show a closed machine paying for its own preparation and erasure. The moving probes are assumed to be isolated from each other by the exact vacancy transfers. Imperfect transfers could supply a bypass.

## Derive the cubic

Ignore the common transport phase. A step controlled by the probe has memory blocks $B=RZ$ and $BW$ with $W=\mathrm{diag}(-1,-\alpha)$. Here $B^2=I$. Removing the overall rotation makes successive kicks alternate between $W$ and $V=B^\dagger W B$. Set $\phi=\pi\Delta/2$ and $p=\sin^2\phi$. Then

$$
H=(W+W^\dagger)/2=\mathrm{diag}(-1,2p-1),\qquad |V_{01}|^2=|V_{10}|^2=p.
$$

In the basis where each freshly turned probe is $|+\rangle$, physical $Y$ is $-X$ and $Z$ is unchanged. For a kick $W$ the $X$-weighted update on a memory matrix $D$ is $(WD+DW^\dagger)/2$. The $Z$-weighted update is $(D-WDW^\dagger)/2$. Ignoring the probe takes their unweighted branch average $(D+WDW^\dagger)/2$, which fixes $I/2$. Applying these rules in order and using the common conjugation by $B$ to shift the triple by one gives

$$
u=-\mathrm{tr}(H)/2=\cos^2\phi,\quad C_1=C_2=\mathrm{tr}[H(H-VHV^\dagger)]/4=p(2p)^2/4=p^3 .
$$

[Signal.lean](Signal.lean) checks the scalar reduction, including the bound under the two unit-disk hypotheses. [device.py](device.py) evolves all 792 components without assuming the effective kick form and checks 65 strengths, using actual rail readout sequences.

## What the memory carries

At odd integral $\Delta$, $W=-Z$ and $V=Y$ are anticommuting involutions. A path $a,b,c,d$ through four probes has memory factor $(-1)^{bc} V^{b\oplus d} W^{a\oplus c}$. With $I/2$ on the memory, two paths interfere only when both parity labels match. Including the phases of the initial probes gives the density matrix

$$
(I+Y_1 Z_2 Y_3)(I+Y_2 Z_3 Y_4)/16 .
$$

The two commuting signs are fixed to $+1$. Apply the phase gate $\mathrm{diag}(1,i)$ everywhere, Hadamard on probes 1 and 4, controlled NOT from 1 to 2 and 4 to 3, then Hadamard on 3. Within the two separate laboratories this leaves a Bell pair on probes 2 and 3 and independent maximally mixed outer bits. This decoder is an algebraic diagnostic. The basic witness uses only the occupation readouts above.

For general $\Delta$, the probe states marking the two possible incoming memory rails are the columns of

```math
M=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\ i&i\alpha\end{pmatrix}.
```

When $\Delta$ is not even integral, a local success operator $`\sqrt{1-|\cos\phi|}\,M^{-1}`$ is a contraction because the smaller Gram eigenvalue is $1-|\cos\phi|$. It maps each output column to the corresponding orthogonal marker with the same amplitude. The residual rail-dependent sign and memory rotation are exactly $B$. The four markers are therefore locally unitarily equivalent to the odd case with joint probability $(1-|\cos\phi|)^4$. The simulation verifies success and a negative partial transpose at 62 nondegenerate settings. At even integers the columns coincide and the memory decouples from the probes. The inverse filter requires calibration and becomes inefficient close to that limit.

## Timing, reuse and statistical control

At odd strength, each conditional four-step memory factor has fourth power identity. With the common transfer phase restored the 16-step operator is identity on the entire 32-dimensional code. For the specified mixed start the signs also return at step 12. An auxiliary one-particle hand on eight sites can mark steps congruent to 4 modulo 8 by applying the adjacent swaps from last bond to first each tick. This shifts the position by one up to phases. A uniform mixture over a 16-step orbit gives a marked fraction $2/16$. These statements refer to unmeasured evolution. Reusing the same probes creates another path across time. Only the first four steps justify the single-pass witness.

The deterministic timing sensitivity calculation uses $\Delta=1$ and changes the contact duration only. With a 5 percent error, simulated leakage is about 0.048 and the sum falls to about 1.869. Code failures contribute zero to these illustrative scores. A global code check is itself a possible extra connection. An experiment must bound leakage, crosstalk, measurement error and the influence of the switches independently.

With two independent samples of $n$ scores each in $[-1,1]$, a common preparation distribution and the classical upper bound, Hoeffding's inequality gives probability at most $\exp[-n(\tau-1)^2/4]$ of exceeding a predeclared sum $\tau>1$. A one-sided level of 0.01 at 1.5 requires 74 runs per setting by this bound. This controls the ideal false-positive probability only. It says nothing about detection power after systematic error, repeated searching or conditioning. Randomly assign settings independently of preparation and keep all outcomes. Use another sample for the cubic calibration.

The [published laboratory comparison](Bethke.md) measures a related dependence on an intermediate operation. It lacks the four retained probes and this two-setting separation test. The present prediction is shared with conventional quantum mechanics.
