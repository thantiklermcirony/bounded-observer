# A source that is silent after a pulse can still fluctuate

[Quiet detectors](Quiet.md) · [Original loops](Conserve.md) · [Matched drive](Relay.md) · [Exact checks](LocalTensor.py)

One control increases all three diagonal entries equally at a single cell. In the two-polarization vacuum this control gives no fluctuation at all. Under the following assumptions any genuinely local register model that matches even the first tick must give a **strictly positive** fluctuation on that control. The result uses no assumption about the range of correlations in the initial state.

The critical question is how far a physical redundancy goes. Does changing a control by a gradient make the *operator* unchanged up to an irrelevant scalar, or does it merely preserve some of the numbers we read? A model that answers only the second question is outside the obstruction below.

## 1. The precise setting

Keep the calibrated unshifted law and six spatial ports of [Quiet, section 1](Quiet.md). For compact controls $f$ write

```math
 B(f)=\sum_{x,i\le j} f_{ij}(x)B_{ij}(x),\qquad
 (Df)^{ij}=H_{i0,j0}(f),\qquad
 \mathcal R J=J-I\,\mathrm{tr}(J)/2 .
```

Here $Df$ is the full spatial tensor with the indicated entries. In cell labels slot $ij$ sits at doubled address $2x+\pi_{ij}$ with $\pi_{ij}=e_i+e_j$ reduced modulo two. A control sets both ordered entries of a mixed pair. A tensor inner product counts both ordered entries, while the displayed port sum counts each pair once. Use $d_i$ for the centred spatial difference with unit coefficient.

Assume the following.

* Each cell carries a finite-dimensional tensor factor. The Hermitian probes are translates of six operators supported in cell cubes of radius $r$. A cube means that each coordinate offset has magnitude at most $r$. Integer radii are used throughout. One tick of Heisenberg evolution enlarges supports by at most $l$ cells per coordinate. The state is stationary and translation invariant, and the dynamics commute with translations.
* For every compact spatial vector $\xi$, with component $j$ on parity $e_j$, the control $`(G\xi)_{ij}=d_i\xi_j+d_j\xi_i`$ gives a scalar operator $B(G\xi)$ on the **full tensor-product algebra**. This follows, for example, if the physical operator depends up to a scalar only on the source $Df$, since $DG=0$.
* In the kick convention of Quiet the first-tick susceptibility is $`\chi_B(1)=D^*\mathcal R D/4`$ for all six input and output slots and translations. This concerns the derivative at zero drive, with the same calibration on sending and reading.

**[P]** There is a bounded, finite-support symmetric tensor of operators $A$ such that, modulo scalar operators,
$$
 B(f)=\langle Df,A\rangle .
$$
It can be taken with cell radius $s=3r+2$. Define the measured trace $T=B_{11}+B_{22}+B_{33}$ at one cell. Write $R=2s+l$ and let $\sigma$ denote a connected standard deviation at one cell. Then
$$
 \sigma_{A_{11}}\sigma_T \ \ge\
 \frac{1}{4\sum_{|u_j|\le R+1} u_1^2} > 0 .
$$
This applies on the infinite grid and on a periodic cube of side $L>2R+2$. The support constants are sufficient bounds. A numerical lower bound on $\sigma_T$ alone requires a separate upper bound on $\sigma_{A_{11}}$.

## 2. Why the potential is local

Subtract the scalar part of each probe using the normalized matrix trace on its support. The remainder annihilates gradients exactly. Expand in products of identity and traceless Hermitian basis matrices at finitely many cells. The translates of a nonempty finite string on the infinite grid have no period. Choose one representative per translation orbit, anchored at a cell of the string. There are only finitely many orbits for the six probes.

For one fixed representative, collect its coefficient in every translated probe as a function of probe position. Write these coefficients as a symmetric matrix $b_{ij}$ on the doubled sites. Divide the mixed coefficients by two, so the coefficient of $B(f)$ is the ordered tensor pairing with $b$. Compact support follows because a probe containing the anchored string has centre at most $r$ cells from the anchor in each coordinate. Testing a gradient and summing by parts gives $\sum_i d_i b_{ij}=0$.

