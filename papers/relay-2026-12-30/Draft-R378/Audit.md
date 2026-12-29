# Audit of tracial quantum votes

**R378 · Finite mathematical model · 29 December 2026**

[NumPy check](quantum.py) · [Recorded output](quantum.txt)

The sharpest failure in this audit is an exact one. **Every unitary control on an even-dimensional system admits a paired vote instrument whose first vote is fair and whose subsequent votes always agree with it.** The instrument depends on the control. This statement does not say that a particular instrument defeats every unitary.

## 1. Conventions and scope

Write $d=2n$, $\tau(X)=\mathrm{tr}(X)/d$ and $\langle X,Y\rangle=\tau(X^\dagger Y)$. Here $\mathrm{tr}$ is the ordinary matrix trace and $`\mathrm{Tr}_{s}`$ is the trace of a linear map on the $d^2$-dimensional matrix space. The reversal is the complex-linear map $J(X)=VX^T V^\dagger$, where $V$ is real orthogonal with $V^T=\pm V$. Then $`J^*=J=J^{-1}`$. For Hermitian matrices $J$ is implemented mathematically by antiunitary conjugation. We do not assume an antiunitary operation is available as a physical channel.

The two vote maps $K_+,K_-$ are completely positive (CP), with unital trace-preserving sum and $`K_-=J K_+^*J`$. Adjoint always refers to the stated Hilbert space. A gap map $C$ is CP, unital and trace preserving. Use the same maps each time, with no omitted controller memory linking uses. Starting from the tracial ensemble, the probability of $m$ positive votes is
$$
 p_m=\langle I,K_+(C K_+)^{m-1}I\rangle .
$$
In particular $p_1=1/2$ by the pairing relation. There is no assumption of independent votes. A worst case over **all** such CP vote pairs includes instruments tailored to the gap. If a narrower family of instruments is physically available, the lower bounds based on tailored instruments need separate justification.

## 2. A direct unitary obstruction

Let $C(Y)=U Y U^\dagger$, $W=V\overline U$, and define the antiunitary $\Theta z=W\overline z$. Then $H=JC$ acts on Hermitian $Y$ as $\Theta Y\Theta^{-1}$. The map $H$ itself need not be self-adjoint. We construct a traceless Hermitian involution $f$ with $Hf=-f$ in every even dimension.

Put $R=\Theta^2=W\overline W$, a unitary. $\Theta$ commutes with $R$ as a real-linear transformation and takes the eigenspace of $\lambda$ onto that of $\bar\lambda$. Work on the orthogonal decomposition into those spaces.

* On the nonreal spectrum, use $+I$ for eigenvalues with positive imaginary part and $-I$ for their conjugates. This has trace zero and changes sign under $\Theta$.
* On the $-1$ space, $\Theta^2=-I$. A unit vector $u$ and $\Theta u$ are orthogonal since antiunitarity gives $\langle \Theta u,\Theta^2u\rangle=\langle\Theta u,u\rangle$ whereas $\Theta^2u=-u$. Their span and orthogonal complement are invariant. Repeat until exhausted, assigning $+1$ to $u$ and $-1$ to $\Theta u$ on each pair.
* The $+1$ space has even dimension, since the other parts and the full space do. Here $\Theta^2=I$. There is an orthonormal basis fixed by $\Theta$. For each successive invariant orthogonal complement take a nonzero vector from $u+\Theta u$ or $i(u-\Theta u)$ and normalize. On each pair of fixed basis vectors use the Hermitian matrix

```math
 \begin{pmatrix}0&i\\-i&0\end{pmatrix}.
```

Complex conjugation negates this matrix, which squares to the identity.

Their direct sum gives the required $f$. Define

```math
 K_\pm(Y)=\tfrac12(I\pm f)\,\tau\big((I\mp Jf)Y\big).
```

These are CP because they multiply a positive functional by a positive matrix. The two effects $(I\mp Jf)/2$ constitute a measurement, and $(I\pm f)/d$ are the corresponding prepared densities. Their sum preserves the identity and trace. Taking the adjoint and using $J^2=I$ verifies the pairing. The gap condition gives $Cf=-Jf$, so
$$
 K_+I=(I+f)/2,\qquad K_+ C(I+f)=I+f .
$$
It follows that $p_m=1/2$ for every $m\ge1$. The negative vote has the same property. Since no all-positive probability can exceed the first positive probability, this attains the unrestricted maximum. The proof establishes the entire sequence, while the numerical check evaluates $m=2,5,11$.

