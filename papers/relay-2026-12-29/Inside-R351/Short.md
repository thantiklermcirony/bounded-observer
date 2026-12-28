# Why sixteen quarter steps are necessary here

**R351 · Optimality for a single nondisturbing return detector**  
[Study guide](README.md) · [Exact search](short.py) · [Counts](short.txt)

**Claim.** In the model below, the minimum time to classify three marked bonds of the complete four-site graph as a path, star or triangle, with the probe returned to its launch ray, is **16 quarter steps**. The lower bound uses a finite exhaustive computation. It is independent of the size of the finite memory.

## 1. The precise restriction

The hidden incidence is unknown. The same control program addresses the three named marks $e,f,g$ on every layout. A single signal starts on $e$. Between successive quarter steps $Q=\exp(-i\pi H/4)$ allow any predetermined independent sign changes at these marks. Count time in applications of $Q$. Combine all signs at a cut into one mask. Initial and final signs on a definite launch or return affect only a global phase.

The memory starts in the same arbitrary finite-dimensional state on every layout. Allow any memory-only unitaries. The only signal contact is

$$
P_e\otimes V+(I-P_e)\otimes W,\qquad P_e=|e\rangle\langle e|,
$$

with $V,W$ arbitrary memory unitaries. **Each contact separately must preserve the signal ray on every layout.** The memory can change. At the end it alone must distinguish the shapes without error. There are no intermediate measurements, feedback to the signal, arbitrary site phases, extra mixers, coherent bypasses of $Q$ or fractional waits. A programmed sign on $e$ is accounted for separately from a contact. Global signal phases are unobservable.

## 2. Why a useful first contact requires deterministic returns

Immediately before a contact let $p$ be the probe's return probability and $\rho$ the memory state. Preservation of the pure signal ray implies a product output. Indeed a pure marginal forces the joint state to have support on that ray tensored with memory. If $`0<p<1`$, conditioning the output on either signal sector therefore gives the same memory state. But those states equal $V\rho V^\dagger$ and $W\rho W^\dagger$.

Consider a collection of layouts with identical memory just before their first differing output. A single partial return anywhere in that collection forces these two memory outputs to coincide for the whole collection. Hence **every layout in the collection must have $p=0$ or $1$ at its first split**, with both values represented. This applies again to a subcollection that still has identical memories, even if other layouts have already separated. Splitting means different density matrices, a weaker requirement than perfect readout.

## 3. The finite certificate

Use incidence rows $01,02,03,12,13,23$ in that order, with smaller endpoint positive. For the lower bound choose these three installations of the same controls.

| Layout | $e$ | $f$ | $g$ |
|---|---|---|---|
| $S$, star | 01 | 02 | 03 |
| $T$, triangle | 01 | 02 | 12 |
| $P$, path with $e$ in the middle | 01 | 02 | 13 |

In bond-first order take $H$ with upper off-diagonal block $B$ and lower block $B^\top$. The nonzero singular values of $B$ are two. Storing the physical vertex vector as $-i$ times its real coordinates gives the integer matrix

```math
A=4Q=\begin{pmatrix}4I-BB^\top&-2B\\2B^\top&4I-B^\top B\end{pmatrix}
```

in this gauge. After $n$ steps the amplitude on $e$ has denominator $4^n$. A zero numerator gives bit 0 and absolute numerator $4^n$ gives bit 1. All other values are partial.

The program checks $A^\top A=16I$ and $A^\top=\Gamma A\Gamma$ with $\Gamma=\mathrm{diag}(I_6,-I_4)$. For each $n\ge2$ it splits the word at $k=\lfloor n/2\rfloor$, propagates $e$ through $k$ forward factors and through $n-k$ transposed factors in reverse order, then takes their inner product with each of eight central masks inserted. The two sides have $k-1$ and $n-k-1$ independent masks. This enumerates $8^{n-1}$ programs with multiplicities, with identical named masks across layouts. The one-step case is direct.

| Steps | Words | Deterministic triples with a split | Deterministic $S,T$ splits allowing any $P$ |
|---:|---:|---|---|
| 1 | 1 | none | none |
| 2 | 8 | none | none |
| 3 | 64 | none | none |
| 4 | 512 | none | none |
| 5 | 4096 | none | 4 of 01 |
| 6 | 32768 | 8 of 110 | 2 of 01 and 10 of 10 |
| 7 | 262144 | none | 28 of 01 and 4 of 10 |

Run **python -B short.py** with assertions enabled. The [full counts](short.txt) include the all-equal patterns. The computation uses only standard Python integer arithmetic.

## 4. Two short intervals force a contradiction

Suppose the total length $L$ is at most 15. Let $t$ be the first memory split among these three layouts. At least one of $t,L-t$ is at most seven. Along either segment the signal follows the programmed masks and steps alone, up to global phase, because each contact preserves its ray.

In particular one may reason backwards from the final $e$ ray. Inverse steps satisfy $Q^{-1}=\Gamma Q\Gamma$ in the real gauge. The intervening $\Gamma$ factors cancel through all sign masks. The outer factors fix the launch and preserve the tested probability. Thus the same table covers the reversed segment without physically supplying $\Gamma$. A mask right at a segment boundary preserves the tested probability. A zero-length segment gives all returns certain.

By the table the split must be **110**, and $t\ge6$ because no earlier forward split exists. Both star and triangle are then on the $e$ ray and have identical memory, including after the contact. Their first later memory difference at $u$ requires opposite deterministic returns. Starting from $e$ at $t$ takes $u-t\ge5$ steps by the pair column. Going backwards from the restored $e$ ray takes $L-u\ge5$ for the same reason. Consequently

$$
L=t+(u-t)+(L-u)\ \ge\ 6+5+5=16,
$$

contradicting the proposed deadline.

## 5. Attainment

Use memory states $0,1,2$ starting at 0. Flip $f$ and $g$ together after steps **2, 4, 8, 9, 13, 14**. At step 6 swap $0,1$ on return to $e$. At step 11 swap $1,2$ on return. The complementary operation is always the identity. Continue to step 16.

| Shape | Step 6 | Step 11 | Final memory | Checked launches |
|---|---|---|---:|---:|
| Path | absent | partial | 0 | 36 |
| Star | certain | absent | 1 | 12 |
| Triangle | certain | certain | 2 | 12 |

At step 11 the partial path return is harmless because the swap fixes its memory state 0. The script checks both contacts and exact return up to sign on every marked launch of every triple. Reversing an incidence orientation merely conjugates the dynamics by a bond sign that commutes with the masks and detector.

This bound optimizes the number of quarter steps in the stated detector model. It supplies no lower bound for protocols that let the probe become disturbed and later repair it, for other clocks or for general joint measurements.
