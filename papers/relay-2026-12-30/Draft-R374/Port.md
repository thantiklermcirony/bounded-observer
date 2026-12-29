# A spare site as the comparison instrument

**Bounded Observer · R374 · Written proof for review**

The [main paper](Rates.pdf) assumes that the particle count inside a device can change during a comparison. Here only one extra site and one ordinary hopping interaction are needed. The full particle count is fixed at two. The extra site must be isolated from the hidden apparatus except through the declared hopping. We retain the calibrated within-count measurements of the paper.

## 1. A single static link

Use the full pair model, including complex hopping and arbitrary apparatus terms. Start with site $i$ occupied and a second particle on a spare site outside the device. Couple the spare to site $j\ne i$ by a real known hopping $g\ne0$ tensored with the identity on the apparatus. Initially the pair in the device is unavailable. Ask for the probability $p_{i,j}(t)$ that the spare has emptied and precisely the pair $`a=\{i,j\}`$ is occupied. Include every trial.

Let $L,R$ be the one- and two-particle blocks of the original generator. Write $J$ for the injection taking $|l\rangle$ to $`|\{l,j\}\rangle`$ for $l\ne j$ and killing $|j\rangle$. This is a partial isometry in the hard-core site basis. The generator with the spare is

```math
H=\begin{pmatrix}L&gJ^\dagger\\ gJ&R\end{pmatrix}.
```

Use equal known zero spare energy in this convention. A constant unknown spare offset can instead be included in the one-count diagonal. Write $A=L_{ii}$, $B=R_{aa}$. Define $`|X|_\sigma^2=\mathrm{Tr}(\sigma X^\dagger X)`$ also for non-Hermitian blocks. Define three observed powers

```math
l_i=\sum_{m\ne i}|L_{mi}|_\sigma^2,\qquad
r_a=\sum_{b\ne a}|R_{ba}|_\sigma^2,\qquad
l_{i\bar j}=l_i-|L_{ji}|_\sigma^2.
```

These are ordinary within-count short-time transition probabilities divided by time squared in the limit, with the spare disconnected. In a nontracial state they retain the direction of each hop.

**Claim.** With $`d_{i,j}=|B-A|_\sigma^2`$,

$$
p_{i,j}(t)=g^2t^2-\frac{g^2t^4}{12}
\left[d_{i,j}+4(g^2+l_i+r_a+l_{i\bar j})\right]+O(t^5).
$$

Indeed the relevant blocks of $H,H^2,H^3$, divided by $g$, are

```math
I,\quad A+B,\quad (L^2)_{ii}+(R^2)_{aa}+(RJL)_{ai}+g^2 I .
```

For $m\ne i,j$, hopping $m\to i$ with spectator $j$ has exactly the same apparatus block as in the one-particle sector. Thus

```math
(RJL)_{ai}=BA+\sum_{m\ne i,j} L_{mi}^\dagger L_{mi}.
```

This uses the two-site restriction and the ordinary hard-core tensor-product basis, without fermionic exchange strings. In the transition amplitude the three terms have factors $-it,-t^2/2,it^3/6$. The cubic probability coefficient vanishes because $A+B$ is Hermitian. The fourth is the squared norm of $A+B$ divided by four minus one third the real expectation of the last block, times $g^2$. This gives the claim. The $l_{i\bar j}$ term is required even if all the other powers have already been subtracted.

If $`\|H\|\le h`$, the fifth derivative of a projector probability has magnitude at most $(2h)^5$ by iterating the commutator. With the three powers known exactly the one-time bias in the inferred squared distance is at most $(2h)^5 t/(10g^2)$. An absolute probability error $\epsilon$ adds $12\epsilon/(g^2 t^4)$. This fourth-order reconstruction can be costly. The finite comparison in section 3 uses the full dynamics instead.

## 2. How directed comparisons remove the unknown offsets

Use the centered decomposition on page 4. The two diagonals are
$$
L_{ii}=C_1+u_i,\quad R_{aa}=C_2+u_i+u_j+v_i+v_j+w_{ij}.
$$
Both $C_1,C_2$ may be unobserved apparatus operators. Put $`C_{ij}=(u_i,v_j)_\sigma`$ and $Z=C_2-C_1$. For $i\ne j$ subtract the two directed distances to the **same** pair and the known contributions,

