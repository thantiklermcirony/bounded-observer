# The cost of getting a blank back

[Guide](../README.md) · [Exact replay](check.py) · [Results](results.txt) · [Lean](Fuel.lean) · [Axiom audit](Lean-log.txt)

**Clearing one unknown pair exactly takes one fresh singlet pair. With that minimum supply the sharp cost is four finite exchange gates in two parallel layers.** The pair may be entangled with the rest of the apparatus. Every old correlation ends up on the outgoing wires. The singlet can be used again at the original location only because another singlet was supplied.

## What is counted

Fix physical ports. The archive A contains $n$ pairs of spin halves, the sink B starts with $m$ independent pure singlets, and an inaccessible reference R can include old readers or later inputs. The goal is to put A in $n$ pure singlets without access to R, for every input on AR. Allow any sequence of [R82](../../R82/README.md) exchanges between any two of the $2(n+m)$ spins, disjoint gates in parallel. Each gate has a finite strictly positive parameter. Exclude measurements, conditional branches, extra memory and port relabelling. A controller or a physical wire crossing that carries the state to a different port would be an additional resource.

**Blank supply.** A unitary that succeeds must map the entire input support as

$$
|\psi\rangle_A |S\rangle_B^{\otimes m}\longmapsto
|S\rangle_A^{\otimes n} V|\psi\rangle_B,
\qquad V^\dagger V=I.
$$

The output on A is pure, so it factors. Preserving overlaps then gives the isometry. Hence $4^m\ge 4^n$ and $m\ge n$. This also applies if the only tested input is a full-rank state, for example independent flags with both singlet and isotropic triplet of positive weight. Every term of a positive full-rank mixture must reach the same pure output. For a known joint support of dimension $d$ and a mixed sink with initial rank $r$ independent of A, dimension gives the necessary condition $dr\le 4^m$. Additional spin constraints can matter. Correlation of the flags alone gives no license to assume a smaller physical support.

For $`m<n`$ a worst-case input has zero joint success because the projection to the target has a kernel. On a maximally mixed archive the sharp joint success is $4^{m-n}$. The rank of the target is $4^m$ and each populated input eigenvalue is $4^{-n}$. Swap out $m$ pairs and leave the others in place to attain the bound.

## Why four gates per pair

Take $m=n$. Suppose that one archive spin is untouched, or participates in just one exchange. Feed that spin either Z eigenstate, with the other inputs fixed independently. Before its only interaction the partner has some common Z expectation $z$, even if that partner is entangled with other spins. For $P$ the swap,

```math
R(x)=\frac{ixI+P}{1+ix},\qquad
\langle Z\rangle_{\rm out}=\frac{x^2 a+z}{1+x^2},\qquad a\in\{1,-1\}.
```

The interference term vanishes since the local input commutes with Z. Later gates on other spins cannot change its marginal. The two outputs differ by $2x^2/(1+x^2)>0$, or by 2 if untouched. A fresh singlet requires both expectations to be zero. This argument also holds with conjugate gates.

Since the spaces have equal dimension, $V$ is onto. The inverse circuit therefore resets B from a clean A for *every* B input. The same argument forces every sink spin to participate twice or more. There are $4n$ spins with at least two touches each, and two touches per gate. At least **$4n$ gates** and **two layers** are necessary for $n>0$, including circuits with arbitrary inter-pair wiring.

**Attainment.** Couple corresponding archive and sink spins on $2n$ rails. Apply $R(x)$ then $R(y)$ on each. The product has numerator $(1-xy)I+i(x+y)P$ and denominator $1-xy+i(x+y)$. Taking $y=1/x$, for example two contacts at $x=y=1$, gives $P$ exactly. The resulting state is $S_A^{\otimes n}\otimes\rho_{BR}$ with the entire former $\rho_{AR}$ transferred intact, where $S$ denotes the singlet projector. This also describes sequential reuse with fresh inputs and separate blank pairs. It does not make new copies of the record.

**Time.** Under a supplied rectangular exchange pulse $H=J\Pi_{\rm triplet}$, $J>0$, a contact lasts $2\hbar\arctan(1/x)/J$ up to a common phase convention. The two contacts cost $\pi\hbar/J$ total with all rails in parallel. For repeated contacts on fixed matched rails this duration is minimal at that strength. Each rail needs a full swap by the Z test, so its accumulated relative phase must be an odd multiple of $\pi$. This timing assumes synchronized switching. Two contacts on the same rails require recontact or controlled interactions. Two freely moving straight trajectories do not meet twice. With an unrestricted direct swap pulse the four-gate bound ceases to apply.

The count prices clean pairs and contacts. Preparation, isolation, clock work and restoring the outgoing sink are outside it. Relative to its pure input the sink gains entropy $S(\rho_A)$ and inherits all mutual information with R. Reversing the circuit restores the old contents along with the blank. As in [R81](../../R81/Fuel/README.md), recurring use requires accounting for the used supply. There is no universal heat value implied by these gates.

## A check that uses correlated meter records

At $x=y=1$, choose $R$ or its conjugate with independent signs of means $h,k$ in the first and second layers, independently across rails. A rail swaps when its two signs agree and acts as identity otherwise. Its transfer probability is $q=(1+hk)/2$. Both rails transfer with probability $q^2$. A single transfer leaves one maximally mixed spin independent of its new partner, giving a singlet with probability $1/4$. With no transfers the old record stays put. The effective yes operator on one old pair is

$$
F=cI+dS,\qquad c=q(1+q)/2,\qquad d=(1-q)^2.
$$

For any correlated archive the chance that **all** pairs pass is $\mathrm{tr}(\rho_A F^{\otimes n})$, with sharp minimum $c^n$ on all-triplet inputs. This is a singlet test, which can pass even if no transfer occurred. For two flags their success covariance equals $d^2$ times their initial singlet covariance. Insert the [R82 random-swap meter probabilities](../../R82/Meter/README.md) $973/3380$ for either and $1101/13520$ jointly. With independent fair signs for reset, each passes with probability $6043/13520$. Both pass with probability $43197/216320$, **$64/714025$ below** the product estimate. Sharing one sign across both contacts makes reset perfect even if the isolated sign is fair. Collision independence is testable and consequential.

**A different failure.** For the [R82 six-vertex alternatives](../../R82/Rival/README.md), two contacts on a rail give $`P\,\mathrm{diag}(a,1,1,b)`$. Equal signs always pass the singlet reset. Opposite signs turn the reset test into the even-parity projector on the old archive. Feeding an old singlet then fails with certainty despite identical isolated fixed-charge pair channels. Relative phase information matters when composing the operations.

## Reproduce

Run `python check.py` with SymPy 1.14.0. The script verifies the Z obstruction, exact transfer on every input column, the four rival effects and all 16 independent sign histories. Run `lean -j3 -DwarningAsError=true Fuel.lean` with Lean 4.37.0-rc2 and matching Mathlib. Lean proves the reciprocal criterion, one-touch inequality, gate count given the endpoint response conditions, and the scalar noisy reset and covariance identities. The dimension, inverse-circuit and timing arguments are written proofs. These are model predictions. No experiment is reported.
