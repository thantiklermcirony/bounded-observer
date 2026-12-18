# Count active crossings by exchanging records

**Proposed mathematical extension** · [Twelve declarations](../echo.md) · [Lean source](LinkEcho.lean) · [Workflow](../../.github/workflows/echo-proof.yml) · [Numerical experiment](../../observatory/echo/README.md)

Each endpoint carries a bit marking its side of a boundary. Give every endpoint its own copy of one of two normalized real record states with inner product *r*. The model exchanges the two records on a live link and leaves a dormant link alone. How much of the original joint record remains after all these exchanges?

## What follows under these premises

* **One link.** The coordinate calculation in `factor` and `one_link` gives a factor of 1 for a dormant link or equal labels. A live link with different labels contributes *r*².
* **A finite web.** Set *x* = *r*². With product preparation and *K* active crossings, `product_law` gives the overlap *xᴷ*. The code uses one list entry per link.
* **Random activity.** For a finite weighted set of switch configurations the return is a polynomial *P(x)*. The general result allows correlated switches. The two identities `difference_at_one` and `mean_at_one` give *P(x) − P(1) = (x − 1) S(x)* and *S(1) = Σ wK*. With probability weights this coefficient is the mean live count. Reading it as a derivative over the reals uses continuity of the polynomial.
* **Independent loading.** If each crossing is active independently with probability *p*, the recurrence in `independent_law` gives *(1 − p + px)ᵐ* for *m* crossings. The six-link return minus the four-link return factors as *(x − 1)p(2 + p(x − 1))(1 − p + px)⁴*. Its linear coefficient at one is *2p*.

These are algebraic proofs over a commutative ring, interpreted here with real coordinates. The labels, switch operation and endpoint preparation are explicit inputs. A local observer’s ability to construct the labels, implement the exchanges, or measure the global overlap requires separate justification. No identification with physical distance, energy or gravity is made. The proof has no entry in the programme claims ledger.

## Replay locally

With Lean 4.37.0-rc2 available, run from the repository root.

```sh
lean proofs/echo/LinkEcho.lean
python proofs/build_index.py --check --verify-echo
```

The self-contained source imports only `Std`. A direct Lean run reports the axioms of eight selected results. The second command checks the directory, supplies print commands for **all twelve** results in memory, treats warnings as errors, and checks each axiom report against `propext`, `Classical.choice` and `Quot.sound`. It selects the pinned toolchain when using Elan. To use a direct executable, set `LEAN_BIN` to its path.

The [earlier counting theorem](../../papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L952-L959) uses a separate assumption about the number of ways per link. The present computation concerns what the stipulated exchange returns. The relation between these experiments remains open.
