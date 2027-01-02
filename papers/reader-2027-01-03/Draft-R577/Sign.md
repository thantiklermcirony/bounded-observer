# A pulse that would reveal a fourth direction

**R577 · A bound with no assumption on the number of hidden modes**  
[Lean certificate](Sign.lean) · [Compiler record](Sign-log.txt) · [Matrix tests](signcheck.py) · [Results](signcheck.txt) · [The same sign at a partner wave](Opposite.md)

A three-axis system can look perfect when prepared one particular way, even if a fourth axis exists. We find an obstruction to keeping the same appearance under changes of preparation. The central bound is **one eighth**. This is a signed interference score, not a return probability. It applies to calibrated pulses and admits a sharp four-direction example.

## 1. Assumptions and what is being counted

Let $u\mapsto L(u)$ be a real-linear family of Hermitian operators on a complex Hilbert space. Take a unit launch $g$. Start with no lengths on the real finite-dimensional input space $V$. Define

```math
 q(u,v)=\mathrm{Re}\,\langle L(u)g,L(v)g\rangle.
```

Use the convention that inner products are linear in the second entry. Count independent pulse directions for which $q$ is positive definite. If a launch misses a direction completely, this construction cannot recover it. When identifying inputs modulo a kernel, specify the actual linear representatives used for subsequent tests. A dark difference on $g$ could affect later steps. Write $|u|^2=q(u,u)$.

For the simple version impose a **gain calibration**

```math
 \|L(u)z\|\le |u|\,\|z\|.
```

It is sufficient to assume this on the relevant cyclic sector, the span of the launch and all states obtained by applying words of generators. Section 3 supplies a weaker pair of measurements. In the simple version each unit pulse reaches its largest gain at the same launch. Since $I-L(u)^2$ is positive for unit $u$, equality at $g$ implies $L(u)^2g=g$. Polarize to get

$$
 (L(u)L(v)+L(v)L(u))g=2q(u,v)g.
$$

This last equation only holds on the launch by this argument. We allow hidden modes to behave differently on every other input.

Choose three calibrated orthogonal unit directions $a,b,c$, with $A,B,C$ their generators. Three independent controls are a lower bound supplied by the instrument. Alternatively a nonzero alternating triple on arbitrary inputs supplies the lower bound. The imaginary expectation of an ordered triple is alternating, because adjacent repeats reduce to a real expectation by the launch identity and a repeated outer letter gives a Hermitian sandwich. One can then orthonormalize in $q$. Reversing the order fixes the sign convention.

For a unit preparation $x$, write $X=L(x)$. Measure

```math
 T=\mathrm{Im}\,\langle Cg,ABg\rangle,\qquad
 Q(x)=\mathrm{Im}\,\langle CXg,ABXg\rangle .
```

$Q$ is a real quadratic form. A contraction need not be a deterministic gate. Prepare the two paths coherently using unitary dilations whose common successful block is the stated contraction. On failure score zero, with a success flag kept coherent between paths. On success an imaginary-quadrature measurement of the path bit with matched relative phase gives expectation $Q(x)$ on the full ensemble. This requires controlled preparations and known relative phases. Independently normalizing the two output paths changes the score.

**Theorem.** If there is any fourth independent input, each unit $x$ orthogonal to the three chosen directions satisfies

$$
 Q(x)\le\beta(T)=\frac{(1+\sqrt{2(1-T)})^2}{8}.
$$

For $T=1$, that is $1/8$. Thus if the least prepared score strictly exceeds this ceiling the input space has dimension three. The dimension of the Hilbert space, existence of a separately conserved bit, invertibility on unseen states and an upper bound on the number of modes are all absent from this implication. The cost of the new route is a calibrated response to mixtures of pulses plus a test of how stable the order signal is under changed preparations.

## 2. An identity of measured powers

Use the real part of the inner product, written as a dot. Put $m=Bg$, $h=iCg$, $v=iCXg$, $w=BXg$. On an extra orthogonal unit input we have $Xm=-w$ and $Xh=-v$. Thus $T=h\cdot Am$ and $Q(x)=v\cdot Aw$. For a real number $s>0$ set

```math
 z_\pm=sm\mp 2v,\qquad
 \Delta=\tfrac12\sum_{\pm}
 \big((s^2+1)\|z_\pm\|^2-\|(sA\pm X)z_\pm\|^2\big).
```

