# Sixteen phase settings reveal a signed energy difference

**R356 · Two flights and one intermediate control**

[What local flips miss](Sector.md) · [One detector and real signs](Signs.md) · [Lean proof](Interfere.lean) · [Axiom log](Interfere-log.txt)

Which of two linked sites has the higher energy? A position detector gives only a yes or a no. Repeat the experiment with a calibrated quarter turn available at each endpoint and the sign of the energy difference appears in the probabilities. A separate test at one fixed duration checks whether three such comparisons are mutually consistent.

## The experiment

Assume one basis state per labelled site, a finite Hermitian Hamiltonian $H$, and repeatable evolution $U=U(t)=e^{-\mathrm{i}tH}$ with $\hbar=1$. Choose distinct sites $a,b$.

1. Prepare $a$ and let the system evolve for time $t$.
2. Multiply the amplitude at $a$ by $z$ and at $b$ by $w$. Leave every other amplitude unchanged. This diagonal unitary $D(z,w)$ preserves coherence.
3. Evolve for the same time $t$ again and test for $b$. Estimate the probability $`p_{ab}(z,w)=|(UD(z,w)U)_{ba}|^2`$.

Use all sixteen ordered pairs from $`z,w\in\{1,-1,\mathrm{i},-\mathrm{i}\}`$. The orientation of the quarter turn must be known. Form the complex number

```math
C_{ab}=\frac1{16}\sum_{z,w}\overline z\,w\,p_{ab}(z,w)
=|U_{ba}|^2 U_{aa}\overline{U_{bb}} .
```

**Why it works.** The amplitude has the form $zA+wB+R$, where $A=U_{ba}U_{aa}$, $B=U_{bb}U_{ba}$ and $R$ collects all other intermediate sites. In the squared magnitude the weighted average retains only $A\overline B$. Every other term contains an uncancelled first or second power of a phase, or its conjugate, whose average is zero. This is the finite identity proved in `isolate`.

## What can be recovered

For $a\ne b$, the first derivative $U'(0)=-\mathrm{i}H$ gives $U_{ba}(t)/t\to-\mathrm{i}H_{ba}$. The factor $U_{aa}\overline{U_{bb}}$ starts at one with derivative $\mathrm{i}(H_{bb}-H_{aa})$. Therefore the same sixteen settings repeated at arbitrarily short positive durations give

```math
\lim_{t\downarrow0}\frac{\mathrm{Re}\, C_{ab}(t)}{t^2}=|H_{ba}|^2,\qquad
\lim_{t\downarrow0}\frac{\mathrm{Im}\, C_{ab}(t)}
{t\,\mathrm{Re}\, C_{ab}(t)}=H_{bb}-H_{aa}.
```

The second limit requires $H_{ba}\ne0$. An optional one-flight measurement of $|U_{ba}|^2$ can replace $`\mathrm{Re}\, C_{ab}`$ in either formula. On a connected graph, adding the signed differences along paths determines every site energy up to a common shift. The imaginary signal scales as $t^3$ on a detuned link, so finite precision matters.

The [one-port theorem](Signs.md) uses a single preparation and detector, real sign flips and longer instructions. It recovers even loop phases up to the stated symmetries, including $H\mapsto-\overline H$. Here independent endpoint access and an oriented phase fix the sign of nonzero energy differences. This calculation leaves recovery of general loop phases open under this protocol.

## A check at one duration

For three distinct sites repeat the same experiment on $a\to b$, $b\to c$ and $c\to a$, using the same tick and phase convention. The product $L=C_{ab}C_{bc}C_{ca}$ must be real and nonnegative. Its factors pair to give

$$
L=|U_{ba}U_{cb}U_{ac}U_{aa}U_{bb}U_{cc}|^2 .
$$

If all 48 probability estimates lie in $[0,1]$ and each differs from the model by at most $\epsilon$, each extracted coefficient moves by at most $\epsilon$. All coefficients have magnitude at most one. Replacing them one at a time bounds the product error by $3\epsilon$. Hence $`|\mathrm{Im}\,\widehat L|\le3\epsilon`$ and $`\mathrm{Re}\,\widehat L\ge-3\epsilon`$. A violation rules out that joint model and error budget. Passing is only a necessary check. The bound supplies no sampling confidence level.

The [57 Lean theorems](Interfere.lean) include `real_quadratic`, `scan_limit`, `reconstruction` and `stable_triangle`. In `law_scans` the finite return law supplies a representation. The point preparations, phase controls and timed evolution are additional hypotheses about available operations.
