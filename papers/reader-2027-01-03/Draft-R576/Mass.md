# A local test for a mass term

**R576 · A finite unitary and its two-tick experimental distinction**  
[Underlying walk](Realize.md) · [Handedness and mass](Hand.md) · [Formal core](RestStep.lean) · [Numerics](localmass.py) · [Output](localmass.txt)

An observer sees the walker stay in place with probability 0.36. Two ticks later the ordinary return probability is 0.1296. Those facts are compatible with qualitatively different laws for a moving wave. In the family studied here, a phase comparison with a reference at rest can decide whether the **entire real propagation law** has the standard massive cosine form.

The mass mechanism has a substantial history. Unitary lattice dynamics for Weyl and Dirac waves appears in [Białynicki-Birula](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.49.6920). The coupling of a walk to its inverse with a local imaginary amplitude and the resulting dispersion appear in [D'Ariano and Perinotti](https://arxiv.org/abs/1306.1934). We ask what operational condition selects that form among spatially varying local alternatives on the calibrated walk. We make no priority claim.

## 1. The amplitude for travel

Use the [eight-mark model](Realize.md) on the lattice of triples of common parity with every coordinate taken modulo a multiple of four. This is a specific microscopic choice. Its lattice directions are provided. The separate [dimension argument](Direction.md) begins on an abstract real space. Suppress the independent record qubit throughout, tensoring all displayed matrices with its identity as needed.

At site $v$ a spin with two branches moves by $r=(i,j,k)$ with signs $\pm1$. The shift coefficient is

```math
 U_r=\begin{pmatrix}0&P_i^X P_j^Y P_k^Z\\P_k^Z P_j^Y P_i^X&0\end{pmatrix},
 \qquad P_i^X=(I+iX)/2
```

where $i$ inside the projector is a real sign. We write $\mathrm i$ for the imaginary unit. There are no self edges. Each $U_r$ is Hermitian and $U_{-r}U_r=0$ because the extreme projectors meet opposite signs. Thus $U$ and $U^2$ have zero on-site blocks. The full step $U$ is unitary by its Fourier product. This no-return property uses the complete site, including all three marks. It does not hold for the coarser three-vertex readout that suppresses two of them.

Keep every moving amplitude in the same direction in Hilbert space, with a real nonnegative scale $a_v$ depending only on the departure site. Allow an arbitrary on-site matrix $R_v$. Explicitly $W_{v+r,v}=a_v U_r$, $W_{vv}=R_v$. Suppose $W$ is unitary on the whole finite lattice. There is a useful restriction before we introduce any mass parameter.

**Uniformity.** The diagonal blocks of $W^\dagger W$ give $R_v^\dagger R_v=(1-a_v^2)I$. Square matrices then give $R_v R_v^\dagger=(1-a_v^2)I$ as well. The diagonal of $WW^\dagger$ and a normalized trace yield

$$
 a_v^2=\tfrac18\sum_r a_{v-r}^2.
$$

Each coefficient has normalized squared trace norm $1/8$. At a maximum of $a_v^2$ every neighbour must share the maximum. The graph is connected, so the moving amplitude is constant. More generally each connected component has its own constant. This selection relies on the prescribed proportional moving blocks. It does not rule out a position-dependent mass in other models.

Exclude the two endpoints of pure motion and pure rest. Write $a=\cos\mu$, $b=\sin\mu$, $0<\mu<\pi/2$. Then

$$
 W=aU+\mathrm i b M,\qquad M=\bigoplus_v M_v,\qquad M_v^\dagger M_v=I.
$$

The magnitude $b$ is free. Unitarity is equivalent to $U^\dagger M=M^\dagger U$. This does not require $M$ to be Hermitian.

## 2. What the observer measures

Let $J_v$ insert an internal state at $v$. In two ticks the mixed travel and stay paths cannot return to the original site. The travelling paths also cannot turn directly back. Hence

$$
 J_v^\dagger W^2 J_v=-b^2 M_v^2 .
$$

Any internal launch has the same ordinary one- and two-tick site-return probabilities $b^2$ and $b^4$. For the second test we do not measure the intervening tick. Use instead two equally weighted coherent paths, one applying $W^2$, one doing nothing. Read the plus output without selecting the final site. For a unit internal launch $\psi$ its probability is

```math
 p_v(\psi)=\tfrac12(1+\mathrm{Re}\,\langle J_v\psi,W^2 J_v\psi\rangle)
 =\frac{1-b^2}{2}+\frac{b^2}{4}\|(M_v-M_v^\dagger)\psi\|^2.
```

Consequently the **smallest possible mean** is $(1-b^2)/2$. Equality on a full-support ensemble at all sites holds exactly when $M=M^\dagger$. A uniform mixture of an internal basis at each site suffices. A single unknown launch need not detect all departures. For finite samples the test bounds errors rather than proving exact equality.

Hermiticity and unitarity give $M^2=I$ and $MUM=U^\dagger$. The step has

```math
 \mathrm{Re}\,W=a\mathrm{Re}\,U,\qquad
 \mathrm{Re}(W^n)=T_n(a\mathrm{Re}\,U)\quad(n\ge0),
```

with $`\mathrm{Re}\,T=(T+T^\dagger)/2`$ and $T_n$ the Chebyshev polynomial. Conversely the first of these identities forces $M=M^\dagger$ when $b>0$. This determines every real return amplitude and the full Hermitian part at every tick. The imaginary part, the specific $M$ and individual transition probabilities need not be determined.

[RestStep.lean](RestStep.lean) checks the residual factorization, trace criterion, unitarity condition for a Hermitian involution, conservation of common commuting records and the all-tick matrix recurrence. The site geometry, initialization, edge analysis and stability proof are on paper.

### A finite precision guarantee

Use the normalized Hilbert–Schmidt norm $`\|A\|_{2,N}^2=\mathrm{tr}(A^\dagger A)/N`$. Let $\delta$ be the mean excess above the minimum for the uniformly mixed launch over all sites and internal states. Even for unsaturated walks,

```math
 \|\mathrm{Re}\,W-a\mathrm{Re}\,U\|_{2,N}^2=\delta,\qquad
 \|\mathrm{Re}(W^n)-T_n(a\mathrm{Re}\,U)\|_{2,N}
 \le \min(n^2,2n/b)\sqrt\delta .
```

Diagonalize the two Hermitian matrices in their own bases. In the mixed bases every entry of the difference of the polynomials is the corresponding difference of values times the overlap of basis vectors. For eigenvalues $\cos\alpha,\cos\beta$ in $[-1,1]$ and $[-a,a]$, the absolute divided difference is at most $n^2$ by $|T_n'|\le n^2$. It is also at most $n/|\sin((\alpha+\beta)/2)|\le 2n/b$ by the cosine difference formula since $\beta\in[\mu,\pi-\mu]$. Squaring and summing proves the bound. If $`a<c\le1`$, the fraction of phases of $W$ with $|\cos\theta|\ge c$ is at most $\delta/(c-a)^2$, by evaluating the residual on their normalized eigenvectors. These are mean bounds. A small affected subspace can remain hard to see.

## 3. Exactly which local terms work?

For the balanced parity lattice we can give the entire answer with arbitrary site dependence. Take $v=(x,y,z)$ and put

$$
 A_v=(-1)^{(x+y)/2}\mathrm{diag}(Y,X),\quad
 B_v=(-1)^{(y+z)/2}\mathrm{diag}(Z,Y),\quad
 D_v=(-1)^x\mathrm{diag}(I,-I).
$$

The first two are Hermitian involutions, anticommute with each other and satisfy $A U=U^\dagger A$ and $B U=U^\dagger B$. The third commutes with all three. These identities follow on each directed edge. For $A$, commute the $Y$ on the left through the first projector and the $X$ on the right through the last two in the upper block. The resulting factors differ by $-ij$, precisely the staggered sign change of $A$. For $B$ the factor is $-jk$. The lower blocks follow by reversing the edge. The sign in $D$ changes when the branch swaps. See [the checks](localmass.py).

### Before the phase test

All site-local, spectator-independent unitaries $M$ obeying $U^\dagger M=M^\dagger U$ can be described by one scalar unit phase $f(h,l)$ for each coordinate pair of opposite parity. Write $M=A C$. Then

$$
 C_v=\mathrm{diag}\left(
 \sum_{i=\pm1} f(x+i,z)P_i^X,\
 \sum_{k=\pm1} \overline{f(x,z+k)}P_k^Z\right).
$$

To prove completeness, $U C=A C^\dagger A U$ implies on an edge $U_r C_v=A_{v+r} C_{v+r}^\dagger A_{v+r} U_r$. Taking the product with its adjoint implies $C_v$ commutes with every $U_r^\dagger U_r=\mathrm{diag}(P_i^X,P_k^Z)/4$. Vary the signs independently. These projectors separate the branches and their individual eigenlines, so $C_v$ has independent phases $t(v,i),s(v,k)$ on the upper and lower lines. Conjugation by $A$ reverses the signs of the eigenlines. Thus

$$
 t(v,i)=\overline{s(v+r,-k)},\qquad
 s(v,k)=\overline{t(v+r,-i)}.
$$

These relations move from one upper label to a lower label and back. They preserve the index pair $(x+i,z)$ on an upper label, $(x,z+k)$ on a lower label. Conversely, two consecutive steps can change the upper sign freely and shift $y$ by $0$ or $\pm2$, at fixed index pair. Thus every allowed $y$ and both signs communicate. The relations give exactly the displayed phases. This proves necessity and sufficiency with no smoothness assumption. On a period $L$ the number of independent phases is $L^2/2$.

### At saturation

Hermiticity of $M$ says $A C A=C^\dagger$. This gives

$$
 f(h+2,l)=f(h,l+2)=\overline{f(h,l)}.
$$

Hence there is one unit circle of choices for each of the two parity classes. Equivalently the complete family is

```math
 M=\sum_{d=\pm1}\frac{I+dD}{2}
 \big(\cos\alpha_d\,A+\sin\alpha_d\,B\big).
```

For a direct proof of this last description, a unitary Hermitian solution flips each endpoint projector, hence exchanges the two eigenlines within each branch. In the upper block it is a real unit combination of $Y,Z$, and in the lower a real unit combination of $X,Y$. Expand in the $A,B$ frame of each block. Along an edge the target coefficients agree with the source coefficients. Otherwise their difference in that frame would annihilate the nonzero travelling rank-one matrix even though the square of the difference is a strictly positive scalar matrix. The connected components of the branch-labelled graph are exactly the two signs of $D$. This proof works on the infinite lattice too. Local saturation at **every site** is needed there in place of a finite global trace.

The two angles do not label distinct free spectra. On each component $AB$ is anti-Hermitian and commutes with $U$. The unitary $\exp(-\alpha_d AB/2)$ conjugates $A$ to the displayed combination. Its physical relevance depends on the permitted preparations and readouts. All these choices conserve a separate qubit by construction. They need not conserve the sign of handedness.

## 4. Opposite waves and the first correction

Use $M=A$ after the allowed block rotation. Put $Q=(\pi/2,\pi/2,0)$ and $T=\mathrm{diag}(Y,X)$. The site sign in $A$ interchanges Fourier waves at $k$ and $k+Q$, where the two contacts have opposite handedness. The exact identity $T U(k+Q) T=U(k)^\dagger$ folds the two waves into

```math
 W_{\mathrm{pair}}(k)=
 \begin{pmatrix}aU(k)&\mathrm i b I\\ \mathrm i b I&aU(k)^\dagger\end{pmatrix}.
```

In the small-phase subspace at the origin take $k=\epsilon u,\ \mu=\epsilon m$. The first-order Hermitian generator, up to a sign convention for time, is

```math
 \begin{pmatrix}u\cdot\sigma&mI\\mI&-u\cdot\sigma\end{pmatrix}\otimes I_{\rm record}.
```

Its square is $(|u|^2+m^2)I$. The partner of the original wave already exists in the marked walk. The coupling, its magnitude and its symmetry need physical justification. The folded model still has other copies. No particle spectrum, antiparticle assignment, second quantization or interaction follows here.

For the branch continuous at the origin the exact massless phase satisfies $\cos(2\omega)=\prod_j\cos(2k_j)$. The massive phase obeys $\cos\Omega=\cos\mu\cos\omega$. Taylor expansion gives

```math
 \Omega^2=\mu^2+|k|^2
 -\frac43\sum_{i<j}k_i^2k_j^2-\frac{\mu^2|k|^2}{3}
 +O((|\mu|+|k|)^6).
```

At equal small $|k|=\rho$, an axial ray and a face diagonal differ in squared phase by $\rho^4/3$ at leading order. This anisotropy tests the chosen lattice model after a length and tick calibration. It is not a prediction for all bounded observers. Taking the continuum limit removes this correction.

## 5. Reproducible distinction

With $a=0.8$, $b=0.6$ on 16 sites the example using free phases and the saturated example both give 0.1296 on the ordinary two-tick return. Their mean interferometric probabilities are 0.5014373 and 0.3200000 respectively. The local test, the unitarity identities, a deliberately broken sign, the recurrence bounds, the two-step formula, the paired symbols and the fourth-order expansion are checked in [localmass.py](localmass.py). These are calculated probabilities. No physical run was made.
