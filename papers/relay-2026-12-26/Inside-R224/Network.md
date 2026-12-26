# Which kinds of matter must agree on a front?

[Guide](README.md) · [Signal lemma](Signal.md) · [Transport by an apparatus](Relay.md) · [A classical comparison](Current.md)

There is a way to join the sectors **before** identifying a mass, an interaction law or a Lorentz metric. The argument needs neither collision comparisons nor homogeneity. A frequency restriction in one sector and a signal restriction in another can give a directional inclusion. A return path turns inclusions into equalities.

## 1 · An arrow is a physical requirement

Use a common dual pairing between frequencies and displacements in dimension $n\ge3$. A sector $A$ specifies a closed pointed solid convex cone $D_A$ of forward displacements and $K_A=D_A^\vee$ of frequencies. Different sectors can have completely different shapes. A common laboratory time $\tau$ is strictly positive on every nonzero forward direction. Equivalently $\tau$ lies inside all the frequency cones.

Draw $A\to B$ if there is **one nonzero** distribution $F$ satisfying both

```math
 \mathrm{supp}\,\widehat F\subset K_A\cup(-K_A),\qquad
 \mathrm{supp}\,F\subset\big(D_B\cup(-D_B)\big)+B_R ,
```

where $\widehat F$ is a tempered measure and $B_R$ is any fixed finite ball. Use any norm. The radius may differ for each arrow. This covers compact source and detector size in translation coordinates. A response between different probes may be signed or complex. No common scalar species or common nonzero amplitude scale is required. Generic interaction, classical correlation and approximate silence at finite detection precision do not by themselves certify an arrow.

**Result.** Each arrow implies $D_A\subseteq D_B$. Consequently mutually reachable sectors have exactly one cone. Different signals may establish the different links. There is no requirement of a single signal visible to all the observers.

## 2 · Proof

Take an interior $v\in D_A$. If it lies outside $D_B\cup(-D_B)$ then there is a $y$ strictly positive on $`D_B\setminus\{0\}`$ with $y\cdot v=0$. Indeed, separation of $v$ and $-v$ from $D_B$ gives two elements of $K_B$ with opposite strict signs on $v$. Move them slightly into the interior, then take their unique zero-sign convex combination.

In the hyperplane $\ker y$ choose $w$ independent of $v$. This is precisely where dimension at least three enters. On that plane of two directions, the only intersection with $D_B\cup(-D_B)$ is zero. Compactness on the unit circle therefore gives a uniform positive lower bound for the distance of its unit directions from that closed union. The line $Lw+\mathbb R v$ stays at distance at least $cL$ from the union for $L>0$, with $c>0$, by homogeneity and independence. Enlarge $L$ until a whole open tube about the line avoids even the thickened support.

By the [signal lemma](Signal.md), $\widehat F$ must then be supported on $v^\perp$. But $v$ is interior to $D_A$, so only the origin survives. A measure concentrated there gives a constant response, ruled out by the tube. Therefore every such $v$ belongs to $D_B\cup(-D_B)$. Common time excludes the negative choice. Pass to the closure. Transitivity of inclusion proves the network result.

## 3 · One probe determines its own cone

Take a self-arrow with **exact** support $R=0$. Split the nonzero frequency support into its two oriented parts and reflect the negative one forward. Let $K_F$ be their closed convex conic hull. Likewise let $D_F$ be the closed convex conic hull of the oriented displacement support. Then

$$
 K_F=K_A,\qquad D_F=D_A .
$$

For the first equality, if $K_F$ is smaller, a separating vector has negative pairing on a missed point of $K_A$ and nonnegative pairing on $K_F$. Perturb towards an interior point of $D_A$ to keep the strict negative sign and make it strictly positive on nonzero $K_F$. This yields a strict enlargement of the available dual directions. To use section 2 even if $K_F$ has smaller dimension, replace $K_A$ by its intersection with the new nonnegative half-space, retaining all the oriented frequencies. This intersection is pointed and solid since there is a nonzero oriented frequency with strict positive pairing and the original cone is solid. Its dual strictly contains $D_A$. In applying the line argument the new dual need not share the time convention. Its connected interior contains the old interior, so the sign cannot switch between the disjoint nonzero future and past components. This contradicts section 2.

