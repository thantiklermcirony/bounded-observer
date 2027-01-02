# Two possible preparations leave a smaller measurement cost

**Bounded Observer R569 · Conditional mathematics for review**  
[Original question](../Draft-R568/Reference.md) · [System-only optimum](../Draft-R567/Records.md) · [Pointer construction](two.py) · [Numerical checks](two.txt)

R568 left a gap between two bounds on the accuracy of a single joint record. The lower bound has the right power. With $n$ equal independent slots and the two orthogonal unit tests of R567, **the best joint RMS error for the two hidden preparations is asymptotic to $1/(2\sqrt{\pi n})$**. The optimum without access to the reference is asymptotic to $(\pi n)^{-1/4}$. Both therefore vanish, but halving the error takes about four times as many slots in the first experiment and sixteen times as many in the second.

This is a statement about the error assigned to one calibrated instrument on a specified set of inputs. It makes no assumption that a real observer can prepare either input, implement the instrument economically, or keep the record indefinitely.

## 1. An exact formula

Fix Hermitian $A,B$ on a $d$-dimensional system, with normalized trace $\tau$. Give the observer a reference of the same dimension. Write $\widetilde A=A\otimes I$ and similarly for $B$. Put

```math
 C=i[A,B],\quad H=\mathrm{sgn}\, C,\quad
 \Omega=d^{-1/2}\sum_j|j,j\rangle,\quad
 \chi=(H\otimes I)\Omega ,
```

taking the sign of zero to be positive. As in [Reference §2](../Draft-R568/Reference.md), minimize the largest of the four errors

```math
 \|(PV-V\widetilde A)\psi\|,\qquad
 \|(QV-V\widetilde B)\psi\|,\qquad \psi\in\{\Omega,\chi\},
```

over a common isometry $V$ and two commuting real output pointers $P,Q$ with finite second moments on the inputs. Write $e_{\rm two}$ for the optimum. Neither pointer is supplied the input label.

Use $E_\pm=(I\pm H)/2$ and $p_\pm=\tau E_\pm$. In each nonempty sector let $\tau_j(Z)=\tau(E_j Z)/p_j$, $s_j=\tau_j(A^2)-\tau_j(A)^2$, $t_j=\tau_j(B^2)-\tau_j(B)^2$, and $c_j=\tau|C|/(4p_j)$. For $0\le\lambda\le1$ set

$$
 S_j=\lambda s_j+(1-\lambda)t_j,\qquad
 F_j(\lambda)=\tfrac12\left(S_j-\sqrt{S_j^2-4\lambda(1-\lambda)c_j^2}\right).
$$

**The exact value is**

```math
 e_{\rm two}^2=\max_{0\le\lambda\le1}\sum_{j\in\{+,-\}} p_j F_j(\lambda)
```

