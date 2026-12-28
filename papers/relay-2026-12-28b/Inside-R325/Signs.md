# The extra state-space cost of an even number of passages

**Daniel John Murray · The Bounded Observer · R325 · Proof for review**

[Construction](Memory.md) · [Tests](memory.py) · [Output](memory.txt)

Consider the binary controlled-unitary model with one repeated gate and the private launch $I/d$. Require the output (2) of [the construction](Memory.md) on equal-superposition inputs. Then for every even $K=2m$ the active private dimension obeys

$$
 \boxed{d\ge2^m.}
$$

This is sharp. A rank estimate alone gives $d^2\ge2^{K-1}$. The stronger result uses phases of the measured history. The proof below also gives an error allowance. The stronger bound is specific to the prescribed readings, the repeated contact and the maximally mixed private state. Agreement on shortened trials alone is a weaker requirement.

## 1. What to measure

Write $G=U_0$, $P_0=U_1G^\dagger$ and $P_j=G^j P_0 G^{-j}$. Then $V_x=M_xG^K$ with $M_x=P_0^{x_0}\cdots P_{K-1}^{x_{K-1}}$. All products use the order of [Memory](Memory.md). Write $`\mathrm{tr}_d=\mathrm{tr}/d`$. Use the normalized Hilbert–Schmidt norm so a unitary has norm one. Set $L=K-1$, $r=2^L$.

The following three checks are sufficient.

1. Fix $x_{K-1}=0$ and launch equal superpositions on the other $L$ calls. Let $\epsilon$ bound the trace distance of those $L$ outputs from $I/r$.
2. Use the all-zero word and each word with a single one in positions $j=0,\dots,K-2$. For each such $x$ check the interference of $x$ with its bitwise complement $\bar x$. Set $c_x=i^K(-1)^{x_1+\cdots+x_{K-2}}$. Require

```math
 \frac{1-\mathrm{Re}(\bar c_x\,\mathrm{tr}_d(M_x^\dagger M_{\bar x}))}{2}\le\eta .
```

   This is the rejection probability for equal coherent inputs on those two histories with a final calibrated phase test. An equivalent implementation uses one path qubit controlling each input and uncomputes the input after each basis-preserving call.
3. Put $`Z_*=P_0P_2\cdots P_{K-2}`$ and let $\tau$ bound $`|\mathrm{tr}_d Z_*|`$. This is another interference measurement between the zero word and the word selecting precisely the even positions. Measure both quadratures to bound its magnitude. If every experiment with one marked call is within gap $\epsilon$ of the reference, then $\tau\le2\epsilon$ since these histories agree at the earliest call.

For the exact target (2), all three errors vanish. The controlled-unitary form makes the entries of that output precisely the normalized history trace divided by $2^K$. When errors are present, use bounds for the three specified checks. A noisy parity average alone does not give a uniform bound on the individual histories without a further estimate.

## 2. From phase readings to an approximate symmetry

Write $\delta=2\sqrt\eta$. The interference requirement says $`\|M_{\bar x}-c_x M_x\|\le\delta`$. Let $A_j=P_0\cdots P_{j-1}$ and $A_0=I$. Compare the all-selected product with the product omitting $j$. Multiplying the latter by the adjoint of the former cancels the entire suffix. Using the triangle inequality for the two errors gives

```math
 \| A_j P_j^\dagger A_j^\dagger-s_j P_j \|\le 2\delta ,
 \qquad s_0=1,\quad s_j=-1\quad (1\le j\le K-2).
```

For $j\ge1$ conjugate the corresponding relation for $j-1$ by $G$. Its prefix is now $P_1\cdots P_{j-1}$. Conjugate once more by $P_0$ and compare with the displayed relation. The result is

```math
 \|P_0 P_j P_0^\dagger-s_js_{j-1}P_j\|\le4\delta .
```

Within the first $L$ positions, conjugation by powers of $G$ therefore gives neighbouring anticommutation and all more distant commutations, with error at most $4\delta$ for each interchange. In a line of odd length $L$ beginning and ending on an even position, every odd position has two even neighbours. The signs cancel on moving $`Z_*`$ through any $P_j$ in this line. Hence

```math
 \|[Z_*,M_x]\|\le4m\delta\,|x|
 \quad\text{for }x_{K-1}=0 ,
```

with $|x|$ the number of ones. This estimate also holds at $K=2$, when there is only one position in the line. Averaging the square gives at most $16m^2\eta L(L+1)$ since the mean of $|x|^2$ is $L(L+1)/4$.

## 3. A robust dimension witness

On the $d^2$-dimensional vector space of matrices let $`\mathcal L(A)=[Z_*,A]`$. Its norm is at most two. In an eigenbasis of the unitary $`Z_*`$ its singular values are $|z_a-z_b|$ over all ordered eigenvalue pairs. Thus

```math
 Q=4I-\mathcal L^\dagger\mathcal L,\qquad
 0\le Q\le4I,\qquad
 \mathrm{tr}(Q)=2d^2(1+|\mathrm{tr}_d Z_*|^2).
```

Here the outer trace is the ordinary superoperator trace. Let $F$ be the uniform mixture of the $r$ normalized matrix vectors $M_x$ with $x_{K-1}=0$. Its nonzero eigenvalues agree with those of the corresponding output in check 1, by taking the two products of a rectangular matrix and its adjoint. The Gram transpose does not change eigenvalues. Therefore $`\mathrm{tr}(F-I/r)_+\le\epsilon`$ on the space of matrices. Using section 2 gives

$$
 4-16m^2\eta K(K-1)
 \le\mathrm{tr}(QF)
 \le\frac{2d^2(1+\tau^2)}{r}+4\epsilon .
$$

Rearrange to obtain

$$
 \boxed{d^2\ge\frac{2^K(1-\epsilon-4m^2K(K-1)\eta)}{1+\tau^2}.}
$$

At zero error this proves the sharp bound. At $K=6$, $\epsilon=0.01$, $\eta=0.00005$, $\tau=0.02$, it gives $d^2\ge59.88$, still forcing at least eight active dimensions. A negative right hand side supplies no information. Finite-sample confidence and instrument error have to be included in the stated input tolerances. The [calculation](memory.py) perturbs the common binary unitary and tests the matrix inequalities directly. It reports synthetic results only.
