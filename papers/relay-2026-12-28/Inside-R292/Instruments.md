# When a gentler question leaves more uncertainty

Daniel John Murray · Bounded Observer · R292 · 27 December 2026 UTC

[Sharp questions](Reading.md) · [Limited controls](Span.md) · [Implementation](gentle.py) · [Checks](gentle.txt)

This result keeps the same target $p$, a terminal yes probability when all compulsory readings are omitted. It allows any prescribed finite menu of instruments on the visible register. The device can have arbitrary inaccessible memory. Nothing except the register returns to the device. The observer may use fresh private unitary changes of basis before each instrument, undo the change afterwards and discard the private orientation record. The converse allows keeping it. Distinct contacts can be chosen independently, with classical adaptation. Independent repetitions start the process afresh.

## The two numbers for each answer

Use a normalized maximally entangled state with projector $\Phi$ on two copies of an $m$-level register, $m\ge2$. For each completely positive branch map $\mathcal M$ in a trace-preserving instrument form

```math
 J=(\mathcal M\otimes{\rm id})(\Phi),\quad
 w=\mathrm{Tr}\,J,\quad t=\mathrm{Tr}(\Phi J)/w.
```

Omit zero-weight branches. $w$ is the answer probability on the uniform input. $t$ tests how much of the original entangled pair survives conditionally. Both lie in $[0,1]$. All channels have the same input and output register size. The parameter $t$ need not equal the probability of leaving an arbitrary input state unchanged.

## An exact reduction to a classical experiment [P]

Give the following classical experiment one unknown parameter $p_z\in[0,1]$ for each bit string of length $L$. Its target is $p_{0\ldots0}$. At each chosen instrument draw its flag with the listed probabilities $w$. With the resulting values $t_i$, the terminal yes probability conditional on the flags and choices is

```math
 \sum_{z\in\{0,1\}^L} p_z\prod_i t_i^{1-z_i}(1-t_i)^{z_i}.
```

This experiment has exactly the same worst-case decision risk as the original for any fixed number of repetitions and loss depending only on the target and the reported decision. In the classical problem the other $p_z$ are arbitrary nuisance parameters held fixed over trials.

**Achievability.** Independently randomize the basis and average it out. The standard unitary averaging identity on a register and its conjugate gives the branch Choi matrix

$$
 w\left[t\Phi+(1-t)\frac{I-\Phi}{m^2-1}\right].
$$

For a proof, the vectorized action is conjugation on matrices. It fixes scalars and acts irreducibly on the traceless part. Indeed diagonal phases extract a nonzero off-diagonal matrix unit from any invariant subspace with such an entry. A nonscalar diagonal can first be rotated to have one. Permutations give all off-diagonal units and two-dimensional rotations give the diagonal differences. The two invariant summands therefore have scalar blocks after averaging, fixed by the trace and the overlap above. See [Horodecki and colleagues](https://arxiv.org/abs/quant-ph/9807091) for this averaging method. An exact unitary second design also suffices, as in [Dankert and colleagues](https://arxiv.org/abs/quant-ph/0606161).

The two normalized terms are Choi matrices of the identity and the channel

```math
 \mathcal D_\perp(X)=(m\,\mathrm{Tr}(X)I-X)/(m^2-1).
```

Each is trace preserving, so the flag weight is independent of prior memory. Expand the actual process multilinearly, defining $p_z$ by substituting the identity or $\mathcal D_\perp$ according to each bit of $z$. The sign-free probability formula follows. This argument averages the secret orientations before any later policy acts on their values.

**Converse.** Use one fresh entangled pair per contact, keeping each reference and each return privately. Let $P_0=\Phi$, $P_1=I-\Phi$. Use the final effect

$$
 E=\sum_z p_z\bigotimes_i P_{z_i}.
$$

It is a valid effect for every choice of the parameters. Each branch has weight $w$ and overlap $t$ on its own pair, independent of conjugation. The terminal formula holds even conditional on all private orientations. Thus the classical experiment can simulate any allowed quantum strategy on this family by reproducing its private choices. The simulation also applies to adaptive independent repetitions. This proves both risk inequalities. No upper bound on hidden dimension was imposed. The converse uses a finite product of pairs whose size can be large.

## Exactly when the answer is lost

At a slot with two different attainable values $t,u$, the two conditional means are $a=tx+(1-t)y$ and $b=ux+(1-u)y$. Hence

$$
 x=\frac{(1-u)a-(1-t)b}{t-u}.
$$

A branch with $t=1$ also supplies the desired value directly. These identities can be applied at each such slot, using all required settings and nonzero flags. Near-equal fidelities and rare flags can be very expensive in finite samples.

Call the remaining slots unresolved. Each has a single attainable $t_i<1$. Set $\alpha$ to their product, with empty product one. Eliminate the other slots as above. The remaining observable is $v=\alpha p+(1-\alpha)q$ for an unknown $q\in[0,1]$. For $0<\alpha<1$ the sharp worst-case bounds given this scalar are

$$
 \max(0,(v-1+\alpha)/\alpha)\le p\le\min(1,v/\alpha).
$$

The largest gap in $p$ compatible with identical data over the entire allowed model class is

$$
 \Delta=\min(1,(1-\alpha)/\alpha).
$$

It is one when $\alpha=0$ and zero when $\alpha=1$. For sharpness choose $p_z=p$ whenever the unresolved bits are all zero and $p_z=q$ otherwise. This hides all distinctions beyond $v$ under every allowed policy. In particular if $\alpha\le1/2$, take $(p,q)=(1,0)$ and $(0,\alpha/(1-\alpha))$. Otherwise take $(p,q)=(0,1)$ and $((1-\alpha)/\alpha,0)$. The entire transcript laws agree. These are worst-case ambiguities. Particular devices can reveal more.

## The seven-reading example

A two-level Lüders reader uses effects $\mathrm{diag}(1/5,4/5)$ and its complement with their positive square roots as Kraus operators. For either outcome $w=1/2$ and

$$
 t=\frac{(\sqrt{1/5}+\sqrt{4/5})^2}{2}=\frac9{10}.
$$

One reading leaves a possible gap of $1/9$. Six give $\alpha=0.531441$ and a possible gap about 0.882. Seven give $\alpha=0.4782969$. A guaranteed yes and a guaranteed no without readings now admit exactly the same recorded data for every choice of orientations. This is a statement about a family of experiments with seven compulsory contacts. Giving access to shorter versions of the same process or optional checkpoints changes the problem.

Add a second instrument with entries $1/10,9/10$ at **each** slot. Its overlap is $4/5$. Every slot now admits inversion. For these two symmetric strengths the one-slot formula is $2a-b$. Repeating it costs a sum of absolute coefficients of $3^L$ by direct expansion. [The finite-menu proof](Span.md) shows this exact amplification in total variation, even with adaptive choices. In this example the two fixed bases can coincide.

The [calculation](gentle.txt) tests 24 qubit orientations, random instruments, a two-contact reconstruction and the exact scalar ambiguity. Basis control is a physical premise. [Limited menus](Span.md) give a separate test when that control is unavailable.