A unitary can preserve a perfectly usable sign even when it has zero entanglement fidelity relative to the identity. Knowing that fidelity alone cannot bound the performance of a particular control from above. The optimal **choice** of controls at fixed fidelity is a different question.

## 3. Upper-bound checks for dissipative controls

For $A=K_+J$, complete positivity of $K_+$ and full transposition of a positive block imply

```math
 \begin{pmatrix}
 A|X| & AX\\ A(X^\dagger)&A|X^\dagger|
 \end{pmatrix}\succeq0.
```

Start with diagonal blocks $|X|,|X^\dagger|$ and upper-right $X^\dagger$. The full transpose swaps the off-diagonal positions as well as transposing each block. Conjugate by $I_2\otimes V$, then apply $K_+$ blockwise. Transposing inside each block alone would not justify the positivity claim. Pair the resulting matrix against a positive block with diagonal $|X^\dagger|,|X|$ and upper-right $-e^{i\phi}X$. Optimizing the phase gives

```math
 |\langle X,AX\rangle|
 \le\tfrac12\langle |X|,(A+A^*)|X^\dagger|\rangle
 \le\tfrac12\|X\|^2 .
```

Here $`A+A^*=(K_++K_-)J`$ contracts the normalized Hilbert-Schmidt norm by the unital CP Schwarz inequality, trace preservation and isometry of $J$.

