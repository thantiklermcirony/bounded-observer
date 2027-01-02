# Can a collective pulse reveal an interaction hidden from the open stack?

**Bounded Observer R571 · Conditional finite mathematics · Written proof and synthetic checks**  
[Transfer](../../relay-2027-01-02/Draft-R566/Fock.md) · [Midpoint](../../relay-2027-01-02/Draft-R569/Cut.md) · [Polarization](../../relay-2027-01-02/Draft-R570/Hand.md) · [Code](probe.py) · [Output](probe.txt)

Yes, in this example. A hand swap on every color of spin 1 also fills a single mode shared by all the doors. An interaction can use that mode to rotate spin 2. Counting spin 2 after a choice of eight pulses detects this influence. **Every common one-body dynamics gives exactly zero mean contrast.** The alternative below leaves every open weight and every unpulsed midpoint unchanged, yet gives a contrast bounded away from zero as the number of colors grows.

The reader needs neither individual color access nor a pure auxiliary input. The alternative law itself singles out the shared mode and couples it to many targets. We quantify the cost of that choice.

## 1. The hidden interaction

Use R566 with $b=3/4$, $N=q^2$, one-body generator $h=-\log T$ and Fock generator $H_0=-\log\det B+d\Gamma(h)$. The two sites are A and B. At each site, each hand and each spin component carry $N$ paired colors. Upper comes first. Write $X,Y,Z$ for the usual Pauli matrices on hands, with $Y_{12}=-i$ and $Z_{11}=1$. A subscript $j,r$ means support only on site $j$ and spin $r$, tensored with the paired color identity. Thus $Y_{A,2}$ has rank $2N$.

The vector $\omega=\mathrm{vec}(I_q)/\sqrt q$ is fixed by every $U_i\otimes\bar U_i$. Its color line and orthogonal complement reduce $h$. The spin tables sum to zero, so on this line $C=0$ and $h$ has blocks $\log B_0,-\log B_0$ on upper and lower respectively, where

```math
B_0=\begin{pmatrix}5+b&-5\\-5&5+b\end{pmatrix}\otimes I_{\rm spin},
\qquad \log B_0=(cI-\kappa X_{\rm sites})\otimes I_{\rm spin},
\quad c=\tfrac12\log(b(10+b)),\quad \kappa=\tfrac12\log((10+b)/b).
```

In particular the upper spin 1 modes on this line can hop between sites but never mix with any other modes. A uniform bound on the full generator is

```math
\|h\|\le H=\log(36(10+b)).
```

Indeed $`\|C\|\le 5`$ by the five unitary spin tables and door factors, and $bI\le B\le(10+b)I$. Each triangular factor of $T$ and its inverse has norm at most six. The middle factor and its inverse have norm at most $10+b$.

Let $n_j$ count the **one** mode at site $j$, upper hand, spin 1 and color $\omega$. Consider either $`J=\{A\}`$ or $`J=\{A,B\}`$. For real $g$ define

```math
H_g=H_0+V,\qquad V=g\sum_{j\in J} n_j\,d\Gamma(X_{j,2}).
```

Each term is number preserving and quartic, since the factors have disjoint spin supports. It acts entirely within a site and is invariant under paired color basis changes. The choice of spin components is extra structure. The projector onto $\omega$ is dense on the diagonal color pairs in the product basis. The term has one control shared across $N$ targets. Its norm is exactly $|g|N$, attained by filling the control and all $+1$ target modes. Thus $`\|V\|=|J||g|N`$. Total energy scales at most linearly in $N$ for bounded $g$, including the scalar in $H_0$. The coupling seen by one control can grow linearly too.

The entire subspace with both controls empty reduces $H_0$, and $V$ vanishes there. The lower-filled boundary $\xi$ lies in that subspace. Consequently $e^{-sH_g}\xi=e^{-sH_0}\xi$ for every $s$, every tuple and every finite size. This includes the normalized open midpoint at $s=L/2$. Both transfers are positive. The vacuum and one-particle generators coincide as well. This argument concerns the open experiment. A ring trace or additional symmetries can constrain the alternative separately.

## 2. An eight-setting test

Fix a tuple and prepare eight independent copies of its actual open midpoint. Its occupied projector $Q$ has rank $4N$. By the line calculation both lower spin 1 line modes are full and both upper ones empty. Write $a,d$ for the upper and lower spin 2 occupations at A divided by $N$, as in [R570](../../relay-2027-01-02/Draft-R570/Hand.md). The test uses $d-a>1/2$, which holds eventually on that paper's good event. All finite formulas below retain the measured or calculated $d-a$.