For the second equality, if $D_F$ is smaller than $D_A$, enlarge it within $D_A$ to a proper solid subcone using a separating half-space, perturbed towards a strictly positive functional as above. There is nonzero displacement support. A distribution supported only at zero would have a polynomial Fourier transform and could not vanish on the open exterior of the two frequency cones unless zero. Apply section 2 with this narrower signal cone. Again the inclusion is impossible.

This is about **closed convex hulls of directions**. A response can vanish at many points inside either hull. In particular an observer cannot infer a whole cone directly from a few sample directions. The proof does imply uniqueness of the compatible cone for a nonzero exact response. Section 2 gives the same uniqueness for any two candidate cones each satisfying both tests with finite thickness, without having to assign a unique sign to short displacements inside the thickness.

## 4 · What travels around the loop

If just one sector in a mutually reachable group has the comparisons and stability of [Relay](Relay.md), the others inherit its cone. For another sector with its own exact local two-point function and positive spectrum in that cone, [Visibility](Visibility.md) gives the same mass-shell geometry for isolated timelike spectral boundaries. It does not determine which masses carry weight, the field amplitudes, or the forces. If you have only a one-way chain, a larger front downstream is possible. The standard free massive scalar with unit limiting speed fits a downstream speed bound of two as well. A reverse arrow requiring the larger stability cone in displacement space and the smaller signal cone would be impossible.

**The open construction problem** is to show how a pair of clocks, sources and receivers made of the matter in question supplies these arrows. In particular a thermal detector, a spatially filtered nonlocal probe, or a source with a small but infinite tail may fail one of the assumptions. A shared record is useful here only to the extent that its actual frequency and response properties can be demonstrated.

## 5 · An arrow can survive nonzero tails

For the **inclusion and cycle results** one can even weaken the exact signal condition on each arrow. Keep the exact frequency restriction. For every compact smooth test $\phi$, require the regularized response $`g=F*\phi`$ to decay exponentially in each closed angular region separated from $D_B\cup(-D_B)$. The constants may depend on the test and the region. For example a polynomial times exponential decay in distance from that union suffices. No frequency gap is required.

If the inclusion failed, choose the plane $P=\mathrm{span}(v,w)$ from section 2. Its unit directions are compact and separated from both cones. Thus $g(sv+tw)$ decays exponentially in $\sqrt{s^2+t^2}$. Its two-dimensional Fourier transform is real analytic by absolute convergence at small imaginary frequencies. On the other hand the smearing gives a finite frequency measure, and the transform on the plane is its pushforward by

$$
 y\longmapsto(\xi,\eta)=(y\cdot v,y\cdot w).
$$

Because $v$ is interior to $D_A$, $|\xi|$ bounds a positive multiple of $|y|$ on both allowed frequency cones. Hence $|\eta|\le C|\xi|$ and a whole open wedge of plane frequencies is missing. The analytic transform must vanish everywhere. In particular $`(F*\phi)(0)=0`$ for every test, contradicting $F\ne0$.

The two directions are important. Along one line a low-frequency gap would be useful. On this plane the missing wedge takes its place. Fixed compact detector size and exactly silent exteriors are special cases. This extension concerns the *comparison* of two candidate cones. It does not prove that exponentially small tails at the boundary of a single cone suffice for the Lorentz classification in [Matter](Matter.md) or the polynomial identity in [Visibility](Visibility.md).

The rate assumption does work. Choose a smooth nonzero positive spectral bump inside a compact ball strictly within $K_A$, disjoint from its negative. Subtract its reflection. Its inverse transform is a nonzero Schwartz response, decaying faster than every inverse power in **every** direction, even for a completely unrelated proposed $D_B$. Thus even all power-law upper bounds cannot replace the exponential premise under these stripped-down assumptions.
