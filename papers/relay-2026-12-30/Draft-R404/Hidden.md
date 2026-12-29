# Two rates can certify entanglement with an unseen memory

**Daniel John Murray · Bounded Observer programme · R404 · 30 December 2026 · Research result for review**

[Physical example](Charge.md) · [Experimental controls](Audit.md) · [Exact record test](Ledger.md) · [Code](hidden.py) · [Transcript](hidden.txt) · [Lean support](Hidden.lean)

## What to count

Let $A$ be a system of any finite dimension $d\ge2$. An observer retains an isolated reference $R$ of the same dimension. A hidden memory $H$ of unknown size may affect future responses. All probabilities below count **every launch**. For this test a correct answer requires reaching the requested boundary, surviving the step if requested, and passing the specified pair comparison. Loss never counts as correct.

Use independent launches with the same dynamics to perform three measurements.

1. After one turn, test the original pair against its expected maximally entangled state. Call the correct probability $a$ and record survival $s$.
2. After one turn, replace $A$ with half of a fresh maximally entangled pair, isolate the displaced systems and run one more turn. Test the fresh pair against the expected one-turn evolution. Call the correct probability $c$.
3. On an uninterrupted two-turn launch, compare the original pair with its expected two-turn state. Call the correct probability $f$.

Pool the first two comparisons with a fair random choice. Let $p=1-(a+c)/2$ be the probability of anything other than a correct local answer. Only this rate and $f$ are needed for the simplest test. Retaining $s$ can improve it.

**If the observed pair and all continuing hidden memory have a positive partial transpose after the first turn,**

```math
 \boxed{\,2p+\sqrt f\ \ge\ 1\,}. \tag{1}
```

This includes every separable state of the pair versus memory, in particular arbitrary mixtures with a classical history. The history can have as many labels as desired. Arbitrary conditional quantum operations on the travelling system are allowed. Separate conservation of visible charge is unnecessary.

A violation certifies entanglement of **the original pair as a whole with the hidden memory** within the model. It need not imply that the travelling system by itself is entangled with memory. It gives no location, material identity or interpretation of the hidden degrees of freedom.

## Stronger statement

Let $\rho$ be the actual, possibly mixed, joint state of $AR,H$ at the middle boundary, of trace $s$. Move to the comparison frame so the expected pair is $\Phi$ at both times. Let $D=I-|\Phi\rangle\langle\Phi|$ on $AR$ and $\sigma=(D\otimes I)\rho(D\otimes I)$. Write $\mathcal N(\sigma)$ for the sum of absolute values of the negative eigenvalues of its partial transpose on $AR$, **without renormalizing**. Then
$$
 a+c-s-\sqrt{sf}\ \le\ 2\mathcal N(\sigma)\ \le\ 2\mathcal N(\rho). \tag{2}
$$
This even certifies entanglement in a particular projected sector. Since $s\le1$, (2) implies (1) when the negativity vanishes. The three measurement probabilities suffice without assuming a perfect initial pair, provided the middle comparison target, the intervention and the subsequent step satisfy the stated conditions.

### Controls

The same completely positive trace-nonincreasing step must follow both the original and the replaced inputs. The fresh pair must be independent of $H$ and replacement must preserve its marginal. The step may act arbitrarily on $A,H$. It has no access to the retained reference, old systems, or a separate flag announcing the trial type. All degrees of freedom that can convey past information to this step belong in $H$. A fresh environment independent of the launch is allowed. [Audit](Audit.md) partially tests the replacement premise, at an additional cost in controls and samples.

## Proof

Choose an orthonormal basis $|0\rangle=\Phi, |1\rangle,\ldots,|m\rangle$ on $AR$, $m=d^2-1$. Write a successful next step as a contraction $V$ on $A,H$ with all output environments retained, acting trivially on $R$. Define the hidden operators
$$
 B_i=(\langle0|\otimes I)V(|i\rangle\otimes I).
$$
In particular $`B_0=\mathrm{Tr}_A V/d`$. With $T=\sum_{i>0}B_i^\dagger B_i$,

```math
 B_0^\dagger B_0+T=\mathrm{Tr}_A(V^\dagger V)/d\le I . \tag{3}
```

For example expand $V=\sum_{kl}|k\rangle\langle l|\otimes V_{kl}$. In the product basis $|l\rangle_A|k\rangle_R$ the row of agreeing output blocks is $V_{kl}/\sqrt d$. Summing adjoint products is invariant under changing the column basis.

