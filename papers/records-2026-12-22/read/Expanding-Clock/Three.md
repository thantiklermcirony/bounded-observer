[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Three.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two clock levels or three? An exact test of quantum information transfer

[Guide](README.md) · [Dynamics](Signal.md) · [Clock design](Transfer.md) · [Numerical test](../../collection/Expanding-Clock/reference.py)

A clock can respond to a quantum field in two different senses. Its output may be reproducible by measuring a field quantity and preparing the clock according to that result. Or the clock may itself become entangled with a separate system that initially shared entanglement only with the field. We can distinguish these cases in the expanding model, including at finite $N$.

**Results.** Two levels never suffice for the second task in a single controlled evolution with the clock initially independent. Three suffice in the specified model, for every finite $N$ and sufficiently small positive expansion. A two-state spectator is enough. This statement concerns the quantum clock before reducing it to a classical yes or no. It does not imply that a classical bit contains entanglement or that spacetime has been experimentally shown to be quantized.

## 1. A criterion independent of gravity

Let the initially pure clock amplitudes be $c_i\ne0$ on their occupied levels. Let the controlled field unitaries be $U_i$. After tracing out the field the clock channel has entries

```math
 \mathcal C(\rho)_{ij}=c_i\bar c_j\mathrm{tr}(U_j^\dagger U_i\rho).
```

Pick one occupied level 0 and set $V_i=U_0^\dagger U_i$. The following three conditions are equivalent.

1. The unitaries $V_i$ commute pairwise.
2. The clock channel is obtained by measuring a common spectral variable on the field and preparing a clock state from its value.
3. The clock remains separable from every initially field-entangled spectator qubit.

For 1 to 2, take the joint spectral measure of the commuting unitaries. Given the measured phases, multiply the initial amplitudes by their respective phases. Integration reproduces the displayed formula. Condition 2 implies 3 by conditioning on that classical variable. For the converse we give a constructive partial-transpose argument. The necessary condition of positive partial transpose for separability follows by transposing the first factor in each product state of a convex decomposition. See [Peres](https://arxiv.org/abs/quant-ph/9604005).

Take a pure initial spectator and field state proportional to $\sum_\alpha |\alpha\rangle\psi_\alpha$. After transposing the spectator, the output matrix in indices $(\alpha,i),(\beta,j)$ is proportional to
$$
 c_i\bar c_j\langle\psi_\alpha|V_j^\dagger V_i|\psi_\beta\rangle .
$$
Thus a negative value of the quadratic form of the block operator $B_{ij}=V_j^\dagger V_i$ on vectors $g_i$ in the span of two field vectors suffices. The nonzero clock amplitudes can be absorbed in the test vector. Eliminate row zero by choosing $g_0=-\sum_{i\ne0}V_i^\dagger g_i$. The remaining block coefficients are
$$
 D_{ij}=V_j^\dagger V_i - V_i V_j^\dagger,\qquad D_{ii}=0.
$$
If commutation fails, some $D_{ij}\ne0$ since $V_j$ is unitary. By polarization there is a unit vector $g$ with $\langle g|D_{ij}|g\rangle\ne0$. Choose $g_i=g$, $g_j=e^{i\theta}g$ to make the real part negative, and all other nonzero-index entries zero. The form is strictly negative. Only $g$ and $g_0$ are needed, proving 3 implies 1. Finite-energy test vectors can approximate both in norm without losing strict negativity. One can even take a maximally entangled qubit on their two-dimensional span. The proof makes no claim of a uniform lower bound on the output entanglement.

With two levels there is only one nonidentity relative unitary. With three, two relative unitaries can fail to commute. This criterion is for a controlled interaction with no interleaved clock gates. More general interactions, or a different partition into system and clock, can have different minima.

## 2. A finite-N commutator produced by expansion

In [Signal §2](Signal.md) use three positive clock energies, with $\delta>0$,
$$
 E_0=\tfrac12+\tfrac1{2a},\qquad E_1=E_0+\delta,\qquad E_2=E_0+\delta/a .
$$
Thus labels 1 and 2 start with equal energies and different pressures. In the instantaneous radial basis the three propagators start at identity and obey

```math
 U_i'=(G(a)-iF_i(a))U_i,\qquad
 (F_i)_{nn}=4N\sqrt{3+2n/N+aE_i(a)} .
```

Here $G$ is the real antisymmetric mixing of adjacent radial levels with $G_{n+1,n}(1)=\sqrt{(n+1)(3N+n)}$. This $G$ is unrelated to the two-by-two response matrix of Transfer. Write $t=a-1$, $V=U_0^\dagger U_2$, $W=U_2^\dagger U_1$. It suffices to test $[V,W]$, since $V_1=VW$ and $V_2=V$.

Put $x_n=4+2n/N$. Define two diagonal matrices

```math
 D_n=(F_2-F_0)_{nn}(1)=4N(\sqrt{x_n+\delta}-\sqrt{x_n}),\qquad
 B_n=(F_1'-F_2')_{nn}(1)=2N\delta/\sqrt{x_n+\delta}.
```

The zeroth-order difference $F_1-F_2$ vanishes. For a diagonal function $L(a)$,
$$
 (U_i^\dagger L U_i)'=U_i^\dagger(L'+[L,G])U_i .
$$
Using the equations for the relative propagators, the relevant terms are therefore
$$
 V=I-itD+t^2(\text{diagonal}-i[D,G(1)]/2)+O(t^3),
$$
$$
 W=I-it^2B/2+t^3(\text{diagonal}-i[B,G(1)]/3)+O(t^4).
$$
In the second line the term $tB$ in the relative generator is conjugated by $U_2$, giving $t^2[B,G(1)]$ before integration. All expansions here are on fixed finite-support inputs. Uniform weighted moments from Signal allow the finitely many differentiations through the equation. Products in the commutator use the same estimates for the inverse and forward evolutions, so no operator-norm Taylor expansion of an unbounded generator is assumed.

The diagonal leading terms commute. For adjacent indices $m=n+1$,

```math
 \boxed{[V,W]_{mn}=-\frac{t^4}{12}(D_m-D_n)(B_m-B_n)G_{mn}(1)+O(t^5).}
```

The two contributions have coefficients $-1/3$ and $+1/4$. Both sequences decrease strictly, hence this coefficient is nonzero for every fixed $N\ge1$. This proves the finite claim. The square root couples clock energy to field occupation, the changing oscillator basis mixes those occupations, and the two energy profiles weight that mixing differently. Replacing the square root by an affine function of total energy would give only scalar relative phases. This test by itself cannot select the square root among nonlinear functions.

## 3. A simple witness in the limiting experiment

Use the normalized coordinates of [Transfer §1](Transfer.md). Entangle a qubit with the two field preparations, in an equal superposition with orthogonal spectator labels $+,-$. Take a clock uniform on three designed displacements
$$
 (0,0),\quad (x,0),\quad (0,2m),\qquad x=2m,\quad m=\sqrt{3/8}.
$$
Here $m$ is the input momentum shift. The labels can be obtained by inverting the response matrix and removing known phase shifts. The initial relative phase is set as in Signal §4. For the partially transposed spectator and clock state, the principal block in positions $(+,2),(-,0),(-,1)$ is

```math
 \frac16\begin{pmatrix}
 1&1&r e^{imx}\\
 1&1&r e^{-imx}\\
 r e^{-imx}&r e^{imx}&1
 \end{pmatrix},\qquad r=e^{-x^2/4}.
```

Indeed the two field states at $(+,0)$ and $(-,2)$ coincide, while the translation by $x$ has opposite phases on the two packets. This also follows by the Weyl multiplication formula. The test vector $(1,-1,i)/\sqrt3$ yields
$$
 \frac{1-4e^{-3/8}\sin(3/4)}{18}\simeq-0.04855 .
$$
The sign follows already from $e^{-3/8}\ge5/8$ and $\sin(3/4)\ge3/4-(3/4)^3/6$. The corresponding observable before transposition is the partially transposed projector on this vector. Call the observable $O$. Its Hilbert–Schmidt norm is one since partial transpose preserves that norm. Thus $F=(I-O)/2$ is a binary effect. The six levels of clock and passive spectator together obey the same spectrum as in [Readout §5](Readout.md) with repetitions. The positive pulse there can measure $F$ directly after the interaction, compensating the known clock phases and acting jointly on the two systems only during readout. The concentration estimate holds on this superposition by linearity and the triangle inequality. Its probability error goes to zero. This requires a trusted joint measurement. It is not a spacelike-separated test.

A separable state before readout gives probability at most $1/2$. The limiting prediction is about $0.524276$. Repeated bit counts permit a concrete test under the following error budget. Suppose the total systematic probability deviation, including finite-size effects for the model and measurement errors under either hypothesis, is independently bounded by $0.004$. Then the two cases predict at most $0.504$ and at least $0.520$. Declare a positive result at a frequency above $0.512$. On 42,000 independent trials the one-sided Hoeffding bound on either error is at most $\exp(-2\cdot42000\cdot0.008^2)<0.005$. This is a sufficient conditional design. We have no validated finite $N$ or calibration guaranteeing the $0.004$ tolerance and no physical data. A detection tests separability given this measurement and its calibration.

## 4. Numerical check at finite expansion

[reference.py](../../collection/Expanding-Clock/reference.py) evolves the two field inputs coherently with the three equal-amplitude branches of §2 from 1 to 3. The reference has degenerate free energy and no other interactions. At $\delta=0.4$ the smallest partially transposed eigenvalues are approximately $-0.000212$, $-0.000822$ and $-0.002502$ for 1, 4 and 16 groups. [Nine runs](../../collection/Expanding-Clock/reference.txt) are negative, with density matrix changes below $10^{-8}$ under increased radial cutoff and tighter tolerance. The eigenvalues are numerical evidence at $A=3$. The analytic small-expansion proof guarantees some witnessing input on a possibly much shorter interval. The large-system design of §3 uses different coefficients.

An initial classical mixture of signs would destroy the required reference coherence. A classical readout of the field followed by a clock preparation cannot pass the witness under the independence assumptions. Observing it in a simulator would test the controlled quantum coupling. Direct interactions, shared initial entanglement with the clock or other quantum mediators would need to be excluded before assigning a physical mechanism. No inference about the quantization of gravity in nature follows from these calculations alone.
