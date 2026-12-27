# Can arrival counts tell whether a label took the same route?

**R265 · A finite test of transport on a line and a ring**

[Guide](README.md) · [Arrival checks](ports.py) · [Ring checks](wind.py) · [Stability](Stability.md) · [Clock test](Clock.md)

## 1 · Calibrate one port

We assume a line, integer ticks and independent walkers until first contact. At each point allow a general unitary on a right and left direction, each with a label space of the same known dimension $d_i$. Its outputs shift one link right or left. The local unitary can depend on the site, time and species. The tag is an ideal first-contact detector with full retention of both labels. Unobserved labels are traced over when counting tags. There are no extra unmodelled registers.

Start at sites $x,x+2$. Prepare the first direction as $C_a^\dagger|R\rangle$, the second as $C_b^\dagger|L\rangle$ using the [reference coins](Clock.md). Use independent maximally mixed labels. If the probability of contact one tick later is one, each walker must take the designated output with probability one. The average leakage is the squared Frobenius norm of the unwanted block divided by its dimension. Thus this block vanishes. A square isometry on the occupied branch is onto. Unitarity then forces the opposite off-diagonal block to vanish as well.

Consequently in the reference basis each local update has the form

$$
\mathrm{diag}(A_{x,t},B_{x,t})(C_a\otimes I)
$$

for species one and likewise with $F,D,C_b$ for species two. The letters denote unitary label updates on the right and left links respectively. Repeating at the relevant launch points covers both species. The bright test needs a calibrated efficiency and full support of the available label states. A permanently inaccessible subspace is outside its scope.

There is a finite-error version. A bright probability at least $1-\zeta$ bounds the normalized leakage of each species by $\zeta$. The two off-diagonal blocks have equal squared Frobenius norms by the row and column identities. Approximating each diagonal block by its unitary polar factor costs at most the corresponding leakage in squared Frobenius norm, since $(1-\sigma)^2\le1-\sigma^2$ for singular values in $[0,1]$. Thus the full update in dimension $2d_i$ is within $2\sqrt{d_i\zeta}$ in operator norm of this form. The tests below take exact calibration unless stated.

## 2 · A third-tick dark output

A diamond consists of two successive steps right then left or left then right. For species one put

```math
U=B_{x+1,t+1} A_{x,t},\quad W=A_{x-1,t+1} B_{x,t},\qquad
\Delta_1^2=\|U-W\|_F^2/d_1 .
```

Define $\Delta_2$ with species two's links at its own starting point. A change of label basis at every vertex multiplies both routes by the same unitary on each side. Thus $\Delta_i$ is invariant. The measurement sees the real part of the relative unitary trace. It distinguishes $U=-W$ from $U=W$, although the two routes separately act identically as channels on density matrices.

Start at $x,x+4$. Put $s=\sqrt{1-a^2}, u=\sqrt{1-b^2}$. Choose product directions with postcoin amplitudes $(a,-s)$ and $(u,b)$ in right-left order, and maximally mixed independent labels. Still remove every earlier contact. On the third tick exactly two right-left tags are possible on the line.

* At $x+1$ the second walker goes $LLL$ with scalar amplitude $b^3$. The first goes $RLR$ or $LRR$ with scalar amplitudes $as^2$ and $-as^2$. Both histories reach this tag without a previous meeting. The third link is common after the two routes merge. A third possible free path $RRL$ has already met and is absent.
* At $x+3$ exchange the roles. The first goes $RRR$ while the second goes $LRL$ or $RLL$ with opposite scalar amplitudes.

The unconditional probabilities per launch are therefore

$$
P_{x+1}=a^2(1-a^2)^2 b^6 \Delta_1^2,\qquad
P_{x+3}=b^2(1-b^2)^2 a^6 \Delta_2^2 .
$$

All coefficients are strictly positive. A zero count probability on both outputs certifies equality of the routes as unitaries. The sum alone suffices for the zero test. At equal coin parameters with $a^2=b^2=y$, each coefficient is $y^4(1-y)^2$. Its maximum $16/729$ is attained at $y=2/3$. Anticommuting Pauli links on the first walker give $\Delta_1^2=4$ and probability $64/729$ in the first dark output. The other walker can be plain.

For fixed point launches, ticks one and two have at most one surviving path pair for a specified arrival site, time and incoming directions. The squared effect cannot see link phases or label rotations then. Hence three is the earliest tick for this arrival-only comparison. At two ticks the [clock test](Clock.md) already works because it also inspects a label.

## 3 · What follows on the line

Suppose the bright and dark tests hold exactly at every required vertex. Any two histories for one walker with the same origin, endpoint and tick count have the same number of right and left steps. They are related by adjacent interchanges. Every interchange preserves transport by the tested diamond identity. The intermediate reordered paths need only exist in the one-body link network. They need not themselves survive the two-body detection protocol.

It follows that every contributing amplitude to a given first tag carries a common product unitary on the labels. The scalar amplitudes sum just as for the reference motion. For any single pair of origin sites, **every** arrival effect, including for entangled coins and labels, is the reference effect tensored with the label identity. For labels prepared independently of the directions, knowledge of the tag and of the endpoint unitaries permits perfect recovery on a hit. The arrival counts cannot determine those unitaries.

Conversely, agreement of all these arrival effects with the reference includes the bright and dark experiments. Within this architecture the two local conditions are thus necessary and sufficient for all point-launch traffic. This statement is local in calibration, not a finite count of tests for an infinite inhomogeneous network. A homogeneous rule needs only the translated representatives. Finite windows must include the outgoing links used by the tests. A finite ring needs one more condition.

