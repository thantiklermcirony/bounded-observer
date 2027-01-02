# A sharp threshold for a single signed reading

**R577 · Contact classification for the nine isospectral walks**  
[Family and frequency classification](Partner.md) · [Independent rest test](Stay.md) · [Checks](threshold.py) · [Transcript](threshold.txt)

Suppose the entire untwisted frequency list agrees exactly with the reference on the three-ring. The permitted hidden matrices in this calibrated family are then

```math
 D=e^{2\pi i m/3}e^{-2\pi i nX/3},\qquad m,n\in\{0,1,2\}.
```

At any twist let $P$ project onto the eigenvalue-one space of $V_D(k)$. Use $L_j=-i(\partial_jV_D)V_D^\dagger$ and its compression $T_j=PL_jP$ on that space. For any unit state $g$ there measure the signed, ordered reading

```math
 b=\mathrm{Im}\,\langle T_z g,T_x T_y g\rangle.
```

The inner product is conjugate-linear on the left. Use the axis calibration for which the cone at the origin has $b=1$. Each compressed matrix has norm at most one.

**Sharp test.** One result $b<-13/16$ selects $D=I$. Equality at $-13/16$ is possible for either of the two competing determinant-one choices. The reference attains $-1$, leaving a gap of $3/16$.

| Choice | Signed readings at zero-phase contacts in a single symbol |
|---|---|
| Reference | $+1,-1$ |
| $m=0$, $n=1,2$ | $+1,+1/4,-13/16,-13/16$ on the four primitive contacts |
| $m=1,2$, any $n$ | $+1$ at the origin, zero elsewhere when a contact is present |

The independent record factors out of the operators. An entangled record preparation gives a convex combination of the readings on the reduced contact space. Likewise a three-ring direct sum over its momenta preserves the threshold. With exact calibration, a reported value $\widehat b$ with error at most $e$ suffices if $\widehat b+e<-13/16$. A true reading of $-1$ guarantees success under this rule for $e<3/32$. This margin covers the final reading only. It does not cover approximate spectra, probes that mix nearby phases, or departures from the specified eight marks.

## Proof

Use $A,B,F$ from [the spectral derivation](Partner.md). Away from the origin and its copies the contact dimension before the record factor equals $\dim\ker(FD-I)$, which is at most two. A contact of dimension two needs $\det D=1$. For $m\ne0$ an additional contact therefore has dimension one. The three compressed Hermitian matrices are real scalars, making $b=0$. For the reference the squared symbol in each branch has scalar part $\cos 2x\cos 2y\cos 2z$. This follows by multiplying $W_+W_-$ or its reverse. A zero-phase contact needs that product of cosines to equal one. Then both squared blocks equal $I$. The phase generators in the two-dimensional contact are the derivatives of the first squared block divided by $2i$ after identifying the two branches by $W_-$. Multiplying the Pauli factors gives $X,(\cos 2x)Y,(\cos 2z)Z$. The signed reading is $\cos 2y$, taking both signs.

It remains to classify the contacts for $D=e^{-i\theta X}$ with $\theta=2\pi n/3$ and $n=1,2$. Write $a=\mathrm{tr}(A)/2$, $c=\mathrm{tr}(B)/2$ and $|Q|^2=\mathrm{tr}(Q^\dagger Q)/2$ for a two-by-two matrix. For $A,B$ and their real-coefficient quaternionic combinations the product with the adjoint equals the squared norm times $I$. Since $A\pm B$ are unitary, one has $|A|^2+|B|^2=1$ and $BA^\dagger=-AB^\dagger$. The Schur expression reduces to

$$
 F=-A-B(I-A)^{-1}B
   =\frac{|B|^2 I-2(1-a)A-2cB}{|I-A|^2}.
$$

Indeed $(I-A)^{-1}=(I-A^\dagger)/|I-A|^2$, $BA^\dagger B=-A|B|^2$ and $B^2=2cB-|B|^2I$. Also $F$ is unitary. For every lower input $h$, the upper input $(I-A)^{-1}Bh$ is unchanged by $U$ while the lower output is $Fh$. Norm preservation gives the claim. Hence $FD$ is in $SU(2)$, and even one eigenvalue one forces $FD=I$.

Use $s_j=\sin j$ and $c_j=\cos j$ for $j=x,y,z$. From the Pauli products in [the site calculation](Stay.md), $a=c_x c_y c_z$ and $c=-s_x s_y s_z$. To achieve $F=D^\dagger$ both its $Y,Z$ coefficients must vanish. The displayed expression for $F$ gives precisely

```math
 \begin{pmatrix}u&-v\\v&u\end{pmatrix}
 \begin{pmatrix}s_y c_z\\c_y s_z\end{pmatrix}=0,\qquad
 u=(1-a)c_x,\quad v=c s_x .
```

If $u=v=0$, then $c_x=0$ since $a\ne1$ away from origin copies. This gives $a=c=0$, so the scalar part of $F$ is $|B|^2/|I-A|^2\ge0$. The target scalar is $\cos\theta=-1/2$, excluding this case.

Otherwise the real matrix is invertible. Either $y,z$ are both multiples of $\pi$ or both equal $\pi/2$ modulo $\pi$. Shift $x$ by $\pi$ along with either transverse coordinate when needed. This preserves the full symbol and all its derivatives and reduces to the following two cases.

1. At $y=z=0$ one has $B=0$, $F=-e^{ixX}$. Thus $x=\theta+\pi$ modulo $2\pi$. The contact is the minus branch. Its three generators are $`X,-\cos x\, YD,-\cos x\, ZD`$. The last two are a proper rotation in the transverse plane times the common scalar $-\cos x$. The signed reading is $\cos^2 x=1/4$.
2. At $y=z=\pi/2$ one has $A=0$, $F=e^{2ixX}$. Thus $x=\theta/2$ modulo $\pi$. The two primitive points both give $b=-(\cos^2 x+\sin^4 x)=-13/16$ by section 3 of [the spectral proof](Partner.md).

Together with the origin this exhausts the determinant-one competitors. The signed reading is independent of $g$ at each such point because the three compressed matrices form an orthogonal Pauli frame with the indicated axis scales. The [script](threshold.py) computes the compressed products directly from the unreduced four-dimensional symbols and checks the elimination formulas separately.