Choose the trigger sites $`S=\{A,B\}`$ or $`S=\{A\}`$. For each $`u,v\in\{0,1\}`$ and $`s\in\{-1,1\}`$, apply the following one-body pulse lifted by $\Gamma$.

* On spin 1 at each site in $S$ apply $s(iX)^u$ to both hands for every color.
* On spin 2 at A apply $(iX)^v$ for every color. Leave all remaining modes alone.

Allow the same duration $t>0$ of unitary evolution. Measure $d\Gamma(Y_{A,2})/N$ to obtain $y_{uvs}\in[-1,1]$. This is a spin-specific hand rotation and a difference of two occupation counts. Put

$$
\bar y_{uv}=(y_{uv,+}+y_{uv,-})/2,\qquad
\widehat C=(\bar y_{10}-\bar y_{11}-\bar y_{00}+\bar y_{01})/2 .
$$

**Exact cancellation.** The sign average removes all one-body coherences between the pulsed spin 1 block and its complement. The first diagonal block now depends only on $u$, the second only on $v$. Hence the mixed difference of the averaged one-body occupations is zero. Any common one-body unitary preserves this zero, and taking the target trace is linear. Thus $\mathbb E_0\widehat C=0$ for every time, every tuple and even every common initial state. The same mean cancellation holds for any common affine map of the one-body occupations. The sign is a relative phase applied to a whole block. Omitting it could let ordinary one-body coherences contaminate the contrast.

## 3. Both trigger sites, fixed time

When $`S=\{A,B\}`$ the two control modes are either both full or both empty after the pulse. In either sector hopping has no effect on their numbers, so the entire evolution on that input is the Slater evolution with one-body generator

```math
h_u=h+ugD,\qquad D=\sum_{j\in J}X_{j,2},\qquad \|D\|=1 .
```

On the $u=0$ inputs the dynamics coincide with the free case. Subtract the exactly cancelling free contrast. For $u=1$ the first derivative of the extra signal is given by $ig[D,Y_{A,2}]=-2gZ_{A,2}$. The $v$ pulse changes the sign of this occupation difference. Therefore, for $K=H+|g|$,

$$
\left|\mathbb E_g\widehat C-2g(d-a)t\right|\le 8K|g|t^2 .
$$

To see uniformity, let $\mathcal U_u(t)$ be Heisenberg evolution on one-body matrices and $\mathcal L_u=i[h_u,\cdot]$. In trace norm the evolutions are isometries, $`\|\mathcal L_u\|\le 2K`$ and $`\|\mathcal L_1-\mathcal L_0\|\le 2|g|`$. Duhamel gives

```math
\mathcal U_1(t)-\mathcal U_0(t)=\int_0^t
\mathcal U_1(t-r)(\mathcal L_1-\mathcal L_0)\mathcal U_0(r)\,dr .
```

Replacing both evolutions in the integrand by identities costs at most $4K|g|t^2$ in induced trace norm. Multiply by $`\|Y_{A,2}\|_1/N=2`$ and use $`\|Q\|\le1`$. The absolute weights of the four $u=1$ inputs sum to one.

**Decision rule.** For $g\ne0$ and $`0<t\le 1/(32K)`$ the signal magnitude is at least $3|g|t/4$ when $d-a>1/2$. Declare the interacting alternative if $|\widehat C|>|g|t/2$. For either law the error probability is at most

$$
32\exp(-Ng^2t^2/128).
$$

Indeed each of the positive and negative target counts separately is a sum of $N$ independent Bernoulli variables in a Slater state. For a count on a rank-$`N`$ projection $P$, the generating function is $\det(I+(z-1)PQP)$ on its range, by the exterior product formula applied to $I+(z-1)P$ and the evolved occupation projector. Diagonalizing gives the Bernoulli parameters. Hoeffding and a union bound give $4e^{-N\epsilon^2/2}$ for deviation greater than or equal to $\epsilon$ in one normalized difference. The two counts can be dependent. Taking $\epsilon=|g|t/8$ and summing over eight settings suffices, since the absolute contrast weights sum to two. Equivalently the Slater variance formula bounds each setting's variance by $\mathrm{Tr}(Y_{A,2}^2)/N^2=2/N$, hence $\mathrm{Var}(\widehat C)\le1/N$.

