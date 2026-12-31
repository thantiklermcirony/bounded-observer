# Two models agree on every average. What did we forget?

[Clock theorem](Clocks.md) · [Measuring the tables](Sharing.md) · [Reproduction](clocks.py) · [Results](clocks.txt)

Use the four-level sector with exact cube and square returns. Set $s(A)=1/4$ and $s(C)=1/5$. These are the boundary readings. Use the same comparison model in both examples. Write $U,X$ for unitary lifts of $A,C$ and lift $B$ by $U^\dagger X$.

| Model | $U$ | $X$ | What survives averaging over the three involutions and identity |
|---|---|---|---|
| Four alternatives | Fix the first direction and permute the last three cyclically | $\mathrm{diag}(1,1,-1,-1)$ | All four diagonal entries |
| Qubit with a moving partner | $R\otimes\mathrm{diag}(1,\omega)$ | $\sigma_x\otimes I$ | All observables of the partner |

Here $R,\omega$ are as in the [proof](Clocks.md). The first row is an ordinary representation inside the same complex state space. The whole model is not classical. The four surviving alternatives are classical.

## Why more sequences cannot distinguish these averages

Both examples satisfy all three return laws. Every word reduces to $H A^j$ as in the clock proof. At $j=0$ the identity scores one and each nonidentity involution has zero lift trace. For $j=1,2$ the first model has a single fixed coordinate contributing unit modulus to the lift trace. In the second, every Pauli or identity times $R^j$ has trace of modulus one by direct expansion, and the partner contributes $|1+\omega^j|=1$. Thus every normalized squared trace, and every single averaged score $s$, is identical in the two models. There are only twelve words to check. This statement concerns the average over inputs. Individual labeled transition readings can distinguish the examples.

## Test 1. Keep a record and use it again

Write $E=(1+C_0+C_1+C_2)/4$ as a map on Hermitian records. Randomize over these four interventions with equal probability. Its range is the joint fixed space. Under the exact boundary data these two kinds of ranges exhaust the possibilities by the clock proof. In the first case all four joint sign spaces have dimension one. In the second, Pauli averaging gives $`E(P)=I_2/2\otimes\mathrm{Tr}_{1} P`$.

Use any orthonormal basis $u_0,\ldots,u_3$ of the range for the R518 trace pairing. It can be constructed by taking independent averaged records and whitening the measured Gram table. Obtain the product from the triple readings. Compute

```math
J=\sum_{i,j,k=0}^3
\|(u_i\circ u_j)\circ u_k-u_i\circ(u_j\circ u_k)\|^2 .
```

The norm is the Hilbert–Schmidt norm, with, $`\|a\|^2=\mathrm{Tr}(a^2)`$ for Hermitian $a$. The sum is unchanged by orthogonal basis changes because it contracts each index of a trilinear tensor with its copy. On the diagonal algebra the answer is **zero** by associativity. In the partner algebra use $u_0=I_4/2$ and $u_i=I_2\otimes\sigma_i/2$. Terms involving $u_0$ vanish. For positive indices the difference is $(\delta_{ij}u_k-\delta_{jk}u_i)/4$. Twelve nonzero terms give **$J=3/4$**.

No measurement of a complex amplitude is needed. This test uses more information than the single scores. It is an exact finite-table criterion. Finite errors in estimates of the range and products require propagation through the change of basis.

## Test 2. Keep only the pairing between trials

Choose a random pure preparation $P$ from the unitary-invariant distribution. Within each pair of trials use the same label to generate fresh independent copies. In each trial independently select one of the four interventions above and compare its output with a fresh copy of $P$. Keep the product of the two signs. Its expectation is

$$
\mathbb E_P f(P)^2,\qquad
f(P)=\mathrm{Tr}(P E(P))=\mathrm{Tr}(E(P)^2),
$$

since $E$ is an orthogonal projection. A calibrated fourth-moment ensemble also suffices. The 68-label second-moment ensemble alone does not justify this step.

* **Four alternatives.** The four squared amplitudes $p_i$ are uniform on the probability simplex, by normalizing independent complex Gaussian coordinates. Then $f=\sum p_i^2$. The simplex monomial integral gives $\mathbb E f^2=(4\cdot24+12\cdot4)/(4\cdot5\cdot6\cdot7)=6/35$.
* **Partner.** Let $v$ be the partner Bloch vector. Then $f=(1+|v|^2)/4$. Each component has the distribution of twice the sum of two simplex coordinates minus one, with density $3(1-x^2)/4$ on $[-1,1]$. Its second and fourth moments are $1/5$ and $3/35$. The direction is isotropic by unitary invariance on the partner. Averaging the fourth power of a component on a sphere of radius $r$ gives $r^4/5$. Thus $\mathbb E |v|^2=3/5$, $\mathbb E |v|^4=3/7$ and $\mathbb E f^2=23/140$.

Each single mean is $2/5$. Forgetting the pairing and drawing independent labels in both trials yields $4/25$ in either case. Keeping it gives a difference of **$1/140$**. The [calculation](clocks.py) independently contracts all 24 permutations of the fourth moment.

**Cost.** Classifying by the midpoint with independent sign products in $[-1,1]$ gives one-sided error at most $\exp[-n/(2\cdot280^2)]$ under either simple hypothesis by Hoeffding's bound. About 470,000 pairs suffice for a 5% bound. This is conservative and excludes calibration error. A systematic bias of $1/280$ could erase the margin. This is a proposed distinction between two calibrated models, with no hardware data. It is also a warning about averaging away the information that matters.
