# What two nearby measurements fix

**R222 · Reconstructing a candidate energy surface on a patch**

[Guide](README.md) · [Motion](Motion.md) · [Numerical inversion](patch.py)

In a three-dimensional momentum space the seven angular conditions in Motion test the part of the cubic derivative that cannot be written as a linear form times the measured quadratic. The passage from such a vanishing cubic to a quadric has classical antecedents in affine differential geometry, including the Pick–Berwald theorem. [Cubic Form Theorem for Affine Immersions](https://archive.mpim-bonn.mpg.de/id/eprint/3879/1/preprint_1986_66.pdf) Motion gives a direct graph calculation. Here is what remains true **without** assuming the tests hold outside an accessible region.

## 1 · The identity on a patch

Assume the positive Hessian, regularity and exact triple condition throughout a connected open patch of dimension at least two. Set $q=p-p_0$, $F=E(p)-E(p_0)-\nabla E(p_0)\cdot q$, $u=\nabla F$, $A=E''(p)$ and $A_0=E''(p_0)$. The local part of Motion section 4 gives $s=(\det A)^{-1/(d+2)}$ with $s''=\mu A$ for constant $\mu$. Thus

$$
 y=s/s_0=1+\ell\cdot q+c F,\qquad c=\mu/s_0.
$$

The local equation for the energy is

$$
 \boxed{2(1+\ell\cdot q)F+c F^2=q^T A_0 q.} \tag{8}
$$

Indeed the left side has third derivative with components $2(y E_{ijk}+y_i A_{jk}+y_j A_{ik}+y_k A_{ij})=0$. Its value and derivative vanish at zero, and its Hessian there is $2A_0$. This includes $c=0$.

## 2 · Two full measurements

Measure momentum separation, velocity difference and the full Hessians at two settings connected by a line segment in the patch. Then $u\cdot q>0$ at the second setting by integration of the positive Hessian. Differentiate (8) twice to obtain

$$
 A_0q=yu+\ell F,\qquad
 A_0=y A+\ell u^T+u\ell^T+c uu^T.
$$

Choose any nonzero $n$ with $n\cdot u=0$ and let $t=n^T A n/(n^T A_0 n)=1/y$. Contract the first derivative with $q$ and use (8) to obtain $`(1+y)F=y\,u\cdot q`$. Hence

$$
 F=\frac{u\cdot q}{1+t},\qquad \ell=\frac{A_0 q-u/t}{F}.
$$

With $N=A/t-A_0=h u^T+u h^T$, $h=-\ell-cu/2$, take $b$ with $u\cdot b=1$. Then

$$
 h=Nb-\tfrac12(b^T N b)u,\qquad c=-2b\cdot(h+\ell).
$$

No absolute energy reading is required. Different choices of transverse directions or of $b$ provide checks. Very short baselines can be ill-conditioned. This result uses richer measured data than the pass or fail of two pair exchanges, which admits the impostor of Motion section 6.

At one setting a higher derivative offers a different sign test. With $Q=k^T A_0 k>0$, $C=D^3 E[k,k,k]$ and $J=D^4 E[k,k,k,k]$, the cubic and quartic terms of (8) yield

$$
 \ell\cdot k=-C/(3Q),\qquad c=4 C^2/(9Q^3)-J/(3Q^2).
$$

The value of $c$ must be direction independent.

## 3 · The global candidate and its failure conditions

Positive $c$ fixes the unique everywhere positive-$`y`$ continuation of (8),

$$
 F=\frac{\sqrt{(1+\ell\cdot q)^2+c q^T A_0q}-(1+\ell\cdot q)}{c}.
$$

The radicand stays positive and completing the square gives the massive form. Check boundedness below of the restored energy separately. For $c\le0$ there is no global continuation satisfying all of Motion's assumptions and the triple condition. A quadratic patch gives $c=\ell=0$ and passes locally. A smooth perturbation beyond any bounded observed patch can change the far-away band while preserving all local readings. Two settings **determine the candidate conditional on the patch equation**. They cannot establish the patch equation. Measured values at additional settings should be reserved to test the predicted gradients and Hessians.
