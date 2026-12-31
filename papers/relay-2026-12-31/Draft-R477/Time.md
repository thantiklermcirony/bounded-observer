# If nobody knows the tick

**R477 · [Guide](README.md) · [Static comparison](Main.md) · [Gap and channel check](dephase.py) · [Selected algebra](Time.lean)**

## 1. The experiment

Keep the same apparatus with reference label $+$ and unknown source $\sigma=\pm1$. The carrier starts at vertex zero in route $v$. Read **only** the two displays after one unknown time, chosen uniformly from $N$ consecutive integer ticks starting anywhere. Use equal priors on the source, independent of time. There is no copy of the clock, no timed intervention and no second sample. The preparation is independent of the source.

**Theorem.** The infinite-window limit of the reduced channel on the two displays is identical for the two sources. For each finite $N$ any joint decision from these displays has success at most

```math
 \min\{1,\ 1/2+220/N\}.
```

The result allows an arbitrary initial display state and a passive ancillary system with no information about the time or source. The launch spin can be included in the preparation and is discarded with the carrier. The same limit holds after swapping the reference convention.

## 2. What survives the time average?

In the simultaneous $X_a,X_b$ basis the displays control four independent carrier evolutions. Write $U_{AB}$ for the corresponding step. For a fixed launch spin write $u_{AB}(t)$ for the conditional carrier vector. The display matrix element with indices $AB,A'B'$ is multiplied by the overlap $\langle u_{A'B'}(t),u_{AB}(t)\rangle$. With different input spin indices on the two sides, use the corresponding two launches. This suffices by linearity, including for entangled inputs.

**Different flip parities.** When $AB\ne A'B'$ the two lists of phases in [the spectrum](Main.md) are disjoint for a fixed source. Every cross term oscillates with a nontrivial phase ratio, so its uniform average tends to zero. Each individual sign read is therefore eventually unbiased for ready $++$ in the sign basis.

**Same index.** For identical flip labels the overlap is just that of the input spin states. This follows from unitarity and is independent of the source.

**Both flips reversed.** Changing $A,B$ to $-A,-B$ conjugates $U_{AB}$ by the vertex sign $Z_z$. The launch has $Z_z=+1$. The remaining cross term is thus a matrix element of $Z_z$ between evolved carrier states for the same $A,B$.

* For $A=-B$ the compressed generator has no hopping. Its functions on the launch remain at vertex zero. The full state has the form $VF+SVG$ where both $F,G$ are supported there before applying $S$. The vertex phase used in this expression is only the known one at zero. Even at finite times this cross term is independent of the source.
* For $A=B$ use $J=X_z$ when the labels agree and $J=\chi X_z$ when they disagree. In each case $J$ commutes with the full step, including the fourth route, and anticommutes with $Z_z$. In the equal case the two $J$ signs have different squared eigenvalues of $L$. In the opposite case they have distinct eigenvalues $\pm\sqrt6-wJ$. In either case their step phases are disjoint on the launched planes. Within a fixed $J$ sign all matrix elements of $Z_z$ vanish. Between opposite signs the time average vanishes by phase separation.

These exhaust the entries. Thus the limiting channel itself is the same, including its action on coherences. This goes beyond a calculation of the two displayed means.

## 3. How quickly can the answer disappear?

For either source there are at most twelve different phase points on the launched subspace. Their minimum chord distance exceeds $1/20$. Indeed [the integer test](dephase.py) checks that within each source list the six distinct cosines lie between zero and $4/5$ and any two differ by more than $1/20$. Points with the same cosine and opposite imaginary parts are farther apart. The two source lists never need to be separated from each other for this argument.

Purify the input, including passive registers if needed. Write its orthogonal phase components as $u_j$ with $`a_j=\|u_j\|`$ and $\sum_j a_j^2=1$. For any distinct pair the modulus of the average phase ratio over the window is at most $2/(N|1-z|)\le40/N$, by summing the geometric series with phase ratio $z$. A different start only changes its prefactor by a unit phase. The trace norm of $|u_i\rangle\langle u_j|$ is $a_i a_j$. The difference between the finite average density and its phase-diagonal part therefore has trace norm at most
$$
 \frac{40}{N}\sum_{i\ne j}a_i a_j
 =\frac{40}{N}\left[(\sum_i a_i)^2-1\right]\le\frac{440}{N}.
$$
A single event probability differs by at most half this norm because the difference is traceless. This holds for events on the displays alone. For the event of answering positive, let $p_+,p_-$ be its two finite probabilities and $p$ the common limiting one. Then $(p_++1-p_-)/2\le1/2+220/N$. At $N=10^6$ this is 0.50022.

The bound concerns one hidden uniformly chosen tick. It is not a claim that the displays are close to equilibrium at most known times. In particular, very good readings recur indefinitely.

## 4. What does a late reader see?

For ready $++$ and spin $K_s$ put $x=(8+s\sqrt6)/16$. Only the opposite-flip cross term survives. At $A=-B$ the probability of vertex one is $2/8$ times the squared norm of the $G$ coefficient in [the finite calculation](Finite.md). The latter is $\sin^2(t\theta)/(2(1-x^2))$. Its average uses the mean $1/2$ of the squared sine. Thus the cross multiplier is $y=1-1/[8(1-x^2)]$. Transforming the display state back to the sign basis yields
$$
 \Pr(++)=\Pr(--)=\frac{4+2y}{16}=\frac38-\frac1{64(1-x^2)},
 \qquad \Pr(+-)=\Pr(-+)=\frac12-\Pr(++) .
$$
The two signs remain correlated. Their correlation contains no distinction between the two sources. [The matrix test](dephase.txt) independently reconstructs all sixteen entries with both launch spin indices.

The general use of spectral separation to study time averages has a substantial literature, including [Short and Farrelly](https://arxiv.org/abs/1110.5759). Here the decisive extra fact is the exact equality of two reduced channels after averaging. The proof of that equality uses the symmetries of this device.
