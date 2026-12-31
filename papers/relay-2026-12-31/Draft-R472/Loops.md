# A two-return reading of the Wilson action

**R472 · [Guide](README.md) · [Four twists](loops.py) · [Full walk](full.py) · [Independent field](fixture.py)**

Let $T_1,\ldots,T_4$ be arbitrary unitaries on a finite register of dimension $d$. They need no lattice, common eigenbasis or preassigned distance. Use the Clifford matrices of [the four-exchange experiment](Order.md) and notation of [the reversible step](Walk.md). All traces $\tau$ are divided by the dimension of the matrix being traced. Define

```math
 J_{jk}=\tfrac12\|T_jT_k-T_kT_j\|_2^2
 =1-\mathrm{Re}\,\tau(T_k^\dagger T_j^\dagger T_k T_j),
 \qquad J_{\rm all}=\sum_{j<k}J_{jk},
```

with normalized Hilbert–Schmidt norms. Costs are invariant under a simultaneous change of basis. Each pair cost ranges from zero to two. The six-pair sum can reach twelve.

## Two readings, one scalar difference

Twist each link $T_j$ by an independent uniform third root of unity $z_j$. Keep those settings for the entire trial. Write $D_z(a)=aI-\sum_jD_j(z_jT_j)$ for real $a$. Then
$$
 \mathbb E_z\tau(D_z^\dagger D_z)=a^2+4,\quad
 \boxed{\mathbb E_z\tau\big((D_z^\dagger D_z)^2\big)=(a^2+4)^2+8a^2+6+J_{\rm all}.}
$$
In particular the original return amplitude is $A=-D_z(3)/7$. Launch a completely mixed input through the device and then through its inverse on the returned subspace, preserving both registers between visits. The probability of two successful returns is $\tau((A^\dagger A)^2)$, with every first failure counted in the denominator. Unlike the special quarter turns in Order, identical forward passes need not work here.

| Reading | Mean over the 81 settings |
|---|---:|
| First return | $13/49$ |
| Both returns | $(247+J_{\rm all})/2401$ |
| Both after replacing $T_4$ by identity before twisting | $(247+J_{\rm all}-J_4)/2401$ |

Here $J_4=\sum_{j<4}J_{j4}$. Blank any axis in the same manner to measure its cost. Retaining just two links and making the other two identities isolates one pair. A unique row of cost zero identifies a unique exchange commuting with every other one. It does not certify that the exchange is an internal clock.

### Proof

Expand $D_z^\dagger D_z$ as a Laurent polynomial. Its constant term is $(a^2+4)I$ because $D_j^\dagger D_j=I$. Its eight single-coordinate coefficients are $-a$ times a unitary, since the two spin projectors sum to identity. For $`j<k`$ and $s,t=\pm1$ the coefficient of $z_j^s z_k^t$ is
$$
 P_j^{-s}P_k^t\otimes T_j^s T_k^t+
 P_k^{-t}P_j^s\otimes T_k^t T_j^s .
$$
Each spin factor has squared normalized norm $1/4$. Their inner product is $-1/8$, by $P_k^t\Gamma_j=\Gamma_j P_k^{-t}$ and tracing the product. Thus the squared norm of this coefficient is $`1/4+\|[T_j,T_k]\|_2^2/8`$. Inverting either unitary preserves the commutator norm. All frequencies belong to $`\{-1,0,1\}^4`$ so the finite characters on the ternary grid are orthogonal. Parseval and four sign choices per pair prove the identity.

**A failed shortcut.** Binary signs alias opposite frequencies. For $(X,I,I,Z)$ with Pauli $X,Z$, blanking the fourth exchange gives an excess of $-4$ under binary averaging where the correct answer is $+2$. An untwisted periodic shift box of side two gives 337 in place of 247. [Checks](loops.txt) include both failures.

## The same number in the complete dynamics

For [the full step](Walk.md), put $W=e^{i\pi/3}U$ and $H=\chi D_z(4)/8$. The normalized trace of $W^4$ is
$$
 \tau W^4=\tfrac35+\tfrac25\tau\left[8((I+H)/2)^4-8((I+H)/2)^2+I\right] .
$$
The flat modes average to one at the fourth tick, and each invariant pair contributes the fourth cosine polynomial. The odd powers $H,H^3$ have zero trace because they use words of length one or three in five anticommuting spin matrices. Their spin trace vanishes even with noncommuting coefficient matrices. The remaining polynomial is $-I/2+H^2+H^4/2$. Hence
$$
 \boxed{\mathbb E_z\tau W^4 =
 \frac35+\frac25\left(-\frac12+\frac{20}{64}+\frac{534}{8192}\right)
 +\frac{J_{\rm all}}{20480}.}
