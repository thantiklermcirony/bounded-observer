# Which comparisons protect the third step?

**R518 · Written result and counterexample**

One reference can steer every decomposition of the input and keep its own marginal exactly unchanged, yet the third step can miss by order $\delta^{1/4}$. Here $\delta$ measures the excess of the three-input sign product over $-1/8$. There is a sharp distinction between separate tests on a single shared record and tests that bring two such records together. One additional scalar inequality of the latter kind suffices for order $\sqrt\delta$ in the qubit model below.

[Numerical check](rival.py) · [Output](rival.txt)

## 1. The measurement interface

Local systems are ordinary qubits. Independent local preparations and their local swap comparisons use the usual laws. For a shared system permit every Hermitian matrix $W$ of trace one satisfying
$$
\mathrm{Tr}[W(E\otimes F)]\ge0\qquad(E,F\ge0).
$$
These are the normalized elements of the maximal tensor cone of the two local state spaces. Product effects and their positive sums are allowed, including local measurements with classical communication. The local operators conditional on any remote outcome are positive. The marginals are ordinary states. Product data separate the entire 16-dimensional real space. This last property concerns tomography, without assigning every reconstructed matrix the status of an effect.

Every positive trace-preserving map $T$ on one qubit acts consistently here by $T\otimes\mathrm{id}$. Move it to the adjoint on $E$ to prove the inequality, and take $E=I$ to prove invariance of the entire reference marginal. The input $\Phi=|\Phi^+\rangle\langle\Phi^+|$ with $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$ steers the local substate $F^{\mathsf T}/2$. Consequently every decomposition $\sum_j X_j=I/2$ is obtained with reference effects $2X_j^{\mathsf T}$. After the step each conditional substate is exactly $T(X_j)$. Ordinary purification states also give complete input steering for other marginals.

Complete steering here concerns the **input** and correct transport of every steered substate. Requiring a fixed output to steer every decomposition of its new marginal is stronger. With a full-rank output marginal that would force the image of the positive cone under $T$ to cover the full cone, by scaling any positive operator into the marginal's order interval. In equal dimension the map would then have a positive inverse.

The model specifies a restricted interface. It admits any number of independent single-pair tests. It does not assert closure under arbitrary joint operations on the halves of different shared records. In particular, allowing an ordinary local swap on independent standalone inputs does not guarantee its extension when both inputs have remote partners. Section 3 locates the precise failure.

## 2. A positive step with a large miss

Use unit Bloch vectors $p,q,r$ in a plane at angles $-2\pi/3-\theta,0,2\pi/3-\theta$, respectively, for small $\theta>0$. Put $U,V$ along $p+q,p-q$, and $U',V'$ along $q+r,q-r$, taking unit vectors in the indicated directions. Write
$$
p=aU+bV,\quad q=aU-bV=cU'+d_0V',\quad r=cU'-d_0V'.
$$
Define $s=d_0/b$, $t=s^2a/c$, $v=\sqrt{s^2-t^2}$. In the input and output frames above, with the same plane normal, take
$$
T(X,Y,Z)=\big(c+t(X-a),\ sY,\ v(X-a)\big).
$$
Its homogeneous extension preserves trace. It sends $p$ to $q$ and $q$ to $r$. The output squared length is exactly $1-s^2+s^2(X^2+Y^2)$, proving positivity. Its affine offset $d$ has $|d|^2=1-s^2$, orthogonal to both nonzero columns of its linear part $L$. Those columns are orthogonal of length $s$.

For consecutive states with Bloch vectors $p,q,r$, the ideal swap statistic gives
$$
h^2=8\delta=|p+q+r|^2+\sum_{x=p,q,r}(1-|x|^2).
$$
In this example $h=2\sin(\theta/2)$ and $1-s^2=\sqrt3\sin\theta/[1-\cos(2\pi/3+\theta)]$. Since $v=s\sqrt{1-s^2}/c$ and $U\cdot r-a\to-3/2$, the third output has a normal component of order $\sqrt\theta$. The trace distance to the initial state is half the Bloch displacement. It is of order $\delta^{1/4}$, using also $|T(r)-p|\le2h+3|d|$ from the affine sum identity. All single-pair tests of section 1 remain well-defined.

## 3. One additional two-copy check

Prepare two independent maximally entangled pairs in the same apparatus context. On the second apply a half-turn to the input qubit about the normal $W$ to the input plane. Apply the same local step to the two input qubits. Denote the resulting shared records by $W_+$ and $W_-$. The two reference marginals are $I/2$ and the stepped marginals both have Bloch vector $d$.

Compare the two stepped halves by swap and, separately, compare the two references by swap. **Require the joint probability of two negative signs to have the ordinary independent-copy swap formula.** No survivor is needed. Expanding the two antisymmetric projectors gives

```math
\begin{aligned}
p_{--}
&=\tfrac14\left[1-\tfrac12(1+|d|^2)-\tfrac12+\mathrm{Tr}(W_+W_-)\right]\\
&=\tfrac1{16}\left[1-|d|^2-|LU|^2-|LV|^2+|LW|^2\right].
\end{aligned}
```

For the second line expand the entangled input as $(I\otimes I+\sum_i \sigma_i\otimes\sigma_i^{\mathsf T})/4$ in the orthonormal input frame. The half-turn reverses exactly the first two correlations. Both records must use the same calibration of the reference. The expansion uses the fixed product of the two shared records and the action of the local swap effects on that product.

