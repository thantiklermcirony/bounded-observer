# Can counting every allowed state favour a balanced web?

**R354 · Finite reservoirs, a moving triangulated surface and a size obstruction**

[Clock feedback](Direction.md) · [The earlier clock comparison](../Inside-R353/Clocks.md) · [Long waves](../Inside-R353/Modes.md) · [Reproduce](shell.py) · [Numbers](shell.txt)

**A constrained finite world can have an exact source response without discarding a single clock outcome.** One example below has eleven sites and seven layers. A reversible shift, seen from a fixed layer, gives a mean angular defect proportional to the source at every site. It works on each allowed orbit. On a growing family of the same surfaces the largest possible mean response to a point load nevertheless tends to zero.

Two questions require different assumptions. What favours one configuration at equilibrium? What does someone inside a single evolving system actually see? Sections 1–3 show how counts give the sign of a statistical weight. Sections 4–6 replace ensemble averaging by a finite cycle and count the layers required.

## 1. Balancing a charge with a finite reservoir

Assume a conserved vector of integer charges, one component per site. An ordinary finite configuration $w$ has $r_w$ internal states and charge $b_w$. To cancel it, add two independent hidden registers with the **same** charge multiplicities $n(k)$ of finite support, but opposing contributions to the total. Allow exactly the joint states with zero net charge at every site. Call that set the shell.

This constraint could arise if every independent local shift acts by the phase $\exp(i t\cdot q)$ of the total charge $q$ and physical vectors must be fixed under every shift. Integrating the phases over the circle at each site projects onto $q=0$. Merely ignoring the shift would be insufficient. The conservation law and the choice of sector are physical premises. They must hold before any observation.

**Counting theorem.** Under the uniform distribution on this shell, the probability of $w$ is proportional to

$$
r_w\Omega(b_w),\qquad \Omega(b)=\sum_k n(k)n(k-b).
$$

This is also the rank count in the normalized trace on the allowed subspace. For $b\ne0$,

$$
\Omega(0)-\Omega(b)=\tfrac12\sum_k(n(k)-n(k-b))^2>0.
$$

A nonempty finite distribution on an integer lattice cannot be invariant under a nonzero translation. Thus the neutral configuration has the largest hidden multiplicity for fixed site labels and matched registers. This proves a preference for zero. It does not imply monotonicity with an arbitrary measure of size. Uniform shell weights are stationary under any permutation of the shell. Stationarity under just one permutation need not select those weights.

**One reversible realization.** Compare two states with the same visible multiplicity and shell sizes $a,b>0$. Encode each shell as a list of valid addresses within a common range of size $R\ge\max(a,b)$. Keep one valid address and one auxiliary address in the full range. Exchange the configuration and swap the two addresses when the auxiliary address is valid for the other configuration. Otherwise do nothing. This is an involution. Under the uniform distribution the move probabilities are $b/R$ and $a/R$, and the population ratio is $a:b$. This obtains the destination rule of [Direction](Direction.md) in a one-step reading. Repeating the involution restores the initial state. The auxiliary address has a history.

**A countermodel.** Take distinct registers with multiplicities $(1,4,1)$ and $(4,1,4)$ at charges $-1,0,1$. Both are individually symmetric under sign reversal. The joint counts are 12 at zero and 17 at either unit charge. Equal weighting, charge conservation and reversibility allow the opposite preference when the two registers are unmatched.

## 2. Two choices of local charges

For a connected graph give each oriented edge $a$ a positive integer weight $w_a$ and incidence column $d_a$, with entries $+1,-1$ at its ends. Put $M w_a$ independent bits on that edge in each register. Each one in a register contributes $d_a$ to its charge. The difference current $j_a$ has multiplicity $\binom{2Mw_a}{Mw_a+j_a}$ by expanding $(1+z)^{Mw_a}(1+z^{-1})^{Mw_a}$. The exact count is

$$
\Omega_M(b)=
\sum_{\sum_a j_a d_a=b}\prod_a\binom{2Mw_a}{Mw_a+j_a}.
$$

