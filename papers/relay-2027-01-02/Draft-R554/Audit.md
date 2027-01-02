# What the two readouts certify

Rows index readout A and columns index B. Throughout, the route laws have A-first probabilities $9/16,1/16$ and B-first probabilities $15/16,7/16$, in route order $P,Q$.

## A direct certificate for the sharp value

For any coupling of the two readouts, write $F=\sum_{ij}\sqrt{P_{ij}Q_{ij}}$. Consider

```math
C=\begin{pmatrix}1/3&7/3\\1&3\end{pmatrix},\qquad
D=\begin{pmatrix}3&7/3\\1&1/3\end{pmatrix}.
```

Each matrix is a sum of a row term and a column term, so $\tfrac12\sum(C_{ij}P_{ij}+D_{ij}Q_{ij})$ is fixed by the marginals. Evaluate it on

```math
16P_*=\begin{pmatrix}9&0\\6&1\end{pmatrix},\qquad
16Q_*=\begin{pmatrix}1&0\\6&9\end{pmatrix}
```

to get $3/4$. The cellwise arithmetic–geometric mean inequality bounds $F$ by this constant. In cell $12$ the excess is at least $2(P_{12}+Q_{12})/3$, since both weights are $7/3$. Thus if $J=\sum R_{ij}(1,1)/2$ and the joint score law holds,

$$
J\ge \frac{1-F}{2}\ge\frac18+\frac{P_{12}+Q_{12}}3.
$$

Equality at $1/8$ forces the two displayed tables by the fixed margins. It also requires every $c_{ij}=\sqrt{P_{ij}Q_{ij}}$. These coefficients are feasible with $2R_{ij}=(x\sqrt{P_{ij}}-y\sqrt{Q_{ij}})^2$ and the complementary plus-square output. The bound on $c$ is one-sided. For positive $P,Q$, test at $x=\sqrt Q,y=\sqrt P$. If either weight vanishes, take an extreme ratio of the inputs. Positivity on the positive quadrant alone allows arbitrarily negative $c$.

## A common record and two quadratic marginal responses do not suffice

Here is a lossless abstract scoring model that removes only the requirement of a fixed quadratic response **within each joint cell**. Its record totals remain fixed at $T=x^2P+y^2Q$, where

```math
16P=\begin{pmatrix}8&1\\7&0\end{pmatrix},\qquad
16Q=\begin{pmatrix}0&1\\7&8\end{pmatrix}.
```

Set $s=x^2+y^2,\ a=(3x-y)^2,\ b=(x-3y)^2,\ t=16s-2(3+\sqrt{105})xy$. For every $x,y\ge0$, define

```math
32R=\begin{pmatrix}
(a-b)_+&\min(a,b)\\
t-\max(a,b)&(b-a)_+
\end{pmatrix},\qquad S=T-R .
```

Here $w_+=\max(w,0)$. The first row sum and second column sum of $32R$ are $a,b$, and the total is $t$. The other two marginal scores in these units are $t-a=(\sqrt7x-\sqrt{15}y)^2$ and $t-b=(\sqrt{15}x-\sqrt7y)^2$. Both readouts therefore attain their separate maximal cross terms for every input. Each joint cell obeys the single-route half split $R=T/2$ on both axes.

To verify $0\le R\le T$, suppose $x\ge y$. Then $a-b=8(x^2-y^2)$, the upper right entry $b\le2s$ since $b-2s=(y-x)(7y+x)$, and $0\le t-a\le7x^2+15y^2\le11s\le14s$. The bottom right is zero. Swapping $x,y$ exchanges the diagonal entries, proving the other case. Hence both outputs are nonnegative, and they sum to the same protected record totals at every input.

At balance this yields

$$
J=\frac{13-\sqrt{105}}{32}\simeq0.08603<\frac18 .
$$

The diagonal entries have a kink at $x=y$. The construction tests logical necessity and makes no claim of realizability by a fixed linear interferometer.

## Physical and mathematical scope

The proof needs neither a pure state nor full coherence. The fixed joint quadratic dependence on the input amplitudes is a substantive premise. Full constructive alignment of the two record-conditioned amplitudes at the complementary port is one way to attain equality. An incoherent mixture with $c=0$ gives $J=1/2$. Losslessness of a complementary port is unnecessary for the lower bound once the stated diagonal coefficients and normalized route laws are calibrated. Arbitrary attenuation of the measured output changes those coefficients, and postselection changes the denominator. A no-click outcome in the marker record alone is a different issue from loss in the measured port.

The binary convex hull and the construction of a joint experiment by garbling a dominating experiment are established results. See [Bertschinger and Rauh, Proposition 16](https://arxiv.org/abs/1401.3146) and [de Oliveira, Ishii and Lin, Lemmas 1–2 and Appendix A.1](https://doi.org/10.1093/restud/rdag117). Applying Cauchy–Schwarz to each output of a common stochastic map shows that affinity cannot decrease under garbling. This gives the stated joint maximum for finite classical readouts. For physical context, [Englert's two-way visibility tradeoff](https://doi.org/10.1103/PhysRevLett.77.2154) uses which-way distinguishability. Its general duality relation should be distinguished from this calculation for prescribed classical marginals.
