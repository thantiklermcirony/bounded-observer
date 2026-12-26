# How five observers can run the test

**Daniel John Murray · The Bounded Observer · R233 · Finite measurement protocol**

[Guide](README.md) · [Geometry](Geometry.md) · [Messengers](Light.md) · [Expansion](Expansion.md) · [Checks](clock.py) · [Results](clock.txt)

## 1 · A joint test of a gravitational equation

Compare a reference expanding universe against the metric action

```math
 F(R)=R+\beta R^2/H_*^2,\qquad 1/4096\le|\beta|\le 1 .
```

Use a homogeneous isotropic spacetime with three-dimensional simply connected constant-curvature slices. The trial chooses its own spatial curvature, locations of all stations, expansion history, initial data and unobserved matter. Require positive expansion, a complete crossing and the source bound $S\ge(1-2^{-16})Y$ of [Expansion](Expansion.md). Keep fixed the clock response, the units and the apparatus rules below. We compare a specific complete output, a pass on every test, with the probability that any one trial could produce it.

**Conditional result.** Within the stated error model any such trial produces the complete pass with probability **below 0.71%**. In the exact flat target configuration the probability of failing to deliver a complete pass is **below 0.11%**. These are sampling bounds under idealized physical assumptions. They do not give posterior odds for theories. A run with missing data supplies no positive verdict.

If ten travel times agree sufficiently well with the reference pattern, space has to be close to flat. Within that curvature range, the expansion readings separate the specified rival laws. If a travel time disagrees significantly, that link already gives a test. The two conclusions use the **same** expansion history, clock scales and gravitating material.

## 2 · Internal units and signals

Use $`x=n/n_*=a^{-3}`$, a dimensionless comoving density ratio, and a common frequency $`H_*`$ with $`H_*^2=\kappa mn_*/3`$. The calibration fixes the gravitational coupling in the comparison. Proper time is $\tau$. The dimensionless conformal increment is

```math
 d\eta=H_*x^{1/3}d\tau .
```

Removing a common scale factor from the null paths makes their comoving speed one in this variable. All devices start locally at the same density threshold, $x=1536$. This synchrony uses homogeneity, comoving motion, identical thresholds and monotone expansion. A hidden offset in the rates would change the inference.

The reference has $`y=(H/H_*)^2=Y=x+x^2/576`$. Give the calibrated material and the massless particle bath the complementary stresses in [Light](Light.md). Their sum is precisely the reference source. Station labels and memories are energy-degenerate. The radiation already gravitates. Mark particles that are already there, leaving their momenta fixed. The finite receiver volume, tracer arrival statistics, relay timing and label operations are assumptions of the construction.

For every pair in the [ten-link pattern](Geometry.md), preassign one channel. Each outer site sends to $O$. The four side channels are $AB,BC,CD,DA$ and the diagonals $AC,BD$, with each pair directed from its first letter to its second. All launch at the initial threshold. The receiver tests its observed conformal delay $T$ against a target $L$ of $0.4,\ 0.4\sqrt2$ or $0.8$. Nobody supplies the actual interstation length or an angle measurement.

Use disjoint device volumes, shortest centre separations greater than $4\cdot10^{-8}$ and the aperture model of [Light](Light.md). At the reference, and for positive curvature whenever the shortest distance $D\le0.801$, the earliest marked arrival has $|T-D|\le10^{-7}$ outside the assigned fault budget. For nonpositive curvature every segment minimizes in the simply connected space form and the same error bound holds for **any** genuine arrival. If $D>0.801$, the lower travel bound $T\ge D-10^{-7}$ suffices for rejection at every target, even on a sphere with repeating rays. A detector retains the first genuine arrival. An unsuccessful link cannot count as passing.

## 3 · A coarse clock that cannot wrap around

If the wrong history adds four conformal time units, all the phase settings below come back to agreement. To remove this ambiguity include an independent monotone signal.

At each receiver per link initialize 1,024 flags. Each stays clear until its first event, with hazard rate $`H_* x^{1/3}`$ in proper time. Conditional on $T$, assume independent Poisson arrivals for these flags, independent of the marked signal. One rate model uses encounters in a homogeneous bath with number density proportional to $x$ and an effective cross section proportional to $x^{-2/3}$, with normalization fixed by the common frequency. This specifies the required response. It does not establish microscopic implementation or independence. Use degenerate one-use latches. Initial memories, available randomness and write dynamics are resources.

Pass this check if at least a quarter remain clear. The clear probability is $e^{-T}$. It exceeds 0.44 when $T\le0.801$ and is below 0.14 when $T\ge2$. For independent indicators the one-sided sample-mean tail for deviation $d$ is bounded by $\exp(-2N d^2)$. To see this, the log moment generating function of a centred indicator has value and slope zero at zero and second derivative equal to a tilted Bernoulli variance, at most $1/4$. Integrate twice and optimize the exponential Markov bound. Here $d\ge0.11$ and $N=1024$, so either unwanted outcome in the specified range has probability below $10^{-10}$.

## 4 · Fine measurement with 21 phase settings

For each of 15 independent banks per link, initialize 21 balanced two-level tags with gaps