Only centered loads with $\sum_i b_i=0$ are allowed. A cut cannot carry more than $M$ times its total crossing weight. Reversing the orientation of any edge leaves the count unchanged.

If charges are carried by sites independently, use the coordinate vectors instead of incidence columns. For $M$ bits per site per register the count is then $\prod_i\binom{2M}{M+b_i}$. A centered load can be imposed in either case. The distinction is which local transfers are possible.

### An exact link to the clock

With $W=\sum_a w_a$, put $p_M(b)=4^{-MW}\Omega_M(b)$. The characteristic function of this difference charge is

$$
f(\theta)=\prod_a \cos^{2Mw_a}(d_a^\top\theta/2).
$$

Fix one site phase to zero and sample every other phase on the equally spaced grid of $K$ points on the circle. For $K>2MW$ all charges within the support bounds are resolved exactly. Finite Fourier orthogonality gives, for these loads,

$$
\frac{\sum_{\theta} f(\theta)e^{-i b^\top\theta}}{\sum_{\theta}f(\theta)}
=\frac{p_M(b)}{p_M(0)}.
$$

Both sides are real and nonnegative. A clock with probabilities proportional to $f$ therefore gives this ratio as a **return amplitude**. Its Born probability equals the normalized count for **two independent pairs** each required to balance the same load. For a single pair one must keep the unsquared ratio. The two mechanisms differ physically. In the count all allowed states contribute. The clock protocol tests a particular output.

### Why the normalization matters

The neutral count varies with the web. Take a four-cycle and a triangle with a pendant edge, each with unit weights. Compare the same adjacent source and sink on an edge of the cycle and on the pendant edge. At $M=2$ direct counting gives

| Web | Neutral count | Unit-load count | Unit divided by neutral |
|---|---:|---:|---:|
| Four-cycle | 1,810 | 1,316 | 658/905 |
| Triangle and leaf | 2,076 | 1,384 | 2/3 |

At equal visible weights the raw loaded shell favours the triangle and leaf. Normalizing separately on each graph favours the cycle, including after squaring. On the cycle sum over the common current in the other three edges. On the second graph the pendant current is forced and each triangular edge carries the same circulating current. The replay checks these formulas by direct enumeration. This is a finite diagnostic for a physically different choice of prior.

## 3. Which Gaussian follows, and how accurately?

Fix the graph. Remove the reference site from each column, keeping the notation $d_a$, and from $b$. Write $r$ for the remaining dimension and $K_0=\sum_a w_a d_a d_a^\top$ for the reduced Laplacian. Write $u=b/\sqrt M$, $R_a=d_a^\top K_0^{-1}d_a$ and $h_a=d_a^\top K_0^{-1}u$. Uniformly for $u$ in a compact set as $M\to\infty$,

$$
p_M(b)=
\frac{\exp(-u^\top K_0^{-1}u)}{(\pi M)^{r/2}\sqrt{\det K_0}}
\left[1+\frac1M\sum_a w_a
\left(-\frac{R_a^2}{8}+\frac{R_a h_a^2}{2}-\frac{h_a^4}{6}\right)
+O(M^{-2})\right].
$$

For the ratio $p_M(b)/p_M(0)$ the determinant and the term $-R_a^2/8$ drop out. On restoring the reference site the exponent is $-b^\top L^+ b/M$, with $L$ the full Laplacian. Indeed the potential solving $L v=b$ with one site grounded differs from the zero-mean solution only by a constant. For independent unit site channels the same proof uses the identity matrix and gives exponent $-\sum_i b_i^2/M$. These yield the two quadratic forms in [R353](../Inside-R353/Modes.md). A fixed physical load has a nonvanishing Gaussian penalty in this limit only if its size in charge units scales appropriately.

**Proof.** Use continuous Fourier inversion on the phase torus with measure $`(2\pi)^{-r}\,d\theta`$. The only maximum of $f$ is the origin modulo the periods since every adjacent phase must agree and one phase is fixed. Outside a fixed neighbourhood the integral is exponentially small in $M$. Set $`t=\sqrt M\,\theta`$. The logarithm of the product expands to

