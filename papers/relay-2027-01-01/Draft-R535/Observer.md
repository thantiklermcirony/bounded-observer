# Can an observer test the undo in the trial that uses it?

**R535 · A fixed interference test with an untrusted return operation**  
[Calculation](observer.py) · [Transcript](observer.txt)

A device may treat calibration differently from ordinary use. Here a coherent branch is diverted **after** the purported undo, on the very same launch. A second pass in the forward direction can then reveal a misleading return. It need not replicate the first pass. The trade-off is sharp even with arbitrary incoming memory. It certifies the comparison statistic, leaving the action on unvisited histories undetermined.

## 1. One arrangement, four outcomes

Use positive histories with a squared norm for probability. Orthogonal paths add as vectors when recombined. These are the amplitude and control assumptions of R532 Histories and R533 Echo. Path isolation, bypass storage, common output coordinates, coherent splitters and the action of the projections below are physical requirements. No external random audit schedule is needed.

Let $v$ be a normalized forward history including every relevant record. Let $\Pi$ be the hit projection and set $b=3/4$. Filter the history with amplitude one on hits and $b$ on misses. The passing history is

```math
z=(\Pi+b(I-\Pi))v,\qquad
s=\|z\|^2=h+b^2(1-h),\qquad h=\|\Pi v\|^2.
```

A first-forward failure may instead be counted by allowing $`\|v\|\le1`$. In that case the linear bound in Section 4 still applies. The sharp formula in Section 2 assumes a normalized history and a complete two-outcome filter.

Let $w=Vz$ denote the result of the supposed undo, in units before splitting. The only bound on this part is $`\|w\|^2=t\le s`$. Keep any relevant environment or mark loss. Let $E$ be the return projection requiring a flat question and valid initial workspace, leaving the other memory untouched. Let $L$ be the later forward isometry, acting on the **full** post-undo space, including invalid scratch. Take $0<\tau<1$.

1. Bypass the undo with fraction $(1-\tau)/2$ of the filtered intensity. Send the rest through $V$.
2. **After** $V$, separate fraction $2\tau/(1+\tau)$ of its output and measure $E$ on this path. The direct outcome has probability $\tau p$ where $`p=\|Ew\|^2`$.
3. Send the remaining path through $L$ and interfere it equally with the bypass. Its dark output has probability
   $$
   D=\frac{1-\tau}{4}\|z-Lw\|^2.
   $$
4. Count every launch. The four categories are filter failure, direct success, other and dark. Their probabilities are $1-s,\ \tau p,\ s-\tau p-D,\ D$. Other includes all losses after filtering.

These are paths of a single superposition. No unknown state has been cloned. The two paths leaving $V$ must carry the *same* returned history before further processing. A switch that supplies different histories to the two checks breaks the premise.

For the R534 one-bit comparison the **only game condition used below** is

```math
\|\Pi L E w\|^2\le a\|Ew\|^2,\qquad a=3/4. \tag{1}
```

A sufficient implementation lets $L$ carry out a one-bit strategy on the flat, valid component. A writer receives two bits, sends one, then the reader learns which digit to give back. Each deterministic strategy succeeds on at most six of the eight question paths. Orthogonal conserved strategy labels give (1) for arbitrary superpositions and mixtures of these labels. The component $Ew$ has the same work vector on every question path. No claim of physical separation follows. An apparatus with an unaccounted live channel need not obey (1).

The first forward computation is unrestricted apart from preparation of $v$ and a correctly specified filter. The second forward need satisfy the game bound only on $Ew$ in the proof. Isometry supplies $`\|Lw\|^2=t`$ and orthogonality of $LEw,L(I-E)w$. It is enough to have these properties on the two indicated components. There is no assumption $`V=U^*`$ or $L=U$ for a first forward $U$. In the ideal implementation with full unitary $U$, $L=U$ and $`V=U^*`$, the dark output vanishes. Reapply $U$ **before** checking for clean scratch in the diagnostic arm. A premature projection can itself cause a dark signal.

## 2. Exact price of a misleading return

Write $B=a+b^2(1-a)=57/64$. For a normalized launch and $s\ge p>B$, the sharp lower bound is

