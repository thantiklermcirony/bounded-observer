# How can we tell what our instruments leave out?

**Daniel John Murray · Bounded Observer through R437 · 30 December 2026 · Research in progress**

[Try the experiment](Draft-R437/index.html) · [Read the theorem](Draft-R437/Bell.md) · [All proofs, assumptions and tests](Draft-R437/README.md) · [Earlier overview](Where-we-stand-R436.md)

Imagine a clock whose hands make one extra turn each minute. Look at it on the minute and it agrees with a good clock forever. Look halfway through and the hands point the other way. The mistake is real. Your routine hid it.

The harder question is what happens when the machine has a memory of its own, and you can only check one part of it. Can you distinguish a difference you just keep missing from one your equipment will never be able to reveal?

## What changed

We can answer that question for a finite quantum model. A comparison divides the possible internal states into two parts. On one part the laws agree under every permitted sequence of operations. The other part can eventually produce evidence against the proposed law. We derived the split and the best possible long-run miss probability for the specified access. A new control can move the boundary. A very weak one can change the eventual answer while barely changing any short experiment.

[The first proof](Draft-R437/Sector.lean) connects to the original return law. It establishes how the space of guaranteed agreement stops shrinking. To interpret this in a laboratory we additionally specify the interactions, timing and equipment. Those extra ingredients are among the most important open questions in the programme.

## The clock result

Give an observer access to a small system and a reference that runs alongside it. Leave everything else out of reach, with its history intact. In the ideal model, varying the time between two settings with an irrational ratio identifies exactly where a proposed law works for **all** times. The test identifies this mathematically through the probabilities of possible observations. A finite sequence of green lights cannot by itself establish perfect agreement.

[An example](Draft-R437/Clock.md) passes both timing checks with a miss probability above 99.9999999% per randomly selected visit while reversing the prediction at half a time unit. An interval of possible waits addresses this ambiguity. When the clock runs both systems at the right relative rates, the observer need not save each timestamp.

[Another example](Draft-R437/Peak.md) shows the cost. A particular hidden state makes an error certain to show up at the midpoint. A uniformly random wait catches it with probability one in a hundred. Even after a hundred such visits there is a **36.6%** chance of seeing no warning. The number of distinct frequencies puts a bound on how badly this can happen.

## Where the wider programme stands

| Question | Current result | What is still supplied or missing |
|---|---|---|
| What mathematical structure can returns have? | [The original law](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) characterizes finite complex trace representations | The law's assumptions and the physical realization of the commands |
| What can an observer learn about parts and interactions? | [R427](Draft-R427/Choice.md) gives an ambiguity and [R431](Draft-R431/README.md) shows how carefully chosen comparisons can resolve a specified prediction | Subsystems, access and dynamics still have to be justified |
| What must an observer spend to check a prediction? | [R435](Draft-R435/Window.md) prices one initial resource. [R436](Draft-R436/One.md) characterizes a different problem with a continuing hidden state | Replicas, preparations, fresh memory and calibration remain resources |
| What is permanently inaccessible? | [R437](Draft-R437/Main.md) identifies the part where two laws agree under all allowed actions. [A short record](Draft-R437/Envelope.md) can leave opposite futures possible | Turning exact probabilities into reliable evidence on a single history |
| What do these observations say about nature? | The models specify what a limited observer could test | A unique dynamics, spacetime and gravity from the same premises, particles and constants, cosmology, life and subjective experience are still unresolved |

Computing asks the same practical question whenever a program discards its past. Can two histories give the same saved result but require different answers later? Discovering that they can is a precise way to identify a missing measurement. The experimental contract for software differs from the physical one.

The most consequential next step is to put the source of the timing choices, the reference and the supply of fresh records inside the same system. Can they do the job for long enough before their own history compromises the test? The proofs above assume these resources. The calculations use synthetic systems and provide no physical confirmation of a theory of everything.