Encode each entry as a finite Laurent polynomial in three variables $y_i$, with exponent the actual doubled address relative to twice the anchor. Put $`d=(y_i-y_i^{-1})_{i=1}^3`$. The convention for sampling can reverse every sign in this vector, with no change to the kernel or any second difference. Write $C(d)v=d\times v$, shorthand for the alternating-index matrix in these three coordinates. In this notation $bd=0$ and $Dh=-C(d)h C(d)^{\mathsf T}$. The minus sign agrees with $J^{11}=2d_2d_3 f_{23}$ in [Relay](Relay.md).

**First curl.** Every polynomial column $u$ perpendicular to $d$ can be written $C(d)v$. Reduce $u_3$ modulo $d_1,d_2$ by replacing powers of $y_1,y_2$ by their remainders of exponent zero or one. The relation $d^{\mathsf T}u=0$ gives zero remainder because multiplication by $d_3$ in that quotient is injective. Indeed the four remainder coefficients are Laurent polynomials in $y_3$. Thus write $u_3=d_1 a+d_2 b'$. Now $d_1(u_1+d_3a)=-d_2(u_2+d_3b')$. Reduction modulo $d_2$ in the same way gives $u_1+d_3a=d_2 c$. Cancelling $d_2$ then gives $u_2+d_3b'=-d_1 c$. The desired column is $v=(-b',a,c)^{\mathsf T}$.

**Make the rows perpendicular too.** Apply this argument to each column of $b$, giving $b=C(d)M$. The symmetry of $b$ and direct expansion of the alternating matrix imply

```math
 0=C(d)M+M^{\mathsf T}C(d)
  =C\big((\mathrm{tr}\,M)d-Md\big).
```

The argument of the final $C$ must vanish. At each of the eight sign choices $y_i=\pm1$ we have $d=0$. Differentiating $`Md=(\mathrm{tr}\,M)d`$ separately in each variable at that point gives $`M=(\mathrm{tr}\,M)I`$ there since $\partial d_i/\partial y_i=2$. Taking the trace shows $`\mathrm{tr}\,M=0`$ there. After reduction modulo all three $d_i$, a remainder is of degree at most one in each variable and is determined by these eight evaluations. Therefore $`\mathrm{tr}\,M=w^{\mathsf T}d`$ for a finite polynomial vector $w$.

Replace $M$ by $M-dw^{\mathsf T}$. Its rows now annihilate $d$, while $C(d)M$ is unchanged. Apply the first curl argument to those rows to write $b=C(d)h_0 C(d)^{\mathsf T}$. Take $h=-(h_0+h_0^{\mathsf T})/2$. Then $Dh=b$. Retain in each $h_{ab}$ only the exponents of parity $\pi_{ab}$. A nonzero term in $D_{ij,ab}$ changes parity by $\pi_{ij}+\pi_{ab}$, so this projection leaves the required output unchanged.

**Reassembly and range.** Let $M_0=2r+1$, the doubled-coordinate bound on the original coefficients. Dividing a monomial by $y_i-y_i^{-1}$ with remainder exponent zero or one uses a telescoping sum of powers between the original exponent and that remainder. For a radius bound of at least one this never increases it. Multiplication by $d_i$ increases the radius by at most one. The first curl lift costs at most one, the row correction at most one more, and the second lift at most one more. Thus $h$ has doubled radius at most $2r+4$ and its cell positions lie within $r+2$ of the anchor. The original string has each of its cells within $2r$ of the anchor. Reassembling the translated strings with weights $h$ consequently gives $A$ of radius at most $3r+2$. The operator pairing follows from summing both differences by parts, since the spatial double curl is self-adjoint in the ordered pairing.

On a torus, lift the six local expressions first to the infinite grid. Testing one vector component at one site for the gradient identity uses only the radius $r+1$ cube. When $L>2r+2$ all those tensor factors are distinct and the local identity lifts exactly, including its scalar part. On the infinite grid the proof just given applies. Its finite expressions can be put back on the torus when $L>2s+2$, since applying the two staggered differences to the potential uses at most one extra full cell in each direction. The stated stronger size condition ensures both steps.

## 3. A compulsory fluctuation in a silent channel