For section 2 this formula would give **$-s^2/16$**. This is a contradiction with the extension, never a predicted physical frequency. Each local laboratory has used an effect on two halves. Their product across laboratories is outside the separate single-pair test family.

Alternatively, if an R514 comparison of whole shared records is available, with the trace pairing fixed by the 16 product probes and no hidden residual, its nonnegative overlap already excludes this family for small $\theta$. The overlap would be $(2-3s^2)/4$. A generic binary sign can have negative mean. The nonnegative overlap follows from the stronger comparison laws in this alternative.

## 4. Why this one inequality suffices for the stronger rate

Now let $T(x)=d+Lx$ be any positive trace-preserving qubit step with $q=T(p),r=T(q)$, including mixed inputs. For $h\le1/64$ set $P=p/|p|$, $Q=q/|q|$ and choose $U,V$ along $P+Q,P-Q$. The extra check uses the normal $W$ of this plane. Write
$$
H=(1-|d|^2)I-L^{\mathsf T}L,\qquad H_A=A^{\mathsf T}H A.
$$
Testing the ball at opposite unit vectors gives $H_A\ge2|d\cdot LA|$ for every unit $A$, so $H$ is positive semidefinite. Allow the scalar expression for $p_{--}$ in section 3 to be bounded below by $-\epsilon$, for instance from uncertainty in the extension formula. Equivalently,
$$
H_W\le H_U+H_V+16\epsilon .
$$

Here is an explicit estimate. Put $a=|P+Q|/2$, $b=|P-Q|/2$, and

```math
F(x)=1-\tfrac12\sum_{\pm}|T(xU\pm\sqrt{1-x^2}V)|^2
=H_V+(H_U-H_V)x^2-2x\,d\cdot LU\ge0 .
```

The normalization errors of $p,q$ sum to at most $h^2$. Since $`\|L\|\le1`$, it follows that $F(a)\le3h^2/2$. Both $|P+Q|$ and $|T(P)+T(Q)|$ differ from one by at most $\lambda=h+2h^2$, by comparing with $-r$ and $-p$ respectively. Consequently $a^2\ge0.24$, $4b^2\ge2.95$ and
$$
4b^2(1-|LV|^2)=4F(a)+|T(P)+T(Q)|^2-|P+Q|^2\le4h+14h^2 .
$$
Thus $H_V$ and $|d|^2$ are each at most $1.5h$. Using $F(a/2)\ge0$ gives $(H_U-H_V)a^2\le2[F(0)+F(a)]$ and hence $H_U+H_V\le16h$. The extra check yields $`\mathrm{tr}\,H\le32h+16\epsilon`$.

If $`|d|^2+\mathrm{tr}\,H\le3/4`$, the smallest singular value of $L$ is at least $1/2$. Then $`|d|\le2|L^{\mathsf T}d|\le\mathrm{tr}\,H`$. Otherwise $33.5h+16\epsilon>3/4$, so $64h+32\epsilon>1$ in this range. For $h>1/64$ the trivial distance bound also suffices. Combining the cases yields

```math
\boxed{\quad \tfrac12|T(r)-p|\le \min\{1,\ 64\sqrt{8\delta}+32\epsilon\}.\quad}
```

The constants are conservative. The exact check supplies the square-root rate without certifying complete positivity. For example a transpose has $H=0$ and passes the scalar check. The proof gives one sufficient extra constraint for an aligned plane, with no global claim of minimality. If the plane varies between hidden contexts, a single unaligned half-turn does not implement this hypothesis.

## 5. Relation to the earlier assumptions

R511 distinguishes a fixed product span from a test of joint returns. Here even perfect product tomography leaves the allowed effects on two records unspecified. R512's interacting-control hypotheses would permit entangled probes that the maximal cone cannot support. R513 and R514 use consistent calibrations or positive cross-comparisons between different records. The restricted interface in section 1 does not have these extensions. There is no counterexample here to those stronger theorems, or to the usual quantum prediction with completely positive local dynamics.

The two-copy calculation assumes fresh independent copies conditional on the same context, a common action of the step on both, and a common reference convention. Changing a hidden convention between the two preparations can change the cross term while preserving each record's separately calibrated statistics. Checking actual joint frequencies against the formula is substantive. Nonnegativity of an unrelated pair of recorded bits would impose no constraint on the channel.

**An explicit calibration failure.** In the rival choose the reference axes so transposition reverses the $V$ correlation. Mix two equally weighted sectors, one using the usual maximally entangled input and one using its reference partial transpose. Both inputs belong to the maximal cone and steer completely when the sector is known. If the sector is hidden, the $V$ correlation cancels. Also $LW=0$ in the rival. The pooled stepped records are therefore
$$
\overline W_\pm=\tfrac14[(I+d\cdot\sigma)\otimes I
\ \pm (LU)\cdot\sigma\otimes\sigma_U^{\mathsf T}].
$$
These outputs really are separable quantum states. They mix the two local directions $d\pm LU$ with orthogonal reference labels. Plugging the two independently pooled outputs into the swap formula gives $(1-|d|^2-|LU|^2)/16=0$, hiding the negative value. This example concerns the danger of assigning a full calibration to an averaged table. The pooled input loses a steering direction, and the calculation supplies no consistent extension of the forbidden two-copy test conditional on a common sector.
