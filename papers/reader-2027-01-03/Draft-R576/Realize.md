# An eight-state lift and a three-port test for a doubled cone

**Explicit finite marked realization of the slow-sector assumptions**  
[Exact calculation](realize.py) · [Output](realize.txt)

The three-dimensional tangent with a conserved qubit can occur in a finite-range microscopic walk. The example below has orthogonal incoming marked paths, exact pilot and tag calibration, and an exact echo at every **untwisted** port. Its slow limit has the required Pauli generator and a single speed. At a different twist a second cone of opposite handedness appears. A two-step interference probability there differs by one half from the calibrated echo prediction. Thus the strong condition of an exact echo at **every twist** would exclude this example.

## 1. Construction

Let $X,Y,Z$ denote the Pauli matrices. Momentarily work on a single vertex, with the Hilbert space of a binary branch, a spin and a spectator qubit in that order. Put $k=(x,y,z)$ and

```math
 W_+(k)=e^{ixX}e^{iyY}e^{izZ},\qquad
 W_-(k)=e^{izZ}e^{iyY}e^{ixX},\qquad
 U(k)=\begin{pmatrix}0&W_+\\W_-&0\end{pmatrix}\otimes I_2 .
```

Use the pilot $g=|+\rangle\otimes|\Phi\rangle$ with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ and $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$ on spin and spectator. Each block is unitary. The full spectator algebra $I_4\otimes M_2$ commutes with every $U(k)$. The branch swap at zero twist fixes $g$.

For $r=(a,b,c)$ in $`\{\pm1\}^3`$, write $P_a^X=(I+aX)/2$ and similarly for $Y,Z$. The eight Fourier coefficients, with the spectator identity suppressed, are

```math
 U_r=\begin{pmatrix}0&A_r\\ A_r^\dagger&0\end{pmatrix},
 \qquad A_r=P_a^X P_b^Y P_c^Z,\qquad U(k)=\sum_r e^{ik\cdot r}U_r.
```

In particular the displacement range is finite. The Bell identity gives

```math
 \langle g,U_r g\rangle=\tfrac12\mathrm{Re}\,\mathrm{tr}\, A_r=1/8,\qquad
 \langle U_r g,U_s g\rangle=\tfrac12\mathrm{Re}\,\mathrm{tr}(A_r^\dagger A_s)
 =\delta_{rs}/8 .
```

Indeed $`\mathrm{tr}\, A_r=(1+iabc)/4`$. In the second identity, different outer signs give zero by adjacent orthogonal projectors and cyclicity of trace. For fixed outer signs the squared norm of $A_r$ in the trace inner product is $1/4$ because overlaps between different Pauli eigenbases have squared magnitude $1/2$. The sum over the two middle signs is $P_a^X P_c^Z$ with squared norm $1/2$, so the cross term has zero real part. Using the two orders and the branch is essential to this specific calibration. A single order has a nonzero imaginary tagged amplitude.

The one-step calibrated discriminant is $\lambda(k)=\cos x\cos y\cos z$. Its classical steps are independent unbiased triples of signs. Its covariance per tick is $I_3$. At the one-vertex port this gives $H=I_3/2$ in the convention with $2H$ the variance rate.

## 2. Nontrivial ports

Use any odd ring of $m\ge3$ vertices with cyclic shift $S$. Set

$$
 U^{(m)}(k)=\sum_r e^{ik\cdot r} S^{r_x}\otimes U_r\otimes I_2,\qquad
 J e_j=|j\rangle\otimes g,\qquad Q_j=|j\rangle\langle j|\otimes I_8.
$$

The Fourier sectors of the vertex ring see exactly the preceding $U(x+2\pi l/m,y,z)$ for $l=0,\ldots,m-1$, with an appropriate Fourier sign convention. This proves unitarity. At each destination the mark fixes the incoming vertex. Distinct marked terms are orthogonal by section 1. Hence **arbitrary phase changes** on the components of the coherent stationary pilot leave each destination probability unchanged. Ordinary vertex projectors and the vertex phase tags commute with the full spectator algebra. Launch preparation fixes a Bell state. A rank-one reflection about that state would not itself conserve the spectator. The two-path interference comparison can instead control the whole evolution versus the identity with an external path bit.

The classical port matrix has $P_{j,j\pm1}=1/2$ and uniform stationary weights $\pi_j=1/m$. The uniform coherent pilot is fixed at zero. The twisted compression is

```math
 D(k)=J^\dagger U^{(m)}(k)J=
 \tfrac12\cos y\cos z\,(e^{ix}S+e^{-ix}S^\dagger).
```

The sum of marks through first return, $Z_T$, has covariance $\mathbb E[Z_T Z_T^\top]=\mathbb E[T]I_3$ since the increments have zero conditional mean and identity conditional covariance. Apply the stopped second-moment identity at $T\wedge N$ and take the limit using the finite chain's exponential return tail. Thus $H=I_3/2$ also at each individual port.

At zero twist $U(x,0,0)$ is the branch swap times $e^{ixX}$ on spin and the identity on the spectator. Its compression at step $n$ is $\cos(nx)$ at every Fourier value. Hence

$$
 J^\dagger U^{(m)}(0)^n J=T_n(D(0))
