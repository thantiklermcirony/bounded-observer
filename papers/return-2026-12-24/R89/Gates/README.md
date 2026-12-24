# A fixed set of exchange interactions for reversible logic

[Overview](../README.md) · [R88 spin construction](../../R88/Spin/README.md) · [Replay](check.py) · [Results](results.txt)

**Four spins hold one logical bit. Twenty or fewer settings of the same angular interaction suffice for all the gates below, regardless of the length of the program.** Two encounters with different strengths cancel an unwanted dependence on the orientation of the triplets. In the controlled-sign example, stopping after the first encounter puts over 93% of the probability outside the code for input $|11\rangle$. The second restores the code exactly in the scattering limit.

| Gate | Angular encounters | Spins involved | Extra prepared bits |
|---|---:|---:|---:|
| $T$ or $T^\dagger$ | 1 | 4 | 0 |
| Hadamard | 2 | 4 | 0 |
| $X$ | 3 | 4 | 0 |
| Controlled $Z$, $S$ or $S^\dagger$ | 4 | 8 | 0 |
| CNOT | 6 | 8 | 0 |
| Toffoli | 22 | 12 | 0 |

These are constructive upper bounds. In the plane-wave convention the maps include the **absolute scalar phase** on the code. The table counts ordered encounters. Wiring, incoming radial motion, preparation of the encoded data and the choice of program are supplied. The constructions use no measurements.

## 1. The interaction and the code

For four addressed spins let $T_{ij}=(I+P_{ij})/2$ be the triplet projector, with $P$ the swap. Use precisely the R88 family

$$
M=2[eT_{12}+fT_{34}+d(T_{13}+T_{14}+T_{23}+T_{24})],
\qquad U(d,e,f)=\exp[-i\pi(\sqrt{M+I/4}+I/2)] .
$$

All strengths below are positive. All generators satisfy $2I\le M<310I$. They commute with common rotations. Their eigenvalues, in the order SS, ST, TS and then TT of spin 0, 1, 2, are

$$
6d,\quad 6d+2f,\quad 6d+2e,\quad
2d+2(e+f),\quad 4d+2(e+f),\quad 8d+2(e+f).
$$

Here S and T denote the singlet and triplet sectors of a pair. Denote $\sqrt{\lambda+1/4}$ by the index of an eigenvalue $\lambda$. The two spin-zero basis vectors in a block are

$$
v_0=|ss\rangle,\qquad
v_1=(|t_+t_-\rangle-|t_0t_0\rangle+|t_-t_+\rangle)/\sqrt3.
$$

Throughout this note angles are in **units of $\pi$**. Write $E(u)=e^{i\pi u}$, $D(u)=\mathrm{diag}(1,E(u))$ and

$$
\alpha=\tfrac12+\arcsin(1/\sqrt3)/\pi,\qquad
|0\rangle=v_0,\quad |1\rangle=E(\alpha)v_1.
$$

This fixed basis convention preserves the R88 label readout. It matters for coherent inputs. If a source supplies amplitudes in the unphased R88 basis, an actual $D(\alpha)$ converts them to this encoding, and $D(-\alpha)$ converts them back. Those optional interfaces are outside the table.

## 2. One-block operations with an exact scalar

A local encounter $L(u,c)$ should act as $E(c)D(u)$. Choose

$$
a=\tfrac32+((-c-2)\bmod 2),\qquad b=a+((-u)\bmod 2),
$$
$$
d=(a^2-1/4)/6,\qquad e=f=(b^2-1/4-2d)/4 .
$$

Both remainders lie in $[0,2)$. The two code indices are $a,b$. The scalar comes from $E(-a-1/2)=E(c)$. Since $b\ge a\ge3/2$, $e=f\ge d\ge1/3$. The largest eigenvalue is $b^2-1/4+6d<42$. We abbreviate $L(u,0)$ to $D(u)$ when specifying a word.

Now use the same setting on the pairing 13,24 instead of 12,34. Put $\phi=2\arcsin\sqrt{2/3}/\pi$ and call the crossed $L(\phi,-1/2)$ operation $B$. Its inverse on the code is crossed $L(-\phi,1/2)$. To see the action, the crossed double singlet has coordinates $w=(1,\sqrt3)^t/2$ in the **unphased** basis. In that basis the crossed operation before its scalar is

