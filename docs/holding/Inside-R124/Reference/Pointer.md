[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R124/Reference/Pointer.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Making the internal comparison leave a readable mark

[Decision theorem](README.md) · [Resource cost](Cost.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.txt) · [Formal estimates](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R124/Reference/Reference-log.txt)

The optimal effect commutes with all later storage dynamics. This says what a reader could ask. Here we specify a density-dependent interaction that writes its answer into a separate, initially blank pointer. The pointer gravitates during the interaction. In the smallest design its own readable contrast can be almost one even though every final kinetic-clock coherence is identical for the two signs.

## 1. A symmetric comparator

Keep the storage model and add a pointer qubit, initially in its positive $Z_p$ state. Let $E$ be the charge-preserving yes projection from the decision theorem, with an arbitrary projective assignment on blind sectors. Define
$$
 B=2E-I,\qquad W=B\otimes X_p,\qquad W^2=I,\qquad [Q,W]=0.
$$
On $4\le a\le5$ add the following term to the dimensionless material law

```math
 M=I+bQ+\eta f(a)\sqrt{2I+bQ}\,W,\qquad
 \eta=\frac{\pi}{4P_0},\qquad f(a)=140(a-4)^3(5-a)^3 .
```

Outside this interval the added term vanishes. The profile and its first two derivatives join continuously, and $`\int_4^5 f(a)\,da=1`$. This is a specified local material interaction as a function of the conserved number density $a^{-3}$. The factor $\sqrt{2I+bQ}$ is a fixed finite matrix chosen for the center of the kinetic band. It does not query the hidden kinetic momentum. In the two-level example the only occupied charge has $Q=0$, so the factor is a constant on that sector.

This construction uses a scheduled **internal** density crossing. An observer who arrives after $a=5$ can read the pointer without knowing the scale of arrival. The original decision theorem does not assume an intervening pointer and applies even before this comparison. The pointer is a variant of that experiment. Its placement is supplied in the equation of state.

At charge $k$ put $R=2+bk$, $d=r-2$, $x(a)=\eta f(a)\sqrt R$. The two eigenloads of $W$ acquire different gravitational phases. Removing their common scalar leaves $e^{-i\alpha W}$ with

```math
 \alpha=P_0\int_4^5\!\left(\sqrt{R+d+x(a)}-\sqrt{R+d-x(a)}\right)da.
```

The mean value theorem puts the integrand after multiplication by $P_0$ in the form

```math
 \frac{\pi}{4}f(a)\,\frac{\sqrt R}{\sqrt{R+d+\xi(a)}},
 \qquad |\xi(a)|\le x(a).
```

For $u,v\ge1$, rationalization gives $2|\sqrt u/\sqrt v-1|\le|u-v|$. Here $R,R+d+\xi\ge1$, $|d|\le2^{-20}$ and $x<10^{-11}$. Thus uniformly over all charges and kinetic lines,
$$
 |\alpha-\pi/4|\le\frac{\pi}{8}(2^{-20}+10^{-11})<4\times10^{-7}.
$$
For eigenvalue $\beta=\pm1$ of $B$, the pointer expectation of $-Y_p$ is $\beta\sin(2\alpha)$. Misreading the projection has probability $\sin^2(\alpha-\pi/4)<1.6\times10^{-13}$. The spectral projections of $B$ are conserved, so this bound holds conditional on them even with coherent inputs. No statistical independence is needed. For the fully matched preparation the sign error of the physical pointer is bounded by
$$
 \frac{1-Y}{2}+1.6\times10^{-13}<5.2\times10^{-13}.
$$
The pointer is degenerate after the pulse. The answer survives all further waits in this model. Reading it requires a calibrated local axis. We assume ability to implement the displayed joint interaction. Its appearance is not derived from the gravitational constraint.

## 2. An invisible sign in the kinetic clock, even after readout

Use the two-level blank $(|\uparrow,0\rangle+|\downarrow,1\rangle)/\sqrt2$. In this ordered pair the operator $B$ is $-Y_{\rm pair}$. At momentum $P$ the state after writing, up to a common phase, is

```math
 |\chi_j(P)\rangle=2^{-1/2}
 \begin{pmatrix} e^{ijD(P)/2}\\ e^{-ijD(P)/2} \end{pmatrix}.
```

The common phase is independent of $j$ by reflection. Through storage and reading the entire occupied sector has charge zero. Denote the partial rotation by $\alpha(P)$ at whatever stage of the read has been reached. Suppressing phases common to both signs, the conditional internal vector is
$$
 |\xi_j(P)\rangle=e^{-i\alpha(P)W}|\chi_j(P)\rangle|0_p\rangle .
$$
Trace out the pair and the pointer. Since $\langle0_p|X_p|0_p\rangle=0$, every kinetic coherence is multiplied by the same factor for both source signs,

```math
 \langle\xi_j(P')|\xi_j(P)\rangle
 =\cos(\alpha(P)-\alpha(P'))\,
  \cos((D(P)-D(P'))/2).
```

This holds at every partial read, before the read with $\alpha=0$, and after it. It is an identity for the complete kinetic density matrix. It includes arbitrary initial kinetic coherences, even with an untouched spectator entangled with that clock. It makes no statement about a reader with access to the original source, to the internal pair or to an earlier observation during writing. A physical interaction that leaves a trace during writing would require a new calculation.

At every kinetic line the two eigenvalues of $W$ have equal probabilities from the blank pointer and retain them. The pulse can change the kinetic coherences and adds stress fluctuations. Its mean extra eigenload is zero and its standard deviation at fixed charge is exactly $x(a)$ for either sign. The pointer signal therefore does not require a sign-dependent mean gravitational load or a difference in the kinetic state. It is the correlation between the internal factors that the comparator uses.

## 3. Pressure, load and calibration checks

For each material eigenvalue $M$ use
$$
 \rho_{\rm mat}=P_0a^{-4}M,\qquad p=P_0 a^{-4}(M-aM')/3,\qquad
 J=4M-aM',\qquad L=J-aJ'=4M-4aM'+a^2M'' .
$$
Then $dp/d\rho_{\rm mat}=L/(3J)$. Testing positive $M$, $`0<M-aM'<3M`$, $J>0$ and $`0<L<3J`$ verifies positive density, the indicated pressure bounds and a positive subluminal barotropic derivative along the eigenbranches.

During writing the eigenvalue is $M=1+kq$ with $|k|\le4+s$. All six inequalities are affine in $k$. The calculation checks both endpoints by expanding the six polynomials in Bernstein form and subdividing each into 16 equal intervals. Each coefficient is strictly positive, which suffices since the basis is nonnegative and sums to one.

During the ramp the bounds on $|M-1|, |aM'|, |a^2M''|$ are $(1,4,24)/256$. In fact $h'=15t^2(1-t)^2$ and $h''=15t(1-t)(1-2t)$ with $t=(a-2)/2$. During comparison $0\le f\le140/64$, $|f'|\le420$, $|f''|\le2520$ by differentiation. Hence the corresponding bounds are

```math
 (1/256+2\eta\,140/64,\quad 10\eta\,420,\quad 50\eta\,2520).
```

For either triple $(e,u,v)$ direct substitution gives $1-e-u>0$, $3(1-e)>1+e+u$, $4-4e-4u-v>0$ and $3(4-4e-u)>4+4e+v$. These checks cover both signs of the interaction and its switch. They do not prove stability of inhomogeneous perturbations or identify a laboratory material.

For completeness, the writing calibration in [the replay](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.py) follows by setting $z=2a-3$ in the moments of $q$. Odd moments vanish. The even moments are
$$
 I_{2n}=64^{-2n}\sum_{l=0}^{6n}\frac{(-1)^l {6n\choose l}}{2n+2l+1}.
$$
The square-root expansion gives
$$
 D=2P_0\sqrt r\sum_{n\ge1}{1/2\choose 2n}
  \frac{((4-s)^{2n}-(4+s)^{2n}) I_{2n}}{r^{2n}}.
$$
Each term is positive and decreases with $r$. Since $(4+s)/(64r)<1/25$ throughout the band, truncating after degree 20 costs at most $8P_0(1/25)^{21}(25/24)$. The script uses integer square-root brackets and alternating arctangent sums for Machin's identity for $\pi$ at the two edges. These certify the absolute phase error used in the main text.

## 4. Reproduction and limits

Run `python -B check.py` with NumPy and assertions enabled. [Saved output](../../../../papers/records-2026-12-25/Inside-R124/Reference/check.txt) includes the rational bounds, numerical pulse quadratures, opposite pointer records and equal kinetic Gram matrices, random density matrices, the two-level resource mixtures and the singular-pair construction. Rotation fractions in the Gram test are synthetic partial angles. The analytic identity holds for any partial angles. The five-delay checks include generic common charge phases to test the exact cancellation. They are separate from the pulse quadratures.

Compile `lean -j4 -DwarningAsError=true Reference.lean` in the project Mathlib environment. The 17 selected results cover the matched root, mistuning and budget bounds, the finite path inequality with its recurrence certificate, visibility defect, parts of the concurrence and mixture bounds and the comparator ratio. The spectral averaging, quantum readout, stress interpretation and singular-value optimization are written arguments. The result concerns one prepared homogeneous model with an engineered comparator. No experimental data, microscopic preparation cost, reset cost or inference of unique fundamental dynamics is claimed.
