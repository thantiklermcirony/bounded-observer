# Can a recorder discover the waves that move it?

**Daniel John Murray · The Bounded Observer · R219 · 26 December 2026 · Research in progress**

[Try the recorder](index.html) · [Read the clock argument](Clock.md) · [Challenge the energy prediction](Price.md) · [Verification](Checks.md)

Imagine listening to waves with a device that also creates waves, takes energy from them and leaves a record of its own motion. How can it tell what came from the world and what came from the instrument?

In this model a line of moving material stores the oscillator's past. Its motion also damps the oscillator. The same physical interaction that writes the record therefore changes what gets recorded. We include that interaction in the inference. From one final snapshot an ideal reader can recover how the waves would have responded without the instrument, within a specified family of linear laws.

**The clock can recover a relation that it cannot turn into an absolute number.** The launch edge fixes the distance written into memory. A longer trial with proportionally slower processes can leave exactly the same record. The observer can still test whether the two fields share one propagation geometry. Neither seconds nor metres need to be supplied for that comparison. Several structural assumptions about the array remain.

## Where the earlier assumptions went

| Experimental question | Result within the model |
|---|---|
| What if the apparatus changes what it measures? | [The passive recorder](Apparatus.md) includes reciprocal coupling, a finite-energy launch and energy delivered to memory. The observer can infer the response of the uninstrumented medium. |
| What if the duration and speed of writing are unknown? | [The stored clock](Clock.md) recovers propagation in trial units from 490 scalar integrals. [One synthetic reconstruction](Experiment.md) also recovers 34 unknown spatial moments of the launch. |
| Could a better decoder always reveal more? | [The price of checking another link](Price.md) bounds the difference of the entire records before decoding. The three-link bound scales as duration to the power $27/2$. |
| Could ordinary filtering imitate the result? | [The pulse argument](Pulse.md) cancels a shared temporal response and fixed spatial blur. An unrestricted joint filter can make two different media indistinguishable. |
| Why does that comparison reveal a hidden field? | [The surface proof](Shape.md) turns the first hidden geometry into a positive test. An eighth spatial moment then tests whether another field can change the answer. |
| Is this inference stable? | [Error bounds](Error.md) control the future linear response at fixed bandwidth and time, uniformly over finite field counts under the stated bounds. [Finite windows](Windows.md) replace ideal traces by 970 weighted integrals. |
| Can local receivers do it? | [The arrival experiment](Traces.md) uses a short line and 30 weighted integrals for an isotropic two-wave class. Separate comparisons address clock offsets. |
| Can a nonlinearity hide after all linear tests pass? | [Nonlinear response](Nonlinear.md) gives a stopping rule for a linear reference with a polynomial degree bound. Other families defeat every fixed response-order cutoff or finite test list. |

These counts compare different tasks. In the mechanical experiment a known material timing convention and launch shape reduce the identification count to 25. A 26th combined check can certify the accessible linear law against larger systems on a bounded nondegenerate range. The 490-report version removes both calibration inputs using redundancy. For the common-filter experiment the apparatus is treated as an external convolution. Its count does not include fitting a mechanical recorder. Every count concerns real-valued spatial or temporal integrals, not individual sensor samples or bits.

## A test with a clear failure condition

Compare two known oscillator and wave chains that differ only in the last link. Hold the launch energy and gain fixed. If there are three wave fields, halving a sufficiently short trial should shrink the final displacement difference by a factor approaching $2^{13.5}$. The exact finite-time upper bound is [equation (1)](Price.md). A larger measured difference than allowed, after propagating the experimental uncertainties, challenges the equations or the assumed isolation of the link. This is a proposed test of the device model. It has not been run on physical apparatus.

## What remains supplied

A laboratory with a shared affine spatial chart, a simultaneous preparation and readout, a specified recorder architecture, bounded parameter ranges and a way to compare the stored integrals are still inputs. The model is classical. It gives neither a quantum limit on record formation nor a derivation of a unique world from bounded observation. The nonlinear tests require extra source control. The open physical question is whether the operations left to the reader can themselves be implemented with comparable finite resources.

The [17 Lean statements and four scripts](Checks.md) verify parts of the reasoning and numerical examples. The principal analytical results are drafts for review. The package contains no empirical observations.
