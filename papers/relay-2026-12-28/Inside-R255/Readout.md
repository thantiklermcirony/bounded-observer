# Can a ring tell us which way a charge moves?

**R255 · What is independent, what a false positive looks like, and one way to tell**

[Guide](README.md) · [Ring](Ring.md) · [Low energies](Charged.md) · [Try the diagnostic](index.html)

## 1 · Audit the degeneracy first

The four rows in [Ring §4](Ring.md) are linked by symmetry. On the even ring, with indices periodic, the canonical transformations

$$
S:\quad c_{1j}\mapsto c_{2j},\quad c_{2j}\mapsto(-1)^j c^\dagger_{1,j+1},
\qquad R:\quad c_{1j}\leftrightarrow c_{2,-j}
$$

preserve the uniform Hamiltonian for every attraction and phase. Under $S$ the first hop goes to the second and the second to the adjoint of the shifted first. Under $R$ each hop becomes the other one's reflected adjoint. The density products are preserved after summation. The maps on sector labels generate quarter rotations and reflections. They need not preserve the chosen physical charge. The separated-chain check is particularly simple. Each single-chain spectrum is even in the spin seam angle by complex conjugation and even in the magnetization by spin reversal followed by conjugation. At zero extra flux the sector energies are therefore invariant under the signed permutations of the two entries of $N$.

The eight signed states form one orbit. A match in four sectors is weaker evidence than four independent matches. This is also a warning about counting tests of a general framework when they share a premise.

### Select by energy alone

[The multiplet calculation](multiplet.py) searches the entire uniform-copy spectrum before looking at charge. All number sectors are used for computation. Retain every state in the first excited level within absolute tolerance $10^{-9}$. Divide the two-site translation by its vacuum phase. For the two resulting phases $-\exp(\mp 2\pi i/L)$, label the eigenspaces $+$ and $-$ in that order. These are measured phases. Their interpretation as propagation directions is a separate question.

| Sites | Levels searched | First gap | Multiplicity | Next distinct gap |
|---:|---:|---:|---:|---:|
| 6 | 4,096 | 0.08039921 | 8 | 0.10749029 |
| 10 | 1,048,576 | 0.05218388 | 8 | 0.09309135 |

The [two searches](multiplet.txt) give the same charge characters, the traces of $z^Q$ on these two spaces,

$$
\chi_+(z)=z^3+z^{-3}+z^4+z^{-4},\qquad
\chi_-(z)=z^5+z^{-5}+2.
$$

The second moments agree. The fourth moments differ by $-576$. Even one setting $z=e^{i\pi/3}$ distinguishes the two characters, giving $-3$ and $+3$. That setting alone does not reconstruct them. Both sizes were checked for the uniform copy. With the mirror attached one needs $M$ above the level being identified, as it is here for $G=8$. No extrapolation of the multiplicity to all sizes is assumed.

## 2 · The slope test and its hidden constraints

Add forward seam angles $(2f,f)$ to the two species. This is a static external probe. In the first multiplet with projector $P$ take $\mathcal J=-L P(\partial_f H)P$ and let $D$ equal $+1$ and $-1$ on the two translation spaces. The squared fraction of the current unexplained by a single positive conversion factor is

$$
\min_{\lambda\ge0}\frac{\mathrm{Tr}[(\mathcal J-\lambda D Q)^2]}
{\mathrm{Tr}(\mathcal J^2)}.
$$

The numbers are 0.04673468 at six sites and 0.00349617 at ten. The two neutral slopes have opposite signs and magnitudes 0.12941593 and 0.04538687 respectively in these units. Taking only the neutral trace would hide the discrepancy. The computation checks arbitrary basis mixing with a discrete Fourier matrix and compares both signs of a small flux with the perturbed spectra.

For a differentiable sector minimum, write its two separate negative seam derivatives in common units as $(X,-Y)$ for $N=(2,-1)$. The evenness properties of §1 force the other three vectors to be $(Y,X),(-X,-Y),(Y,-X)$. Consequently the four slopes for the physical charge, in the order 3, 4, 5, 0, satisfy

$$
(p,q,r,u)=(2X-Y,2Y+X,-2X-Y,2Y-X).
$$

In particular $p^2+q^2=r^2+u^2$ and $5p=-3r-4u,\ 5q=-4r+3u$ hold already at finite size. **Even a perfect balance in this test cannot establish the chiral interpretation.** With the velocity of [Ring §4](Ring.md) and units $-L/v$ for the derivatives, the [18-site values](flux-long.txt) are $2.834808,3.915769,-4.833500,0.081615$. Their extrapolation would require control of derivatives. The next test avoids that requirement.

## 3 · Fix a finite twist and divide by an energy

Let $E_N(f)$ denote the lowest energy in the specified number sector, with $E_0$ denoting the balanced sector. Take $f=\pi/20$. Form

$$
s_N=-\frac{\pi[E_N(f)-E_N(-f)]}{2 f [E_N(0)-E_0(0)]}.
$$

