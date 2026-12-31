# What can two synchronized launches read?

**R478 · [Guide](README.md) · [R477 apparatus](../Draft-R477/Main.md) · [Physical simulation and exact checks](direct.py) · [Output](direct.txt)**

At tick 4, changing the spin preparation leaves all four sign probabilities unchanged for either source. A different measurement of the same two displays still detects the change for one source. This distinction improves the two-launch test.

## The experiment

Use the R477 apparatus with reference $+1$ and source $\sigma=\pm1$. Launch at vertex zero with route $v=(2,1,1,1,1)^t/\sqrt8$ and displays $++$. In the positive sector of the second spin use $\chi=X$, $\alpha_4=Z$, $Y=iXZ$ and launch the first spin as
$$
 q_r=(1,ri)^t/\sqrt2,\qquad r=\pm1 .
$$
Write $\Delta_\sigma(t)$ for the joint display density matrix with $r=+1$ minus that with $r=-1$. A fixed binary event with effect $0\le A\le I$ has contrast $D_\sigma=\mathrm{Tr}(A\Delta_\sigma)$. For the original event take $A=|++\rangle\langle++|$ regardless of the source.

Use two separate devices with a common elapsed tick. Choose their preparation labels $r$ independently and fairly. In each device multiply $r$ by $+1$ if the event occurs, $-1$ otherwise. These two scores have conditional mean $D_\sigma$ and are independent given the source and tick. Guess positive when the scores agree. Since $\Delta_-=0$ as proved below, the equal-prior accuracy averaged over the common tick is $1/2+\mathbb E D_+^2/4$. The negative-source accuracy stays at $1/2$.

| Event per device | Limiting equal-prior accuracy |
| --- | ---: |
| First display positive | 50.153497% |
| Equal signs, $ZZ=+1$ | 50.192489% |
| Both positive | 50.201620% |
| $X$ on one display, $Y$ on the other, product positive | 50.388342% |
| Same rotated axis on both, product positive | **50.443271%** |

The last two settings require coherent access to the displays before a sign measurement. The last setting is optimal for this **fixed-event, two-score rule**. The shared time, controls and spin preparations are resources. The table uses a uniform common tick over increasingly long intervals. It gives no guarantee at any particular tick.

## Why opposite labels cancel at every tick

Put $K=(7\chi+\sqrt5\alpha_4)/3$. For $\sigma=-1$, change spin basis by $\chi$ at vertex one only. This conjugation leaves the launch and the reduced display state unchanged. It turns each moving route $-\chi X_zX_j$ into $-X_zX_j$ and removes the vertex sign from the fourth route since $\chi\alpha_4\chi=-\alpha_4$. The route mixer is unchanged.

On the stationary routes $0,3,4$ let $w=(2,1,1)^t/\sqrt8$ and

```math
 S_*=\mathrm{diag}(\chi,-\chi,(-2\chi+\sqrt5\alpha_4)/3).
```

For an eigenvector $u$ of $K$, take the span in route and spin of

```math
 w\otimes u,\quad S_*(w\otimes u),\quad |1\rangle\otimes u,\quad |2\rangle\otimes u .
```

Tensor this span with arbitrary vertex and display states. The transformed $S$ preserves it by $`S_*^2=I`$ and the spin-independent moves. The route projection $vv^\dagger$ also preserves it since contraction with $v$ on the second vector gives $Ku/8$. Thus $W$ preserves it. Spans for the two orthogonal eigenvectors are orthogonal by the same contraction. Tracing out route and spin removes all cross terms between them.

Both $q_r$ have equal populations in this real eigenbasis. Consequently **the entire two-display state is independent of $r$** at every tick for opposite labels. For equal labels the same basis change leaves a vertex sign on route 4 and the proof stops.

## Exact early checks

For $u=(2,1,1,1,1)^t$, propagate the unnormalized launch $u\otimes(1,ri)^t$ with the other labels as above. Each integer step is
$$
 [4I-i(uu^t-4I)] [3I+3iS] = 24W .
$$
The simulation keeps four integer coefficients per amplitude in the basis $1,i,\sqrt5,i\sqrt5$. At tick $t$ the sum of squared norms is exactly $16\cdot24^{2t}$. For the event $++$ the tick-3 probabilities are
$$
 p_{+,r}=\frac{63737}{73728}-r\frac{7\sqrt5}{9216},
 \qquad p_{-,r}=\frac{3539}{4096}.
$$
Hence $D_+(3)=-7\sqrt5/4608$. The four sign contrasts in order $++,+-,-+,--$ are $\sqrt5(-14,7,7,0)/9216$. At tick 4 all four vanish. The event $XY=+1$ instead gives $-5453\sqrt5/1179648$ at tick 4.

The independent matrix calculation uses the full 160 components with $\chi=X\otimes I$ and $\alpha_4=Z\otimes Z$. Changing the second spin sector conjugates the first spin by $X$, which interchanges $q_+$ and $q_-$ up to phases. The code checks this reversal and every entry of the contrast matrix through tick 8,191 within $10^{-9}$. At tick 1,626 the original event gives $-0.324634$ while the rotated one gives only $-0.033827$. The improvement in the table is an average.

## Deriving the three contrasts

For $\sigma=+1$ denote the contrasts for first display positive, $XY=+1$ and $ZZ=+1$ by $B,Q,P$ respectively. In the ordered Bell basis
$$
 e,m=(|++\rangle\pm|--\rangle)/\sqrt2,\qquad
 o,n=(|+-\rangle\pm|-+\rangle)/\sqrt2
$$
we obtain

```math
 \Delta_+=\begin{pmatrix}
 P&B+iQ&0&0\\ B-iQ&0&0&0\\
 0&0&-P&0\\0&0&0&0
 \end{pmatrix}.
```

