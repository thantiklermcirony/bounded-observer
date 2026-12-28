# Related work and what is assumed here

**R330 · Reading notes** · [Overview](README.md)

This is a mathematical working study. No priority claim or independent scientific review is implied.

## The instrument

Bounds on the fastest possible subspace motion are established mathematics. Albeverio and Motovilov give the angular bound in terms of the coupling out of a subspace in [Optimal bounds on the speed of subspace evolution](https://arxiv.org/abs/2111.05677). [Switch](Switch.md) uses a quarter turn in a specified two-setting Hamiltonian and asks which pairs of generators saturate it. The stability estimate uses a real unit sphere in state space. It says nothing about whether physical space has a Euclidean metric.

A test depends on which operations are available. Bluhm, Caro and Oufkir study locality testing given access to time evolution in [Hamiltonian Property Testing](https://arxiv.org/abs/2403.02968). The present apparatus requires extra access. It couples coherently and continuously between physical settings with a known identification. An isolated unitary gate at clock boundaries does not supply this coupling.

Time-independent controllers, clocks and pointers have a substantial literature. Related constructions include [de Falco and Tamascelli on a Feynman computer](https://arxiv.org/abs/quant-ph/0610130), [Nagaj on a clock with switches](https://arxiv.org/abs/0908.4219) and [Gisin and Zambrini Cruzeiro on a clock and measurement apparatus](https://arxiv.org/abs/1709.10472). The weighted path in [Marks](Marks.md) uses the spin-chain transfer of [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131). Here the first position change also exchanges the two physical settings. The proof retains both the altered first link and leakage into excited states.

## Ground energies

Subtracting two single changes to isolate their interaction has precedents in Casimir physics. For scattering and determinant methods see [Kenneth and Klich](https://arxiv.org/abs/0707.4017). For impurities in a phonon chain see [Rodin](https://arxiv.org/abs/1908.02006). The sign, constants and graph in [Four](Four.md) follow from a particular filled negative band. They do not furnish a universal sign of a force. The spring example in [Offset](Offset.md) uses oscillator ladders and a different sign.

[Branch](Branch.md) uses continuation of algebraic eigenvalues of a finite matrix, as covered in [Kato, Perturbation Theory for Linear Operators, Chapter II, §1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kato1.pdf#page=87). The test here uses the position of a simple zero as a function of a remote control and the fact that both selected energies must be ground energies.

## How this extends the programme

[R322](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R322/README.md) exposed whole-tick ambiguity. [R323](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R323/README.md) added a fixed switch and identified hidden real-time differences. [R325](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R325/README.md) separated the cost of writing, reading and resetting. The local studies R327–R329 examined initial order, source access, bandwidth and motion between readings.

Here the common static apparatus, initialized registers and permitted source settings are specified. The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) does not yet derive these physical inputs. The general comparison test, the long-time tape and the energy-sensitive chain are three devices. Only the chain with its weighted memory is one combined construction for the four-setting proposal.