Let $K_{ii,jj}(u)$ be the derivative of the expectation of $A_{ii}(u)$ one tick after a kick generated by $A_{jj}(0)$. Equivalently it is $i$ times the expected commutator in the convention of Quiet. This auxiliary matrix is defined mathematically even if the individual potentials cannot be driven. Local commutation at disjoint support makes $K$ vanish outside the radius $R$ cube. Its Fourier symbol is a Laurent polynomial. The diagonal slots have no half-cell phase.

On a wave vector along axis 3 with nonzero frequency $\kappa$, put $m=2-2\cos\kappa$. The diagonal 11 control gives $m$ times the 22 tensor, and the 22 control gives $m$ times the 11 tensor. No other tensor entries occur. The first-tick equality and the factorization therefore give
$$
 m^2 K_{11,22}(\kappa e_3)=-m^2/8 .
$$
Here and below the argument of $K$ in wave variables indicates its Fourier symbol. The number $-1/8$ is $\mathcal R_{11,22}/4$. Using axis 2 in the same way gives $K_{11,33}(\kappa e_2)=-1/8$. On the infinite grid these equations extend to zero by continuity. On the torus a Laurent polynomial of radius $R$ that vanishes at $L-1>2R$ distinct nontrivial roots of unity is identically zero, by multiplying by the $`R`$th power of the variable. Apply this to each entry after adding $1/8$. Hence in both settings
$$
 K_{11,22}(0)+K_{11,33}(0)=-1/4 .
$$

Let $Q(u)$ be the derivative of $A_{11}(u)$ one tick after the **trace** kick at the origin. Along axis 1 that kick couples to $m(A_{22}+A_{33})$. Consequently
$$
 \widehat Q(\kappa e_1)
 =m\big[K_{11,22}(\kappa e_1)+K_{11,33}(\kappa e_1)\big].
$$
Both sides have Laurent radius at most $R+1$ in the axial variable. On the finite torus the $L>2R+2$ samples determine the polynomial, including its derivatives at zero. Equivalently, the raw kernel before taking the axial sum fits in a cube of radius $R+1$ with no wraparound ambiguity. Differentiating twice gives
$$
 \sum_u u_1^2 Q(u)=1/2 .
$$
Stationarity and the expected commutator bound imply $|Q(u)|\le2\sigma_{A_{11}}\sigma_T$. Summing with the displayed weights proves the stated lower bound.

The contrast is with **zero** in the two-polarization vacuum. For the scalar control $f=I\phi$, at each spatial frequency write $p_i=2\sin(k_i/2)$ and $\ell=\sum_i p_i^2$. Then $Df=(\ell I-pp^{\mathsf T})\phi$. It is a pure trace in the transverse plane and has zero transverse traceless projection. Thus the oscillator observable of [Quiet, section 2](Quiet.md) vanishes and its variance is zero. All six matched responses to this control vanish in that model as well. The scalar control generally creates a nonzero conserved source. It is distinct from the gradient controls whose source vanishes identically.

A register implementation satisfying the hypotheses therefore cannot reproduce that vacuum, even if its initial state is entangled across the entire grid. It can only match the specified response by having extra fluctuations. If the gradient identity holds merely on a proper constrained subspace, the expansion into independent tensor strings need not be valid there. If the state has faithful reduced density matrices on the radius $r+1$ cubes, zero variance on every single-site gradient test does imply the local operator identity. Indeed a positive definite density matrix gives strictly positive expectation to every nonzero operator of the form $`X^*X`$. No such faithfulness is assumed for the general conclusion.

## 4. A check that the one-tick premises can coexist

Take six independent qubits in the zero state per cell. Choose an orthonormal basis of real symmetric spatial tensors for the ordered pairing, five traceless and the sixth $I/\sqrt3$. Define $A$ at one cell by taking its five traceless coefficients to be the Pauli flip on their own qubits divided by $\sqrt8$, and its trace coefficient the flip on its qubit divided by four. The tick leaves every zero state fixed. It multiplies each excited state by $-i$ on the first five qubits and $+i$ on the sixth. Define the actual ports by $B(f)=\langle Df,A\rangle$.