```math
S_{ij}=
\frac{d_{i,j}-d_{j,i}-|u_i|_\sigma^2+|u_j|_\sigma^2}{2}
-(u_j-u_i,u_i+u_j+w_{ij})_\sigma,\qquad S_{ii}=0 .
```

Expanding the squares gives

```math
S_{ij}=C_{ji}-C_{ij}+z_j-z_i,\qquad z_i=(u_i,Z)_\sigma+C_{ii}.
```

Consequently for $P=I-\mathbf1\mathbf1^T/n$,
$$
                         PSP=C^T-C .
$$
Both row and column sums of $C$ vanish by the two centering identities. Traversing the three directed comparisons of a triangle eliminates the same offsets. For example $S_{ij}+S_{j1}+S_{1i}$ is a representative with row and column 1 zero, and double centering gives the answer. Combined with $C+C^T$ this recovers all of $K$ from counts one, two and three and a link between the first two. No reversal of time or reset within a visit was used.

The triangle count $\binom{n-1}2$ is also the dimension of the skew space on centered site contrasts. The identities assume the same initial apparatus state between freshly prepared trials, the same pair Hamiltonian in both count sectors, and no dependence of the port coupling on the apparatus. A hopping link that secretly rotates the apparatus can defeat the comparison. This is one reason that the architecture is part of the theorem.

[Direct expansion check](recover.py) · [Results](recover.txt). The check multiplies full block matrices for 48 synthetic inputs with general complex hopping, nontracial states and count offsets. It checks all 1,776 directed distances, their skew part and a spanning list of triangles.

## 3. An occupation-only decision between two specified devices

Take the two devices of page 14. Fix $i=1$, $j=3$ and $g=2$. Site 1 remains occupied, so one trial has only two matter configurations. The Hamiltonian reduces to

```math
H=\begin{pmatrix}A&2I\\2I&B\end{pmatrix},\qquad
A=\Gamma_1,\quad B=\Gamma_3+\Gamma_4\quad\text{or}\quad B=\Gamma_2-\Gamma_1 .
```

In the first case $A$ anticommutes with $B/\sqrt2$. In the second $A$ anticommutes with $B+A$. In each case these two Hermitian involutions are a Pauli pair with a spectator multiplicity. To see this, diagonalize $A$ and use the other involution to transport a basis of the plus space to the minus space. Hence for the first case we may use $A=Z\otimes I$, $B=X\otimes(X+Z)$, and for the second $A=Z\otimes I$, $B=(X-Z)\otimes I$. The first representation works because $(X+Z)/\sqrt2$ is an involution.

[The certificate](port.py) evaluates every column of the transfer block of the degree-200 Taylor expansion at time $13.59$ in exact rational real and imaginary parts. The block's squared modulus is checked to be scalar, so the result applies uniformly to any initial state of the apparatus. The norm of $H$ is at most $2+\sqrt2<7/2$. The unitary integral remainder has norm at most $(7\cdot13.59/2)^{201}/201!<10^{-30}$. Pad the probability by this error times two plus its square. The projector commutator has norm $2$ since only the port connects the two states. Pad by a further $0.02$ for any inspection error up to $0.01$.

| Hidden directions | Central transfer | Guaranteed range on $[13.58,13.60]$ |
|---|---:|---:|
| Four | 0.95323128 | 0.93323 to 0.97324 |
| Two | 0.02022764 | 0.00022 to 0.04023 |

The rule is to select four if transfer occurs. The conditional error probability per trial is below $0.07$ in either device. It remains so after any previous outcomes, provided the matter input is restored independently each time, the device stays the same and the current inspection time is selected in the interval without inspecting the current outcome. At least three errors are needed to lose a five-trial majority. A union bound over triples gives an error at most $10(0.07)^3=0.00343$, with no assumption of independent hidden states.

The time and link strength were selected using the two models. This is a design calculation. The timing window is narrow and omits other sources of noise. A physical realization needs independently established control tolerances. No hardware data were used. The single extra hopping term is two-site on matter. The original interaction with hidden operators is still a supplied Hamiltonian, and the example does not establish that every component can be built from one universal two-body force.

[Exact report](port.txt) · [Wider timing window with a larger clock](Relay.md)