```math
 \Delta_i=2\pi\,2^i H_* x^{1/3}/4,\qquad i=0,\ldots,20 .
```

A shared initial phase and a projection on the arrival event suffice. No switch that knows the true time of flight is needed. Each gap multiplies a fixed excitation projector minus half the identity. The balanced states have zero mean contribution to energy and pressure. The analysis assumes the coherent mean-source prescription in [Expansion](Expansion.md) and degenerate recording controls. On a measured tag both possible projected states remain balanced. We grant a common phase reference at preparation and calibrated local projectors at readout. The material energy of carriers is already included. No cost-free microscopic design of the controls is inferred.

Measure each tag in the basis containing its state at the target $L$. All 21 tags must pass for the bank to pass. With $t=\pi |T-L|/4$, the ideal pass amplitude in magnitude is

$$
 \left|\prod_{i=0}^{20}\cos(2^i t)\right|
 =\left|\frac{\sin(2^{21}t)}{2^{21}\sin t}\right| .
$$

Use the continuous product at any removable singularity. Assume absolute phase error at most $0.001$ radians per tag including basis settings, with independent product statistics given all errors and arrival times.

* If $|T-L|\le10^{-7}$, the bank pass probability is at least $`1-\sum_{i=0}^{20}(2^i\pi\,10^{-7}/4+0.0005)^2>0.98`$ by a union bound.
* If $|D-L|>2\cdot10^{-6}$, an arrival within the stated transport guarantees has $|T-L|\ge d=1.9\cdot10^{-6}$. For $T<2$, monotonicity on $[0,\pi/2]$ and the cubic sine bound give $\sin t\ge \sin(\pi d/4)>3d/4$. Telescoping the product of cosines adds at most $21/2000$ to its absolute amplitude. Thus a bank passes with probability at most $(1/(2^{21}\cdot3d/4)+21/2000)^2<0.12$. For $T\ge2$ the preceding flag test already controls false passes.

Require at least ten of the fifteen banks to pass. A mismatched link passes with probability at most $\binom{15}{10}(0.12)^{10}+10^{-10}$. A target link fails with probability at most $\binom{15}{6}(0.02)^6+10^{-10}$. The binomial factors count possible subsets of ten successes or six failures. There is no independence requirement between links.

## 5 · Deliver the comparison

The four outer stations send their results to $O$ by preassigned channels at $x=5$. Each word contains incoming-link verdicts, a completion flag and any desired check bits up to 128 bits. If a required event is missing at the send deadline, report incomplete. The centre also runs the 94-register expansion test. It accepts only after all required successful messages and the expansion pass have arrived by $x=1$. A watchdog that never sees a complete crossing supplies no verdict.

At the flat target, setting $t=x^{1/6}$ gives total conformal duration

```math
 \int_1^{1536^{1/6}}\frac{2\,dt}{t^2\sqrt{1+t^6/576}}>1.288 .
```

A lower sum through $13/4$ with step $1/64$ proves this. Since $1.30<5^{1/6}<1.31$, the final segment has length above 0.45 and below $2(1-1/1.31)$. Thus the outgoing segment exceeds 0.81. Even a diagonal requires only 0.8 in the target, and the return requires 0.4. Grant a processing time below 0.005 in conformal units for preparing the return word and for collecting the last messages. The positive delivery margin belongs to the reference only. No trial can pass on the basis of late or absent data.

## 6 · Add the error budgets

Use an aggregate allowance of $10^{-4}$ for timing-board faults, extra bit errors in the travel test, delivery and any control failures outside the stated phase budgets. This **additional assumption** is stricter than the illustrative per-channel ceiling in [Light](Light.md). For example choose the direct skewed launch case with detection loss below $10^{-6}$, at most $10^{-7}$ other fault probability per each of 522 channels, and at most $4\cdot10^{-5}$ for all remaining travel-board and control faults. The 94 expansion tags use their separate phase and bit allowances.

For any actual trial configuration there are two cases.

1. Some true distance lies outside tolerance. Fix one such link before sampling detector noise. A complete pass requires that link to pass. There is no search over noisy successes.
2. All ten true distances fit. [Geometry](Geometry.md) forces $|K|\le0.00134375$. [Expansion](Expansion.md) applies throughout this interval and bounds a complete expansion pass by $0.00694625$.

A conservative sum with the extra fault allowance gives a false pass bound below 0.0071. At the exact target the union bound over ten links, expansion rejection probability $0.0009635$ and other faults is below 0.0011. [The script](clock.py) checks the constants, timing windows and a repeated-phase failure case.

### What has been paid for

The specified test uses **3,150 travel-phase registers, 10,240 one-use flags and 94 expansion registers**, plus memories, controls and messenger channels. These are sufficient counts for a chosen design. Resource minima are unknown. The [transport calculation](light.txt) quotes at least $9.75\cdot10^{22}$ material carriers per aperture in its illustrative mean model. The rate and availability of coherent control, the stochastic guard, calibration at parts-per-million precision, and compensation of all stresses are substantial assumptions. The probabilities above are mathematical predictions for a specified model. No physical device or survey data were used.
