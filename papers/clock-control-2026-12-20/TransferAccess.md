# Dense momenta can miss a whole recoil

[Rest reversals](Reversal.md) · [The internal apparatus](InsideRig.md) · [Four directions](FourWays.md) · [Exact checks](TransferAccess.py) · [Output](TransferAccess.txt)

**[P] Dense access to individual momenta does not imply dense access to balanced collisions.** On a sequence of finite webs, allow *every* local elastic meeting of fewer than $N(N+1)$ particles conserving energy and both momenta. Each accessible rest point has a reversal preserving every such meeting. The velocities are the derivatives of one fixed smooth strictly convex energy with bounded slopes. Yet in the limit a balanced two-body collision fails reversal by $15/16$ of a momentum unit. For these reversals the smallest exact finite failure takes order $N^2$ participants in one meeting.

## 1. The web

Take $N\ge4$, $t=(N+1)/N$, $c_i=(t^i+t^{-i})/2$ and $s_i=(t^i-t^{-i})/2$. Use even $i$ and odd $j$ with $|i|,|j|\le N^2$. One particle carries

$$
 (E,p_x,p_y)=(c_i+c_j,s_i,s_j),\qquad v=(s_i/c_i,s_j/c_j).
$$

These are samples of $E(x,y)=\sqrt{1+x^2}+\sqrt{1+y^2}$ and $v=DE$. In each coordinate the rapidity spacing is $2\log t$ and the range grows without bound, so the samples fill every compact momentum region in the limit. The two axes and this calibration are choices for a rival model. The Hessian is diagonal with positive entries $(1+p^2)^{-3/2}$ in the respective components.

All labels and velocities are rational. Use a finite periodic array with spatial mesh dividing every component displacement in one tick. A flight permutes like modes by their assigned displacements. The graph edges are these finite shifts. No uniform bound on the number of mesh cells per edge is imposed. Use sufficiently many distinguishable lanes for the stated meeting size. At a site allow arbitrary unitary mixing inside each block of equal particle count and total labels. Instructions and reversible copies of the local occupations into blank memory can use stationary registers carrying the same labels in all internal states. Arbitrary incoming modes can meet by starting them one shift upstream. For any finite selection of gates store the controls inside. The full finite matrix monoid with adjoint and unnormalized trace satisfies the [original positivity law for all traveller counts](LawPaths.md). The meeting limit restricts a single physical gate, independently of the number of travellers in that theorem. These are transport rules. Identifying $E$ with a microscopic Hamiltonian generator would be an additional requirement.

## 2. What exact conservation buys

Put $A=N(N+1)$. For a meeting of $`k<A`$ particles on each side, form the incoming minus outgoing Laurent polynomial for twice the energy by replacing $t$ by a variable. If nonzero and nonconstant, its outer coefficients are equal nonzero integers of magnitude at most $k$, since even and odd exponents belong to separate axes. Shift the lowest power to zero. A root $(N+1)/N$ requires the leading coefficient divisible by $N$ and the constant by $N+1$. Their common magnitude would be at least $A$. A nonzero constant cannot vanish either. Thus every coefficient vanishes.

Repeat with twice each momentum. The outer coefficients are now opposite, with the same bound. The energy coefficients give multiplicities at each absolute index, and momenta give the signed differences. **The two separate index multisets are preserved.** Conversely, these multisets suffice. Two particles may exchange their second coordinates, but no other new pair is possible. At a generic pair with both components different, such an exchange stays a finite distance away. Even a long sequence of permitted gates with all auxiliaries returned exactly preserves the multisets.

For a center index $h$ reflect $i\mapsto2h-i$ when the image lies in the grid, and otherwise fix $i$. Do this independently on each axis. These permutations preserve every permitted balance. On compact sets the boundary rule eventually disappears for bounded centers. The limiting map in each component is $`p\mapsto\sinh(2a-\mathrm{arsinh}\,p)`$ for rest rapidity $a$. It fixes the rest momentum and has derivative $-1$ there. The comparison relabels entire preparations. A physical kick would still need an impulse source.

Both $(E,p_x,p_y)$ and $(1,v_x,v_y)$ add across all these meetings. No fixed affine map takes the first to a positive multiple of the second on the limiting shell, even allowing the multiple to vary. Indeed let its output be $(B,C_x,C_y)$ with $C_x=Bv_x$. Hold $x$ fixed and compare coefficients of $y$ and $\sqrt{1+y^2}$. Since $v_x$ varies with $x$, the coefficients of $y$ and $E$ in $B$ vanish. Exchanging axes makes $B$ constant. Taking either coordinate to both infinities shows every bounded affine function of $(E,x,y)$ on this shell is constant, so $C_x=Bv_x$ forces $B=0$. Positivity leaves the transport calibration open.

## 3. The missing meeting and its cost

Take the largest even $m$ with $t^m\le2$. Compare the opposite pair $\pm(m,1)$ with $\pm(0,m+1)$ in index coordinates. Both have zero momentum. Their energy difference $2(c_m+c_1-1-c_{m+1})$ is strictly negative and tends to zero. After reversal at $(m,1)$ their total first momenta differ by

$$
 2s_{2m}(c_m-1)\ \longrightarrow\ 15/16 .
$$

The limiting pairs are $(\pm3/4,0)$ and $(0,\pm3/4)$. An inference from near balances needs a uniform rule controlling their images. The smooth shell also fails [the cubic test](Reversal.md) at $(3/4,0)$, where $Z_{21}=2304/3125$. Its shape can be tested independently of exact collisions.

**An exact finite failure.** Enlarge one gate to $4A+2$ participants. On the first axis change all zero indices to equal numbers at $\pm2$. On the second move $A$ copies of each of $\pm3$ to $\pm1$ with signs retained and leave the other entries at 1. The momentum totals agree. Energy agrees since $2A(c_3-c_1)=(4A+2)(c_2-1)$. Reversal at $(2,1)$ gives a nonzero first-momentum difference $-(4A+2)s_4(c_2-1)$. This proves the scaling for this family. It bounds simultaneous participation only. Neither register size nor precision nor spatial resolution is held fixed. No physical scattering rates are inferred.
