# Which two pairs of charges can this construction realize?

**R255 · An arithmetic equivalence and a conditional physical application**

[Ring](Ring.md) · [Readout](Readout.md) · [Integer search](charges.py) · [Guide](README.md)

## 1 · The inverse problem

Give two integer charges on each side. Ask for a correlated ring of the form in [Ring §2](Ring.md) whose proposed chiral generators carry these charges. For a globally conserved continuous count the condition in this construction is precisely

$$
R_1^2+R_2^2=L_1^2+L_2^2.
$$

Sufficiency for the **integer labels** is exact. Their interpretation as physical chiral fields uses the same spectral input and local-field questions as the 3450 example. Signed relabelling within a direction is allowed. A minus sign amounts to taking the conjugate excitation. This changes the labelling convention and must be tracked when comparing other conserved quantities.

The charge matrices themselves occur in [Boyle Smith and Tong, §2.2, equation (2.10)](https://arxiv.org/pdf/2005.11314#page=13). Our use here is an explicit recipe for two finite-occupation chains, their seam angles and the complete integer lattice. There is no priority claim.

## 2 · Recover the microscopic parameters

Write $z=R_1+iR_2$ and $w=L_1+iL_2$. For the zero quadruple use $m=1,n=0,a=b=0$. Otherwise multiply $w$ by a unit from $`\{1,i,-1,-i\}`$ so that

$$
z=(m+in)(a+ib),\qquad w=(m-in)(a+ib)
$$

with coprime integers $m,n$ of opposite parity. Then

$$
R=(ma-nb,na+mb),\quad L=(ma+nb,-na+mb),\quad K=m^2+n^2.
$$

Both squared lengths equal $K(a^2+b^2)$, giving necessity.

**Existence and algorithm.** For $z+w\ne0$, $(z-w)/(z+w)$ is purely imaginary by equal lengths. Write it as $in/m$ in lowest terms with $m>0$. The two integers before reduction can be taken as $|z|^2+\Re(z\bar w)$ and $\Im(z\bar w)$. If both are odd after reduction, replacing $w$ by $iw$ gives the new tangent $(n-m)/(m+n)$. When the denominator is nonzero its numerator and denominator have greatest common divisor 2, and after division their sum is odd. If the denominator vanishes, use $-iw$ instead. The four unit choices also handle an initially vanishing sum.

Now $m(z-w)=in(z+w)$, so $d=(z+w)/m$ is a Gaussian integer by coprimality. Since $2z=(m+in)d$ and the multiplication matrix has odd determinant $K$, both coordinates of $d$ are even. Set $a+ib=d/2$. This proves the factorization. The greatest common divisor of all four charges is $\gcd(a,b)$, since the four coefficient vectors generate $\mathbb Z^2$. Indeed their two-row minors include, up to sign, $K,2mn,m^2-n^2$, whose gcd is one.

Choose $t$ even modulo $2K$ by $tn\equiv m\bmod K$. For $K>1$ the inverse of $n$ exists modulo $K$ and $tm\equiv-n\bmod K$ follows. For $K=1$ take $t=0$. In the ring put

```math
\Delta=-\cos\!\left(\frac{\pi}{2K}\right),\qquad
\theta=\pi t/K,\qquad Q=aN_1+bN_2.
```

Use integer onsite weights $a n_{1j}+b n_{2j}$ and subtract the reference background globally. The onsite action is faithful exactly for coprime $a,b$. With both odd its rotation by $\pi$ is fermion parity before subtracting the background. Two number conservations are built in. Specifying one physical charge does not erase the second.

| Right | Left as supplied | Left after rotation | $(m,n)$ | $K$ | $t$ | $(a,b)$ |
|---|---|---|---|---:|---:|---|
| 3, 4 | 5, 0 | 5, 0 | 2, 1 | 5 | 2 | 2, 1 |
| 5, 12 | 13, 0 | 13, 0 | 3, 2 | 13 | 8 | 3, 2 |
| 1, 8 | 4, 7 | −7, 4 | 3, −2 | 13 | −8 | −1, 2 |

The [complete bounded search](charges.txt) checks 46,209 ordered solutions in $[-32,32]^4$ including zero, negative charges, nonfaithful actions and relabellings. That count is a regression test. The proof above covers unbounded integers.

## 3 · Why no field labels are lost

Write $\epsilon(x,y)=(y,-x)$. The assumed twisted-chain zero modes have

$$
W=KJ-t\epsilon N,\quad J\equiv N\bmod2,\quad
p_{R,L}=(N\pm W)/(2\sqrt K).
$$

For $h=+1$ take $N=(m,-n),(n,m)$. For $h=-1$ take $N=(m,n),(-n,m)$. Set $J=(hN+t\epsilon N)/K$. Both congruences above give integrality and $K$ odd, $t$ even give the required parity. Now $W=hN$, so that one of the two momenta vanishes and the other has norm one. Each same-direction pair is orthogonal. For $K>1$ each residual $|W_i|/K<1$ selects the unique minimizing current at fixed $N$ in this quadratic spectrum. For $K=1$ ties are possible.

In integer coordinates $r=(N+J)/2,\ l=(N-J)/2$ the bilinear form is

$$
r\cdot r'-l\cdot l'=(N\cdot J'+J\cdot N')/2.
$$

The twist terms cancel by antisymmetry. For our four columns the pairing is $(h+h')N\cdot N'/(2K)$, hence $C^T\eta C=\eta$ with $\eta=\mathrm{diag}(1,1,-1,-1)$. The inverse $\eta C^T\eta$ is integral. Thus the generators fill the whole label lattice. No finite-index approximation is involved.

## 4 · Costs and limits

For fixed $N$, a strictly local operator shifting these occupations is available. Put $|N_1|$ insertions on the sites starting at zero and $|N_2|$ on the last sites ending at $L-1$, using creation or annihilation according to sign. Take $L$ large enough that the blocks are disjoint. In the change of $B$ in [Ring §5](Ring.md), every affected prefix or suffix lies inside these two adjacent blocks. Dressing this product by $U O U^\dagger$ therefore keeps its support there. In the separated basis the matrix element factors into two single-chain form factors up to a fixed ordering sign. This does not prove a nonzero leading amplitude. The shorter 3450 probes in Ring use a special arrangement instead.

For every fixed assignment the dimer gap is positive. As $K$ increases it behaves as $G\pi^2/(16K^2)$. The support size can grow too. There is no uniform energy margin over all charges. See [the tuning test](Readout.md) for the cost of phase errors.

**Inference for the programme.** Even a highly constrained construction can realize all these assignments. Recovering 3450 demonstrates consistency. Selection of any one assignment would need a further principle or data. This also limits the force of an argument based solely on the apparent improbability of recovering one familiar set of integers.
