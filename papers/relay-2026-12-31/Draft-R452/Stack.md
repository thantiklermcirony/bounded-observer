# An autonomous source with a record of its own

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Main theorem](Main.md) · [Memory lower bound](Layers.md) · [Interaction lower bound](Band.md) · [Numerical test](source.py) · [Transcript](source.txt)

## 1 · What is built

Use unit duration and $\hbar=1$. A laboratory contains a qubit with phase flip $Z$, a finite memory and any finite passive reference. A reference process evolves by the laboratory Hamiltonian $C$ and applies $Z$ at independent Poisson arrivals of rate $\lambda>0$. We first compare with the process **stopped after its $k$-th flip**, $k\ge1$. Laboratory evolution continues after the last flip. The full law costs at most an additional $`T_k=\Pr\{\mathrm{Pois}(\lambda)>k\}`$ in any event probability by coupling the histories.

In the closed model there is no jump instruction, event list, changing field or supplied intermediate clock. Choose $M\ge2$ integral. One source slot has $d=4M-3$ orthogonal frequency states labelled by integers $|j|\le2(M-1)$. Set $D_j=\pi j/2$. The private space consists of ordered strings of zero to $k$ slots,
$$
 \mathcal B=\bigoplus_{r=0}^k (\mathbb C^d)^{\otimes r},\qquad
 H_B=\bigoplus_{r=0}^k\sum_{i=1}^r D^{(i)}.
$$
The launch is the empty string $\Omega$. Left creation $L(g)$ prepends the vector $g$ to a string shorter than $k$, and kills the top sector. Its adjoint contracts the first slot. Use the single fixed Hamiltonian

```math
 H=C\otimes I+I\otimes H_B+Z\otimes (L(g)+L(g)^*).
```

This is a finite matrix. The ordering in the memory is an assumption. No commutation relations of a physical photon field are claimed.

Use a circle of length four with ordinary Lebesgue measure, represented by $[-2,2)$. Only a finite list of modes is used. Define
$$
 f_M(x)=\left|\frac1M\sum_{j=0}^{M-1}e^{i\pi jx/2}\right|^4,\quad
 c_M=\frac{2M^2+1}{3M^3},\quad h(x)=\frac{f_M(x)}{4c_M}.
$$
Identify mode $j$ with $\frac12 e^{-i\pi jx/2}$. Take $g$ to be the coefficients of $`\sqrt{\lambda}\,h`$ in that basis. Thus $g_s=e^{isD}g$ represents the function $`\sqrt{\lambda}\,h(x-s)`$. Squaring the triangular coefficients of the squared modulus gives the constant coefficient $c_M$ of $f_M$. Hence $h$ is a nonnegative density. On this circle $f_M\le\min(1,(2/(M|x|))^4)$ by the geometric sum and the chord bound for sine. Integrating $|x|f_M$ on either side of $2/M$ gives

```math
 \mu=\int_{-2}^2 |x|h(x)\,dx\le \frac{2}{M^2 c_M}\le\frac3M.
```

Consequently

```math
 \|H_B\|=k\pi(M-1),\qquad
 \|L(g)+L(g)^*\|\le2\|g\|\le 2\sqrt{3\lambda M/8}.
```

The free launch is stationary at energy zero in the displayed convention. It lies **above** the bare source ground by $k\pi(M-1)$. The sign of an energy difference is a physical part of the construction. Shifting $H_B$ by its ground energy gives a nonnegative spectrum and does not change the probabilities. The full Hamiltonian is conserved between interventions. Preparing and measuring the system are outside that accounting.

## 2 · What the source can report

At an endpoint $t\le1$ one may read just the lab. One may also measure the string length and, in each occupied slot, use the position measurement of the finite Fourier subspace in the free interaction picture. Explicitly, for a set of coordinates multiply by its indicator in the circle representation and compress back to the finite subspace. In the original picture conjugate this effect by the free source propagator at $t$. This is a normalized positive operator valued measurement. A finite binning, such as whether any coordinate lies in $[0,T]$, needs only a finite set of effects. Different coordinates need not correspond to orthogonal states. The calibration of the readout and endpoint are supplied.

Compare its coordinates in reverse slot order with the chronological times of the stopped process, putting the latter in $[0,t]$ in the same circle. Allow any measurable terminal lab effect between zero and identity depending on the readout, including an effect testing the order of slots. The error of **any one such joint event probability** is at most
$$
 \boxed{\delta_M(V)=\mu e^{2\lambda}
       (8\lambda+4\lambda V+32\lambda^2).} \tag{1}
$$
One can always cap probability errors at 1. Here $V$ bounds the total operator-norm variation of $`Z_s=U_{\rm lab}(s)^*Z U_{\rm lab}(s)`$ on the interval. For the autonomous lab, $`V\le t\|[C,Z]\|\le t\,\mathrm{width}(C)`$. Subtract the spectral midpoint to obtain the last inequality. A finite sequence of additional laboratory unitaries commuting with $Z$ adds no jumps to $Z_s$. In particular ideal readings of separate pointers can be stored coherently in extra blank registers and examined at the end. These extra observations are supplied tests. No such operation is needed to generate the records.

## 3 · Exact expansion in pairs

Work in the interaction picture for the two free generators. At time $s$ the interaction is $`Z_s\otimes(L(g_s)+L(g_s)^*)`$. Expand the ket and the bra by their time-ordered series. The finite norm gives absolute convergence at every fixed $M$. In a ket term, read its vertices from earliest to latest. Each creation adds one slot and each annihilation must consume the latest remaining creation. A step below zero or above $k$ gives zero. Do the same on the bra. The terminal effect matches equal lengths, with surviving slots matched in the same order on the two sides.