$$
This is a trace amplitude, requiring a phase reference, for example a controlled four-tick comparison with an idle branch. It uses every band of the unitary. The [numerical test](full.txt) constructs the complete matrices independently of the commutator calculation.

## Which physical quantity does this measure?

On a periodic lattice take $(T_j f)(x)=U_j(x)f(x+e_j)$ with unitary colour links. The difference of the two orders compares transport to the same end point. Squaring gives

```math
 J_{jk}=\mathrm{mean}_x\left(1-\mathrm{Re}\,\tau_{\rm colour}\left[
 U_j(x)U_k(x+e_j)U_j(x+e_k)^\dagger U_k(x)^\dagger\right]\right).
```

Thus the sum is the Wilson plaquette cost per site, with no coupling constant included. Compare [the standard plaquette definition](https://arxiv.org/pdf/hep-lat/9405022#page=2) and [the project's earlier singlet test](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/records-2026-12-22/collection/Inside-Matter/Plaquette.md). Expanding traces into lattice paths is established practice, including [the hopping-parameter expansion](https://arxiv.org/pdf/hep-lat/0002022#page=15). The two-readout identity here applies also to arbitrary finite unitaries and short rooms using the phase average.

If the first three directions shift between sites and $T_4$ acts onsite by $G(x)$, then

```math
 J_4=\frac12\sum_{j\le3}\mathrm{mean}_x
 \|U_j(x)G(x+e_j)U_j(x)^\dagger-G(x)\|_2^2 .
```

This is a covariant difference cost for a compact internal field. Zero requires the *whole* internal operation to agree under transport, including its orientation. Equal folded rest energies alone are weaker. Taking $T_1=X,T_2=T_3=I,T_4=\mathrm{diag}(e^{it},e^{-it})$ gives the same folded mass throughout yet $J_4=2\sin^2 t$. [The squared mass identity fails](full.txt).

### A constraint on any attempt to make this dynamical

The smallest two-return probability in this ensemble is attained exactly by commuting links. A law asking for that minimum everywhere would exclude nonzero curvature. One conditional ensemble can be stated precisely. Choose compact link groups and a normalized reference measure $\lambda$. For a specified mean of the two-return probability, a matching density proportional to $\exp(-\beta J_{\rm all})$ uniquely maximizes entropy relative to $\lambda$, when a finite matching $\beta$ exists. Subtract the two relative entropies and the linear term cancels by the common mean, leaving the nonnegative relative entropy to that density. With product Haar measure on lattice links this gives a Wilson weight after rescaling by volume. Neither the measure, the constrained mean, the group, the coupling nor time evolution of the fields is determined by the reading. A statistical weight alone cannot replace the field dynamics.

## Check using an independent input

[PyQUDA's pinned weak-field fixture](https://github.com/CLQCD/PyQUDA/blob/138d8ad6e4d6e0805ecc7ec0a59a45febe0482ce/tests/weak_field.lime) contains a $4\times4\times4\times8$ periodic $SU(3)$ test field. See its [generation settings](https://github.com/CLQCD/PyQUDA/blob/138d8ad6e4d6e0805ecc7ec0a59a45febe0482ce/tests/weak_field.ini.xml) and [QIO layout](https://github.com/CLQCD/PyQUDA/blob/138d8ad6e4d6e0805ecc7ec0a59a45febe0482ce/pyquda_io/chroma.py). For dimensions at least three, distinct displacements in $`\{-1,0,1\}^4`$ land at different sites. The terms are orthogonal in matrix trace without twisting.

[Our independent reader](fixture.py) verifies the file digest and unitarity. One calculation multiplies the four colour links around each square. The other builds sparse transport on the full 6,144-component spin, site and colour space. No loop products enter that second calculation.

| Quantity | Value |
|---|---:|
| Mean normalized real plaquette | 0.9948041323 |
| Six direct costs summed | 0.0311752064 |
| Return calculation minus 247 | 0.0311752064 |
| Reference difference calculation minus 534 | 0.0311752064 |
| Predicted two-return probability | 0.102886786841 |

An independent local $SU(3)$ basis change at each site preserved all six loop readings. [Full output](fixture.txt). This verifies an identity on externally supplied test data. It is neither a measurement of nature nor a test of whether the gauge ensemble or the observer assumptions hold. The fourth coordinate here is a lattice direction. It was not interpreted as an internal mass.