$$

for all nonnegative integers $n$. Odd $m$ excludes the opposite branch at $x=\pi$. Only the uniform vertex sector on the plus branch has eigenvalue one. That slow space has complex dimension four. Suppressing the common vertex and branch factors, the phase derivative on it is

$$
 L(u)=(u_x X+u_y Y+u_z Z)\otimes I_2 .
$$

It satisfies $L(u)^2=|u|^2 I$, has zero expectation in the pilot, and $g,L_xg,L_yg,L_zg$ are an orthonormal basis of the slow space. Projection of $Je_j$ there is the uniform pilot divided by $\sqrt m$. The proposed slow resolvent response at every port therefore equals $(1/m)/(1+|u|^2/a)$ for positive scaling parameter $a$. All the slow assumptions are realized by a 24-dimensional unitary for $m=3$.

## 3. Counting the other cones

In each Fourier sector, squaring the walk gives the two branch blocks $W_+W_-$ and $W_-W_+$. The first has the form $cI+i v\cdot\sigma$ with

$$
 c=\cos 2x\cos 2y\cos 2z,\qquad
 v=(\sin 2x\cos 2y\cos 2z,\ \sin 2y\cos 2z,\ \sin 2z).
$$

This follows by multiplying the palindromic product. The second block is conjugate to the first. A phase-zero node occurs exactly when $c=1$. At a node the eigenvalue-one vectors have branch components $(\psi,W_-\psi)/\sqrt2$. Differentiating $U^2$ and projecting there gives half the first block's phase derivative because the two squared blocks are conjugate and equal to identity at the node. With $s_j=\cos 2k_j$ the local generator on spin is

$$
 u_x X+s_x u_y Y+s_z u_z Z,\qquad \mathrm{sign}\det=s_xs_z=s_y.
$$

Each cone is duplicated by the spectator with the same orientation. The nodes have coordinates equal to multiples of $\pi/2$ with an even number of odd multiples. On the cubic $2\pi$ torus there are 32. The actual step lattice is the subgroup of integer triples of common parity. Its reciprocal identifications add $\pi$ to any two coordinates at once. This leaves eight primitive classes, four of each orientation. For the ring, the closed-path lattice is the subgroup of those triples with first coordinate divisible by $m$. The mark set generates the common-parity lattice and every word of total first coordinate divisible by $m$ closes on the ring. Dividing the twist domain by the extra shift $2\pi/m$ in the first coordinate just permutes the Fourier sectors. For odd $m$ two nodes never coincide under this extra shift. The same count results. Equivalently one can choose an integral basis of the closed-path lattice and rephase each vertex by a path to it.

## 4. A measurable failure at short wavelengths

In the one-vertex block the two-step pilot reading is $c$. The echo excess at a fixed twist is

$$
 \Delta(k)=\tfrac12(1+c)-\lambda(k)^2
 =\sin^2x\sin^2y\cos^2z+\sin^2y\sin^2z\cos^2x+\sin^2z\sin^2x\cos^2y.
$$

Near zero this is fourth order in the wave vector in the uniform block. It vanishes on every coordinate axis. At $`k_*=(\pi/2,\pi/2,0)`$ it equals one, and the phase-zero cone has negative orientation.

For three vertices and this same twist, $`D(k_*)=0`$. The two-step scalar readings of the three Fourier sectors are $1,-1/2,-1/2$. At **each port** the real return reading on the second step is consequently zero. The balanced two-path probability is $1/2$, compared with the twisted echo forecast $`(D(k_*)^2)_{jj}=0`$. This forecast uses the marked twist. The ordinary untwisted probability $`(P^2)_{jj}`$ remains $1/2$.

Here $`U^{(3)}(k_*)^6=I`$. The pilot compression on the diagonal at ticks zero through five is $1,0,0,0,0,0$. Indeed the odd powers have zero real trace overlap after averaging and the exact script checks the complete sequence, including imaginary parts. Thus the bilateral geometric return is

```math
 C_j(r,k_*)=\frac{1-r}{1+r}\frac{1+r^6}{1-r^6}
 \ \longrightarrow\ \frac16.
```

The classical marked resolvent gives $1-q$ tending to zero. This test distinguishes a full-twist echo law from agreement at zero twist and in the long-wave limit. No physical outcome is assumed.

Run **python -B realize.py** with assertions enabled. The script multiplies dyadic Gaussian integer blocks and uses exact comparisons. The finite calculations here fit within binary floating-point precision. It checks both Laurent identities, the incoming Gram matrix, the two-step polynomial, all 32 cubic nodes and their derivatives, the ring compressions through tick 16 for three odd sizes, and the full cycle at the distinguishing twist.

For prior work on Weyl walks on the body-centred cubic lattice see [the isotropic classification](https://arxiv.org/abs/1708.00826) and [the position-space path sum](https://arxiv.org/abs/1705.08552). Related treatments of handedness and extra modes include [Sun et al.](https://arxiv.org/abs/1806.09296) and [Bakircioglu, Arnault and Arrighi](https://arxiv.org/abs/2505.07900). The branch symmetrization, pilot and twist test here are model calculations. No priority claim or derivation of observed elementary particles is made.
