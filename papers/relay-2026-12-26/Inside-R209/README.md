# What can be learned when every energy is possible?

**Daniel John Murray · The Bounded Observer · R209 · 26 December 2026 · Ongoing research**

[Main paper on a bounded room](Capacity.md) · [Explore the three tests](index.html) · [Reproduce the package](Checks.md) · [Twelve-charge comparison](Flux.md)

Two waves of light moving in opposite directions can have any total energy at rest. If a laboratory records only which values of energy and momentum are possible, adding a massive particle can leave the entire map unchanged. R208 showed why that happens under explicit symmetry and locality assumptions.

**What if the observer also records what changes when a transformation is made?** A sign reversal might leave the radiation alone but reverse a signal from the massive part of the system. Comparing the two readings separates them. The cost of the cheapest excitation that changes sign can be positive even in a world full of arbitrarily soft radiation.

## The central result for a bounded room

[Capacity](Capacity.md) connects a physical limit on distinguishable records to a restriction on matter. In a scalar Gaussian field, assume everything that commutes with the entire spacelike outside belongs to the room's algebra. Assume also that only finitely many sufficiently different local responses fit below each fixed energy ceiling. **The one-particle masses must then be discrete, with only finitely many independent copies below any fixed mass.**

Why? If a continuous range of independent mass bands were available, even a band of tiny spectral weight would carry its own local degree of freedom. The proof constructs an orthogonal family at bounded mean energy. A separate delayed question distinguishes any selected pair with error below 4.1% in the ideal model. It does not recover an arbitrary index in one reading. The argument does not cover an interacting field merely because its spectrum is continuous. Standard multiparticle continua survive.

## Can gravity tell which particles are accessible?

[Vacuum stress measurements](Stress.md) give the same answers to every order in two descriptions of the same free fields. One permits a single massive quantum. The other requires a light companion. Even the complete sets of possible energy and momentum readings in the two designated sign classes agree.

**The cost of preparing a narrow line separates them.** At fixed size the best available weight for the pair falls as the square of the width in mass squared, up to constant factors. To keep any fixed success level the required preparation radius grows inversely with that width. A sharp particle can keep the same weight in one fixed room. [Derive the bound and reference cost](Reference.md) or [vary the room and resolution](index.html#room). This tests the availability of operations in a free model. No dynamics for gravity has been assumed or recovered here.

## 1 · What the theory forces

[The channel theorem](Channels.md) generalizes this idea from two signs to a compact group of internal symmetries. Start with a quantum vacuum, the recovered Lorentz cone, sufficient laboratory comparisons, local access, distant commutation and the stated wedge or conjugacy condition. Then every symmetry class fills the whole future energy and momentum region above its own threshold. At the threshold there may be no sharp particle.

If two classes combine to give a third, the third threshold cannot exceed the sum of the first two. The proof places two local experiments far apart and keeps the particular symmetry component of their product. Merely listing the allowed momenta would miss it.

[The converse](Realization.md) sets a sharp limit. **Every** nonnegative list satisfying these addition, conjugacy and vacuum rules can occur for a specified finite internal group. The same list can be realized by fields with sharp massive particles or with continuous mass distributions. Under an additional assumption that a finite particle list accounts for the charged thresholds, [a Lean theorem](Fusion.lean) identifies exactly which charged labels are indispensable. The assumption matters. The continuous examples evade it under the initial assumptions. The additional room conditions recover finiteness of the relevant list for the class proved above.

## 2 · How an observer can establish a clock

* [Symmetry comparison](Clock.md) recovers the metric in units of a positive threshold. It can also identify a scale from the last energy at which some internal transformation is invisible, with no choice of a named particle. One part per million of leakage can change the asymptotic answer in the [illustration](index.html).
* [Whole rooms](Profile.md) dispense with internal labels. Count how many distinguishable responses fit in a room while changing the energy resolution with the room size. A nonconstant profile with a large-room limit fixes a scale. The proof covers a massless background with a hidden massive system and certain restrictions on observable operations.
* [The tower](Tower.md) challenges the argument. A discrete change of scale can permute infinitely many types. The proposed field construction includes the assumptions needed for local compactness and its unusual short-distance behavior. A fixed class still detectable as the apparatus shrinks rules out this mechanism. This technical construction deserves independent review.

## 3 · A test on numbers from gauge theory

[Two missing entries](Flux.md) applies the addition rule to a different physical quantity, the cost per unit length of a flux tube. The source is a published lattice simulation. Under an additional assumption that successive areas contribute independently to a cyclic register, two stronger inequalities follow. They give conditional lower bounds for the missing five- and six-charge tensions in the SU(12) row. [Move the point](index.html) to see which assumptions fail first.

[Hidden memory](Memory.md) shows why agreement of all long-interval rates would still be insufficient. A reversible process with hidden states can reproduce the whole list. Compare an interval with twice that interval to test the visible dynamics. [Three readings](States.md) go further. In an explicit six-position example, the preceding and following readings require at least three classical states behind each visible value. A construction attains the bound. This is a statement about the information required for prediction in a specified stochastic process.

## 4 · What would change the conclusion?

The work narrows the problem of selection. Thresholds alone cannot select the particles or interactions even given exact spacetime symmetry, a complete list of symmetry classes and arbitrarily accurate records of the support. The next constraint must address the **weights, dynamics or physical production of records**. The common stress tensor example makes this concrete. Can the same material build the reference, operate the detector and keep the record with the time, energy and locality constraints included in the model?

This package does not derive the quantum vacuum or frame assumptions from boundedness, select a unique matter spectrum, or demonstrate gravitational closure. [Checks](Checks.md) distinguishes 56 Lean declarations, seven numerical programs, the written arguments and the external lattice data.