The calibration gives $\Delta\ge0$. Expand the two paths. Their common term is $s^2 Am-2Xv$ and their opposite terms are $\mp s(w+2Av)$. Completing the squares gives

```math
 \Delta+\|s^2 Am-2Xv-(s^2+1)h\|^2+s^2\|w-2Av\|^2
 =(s^2+1)(1+2s^2(1-T))-8s^2Q(x).
```

The formal proof is [Ordered.certificate](Sign.lean). Symmetry of $A,X$ and the stated vector relations suffice. The nonnegative squares give the finite bound. Minimize $(1+1/s^2)(1+2s^2(1-T))/8$ by taking $s^2=1/\sqrt{2(1-T)}$ for $T<1$. At $T=1$ take $s$ arbitrarily large. The bound can be tested at a finite scale. With $s=2$ and $T=1$ it is $5/32$.

## 3. A finite test that allows calibration error

Here is the exact scope of [Ordered.three](Sign.lean). Let $F(x)=(a_x,b_x,c_x)$ be a surjective real-linear map into three coordinates. Typically they are the three projections in the measured metric. Let $m,h$ be unit vectors and $l,r$ any fixed vectors. Form

```math
 w=b_x l-Xm,\qquad v=c_x r-Xh,\qquad Q_*(x)=v\cdot Aw .
```

With $l=2g,r=2ig$ and the launch relations of section 1 these are the original $w,v,Q$. Otherwise measure these corrected paths themselves. They use coherent sums with fixed reference vectors. No anticommutation property is then required. For all unit $x$ test

```math
 \Delta_*=\Delta+s a_x(\|z_+\|^2-\|z_-\|^2)\ge-\delta,
 \qquad
 8s^2 Q_*(x)>(s^2+1)(1+2s^2(1-T))+\delta .
```

The adjustment uses the squared gains $s^2+1\pm2s a_x$ for the two mixed controls. If the kernel of $F$ contains a unit $x$, the adjustment vanishes and the measured relations coincide exactly with the certificate. The strict inequality is then impossible. The map is injective as well as surjective, giving the three-dimensional conclusion. This formulation takes a supplied inner product on $V$ which section 1 constructs from launch responses.

For a known finite input basis, the score matrix is recovered by polarization. The power test has degree at most four on the unit sphere, so all its coefficients can be reconstructed from finitely many calibrated superpositions or word overlaps. Certifying a lower bound over the sphere requires an actual polynomial bound or certified covering error. Checking an arbitrary finite list of rays is insufficient. If the input basis itself may be incomplete, the result concerns that accessible space only.

## 4. A statistical test without enumerating the inputs

Return to the simple gain calibration. Let $x$ be sampled from a specified distribution of unit preparations and $\rho=\mathbb E[xx^\top]$ in any $q$-orthonormal coordinates. Let $\lambda_1\ge\lambda_2\ge\cdots$ be its eigenvalues. The score matrix $H$ of $Q$ has largest eigenvalue at most one by the gain calibration. Its fourth largest is at most $\beta$ because every space of dimension four meets the orthogonal complement of the three controls. For $\beta\le1$,

$$
 \mathbb E Q=\mathrm{tr}(H\rho)
 \le \beta+(1-\beta)(\lambda_1+\lambda_2+\lambda_3).
$$

Indeed $H\le\beta I+(1-\beta)P$ for a projection onto three top eigenvectors. The trace of $P\rho$ is bounded by the three largest eigenvalues of $\rho$, by summing diagonal weights in its eigenbasis. Thus a large mean forces the sampled input variance close to some three-dimensional subspace. This statement permits arbitrarily weak extra directions. With isotropic second moments $\rho=I/d$, the most favorable mean for $d\ge4$ at $T=1$ is

$$
 \boxed{\mathbb E Q\le25/32=0.78125}.
$$

Isotropy of sampling is an extra physical hypothesis. Uniformly selecting three knobs already on a bench cannot test whether the world has other knobs. If $T=1$, the first three axes actually score one by section 6. They are unit-eigenvectors of $H$, and the unsampled power bound sharpens to