```math
-\tfrac14 t^\top K_0 t-\frac{1}{96M}\sum_a w_a(d_a^\top t)^4+O(\|t\|^6/M^2).
```

For $`\|t\|\le M^{1/12}`$ exponentiation leaves an integrable error bounded by a constant times $`M^{-2}(\|t\|^6+\|t\|^8)\exp(-t^\top K_0t/4)`$. In the remainder of the neighbourhood the quadratic term bounds the integrand by a Gaussian tail. Integration against $\exp(-i u^\top t)$ gives the leading term. Four directional derivatives of the Gaussian transform in direction $d_a$, divided by that transform, give $12R_a^2-48R_a h_a^2+16h_a^4$. This proves the expansion. The constants depend on the graph. This is not a limit uniform in wavelength or web size.

The counting problem can also be read as prescribing the imbalance of orientations of $2Mw_a$ parallel copies of each edge. Related work for growing graphs includes [Isaev, Iyer and McKay](https://arxiv.org/abs/1908.01309) and [Isaev, McKay and Zhang](https://arxiv.org/abs/2309.15473). The derivation here keeps the graph fixed and increases the local capacities.

## 4. From an ensemble to a single closed orbit

Let $T$ identical layers carry charges $Z_1,\ldots,Z_T$ with sum $s$. Each layer has the same local rules. If their joint law is exchangeable then, for every admissible total,

$$
\mathbb E[Z_1+\cdots+Z_A\mid s]=\frac A T s,\qquad 1\le A\le T .
$$

All conditional means are equal and their sum is known. No small-source or Gaussian approximation occurs. The visible fraction is an input. The remaining layers are the reservoir. If one layer has symmetric charge multiplicities and the number of hidden layers is even, the hidden sum is a difference of matched halves as in Section 1.

There is a stronger dynamical statement. Rotate all layers cyclically by one place per tick. Read a fixed set of $A$ positions each time. Over exactly $T$ ticks, each layer visits each of those positions once. **The same average $A s/T$ holds on every single allowed orbit**, with no random choice or discarded outcome. The rotation is one permutation and hence one unitary in the configuration basis. The diagonal time-average operator is constant on the entire sector, including superpositions. Measuring in that basis and retaining all outcomes leaves the unconditional population evolution unchanged.

Sampling every $k$ ticks works for one visible layer on all stacks when $\gcd(k,T)=1$. Otherwise only a subset of the layers is seen. A single nonzero charge on a missed layer defeats the inference. A finite observer must still resolve the sampling schedule and retain the result. This is a periodic motion, not relaxation from an arbitrary input. The balance already belongs to the physical sector.

## 5. A visible layer with genuine angle defects

Label sites cyclically modulo $n$. Use the quotient of a square mesh by the translation kernel of $(x,y)\mapsto x+d y\bmod n$. Its index is $n$ and the quotient is a torus. Its square $i$ has successive corners $i,i+1,i+d+1,i+d$. For $d\ge3$ and $`2(d+1)<n`$ the side and diagonal steps $1,d,d+1,d-1$ are distinct up to sign. Choose one diagonal per square. All these triangulations are simple and connected. Supply a metric of identical equilateral triangles after the choice. The square mesh labels the combinatorics and sets no lengths.

Bit zero in square $i$ joins $i$ to $i+d+1$. Bit one joins $i+1$ to $i+d$. With all zeros every degree is six. For the bit vector $z$ let $`(Sv)_i=v_{i-1}`$. Each changed diagonal decreases the degree of its former endpoints by one and increases the degree of its new endpoints by one. Therefore the actual degree deficit and the angular defect at every vertex are

$$
m=6\mathbf1-\deg=(I-S)(I-S^d)z=D z,\qquad
\delta=\frac{\pi}{3}m .
$$

The second equality subtracts the incident triangle angles from $2\pi$, the usual [angle deficit](https://arxiv.org/pdf/gr-qc/0206077#page=4). This example assumes that local metric. Its charge is a change in actual connectivity. Complementing all bits negates $m$, giving the symmetry used in Section 4.

Let the diagonal counts across the layers be $t_i$. The admissible sources are exactly $s=Dt$ with integral $0\le t_i\le T$. Sufficiency holds by putting ones on any $t_i$ of the sheets at square $i$. The rotation can act separately on each stack of diagonal bits. It preserves each $t_i$ and thus all local balances. The visible layer has exact mean angular defect $\pi s/(3T)$. For a fixed region, sum over its vertex labels. This predicts the average of signed defects. A rotation angle measured modulo $2\pi$ need not retain that sum.

When $\gcd(n,d)=1$, both difference operators are invertible on the real zero-sum subspace. Thus any two integral solutions differ only by an integer constant. Given one, the minimum number of layers for a nonzero source is exactly $\max t-\min t$. Some centered integer sources have **no** solution. Every column of $D$ has first moment zero modulo $n$, excluding a unit source and an opposite unit sink at distinct sites.

**Eleven-site example.** Take $n=11,d=3$ and $s=11\delta_0-\mathbf1$, where $\delta_0$ denotes the site-zero unit vector. An integral solution is

$$
t=(5,6,3,7,7,3,6,5,0,2,0).
$$

Seven layers suffice and six cannot. The visible mean deficit is $10/7$ at zero and $-1/7$ elsewhere. The [replay](shell.py) reconstructs the triangles of all 2,048 single sheets, checks both orientations of each edge and each vertex link, and computes the mean separately by counting all completions of the first sheet. At seven layers there are 555,891,525 allowed stacks. Adding a second equal load at site two gives minimum thirteen layers. Superposition is exact at any common capacity that accommodates the desired counts.

## 6. The size obstruction

A visible response with one common coefficient at every site is compatible with a coefficient that becomes useless on a larger surface. Choose even $d\ge4$ and $n=d^2+1$. This is a growing two-dimensional family. The kernel translations $(d,-1),(1,d)$ span the quotient lattice since their determinant is $n$. For $s=n\delta_0-\mathbf1$,

$$
T_{\min}=d^3/4,\qquad
\max \overline m_0=4/d.
$$

**Proof.** Solve $(I-S)a=s$ by $a_i=d^2/2-i$ for $`0\le i<n`$. Integrate once more with $t_0=0$ and $t_{kd}-t_{(k-1)d}=a_{kd}$ using cyclic indices. The order visits each site once and $\sum_i a_i=0$. Write $k=pd+r$, $`0\le r<d`$, with $`0\le p<d`$ and the extra endpoint $(p,r)=(d,0)$. Then

$$
t_{kd}=-d p(d+1-p)/2+d r(d-1-r)/2+p r .
$$

For $r>0$ the site index is $rd-p$, so summing the increments within a block gives the two terms containing $r$. The next block begins at site $n-p-1$ and its starting value differs by $dp-d^2/2$. This gives the first term.

The last two terms are nonnegative. The first term reaches $-d^2(d+2)/8$ at $p=d/2$ with $r=0$. Conversely the first and last terms together are nonpositive, since $p\le d-1$ implies $d(d+1-p)/2\ge d>r$, and the extra endpoint has $r=0$. The middle term reaches $d^2(d-2)/8$ at $p=0,r=d/2$. Their extreme values differ by $d^3/4$. The peak follows from $s_0=d^2$. Multiplying this point load by a positive integer multiplies the required layer count by the same factor, leaving the ceiling unchanged.

This is a concrete failure of a scale-independent point response in this family. A different set of local moves can change the obstruction. The [calculation](shell.txt) verifies the exact formula for 49 sizes and checks the separate large-reservoir expansion on the four-cycle.

## What has to be supplied

Charge balance, matched hidden sectors, uniform trace weighting or cyclic access, the identification between a visible charge and an angular defect, and a physical source carrying the prescribed total all require justification. The orbit calculation predicts a mean in a given sector. It has no mechanism by which adding matter creates that sector. It supplies neither a law of spacetime nor an explanation of the sign of the coupling between actual energy and curvature. Flipping that identification reverses the interpretation. These are written proofs and finite checks on mathematical models.
