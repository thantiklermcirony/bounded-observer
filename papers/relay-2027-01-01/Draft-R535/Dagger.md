# When does a return certify an adjoint?

**R535 · Mathematical note · Finite operations, conditional result**  
[Exact checks](dagger.py) · [Transcript](dagger.txt)

A detector can light up on every calibration trial and still pass a false answer with certainty. The missing quantity is how many *independent ways* the detector can accept. Either constrain this number, or check the combinations that should never pass.

## 1. Three meanings of reversal

In [the One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean), composition and the symbol $`g\mapsto g^*`$ already enter through the star monoid. The theorem `one_law_iff_quantum` represents the weight by $`W(g)=\mathrm{tr}\,Q(g)`$, with $`Q(g^*)=Q(g)^\dagger`$. Thus a specified echo is represented by the adjoint. This directly controls all record contexts. For example,

```math
W(a^*a)+W(b^*b)-2\mathrm{Re}\,W(a^*b)
=\|Q(a)-Q(b)\|_{\rm HS}^2 .
```

Zero implies equality in every common continuation. To compare an actual return $v$ with the designated echo of $u$, set $`a=v,b=u^*`$. Access to the loop weights and correct identification of the tested journeys are additional demands.

An adjoint inverts a forward map on its input precisely when the forward map is an isometry. A two-sided inverse also requires surjectivity. On the matrix monoid, ordinary trace satisfies the law, yet a rank-one projector in dimension two is its own echo and loses a direction. The matrix $2I$ is allowed too, so even contractivity of physical branches needs justification. An apparatus advertised as a reverse could implement a different journey altogether. These distinctions are standard in [categorical quantum mechanics](https://arxiv.org/abs/0808.1023). Actually synthesising an inverse has a resource cost, as illustrated by a [four-query protocol for an unknown qubit unitary](https://arxiv.org/abs/2209.02907).

## 2. A single bright calibration under a capacity bound

Let $J:H\to F$ be an aligned launch, $R:F\to L$ the complete accepted return and $A=RJ$. Both maps are contractions. The $d>0$ dimensions of $H$ include every possible starting memory. All unobserved final records count in $L$. In R534 one can take $`Jv=(U_i v/\sqrt m)_i`$ with $m$ arms. The device may mix arms on return. The scorer and the forward interface still require controls.

Calibrate **with the score filter removed**. Use a fixed state $\rho\ge\lambda I$ of trace one, $\lambda>0$, and count all failures. The bright success probability is $p_+=\mathrm{tr}(\rho A^\dagger A)$. A protected purification or a suitable incoherent mixture over the memory suffices. The *arms* remain coherent. For the uniform state this is the full trace of the return weight divided by $d$. The One Law does not prepare this state.

**Claim.** If $`\mathrm{rank}\,R\le d`$, then $p_+=1$ forces $J$ isometric and $R=CJ^\dagger$ for an isometry $C:H\to L$. All R534 return probabilities follow for every score filter, arbitrary launches and passive references. The returned state may still undergo the common transformation $C$.

**Proof.** With $\epsilon=1-p_+$,

$$
\mathrm{tr}(I-A^\dagger A)\le \epsilon/\lambda .
$$

At zero error $A^\dagger A=I$, so both $J$ and $C=A$ preserve norm. Contractivity of $R$ gives $R^\dagger R J=J$. Thus $R$ sends the orthogonal complement of $JH$ into the orthogonal complement of $CH$. Its entire range already equals $CH$ by rank. This proves the claim.

**Failure with one extra output.** Take one memory dimension and a six-hit strategy. Let $w,l$ be unit uniform sums on the six wins and two losses respectively. The bright arm is $`j=(\sqrt3\,w+l)/2`$. Return the two components along $w,l$ in distinct orthogonal output states. This contraction passes $j$ with certainty, and a launch on $w$ passes every score filter that leaves wins alone. The R534 ceiling $57/64$ fails. One visible “yes” can hide both output states.

## 3. Removing the rank promise for the classical comparison

Write $B=\bigoplus_i U_i$, $T=RB$ and let $jv$ stack $m$ copies of $v/\sqrt m$. Then $J=Bj$. Assume the forward score obeys $GB=BD$ with $D=bI+(1-b)P$, where $P$ projects onto the winning arm and strategy labels. This holds for the deterministic rules with their work retained. The quantum reference need not obey it. The scored classical map is $TD$.

Choose an orthonormal basis of arm patterns starting with the uniform one. Let $j_a$ embed the memory along pattern $a$ with $j_0=j$. For eight arms take the seven remaining rows of the normalized Walsh matrix, using only sign changes. Measure each **dark** probability $p_a=\mathrm{tr}(\rho j_a^\dagger T^\dagger Tj_a)$ without scoring. Then

```math
\|T(I-jj^\dagger)\|_{\rm op}^2
\le \|T(I-jj^\dagger)\|_{\rm HS}^2
=\sum_{a>0}\|Tj_a\|_{\rm HS}^2
\le \frac{\sum_{a>0}p_a}{\lambda}.
```

Zero dark return is equivalent to $T=(Tj)j^\dagger$, with no bound on output rank. Thus $TD=(Tj)j^\dagger D$ gives at most the ideal classical ceiling, even if bright transmission is poor. This certifies the relevant comparison on the scored input. It says nothing about an unrelated filter moving amplitudes outside the tested image.

## 4. Sharp error for the eight-arm test

Use $\delta=\epsilon/\lambda$ under the rank bound, or $\delta=\sum_{a>0}p_a/\lambda$ without it. Take $0\le\delta\le 1/4$. In either case $`\|(I-jj^\dagger)T^\dagger\|^2_{\rm op}\le\delta`$. For the bright route, $Tj=A$ has all $d$ squared singular values at least $1-\delta$. On the range of $T$, which equals that of $A$ by rank, subtract $AA^\dagger$ from $TT^\dagger\le I$. Both vanish on the orthogonal complement.

Each fixed classical strategy wins at most six times, so $j^\dagger Pj\le qI$ for $q=3/4$. For a unit output $y$, let $t=T^\dagger y$. Its dark component has norm $s\le\sqrt\delta$. Every unit winning vector $z$ has bright component of norm $r\le\sqrt q$. Therefore

$$
|\langle z,t\rangle|
\le r\sqrt{1-s^2}+s\sqrt{1-r^2}
\le\sqrt{q(1-\delta)}+\sqrt{(1-q)\delta}.
$$

The last expression maximizes the first bound since $r^2+s^2\le1$. Take the supremum over $z$ and use $D^2=b^2I+(1-b^2)P$. At $b=3/4$,

$$
p_{\rm classical}\le
\frac9{16}+\frac7{16}
\left(\frac{\sqrt{3(1-\delta)}+\sqrt\delta}{2}\right)^2 .
$$

Equality is possible with a single memory state. Return along the unit vector $`\sqrt{1-\delta}\,j+\sqrt\delta\,(w-\sqrt3\,l)/2`$ and launch proportional to $D$ times this vector. The bright loss and summed dark weight both equal $\delta$.

For the clean quantum design let $u$ be its unit forward bright state. Check that $`\|Ru\|^2\ge1-\delta`$ on that launch, independently of any dark tests. R534 gives $Gu=a u+h v$, $v\perp u$ unit, $a=137/144$ and $h=\sqrt{203}/144$, from the win probability $29/36$. For $`y=Ru/\|Ru\|`$, the component of $R^\dagger y$ perpendicular to $u$ has norm at most $\sqrt\delta$. Hence

$$
p_{\rm clean}\ge\left(\frac{137\sqrt{1-\delta}-\sqrt{203\delta}}{144}\right)^2 .
$$

Returning along $`\sqrt{1-\delta}\,u-\sqrt\delta\,v`$ attains this. The estimates allow the worst return for each device separately. With $x=\sqrt{\delta/(1-\delta)}$, the lower minus upper bound has numerator

$$
301-(274\sqrt{203}+4536\sqrt3)x-13729x^2
$$

over $20736(1+x^2)$. The strict gap survives for $\delta<0.000618235207259\ldots$. At uniform memory, the allowable raw classical error scales as $1/d$. A slight defect on a single mode can be diluted by $d-1$ perfect modes. This is a bound on probabilities under fixed maps. Repetitions, uncertainty in calibration, access to all possible memory and stability across settings must be accounted for in a physical implementation. The controls could fail completely if calibration and scoring invoke different devices.

## 5. Can one leave a dark direction untested?

In this model, even a single missed direction is enough to lose the gap. Assume the verifier fixes the supports of its unscored dark preparations in advance for all classical strategies. Suppose their span omits a unit vector $`v=(v_i)_{i=0}^7`$ orthogonal to both that span and $jH$. It may be entangled with the memory. Use as $T$ the orthogonal projection onto $`jH\oplus\mathrm{span}\{v\}`$. It passes every bright test perfectly and rejects all tested dark states. Its accepted rank is $d+1$.

Take a six-hit strategy repeated across the memory, with losses on pair $`e=\{i,k\}`$. Its win projector $P_e$ compressed to the accepted range has bright block $qI$, dark entry $`r_e=1-\|v_i\|^2-\|v_k\|^2`$ and cross vector $-(v_i+v_k)/\sqrt8$. The possible loss pairs form the eight-cycle

~~~
0 2 5 1 6 4 3 7 0
~~~

with the four opposite chords. Each vertex has degree three, so the twelve $r_e$ average to $q=3/4$. If every compression had largest eigenvalue at most $q+x$, the two-dimensional determinant inequalities along the cross vectors would imply

```math
12x^2=\sum_e x(q+x-r_e)
\ \ge\ \frac18\sum_{e=\{i,k\}}\|v_i+v_k\|^2
\ \ge\ \frac{2-\sqrt2}{8}.
```

The final quadratic form before dividing by eight has eigenvalues $3+2\cos(\pi k/4)+(-1)^k$ for $k=0,\ldots,7$ by Fourier modes of the displayed cycle, acting componentwise on the memory. Its minimum is $2-\sqrt2$. Since $`\|TD\|^2=\|TD^2T^\dagger\|`$, some choice of strategy and launch gives

$$
p_{\rm false}\ \ge\ \frac{57}{64}+
\frac7{16}\sqrt{\frac{2-\sqrt2}{96}}
=0.924800\ldots > \frac{18769}{20736}.
$$

If the missing pattern is one Walsh row, two losses can always be chosen at equal signs of that row. Otherwise the signs would two-colour a graph containing a five-cycle. A combination of this row and the bright pattern cancels both losses exactly and returns with certainty.

**Conclusion.** With unrestricted accepted rank, fixed dark preparations and only these bright and dark checks, coverage of all $7d$ dark dimensions is necessary and sufficient for the exact classical ceiling. This counts support, not settings. One full-support mixture over the dark space can replace seven separate patterns, with the corresponding dilution of a defect. A test tailored to a known strategy, or additional access to the device, changes the problem.


## 6. A sharper cost for the single missed direction

The preceding proof weights all pairs equally. Different weights improve the guarantee to **92.971636%**. This value is exact for the family of attacks that repeat one rule across the memory and project onto the bright subspace plus one free direction.

Give each cycle edge weight $w=2/(6-\sqrt2)$ and each opposite chord weight $1-2w$. The incident weights sum to one, and the total weight is four. The weighted average of $r_e$ is still $3/4$. The weighted signless Laplacian has eigenvalues

$$
1+2w\cos(\pi k/4)+(1-2w)(-1)^k .
$$

Their minimum $\lambda=w(2-\sqrt2)=2-4w$ occurs at $k=3,4,5$. The determinant argument with these weights gives $4x^2\ge\lambda/8$. Thus an omitted direction always permits at least

$$
57/64+(7/16)\sqrt{\lambda/32}=0.92971636266\ldots.
$$

To see sharpness in this family, use three real memory coordinates. At cycle position $j=0,\ldots,7$ take the missed vector to have components

$$
v_j=\frac1{\sqrt8}
\left(\sqrt{2w}\cos(3\pi j/4),\ \sqrt{2w}\sin(3\pi j/4),\
\sqrt{1-2w}(-1)^j\right).
$$

It sums to zero and has total squared norm one. Each position has squared norm $1/8$. Opposite vertices cancel the first two coordinates. Adjacent vertices cancel the last. In both cases the sum vector has squared norm $\lambda/4$. Every optimal pair therefore gives the same two-dimensional top eigenvalue $3/4+\sqrt{\lambda/32}$. Every other rule is dominated by one of the twelve, as [the record argument](Tags.md) verifies. Rules varying independently across memory coordinates can change the optimization. Only the lower guarantee is asserted for that larger family. [Numerical example](spectral.py) and [transcript](spectral.txt).