For a flip scaled by $\beta$ with excitation phase $e^{-i\theta}$ the derivative after $n$ ticks is $2\beta^2\sin(n\theta)$. In particular the first responses are $1/4$ on the five traceless components and $-1/8$ on the trace component, precisely $\mathcal R/4$. The gradient identities hold as operators. The idle covariance of the potentials, in tensor coordinates, is $(I-P_{\rm tr})/8+P_{\rm tr}/16$, where $P_{\rm tr}$ is the orthogonal projection onto the trace. For the trace probe $J=D(I\delta_0)$ the sums of squared tensor entries and squared traces are respectively $84$ and $168$ on the unwrapped grid. Hence
$$
 \sigma_T^2=84/8-168/48=7.
$$
The trace kick is silent in all matched linear responses at every tick in this device, since they are just the first responses multiplied by $\sin(n\pi/2)$. Nevertheless the trace can fluctuate. The device already fails to reproduce the full law at tick two. For example at $(\pi,0,0)$ the 23 response should be eight by [Quiet, section 1](Quiet.md), while this device gives zero.

[LocalTensor.py](LocalTensor.py) uses exact rational elimination on the divergence equations in cell cubes of radii 0, 1 and 2. It constructs and checks a potential for every element of the resulting kernel bases, of dimensions 0, 15 and 171. It also compares six sources against the original doubled-cell loops, checks the six-qubit example, and tests 27 axial range and period combinations including an aliasing control. The general factorization, the support bounds and the implication for the vacuum are written proofs.

## 5. A conservative threshold from the measured port range

One can eliminate the unknown size of the potential in the full tensor-product theorem. Suppose the operator norm of each physical port after an optimal scalar shift is bounded by $`B_*>0`$. A range of possible outcomes of width $`2B_*`$ suffices. Put $d=2r+1$, $U(t)=2t(t+1)$ and

```math
 C=48d^3\,U(d)\,[1+18(d+1)]\,U(d+2).
```

Then the proof can choose $`\|A_{11}\|`$ and $`\|\sum_i A_{ii}\|`$ per cell at most $`C B_*`$. Thus

```math
 \sigma_T\ge\frac{1}{4CB_*\sum_{|u_j|\le R+1}u_1^2}.
```

This threshold can be extremely small. The range must be justified on the whole local Hilbert space. The largest outcome so far observed need not be such a bound.

**Proof.** Group the nonempty tensor strings of section 2 by the three componentwise minima of their occupied sites. Call their common lower corner $z$. This anchor need not itself be occupied. Each port has at most $d^3$ such groups. For each candidate $z$ let $Q_z$ be the part of its support cube at or above $z$ in every coordinate. Write $E_S$ for normalized partial trace onto $S$ tensored with identity elsewhere. This contracts Hermitian operator norm, since it preserves order and identity. It kills a basis string unless that string is contained in $S$. Apply $E_{Q_z}$ and then, for each of the three lower faces $F$ of $Q_z$, apply $I-E_{Q_z\setminus F}$. These commuting projections select exactly the strings anchored at $z$ and remove scalars. Their product has norm at most eight as a map on Hermitian operators.

After translation back to zero, each group is an operator on the same cube $[0,2r]^3$. Groups for distinct anchors are linearly independent subspaces before translation. Therefore the divergence relations still hold anchor by anchor. Run the Laurent construction of section 2 with these Hermitian operator coefficients, summing the norms over all entries and exponents. The initial sum is at most $`48d^3B_*`$, since the two mixed halves together count once. The same support estimates hold.

At doubled radius $t\ge1$, one division with remainder costs at most a factor $t$ for the quotient by the telescoping formula, and one for the remainder. In the first curl each of $a,b'$ costs at most $t$ times the coefficient sum for $u_3$. The coefficient sum for $c$ is at most $t$ times that for $u_1$ plus $2t^2$ times that for $u_3$. Thus a curl lift costs at most $U(t)$. The trace correction takes three divisions at radius $d+1$, then multiplication by the vector of differences with coefficient sum six, for a total factor at most $1+18(d+1)$ including the original matrix. The second curl costs at most $U(d+2)$. Symmetrizing and retaining parities are contractions for this sum. Reassembly translates each coefficient isometrically and adds them. This proves both norm bounds and the stated consequence.

For a different way to access the energy response of the potential, see [Passive](Passive.md). [Range](Range.md) and [Sector](Sector.md) treat constraints where the full tensor-product identity is unavailable. The norm estimate here does not apply there. [Checked examples](LocalTensor.txt).
