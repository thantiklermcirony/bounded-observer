# What conservation forces on the staggered grid

[Wave test and grid](WAVES.md) · [Earlier forward calculation](Movers.md) · [Exact checks](Conserve.py)

A diagonal reading has six local curvature values to choose from. A mixed reading has two. Conservation around a single half-step forces each reading to add contributions with just four common weights. The result holds for arbitrary positive step scales. Neither linearity nor a time sign is assumed.

## 1. What is given

Use doubled integer coordinates, so that a displacement $e_i$ is half a step. Let $`I=\{0,1,2,3\}`$ and
$$
d_i f(x)=\alpha_i(f(x+e_i)-f(x-e_i)),\qquad \alpha_i>0 .
$$
The symmetric inputs $h_{ij}$ live on parity $e_i+e_j$ modulo 2, as do the symmetric outputs $W^{ij}$. In particular all diagonal components live at the even sites. Define the raw and complementary loops by
$$
K_{kl,mn}=d_k d_n h_{lm}-d_k d_m h_{ln}-d_l d_n h_{km}+d_l d_m h_{kn},
\qquad H_{ia,jb}=\tfrac14\sum_{k,l,m,n}\epsilon_{iakl}\epsilon_{jbmn}K_{kl,mn}.
$$
Here $\epsilon_{0123}=1$. The alternating signs select the two complementary pairs and require no choice of metric.

Use the following premises.

* All compact symmetric step changes with these parities are available. Output changes are measured from the zero input, obey symmetry and the same rule under translations by even vectors, and satisfy $\sum_i d_i W^{ij}=0$ for each column $j$.
* The reading at an even site $W^{jj}$ can depend on all six values $H_{ab,ab}$ with $`a<b`$ there. At parity $e_i+e_j$ for $i\ne j$, the reading $W^{ij}$ can depend on both values $H_{ia,ja}$ with $`a\notin\{i,j\}`$ there. No further inputs enter either reading. This is the locality premise used here. It concerns coincident curvature values. A proof of it from an access rule has to precede this argument.

Write $Y^{ij}=\alpha_i\alpha_j W^{ij}$ and $Z^a_{ij}=\alpha_i\alpha_j H_{ia,ja}$ for $`a\notin\{i,j\}`$ at their own staggered positions. Only the component scale changes here. The translation into integer cell addresses in [section 4 of the wave note](WAVES.md) is a further bookkeeping step.

**[P] Classification.** Under those premises the full family is given by four arbitrary additive functions $f_a$ from the reals to the reals.

```math
Y^{ij}=\sum_{a\notin\{i,j\}} f_a(Z^a_{ij}) .
```

If each $f_a$ is bounded on a nondegenerate interval, then for some real constants $p_a$

```math
W^{ij}=\sum_{a\notin\{i,j\}} p_a H_{ia,ja}.
```

It suffices to assume boundedness on four calibration lines, one for each $a$. No sign or nonzero magnitude follows. Unlike the forward calculation, the other six coefficients of a general symmetric contraction never enter. The registration and access premise exclude the corresponding separated records.

## 2. What one conservation test can vary

Fix a column $j$ and a centre $c$ of parity $e_j$. The values at $c\pm e_j$ include six loop components each. The three pairs $c\pm e_i$ with $i\ne j$ include two each. There are 24 numbers in total. The following three identities exhaust their constraints:
$$
\sum_{q\ne a}\sum_{\sigma=\pm1}\sigma Z^a_{qj}(c+\sigma e_q)=0,\qquad a\ne j .
$$
Indeed the complementary loop has zero divergence in its first index, by antisymmetry and commutation of the differences. Multiply by $\alpha_j$. Each of the three sums uses six numbers independent of the other sums. The six remaining numbers are $H_{ab,ab}$ at $c\pm e_j$ for pairs avoiding $j$.

**A construction with 21 controls.** In a given sum fix $a\ne j$, and call the remaining two indices $i,b$. Label the six signed, scaled entries by $q_\sigma$ for $q=j,i,b$ and $\sigma=\pm1$. Write $u_{q_\sigma}$ for a unit in that slot. Each step impulse below has one symmetric component of magnitude one at the stated location. Unspecified inputs are zero. Put $`s,t,v\in\{-1,1\}`$.

