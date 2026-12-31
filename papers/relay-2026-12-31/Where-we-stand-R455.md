# When a pattern needs both energy and memory

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Local result for review**

[Guide and tests](Draft-R455/README.md) · [Energy witness](Draft-R455/Main.md) · [Stream theorem](Draft-R455/Stream.md) · [Earlier result](Where-we-stand-R454.md)

Imagine a machine that receives a fair coin every second and returns a stream that looks like independent coins landing heads three quarters of the time. Imagine heads also costs more energy. Where does the extra energy come from? And where did the missing randomness go?

## Two experiments

**Change the instrument.** A familiar rule such as decay favours one state. Reverse the energy ordering while insisting the same decay rule continues to hold. Begin with both states equally likely. At unit decay rate over one unit of time, even allowing ten percentage points of error, the joint source and interaction must have enough extractable energy for **21.6% of the imposed gap**. If they do not, the rule has to change or the description has left out an input. The [proof](Draft-R455/Main.md) gives a way to choose such a test for any fixed finite quantum Markov law that moves a fully randomized state.

**Use one machine repeatedly.** Give the same finite device independent randomized inputs with a fixed energy ordering. Demand the correct joint distribution of the entire outgoing sequence, including independence. For a 75–25 stream with the higher-energy state favoured, the [written construction](Draft-R455/Stream.md) approaches all three limits together.

| Cost per output in a long sequence | Limiting minimum |
|---|---:|
| Private storage, measured by the base-two logarithm of device dimension | 0.188722 bits |
| Initial energy extractable by a unitary | 0.25 energy gaps |
| Full energy range of the source divided by sequence length | 0.25 energy gaps |

Reverse which state is favoured and the memory requirement stays the same. The starting energy requirement per output drops to zero. The source needs room to absorb energy instead. Remove the energy difference entirely and only the memory cost remains in these rates.

## What the machine actually keeps

The device releases a prepared block while collecting the next inputs. It can map many incoming sequences to the same outgoing sequence, provided it keeps an index saying which one it received. That index lets the complete operation run backward. A battery covers changes in energy and a counter selects the next slot. Their states count too.

The finite overhead can be substantial. With 65,536 outputs one implementation allows about 0.394 bits of storage and 0.502 gaps of starting energy per output, with a calculated bound of 0.0136 on the joint distribution error, rounded. These are exact grouped counts followed by numerical display, not a physical run. A [separate small simulation](Draft-R455/Bank.md) keeps the entire quantum output and checks where a limited energy supply starts to fail.

## Who moves the inputs?

[The clock construction](Draft-R455/Clock.md) puts all randomized inputs in place from the start. One constant generator handles the sequence. Its private clock costs only a logarithmic number of bits in the run length. We can copy each answer in a time window with a bound on how much this disturbs later outputs. The tradeoff is speed. The example gives the clock a running time growing as the square of the number of outputs times its logarithm.

## Where the argument stops

The second experiment fixes the output law and incoming states. It does not reproduce the first experiment across changing controls. Time, prepositioned inputs, an initial clock position, quantum dynamics and the questions asked are supplied. The device can use complicated internal operations. The next test is whether strictly local interactions can sustain the same costs and leave the answers readable.

[Earlier work](Draft-R455/Context.md) establishes the underlying entropy and energy principles. Fourteen selected statements have Lean checks. Four scripts check finite cases. The general argument is on paper for outside review. No laboratory data or claim of priority is included.