Equivalently arrange the vertices on a contour, first ket in increasing time and then bra in decreasing time. A matching contributes exactly when its chords do not cross and the number of open chords at each cut is at most $k$. Indeed, open the first end of each chord and close it at the second. Noncrossing is precisely last-in-first-out contraction. At the middle cut the surviving chords connect the two branches. Tracing backwards through the bra gives the same rule there. The slot order at the middle cut fixes which positions enter the terminal effect.

For two endpoints at $u,v$ the scalar density of their pairing over its coordinate $x$ is

```math
  \lambda h(x-u)h(x-v)\,dx.
```

For a pair on one branch the coordinate is integrated out. A pair joining the branches carries that coordinate into the test. The branch factors are $-i$ for each ket vertex and $+i$ for each bra vertex. The remaining laboratory matrix element has modulus at most one. A mixed launch is handled by purification.

Here is a symmetric integration rule for the term with $n$ pairs. For each labelled pair integrate its center $x$ on the entire circle with weight $`2\lambda\,dx`$. Draw two independent displacements with density $h$, and assign each endpoint an independent fair branch. Use endpoints $x+\xi,x+\eta$ modulo four. Require both to lie in $[0,t]$, sort on the contour, and apply the matching rules. Divide the product integral by $n!$. This is exact. In the unsorted integral there are $2^n n!$ ways to name and orient the pairs of a sorted matching. The factor per ordered branch choice is $2\lambda/4=\lambda/2$, cancelling the orientation count. The total mass before the factorial after restricting each pair is at most $(2\lambda t)^n$, since even the first endpoint alone gives mass $2\lambda t$. This also bounds the sum of absolute integrals.

## 4 · Collapse to the stopped process

Replace both endpoints of each pair by its own center. Require the center to lie in $[0,t]$. Centers of distinct pairs agree only on a null set. For two coincident vertices on the same branch put them adjacent. Two on opposite branches remain on their respective branches. All cross-branch chords are now nested, and same-branch pairs open and close immediately. The surviving cross-branch pairs, ordered by increasing time, each contribute $`\lambda\,dx`$ and the laboratory operation $Z_x$ on both sides. Each same-branch pair gives $`-\lambda\,dx/2`$ on its branch, with $Z_x^2=I$. Once $k$ cross-branch centers have passed, no further pair can open on either chronological branch.

Group by the $r$ ordered cross-branch centers. Choosing these labels and ordering them cancels their factorial. If $`r<k`$ the other pairs can occur anywhere before $t$. If $r=k$ they must precede the last cross-branch center $x_k$. Summing them with their factorial gives $e^{-\lambda t}$ or $e^{-\lambda x_k}$, respectively. The resulting ordered densities are exactly

```math
 \lambda^r e^{-\lambda t}\quad (0\le r<k),\qquad
 \lambda^k e^{-\lambda x_k}\quad(r=k).
```

These are the densities of the stopped process, including the atom for no events. The exponential waiting law here comes from the contraction series with the chosen localized spectrum. It was not sampled at launch.

## 5 · Cost of the replacement

Compare the real and collapsed integrals on the same marked variables. Put $a=2\lambda$. Use three estimates before summing over $n$.

1. **Interval boundaries.** For fixed displacements, translating the interval indicator on the circle changes its integral in absolute difference by at most twice the absolute displacement. Thus the integral of the absolute difference of the pair inclusion indicators is at most $4\mu$ before the factor $a$. Telescope their products. Each of the other pairs has either real or ideal inclusion mass at most $a$. The cost is at most $4n\mu a^n$.
2. **Overlap.** On common support the centers and endpoints are in $[0,t]$, so no wrap occurs between them. Put $r_i=\max(|\xi_i|,|\eta_i|)$. If $|x_i-x_j|>r_i+r_j$ for each distinct pair, centers retain order and the matching validity and depth are unchanged. A single pair's two vertices may swap on one branch, with no effect on their collapsed product. For each pair of centers the excluded time area is at most $2(r_i+r_j)$, averaging to at most $8\mu$. Use the maximum difference 2 of bounded matrix elements. The cost is at most $16\binom n2\mu a^n$.
3. **Laboratory motion.** On the remaining set, telescope the products of norm-one operators around the same terminal effect. Integrate each endpoint error over its center. For a shift $h_0$, the integral of $`\|Z_{x+h_0}-Z_x\|`$ over centers with both arguments in the interval is at most $|h_0|V$. Each part of the variation can be crossed by a set of centers of length at most $|h_0|$. There are $2n$ endpoints. This costs at most $2n\mu V a^n$. The reported coordinates themselves were never shifted in the comparison. No smoothness of the event test is required.

Divide by $n!$ and sum. Using the exponential sums for $n$ and $n(n-1)$ gives (1). This bound is conservative, especially for large $\lambda$.

## 6 · A limit that must fail

At finite $M$ a launch from the empty string has probability at most $`t^2\|g\|^2`$ of any occupied slot, by comparison with free evolution and the integral equation. The stopped law has probability $1-e^{-\lambda t}$. They cannot agree exactly at every short time. At finite bandwidth this model predicts a resolvable departure from exponential onset if the preparation and timing can be independently characterized. This is a family of possible autonomous sources, without a claim that nature implements this memory or this spectrum.