| Step | Location | Change in the signed entries |
| --- | --- | --- |
| $h_{ib}$ | $c+s e_j+t e_i+v e_b$ | $`s t v\,\alpha_j^2\alpha_i\alpha_b(2u_{j_s}-u_{i_t}-u_{b_v})`$ |
| $h_{ji}$ | $c+e_i+2e_b$ | $\alpha_j\alpha_i\alpha_b^2(u_{i_+}-u_{b_+})$ |

For the first row the three relevant loops are $K_{ib,ib}$, $-K_{jb,ib}$ and $-K_{ji,bi}$. The terms involving $h_{ib}$ in them are $2d_i d_b h_{ib}$, $-d_j d_b h_{ib}$ and $-d_j d_i h_{ib}$. The impulse is reached only at signs $s,t,v$ of the corresponding slots. For the second row the last two loops contribute $d_b^2 h_{ji}$ and $-d_i d_b h_{ji}$. The offset $2e_b$ precludes any other contribution. In either case all entries outside this sum remain zero.

Use the first row with all signs positive and then each single sign reversed. After rescaling, subtracting the all-positive column supplies the three within-pair differences. Between the three pair totals the two rows give $(2,-1,-1)$ and $(0,1,-1)$. Thus these five controls span the whole balanced six-entry space. The three independent choices of $a$ supply fifteen controls.

For each $i\ne j$ let $a,b$ be the unused pair. An impulse $h_{ji}$ at $c+2s e_j+e_i$ reaches just $H_{ab,ab}=K_{ji,ji}$ at $c+s e_j$ with value $2s\alpha_j\alpha_i$. This sets the remaining six entries independently. All coefficients used for division are nonzero for every positive choice of scales. Every allowed 24-entry assignment therefore occurs on a compact input. This is local reachability around one column at a time. Different columns need not be prescribed independently in the same run.

## 3. Why arbitrary response functions reduce to four

For fixed $j$ write the normalized diagonal reading as $D_j(x,s)$, with $`x=(Z^a_{jj})_{a\ne j}`$ and $s$ the other three curvature entries at the same site. Write the normalized mixed reading as $B_{ij}(v)$ with coordinates $v_a=Z^a_{ij}$ for $`a\notin\{i,j\}`$. All functions vanish on the zero input. Inserting a zero at axis $i$ embeds this two-component vector into the diagonal reading's three input coordinates. Denote that inclusion by $\iota_i$.

The preceding construction means that
$$
D_j(x^+,s^+)-D_j(x^-,s^-)
+\sum_{i\ne j}\big(B_{ij}(v_i^+)-B_{ij}(v_i^-)\big)=0
$$
whenever
$$
x^+-x^-+\sum_{i\ne j}\iota_i(v_i^+-v_i^-)=0 .
$$
Holding $x^+=x^-$ and all mixed inputs zero makes $D_j$ independent of $s$.

Given $a\ne j$, take any $i$ distinct from both indices. Set $x^-=x$, $x^+=x+t e_a$ in these coordinates and $v_i^+=-t e_a$, with other mixed inputs zero. The resulting increment
$$
D_j(x+t e_a)-D_j(x)=-B_{ij}(-t e_a)=D_j(t e_a)
$$
is independent of $x$. Therefore $f_{ja}(t)=D_j(t e_a)$ is additive, and $D_j(x)=\sum_{a\ne j}f_{ja}(x_a)$. Taking $x^+=-\iota_i v$, $x^-=0$, $v_i^+=v$ with the other mixed inputs zero now gives $`B_{ij}(v)=\sum_{a\notin\{i,j\}} f_{ja}(v_a)`$. Symmetry gives $B_{ij}=B_{ji}$ on the same two coordinates, so $f_{ja}=f_{ia}$ whenever $i,j\ne a$. This proves the common four-function formula. Conversely additivity applied to each of the three balanced sums proves conservation.