$$
Q=\left(\sqrt{ah}+b\sqrt{(1-a)(1-h)}\right)^2,\qquad
\boxed{D\ \ge\ \frac{1-\tau}{2}
\left(s-\sqrt{pQ}-\sqrt{(s-p)(s-Q)}\right).} \tag{2}
$$

**Proof.** Set $u=LEw/\sqrt p$, $`\alpha=\|\Pi u\|^2`$ and $q=|\langle u,z\rangle|^2$. Splitting into hit and miss and applying Cauchy–Schwarz gives

$$
\sqrt q\le\sqrt{\alpha h}+b\sqrt{(1-\alpha)(1-h)}.
$$

Since $s>B$, one has $h>a$ and $h/s>a$. The right side increases through $\alpha=a$ so $q\le Q\le B$, the last bound by Cauchy–Schwarz. The projection of $Lw$ on $u$ is $`\sqrt p\,u`$. Thus

```math
\|z-Lw\|^2\ge(\sqrt p-\sqrt q)^2+
(\sqrt{s-q}-\sqrt{t-p})^2.
```

For $`q<p`$ the right side decreases up to $t=s$. With $t=s$ it decreases up to $q=p$. Substitution proves (2). In particular a zero dark probability implies $p\le B$ under the one-bit hypothesis. More simply $\sqrt p\le\sqrt B+2\sqrt{D/(1-\tau)}$ by the triangle inequality on the single direction $u$. Neither conclusion needs a dimension bound.

**Equality construction.** Use four one-bit strategies. Each sends digit $j$ and guesses value $k$ for the other digit, for $`j,k\in\{0,1\}`$. Every strategy wins six paths and every path has three winning strategies. Within each path put amplitude $\sqrt{h/3}$ on each winning strategy and $\sqrt{1-h}$ on the loser, scaling the eight paths together by $1/\sqrt8$. Compute the hit reversibly. In the basis after ordinary reversal the filtered row, before the common scale, equals

```math
\sqrt Q\,y+\sqrt{s-Q}\,e_i,\qquad
y=(1,1,1,1)/2,\qquad
e_i=\frac{(\mathbf 1_{\mathrm{hit}(i,j,k)}-a)_{j,k}}{\sqrt{4a(1-a)}} .
```

The $e_i$ are unit, perpendicular to $y$ and sum to zero. Let the untrusted undo additionally reflect each row into $`\sqrt p\,y+\sqrt{s-p}\,e_i`$. These equal-length vectors can be interchanged by a reflection normal to their difference. The later forward performs the ordinary computation. The direct return is $\tau p$ and both inequalities in (2) are equalities. This gives every pair $s\ge p>B$, including the boundary $s=p$. The script tests 10,100 instances.

**Example.** At $\tau=4/5$ the clean R534 two-probe design has $h=29/36$, $s=527/576$, $p=(137/144)^2$ and $D=0$. These are ideal model values. A one-bit implementation matching both $s,p$ must have $D\ge0.0002048654$. The particular copied-probe false undo of R534 instead produces $s=p=1$ and $D=1/20$ with a valid later forward. The sharp floor at the ideal values does not by itself give a finite sample decision, since the rates are unknown.

## 3. The remaining assumption can fail

In the equality construction let $R$ denote the extra controlled reflection and $U$ the honest forward. A misleading later pass $L=UR$ cancels the rotation in $`V=R U^*`$. Now $Lw=z$ and $D=0$ for the very same $s,p$. At the reference values **all four frequencies agree** with the clean design. This is a unitary finite countermodel to dropping (1). The extra controlled operation can use the question labels to alter the strategy before the legal message step. On a calibration sector orthogonal to these four strategies take the ordinary apparatus in both implementations. Every calibration confined to that sector agrees. The new test does not protect against a false forward channel as well as a false reverse. It specifies exactly where a physical constraint must enter this argument.

## 4. A finite decision that counts every trial

One can use a global linear bound instead of estimating the curved threshold in (2). This also handles $p\le B$. Put

