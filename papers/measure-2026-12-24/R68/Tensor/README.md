# When does geometry remember a journey?

**R68 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Clocks](../Meeting/README.md) · [Return threshold](../Return/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Tensor.lean) · [Compiler](Lean-log.txt)

Imagine that the only thing we retained of a trip was how differently the world expanded along different directions. Could we recover where the travellers went?

**In a homogeneous universe with one known pair of cold streams, yes.** Two independent pairs also work. With three independent directions, one scalar combination disappears from the shear. We construct two source arrangements with identical spacetime metrics for their entire futures. All tagged partners in one arrangement reunite once. None in the other ever reunites after launch. The distinction survives an appreciable tolerance in position.

## 1. What an observer has to know

Take a Bianchi I spacetime in the proper time of the homogeneous normals with spatial metric $g_{ij}(t)$ on a fixed translation space modulo a lattice. Allow off-diagonal entries. Choose a time-independent basis of translations, with fundamental coordinate cell volume $C$. Set $8\pi G_{\rm N}=c=1$. Write

```math
 V=\sqrt{\det g},\qquad K=\tfrac12g^{-1}\dot g,\qquad
 \Theta=\mathrm{tr}\,K,\qquad \Sigma=K-\tfrac13\Theta I .
```

Here $K$ is the expansion tensor. Elsewhere we also use the letter for an internal curvature. The spatial Ricci components in mixed form are $\dot K+\Theta K$. In fact the only nonzero connection types are $`\Gamma^i{}_{0j}=K^i{}_j`$ and $`\Gamma^0{}_{ij}=(gK)_{ij}`$. Raising the index after computing the derivative of $gK$ cancels the quadratic terms. The trace-free spatial Einstein equation therefore gives

```math
 \partial_t(V\Sigma)=V\,T_{\rm spatial}^{\circ},\qquad
 B^{\circ}=B-\tfrac13(\mathrm{tr}\,B)I .
```