```math
 \mathbb E\|x-P_{abc}x\|^2\le\tfrac87(1-\mathbb E Q).
```

**Illustrative design.** Suppose a separate calibration guarantees $T\ge0.98$. Then $\beta\le0.18$ and an isotropic four-or-more-direction mean is at most $0.795$. Fix 384 independent trials, outcomes in $[-1,1]$, and reject this composite model if the sample mean reaches $0.95$. The one-sided Hoeffding bound is $\exp[-384(0.95-0.795)^2/2]<0.01$. This controls false rejection under the specified assumptions. The guarantee does not include the cost or error of calibrating $T$, isotropy, gain and phase readout. With a systematic score uncertainty $e$, subtract $e$ from the separation before computing the required sample number. No data from a physical system entered this example.

## 5. Why the fraction cannot be improved

On a four-state space let $S(u)=(u\cdot\sigma)\otimes I_2$ and let $g$ be a Bell vector. Write $P=gg^\dagger$, $H=P-r(I-P)$. On two copies use

```math
 L(u,t)=\begin{pmatrix} S(u)&tH\\tH&r S(u)\end{pmatrix},
 \qquad g_0=(g,0),\quad 0\le r\le1/2 .
```

The pilot metric is $|u|^2+t^2$. To see the gain bound take a unit $u$ and arbitrary scalars $b,t$ in $L(bu,t)$. Write $S=S(u)$ and $k=1-r^2$. The defect $(b^2+t^2)I-L(bu,t)^2$ has diagonal blocks $kt^2(I-P)$ and $k(b^2 I+t^2(I-P))$. The bottom-left block is $-bt(HS+rSH)$. On $g$ its parenthesis vanishes. On $Sg$ it gives $kg$. On the orthogonal complement of these two vectors it is $-r(1+r)S$, with $r(1+r)\le k$. Each resulting two-by-two block is positive semidefinite by its determinant. Thus global calibration really holds.

The first three inputs have the ordinary Pauli response on the upper copy and the fourth transfers the launch into the lower copy. The score matrix is $\mathrm{diag}(1,1,1,r^3)$. At $r=1/2$ it attains both the pointwise and isotropic ceilings. At $r=1$ every direction scores one, yet a mixed pulse has gain $\sqrt2$. Dropping the calibration would therefore give a false conclusion. A separate four-generator Clifford control has signature $(1,1,1,-1)$.

## 6. When a four-mode wave and a record follow

Assume the simple calibration, $d=3$, $T=1$ and zero launch means $\langle g,L(u)g\rangle=0$. Then $ABg=iCg$, since the two compared vectors have norm at most one. Anticommutation on the launch gives $BAg=-iCg$. Since $A$ preserves the norm of $Bg$, $A^2Bg=Bg$ and hence $ACg=-iBg$. Similarly $BCg=iAg$. Anticommutation on the launch supplies the remaining products. Together with $A^2g=B^2g=C^2g=g$ these give the entire Pauli multiplication table on $g$.

The vectors $g,Ag,Bg,Cg$ are orthonormal by the multiplication table and the zero means. Their span is invariant under each generator. Identify these vectors with $I,X,Y,Z$ in the two-by-two matrices with normalized Hilbert–Schmidt norm. The generators act by left multiplication. Right multiplication supplies a full commuting two-state record algebra and the launch corresponds to a Bell state. Every unit preparation in this space has signed response one. There is no assumption on how many modes the ambient system contains. The conclusion describes exactly the states reachable from $g$ by these controls. A commuting algebra need not be physically readable by the observer.

This last identification is a written argument. The seven Lean declarations check the power identity, inequalities and rank implication, including the exact one-eighth bound. The [matrix calculations](signcheck.txt) check independent examples. None establishes physical implementation or the identification of controls with spatial directions.

## Context

[Müller and Masanes](https://doi.org/10.1088/1367-2630/15/5/053040) give a different information-theoretic route to three spatial dimensions under assumptions about direction information and reversible interactions. [Bowles and colleagues](https://arxiv.org/abs/1801.10446) study Pauli self-testing in a device-independent setting. Here the Hermitian linear dynamics and access to ordered amplitudes are trusted inputs. [R576](../Draft-R576/Direction.md) used a total mode budget, preserved sectors and a regular pencil. No priority claim is made for these broader ideas.
