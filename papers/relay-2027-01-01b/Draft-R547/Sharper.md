# Two further slots suffice above the known total

**Daniel John Murray · Bounded Observer R547 · 1 January 2027 · Appendix for review**

[Definitions and main proof](Finite.md) · [Exact checks](finite.py) · [Transcript](finite.txt)

Use the notation of [Finite](Finite.md). With $W(1)=N$ a known nonnegative integer, the relative real tests (1) through
$$
K=\max(4,N+2)
$$
already imply the full law. Four is sharp for $N=0,1,2$ by the cyclic examples. No optimality assertion is made at larger totals.

The zero case is proved in section 4 of the main note. Assume $N\ge1$. We still have its null-row equation (2) for zero or one extra slot. We first recover the self-adjoint moments, then isolate one skew-adjoint generator at a time.

## 1. Real and imaginary directions

For $`x=x^*\in\mathbb R[M]`$ take $y=(x^q,x,\ldots,x)$ with identity permutation. Each cycle word is self-adjoint, so the two cross terms in (2) agree. The common value has zero real part. If every self-adjoint element already has real $W$, the common value is real as well. Otherwise insert one self-adjoint element $h$ with nonreal $W(h)$ in the extra slot. The real part of the common value times $W(h)$ also vanishes, forcing that value to be zero. Multilinearity allows $h$ to be a real mixture. Thus the recurrence (3), the moment formula (4) and the real-root conclusion in section 2 of [Finite](Finite.md) hold for every self-adjoint $x$.

Now take $`x^*=-x`$ in $\mathbb R[M]$. Apply the result to $x^2$. For real polynomials $p$ we have
$$
W(p(x^2))=\sum_{s\in S} m_s p(s),\qquad m_s\in\mathbb Z_{>0},\quad \sum_s m_s=N.
$$
Here $S$ consists of distinct real numbers. Testing $xp(x^2)$ as in the main proof shows $s\le0$.

If $p$ vanishes on the negative members of $S$, then $b=xp(x^2)$ has zero augmentation and $W(b^2)=W(b^4)=0$. For $j=2,4$, take the identity history carrying $b$ in each of $j$ slots, expanded as a real mixture. It has zero quadratic value since $`W(b^*b)=0`$. Pair this null vector against the difference of the all-idle identity and an idle full cycle. Both vectors are relative. The two cross terms agree since $`b^*=-b`$ and $j$ is even. Their common value is $W(b)^j-W(b^j)$. Thus $\mathrm{Re}(W(b)^2)=\mathrm{Re}(W(b)^4)=0$, giving $W(b)=0$.

For each $s<0$ in $S$ choose a real interpolation polynomial $p_s$ equal to one at $s$ and zero on the other members of $S$ and at zero. Put
$$
e=p_s(x^2),\quad u=xe/\sqrt{-s},\quad m=m_s.
$$
Both $e,u$ have zero augmentation, $`e^*=e`$, $`u^*=-u`$ and $W(e)=m$. Inside $W$ we may use $e^2=e$, $eu=u$, $u^2=-e$ in any polynomial in $x$. Indeed even polynomial values depend only on the values at $x^2\in S$, and the preceding null test shows that odd values $W(xp(x^2))$ depend only on $p$ at the negative members. More explicitly, every even relation $r(x^2)$ with $`r|_S=0`$ vanishes after multiplication by any polynomial and application of $W$. Each displayed relation follows from such a relation, possibly times $x$. This is a statement about the single-generator algebra, with no quotient assertion for arbitrary other words.

It remains to show $W(u)$ purely imaginary. Then $`W(x)=\sum_{s<0}\sqrt{-s}\,W(u_s)`$ has the same property, using the preceding observation with $p=1-\sum_{s<0}p_s$.

## 2. Complementary signed counts

In the complex algebra let $p_\pm=(e\pm i u)/2$. Under the preceding relations these are self-adjoint orthogonal idempotents, interchanged by conjugation of coefficients. Write
$$
\lambda=W(p_+),\quad\mu=W(p_-),\quad
\lambda+\mu=m,\quad \delta=(\lambda-\mu)/2=iW(u)/2 .
$$
For $j,k\ge0$ with $1\le j+k\le K$ test the real and imaginary parts of the following complex vector. Use $p_+$ in the first $j$ slots and $p_-$ in the next $k$ slots, summing with permutation signs independently within the two groups. Its coefficient sum is zero. Its quadratic return is $j!k!F_j(\lambda)F_k(\mu)$ by the cycle formula. Conjugating the coefficients interchanges the weights. Adding the real and imaginary tests gives
$$
\mathrm{Re}\big(F_j(\lambda)F_k(\mu)+F_j(\mu)F_k(\lambda)\big)\ge0 .
\tag{5}
$$
This uses $`Q(c)+Q(\bar c)=2Q(\mathrm{Re}\,c)+2Q(\mathrm{Im}\,c)`$, valid before Hermiticity.

Write $h=\delta^2$, $R=F_{m+1}(\lambda)$, so $F_{m+1}(\mu)=(-1)^{m+1}R$. Put $P=R$ for odd $m$ and $P=\delta R$ for even $m$. In both cases $P$ is a real-coefficient polynomial in $h$. We claim $`\mathrm{Re}\,P=0`$.

* For odd $m$, (5) at $(m+1,0)$ and $(m,1)$ gives the real parts of $2P$ and $-2P$ nonnegative.
* For even $m$, take $(m+2,0)$ and $(m+1,1)$ for the same conclusion.

For $m\ge3$ suppose $P\ne0$. Then $h$ is nonreal. In (5) take $k=m-j$ and $a=j-m/2>0$. Factoring the falling factorials gives
$$
F_j(\lambda)F_{m-j}(\mu)
=(-1)^{m-j}\frac{R}{\delta-a}.
$$
Adding the exchanged expression yields

```math
2(-1)^{m-j}\frac{P}{h-a^2}
\begin{cases}
a & m\text{ odd},\\
1 & m\text{ even}.
\end{cases}
```

The real part of $P/(h-a^2)$ is $`\mathrm{Im}\,P\,\mathrm{Im}\,h/|h-a^2|^2`$, of fixed nonzero sign. Two consecutive $j$ strictly above $m/2$ give opposite signs, a contradiction.

For $m=2$, (5) at $(2,0)$ and $(1,1)$ gives $`0\le\mathrm{Re}\, h\le1`$. Since $P=h(h-1)$, its zero real part forces $h=0$ or $1$. For $m=1$ we have $P=h-1/4$ and (5) at $(2,2)$ gives $\mathrm{Re}(P^2)\ge0$. Thus $P=0$ here too.

In every case $R=0$ since for even $m$ the extra possible root $\delta=0$ is already a root of $R$. Hence $\lambda,\mu$ are integers in $[0,m]$, so $W(u)$ is purely imaginary.

## 3. Finish

We have $`W(v^*)=\overline{W(v)}`$ on $M$. In (2) the cross terms for any real $y$ now satisfy $g'=\bar f$. The case $r=0$ gives $`\mathrm{Re}\,f=0`$. If $W$ is real-valued on $M$ this finishes. Otherwise choose one slot carrying any $v$ with nonreal $W(v)$, giving $\mathrm{Re}(fW(v))=0$ as well. Thus $f=0$ and the complex null row follows by linearity. Section 3 of [Finite](Finite.md) completes the proof using only four orders and that row.

The arithmetic in (5) and in its factorizations is checked on exact samples by [finite.py](finite.py). The deduction for arbitrary inputs is a written proof.