A cosmological constant or any isotropic stress drops out of this identity although it can change the trajectory. For context on homogeneous kinetic matter see [Heinzle and Uggla](https://arxiv.org/abs/gr-qc/0512031). The following specializes the source to discrete momenta with continuous spatial density.

In each pair of streams there are $N$ members of each kind per cell in the continuum normalization, with constant opposite spatial covectors $p,-p$. The velocity of a particle with mass $m$ is $g^{-1}p/\sqrt{m^2+p^\top g^{-1}p}$. Let $d$ be the change in relative position on the translation space, retaining all windings. The flux of momentum gives $`T^i{}_j=N\dot d^i p_j/(CV)`$. Summing all pairs yields the endpoint identity

```math
 \boxed{\quad [CV\Sigma]_{0}^{t}=\sum_\alpha N_\alpha
            (d_\alpha\otimes p_\alpha)^\circ .\quad}
```

Use consistent translation labels at launch and readout. The cell's physical volume is $CV$. The formula transforms by conjugation under constant changes of basis. It needs no extra inner product identifying vectors and covectors. It presupposes spatial homogeneity, Einstein dynamics, the preferred congruence of homogeneous slices and known constituents. For intervals with changes of momentum one must add each segment separately. Unaccounted anisotropic stress contributes its own integral.

## 2. Recovering displacements

With one pair divide the left side by its population and call the result $M$. Choose any vector $w$ such that $p(w)=1$. Then $Mw=d-p(d)w/3$ and $p(Mw)=2p(d)/3$. Thus

```math
 \boxed{\ d=Mw+\tfrac12 p(Mw)\,w\ } .
```

This determines the entire vector even if its direction has turned in a shearing space. Once the lattice and launch positions are given, a nonzero lattice displacement of initially colocated partners certifies a winding reunion. The formula concerns endpoints. Counting all intermediate meetings can require the trajectory.

For two independent known covectors $p,q$, absorb each population into its displacement and use the undivided left side as $M$. It has the form $D\otimes p+E\otimes q-cI$. A nonzero vector $v$ killed by both gives $Mv=-cv$, fixing $c$. Applying $M+cI$ to any dual vectors for $p,q$ returns $D,E$. Divide by their respective populations. Uncertain directions nearly parallel to each other can make this inference unstable because the dual vectors can be large.

With three independent covectors, add a common scalar multiple of each corresponding dual vector to each weighted displacement. The unprojected sum changes by that scalar times the identity. Conversely, that is the entire kernel because the dual basis determines every column. This is an algebraic information loss in the endpoint formula. If all momenta and the full metric history are known, the geodesics themselves give the answer.

## 3. The same geometry and different encounters

Take the same cubic three-torus of period $L$ in both examples. Start isotropic expansion with unit scale, no other matter and zero cosmological constant. Use three equally populated pairs, the masses $\mu,2\mu$ and opposite momenta of magnitude $\mu$ within each pair. Let all crossings be transparent. Continuous homogeneous number densities give exact smooth stress. Pairing is fixed by common initial position within each pair of streams.

Choose the standard coordinate directions in the first world. In the second choose the rows of

```math
 O=\tfrac13\begin{pmatrix}
 1&2&2\\ 2&1&-2\\ -2&2&-1
 \end{pmatrix}.
```

In both cases the three outer products of unit directions sum to the identity. Total momentum vanishes and at every scale the same density and isotropic pressure result. Uniqueness of the homogeneous evolution gives identical metrics, including the expansion history. The rotation fails to preserve the cubic lattice. The shortest positive lattice winding along any row of $O$ has length $3L$, since the row includes a component of magnitude $1/3$. The standard directions need only $L$.

To see that expansion can place the available travel strictly between the two, choose $\delta=\rho_0 L^2=20$ with $\rho_0$ the **total** initial density of all six streams. Put $e_0=\sqrt2+\sqrt5$. In scaled time $r=\sqrt{\rho_0}t$ the isotropic Friedmann equation reads
$$
 da/dr=\sqrt{\mathcal E(a)/(3a)},\quad
 \mathcal E(a)=(\sqrt{1+a^{-2}}+\sqrt{4+a^{-2}})/e_0 .
$$
The relative speed in coordinates is $a^{-2}(1/\sqrt{1+a^{-2}}+1/\sqrt{4+a^{-2}})$. With $u=a^{-1/2}$ the total relative displacement in units of $L$ is

```math
 \frac{2\sqrt3}{\sqrt{20}}\int_0^1
  (1/f+1/g)\sqrt{e_0/(f+g)}\,du,\qquad
 f=\sqrt{1+u^4},\quad g=\sqrt{4+u^4}.
```

The integrand decreases. Left and right sums on 512 intervals give **between 1.1860 and 1.1868**. Hence each aligned pair meets once after launch. Along a rotated row, a point at distance $sL$ has squared distance in units of $L^2$ to any unit lattice vector at least $s^2+1-4s/3\ge5/9$. Longer vectors lie at least $(\sqrt2-1.2)L>L/5$ away. This tolerance concerns nonzero windings. Both pairs are arbitrarily close just after launch.

The spacetime by itself leaves the orientation of the beams unobserved. A local directional momentum measurement would distinguish these cases. No different predictions for the same fully specified initial data are asserted. In this comparison the crossings are transparent forever. The [physical pointer](../Record/README.md) changes outgoing momenta and belongs to a separate experiment.

## 4. Checks and the inference for bounded observers

The Lean file proves reconstruction, the invisible direction and separation inequalities. The calculation checks the rotation and monotone quadrature, exercises skew bases over the rationals, and independently integrates the non-diagonal Einstein equations with two non-collinear pairs. At 81 slices the reconstructed relative positions agree with the integrated geodesics within $10^{-9}$ in the chosen units. This last comparison uses floating point.

A physical record can lose information even with perfect precision. Here the loss has an explicit kernel, a physical pair of examples and an observation that resolves the ambiguity. The issue survives in a space with locally Euclidean spatial sections. It arises from which directional information the record retains.
