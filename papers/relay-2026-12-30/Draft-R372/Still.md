# R372 · What one finite quench can rule out

[Lean proof](Still.lean) · [Axiom report](Still-log.txt)

Suppose a finite energy spectrum $E_i$ has populations $p_i$ with $`E_i<E_j`$ implying $p_i>p_j$. The populations may differ within an equal-energy block. There is a common $\mu>0$ such that

$$
(p_i-p_j)(E_j-E_i)\ge\mu(E_i-E_j)^2.
$$

For Gibbs populations $p_i=C\exp(-\beta E_i)$ with $\beta>0$, any positive lower bound $a$ on all populations gives the explicit choice $\mu=\beta a$.

## Spectral response and paired trials

For a complex matrix $B$, take $P_{ij}=|B_{ij}|^2$. Define

$$
R(P)=\sum_{ij}(p_i-p_j)(E_j-E_i)P_{ij},\qquad
D(P)=\sum_{ij}(E_i-E_j)^2P_{ij}.
$$

The quantity $D(P)$ is the squared Frobenius norm of the energy commutator in this basis. Lean proves $D(P)\le R(P)/\mu$. Zero response is equivalent to $(E_i-E_j)B_{ij}=0$ for every pair. Entries inside a degenerate block remain free.

Writing $W(P)=\sum_{ij}(E_i-E_j)p_j P_{ij}$, the exact identity $W(P)+W(P^{\mathsf T})=R(P)$ holds without normalization. Taking the adjoint of $B$ transposes the weights.

## A single direction suffices under balance

For any nonnegative weights satisfying $\sum_j P_{ij}=\sum_j P_{ji}$ at each index, the stronger operational conclusion is

$$
D(P)\le \frac{2W(P)}{\mu}.
$$

Normal matrices have balanced squared-entry weights. Lean checks this and specializes the result to unitary evolution. Thus zero one-way work forces every transition across different energies to vanish. The factor two is sharp. An affine law $p_i=c-\mu E_i$ gives equality for every balanced array.

The proof sets $q_i=p_i+\mu E_i$. These slopes decrease weakly with energy. A finite induction constructs numbers $F_i$ satisfying $F_i-F_j\le(E_i-E_j)q_j$ by inserting a maximal-energy point at the minimum of the old tangent-line values. With $A_i=F_i-\mu E_i^2/2$, the pairwise inequality becomes

$$
A_i-A_j+\frac{\mu}{2}(E_i-E_j)^2\le(E_i-E_j)p_j.
$$

Multiplying by $P_{ij}$ and summing cancels the potential differences by balance.

## Scope

This is a finite spectral statement about mean work. One protocol direction can still require many repetitions. A small population margin weakens the quantitative guarantee. Connecting laboratory readings to the stated work, choosing a calibrated energy basis, and turning commutation with a finite evolution into commutation with its generator require separate arguments.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Still.lean` in the pinned environment.