```math
ww^t+E(\phi)(I-ww^t)=iD(-\alpha)H D(-\alpha),
\qquad H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

The equality follows by using $E(\phi)=(-1+2i\sqrt2)/3$. Change to the encoded basis by conjugating with $D(\alpha)$ on the right and its adjoint on the left. The specified scalar cancels $i$, giving

$$
B=D(-2\alpha)H,\quad H=D(2\alpha)B,\quad
X=B^\dagger D(1)B,\quad T=D(1/4).
$$

In these identities the rightmost matrix acts first. The continuous formula for $L$ allows any requested phase if settings may be tuned. Only finitely many of its values are needed here.

## 3. Two encounters remove the orientation dependence

Select the first spin pair of each of two encoded blocks and apply both encounters to those **same four spins**. For each encounter $i$, let $q_i,q_i+s_i,q_i+t_i$ be the desired TT indices. Choose

| $i$ | $s_i$ | $t_i$ |
|---|---:|---:|
| 1 | $11/21$ | $32/21$ |
| 2 | $73/21$ | $178/21$ |

The key is to impose the even-integer phase gaps on the **sum** of the two rows. The individual gaps need not be even. Solving the squared-index differences $2d_i,6d_i$ gives

$$
q_i=\frac{t_i^2-3s_i^2}{2(3s_i-t_i)},\qquad
d_i=(s_i^2+2q_i s_i)/2,\qquad
F_i=(q_i^2-1/4-2d_i)/2,\qquad a_i=\sqrt{6d_i+1/4}.
$$

Then $e_i+f_i=F_i$. All these parameters are positive. The exact maxima of $M_1,M_2$ are respectively $131296/441$ and $229231132/741321$. The minima exceed two because $d_i>1$. The two generators have the same sector projectors. Their TT phase products are identical in every orientation since $s_1+s_2=4$ and $t_1+t_2=10$.

To choose the phase remaining between labels, set $A=a_1+a_2$, $Q=q_1+q_2$, $b=\sqrt{a_2^2+F_2}$ and $e_2=f_2=F_2/2$. The following choices specify the three raw operations $R_j$.

| $j$ | $k_j$ | Desired controlled phase $E(k_j)$ |
|---|---:|---:|
| $Z$ | 9 | $-1$ |
| $+$ | $17/2$ | $i$ |
| $-$ | $15/2$ | $-i$ |

For row $j$ set

$$
h=A+Q+k_j-2b,\qquad g=\sqrt{4(a_1^2+F_1)-h^2},\qquad
x=(h+g)/2,\quad y=(h-g)/2,
$$
$$
e_1=(x^2-a_1^2)/2,\qquad f_1=(y^2-a_1^2)/2.
$$

The rational square bounds in the replay verify

```math
a_1+\sqrt{a_1^2+2F_1}<24<h<25.7<2\sqrt{a_1^2+F_1}.
```

Hence $g$ is real and $y>a_1$ by squaring $h-2a_1>g$. Both strengths are positive and their sum is $F_1$.

Define $\gamma=A+1$, $\ell_j=x+b-A$ and $r_j=y+b-A$. On the **full sixteen-dimensional space of the addressed pairs**, the product $R_j=U_2U_1$ has phases

$$
E(-\gamma),\quad E(-\gamma-r_j),\quad
E(-\gamma-\ell_j),\quad E(-Q-1)
$$

in SS, ST, TS, TT. The cross ratio equals $E(x+y+2b-A-Q)=E(k_j)$. Each first-pair label is the logical bit of its block, and every orientation of each pair is preserved by the product. Therefore the corrected gate on blocks $a,c$ is exactly

$$
C_j(a,c)=L_a(\ell_j,\gamma)D_c(r_j)R_j(a,c)
=\mathrm{diag}(1,1,1,E(k_j)).
$$

The common phase is paid for in the first correction. This also fixes relative phases if such words are compared coherently. A physical switch that conditionally routes an entire scattering history would require its own analysis. The controlled gates here are implemented directly on the spins.

The benefit of the two encounters is a smaller peak generator than the single R88 controlled-sign design, whose maximum eigenvalue was $9024.75$. The comparison concerns a dimensionless angular operator. It does not establish a minimum or a reduction of total physical energy.

## 4. Logic, including the phase of every input

Conjugating $C_Z$ by $B$ on its target gives CNOT in six encounters, since $D(-2\alpha)$ commutes with the controlled sign. For Toffoli let $a,c$ be controls and $t$ the target. For bits,

$$
at+ct-(a\mathbin{\mathrm{xor}} c)t=2act .
$$

Consequently $C_+(a,t)$, $C_+(c,t)$, CNOT$`(a,c)`$, $C_-(c,t)$, CNOT$`(a,c)`$ in time order restore $c$ and contribute precisely $(-1)^{act}$. Put $B_t$ before and $B_t^\dagger$ after the word to flip $t$ only when both controls are one.

The direct version uses 26 encounters. Combine diagonal corrections on $a$ and $t$ while these blocks participate only through their labels. Define the five-encounter partial CNOT word $P(a,c)$ in time order as $B_c,R_Z(a,c),D_c(r_Z),B_c^\dagger$. The control correction is deferred. The full 22-encounter word follows in **time order**.

| Order | Operations | Count |
|---|---|---:|
| 1 | $B_t$ | 1 |
| 2 | $R_+(a,t), R_+(c,t), D_c(\ell_+)$ | 5 |
| 3 | $P(a,c)$ | 5 |
| 4 | $R_-(c,t), D_c(\ell_-)$ | 3 |
| 5 | $P(a,c)$ | 5 |
| 6 | $L_a(\ell_++2\ell_Z,5\gamma), D_t(2r_++r_-), B_t^\dagger$ | 3 |

Each raw double encounter remains intact. The scalar $E(5\gamma)$ cancels all five raw scalars. The code returns after every double encounter, so the proof uses commutation only where the code is intact. No clean work bit is needed.

The finite setting count is four raw triples (three first rows and a shared second), two crossed settings, four one-block phases for $H,X,T,T^\dagger$, six corrections for $C_Z,C_+,C_-$ and four further corrections for the compressed Toffoli. Port addresses vary with program size. The ordered strength triples do not.

## 5. Checks and limits

Run **python check.py** with NumPy. Exact rational intervals certify the parameter splits and generator ceilings. Floating-point tests construct the four-spin swaps, diagonalize the full angular matrices, test all sixteen physical columns of each raw product, and apply the words to every encoded input column on four, eight and twelve spins. These tests compare complex amplitudes before projection, with tolerance $3\times10^{-11}$ and no fitting of a global phase. The exact identities above supply the proof.

This result concerns the scattering matrices of a supplied Hamiltonian family. The finite-room comparison must budget an incoming coordinate for every encounter. The settings assume specified real strengths, timing and accessible ports. Neither a fresh blank supply nor a physical method for selecting the program follows from this gate construction.