There is no fitted velocity. The balanced-sector energy cancels in the numerator by evenness. These readings require tracking a particular sector or continuously identifying its branch. When only $Q$ is resolved there can be neutral and other ambiguities. The complete-multiplet procedure in §1 avoids selecting by microscopic number at zero twist.

For the tuned ring the residual $W=5J-2\epsilon N$ becomes $hN-5(2,1)f/\pi$. Over the stated interval, each component divided by 5 stays within $1/2$ in absolute value. Thus the chosen parity-allowed current minimizes the proposed quadratic spectrum. The predicted difference of scaling dimensions from the balanced state is $1/2-hQ f/(2\pi)$. If the scaling law holds at these three fixed settings for the selected minima, $s_N\to hQ$. This uses no exchange of a derivative with an infinite-volume limit.

| Sites | R3 | R4 | L5 | L0 | Largest absolute error |
|---:|---:|---:|---:|---:|---:|
| 6 | 1.60858 | 3.54916 | −3.80503 | 0.84143 | 1.39142 |
| 10 | 2.54809 | 3.85345 | −4.61170 | 0.27262 | 0.45191 |
| 14 | 2.77321 | 3.92641 | −4.80507 | 0.13664 | 0.22679 |
| 18 | 2.86342 | 3.95567 | −4.88259 | 0.08223 | 0.13658 |
| Scaling target | 3 | 4 | −5 | 0 | 0 |

These [finite calculations](twist-long.txt) use the Hamiltonian itself. The exact charges are always integers, including zero. The deviations concern response, never a fractional correction to charge. Four sizes do not prove a limit.

## 4 · Invert the two-parameter model

Keep the same $N,J$ labels from [Families](Families.md) while changing stiffness and phase from $K,\theta$ to $K',\theta'$. Within the proposed spectrum let

$$
A=K'/K,\qquad B=K'(\theta-\theta')/\pi,\qquad
W'=K'(J-\theta'\epsilon N/\pi)=hAN+B\epsilon N .
$$

The spin stays $h/2$. The dimension and its excess over the pure chiral value are

$$
x=\frac{1+A^2+B^2}{4A},\qquad x-\frac12=\frac{(A-1)^2+B^2}{4A}.
$$

Both parameters must be right for a pure chiral label. For 3450, the three-setting readings in the limit are, provided the same branches remain minimizing,

$$
(s_3,s_4,s_5,s_0)=(3T-4D',4T+3D',-5T,5D'),\quad
T=\frac{2A^2}{1+A^2+B^2},\quad D'=\frac{2AB}{1+A^2+B^2}.
$$

This follows by expanding the energy under the extra twist, which replaces $W'$ by $W'-K'(2,1)f/\pi$. The odd part reads $W'\cdot(2,1)/(2x)$. The quadratic term cancels. In particular use only $T=-s_5/5$ and $D'=s_0/5$. The necessary domain and unique inverse are

$$
d=2T-T^2-(D')^2=\left(\frac{2A}{1+A^2+B^2}\right)^2>0,\qquad
A=\frac{T}{\sqrt d},\qquad B=\frac{D'}{\sqrt d}.
$$

Every interior point of the disk gives a unique algebraic solution with $A>0$. One must still check the physical parameter range and branch inequalities. The target $(-5,0)$ forces $K'=5,\theta'=2\pi/5$ on these branches. Other currents, phase periods, unequal velocities or interactions outside the family are outside this uniqueness claim.

Applying the inverse provisionally to finite data gives apparent $(K',\theta'/\pi)$ of $(3.979,0.3558)$ at six sites and $(4.885,0.3966)$ at eighteen. The two remaining ratios at eighteen differ from their reconstructions by roughly $-0.00035,+0.00025$. The slope identities in §2 explain why this cross-check can look excellent even when the inferred parameters are biased. Finite differences also involve curvature beyond those identities.

## 5 · An exact control that passes a weaker test

Turn off the density interaction, keep $\theta=2\pi/5$ and retain the four labels. In the separated free chains the occupied momenta are consecutive around the band minimum. Summing the cosine progression, with the occupation sign included, gives for each chain with offset $n$ and spin seam $\alpha$ in the principal interval

$$
E(n,\alpha)=-\frac{\cos(\pi n/L)\cos(\alpha/L)}{\sin(\pi/L)}.
$$

Here $\alpha_i=-\pi hN_i/5+q_i f$ with $q=(2,1)$. The same four charge sectors have low energies and the same relative signed response pattern. Expanding this exact expression gives $x=13/10$ at velocity one and the three-setting limit

$$
(s_3,s_4,s_5,s_0)=(3,4,-5,0)/13.
$$

This **factor of thirteen** is an observable distinction inside the model family. Fitting a free overall scale to the response alone loses it. [Code](inverse.py) and [results](inverse.txt) include the finite free control through 1,026 sites and 9,894 checks of the algebraic inverse. The free control concerns these sectors. It need not have the same ordering of the full spectrum.