with empty sectors omitted. This is one scalar maximization. For unchanged matrices it requires no optimization over reference measurements. The pure-state formula used inside each sector is established by [Chen, Wang and Yuan, equations 13–14](https://arxiv.org/pdf/2310.11925#page=4). See also [Branciard on tight error tradeoffs](https://arxiv.org/abs/1312.1857). We give the construction here to show why sectorwise optimization is attainable in the two-input problem.

## 2. Proof and finite readout

Let $\xi_j=(E_j\otimes I)\Omega/\sqrt{p_j}$. The uniform mixture of the two possible initial states is the mixture of $\xi_j$ with weights $p_j$. The $\xi_j$ are distinguished by the orthogonal projections $I\otimes E_j^T$ on the reference, and both targets preserve those sectors. In particular

$$
 \Omega=\sqrt{p_+}\xi_++\sqrt{p_-}\xi_-,\qquad
 \chi=\sqrt{p_+}\xi_+-\sqrt{p_-}\xi_- .
$$

For any instrument, averaging the two squared errors for a given target over the two inputs gives its sector-weighted cost by cancellation of cross terms. Conversely, an apparatus formed by first reading the reference sector and then applying a sector-specific apparatus has identical errors on the two inputs. The sector is an accessible flag. It reveals no information about which sign was prepared.

Fix a sector, suppress the index, and put $a=(\widetilde A-\tau_j(A))\xi$, $b=(\widetilde B-\tau_j(B))\xi$. These vectors have squared lengths $s,t$. Since $C$ is traceless, $\tau(E_\pm C)=\pm \tau |C|/2$. Hence $`|\mathrm{Im}\,\langle a,b\rangle|=c`$. Subtract the scalar target means from the pointer labels. The two resulting output vectors on $V\xi$ have real inner product by commutation. The isometry preserves all inner products of the target vectors.

For $0<\lambda<1$, put $`u=\sqrt\lambda\,a`$, $`v=\sqrt{1-\lambda}\,b`$. Minimize the sum of squared distances to $u,v$ of two vectors $u',v'$ having real inner product. The change of variables $z_\pm=u\pm i v$ gives

```math
 \|u'-u\|^2+\|v'-v\|^2
 =\tfrac12\sum_\pm\|z'_\pm-z_\pm\|^2,\qquad
 \mathrm{Im}\,\langle u',v'\rangle=0\ \Longleftrightarrow\
 \|z'_+\|=\|z'_-\|.
```

The best common length is the average of the original lengths, with directions unchanged whenever defined. The squared cost is $`(\|z_+\|-\|z_-\|)^2/4=F_j(\lambda)`$. The endpoint costs are zero. This distance argument is a lower bound in every dilation.

For attainment, do the construction in the original sector perpendicular to $\xi$, taking any perpendicular unit direction for a vanishing $z_\pm$ if needed. The all-zero case is immediate. The two approximating vectors after undoing the weights have real Gram matrix together with $\xi$. Choose an orthonormal basis of their complex span by real Gram–Schmidt and a real orthogonal rotation so $\xi$ has equal nonzero coordinates there. All coordinates remain real. Use two diagonal pointers whose entries are the respective approximant coordinates divided by those of $\xi$, adding back the target means. Extend them by zero on the orthogonal complement. These commute and realize the required actions on $\xi$. At most three joint outcomes of positive probability per sector suffice for this weighted cost.

For the minimax step the right side of the formula in §1 is a lower bound by weighted averaging. If $C=0$ the problem is exact by simultaneous diagonalization. Otherwise the concave sum is positive inside the interval and vanishes at the ends, so its maximum is interior. At a smooth maximum each optimal instrument's difference between its two squared errors equals the derivative of the weighted cost, since its affine cost line touches the minimum from above. The summed difference is zero, giving the same cost on each target. At a kink some $c_j^2=s_jt_j$ and $F_j=\min(\lambda s_j,(1-\lambda)t_j)$. Both slopes are attainable there by measuring one target exactly and reporting the mean of the other. A classical coin between the two choices of total left and right slope gives slope zero. Keeping the coin outcome is a valid dilation. The reference flag ensures the same error for each input. This proves the exact minimax statement.

## 3. The asymptotic coefficient

Use the additive family of [Records](../Draft-R567/Records.md). On independent trace slots set

$$
 A=\sum_j w_j X_j,\quad B=\sum_j w_j Y_j,\quad
 u_j=w_j^2,\quad \sum_j u_j=1,\quad h^4=\sum_j u_j^2,\quad
 D=i[X,Y],\quad T=\frac{C}{h^2}=\sum_j\frac{u_j}{h^2}D_j .
$$

Center $X,Y$ by subtracting their traces. Assume $h\to0$, the single-slot fourth moments of $X,Y,D$ stay bounded, and their second moments tend to $s,t,v>0$, respectively. These assumptions allow varying slot dimensions. Then, including the case where one term dominates $T$ or $T$ has an atom at zero,

```math
 \frac{e_{\rm two}}{h^2}
 =\frac{\tau|T|}{4\sqrt{p_+p_-}\,(\sqrt s+\sqrt t)}+o(1).
```

Here $p_\pm$ and $\tau|T|$ can vary with the system size. They are bounded away from zero. Indeed $\tau T^2=\tau D^2$ and $\tau T^4\le\max(\tau D^4,3(\tau D^2)^2)$ by expanding independent slots. Hölder gives $\tau|T|\ge (\tau T^2)^{3/2}/\sqrt{\tau T^4}$. The positive and negative parts each have mean $\tau|T|/2$, so $p_\pm\ge(\tau|T|)^2/(4\tau T^2)$ by Cauchy–Schwarz.

The key is that $s_\pm\to s$, $t_\pm\to t$, proved below. Consequently each $S_j$ in §1 stays uniformly positive, while $c_j=O(h^2)$. Expanding the square root uniformly over $\lambda$ gives

$$
 \sum_j p_j F_j(\lambda)=
 h^4\frac{(\tau |T|)^2}{16p_+p_-}
 \frac{\lambda(1-\lambda)}{\lambda s+(1-\lambda)t}+o(h^4).
$$

The last fraction attains $1/(\sqrt s+\sqrt t)^2$ at $\lambda=\sqrt t/(\sqrt s+\sqrt t)$. Taking the square root proves the claim.

If $\max_j w_j^4/\sum_j w_j^4\to0$, the scalar limit of $T$ under the trace is normal of variance $v$, by the independent bounded fourth moments. Thus $p_\pm\to1/2$, $\tau|T|\to\sqrt{2v/\pi}$, and

$$
 \frac{e_{\rm two}}{h^2}\longrightarrow\frac{\sqrt{v/(2\pi)}}{\sqrt s+\sqrt t}.
$$

For the two orthogonal unit tests of [Matrix](../Draft-R567/Matrix.md), the three variances tend to $1,1,2$ and the fourth moments are bounded in probability by the fixed-word result through degree eight. The deterministic argument applies via almost surely convergent further subsequences of these moments. With equal weights $h^2=n^{-1/2}$, giving the coefficient stated at the outset.

## 4. Why the conditional variances converge, including ties

For the pair $X,D$ use the classical auxiliary distribution assigning mass $\tau(P_x Q_z)$ to eigenvalues $(x,z)$, where $P_x,Q_z$ are their spectral projections. These masses are nonnegative by cyclicity and sum to one. This distribution correctly computes $\tau(f(X)g(D))$ for any two functions in that order. On the product of slots take independent copies. It then computes $\tau(f(A)g(T))$ by the product trace, even when $X$ and $D$ do not commute. There is no assumption of a physical joint measurement here. Its covariance is $\tau(XD)=0$ by cyclicity. The same argument applies to $Y,D$ separately.

The scalar $T$ need not be asymptotically normal. Remove a slot with largest remaining $u_j$ whenever $u_j>h R$, where $R$ is the square root of the sum of squares of the remaining $u_j$ before that removal. Such a removal decreases $R$ by at least $u_j^2/(2R)>h u_j/2$. Initially $R=h^2$, so the total removed variance weight is at most $2h$. For $h<1/2$ the procedure stops with a nonempty remainder.

In the auxiliary distribution put $A_0=\sum_{\rm kept}w_j x_j$ and $Z_0=\sum_{\rm kept}(u_j/R) z_j$ using the final $R$. Both maximal absolute coefficients are at most $h$. Their squared sums tend to one, and the variables have zero covariance across the two columns. Thus $(A_0,Z_0)$ converges jointly to independent centered normal variables of variances $s,v$. For example, for each fixed linear combination, a characteristic function expansion has total absolute cubic remainder $O(h)$ because the largest coefficient is $O(h)$ and the sum of squares is bounded. This yields the joint limit directly. Fourth moments of $A_0$ are uniformly bounded by expansion over independent centered terms.

For $k=1,2$ let $m_1=0,m_2=s$. Then

```math
 \sup_{z\in\mathbb R}
 \left|\mathbb E[(A_0^k-m_k)\mathbf 1_{\{Z_0\ge z\}}]\right|\longrightarrow0.
```

At fixed $z$ this follows by the joint limit, continuity of the limiting distribution and uniform integrability. For uniformity, take a finite grid with arbitrarily small normal probability between neighbors and beyond its extreme points. Cauchy–Schwarz bounds the change between adjacent thresholds by a bounded constant times the square root of that interval's probability. This also handles either convention at an atom. Conditional on all removed slots, the sign condition $T\ge0$ is just such a threshold on $Z_0$, even if the final $R/h^2$ is very small. Independence lets us average the uniform estimate. Finally $\mathbb E(A-A_0)^2=O(h)$ in this distribution. Cauchy–Schwarz controls the change of second moment as well as first. Thus $\tau(AE_\pm)=o(1)$ and $\tau(A^2 E_\pm)=s p_\pm+o(1)$. Dividing by the positive sector probabilities proves $s_\pm\to s$. Repeating the argument for $Y$ gives $t_\pm\to t$.

## 5. Independent controls and limits of interpretation

For Pauli $X,Y$ the commutator is $D=-2\sigma_z$. Both targets have zero conditional mean and unit conditional second moment on either sign sector for any weights, since the nonconstant terms flip one or two spins in the $z$ basis. Therefore $\lambda=1/2$ maximizes the cost. For $n$ equal weights let $S_n$ be a sum of independent uniform signs and $p_0=\Pr(S_n=0)$. Then

$$
 p_\pm=\frac{1\pm p_0}2,\qquad
 \alpha=\frac{\mathbb E|S_n|}{n}
 =2^{1-n}\binom{n-1}{\lfloor(n-1)/2\rfloor},\qquad
 e_{\rm two}^2=\frac12\sum_\pm p_\pm\left[1-\sqrt{1-\left(\frac{\alpha}{2p_\pm}\right)^2}\right].
$$

The central term follows by summing $`(2k-n)\binom nk=n\{\binom{n-1}{k-1}-\binom{n-1}k\}`$ over the positive half and reflecting. The first two errors are $1/\sqrt2$ and $\sin(\pi/8)$. At large $n$ the coefficient $`\sqrt n\,e_{\rm two}`$ tends to $1/\sqrt{2\pi}$. The [script](two.py) constructs full commuting pointers on both actual vectors for one to four spins, unequal weights, six random complex pairs and a commuting control. It also evaluates the separate counting formula through $n=16384$. Results appear in [the transcript](two.txt).

The normal coefficient is not universal. Give one Pauli slot squared weight $1/(m+1)$ and distribute the rest equally among $m^3$ others. Now $h\to0$, but the first slot dominates $T$ in mean square, which approaches a variable taking the two values $\pm2$ equally often. The limit of $e_{\rm two}/h^2$ is $1/2$. The last checks in the transcript use exact binomial counts for this case. They evaluate $\mathbb E|m^2 z_0+S_{m^3}|=\mathbb E\max(m^2,|S_{m^3}|)$ by averaging the first sign $z_0$.

These estimates use the state-dependent RMS criterion, unrestricted access to both registers, and known target operators. The flag is a spectral measurement of the sign on the reference, which may be expensive. The construction need not approximate each spectral projection with the same accuracy. No door query bound or physical mechanism preparing the sign reference follows from it. Averaging over the full hidden reference frame of [R568 §3](../Draft-R568/Reference.md) remains more demanding than the two-state test.
