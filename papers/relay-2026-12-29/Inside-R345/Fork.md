# Eight fixed exchanges make a record on a four-spin star

**Daniel John Murray · Bounded Observer · R345 · Programmed construction**

[Lean proof](Fork.lean) · [Lean log](Fork-log.txt) · [Exact search](fork.py) · [Replay](fork.txt)

A four-spin star can put a perfect occupation record on one initially empty spin while restoring the original data occupation. Every operation is the same two-spin gate. **Eight applications are necessary and sufficient** on this star with a fixed, fully separable blank shared by the two inputs. The schedule is supplied.

## The apparatus

Label the hub 0. Leaves 1, 2 and 3 are the data, helper and record. A digit $j$ means apply $G$ to edge $(0,j)$. Equal occupations are fixed. On an unequal pair,

$$
G|01\rangle = (|01\rangle+i|10\rangle)/\sqrt2,\qquad
G|10\rangle = (|10\rangle+i|01\rangle)/\sqrt2.
$$

These columns are orthonormal. At every step total occupation is conserved. Use ket order **hub, data, helper, record**. The hub begins occupied. The helper and record begin empty. Use the following word in time order, from left to right.

```text
2   1 1   3 3   2 2   1
```

The exact action is

$$
|1000\rangle\longmapsto -|1000\rangle,\qquad
|1100\rangle\longmapsto i|0101\rangle.
$$

Thus the output has data $b$, record $b$, helper zero and hub $1-b$. Occupation of the original data spin can change **during** the word. The nondemolition property here means that the final data occupation agrees with the initial eigenvalue. For input amplitudes $a,b$ the output is $-a|1000\rangle+ib|0101\rangle$. Reading the record gives the initial occupation probabilities. Tracing out the other sites removes the data coherence. This operation does not clone an arbitrary quantum state.

## Why it works

A doubled gate $G^2$ swaps unequal occupations with factor $i$ and leaves equal occupations alone. The first gate splits the hub occupation between two paths. The three doubled gates exchange occupations on edges 1, 3 and 2. Just before the final gate the two inputs have become

$$
\frac{-|1000\rangle+i|0100\rangle}{\sqrt2},\qquad
\frac{|1001\rangle+i|0101\rangle}{\sqrt2}.
$$

The relative phase has changed with the data. The last gate cancels the wrong data value in each branch. No auxiliary phase rotation, inverse gate, postselection or intermediate measurement appears. The seven results in [Fork.lean](Fork.lean) verify this word, including its action on arbitrary input amplitudes. The shortest-length claim uses the separate finite search below.

## Why seven applications cannot suffice

For each word, choose any of the four data sites, any of the eight occupation blanks on the other sites, any of the three distinct record sites and either polarity. The record is allowed to be initially occupied. After the word require the data bit to be correct for both inputs, and the record bit to have a single fixed polarity for both. The other output sites are unconstrained and may be in a superposition.

At depth $n$ each amplitude is stored as four integers representing

$$
\frac{a+b\sqrt 2+i(c+d\sqrt 2)}{(\sqrt 2)^n}.
$$

For equal occupations multiply the numerator by $\sqrt2$. Otherwise add $i$ times the numerator at the exchanged string. Irrationality of $\sqrt2$ makes the zero test exact. For each input column take the intersection of the occupied bits of every nonzero output string, and separately the intersection of their empty bits. These two masks give all certain single-site readings. The program also checks total squared norm and total occupation for every column.

[The replay](fork.txt) covers all $1+3+\cdots+3^8=9841$ words and 1,889,472 marked choices. There are no successes below eight and exactly 24 at eight. Every successful choice comes from the displayed one by permuting the leaves, optionally complementing all occupations and the input labels together, and choosing either the matching leaf record or the opposite hub record. Thus there are six distinct shortest words. Run `python -B fork.py` with Python 3.10 or later and assertions enabled.

## From occupation blanks to separable blanks

Fix a pure product blank on the three sites. Among its basis strings with nonzero coefficient there is a **unique** one of least occupation. At every site that permits zero, choose zero. The other sites are forced to one. This string is independent of the input bit.

The projector onto a wrong data or record reading commutes with total occupation. So does the word. If the probability of a wrong reading is zero, the wrong component vanishes separately in every occupation sector. For either input the lowest sector is a nonzero multiple of the same blank string tensored with that input. This gives a successful occupation blank for the same word, data site, record and polarity. The exhaustive lower bound therefore applies to every pure product blank. A fully separable mixed blank is a convex combination of these. Each positive-weight term must itself have zero error, since the error probabilities are nonnegative.

The blank assumption matters. With entangled blanks the least sector can contain more than one string, so the reduction need not apply. The result also leaves open other gate angles, other graphs, a readout that uses several sites together and any nonzero tolerated error. It supplies no autonomous scheduling, blank preparation, storage lifetime or reset mechanism. The physical gain is precise. Given a fixed program and a single initial excitation outside the data, identical local exchanges suffice for a repeatable occupation measurement at the end of the word.
