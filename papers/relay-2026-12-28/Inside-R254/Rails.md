# Two laboratories, two carriers and four return times

**Daniel John Murray · The Bounded Observer · R254 · 27 December 2026 · Research draft**

[Study guide](README.md) · [Reversible simulation](rails.py) · [Recorded checks](rails.txt)

Two laboratories send bits, correct errors, keep records and compare their clock rates. Every operation follows one fixed reversible update. The laboratories agree that one carrier takes twice as long as the other. Both mixed trips tie. What, then, can a tie establish?

## 1 · What the four trips measure

Write $f_+,s_+$ for the times from A to B on the two carriers and $f_-,s_-$ for the times back. Include any fixed waiting at the ports. Assume the durations are stationary and the relay uses the chosen return carrier immediately, independently of the outward carrier. In common update units the return times form a table.

| Outward leg | Return F | Return S |
|---|---:|---:|
| F | $FF=f_++f_-$ | $FS=f_++s_-$ |
| S | $SF=s_++f_-$ | $SS=s_++s_-$ |

One clock measures the whole table up to one positive factor. Subtraction gives

$$
SF-FF=s_+-f_+,\qquad FS-FF=s_--f_-.
$$

Thus **comparing a mixed trip with a pure trip tests one direction at a time**. The mixed trips tie each other when the two directional differences agree. The pure trips tie each other when the differences sum to zero. Both ties together force both differences to vanish. Equivalently, if the two pure echoes agree, one mixed echo matching them suffices. The fourth entry must obey $FF+SS=FS+SF$. Failure of this sum rule rules out the additive table for those readings.

The simulation gives the following results at A for seven edges and three local counts per update.

| Equipment | FF | FS | SF | SS |
|---|---:|---:|---:|---:|
| Direct ports | 42 | 63 | 63 | 84 |
| Extra waits of 6 and 8 updates on F from A and B respectively | 84 | 81 | 87 | 84 |
| Extra waits of 7 updates on F in both directions | 84 | 84 | 84 | 84 |

All three rows use identical bulk motion. The middle row shows why pure echoes alone miss a directional difference. In the last row the **complete routes** agree even though the underlying carriers remain different. Inferring a common propagation law requires control over the ports and the task defining earliest arrival.

## 2 · The physical model

Take a path of $m$ edges with a laboratory at each end. Each laboratory launches four labelled packets together, one per table entry. The eight circuits have separate storage. Each edge takes one update on F and two on S. The extra stage on S holds the packet at the same vertex for an update. Optional port waits are additional local stages. A rotation of each circuit moves every packet one stage forward, crossing at most one edge. The endpoints belong to the circuit.

Each clock adds its own odd rate, 3 or 5, modulo 512. Its reading addresses a local tape. The initial preparation sets the clock offsets, launch addresses, messages and blank memory. The two labs start their launches at different updates. At every step the same gates act.

1. The source swaps its port word with its current tape slot. One slot contains a prepared launch. A blank later slot catches the return.
2. The peer swaps the arriving word into its own current slot. It computes an acknowledgement from the stored word and its clock, then XORs the acknowledgement into the port. On a fresh slot this sends a corrected copy with a timestamp.
3. An interior gate on each leg can flip one of three payload bits when the packet is present. The peer and source use majority decoding. The presence flag, clocks, timestamp, program and memory are trusted.
4. At 300 local counts after launch each laboratory XORs its comparison into a result register and swaps its working tapes with prepared spare tapes. The circuits then advance and the clocks increment.

The endpoint and interior gates act on distinct stages. To invert an update, decrement clocks, rotate back, undo the bank swaps and result XOR, then undo the port gates. In particular the peer XOR is undone **before** removing the stored original. Majority decoding never destroys the raw word. The map is a permutation even on malformed inputs. No controller intervenes during the forward run.

The model grants a common discrete update law, a fixed graph and large finite gates within each laboratory. It supplies no Euclidean metric. The table test itself requires only co-located launch and return records. With direct ports a changed payload cannot reach the opposite laboratory in fewer than $m$ updates, since influences cross at most one edge per update. F attains this bound. The S circuit alone takes $2m$. An observer free to choose either carrier can use the fast route for either bit value.

## 3 · Calibration without an agreed clock origin

Compare SF and FF. Their return legs are identical. The separation of their arrival times at the peer equals the separation of their return times at home in update units. The ratio of the two absolute clock differences is therefore the peer rate divided by the home rate whenever the separation is nonzero. The local circuit stores numerator and denominator. For the direct seven-edge trial A reads $5/3$ and B reads $3/5$. When every trip ties, this comparison yields $0/0$ and supplies no calibration.

The tests keep round trips below 300 local counts and the calibration differences below half a clock period. Clock wrap is handled by modular subtraction. The measured rate ratio does not fix a one-way time origin. In a separate control both carriers wait one update at each end. Change the waits to two at A and zero at B. Delay B's launch by one update and decrease B's clock origin by one update's worth of counts. Every recorded event at B moves one update later with its local reading unchanged. Every recorded event at A keeps its time. The launch labels, raw records and results agree exactly. Access to another shared time reference would change this comparison.

## 4 · What reset costs

After 512 updates the clocks, working tapes and empty wires have returned to their initial states. The spare banks now hold the previous records, and the results remain available. Repetition with fresh storage requires more prepared banks or a reversible way to dispose of those records. Running the mathematical inverse restores the entire initial state and removes the answer.

Each word uses 13 bits. Sixteen working tapes and sixteen spare tapes of 512 words use 212,992 bits, plus 120 result bits for both laboratories. This accounts for tape and result capacity only. The wires, clocks, launch controls and circuitry also require resources. The design makes no claim of minimal cost. A reversible correction gate taking any three-bit word to its majority codeword must distinguish four possible inputs for each output, requiring at least four residual states if no other record distinguishes the inputs.

The [script](rails.py) checks 96 full periods and their inverses across three path lengths, both clock assignments and all sixteen pairs of payload fault masks. It also exercises arbitrary nonblank data and the timing controls above. The checks concern an explicit finite machine. They supply neither a microscopic Hamiltonian nor the continuum and moving-laboratory premises of the cone argument.
