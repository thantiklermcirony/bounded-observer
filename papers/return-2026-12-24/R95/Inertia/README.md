# When calibration contributes actual inertia

[R95 overview](../README.md) · [Matrix checks](check.py) · [Replay](results.txt)

**Two concrete Hamiltonians recover the R93 ratios.** A gapped system gives the desired reversible work when a calibration moves slowly. One copy fails as a self-consistent slow rotor. A different construction with twelve sites per rotor gives both preparation gaps exactly by pair exchange, with no adiabatic approximation. Both mechanisms assume a choice of microscopic coupling. The return probabilities alone still permit other ratios.

Write $V=e^{i\theta}S$ with $S\in SU(2)$ and $-iV^\dagger\dot V=tI+\mathbf x\cdot\boldsymbol\sigma$. Use the two R91 implementations $W(V)$ on a complex quantum register. For $d=4$ take the realification of $V$ acting by real rotations. For $d=3$ take $V\oplus1$, with the third port serving as a phase reference. Real controls on a quantum register do not require a theory with real amplitudes only.

## 1. A mechanical response from virtual excitations

Use a second register of dimension $d$ and a positive excitation energy $\Delta$. Define

$$
|\Omega\rangle=d^{-1/2}\sum_j |j,j\rangle,\qquad
|g(V)\rangle=(W(V)\otimes I)|\Omega\rangle,\qquad
H(V)=\Delta(1-|g(V)\rangle\langle g(V)|).
$$

The unique ground ray follows the calibration. With $G=-iW^\dagger\dot W$ and $`\bar G=\mathrm{tr}\,G/d`$, its squared transverse speed is

$$
Q=\langle\dot g|\dot g\rangle-|\langle g|\dot g\rangle|^2
=\mathrm{tr}(G-\bar G I)^2/d
=A t^2+B|\mathbf x|^2 .
$$

This is the infinitesimal return loss. The realified generator has rates $\pm(t\pm|\mathbf x|)$, the complex generator has $t\pm|\mathbf x|,0$. Thus $(A,B)=(1,1)$ or $(2/9,2/3)$.

For a constant body rate the moving frame Hamiltonian is exactly $H(I)+\hbar G\otimes I$. Perturbation theory around its simple ground level gives

```math
E_{\rm moving}=\hbar\bar G-\frac{\hbar^2}{\Delta}Q
+O(\hbar^3\|G\|^3/\Delta^2).
```