For deviations, $`\|U-W\|_{\rm op}\le\sqrt{d_i}\Delta_i`$. Combining with [the stability estimate](Stability.md) gives an explicit horizon bound. A single dark probability of zero is an ideal limit. With no observed clicks in $n$ independent trials at one setting, the one-sided $1-\alpha$ upper confidence limit on its probability is $1-\alpha^{1/n}$. This assumes a known opportunity count, ideal detection and exact preparations. Repeated locations require simultaneous coverage. A null observation in a finite sample never proves exact flatness.

## 4 · A loop that passes every local test

Take an even ring of $N=2M$ sites with $M\ge3$. Retain separate orthogonal records for the two inward orientations. Use one-step and third-tick tests as above with only the indicated orientation. For an initial separation of four, the other orientation can now also meet on a short ring. It remains a distinct channel.

Lift the locally flat network to the integer line. On each spacetime parity class choose a frame $G(x,t)$ such that transport from a vertex to its neighbour equals the target frame times the inverse source frame. To construct it, choose one frame on the initial row, then recursively impose

$$
G(x+2,0)=B_{x+2,0}^{-1}A_{x,0}G(x,0).
$$

This gives consistent frames on the next row from either predecessor. The same relation on that row follows from the diamond identity on the previous row. Continue by induction. Translating the frames by $N$ gives another solution with identical periodic links. Their right quotient is constant on the connected parity class, so

$$
G(x+N,t)=G(x,t)H .
$$

Write $H_1,H_2$ for the two species. Changing the initial basis conjugates $H$, the winding unitary. Point launches with even separation share a parity class. Test both parity classes if their networks can differ.

Start the two walkers at $0,2d$ with $`1\le d<M`$. Before first contact the lifted half separation remains strictly between 0 and $M$. A right-left contact is at 0 and a left-right contact is at $M$. Thus for the **same** directed tag, two lift choices differ by an equal whole winding for both walkers. The only relative label operation, up to changes of frame, is a power of $H_1\otimes H_2$.

For a right-left contact write $r,s$ for the right-step counts of the two walkers. Then $r=s+d$. A different lift increases both counts by at least $M$ after placing them in order. Thus at least $M+d$ ticks are needed. For the other orientation reflection gives $M+(M-d)$. The earliest possible winding comparison over all allowed starting distances is therefore **$M+1$ ticks**.

## 5 · A test attaining that time

Take $d=1$. At tick $M+1$, site $M+1$ modulo $2M$, examine the right-left port. Both walkers first moved together either left for $M$ ticks or right for $M$ ticks. They then moved inward. These are the only two surviving histories for this directed tag. The count constraints force the right counts to be $(1,0)$ or $(M+1,M)$, and the final directions fix the last move.

Let $h=a\sqrt{1-b^2}$ and $k=b\sqrt{1-a^2}$. Use identical postcoin amplitudes $(\sqrt{k/(h+k)},\sqrt{h/(h+k)})$ on both walkers. The two route amplitudes are opposite, of modulus $(ab)^{M-1}hk/(h+k)$. As at a local dark port the probability is

```math
P_{\rm loop}=(ab)^{2M-2}\left(\frac{hk}{h+k}\right)^2
\frac{\|H_1\otimes H_2-I\|_F^2}{d_1d_2}.
```

A vanishing probability is equivalent to $H_1\otimes H_2=I$. This suffices for agreement of every point-launch arrival probability because all paired lift ambiguities cancel. It does **not** determine the separate winding phases. Precisely the pairs $H_1=e^{i\phi}I$, $H_2=e^{-i\phi}I$ remain invisible. A third species tested against both others restricts the common ambiguity to a shared sign, since $ab=bc=ca=1$ for the three scalar phases. Single-carrier interference can remove ambiguities outside this measurement class. This argument supplies no particle statistics.

For equal coin squares $y$, the coefficient is $y^{N-1}(1-y)/4$. Differentiation gives the maximum at $y=1-1/N$. One negative sign against an identity then produces probability $(1-1/N)^{N-1}/N$, asymptotic to $1/(eN)$. The tuning changes with the ring size. At a fixed interior coin the same earliest tag is exponentially weak. This distinguishes the first possible signal from one that can be read economically.

## Scope and precedents

[The local walk tests](ports.txt) use 32 random pairs and [the ring calculation](wind.txt) checks 1,484 earlier arrival effects, seven unequal-coin winding examples and two invisible-phase controls. They use direct propagation of all source columns. The complete symmetry statement assumes arbitrary preparations at specified points, perfect first-contact removal and ideal orientation tags. Coherent superpositions of distinct launch positions, access to return phases, alternative topology or actual crossings extend the apparatus.

The connection to gauge transport uses established ideas. [Arnault et al.](https://arxiv.org/pdf/1605.01605#page=2) develop non-Abelian discrete gauge walks. [Cedzich et al.](https://arxiv.org/pdf/1808.10850#page=3) treat link transport, loops and external fields. [Yang et al.](https://arxiv.org/abs/1906.03369) study non-Abelian optical interference. R222 studied loop consistency with direct access to laboratory ports. Here the restricted apparatus can inspect only a first meeting. The claims to audit are the short destructive-interference test, its converse and the exact ambiguity remaining on the ring. No claim of experimental confirmation or priority is implied.
