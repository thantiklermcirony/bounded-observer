[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Feedback.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# Sending the partner back

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC · [Guide](README.md) · Local research edition

An outside laboratory decodes a candidate partner $D$ of a previous packet $A$. A helper then carries $D$ back. Can the source tell it has received the real partner instead of a maximally mixed substitute? The answer depends on whether a Bell result was actually recorded and who can touch $A$.

## 1 · An exact equivalence after the reading

Include in $R$ every other available system, even the old light, the laboratory's auxiliary memory and the remaining body. Take a complete nondestructive rank-one Bell measurement on $AD$ (the Lüders instrument) and keep an irreversibly classical record $i$. An apparatus that resets the carrier after reading it is excluded. Use $d\ge 2$. Write the normalized Bell basis as $|\Phi_i\rangle=(I\otimes U_i)|\Phi\rangle$ for trace-orthogonal unitaries on dimension $d$. The state after the measurement is

$$
 \sum_i p_i |i\rangle\langle i|\otimes|\Phi_i\rangle\langle\Phi_i|\otimes\rho_{R|i}.
$$

Trace out the old packet $A$. In every branch the helper's system is exactly $I/d$, independent of the record and everything in $R$. Consequently **every later experiment** on $D,R$ and the classical notes agrees exactly with replacing $D$ by an independent $I/d$ while retaining all the other marginals jointly. This includes adaptive choices, arbitrary motion and interactions, and collecting all later radiation. No statistical mixing hypothesis is needed.

If $A$ can join the test, a Bell check against the recorded label accepts with certainty for the real carrier and with probability $1/d^2$ for the replacement. This distinction is between access rules. Moving $D$ does not alter what was written outside. A reversible pointer accessible in coherent superposition can be erased. Such a pointer belongs to a different test.

## 2 · Sharp bound without a completed reading

Even in the absence of a measurement let $p_i$ be the probabilities of the possible Bell labels. Define $`T(X,Y)=\tfrac12\|X-Y\|_1`$. The maximum gap of any later measurement that cannot touch $A$, over all preparations with this fixed histogram and unrestricted $R$, is

```math
 \boxed{\max T(\rho_{DR}, I_D/d\otimes\rho_R)=
 \tfrac12\left\||\sqrt p\rangle\langle\sqrt p|-\mathrm{diag}\,p\right\|_1.}
```

If a partial reading has attached unit tags $t_i$ to the Bell basis and the tags stay inaccessible, multiply the off-diagonal entries on the right by $G_{ij}=\langle t_j,t_i\rangle$. The result is still sharp. A classical result can also be kept when it identifies each block of a partition. Apply the formula to the normalized histogram in each block and weight by that block's probability.

**Proof.** Purify any mixed preparation into an enlarged $R$, which can only increase distinguishability. Expand it as $`\sum_i\sqrt{p_i}\,\Phi_i\otimes v_i`$, with unit $v_i$ that need not be orthogonal. Let $K$ be the Hermitian matrix with zero diagonal and entries $`\sqrt{p_i p_j}\,G_{ij}`$ off the diagonal, taking all tags equal for no reading. Define $W(x\otimes|i\rangle)=U_i x\otimes v_i$. Tracing away $A$ and the tags gives the difference of the two states as

$$
 W(I_d/d\otimes K)W^\dagger .
$$

The positive and negative parts of $K$ bound the trace norm by $`\mathrm{Tr}\, W(I_d/d\otimes|K|)W^\dagger`$. The off-diagonal terms of this trace vanish since $`\mathrm{Tr}\,U_j^\dagger U_i=d\,\delta_{ij}`$, so it is exactly $\mathrm{Tr}|K|$. This argument avoids assuming $W$ preserves inner products. Choosing the $v_i$ orthonormal makes $W$ an isometry and saturates the bound. A positive spectral projection attains the distance. All subsequent physical processing can only decrease it.

## 3 · Knowing only the main Bell score

With no tags $K$ has at most one positive eigenvalue by the rank-one update. Its trace is zero. With at least two positive weights the desired distance is the unique $\lambda>0$ satisfying

$$
 \sum_i \frac{p_i}{p_i+\lambda}=1 .
$$

This follows by solving the eigenvector equation. A point mass gives zero. Fix $p_0=f$ and $m=d^2-1$. For each positive $\lambda$ the summand is concave as a function of $p_i$, so the largest root occurs for all remaining weights equal to $t=(1-f)/m$. Solving gives the sharp gap

$$
 \lambda_{\max}(f)=\frac{(m-1)t+\sqrt{(m-1)^2t^2+4 f(1-f)}}2 .
$$

This bound also holds when only $p_0\ge f\ge1/d^2$ is known, by the same concavity when mass is shifted from the largest entry towards the equal tail. Equal off-diagonal tag overlap $0\le v\le1$ multiplies the gap by $v$. A complete irreversible reading eliminates the entire gap, even with a poor initial decoder. This is a statement about a carrier returning while the original packet is sealed. It neither places a partner at a physical horizon nor requires specifically gravitational dynamics.