**What coupling strength buys.** Even allowing any joint measurement on these eight outputs, the total variation distance of the resulting laws is at most $`4\sqrt N\,|g|t`$. For one activated input the one-body unitaries differ by at most $|g|t$ in operator norm. Every occupied unit vector sent through the alternative has projection of norm at most $|g|t$ outside the free occupied space. Thus the sum of the squared sines of the $4N$ principal angles is at most $4Ng^2t^2$. The squared wedge overlap is the product of their squared cosines, at least one minus that sum. Only four inputs change. The squared product overlap is therefore at least $1-16Ng^2t^2$, giving the claimed pure-state distance bound, capped at one. In this protocol the scale is $`\sqrt N\,|g|t`$. At fixed short time and $g=O(1/N)$, keeping the coupling per control bounded makes the two outputs indistinguishable in the limit. This is a bound for these preparations.

## 4. Only site A accessible

With $`S=\{A\}`$ the control occupations after the pulse are $(u,0)$. Compare both generators with the same two-mode hopping term removed,

```math
W=-\kappa\,d\Gamma(|A,+,1,\omega\rangle\langle B,+,1,\omega|+\mathrm{adjoint}).
```

Its norm on the whole Fock space is $\kappa$, since the only nonzero one-body eigenvalues are $\pm\kappa$. For the comparison dynamics the two controls remain fixed. Section 3 applies with the interaction $ugX_{A,2}$ and drift restricted by deleting this hop. Deleting the hop preserves the bound $H$ since the isolated two-mode block is replaced by its diagonal. The comparison serves only in the proof.

Let $P$ project onto the initial control occupations and set $U=e^{-itH_g}$ and $U'=e^{-it(H_g-W)}$. Since $PWP=0$ and $P$ reduces $H_g-W$, Duhamel gives

```math
\|(I-P)UP\|\le\kappa t,\qquad
\|P(U-U')P\|\le\kappa^2 t^2/2 .
```

For the second bound insert the first inside the Duhamel integral. Every target readout event commutes with $P$. Its probability changes by at most $\kappa^2t^2$ from the leaked sector and at most $\kappa^2t^2$ from the retained sector. The same estimate holds for a target observable of norm at most one. These bounds do not grow with the number of targets or the norm of the remaining dynamics. In particular the absolute error in the mean contrast adds at most $4\kappa^2t^2$. There is still an order-one signal in $N$ for a sufficiently small fixed time and fixed nonzero $g$.

Product total variation adds at most $16\kappa^2t^2$ over eight settings. Thus for either actual law, at the same threshold and short times, the error is at most

$$
32e^{-Ng^2t^2/128}+16\kappa^2t^2 .
$$

For fixed nonzero $g$ take $t^2=128\log N/(Ng^2)$ once this fits the short-time bound. The error is $O(\log N/N)$. This version uses timing that improves with size. An additional probability of drawing a bad tuple must be charged when passing from a conditional to a random-door statement.

## 5. One setting with a stronger coupling

With both trigger sites accessible, use just $(u,v,s)=(1,0,+1)$ and count the upper spin 2 occupation at A divided by $N$. Take $|g|\ge 8\pi H$ and $\tau=\pi/(2|g|)$. Ignoring the drift gives means $a$ and $d$ under the two hypotheses because the interaction swaps the target hands. Restoring the drift moves either one-body unitary by at most $H\tau$ and the corresponding occupied projector by at most $2H\tau\le 1/8$. The normalized rank-$`N`$ count inherits that bound. On the R570 event, eventually $a<1/4$ and $d>3/4$. The threshold $1/2$ then errs with probability at most $e^{-N/32}$ by the same Bernoulli count estimate. This shorter test compares two specified laws. The eight-setting cancellation is stronger against unknown one-body dynamics.

## 6. Scope and checks

The construction assumes a generator of real-time evolution in layer units, repeatable matched midpoints, timed pulses on separate spin components and collective spin-specific readout. It uses the populated midpoint as its resource and never prepares or measures $\omega$ selectively. No continuum distances or door eigenbases enter the protocol. A nonzero contrast also admits other explanations, including setting-dependent apparatus errors or other many-body laws. The open determinant alone cannot choose the interaction or supply these operations.

Run `python probe.py` with NumPy, SciPy and the neighboring R570 `hand.py`. The [transcript](probe.txt) includes exact-sector numerical evolutions on the complete 70-dimensional four-particle space at $q=1$, for either choice of $J$. At $q=2,3,4,5$ it checks noncommuting synthetic tuples, line occupation, free cancellation even under a random mixing unitary, Slater variance, the rate and the stronger single-setting comparison. For those larger sizes the A-only column uses the comparison with hopping deleted. The AB column uses the exact activated dynamics. These small finite examples test the algebra and the code. They do not sample the asymptotic door ensemble or provide experimental evidence.