Apply [Ando's factorization theorem](https://acta.bibl.u-szeged.hu/14381/1/math_034_011-015.pdf) to $2A$. In block form it gives $A=S^\dagger T$ with $S^\dagger S+T^\dagger T=I$ on matrix space. For self-adjoint $H=JC$ with $-\delta I\preceq H\preceq I$, $0\le\delta\le1$, and unit vectors $x,y$ in the common output space of $S,T$, write $M=[T^\dagger x,\ S^\dagger y]$. Then $MM^\dagger\preceq T^\dagger T+S^\dagger S=I$, hence
$$
 -\delta I_2\preceq M^\dagger H M\preceq I_2 .
$$
Subtract $(1-\delta)I_2/2$ to bound the modulus of the off-diagonal entry by $(1+\delta)/2$. This proves $`\|T H S^\dagger\|\le(1+\delta)/2`$. The endpoint cost is $`\|SI\|\|TI\|\le1/2`$ and $JI=I$. Therefore
$$
 p_m\le\tfrac12\left(\tfrac{1+\delta}{2}\right)^{m-1}.
$$
The script checks the block positivity and the scalar inequalities on sampled inputs. It tests the middle contraction separately with random complementary factors and an exact two-coordinate equality case. It does not implement or verify the general Ando theorem.

## 4. Independent finite averaging in place of a group integral

Let $P_-=(I-J)/2$ and $`D_-=\mathrm{Tr}_{s}P_-=d(d-\varepsilon)/2`$, with $\varepsilon=+1$ for symmetric $V$, $-1$ for skew. Use a finite random odd Hermitian involution $X$ with

```math
 \mathbb E\,|X\rangle\langle X|=P_-/D_- .
```

The ket is a vector in the matrix space with normalized inner product. Thus a vectorization using ordinary matrix entries divides the outer product by $d$. Odd involutions have trace zero because $J$ preserves trace. The following constructions generate the weights in the script.

**Symmetric case.** In the ordinary transpose basis, uniformly match all $d$ indices in pairs. On each pair $a,b$ use an independent fair sign times $i(E_{ab}-E_{ba})$. Different pair coordinates have vanishing cross moments by sign symmetry. A particular pair has probability $1/(d-1)$ and contributes squared norm $2/d$ when present. Thus its mean squared coordinate is $2/[d(d-1)]$.

**Skew case.** In the basis with $`V=I_n\otimes\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)`$ there are $n$ two-dimensional sites. Choose all singletons with probability $3/(2n+1)$ for even $n$, or $1/(2n+1)$ for odd $n$. Otherwise take a uniform maximal matching, leaving one random singleton if $n$ is odd. For $n=1$ simply use the one site. Each site is single with probability $3/(2n+1)$ and each given pair occurs with probability $2/(2n+1)$.

On a singleton choose uniformly among $E_{aa}\otimes\sigma_i$, the three Pauli directions. On a pair choose uniformly among the four directions
$$
 (E_{ab}+E_{ba})\otimes\sigma_i\quad(i=1,2,3),\qquad
 i(E_{ab}-E_{ba})\otimes I_2 .
$$
Give each chosen block an independent fair sign. The sum is an odd Hermitian involution because the blocks have disjoint supports and square to their support projections. These directions are orthogonal and number $3n+4\binom n2=n(2n+1)$. A particular singleton direction contributes mean squared coordinate $`[3/(2n+1)]\,(1/3)(1/n)`$, a pair direction contributes $`[2/(2n+1)]\,(1/4)(2/n)`$. Both equal $1/D_-$. In both cases a unitary change of basis by $W$ takes the reversal form to $WVW^T$ and the involution to $WXW^\dagger$.

## 5. Fidelity and sharpness

For a gap with Kraus matrices $D_a$, define entanglement fidelity against the identity on the maximally mixed input by $`F=\mathrm{Tr}_{s}(C)/d^2=\sum_a|\mathrm{tr}(D_a)|^2/d^2`$. Put $B_a=V\overline{D_a}$. The ordinary matrix trace calculation on a basis of matrix units gives

```math
 \mathrm{Tr}_{s}(JC)
 =\sum_a\mathrm{tr}(B_a^\dagger B_a^T)
 =d-2\sum_a\|(B_a-B_a^T)/2\|_{\rm F}^2 .
```

The Frobenius norm here is **unnormalized**. For skew $V$ the skew projection contains the direction $V/\sqrt d$, whose squared overlaps sum to $dF$. Thus the superoperator trace is at most $d$ in the symmetric case and $d-2dF$ in the skew case. The script checks these trace identities also on trace-preserving channels that need not be unital.

For a random odd involution from Section 4 the mean of $\langle X,CX\rangle$ is $`\mathrm{Tr}_{s}(P_- C)/D_-`$. At least one choice attains this mean or higher. The vote pair of Section 2 with $f=X$ gives
$$
 p_m=\tfrac12\left(\frac{1+\langle X,CX\rangle}{2}\right)^{m-1}.
$$
Combining the trace estimate with the always available fair instrument $K_+=K_-=\mathrm{id}/2$ gives the lower bound on the worst case at fidelity $F$,

```math
 p_m^{\rm worst}\ \ge\ \tfrac12\left(\frac{1+g}{2}\right)^{m-1},
 \qquad g=\max\left(0,\frac{F-f_*}{1-f_*}\right),
 \qquad f_*=
 \begin{cases}
  1/d& V^T=V,\\
  1/(d+2)& V^T=-V .
 \end{cases}
```

To attain this lower bound **by the choice of the gap**, put

```math
 Q(Y)=\frac{\mathrm{tr}(Y)I+Y+J(Y)}{d+2},
 \qquad C_0(Y)=\tau(Y)I-X\,\tau(XY)
```

for one fixed odd Hermitian involution $X$. The Choi matrix of the numerator of $Q$ is the sum of the identity, the positive outer product of the unnormalized maximally entangled vector, and a unitary conjugate of the swap. The swap has minimum eigenvalue $-1$, so $Q$ is CP. $C_0$ measures the two eigenspaces of $X$ and prepares the opposite maximally mixed sector, hence is CP. Both maps are unital and trace preserving.

The fidelities of $Q,C_0$ are $`f_*,0`$ respectively. $JQ$ acts by $1$ on the identity, $2/(d+2)$ on traceless even matrices and zero on the odd matrices. $JC_0$ is the orthogonal projection onto the span of $I,X$. For $`F\le f_*`$ interpolate linearly between $C_0$ and $Q$ with weight $`F/f_*`$ on $Q$. For $`F\ge f_*`$ use $`g\,\mathrm{id}+(1-g)Q`$. Section 3 applies with $\delta=g$ in each case, proving equality in the minimax problem. The unitary example in Section 2 explains why the optimization over gaps matters.

## 6. Replay and limits

Run `python -B quantum.py` with NumPy and compare the output to [the recorded report](quantum.txt). Seed 378105. Dimensions 2, 4, 6 and 8 are checked for both signs of $V^T=\pm V$, in canonical and rotated bases. Absolute assertion tolerance is $2\cdot10^{-9}$. A separate $10^{-7}$ cutoff selects spectral clusters when constructing the antiunitary witness. Its output is checked again at the smaller tolerance. The constructed tests cover every possible triple of real-form, Kramers and nonreal dimensions in this range, plus independent unitary samples. This code is designed to exercise the argument, not to resolve arbitrary near-degenerate experimental spectra.

The checks use floating point, and sampled inequalities are not general proofs. The arguments above are written mathematics for review. There is no claim of a laboratory measurement, a cost-free physical operation, formal verification of these matrix results or literature priority.