A single bounded interval of each $f_a$ bounds it near zero by subtraction. Additivity then gives continuity at zero by integer scaling, and $f_a(t)=t f_a(1)$ follows first on rationals and then on reals. The positive scale factors cancel from the linear formula. Over integer normalized inputs, additivity on the integers already gives linearity there, provided all the required comparisons are available.

## 4. Finite tolerance on a bounded input box

A local version avoids extrapolating a small calibration to arbitrarily strong probes. Fix $L>0$. Assume the normalized output equation in section 3 has absolute residual at most $\eta$ for every displayed balanced test with the input coordinates in $[-L,L]$. Keep locality, symmetry and exact input balance. Suppose the normalized diagonal readings along one chosen axis for each $a$ are bounded on this interval. Then there are constants $p_a$ such that, throughout the input box,

```math
\left|Y^{ij}-\sum_{a\notin\{i,j\}}p_a Z^a_{ij}\right|
\le
\begin{cases}
29\eta & i=j,\\
19\eta & i\ne j.
\end{cases}
```

The constants are sufficient, with no claim of optimality. The prescribed range here bounds the coincident curvature coordinates in each test. It does not bound every individual step value at other positions.

**Proof.** Changing the extra diagonal inputs $s$ to zero costs at most $\eta$. Comparing an axis increment at $x$ and at zero costs at most $2\eta$. Thus the axis functions $f_{ja}(t)=D_j(t e_a,0)$ have additivity error at most $2\eta$ when operands and sum stay in the interval. For fixed $a$, two columns $i,j$ differ on this function by at most $2\eta$ since they both compare to $-B_{ij}(-t e_a)$.

Choose a bounded representative $f$ for each $a$, put $p_a=f(L)/L$ and $g(t)=f(t)-p_a t$. On $[0,L)$, addition modulo $L$ has error at most $4\eta$ for $g$. Without a wrap this is one test. With a wrap split the second summand $y=(L-x)+(y+x-L)$ and also test $x+(L-x)=L$, using $g(L)=0$. For fixed $x$, sum the successive errors along the orbit of $0$ under addition of $x$ modulo $L$. After division by the number of steps the bounded endpoint term tends to zero. Hence $|g(x)|\le4\eta$ there, and on negative arguments the error is at most $6\eta$ by the opposite-pair test. Allowing another column gives $8\eta$ per coordinate. For a diagonal result add three such errors, two increment errors and one change of $s$. For a mixed result use its comparison to the diagonal with only two nonzero inputs, costing one test, one increment error and two coordinate errors.

## 5. What the wave test can now decide

The resulting real-linear contraction has $P=\mathrm{diag}(p_0,p_1,p_2,p_3)$ in the notation of [the wave test](WAVES.md). Its cofactor matrix $Q$ is diagonal too. The symbol argument there uses commuting derivative directions and thus applies to the leading long-wavelength equation in the chosen units. With a regular time axis, three characteristic covectors $(c_i,e_i)$ with nonzero speeds fix the ratios by the diagonal characteristic equation.
$$
Q_{ii}=-c_i^2 Q_{00},\qquad p_i=-p_0/c_i^2,\quad i=1,2,3 .
$$
Each nonzero speed excludes a zero spatial cofactor. The contraction is therefore invertible as a four-by-four matrix if all three tests succeed. In calibrated unit-speed coordinates this leaves $P$ proportional to $\mathrm{diag}(-1,1,1,1)$. The opposite and oblique directions are predictions to test independently. Three tests suffice here because the registration already selected diagonal contractions. This does not justify that registration physically or replace the nine-direction test for the larger family in the original grid.

[Conserve.py](Conserve.py) expands the four terms of each loop in step coordinates. At scales $(2,1,1,1)$ and $(3,5,2,7)$ it checks the local ranks, all explicit control columns and the separate linear conservation equations. These have rank 32 on 36 coefficients and the four stated contractions span the solution space. The argument for arbitrary functions, the tolerance bound and the extension to arbitrary positive step scales are written proofs. No physical measurements enter these checks.
