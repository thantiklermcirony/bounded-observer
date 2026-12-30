# Does one active bit remove the waiting cost?

**Daniel John Murray · Bounded Observer R426 · 30 December 2026 · Written argument for review**

[Earlier bound](../Draft-R425/Bridge.md) · [Control](active.py) · [Output](active.txt)

A reader who can act on the dynamics looks different from a passive witness. How much of the earlier conclusion really needed passivity? One part was essential. The answer must still be the actual side of a specified rank. However, a controller with a bounded number of states can now participate in arbitrary count-conserving motion, including coherent feedback. The same waiting order survives.

## 1. Additional resource

Use precisely the finite-range, bounded-strength line and fixed accuracy of [R425](../Draft-R425/Bridge.md), including the fixed common preparation, fixed decision rule and a single visit. Allow an extra register of total dimension $K$, counted in the locality budgets. It can interact repeatedly, control hopping and change its own state. Include any extra work registers in this dimension. No external resets or postselection. The evolution on the uncolored particle states tensored with the register is unitary and conserves the number of particles. The mark and side flag still passively report the specified rank for this larger evolution, with the same interpretation after boundary terms are deleted. The decision uses just that flag. This restriction rules out writing an unrelated signal into it. The control can read local occupations. It does not get a free copy of the initial or instantaneous rank.

Take the controller initially in a fixed state independent of the signal. The lower bound even permits any conditional controller state given the full initial classical particle configuration, provided the preparation is the same at both inputs. The framework excludes arbitrary coherent changes to the stipulated classical particle preparation. Truncating to the causally accessible positions preserves these conditions because the conditional state can be averaged over the removed positions.

## 2. What the observer paid for

At a setting giving contrast, restrict to the same $[-m,m]$ window as in Bridge. The overlap argument is unchanged with all terms counted and $m=O(JT)$ for a fixed accuracy. Put

```math
 E=\{\text{final count in }[D,m]>\text{initial count in }[1,m]\}.
```

Use the fictitious unforced ensemble at homogeneous density $q$ tensored with the identity on the controller divided by $K$. This is still stationary because the particle weight is constant on each total-number sector. Thus [the two marginal tails](../Draft-R425/Bridge.md) still give
$$
 \Pr_{\rm ref}(E)\le 2e^{-q^2(D-1)^2/(2m)}.
$$
Given initial configuration $s$, diagonalize the actual controller state in a basis indexed by $j$, with probabilities $\lambda_j(s)$. The reference mixture is uniform in this same basis even if the basis depends on $s$. The starting label $(s,j)$ is classical for this comparison. Its conditional transition law is identical in both tests. The new contribution to the second moment of the likelihood ratio is at most
$$
 \sum_j \frac1K(K\lambda_j(s))^2 = K\mathrm{tr}(\eta_s^2)\le K.
$$
Write $R=\max_s K\mathrm{tr}(\eta_s^2)$ over relevant configurations. Including the forced initial site directly contributes $1/q$ to the second moment. The remaining left sites contribute the factor from Bridge. Hence

```math
 \boxed{0.11^2\le \frac{2R}{q}
 \exp\!\left[\frac{m\Delta^2}{q(1-q)}-
             \frac{q^2(D-1)^2}{2m}\right].}
```

For conditionally independent parts, $R=\max_s\prod_i K_i\mathrm{tr}(\eta_{i,s}^2)$. Maximizing the factors separately can give a looser bound. Maximally mixed factors cost one, pure bits cost two. These are second moments of a comparison law. No heat or energy interpretation is assumed.

If only a subregister remains after the cut, the same full-register bound works. For a removed factor of dimension $d$, $`\|\mathrm{tr}_{\rm removed} A\|_2^2\le d\|A\|_2^2`$ in Hilbert–Schmidt norm, by applying Cauchy–Schwarz to the sum of the diagonal blocks. The surviving dimension is divided by $d$. Averaging over removed classical data also cannot increase the maximum, by convexity.

Taking logarithms now gives

```math
 D^2\le C[m(1+\log R)+\Delta^2m^2],\qquad
 JT=\Omega\!\left(\frac{D^2}{1+\log R+\Delta D}\right).
```

The independent locality bound $JT=\Omega(D)$ still holds. Thus for any fixed number of active bits the [R425 order](../Draft-R425/Bridge.md) is unchanged, since leaving them unused attains the old upper bound. In particular, at equal density, linear time for this exact rank task would require $\log R=\Omega(D)$ under these conditions. An apparatus meeting this necessary cost is not established by the inequality.

For example, with $p=q=1/2$ the displayed bound requires
$$
 \log_2 R\ \ge\ \frac{(D-1)^2}{8m\log 2}-\log_2(4/0.11^2).
$$
For $b$ qubits, $R\le 2^b$, so the right side is a lower bound on $b$ when positive. The truncation radius $m$ comes from the local propagation estimate and cannot be chosen arbitrarily small. This is a lower bound on available preparation resources, with no assertion that increasing them alone produces the desired record.

## 3. A moving mark that can direct motion

Suppose the hopping and diagonal terms can sense the marked particle itself. With no overtaking, the particle's rank $r$ from the right is constant. Assume exactly one mark, a true side flag, no other uncounted controls and sector preservation after the cut, including on each fixed rank. The Hamiltonian restricted to the occupied sector of any fixed total number and allowed rank is a Hermitian generator on uncolored position sets and the remaining controller. It can now depend on the rank.

After truncation there are at most $2m+1$ ranks. Introduce a **mathematical** comparison register uniform on these possibilities and apply the corresponding block unitary. Extend invalid ranks by the identity on those number sectors. The reference product is stationary by number conservation. In the actual ensemble put the entire weight at the rank determined by $s$. This multiplies the likelihood second moment by at most $2m+1$. This comparison is made only after applying locality to the actual physical generator. The block description need not itself be local. If a flag remains an independent active memory within a rank sector, include its dimension in $K$ and require truthful side reporting at inspection both before and after deleting the boundary terms. The measured predicate must remain identical to the rank event for the actual truncated launch.

At equal density and bounded remaining memory this implies
$$
 JT=\Omega(D^2/\log(D+1)).
$$
Indeed if $JT\ge D^2$ there is nothing to prove. Otherwise $m=O(D^2)$ in the log. An unused active mark permits the passive upper bound $O(D^2)$. Whether a locally sensed mark can attain the logarithmic saving is open. A conserved label is not equivalent to an arbitrary register of that many freely addressable states. A proof of the full quadratic bound may require the joint consistency of all the rank blocks generated by the same local rules.

The [calculation](active.py) checks stationary reference probabilities, exact likelihood second moments, trace contraction and rank-controlled comparisons on small finite machines. These deliberately broad number-conserving unitaries test the comparison step alone. They do not simulate a fast local reader or establish the asymptotic theorem by sampling.
