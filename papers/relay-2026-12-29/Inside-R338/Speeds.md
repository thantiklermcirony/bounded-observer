# When the return test also prices a lost message

**Daniel John Murray · Bounded Observer · R338 · Finite network and its leading response**

[Guide](README.md) · [What a meter does](Currents.md) · [Optimal encoding](Optimal.md) · [Network calculation](current.py) · [Results](current.txt)

A periodic network has two kinds of slow waves. Under the assumptions below, a reader can use **two return probabilities** to find the best possible guarantee for a message carried through any unknown sequence of changes of direction within a given budget. The link works because this particular network has two active directions and a specific coupling. [Memory](Memory.md) shows why spectra alone can be misleading in three directions.

## 1. The four amplitudes

Use the R336 model of a connected, oriented triangulated torus, including its periodic continuation. There is a complex amplitude at every vertex, edge and face. Let $B$ be the oriented edge gradient on vertices, $D$ the coherently oriented face boundary matrix, $B^tD=0$. Use positive diagonal $C,M,N$ on edges, vertices and faces. The signal generator is off diagonal between the vertex and face group and the edge group, with lower block $[X,Y]$ and adjoint upper block, where

$$
X=C^{1/2}BM^{-1/2},\qquad Y=C^{-1/2}DN^{-1/2}.
$$

This is the reciprocal incidence form. It can also be obtained from cancellation and a vertex zero mode as in R336. Here it is a premise. Set $`M_0=\mathrm{Tr}\,M`$, $`N_0=\mathrm{Tr}\,N`$. The two constant modes on the first group are the normalized square roots of the vertex and face weights. The columns of $X,Y$ are orthogonal and each has rank one below its column count by connectivity. Euler's identity leaves two independent edge zero modes.

Choose oriented periodic cuts giving unit periods. Let $W$ be the two columns of edge winding numbers and $`W_*`$ their dual on the crossing edges. Their signed intersection gives $`W^t W_*=\pm J`$ where $J$ is the positive quarter turn. Indeed pairing the primal periods against the crossing dual periods counts intersections of representative cycles, zero for parallel generators and opposite unit signs for the two transverse pairs. Adding a gradient on either side does not change the pairing since $`D^tW=B^tW_*=0`$. Take $H=W+B\varphi$ minimizing the weighted squared edge norm column by column. Then

```math
B^tCH=0,\qquad G=H^t C H>0,\qquad H^t W_*=W^tW_* .
```

The normalized edge pair is $C^{1/2}HG^{-1/2}$. These are period coordinates. No embedding lengths are used. Compare the [earlier network construction](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/docs/relay327/Winding.md) and [Lam, Lo and Yuen on discrete periods](https://arxiv.org/abs/2506.02317).

## 2. A meter couples to these four modes

Give every crossing its signed phase for a common infinitesimal twist $\epsilon\xi$ on the two primitive periods. The link from a vertex head gets the factor $\exp(i\epsilon W_e\xi)$. To keep face cancellation, lift each triangle consistently and multiply each boundary incidence by $\exp(-i\epsilon \ell_{ef}\xi)$ where $\ell_{ef}$ is the integer lift of the edge tail relative to the face. The head lift differs by $W_e$, so both incident edges use the same vertex lift. Summing the differentiated face boundary against the constant face mode yields the difference of the two tail lifts, precisely the dual winding up to orientation. Alternative local phase conventions produce the same compression up to basis changes.

Project the derivative onto the four zero modes. Divide out a common $i$ by rephasing the edge pair and choose the face sign to match $J$. The two columns from the constant modes into the edge pair become

$$
a=G^{-1/2}H^tCW\xi/\sqrt{M_0}=G^{1/2}\xi/\sqrt{M_0},
\qquad d=G^{-1/2}J\xi/\sqrt{N_0}=R J a,
\qquad R=\sqrt{M_0/(N_0\det G)} .
$$

The first identity uses gradient orthogonality. The last uses $SJS^t=(\det S)J$ with $S=G^{1/2}$. Write $a=(x,y)^t$. The effective generator has lower block $(xI+yJ)\mathrm{diag}(1,R)$, zero diagonal blocks and upper block its transpose. Hence the eigenvalues are $\pm |a|,\pm R|a|$. The two linear slopes follow by isolated-subspace perturbation, or by the controlled evolution in [Currents](Currents.md). The ratio agrees with the R336 area calculation. The dimensionless ratio is the same in every direction even on an anisotropic network.

## 3. From two measurements to a worst-case guarantee

For a pulse of duration parameter $\tau$, let $\alpha=|\tau||a|$, $\beta=R\alpha$. Work first with $0<\max(\alpha,\beta)<\pi/4$. Write $C_1=\cos\alpha,C_2=\cos\beta$. The two probabilities of [Return](Return.md) now obey

$$
\sqrt p=(C_1+C_2)/2,\qquad
\sqrt r=C_1^2+C_2^2-1,\qquad
\Delta=\sqrt r-2p+1=(C_1-C_2)^2/2 .
$$

Thus the cosines are $\sqrt p\pm\sqrt{\Delta/2}$. Invert on the short arc. One learns the unordered slopes and their ratio up to exchange. For the aligned pulse and for arbitrary direction changes with the same total first-branch angle budget $\alpha$, [Optimal](Optimal.md) proves the best passive worst-case survival is

```math
F_*=\cos^2((\alpha-\beta)/2),\qquad
\boxed{\Delta=2\sin^2((\alpha+\beta)/2)(1-F_*)}.
```

If the branch label is unknown the budget can equivalently be quoted as the sum of the faster angles. For arbitrary directions in original cut coordinates, calibration of the length $|a|$ needs the quadratic form as well. In this two-coordinate example measurements on two basis directions and their sum determine that form by polarization.

**Example.** With $R=1/2$ and $\alpha=0.6$, the best guaranteed fidelity is about 0.977668. If the speeds match, it is exactly one for every sequence in the effective model. Increasing $\alpha$ can amplify the distinction but changes the regime of the inverse measurement. A known pulse could always be undone by a tuned inverse, which is forbidden by the passive task. The guarantee assumes one fixed writing and reading basis with a tag that can be discarded, and arbitrary logical input including an entangled reference.

## 4. What is actually forced

At $R=1$ the two centered axes give a common two-level action and a protected two-level message. At $R\ne1$ every nonzero direction has four simple energies, excluding such a factor. There is an even stronger obstruction for arbitrary words. In the fixed basis in [Optimal](Optimal.md) the two axes are $cX_1+bX_2,cY_1+bY_2$ with $c=(1+R)/2$, $b=(1-R)/2$. Subscripts denote the two qubits. Successive commutators yield $c^2Z_1+b^2Z_2$ and then cubic coefficients along the first two axes, ignoring common nonzero factors. Since $cb\ne0$ and $c^2\ne b^2$, each qubit's generators separate. Their matrix algebra is full. No nontrivial subspace is invariant under all pulse histories. Even two distinct classical labels cannot remain exactly distinguishable for every unknown history with a fixed reader inside this space. The two sets of reachable states would have to span orthogonal invariant spaces.

This is a statement about the four modes under the specified control family. Other encodings, larger spaces and other histories are different physical demands. [Stability](Stability.md) shows a long-lived message carried by the same kind of waves at unequal speeds under a different evolution. Nature is under no established obligation to optimize this passive task.