Indeed the first-order transverse change in the vector is $-\hbar[(G-\bar G I)\otimes I]|\Omega\rangle/\Delta$. In the lab this dressed state stores **positive** energy $\hbar^2 Q/\Delta$ to quadratic order. Its slow action contains $-E_{\rm moving}$, including a term linear in speed. This assumes adiabatic preparation or smooth switching. A sudden start in the undressed ground state gives transients. For the general zero-temperature inertial response see [D'Alessio and Polkovnikov, Eq. 27](https://arxiv.org/pdf/1309.6354#page=15). Differentiating the eigenvector equation turns the two force matrix elements there into two powers of the gap.

With $N$ independent identical mediators tied to each moving calibration, the induced kinetic term alone gives

$$
I_{\rm ind}=\frac{2N\hbar^2 B}{\Delta},\qquad
L_{\rm kin}=\frac{I_{\rm ind}}{2}(t^2/\lambda+|\mathbf x|^2),\qquad
\lambda=B/A=1\ \text{or}\ 3.
$$

**Global phase matters.** The [Berry connection](https://doi.org/10.1098/rspa.1984.0023) $i\langle g|dg\rangle$ is flat. In the real case it vanishes locally, but identifying $V$ with $-V$ reverses the ground vector and gives a minus sign around that loop. In the complex case the connection is $`-2\,d\theta/3`$. The loop $V=\mathrm{diag}(e^{is},1)$ for $0\le s\le2\pi$ yields phase $e^{-2\pi i/3}$. Even copies in the real case and multiples of three in the complex case remove these twists. Multiples of six work for either choice.

**A single mediator fails the hierarchy test.** If one quantizes the induced kinetic action as the two free R93 rotors, its nominal gaps obey

```math
(a,b)/\Delta=\left(\frac{6}{NA},\frac{4}{NB}\right)
=\begin{cases}(6,4)/N&d=4,\\ (27,6)/N&d=3.\end{cases}
```

At $N=1$ both gaps exceed the mediator gap, even ignoring the phase twist. At $N=6000$ the larger is at most $0.0045\Delta$. For fixed low angular momenta, speeds scale as $\Delta/(N\hbar)$ and the sum of the individual dressing probabilities scales as $1/N$. This hierarchy permits a slow-response interpretation. It does not construct a free quantum coordinate out of externally driven parameters, eliminate bare inertia or control all quantum corrections to an autonomous rotor.

**A falsifier.** Give the unique normalized central tangent direction orthogonal to $g$ gap $\Delta_t$, and its orthogonal excited complement gap $\Delta_x$. Transport the projectors with $W$. The entire ground-ray return experiment stays unchanged. The induced ratio becomes $\lambda\Delta_t/\Delta_x$. Doubling the central gap gives 2 or 6. An independently moving support can also add arbitrary bare inertias. Measuring the two stored-work coefficients and the excitation spectrum separately tests the common-gap assumption.

## 2. An exact finite exchange model

Here is an alternative that removes slow-coordinate quantization from the gap calculation. It is a separate Hamiltonian. Each rotor has $N=12$ sites, each with the same register and a spectator copy. The only interaction is equal-strength exchange between every pair of first registers, projected onto the calibration generators. Define the complex-linear maps

```math
Y=(X+FXF^\dagger)/2,\qquad
P(X)=\begin{cases}
(Y-Y^\top)/2 & d=4,\ F=\mathrm{realification}(iI_2),\\
Y-\mathrm{tr}(Y)I/3 & d=3,\ F=\mathrm{diag}(-1,-1,1).
\end{cases}
```

These operations enforce the R91 commuting control condition and remove the unwanted symmetric or scalar part. With $J>0$ and ordinary two-register swap $\mathsf S$, use

```math
H_{\rm one}=J\sum_{i<j} [d(P\otimes{\rm id})\mathsf S]_{ij}.
```

The notation applies a linear projection to the **operator** on the first leg. No physical state is passed through $P$. Expanding swap in matrix units shows that its projected form equals $\sum_{\alpha=0}^3 T_\alpha\otimes T_\alpha$, with $T_\alpha$ any retained Hermitian basis orthonormal under $\mathrm{tr}(XY)/d$. Thus the interaction is Hermitian and symmetric between sites. No separate strength was chosen for the central motion. Uniform projected exchange is the additional mechanical law.

Label irreducible blocks by centered phase charge $k$ and twice-spin $\ell$. In the real case each site is a sum of two spin doublets with charges $+1,-1$. In the complex case each site is an active doublet or a singlet, so $n$ active sites give $k=n-2N/3$. Adding a doublet increases or decreases $\ell$ by one, omitting negative values. These rules also follow by multiplying the characters $\sin((\ell+1)\beta)/\sin\beta$ by $2\cos\beta$.

The collective square of the four normalized generators is $k^2/A+\ell(\ell+2)/B$. The one-site square summed over generators is $4I$ in the real case and $\mathrm{diag}(5,5,2)$ in the complex case. Therefore

```math
2H_{\rm one}/J=\frac{k^2}{A}+\frac{\ell(\ell+2)}{B}-4N-
\begin{cases}0 & d=4,\\3k & d=3.\end{cases}
```

Take two independent rotors and select opposite charges and equal spin. The linear terms cancel. After adding a common constant $4NJ$, the pair energies are exactly

```math
E_{k,\ell}=\frac{J}{B}\,[\lambda k^2+\ell(\ell+2)] .
```

The required relative states really occur. The span of $|g(V)\rangle^{\otimes N}$ is the vectorized span of $W(V)^{\otimes N}$. For the complex branch remove the common phase by multiplying by $(\det V)^{-N/3}$. Each irreducible block contributes its matrix coefficients once, with identity on the multiplicity space. Orthogonality follows by averaging an intertwiner over the group. Normalizing each block identifies this span with the corresponding finite set of group harmonics. Common left and right invariance of two rotors gives the relative characters $e^{ik\theta}\chi_\ell(S)$ when both charge signs occur. Taking the exchange-odd combination gives the sine modes of R93. The center twists are trivial for twelve copies. In the complex branch $k=\pm2,\pm4$ uses $n=6,10,4,12$, all even and sufficient for the required spins.

| Branch | Sector ground $(2,0)$ | Preparation $(4,0)$ | Preparation $(2,2)$ | Gap ratio |
|---|---:|---:|---:|---:|
| Real | $4J$ | $16J$ | $12J$ | $3/2$ |
| Complex | $18J$ | $72J$ | $30J$ | $9/2$ |

The ground designation assumes the same even-charge, even-spin, exchange-odd relative sector as R93. At the level of possible probes, compress the R93 multiplication operators to the retained normalized harmonics. Their action on the ground reaches exactly these two preparations because neither target is truncated. Their laboratory implementation and electromagnetic coupling remain open. The finite model has extra states and only a finite part of the rotor spectrum. Changing the central exchange strength changes the ratios. These are two mechanisms for implementing a calibrated metric, without a uniqueness claim for matter in nature.

The [offline replay](check.py) uses Python and NumPy. It checks tangent response, phase around the generating loops, dressed energies, the gap-splitting counterexample, both microscopic swaps, all two-site eigenvalues, the twelve-site representation counts and both relative spectra.

[Symmetry](../Symmetry/README.md) gives conditions for the common strength and an explicit rotational counterexample. [Probes](../Probes/README.md) constructs two comparison operators in the full register space.