$$
\ell=51/56,\quad r=17/12,\quad
\rho=201/200,\quad\eta=4/5,\quad
\tau=4/5,\quad\lambda=49/1000 .
$$

Since $a/\ell+(1-a)/r=1$ and $`\ell<r`$, weighted Cauchy–Schwarz gives

$$
q\le\ell h+r b^2(1-h)=m s+n,\qquad
m=\frac{\ell-r b^2}{1-b^2},\quad n=\frac{(r-\ell)b^2}{1-b^2}.
$$

For $`\|v\|^2=k\le1`$, use $`h=\|\Pi v\|^2`$ and $s=h+b^2(k-h)$ in this step. The bound becomes $ms+nk\le ms+n$. This avoids inferring $h$ from $s$ alone on failed preparations.

Apply $2\sqrt{pq}\le p/\rho+\rho q$ and $2\sqrt{(t-p)(s-q)}\le(t-p)/\eta+\eta(s-q)$ to the squared distance in Section 2. Since $1-1/\eta<0$, replace $t$ by $s$ to obtain

$$
\frac{4D}{1-\tau}\ \ge\ A p+H s+K,
\quad A=1/\eta-1/\rho,\quad
H=2-\eta-1/\eta-(\rho-\eta)m,\quad K=-(\rho-\eta)n.
$$

For $p=0$ the right side is nonpositive. The inequality also holds for mixtures, including histories conditioned on earlier results. Use **one predetermined multiplier per event**.

| Event | Multiplier | Exact value |
|---|---|---:|
| Filter failure | $1+\lambda K$ | $317909/320000$ |
| Direct success | $1+\lambda(K+H+A/\tau)$ | $322892543/321600000$ |
| Other | $1+\lambda(K+H)$ | $1581443/1600000$ |
| Dark | $1+\lambda(K+H-4/(1-\tau))$ | $13443/1600000$ |

Every factor is positive. Under the one-bit null in each conditional trial the expected factor is at most one by the last inequality. Start a product at one. The probability that it ever reaches 100 is at most 1%. Indeed stopping multiplication at first crossing leaves expectation at most one at any finite horizon, and the crossing events increase with the horizon. The argument permits memory and arbitrary variation between trials when the null requirements continue to hold.

For the clean reference take the probabilities $1-s,\tau p,s-\tau p,0$ of Section 2 in every trial conditional on the past. The exact mean reciprocal multiplier is $\mu\approx0.9998999988026$. For $N=76{,}005$ launches the probability of a product below 100 at that horizon is at most $100\mu^N<0.05$, by applying Markov's inequality to its reciprocal. The script uses exact rational multipliers and shows the first 32 terms of $(1+(\mu^{-1}-1))^N$ already exceed 2,000. It tests the construction with floating-point vectors separately. This is a sufficient count, with no optimality claim. It refers to many separate small circuits. It is distinct from the 998-round single coherent block of R534.

No experiment was performed. A simple independent-question game may be cheaper where an independent source is available. The purpose here is to audit what the purported reversal contributes to a return measurement on an arbitrarily correlated launch. The resource charged is a controlled forward action on an aligned component of that very return, accompanied by stable interference and accounting for every outcome.

## 5. Inferring the later score without assuming it

In a normalized trial with $D=0$ and $p>0$ the two histories agree, so $z=Lw$. Drop condition (1) and let $`\alpha=\|\Pi L E w\|^2/p`$. The component along the unit vector $LEw/\sqrt p$ then gives

$$
\sqrt p\le \sqrt{\alpha h}+b\sqrt{(1-\alpha)(1-h)} .
$$

For $`0<h<1`$ and $`0<b<1`$ this right side is strictly increasing through $\alpha=h$ because its maximum lies at $h/s>h$. If $p=(h+b(1-h))^2$, the right side equals $\sqrt p$ at $\alpha=h$. Thus the observed clean triple forces $\alpha\ge h=29/36$ on the aligned part of the actual later forward pass. Equality occurs in the clean construction. This conclusion concerns an isometric later pass with the same scored projection, coherent bypass and normalized launch. Inferring a property of all other inputs or of an unspecified causal mechanism would require more than these three observations.
