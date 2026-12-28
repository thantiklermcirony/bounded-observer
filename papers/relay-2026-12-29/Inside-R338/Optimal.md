# How much of a qubit survives a change of direction?

**Daniel John Murray · Bounded Observer · R338 · Four-amplitude optimization**

[Guide](README.md) · [Where this model comes from](Speeds.md) · [NumPy check](optimal.py) · [Results](optimal.txt)

A device has four amplitudes. We can choose any way to regard them as two qubits. One is a tag we can discard. The other holds the message. We choose the same identification for writing and reading. How much can survive without applying a correction at readout?

**For short pulses one fixed choice is optimal for every direction, even if the direction changes along the way.** Write $R>0$ for the speed ratio and $L$ for the total pulse length defined below. When $\max(1,R)L\le\pi/2$, the best guaranteed survival probability is

$$
\boxed{\cos^2((1-R)L/2)} .
$$

For any positive such budget, perfect protection is possible precisely at $R=1$. This is a requirement on a particular passive memory. It gives no reason why a physical observer must demand perfection.

## The test

Use the amplitude generator

```math
H=\begin{pmatrix}0&[(xI+yJ)\mathrm{diag}(1,R)]^t\\
(xI+yJ)\mathrm{diag}(1,R)&0\end{pmatrix},
\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Let $U=e^{-i\tau H}$, $\alpha=|\tau|\sqrt{x^2+y^2}$ and $\beta=R\alpha$. The phases are $\pm\alpha,\pm\beta$ since $H$ couples the two sets of amplitudes by a scaled rotation times the diagonal speed matrix.

Start the tag in $I/2$ and the logical qubit maximally entangled with an untouched reference. Discard the tag after the pulse and test for the original logical-reference state. In the chosen factorization the success probability is

```math
F=\frac18\|\mathrm{Tr}_{\rm logical} U\|_F^2 .
```

Indeed each input and output tag label gives a two-by-two block of $U$. Its amplitude against the maximally entangled state is half its trace. Sum the squared magnitudes over outputs and average over inputs. The norm here is the Frobenius norm. Both orthogonal input tags must use the same readout.

## The optimum for one known pulse, at all phases

Over every unitary identification with tag times logical, the answer is the largest of

$$
\cos^2\frac{\alpha-\beta}{2},\qquad
\cos^2\frac{\alpha+\beta}{2},\qquad
\frac{\cos^2\alpha+\cos^2\beta}{2}.
$$

Each value is attainable. Assign the four eigenvectors to product basis states. Pair phases within each tag using respectively equal signs, opposite signs, or equal absolute phases.

To prove optimality use $\sigma=(X,Y,Z)$ with

```math
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
Y=iJ,\qquad Z=\mathrm{diag}(1,-1).
```

 Write each normalized eigenvector's reduced tag state as $(I+r\cdot\sigma)/2$, where $|r|\le1$ since its eigenvalues are $(1\pm |r|)/2$. The four vectors sum to zero because the eigenprojectors sum to the identity. Thus the pairs for phases $\pm\alpha,\pm\beta$ have vectors $u\pm v,-u\pm w$. Averaging squared lengths within each pair gives $|v|^2,|w|^2\le1-|u|^2$. Put $C=\cos\alpha$ and $D=\cos\beta$. Expanding the partial trace gives

```math
4F=(C+D)^2+(C-D)^2|u|^2+
|\sin\alpha\,v+\sin\beta\,w|^2 .
```

The last two terms together are at most the larger of $(C-D)^2$ and $(|\sin\alpha|+|\sin\beta|)^2$. This gives exactly the three candidates above. In the short range $0\le\alpha,\beta\le\pi/2$, the first wins since $|C-D|\le\sin\alpha+\sin\beta$.

**Worst input.** The same optimum holds when we minimize survival over all pure logical-reference inputs $\psi$ before maximizing over factorizations. The maximally entangled input bounds the guarantee from above. In a winning pairing each tag block is a scalar phase times $e^{i\delta Z}$ for its own half phase difference $\delta$. Averaging the two survival probabilities gives

$$
F_{\max}+(1-F_{\max})\langle\psi|Z\otimes I|\psi\rangle^2 .
$$

This proves attainability. In either of the first two pairings one may order the logical labels so the rotations are opposite. For this known pulse and uniform tag the logical channel then applies $Z$ with probability $1-F_{\max}$ and otherwise does nothing. Its worst reference-assisted trace distance from the input is exactly $1-F_{\max}$. Indeed any test probability changes by at most the chance of applying $Z$, and the maximally entangled test reaches this bound. No encoding can improve that distance, since the original maximally entangled state test already witnesses a probability change of at least this much.

## A fixed choice for all short sequences

There is no need to learn the direction to obtain the first candidate. Put $c=(1+R)/2$, $b=(1-R)/2$. Direct multiplication gives

$$
H=c(xX\otimes I-yY\otimes Y)+b(xX\otimes Z+yX\otimes X).
$$

The two terms within each bracket anticommute as Pauli generators. The generators across brackets commute. For an explicit change of basis let $A_x=X\otimes I$, $B_x=X\otimes Z$ and $a=|1\rangle\otimes(1,i)^t/\sqrt2$. In the ordered orthonormal basis

$$
(a, B_x a, A_x a, A_x B_x a)
$$

the generator becomes $c(xX+yY)\otimes I+bI\otimes(xX+yY)$. The first qubit is the tag. The two qubits evolve independently, so this choice gives the first candidate for all phases. Swapping the factors gives the second.

Fix a length budget $L$ and allow arbitrary successive pulses satisfying

$$
\sum_j |\tau_j|\sqrt{x_j^2+y_j^2}\le L.
$$

The logical rotation parameter of their product is at most $|b|L$ in the short range. Indeed multiplying $e^{-i\gamma n\cdot\sigma}$ by $e^{-i\delta m\cdot\sigma}$ for unit axes gives cosine $\cos\gamma\cos\delta-(n\cdot m)\sin\gamma\sin\delta\ge\cos(\gamma+\delta)$ for nonnegative angles summing to at most $\pi$. Apply this successively. Every pure logical-reference input therefore survives with probability at least $\cos^2(bL)$ for **any independent initial tag state**. One aligned pulse of length $L$ gives the matching upper bound for every identification by the uniform-tag theorem. The fixed choice is thus optimal against unknown sequences, even when the initial tag is also adversarial.

## When knowing the direction matters

At $\alpha=\pi,\beta=2\pi$ every known direction allows $F=1$. If the direction is unknown, the best guaranteed $F$ with a uniform tag is exactly **one half**.

For $(x,y)$ proportional to $(\cos\theta,\sin\theta)$ the pulse here is minus

$$
P_\theta=\mathrm{diag}(Z,\cos(2\theta)Z+\sin(2\theta)X).
$$

Indeed $P_\theta$ distinguishes the two absolute frequencies in the top and rotated bottom blocks of $H^2$. For directions $0$ and $\pi/2$, the two sign matrices commute and have all four joint signs $(s,t)$ once each. For any identification let $r_{st}$ be the reduced tag vectors of these joint eigenstates. The two fidelities are the squared norms of $\sum s r_{st}/4$ and $\sum t r_{st}/4$. Orthogonality of the two sign lists bounds their sum by $\sum |r_{st}|^2/4\le1$.

For equality let the block label be logical and the within-block label be tag. Use the ordinary tag basis in block one and the columns of $(I-iX)/\sqrt2$ in block two. Now the two tag matrices are $Z$ and $\cos(2\theta)Y+\sin(2\theta)X$, orthogonal in trace for every direction. Their sum gives $F=1/2$.

The all-phase formulas concern this exact four-amplitude generator. Applying them at long times to an approximation of a larger system requires independent control of the approximation error. Allowing a pulse-dependent inverse at readout would change the task completely.
