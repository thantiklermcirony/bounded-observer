# What a static boundary forgets

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Proofs](Frequency.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

An outside observer measures how a terminal responds while the machinery behind it stays hidden. A static measurement can erase every trace of the phase gain. Pairing two frequencies restores some information. We give an exact ambiguity and show [how to resolve it](../Inverse/README.md).

## 1. What the observer buys with a second setting

Take one terminal of known orientation $z=\pm1$. Write the centered generator and sign as

```math
H=\begin{pmatrix}A&W^\dagger\\ W&D\end{pmatrix},\qquad S=\mathrm{diag}(z,Z),\qquad
J=\alpha SH+\bar\alpha HS,\qquad \alpha=(1-i\lambda)/2.
```

Here $A,\lambda$ are real, $W$ is a column, $D$ is finite Hermitian and $Z$ is a Hermitian involution. $Z$ need not commute with $D$. We adopt the [signed interaction](../../R75/Orientation/README.md) on selected blocks, linearly extended to centered generators. The origin of energy, subtraction of the background and relative calibration of the two terms matter. These are physical assumptions.

At a real frequency $x_i$ outside the hidden spectrum, define
$$
k_i=-(D-x_iI)^{-1}W,\quad L_i=\binom 1{k_i},\quad
f_i=A+W^\dagger k_i,\qquad HL_i=\binom{f_i}{x_i k_i}.
$$
The ordinary boundary response of $H-x_iI$ is $f_i-x_i$. This is the standard [Feshbach–Schur reduction](https://arxiv.org/abs/2105.02058). Equating the two evaluations of $U_{ij}=L_i^\dagger H L_j$ gives
$$
U_{ij}=f_j+x_jN_{ij}=f_i+x_iN_{ij},\qquad
N_{ij}=k_i^\dagger k_j=\frac{f_i-f_j}{x_j-x_i},\quad
N_{ii}=-f'(x_i).
$$
The quotient applies to distinct settings. The derivative follows by taking the limit. In particular a constant $f$ on a regular interval forces $W=0$.

We also assume access to the **complex** response $T_{ij}=L_i^\dagger J L_j$. One mathematical implementation uses two copies with diagonal blocks $H-x_iI,H-x_jI$ and a weak cross coupling $\epsilon J$. Eliminate both hidden sectors. The derivative of the off-diagonal terminal element at zero is $T_{ij}$. To see this, differentiate the block quadratic form between the two lifted vectors. Changes to the lifts have zero terminal component, and the unperturbed equations have zero hidden component. Only the inserted coupling survives. An ordinary static derivative of a single block gives $T_{ii}$. A reference is required to read the phase of $T_{ij}$. Ordinary terminal spectroscopy alone does not supply it.

## 2. Where the missing information sits

Write $B_{ij}=k_i^\dagger Z k_j$. Multiplication gives
$$
T_{ij}=\alpha(zf_j+x_j B_{ij})+\bar\alpha(zf_i+x_iB_{ij}).
$$
In particular $T_{ii}=zf_i+x_i B_{ii}$. At zero the eliminated answer coincides with the local rule. Away from zero the hidden correction is at most $|x_i|N_{ii}$ in magnitude, attained for a uniform sign. Even knowing the correction on every diagonal does not give $\lambda$.

Let $P=(I-zZ)/2$ project onto the sign opposite the terminal. Define $K$ by its columns $k_i$, $G=K^\dagger P K$ and $M=U-zT$. Substitution eliminates all boundary terms and gives the key equation
$$
\boxed{ M_{ij}=[x_i+x_j+i\lambda(x_i-x_j)]G_{ij},\qquad 0\preceq G\preceq N. }
$$
The matrix inequalities follow because $N=K^\dagger K$. $M$ is observable under the stated controls. The geometry of the hidden states enters through a positive matrix.

## 3. Precisely what two opposite settings allow

Take $x_-=-t,x_+=t$ with $t>0$. Measure
$$
d_i=M_{ii}/(2x_i)=G_{ii},\qquad
u=\frac{T_{-+}-z(f_++f_-)/2}{2izt}=\lambda G_{-+}.
$$
Suppose the ordinary response is realizable and $0\le d_i\le N_{ii}$. A nonzero real trial gain $l$ is allowed, with extra uncoupled levels permitted, exactly when
$$
|u/l|^2\le d_-d_+,\qquad
|N_{-+}-u/l|^2\le(N_{--}-d_-)(N_{++}-d_+).
$$
For zero gain require $u=0$ and some off-diagonal value satisfying both disks in place of $u/l$. These are the determinants for $G$ and $N-G$. To see sufficiency define a form on the span of $K$ by $\langle Ka,C Kb\rangle=a^\dagger G b$. Domination by $N$ makes it well defined and $0\le C\le I$. Extend by zero, double the space, and take

```math
P=\begin{pmatrix}C&\sqrt{C(I-C)}\\\sqrt{C(I-C)}&I-C\end{pmatrix}.
```

This squares to itself. Extend $D$ with a decoupled block away from the settings, extend $W$ by zeros and use $Z=z(I-2P)$. The measured entries follow. This construction allows $Z$ to mix coupled and uncoupled levels.

A useful bound follows by projecting the difference $k_--k_+$. Put $`\delta=N_{--}+N_{++}-2\mathrm{Re}\,N_{-+}`$. Then

```math
(d_-+d_+-\delta)/2\le\mathrm{Re}\,G_{-+}\le(d_-+d_+)/2.
```

For invertible $D$ and $Pk(0)\ne0$, both bounds tend to the same positive value as $t\to0$. Exact data then determine the gain in the limit. Dividing noisy measurements by $t$ has a cost.

## 4. Sharp example

Set $D=\sigma_x\oplus2$, $W=e_1$, $A=0$, $z=-1$, $P=e_2 e_2^\dagger$, $\lambda=1$. For $`0<t<1/\sqrt2`$,
$$
k_\pm=-(\pm t,1,0)^T/(1-t^2),\qquad d_-=d_+=u=(1-t^2)^{-2}.
$$
The bound gives precisely $1\le l\le(1-2t^2)^{-1}$. The upper endpoint uses $P'=e_1e_1^\dagger+vv^\dagger$ with $v=(0,\sqrt{1-t^2},t)^T$. Its opposite-sign diagonal weights agree and its off-diagonal is reduced by the factor $1-2t^2$. All ordinary readings agree at every regular frequency. The signed diagonals separate at $\pm t/2$. Convex combinations of the two compressed projections followed by dilation realize the full interval.

At $t=1/2$ both gains **1 and 2** fit. At $t=1/10$ the largest compatible gain is $50/49$. The calculation checks five exact ratios and 480 numerical cases including a direct derivative of the doubled system. Lean checks the resolvent and scalar identities, bounds and rival factors. The matrix realization and derivative argument are written proofs.
