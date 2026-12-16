# The Closed Kernel and the One Law: a guide for a reviewer

**The question for you.** Lean has checked the proof of Theorem 1 of `THE_CLOSED_KERNEL.md`. It cannot check that the theorem says what the paper claims. Does it? Please also say if the result is already known. You do not need to judge the physics.

**The claim.** Observers are joined by links. Only round trips have values. The values obey rules 1 to 3 exactly when each link is a finite complex matrix, staying put is the unit matrix, joined links multiply, the echo is the conjugate transpose and the value is the trace. No dimension is assumed. The matrices are unique up to a unitary at each observer.

| Rule | In symbols, with $`g^*`$ the echo of $g$ |
| --- | --- |
| 1. No starting point | $W(gh)=W(hg)$ whenever both are round trips |
| 2. No negative chances | $`\sum_{i,j}\bar c_ic_jW(g_i^{*}g_j)\ge0`$ for links $g_i$ from $x$ to $y$ and complex $c_i$ |
| 3. Bounded | $\sum_{\sigma\in S_{k+1}}\mathrm{sgn}(\sigma)\prod_{\text{cycles of }\sigma}W(\text{trips joined along the cycle})=0$ for any $k+1$ round trips at $x$, for some $k$ that may depend on $x$ |

**A shorter claim.** Rules 1 and 3 follow if rule 2 is asked of any number of alike travellers at once, who may start at different places and finish in one another's: $`\sum_{i,j}\bar c_ic_jW_{\sigma_j\sigma_i^{-1}}(a_i^{*}a_j)\ge0`$ for crowds of every size. Journey $i$, with the number $c_i$ in front, sends traveller $t$ along $a_i(t)$ and exchanges the places by $\sigma_i$. $W_\pi$ multiplies the values of the loops that $\pi$ makes, each joined as $`\cdots b(\pi\pi t)\,b(\pi t)\,b(t)`$ with $`b=a_i^{*}a_j`$ and $t$ its highest number. Lean joins the trips the other way round (`side`, `Patterns.lean`, line 43), and so it renames them by $\sigma_i^{-1}$. It is the same law, with each exchange replaced by its inverse. `THE_ONE_LAW.md` starts from it. Whoever prefers one condition to three can read `Law` (`Law.lean`, line 107), `one_law_iff_quantum` (line 257, one observer) and `one_law_everywhere` (line 321, any web, with the law asked of every finite part through `anyStep`, line 276).

**What to read for the three rules.** About 60 lines in `formal/InsideKernel/Web.lean` and 30 in `SignedSum.lean` and `Capacity.lean` beside it.

| Lean name | Where | What it should say |
| --- | --- | --- |
| `Links` | `Web.lean`, line 27 | A category with an echo that reverses order and undoes itself |
| `BoundedWeb` | `Capacity.lean`, line 65 | Rules 1 to 3 as above, with no capacity named |
| `RecordWeb` | `Web.lean`, line 68 | One complex matrix for each link |
| `bounded_web_iff_quantum` | `Capacity.lean`, line 86 | The claim, in both directions |
| `RecordWeb.unique` | `Web.lean`, line 793 | Uniqueness |
| `tour`, `Top`, `signedSum` | `SignedSum.lean`, lines 25 to 35 | The signed sum in rule 3, with one value for each cycle |
| `WebRules` | `Web.lean`, line 56 | The same rules with the capacity $n_x$ named, used in the proofs |

**Where the statement could mislead.** These are the points we would press.

1. **Rule 3.** Is `signedSum` the usual sum? It names each cycle by its highest member. Rule 1 makes it irrelevant where a cycle is entered (`tour_start`). The proofs use a recursion, `joined`, shown equal to it for any values (`joined_eq_signedSum`).
2. **Whole numbers.** These are now derived (`capacity_whole`). The argument is four lines: if one of $k+1$ trips is staying put, the sum is $W(1)-k$ times the sum for the rest. Rule 3 also fixes the scale of $W$. Does it hide an assumption we have missed? `two_rules_iff_quantum` (`Patterns.lean`, line 382) drops rule 3 by asking rule 2 of any number of alike travellers at once.
3. **Complex numbers and composites.** Rule 2 here has complex weights. `Joint.complex` (`WhyComplex.lean`, line 215) starts from real values only and derives the imaginary unit from two records held together (`Joint`, line 45). `HeldAll.tensor_rule` (`Many.lean`, line 246) derives the tensor product for any finite number from two up (`HeldAll`, line 124). Both also ask for finite dimension, and that each record has readings that do not commute (`NonClassical`, `WhyComplex.lean`, line 61) and none that splits it (`Undivided`, line 65, in `Joint.complex` for the first record only). `Joint` also asks that its two records are independent, which follows from the other premises (`Held.joint`, in `Tensor.lean`). Are these premises fair, and is it known?
4. **Rule 1.** Lean uses only $W(gh)=W(hg)$. The paper's further words, that no observer is special, are not in the theorem.
5. **Classical worlds.** They obey rules 1 to 3. Rule 4 is meant to exclude a purely classical one, and it is not in this theorem.
6. **Links.** The observers and their links are given. The theorem does not say which ones nature has.

**What may be known already.** Rule 3 is the trace identity of Frobenius, Procesi and Razmyslov. Functions that obey it are called pseudocharacters, and Taylor and others showed that they come from representations. Specht proved uniqueness for one matrix and its adjoint. That alike travellers force whole numbers is known from the theory of particle statistics of Doplicher, Haag and Roberts, and from graph theory. The nearest work we know, [Dudko and Nessonov, 2009](https://arxiv.org/abs/0903.4987), sorted the accounts of crowds of alike travellers whose ways can all be undone. `THE_ONE_LAW.md`, section 17, lists more. We have not found it stated that, for any account of round trips, the one condition *no crowd below zero* holds exactly for what finite quantum records leave, with the missing start, and the bound on each way, coming out and not going in. We do not say this of the theorem with three rules, and we have not searched as a specialist would.

**To run the check**, from `formal/`: `lake exe cache get`, then `lake build`, then `lake env lean Audit.lean`. Expect 810 theorems that use only `propext`, `Classical.choice` and `Quot.sound`.

**Not for this review.** Space, gravity and the rescue-window test rest on other premises and are not supported by this theorem.

**A useful reply** can be three lines: does the Lean statement match the claim, is the result known, and which of the six points most needs work?