To see this, work in the display flip basis of R477. Let $E,M$ map the initial spin to the final route and spin at vertex zero in flip sectors $(+,+),(+,-)$ respectively. Reversing both flip labels conjugates the walk by $Z_z$. Consequently the amplitudes for $e,m$ are $E q_r/\sqrt2,M q_r/\sqrt2$. Those for $o,n$ are the corresponding vertex-one maps up to signs. Vertex parity removes interference between the two pairs. At vertex one the mixed sector has only two moving components, equal and opposite, while the equal sector has identical moving components. Their inner product vanishes. In the mixed sector the compression at vertex zero is $K$, with no coupling between vertices. Its vertex-one components are $\chi$ times functions of $K$ applied to $q_r$. Their total mass is independent of $r$, hence so is the vertex-zero mass by unitarity. This proves the matrix form by zero trace and the three event definitions. In particular the original contrast is $B+P/2$.

Here are the coefficients for checking the moments. For $s=1,-1,0$ let

```math
 K_s=K-2s\chi,\quad \Lambda_s=\{\pm\sqrt{6-28s/3+4s^2}\},\quad
 H_\lambda=(I+K_s/\lambda)/2\quad(\lambda\in\Lambda_s).
```

For each eigenvalue use $c_\lambda=\cos(t\theta_\lambda)$, $b_\lambda=\sin(t\theta_\lambda)/\sin\theta_\lambda$ with $\cos\theta_\lambda=(8+\lambda)/16$. Set
$$
 f_\lambda=c_\lambda+(\lambda/8-i)b_\lambda/2,\qquad
 g_\lambda=(i-1)b_\lambda/2,\qquad
 J_s=(\chi,-s\chi,-s\chi,-\chi,(-2\chi+\sqrt5\alpha_4)/3).
$$
The R477 two-dimensional rotation gives route $j$ of $M$ as $v_j\sum_{\lambda\in\Lambda_0}(f_\lambda+g_\lambda J_{0,j})H_\lambda$. For $E$, average the analogous formulas over $s=\pm1$, the eigenvalues of the vertex flip. In $M$, the zero moving entries of $J_0$ express projection back to vertex zero.

For $\lambda\in\Lambda_s,\nu\in\Lambda_d$ the product of the first route map adjointed with the second, summed over routes before the sector averages, is $H_\lambda H_\nu/8$ times
$$
 8\bar f_\lambda f_\nu+\nu\bar f_\lambda g_\nu+
 \lambda\bar g_\lambda f_\nu+(6+2sd)\bar g_\lambda g_\nu.
$$
This follows from $\sum_j8v_j^2 J_{s,j}=K_s$ and $\sum_j8v_j^2J_{s,j}J_{d,j}=(6+2sd)I$. The spin difference is $Y$ and $\mathrm{Tr}(YH_\lambda H_\nu)=i(s-d)\sqrt5/(3\lambda\nu)$. Write
$$
 U_{\lambda\nu}=[(\nu-8)c_\lambda b_\nu+(8-\lambda)b_\lambda c_\nu]/2,\qquad
 V_{\lambda\nu}=8c_\lambda c_\nu+[5-(\lambda+\nu)/4-\lambda\nu/32]b_\lambda b_\nu .
$$
$U$ is the imaginary part of the scalar above and $V$ its real part when $d=0$. Using $B-iQ=\mathrm{Tr}(Y E^\dagger M)/2$ and $P=\mathrm{Tr}(Y E^\dagger E)/2$ yields
$$
 (B,Q)=-\sum_{s=\pm1}\sum_{\lambda\in\Lambda_s,\nu\in\Lambda_0}
 \frac{s\sqrt5}{96\lambda\nu}(U_{\lambda\nu},V_{\lambda\nu}),\qquad
 P=-\sum_{\lambda\in\Lambda_1,\nu\in\Lambda_{-1}}
 \frac{\sqrt5}{48\lambda\nu}U_{\lambda\nu}.
$$

## Which binary event is best for these scores?

By the [R477 phase argument](../Draft-R477/Angles.md), these six angles average as independent uniform circles. The three contrasts are pairwise orthogonal since their angle pairs or their sine and cosine factors differ. For the mean squares use $\mathbb E c_\lambda^2=1/2$ and $\mathbb E b_\lambda^2=1/(2\sin^2\theta_\lambda)$. The code sums the two signs of each root exactly using $\sin^2\theta_\lambda=(192-16\lambda-\lambda^2)/256$. In order $B,Q,P$ the mean squares are
$$
 b=\frac{23403517}{3811712208},\qquad
 q=\frac{3643091702409}{234528299304560},\qquad
 p=\frac{257443}{33436072}.
$$
The independent check for $++$ is $b+p/4=61481285/7623424416$.

For an arbitrary fixed binary effect set $a=A_{ee}$ and $`r_*=\max(a,1-a)`$. The coefficient of $P$ has magnitude $`|a-A_{oo}|\le r_*`$. The sum of squared coefficients of $B,Q$ is $4|A_{em}|^2\le4a(1-a)$ since $A^2\le A$. Therefore, as $q>b$,

```math
 \mathbb E D_+^2\le p r_*^2 +4q r_*(1-r_*)\le \frac{4q^2}{4q-p}.
```

Both inequalities are attained. Measure $`N=\cos\phi\,X+\sin\phi\,Y`$ separately on each display and use positive product as the event. Its contrast is $`-\sin^2\phi\,P+\sin(2\phi)\,Q`$. Choose
$$
 \sin^2\phi=\frac{2q}{4q-p}=\frac{3643091702409}{6383301197873}.
$$
Thus separate measurements attain the bound even when a joint binary effect within each device is allowed. More general decoding, measurements across devices, changes to the launches or a different clock distribution fall outside this optimization.
