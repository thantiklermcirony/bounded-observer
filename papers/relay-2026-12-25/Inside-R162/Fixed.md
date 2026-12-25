# The preparation needs only the original reference switches

**R162 · A finite choice of settings**

[Main proof](README.md) · [Checks](Checks.md) · [Operator examples](paired.txt) · [Lean induction](Moves.lean)

The main proof used an arbitrary label for each common preparation hold. The readout itself used only rest and the original axes. Can we restrict the preparation to these same controls?

**Yes, with a longer, preset order.** In dimension $d$ repeat the cycle $0,e_1,\ldots,e_d$ exactly $d+5$ times. Choose the durations jointly from a continuous density on an open box once, then reproduce them. Use the same readout as before. No choice of setting depends on the result or on the unknown shift. In three dimensions this gives 32 preparation intervals at only four settings, compared with eight intervals at variable settings. This is a sufficient construction. Neither duration precision nor the number of repetitions needed to estimate derivatives is bounded here.

## 1. First test the reference controls

Use $B=F_0$ and $A_i=F_i-F_0$ for the actual generators at the $d+1$ reference labels. In all other directions for now we mean the mathematical pencil made from those controls. This checks what those controls generate. It does not assume that physical controls at other labels follow this interpolation.

Write $m=d+5$. Let $X_s$ now be the span of arbitrary words of up to $s$ reference holds. Let $S_0$ be the span of the common scheduled preparations. Then $X_m\subseteq S_0$. In each cycle let all but one of the durations go to zero. This argument is analytic and does not require generating exact zero durations. A power of a reference generator takes $X_s$ into $X_{s+1}$, as does a linear combination of reference generators and the identity.

Apply Sections 2 and 3 of the main proof to the scheduled preparation. The genericity and connectedness steps use the duration parameters of this one fixed order. The spatial relations hold on $S_0+\sum A_i S_0$ and the scalar tests transfer to $S_0$. Their restrictions therefore hold on $X_m$, with exactly the same conclusions in the interior. In particular in orthonormalized labels, for $D=B-C(z)$ and $J=C_1 D C_1$ we have

$$
D C_i=C_i J,\quad J C_i=C_i D,\quad [D,J]=0
\qquad\text{on }X_{m-2}.
$$

The problem is that $D$ need not be an available reference hold. We cannot count an arbitrary power of it as one block.

## 2. Reflect in a direction perpendicular to the shift

Choose a unit vector $w$ perpendicular to $z$ in the inferred metric, possible since $d\ge2$. For zero shift take any unit vector. Put $W=C(w)$ and $J'=J-C(z)$. Neither is a physical control requirement. Both are used in the proof. On $X_{m-2}$,

$$
B C_i=C_i J'+2z_i I,\qquad
J'C_i=C_i B-2z_i I,\qquad [B,J']=0 .
$$

Indeed expand $B=D+C(z)$ and use $`\{C(z),C_i\}=2z_i I`$. For the last equation use $[B,J']=[D,J]+[C(z),D+J]$. The second term vanishes by adding the two exchange relations. In particular $J'W=WB$. This last identity has no extra term because $w$ is perpendicular to $z$. A perpendicular direction is used in the algebra *after* the geometry has been recovered.

Take the span of

$$
C_I B^a W B^b W\psi,\qquad a,b\ge0 .
$$

Here $C_I$ has distinct axes in a fixed order. This time **both powers are of the supplied rest generator**. Each $W$ is a linear combination of reference generators and the identity, so the last four blocks lie in $X_4$. The seed occurs because $W^2\psi=\psi$. Sorting the spatial letters works as before. Moving $B$ past a spatial letter switches between $B$ and $J'$, with an additional scalar term times the word omitting that letter. Every omitted-letter term already belongs to the span. The surviving $B$ raises $a$, or $J'$ commutes through the rest powers and passes $W$ to raise $b$. No crossing occurs on a suffix longer than $d+3=m-2$ blocks. Hence the span is invariant and $X_{d+4}=\mathcal U$.

Recover $M,N$ as in the main proof. The converse is unchanged since the scheduled preparation spans the seed and every $C_i\psi$ among its combinations. The proof of [Moves.ordered](Moves.lean) permits opposite scalar terms at each crossing, covering both constructions after supplying the local identities.

## 3. Test an additional physical setting

Once this has passed, consider a fixed additional control $F(p)$. To test it, insert its differential pulse relative to rest. Form

$$
L_{F(p)-B-\sum_i p_i A_i}\rho
$$

by linear combination, and require zero squared norm on the same generic preparation. Since the tested operator was fixed independently of the draw, this identity transfers to all scheduled preparations. The eigenvalue is constant there by connectedness, and the span has just been proved to equal $\mathcal U$. The discrepancy therefore acts as a scalar on $\mathcal U$, including absence of coupling out of that space. This works simultaneously for a fixed countable list of labels, with extension by continuity on its closure. An arbitrary new label chosen after seeing the preparation does not have this automatic guarantee.

This version removes the assumption of access to an open region of settings from the reference experiment. The actual interpolation away from the references still requires evidence. Equally timed comparison still cannot resolve the autonomous common motion.
