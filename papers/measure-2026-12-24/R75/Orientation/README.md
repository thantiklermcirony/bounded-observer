# Which way does the price point?

**R75 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Obstruction](../Barrier/README.md) · [Moving scale](../Geometry/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Orientation.lean) · [Compiler](Lean-log.txt)

On an ordinary cut the price $P$ of a step is positive. Its signed contribution to the height difference in the diagram is $+P$ or $-P$, according to which endpoint is later. In a superposition the very operation carrying the price can exchange the two directions. What does the older prescription then mean?

There is a genuine choice. **A signed count of positive events fails for a coherent moving clock.** We give a phase-sensitive alternative with a sharp limitation. This is the additional assumption behind the [model](../Geometry/README.md).

## 1. When simple counting fails

Write $Z=Z^\dagger$, $Z^2=I$ for direction. Let $P\ge0$ be the unsigned price. Require a Hermitian signed response $D$ with the usual diagonal blocks, $D_{++}=P_{++}$ and $D_{--}=-P_{--}$. A positive split into forward and backward charges would require $P+D$ and $P-D$ both positive.

A positive matrix with a zero diagonal block has zero cross block. Restrict to any pair of unit vectors in the two sectors. The determinant of the resulting two by two matrix is minus the squared modulus of its off-diagonal entry, which cannot be negative. Applying this test to both signs gives $P_{+-}=D_{+-}=0$. Conversely if $P$ commutes with $Z$, $D=ZP$ works.

Thus an operator that changes direction and contributes its own price cannot have this interpretation with sharp classical orientation sectors. This failure concerns the simultaneous positive split. It does not require a negative unsigned energy.

## 2. A minimal class of signed responses

Take linear dependence on the price, classical response on commuting blocks, reversal $D_{-Z}=-D_Z$, and covariance under all changes of basis. Assume the operation uses only $Z$ and $P$. In the eigenbasis of $Z$ every input matrix unit between opposite sectors must map to its own multiple. To see this, first extend the real linear Hermitian rule complex linearly. Independent diagonal phase changes distinguish the ordered pairs. Permutations and reversal of sectors then relate their coefficients. This argument takes the same rule for all sector sizes, or equivalently compatibility on restricting to a pair of opposite directions. Without that convention sector multiplicities could enter.

Hermiticity makes the two cross coefficients conjugates. Reversal makes them negatives. Hence in this class the rule is

```math
{\cal J}^{\lambda}_Z(P)=\frac{ZP+PZ}{2}-\frac{i\lambda}2(ZP-PZ),\qquad\lambda\in\mathbb R.
```

The symmetric response $\lambda=0$ is insensitive to the very transition that reverses orientation. For $\lambda\ne0$ the information is recoverable.

Add the calibration that the response to an off-diagonal perturbation has the same Hilbert–Schmidt norm as the perturbation. It sets $|\lambda|=1$. This is a choice of equal response to the two components, independent of the field-space metric. Selecting positive response to increasing clock height as in section 4 chooses $\lambda=1$. The remaining paper uses this sign and calls the resulting map $\mathcal J$.

For signs $a,b$ of the row and column the coefficient is
$$
c(a,b)=(a+b)/2-i(a-b)/2.
$$
It has unit modulus and $c(a,b)c(b,a)=1$. The inverse uses the opposite phase. Applying the **same** signed map twice gives $ZPZ$, which reverses the cross component. Requiring an involution on every component as well would make this construction impossible. The theorem does not force complex quantum mechanics from bounded observations.

## 3. An operational distinction

The proposed response has a local derivative representation

```math
{\cal J}_Z(P)=\left.\partial_s(R_s^\dagger P R_s)\right|_{0},
\qquad R_s=\exp((1+i)s Z/2).
```

For any $s$ the deformed price stays positive. Here $s$ is a signed probe setting that changes both scale and phase. A real scale alone gives only the symmetric part. The derivative does not come from unitary dynamics of $R_s$ alone.

For any unit vector $\psi$, write $u=Z\psi$, $w=P\psi$. The expectation is the real part plus the imaginary part of $\langle u,w\rangle$ with the usual physics convention. Measure the differences of intensities of $u+w$ and $u-w$, and of $u-iw$ and $u+iw$, then divide their sum by four. This assumes access to the interference arms and a known normalization. A bounded $P$ can be scaled into a contraction for a test. This comparison is related to the use of phase rotations to reveal the imaginary part of an ordered product in [Johansen's measurement analysis](https://arxiv.org/abs/0705.0229). The proposed gravitational interpretation is an additional hypothesis.

Take $Z=\sigma_z$, $P=I+\sigma_x/2$ and $\psi=(1,i)/\sqrt2$. The signed read is $1/2$. The symmetric read is zero. The least eigenvalue of $`P-{\cal J}_Z(P)`$ is $1-\sqrt{5/4}<0$. A physical experiment which couples only to the symmetric part would give no support to this extension even if a laboratory circuit could implement the proposed read.

## 4. A split that path consistency forces

Take an exchange matrix element $h$ at one site, with no price change away from its two incident links. Put amounts $l,r$ on the left and right, summing to $h$. Suppose the directions on these two links are opposite in each of its two clock configurations. If the left directions are $a,b$ then the signed sum around the ring includes
$$
c(a,b)l+c(-a,-b)r=c(a,b)(l-r).
$$
The coefficient is nonzero. Path consistency forces $l=r=h/2$. This fixes the allocation under the locality and full-price assumptions. A scalar term common to all configurations needs its own assignment.

If an exchange increases the central height $d$ by two, the left sign on the final row is $+1$ and on the original column $-1$. Its contribution to the signed left increment is $-ih/2$. In operator form the contribution from all such transitions and their inverses is $i[H,d]/4$. This is one quarter of the velocity in the Heisenberg equation for $\hbar=1$. Exchanges that advance the scheduling clock while leaving the data height unchanged have a different, commuting contribution. [Geometry](../Geometry/README.md) includes both.

## 5. The equality we actually obtain

The full model has a Hermitian log scale $F_i$ at each site. The differences $F_{i+1}-F_i$ telescope in either order of summation. Every edge price is recoverable using the inverse response. Individual projections or sequential products of exponentials need not preserve this equality.

For example take a closed path through $0,0.45\sigma_z,0.45\sigma_x,0$. The sum of differences is zero. The ordered product of the three exponentials of differences misses identity in Frobenius norm by about 0.357. The ordered ratios $e^{F_{\rm next}} e^{-F_{\rm old}}$ do telescope, but an individual ratio need not be Hermitian. This rules out interpreting the proof as arbitrary sequential positive redshift transport. The final detector in [Geometry](../Geometry/README.md) measures a difference on a sector where the two endpoint values are simultaneously diagonal.

The [tests](check.py) check both quadratures, the derivative, unitary covariance, nonpositive splits and the product counterexample. [Lean](Orientation.lean) proves the coefficient, inversion, two-link split and clock-current identities. The operational coupling, matrix-unit reduction and interpretation remain written assumptions or arguments.