Let $g$ be the agreement weight after applying $V$ to the initially agreeing sector alone and $h$ the corresponding weight from the initially disagreeing sector alone. These are mathematical components. No middle measurement occurs on the uninterrupted run. If $u,v$ are the two outgoing agreement amplitudes in a purification of $\rho$, they have squared norms $g,h$, and $`\|u+v\|^2=f`$. Hence

```math
 g-h=\mathrm{Re}\,\langle u+v,u-v\rangle\le\sqrt{fs},
```

since the opposite relative sign is a unitary on the input sectors and the outgoing map is contractive. The purification only writes amplitudes. The entanglement bound below applies to the original mixed state.

The ideal fresh replacement has correct weight $`c=\mathrm{Tr}(B_0^\dagger B_0\,\rho_H)`$. Its contribution from the agreeing sector is $g$. In the disagreeing sector put $M=\sum_{i>0}\langle i|\otimes B_i$, so $h=\mathrm{Tr}(M^\dagger M\sigma)$. Define the operator
$$
 L=I_D\otimes T-(M^\dagger M)^{\Gamma},
$$
where $\Gamma$ transposes the pair index in the chosen basis restricted to $D$. For a vector with hidden components $x_i$ in this sector,

```math
 \langle x,Lx\rangle=\sum_{i<j}\|B_jx_i-B_ix_j\|^2 .
```

This expansion shows $0\le L\le2(I_D\otimes T)\le2I$. Consequently
$$
 h-\mathrm{Tr}[(I_D\otimes T)\sigma]
   =-\mathrm{Tr}(L\sigma^\Gamma)\le 2\mathcal N(\sigma).
$$
By (3), $c\le g+s-a-\mathrm{Tr}[(I_D\otimes T)\sigma]$. Combine the last inequalities to obtain the first part of (2). For the second part, $\sigma^\Gamma$ is a compression of $\rho^\Gamma$ in this basis. The trace of the negative part cannot increase under compression, by maximizing minus the trace against effects between zero and identity. A convex mixture of product states has positive partial transpose since transposing a positive factor preserves positivity. This proves the claim.

The square expansion also localizes the obstruction. A strict violation implies that for some $i,j$ and output basis vector $e$, the partial transpose is negative on $|i\rangle B_j^\dagger e-|j\rangle B_i^\dagger e$. This vector uses at most two pair directions and two hidden directions. The rates alone do not say which ones.

## Is the boundary attainable?

For $d=2$ every choice of $f\in[0,1]$ admits equality in (1) with no hidden memory. In the comparison frame let each turn rotate by $x=\tfrac12\arccos\sqrt f$. Each local success probability is $\cos^2 x$ and the final one is $\cos^2(2x)$. Consequently a stronger lower curve in the same two rates is impossible for the entire class.

With a four-level hidden memory the two equal pulses of [Charge](Charge.md) give
$$
 f=0,\quad s=1,\quad p=\tfrac12-\tfrac{\sqrt2}{18}.
$$
Equation (2) then gives $\mathcal N(\sigma)\ge\sqrt2/18\approx0.07857$. This is a certified lower bound in the model. The construction actually gives $\mathcal N(\sigma)=1/2$ because the disagreeing sector has weight $1/2$ and three equal Schmidt coefficients after normalization.

The [7,000-launch decision rule](Charge.md) also tests (1) **with one change in bookkeeping**. Count all missing local outcomes as local errors and all missing endpoint outcomes as failures of agreement. The endpoint threshold now requires at most ten correct answers. Under the positive-partial-transpose hypothesis either $p\ge0.46$ or $f\ge0.0064$. Thus the same binomial tail calculation bounds false rejection below 1.91% for the stipulated independent trials and absolute calibration allowances of 0.001. The specified lossless alternative has the same miss bound below 1.85%. No trial has been run. Different loss, drift, preparation or intervention errors may invalidate the power calculation. In particular the rule does not include the additional sampling required by the coherent audit.

## Context

The idea of testing quantum memory through entanglement has precedents, including [Giarmatzi and Costa](https://arxiv.org/abs/1811.03722) on process witnesses. The negativity measure follows [Vidal and Werner](https://arxiv.org/abs/quant-ph/0102117). Here the target is a specific intermediate joint state in any compatible realization, using a retained pair, one replacement and a later comparison. [The channel composition bound](https://arxiv.org/pdf/1610.05296#page=4) covers another familiar limit. No claim of priority has been established.

The [calculation](hidden.py) tests the operator identity, random contractions, mixed states, losses, separable controls and a violating device. [Lean](Hidden.lean) checks scalar and finite-sum reductions. The quantum argument above remains a written proof. A reaction to a hidden test label can invalidate the conclusion even when the two measured numbers look ideal.
