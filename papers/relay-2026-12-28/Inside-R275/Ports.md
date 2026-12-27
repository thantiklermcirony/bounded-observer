# Recover the missing weight from the other inputs

[Guide](README.md) · [Seven measurements](Counts.md) · [Formal identity](Record.lean) · [Test](ports.py) · [Output](ports.txt)

The measurement test needs the output $Y/d=(I-KK^\dagger)/d$ with its original weight. Its preparation might appear to require building a matrix square root. There is a different route when a filter is an input and output of a reversible device whose other inputs are accessible. It uses the very same device.

## The identity in the published web

Fix one ball in the [published law](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L611-L650). Write $O_j$ for its outputs, a dagger for the echo, and $W_z$ for the account of a closed path at $z$. Take any available path $a$ from that ball to $z$ satisfying $aa^\dagger=I_z$. For $R_j=aO_j^\dagger$ and every available closed path $H$ at $z$,

$$
\sum_j W_j(R_j^\dagger H R_j)=W_z(H).
$$

Rotate each loop to the ball, apply the library's **things_are_all** to $a^\dagger H a$, rotate back and cancel $aa^\dagger$. This is **port_sum** in Lean. The proof takes no spatial dimension, distance, derivative or limit as an input to this calculation. It operates inside the existing library, which already takes a web, directions, a ball and its named edges as given.

Choose $z$ equal to rim $i$ and put $a=O_i U$ for a step $UU^\dagger=I$. The released fullness property proves the required condition, formalized as **reversible_port**. Put $K=R_i$. The theorem **other_ports** gives exactly

$$
\sum_{j\ne i} W_j(R_j^\dagger H R_j)=W_i(H)-W_i(K^\dagger H K).
$$

It is a statement about accounts of available paths. No operator addition or inverse dynamics is needed as a primitive action of the observer.

## Using the identity

In a finite matrix realization the row of the unitary satisfies $\sum_{j\ne i}R_j R_j^\dagger=Y$. Indeed the coisometry and completeness identities give this as a matrix equality. For a score measured **inside** the target rim, take $H=(K^k)^\dagger Q K^k$ by linear combination of measured label effects. Divide by the target dimension $d$. This produces precisely the four $f_k$ of [the count test](Counts.md). A second, fixed label decomposition on the target is needed. The outer port index and the inner readout have different roles.

The same argument with $H=(K^j)^\dagger K^k$ supplies the nine Gram entries as differences of two loop accounts. In particular

$$
G_{jk}=\frac{W_i((K^j)^\dagger K^k)-W_i((K^{j+1})^\dagger K^{k+1})}{d}.
$$

This uses paths of at most three steps on each arm. Complex path accounts are part of the mathematical data. Actual interference measurements may require phase control, coherent switching and retention of the success flag. If those are available, replace the single column $\sqrt Y$ by the block row of the $R_j$ on the other inputs. All the squared norms and differences in the count test stay unchanged. A classical mixture over which input was used suffices. Coherence is needed **between lengths for a given input**, not between inputs.

## Count dimensions, not labels

Let the other inputs have dimensions $r_j$ and let $b=\sum_{j\ne i}r_j$. For $b>0$, select input $j$ with probability $r_j/b$, prepare its maximally mixed state and retain the target output. The unconditional retained state is $Y/b$. Multiply measured probabilities and signed means by $b/d$ to recover the mathematical quantities. With a two-port realization of equal sizes this factor is one. If $b=0$, $Y=0$ and the normalized clock stays at rest.

For confidence bounds compute upper limits on actual trial probabilities first, then multiply by $b/d$. Multiply score error bars by this factor as well. If that ratio grows, the trial budget must be reconsidered. Uniform selection among unequal inputs fails in the [numerical control](ports.txt). Different hardware can also give different rejected states from the same $K$.

Every square contraction has a finite reversible completion at the level of matrices. For $K=A C B^\dagger$ in singular value decomposition put $D=\sqrt{I-C^2}$. The block rows $(A C B^\dagger,A D)$ and $(D B^\dagger,-C)$ are orthonormal by direct multiplication. This existence calculation supplies neither a new device on the prescribed web nor permission to inject into all its inputs. The actual access question is now explicit.

**Remaining physical question.** Does a particular observer have one repeatable return path, control of the other inputs, a fixed inner score, and access to the requisite overlaps at the resolution needed for curvature? The one-law representation preserves products and echoes. It does not assert that every matrix operation can be performed.
