# Three labels for one prepared input

[Four for the full block](Four.md) · [Finite readout](Room.md) · [Implementation](tables.py)

The two complex outputs of a single coherent column specify four real coordinates. If they never vanish together, normalizing gives a map to the three-sphere. The winding here characterizes this one column. The response on an orthogonal input need not implement the corresponding unitary.

## A finite circuit

Use three labels and put $\omega=e^{2\pi i/3}$ and $z_j=e^{ik_j}$. Prepare equal amplitudes, apply phases $1,z_1,z_2$ and mix by a three-way Fourier transform to get
$$
 (f,g,h)=\tfrac13(1+z_1+z_2,\ 1+\bar\omega z_1+\omega z_2,\ 1+\omega z_1+\bar\omega z_2).
$$
Phase the middle rail by $z_3$ and mix the last pair on a balanced splitter. The selected spinor and the last amplitude are
$$
 F=(f,(z_3g+h)/\sqrt2),\qquad H=(z_3g-h)/\sqrt2 .
$$

There are precisely two zeros of $f$ on the first two controls since three unit vectors closing a triangle are equilateral. At $(z_1,z_2)=(\omega,\bar\omega)$, $(g,h)=(1,0)$ and the Jacobian sign for the first complex output is positive. At its reversal $(g,h)=(0,1)$ and that sign is negative. Thus $F/|F|$ reaches $(0,i)$ exactly once, with positive orientation from the last angle. Use coordinates $`(\mathrm{Re}\, F_1,\mathrm{Im}\, F_1,\mathrm{Re}\, F_2,\mathrm{Im}\, F_2)`$ and outward normal first. This agrees with the R468 first-column conventions. The degree is one. With only two labels the entire column is a unit vector of finite Fourier support, hence has [degree zero](../Draft-R468/Pair.md). Three labels are necessary and sufficient.

## Worst probability and an optimum for this wiring

Write $t=|f|^2$. Equal moduli before the Fourier mixer give $f\bar g+g\bar h+h\bar f=0$ by summing the three roots of unity. Thus $|gh|\le\sqrt t(|g|+|h|)$, or after squaring $(|gh|-t)^2\le t$. Hence

```math
 |F|^2\ge\max\{t,\ (1-t)/2-\sqrt t\}\ge1/9 .
```

Use the first term for $t\ge1/9$ and the second below it. All three phases $-1$ attain equality.

This is the best possible worst probability for a nonzero winding column with arbitrary constant mixers around one simultaneous layer $\mathrm{diag}(1,z_1,z_2)$ followed by one single-rail phase $z_3$. To see this, rotate the two selected outputs so the first component is independent of $z_3$, since the $z_3$ term has a fixed output direction. Then $f=a+bz_1+cz_2$, $|a|+|b|+|c|\le1$ by Cauchy–Schwarz on the input and mixer row. The second is $A+z_3B$ with $A,B$ depending on the first two phases.

For generic $a,b,c$, a nonzero degree requires two opposite-orientation zeros of $f$. The signed count at a regular point on the circle $(0,e^{i\alpha})$ is the sum of the signs of these zeros times the winding of $A+z_3B$ at each zero. Such circles wind once if $|A|<|B|$, zero if $|A|>|B|$. Equality at either zero would destroy invertibility of the column. Thus the two inequalities must differ. To include degenerate coefficients one may perturb just $a,b,c$ arbitrarily little in the proof, keeping $A,B$ fixed and the column nonvanishing. The coefficient sum is then at most $1+o(1)$, and the conclusion passes to the limit.

Join the two planar zeros by keeping the resultant of the two shorter summands opposite the longest and closing their angle to zero, then opening with reversed orientation. This is a continuous path of the two free phases, since an overall rotation can hold the constant term fixed. Along it the resultant length ranges from the longest length to the sum of the shorter two. Hence $|f|$ is at most the sum of the two shorter lengths minus the longest, no greater than one third of the coefficient sum. Somewhere on that path $|A|=|B|$. Choose $z_3$ to cancel them. The minimum squared length is therefore at most $1/9$. More general translation layers are outside this optimization.

## An alternative test without a common optical phase

Record the unnormalized Bloch vector $b=F^\dagger(X,Y,Z)F$, assigning zero on the third label and signed outcomes on the selected pair in each Pauli measurement. It has norm $|F|^2$ and support in

```math
 \{0,\pm e_1,\pm e_2,\pm(e_1-e_2)\}+\{-e_3,0,e_3\}.
```

Use settings $k=2\pi(j/7,3j/7,l/3)$ with $0\le j<7,\ 0\le l<3$. The frequencies have distinct restrictions since $0,\pm1,\pm3,\pm(1-3)$ exhaust the seven residues. The 21-character transform is unitary in probability normalization. If a coherent candidate with this support has grid vector errors including uncertainty below $1/42$ relative to the example, Parseval and Cauchy–Schwarz bound the global error by $\sqrt{21}/42<1/9$. The straight interpolation of the Bloch vectors avoids zero. Normalization gives a homotopy of directions, so the column degrees agree. Explicitly, the two normalized spinors have nonzero inner product everywhere since their Bloch directions are never antipodal. Adjust the second by its pointwise relative phase and use the straight path. Changing just a phase does not change the degree, since in the canonical $SU(2)$ completion of a unit column it is right multiplication by a diagonal phase with zero three-winding. Incoherent mixtures of columns are outside this test.

[Frequency replay](tags.txt) · [All-output return experiment](Room.md)
