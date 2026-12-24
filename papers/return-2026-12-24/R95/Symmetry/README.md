# When is there only one exchange strength?

[R95 overview](../README.md) · [Finite exchange model](../Inertia/README.md) · [Exact matrix test](check.py) · [Replay](results.txt)

**One ambient symmetry test and one restriction rule suffice.** Before singling out the arrival calibration, require invariance under simultaneous changes of the full ambient basis. Then retain only generators commuting with the arrival on each site. This gives the projected equal-strength exchange of Inertia for $U(3)$ or $O(4)$. On four real modes, proper rotations alone leave an extra coupling that changes the predicted spectral ratio.

## 1. What the symmetry fixes

Consider an exchange-symmetric two-register term bilinear in the **ambient calibration generators**. The complex generators are traceless Hermitian matrices. The real-rotation generators are $-i$ times real skew matrices. This excludes other real symmetric operators, arbitrary additional interactions, and couplings to spectator registers. Site permutation symmetry gives the same term to each unordered pair. An additive constant has no effect here.

Choose a Hermitian generator basis $T_\alpha$ orthonormal for $\mathrm{tr}(XY)/d$. Write the interaction as $\sum C_{\alpha\beta}T_\alpha\otimes T_\beta$ with $C$ real symmetric. Under simultaneous ambient changes of basis the generators transform orthogonally. A scalar matrix $C=J I$ always works. To see when it is forced, the [script](check.py) uses an unnormalized skew basis $B_i$ with Gram matrix $G_{ij}=-\mathrm{tr}(B_iB_j)/d$. The corresponding scalar tensor has coefficient matrix $J G^{-1}$.

For each generator $B$ let $A$ be the coordinate matrix of $X\mapsto[B,X]$. Differentiate the invariance of the tensor to get $AC+CA^\top=0$ in these coordinates. Conversely these equations imply invariance under every exponential and hence the connected group. The scalar center of $U(3)$ acts trivially. For $O(4)$ also require $RCR^\top=C$ for the induced action of one reflection. Exact elimination gives

| Simultaneous symmetry | Symmetric coefficients | Constraint rank | Free strengths |
|---|---:|---:|---:|
| $U(3)$ | 36 | 35 | 1 |
| $SO(4)$ | 21 | 19 | 2 |
| $O(4)$ | 21 | 20 | 1 |
| Connected retained symmetry alone, either branch | 10 | 8 | 2 |

Thus the ambient assumption can remove the independent central strength. It leaves the overall sign and scale free. Inertia chooses $J>0$.

## 2. What the restriction adds

Let $F=\mathrm{diag}(-1,-1,1)$ or the realification of $iI_2$. Since $F^2=\pm I$, the map

$$
Y(X)=\tfrac12(X+FXF^\dagger)
$$

is an orthogonal projection onto generators commuting with $F$. **Average the two registers independently.** The two-leg tensor becomes $Y C Y^\top$. For the scalar ambient tensor,

$$
Y G^{-1}Y^\top=Y G^{-1}=G^{-1}Y^\top .
$$

Hence one-leg averaging gives the same term in this case. In orthonormal coordinates this is simply $J$ times the sum of equal-generator products over a retained orthonormal basis. Its rank is four. A simultaneous common application of $F$ to both legs instead leaves the full ambient exchange unchanged.

For a direct check of normalization, expand swap $\mathsf S$ in any complete Hermitian basis orthonormal under the normalized trace. It is $1/d$ times the sum of all equal-basis products. Projecting its first operator leg onto the ambient generators removes the scalar component for $d=3$, or retains the transpose-odd part for $d=4$. Composing with $Y$ gives exactly the map $P$ of Inertia. The interaction is therefore $Jd(P\otimes{\rm id})\mathsf S$. This is an operator construction. No state channel implementing the traceless or transpose-odd projection is assumed. A time average of switched Hamiltonians would require control of switching errors.

The independent restriction is extra physics. Commuting with the arrival does not by itself remove terms containing two generators that both change sign. Imposing symmetry **only after** the restriction also fails to select the relative strength, as the last row of the table shows.

## 3. Why a single reflection matters

Identify the real skew generators with oriented two-planes in four dimensions. The Hodge star $`*`$ maps each coordinate plane to its oriented complement. It is a symmetric involution, commutes with proper rotations and changes sign under a reflection. The two independent invariant tensors for $SO(4)$ are therefore described by $`J I+K*`$ in orthonormal coordinates. Both eigenspace strengths are positive if $J>|K|$.

With orientation $1234$ and real coordinates ordered as the real components followed by the imaginary components, $F$ is proportional to $-(e_{13}+e_{24})$. It has star eigenvalue $-1$. Direct projection shows that the three retained split generators have star eigenvalue $+1$. Hence the central and split strengths are $J-K$ and $J+K$. In the two-rotor relative sector the energies up to a common constant are

$$
(J-K)k^2+(J+K)\ell(\ell+2).
$$

Here each of the four unscaled real generators squares to identity in the Hermitian convention, so the subtracted one-site terms are constants. The gap ratio becomes $3(J-K)/[2(J+K)]$. Taking $J=3,K=1$ gives **3/4** while keeping proper rotations and site permutations. Exchanging the orientation convention swaps the labels of the two star eigenspaces.

A reflection before restriction kills $K$. Equivalently one can separately test equal interaction strength in the two ambient star sectors. Neither equality follows from the available connected rotations. The newly isolated experimental question is whether the microscopic coupling treats these two sectors equally **before** the arrival is selected.

Run `python -B check.py` with Python and SymPy. The script verifies the ranks, projected inverse Gram matrices and counterexample with exact arithmetic.
