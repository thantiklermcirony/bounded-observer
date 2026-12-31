# When one record determines the motion of two

**Daniel John Murray · Bounded Observer · R505 · 31 December 2026 · Ongoing research**

[Guide](README.md) · [Lean scope](Kernels.md) · [Code](check.py) · [Checks](check.txt) · [Plain language](../Where-we-stand-R505.md)

Suppose an observer knows what every preparation of one real two-level system will do at every time. Does that settle what it will do beside another system? For a continuous time-homogeneous semigroup of real quantum channels there is an exact answer.

> **The answer is yes exactly when at least one pure state has zero instantaneous loss of purity.** In that case the contraction in the direction tangent to the state disk there fixes the missing decay rate. If every pure state loses purity to first order, a nonzero interval of different rates fits the entire one-system record.

This is a statement about extending a specified map to act with an untouched companion. Actual interactions between the two systems require a separate law. We give the interval, a measurement that reads the missing coefficient, and the physical assumptions behind both.

## 1. A matched pair of laws

Let $X$ exchange the basis states, $Z=\mathrm{diag}(1,-1)$ and $R=XZ$. Then $R^T=-R$ and $R^2=-I$. A rebit is a real two-level quantum system. Its states have the form $\rho(p)=(I+p_1X+p_2 Z)/2$ with $|p|\le1$. Define $\mathcal D_U(\rho)=U\rho U^T-\rho$ for orthogonal $U$. Consider two continuous generators at $\gamma>0$.

| Generator | Effect on the visible vector | Decay rate of $R$ |
|---|---|---|
| $\gamma\mathcal D_R/2$ | $\dot p=-\gamma p$ | $0$ |
| $\gamma(\mathcal D_X+\mathcal D_Z)/2$ | $\dot p=-\gamma p$ | $2\gamma$ |

Conjugating $X,Z,R$ verifies every entry. Both laws are ordinary random applications of orthogonal matrices at Poisson times. For any protocol using only one system through a call and a classical record across it, every conditional state on a branch is real symmetric. The two laws act identically there. Induction on recorded outcomes gives exactly the same transcript distribution, including repeated calls, changing durations, adaptive choices and classical feedback. We assume completed memoryless calls, with no coherent control of the device or access to its environment.

Now keep one other rebit. Read the sign of $W=R\otimes R$, wait with the first rebit exposed, and read it again. At a duration where the visible contrast has halved, the first law gives **zero** chance of a changed sign and the second gives **$3/8$**. Every isolated-carrier experiment can be correct and still leave this question unanswered.

## 2. Measuring the missing number with a retained system

A real channel has the form $E(M)=\sum_i K_i M K_i^T$, $\sum_i K_i^TK_i=I$. For every two-by-two matrix $K$, both $K^TRK$ and $KRK^T$ equal $(\det K)R$. Thus

```math
E(R)=E^*(R)=gR,\qquad g=\sum_i\det K_i.
```

Here $`E^*`$ is the trace adjoint. The bound $|g|\le1$ follows from $2|\det K|\le\mathrm{Tr}(K^TK)$. The symmetric basis $I,X,Z$ and the one skew basis element $R$ exhaust all real two-by-two matrices. Consequently this one number completes the channel and fixes its tensor extension with any idle real system. The number is independent of the chosen Kraus list.

The operator $W$ is a real symmetric sign. Use a repeatable first measurement, meaning every conditional state after sign $s$ is supported in its eigenspace. The measurement can change everything else. The second read must measure the same sign accurately. If the intervening map is $E\otimes F$ with gains $g,h$ independently of the reported sign, then
$$
\mathbb E[S_{\rm after}\mid S_{\rm before}=s,\text{ earlier record}]=sgh.
$$
Indeed the adjoint takes $W$ to $ghW$. This proof allows arbitrary prior correlations between the two carriers, even ones left by earlier rounds. **Keep the same two systems.** If each read is repeatable and the same intervening channel applies conditionally on the full past, the products of consecutive signs are independent binary variables of mean $gh$. Their two conditional probabilities are fixed by their mean. No promise that the carrier pair is supplied fresh is needed. There must still be a way to record the replies.

A repeatable reader is a real physical resource. For example the products $Z\otimes Z$ and $X\otimes X$ commute and their product is $W$. Projectively read both with a reversible controlled bit flip and a target-bit $Z$ read followed by reversing the gate, using a real Hadamard on each side to change basis for the other parity. Undo the basis change. The two parity projections commute, so the product of the two recorded signs is repeatable even though the apparatus also learned the individual parities. This construction assumes the projection updates and reversible joint control. It does not require an incoming calibrated Bell pair.

For a continuous semigroup $E_t$ the gains multiply and start at one. By continuity and repeated halving they stay positive. Therefore $g_t=e^{-\lambda t}$ for one $\lambda\ge0$. One nonzero duration determines this rate from the exact mean when the companion gain is known and nonzero. Otherwise the product alone need not resolve either rate. A protected companion gives $h=1$. Two independent copies of the same moving channel give $h=g_t$ and the rate follows from the positive square root. At the halving time in section 1 this second design gives flip probabilities $0$ and $15/32$.

**An exact failure.** Drive both carriers with the same Poisson sequence of $X$ and $Z$ reflections from the second generator in section 1. Each marginal has exactly the second visible law and hidden rate $2\gamma$. Every simultaneous reflection commutes with $W$. The sign never changes. A protected companion and two independently driven carriers are alternative physical requirements. The latter cannot be checked from the two marginal responses alone. This is also why this result does not create an independently shared reference between two laboratories.

## 3. Which hidden rates are possible?

Suppose the visible equation is $\dot p=A p+v$, and put

```math
D=-\tfrac12(A+A^T),\quad T=\mathrm{tr}\,D,\quad
r(p)=p^TDp,\quad k(p)=T-r(p),\quad f(p)=v^Tp .
```

On the unit circle, the initial rate of loss of $\mathrm{Tr}(\rho^2)=(1+|p|^2)/2$ is $r(p)-f(p)$. Inward motion requires $r(p)\ge |f(p)|$ everywhere by testing opposite points. Take this as a hypothesis for the rest of the proof. Section 4 establishes its sufficiency. The disk here comes from positivity of real two-by-two matrices. It is a space of states. No metric of physical space is inferred from it.

**Exact interval.** The set of possible $\lambda$ is
$$
\boxed{\quad \bigcap_{|p|=1}
\left[k(p)-\sqrt{r(p)^2-f(p)^2},\
      k(p)+\sqrt{r(p)^2-f(p)^2}\right].\quad}
$$
Equivalently, with $t=T-\lambda$ it is the set where

```math
G(\lambda)=
\begin{pmatrix}2D-tI&v\\v^T&t\end{pmatrix}\succeq0.
```

To see equivalence, take all quadratic forms on vectors $(mp,z)$. Each two-by-two compression has diagonal $2r-t,t$, off-diagonal $f$, and determinant $r^2-f^2-(\lambda-k)^2$. Its trace is $2r\ge0$, so the determinant test is sufficient, including the zero case.

**Necessity for a channel semigroup.** For a small positive duration $h$ write its exact Kraus matrices as $K_i=\alpha_i I+x_iX+z_iZ+w_i R$. Write $P_h$ and $v_h$ for the visible linear part and offset. Set $D_h=I-(P_h+P_h^T)/2$, $\lambda_h=1-g_h$. Trace preservation and direct multiplication give

```math
\begin{aligned}
D_h&=2\sum_i\begin{pmatrix}z_i^2+w_i^2&-x_i z_i\\-x_i z_i&x_i^2+w_i^2\end{pmatrix},\\
v_h&=4\sum_i w_i(z_i,-x_i)^T,\qquad
\lambda_h=2\sum_i(x_i^2+z_i^2).
\end{aligned}
```

In particular the matrix $G$ with these finite-step quantities is exactly $4\sum_i y_i y_i^T$ for $y_i=(z_i,-x_i,w_i)^T$. Divide by $h$ and take the limit. No smooth choice of Kraus matrices is needed.

**Sufficiency.** Factor any positive $G$ as $4\sum_i y_i y_i^T$. Use jumps $L_i=x_iX+z_iZ+w_iR$. Let $B=\sum_i L_i^TL_i$ and choose $\kappa$ to make $-2\kappa R=(A-A^T)/2$. For sufficiently small $h>0$ use Kraus matrices
$$
\sqrt h L_i,\qquad \exp(h\kappa R)\sqrt{I-hB}.
$$
They give exact trace preservation. The second Kraus matrix is $I+h(\kappa R-B/2)+O(h^2)$. Its traceless coefficients contribute only at order $h^2$ to the quadratic formulas above. The visible skew part of a single step is $-2\sum_i\alpha_i w_i R$ over all Kraus matrices and has the chosen derivative. Thus the full map is $I_{\rm map}+h\mathcal L+O(h^2)$ for the prescribed generator on the entire basis. Composing $n$ steps of size $s/n$ converges to $\exp(s\mathcal L)$. Real complete positivity and trace preservation survive that finite-dimensional limit, for example by the closed cone of real positive Choi matrices. This constructs every rate, endpoints included.

## 4. The exact point where the ambiguity disappears

Choose the direction of smallest initial purity loss, which exists by compactness. Rotate coordinates so that it is $(1,0)$. Write

```math
D=\begin{pmatrix}a&d\\d&b\end{pmatrix},\qquad
v=(u,2d)^T,\qquad \delta=a-u\ge0.
```

The second component of $v$ is $2d$ because the angular derivative of $r-f$ vanishes there. The opposite point gives $u\ge0$.

**Width theorem.** In this basis the full interval contains $[b-\delta,b+\delta]$ and lies inside $[b-\sqrt{\delta(a+u)}, b+\sqrt{\delta(a+u)}]$.

For the outer bound just use $(1,0)$ in section 3. For the inner bound let
$$
H(x,y)=(u/2)x^2+2dxy+(b-a+u/2)y^2 .
$$
For $p=(x,y)$ on the circle, $r(p)-f(p)-\delta=H(x-1,y)$. The right hand side is therefore nonnegative on every chord from $(1,0)$. Every nonvertical line through that point has a second intersection with the circle. Homogeneity and continuity give $H\ge0$ on the entire plane. In particular $d^2\le(u/2)(b-a+u/2)$. Consequently $2uH(x,y)-f(p)^2\ge0$ by expansion.

Choose $0\le h\le\delta$, set $t=u+2h$ and $\lambda=a+b-t$. For every unit $p$ the determinant from section 3 is
$$
(2r-t)t-f^2=(2uH-f^2)+4hH+2t(\delta-h)\ge0 .
$$
This proves feasibility throughout the claimed interval, including $u=0$. It proves that visible inwardness suffices for a real channel semigroup. Moreover,
$$
\boxed{\quad \text{one possible rate}\ \Longleftrightarrow\ \delta=0,\qquad
       \lambda=b\text{ in that case}.\quad}
$$
Geometrically $b=-p_\perp^T A p_\perp$ at the point of tangency, where $p_\perp$ is any perpendicular unit vector. A state can move along the circle to first order and leave it later. The theorem does not require it to stay pure or fixed. Uniqueness refers to the full real two-level channel semigroup for a given visible flow. Many physical implementations can realize it.

Both width estimates can be sharp. For zero drift with eigenvalues $a\le b$ of $D$, the interval is $[b-a,b+a]$. For $D=a I$ and drift of length $u\le a$ it is $[a-\sqrt{a^2-u^2},a+\sqrt{a^2-u^2}]$. In particular a very small positive purity loss can leave an uncertainty proportional to its square root. With finite data, equality to zero cannot generally be inferred.

### Computing both endpoints

After establishing inwardness, order the three roots of $\det G(\lambda)=0$ with multiplicities. They are real and the **largest two** are the endpoints. For a proof choose any feasible $\lambda_0$ and add $\epsilon I$ to $G$. Conjugate by the inverse square root of $G(\lambda_0)+\epsilon I$. The resulting pencil is identity plus $(\lambda-\lambda_0)$ times a symmetric matrix with two positive eigenvalues and one negative eigenvalue, by congruence with $\mathrm{diag}(1,1,-1)$. Its last two roots enclose exactly the feasible interval. Decrease $\epsilon$ to zero and use continuity of the ordered roots and intersection of the nested feasible intervals. Repeated roots can be ill-conditioned numerically. Check inwardness and positivity directly, especially near tangency.

## 5. An observation that can contradict the proposed description

For an ideal protected companion, if compatible rates run from $L$ to $U$, the change probability after duration $s>0$ must satisfy
$$
\frac{1-e^{-Ls}}2\le P(\text{change})\le\frac{1-e^{-Us}}2 .
$$
For independent identical motion on both carriers replace $s$ by $2s$. This is a prediction from the entire visible flow with no choice of a preferred hidden rate. If the two bounds agree, the visible data predict the joint statistic exactly. Outside that case an actual measurement selects a member or challenges the model. Calibrate the flow and the protection independently and propagate their errors. Correlated noise, memory in the device, incorrect dimension or readout, and time-dependent generators can all invalidate the inference.

For example, in section 1 use the protected companion at the preselected halving time. With ideal equipment, one flip rules out the first law. Under the second law ten unchanged comparisons have probability $(5/8)^{10}\approx0.009095$. This compares two declared possibilities. Intermediate rates remain possible. A hardware study needs its own preregistered tolerance for errors. The synthetic check is not a hardware result.

## 6. Relation to earlier work and to the larger question

A local rebit measurement missing part of a composite process is established physics within this formalism. [Gilligan-Lee, section 2](https://arxiv.org/pdf/2108.11454#page=5) gives a closely related channel pair and joint observation. [Berthier, Niebel and Provenzi, proposition 5 and equations 138–141](https://arxiv.org/pdf/2606.08117#page=18) give the positive matrix of generator coefficients behind the rate test. [Heinosaari, Jivulescu, Reeb and Wolf](https://arxiv.org/abs/1205.0641) treat the broader problem of extending specified operations. We make no priority claim. The focus here is what an observer with a given memory can infer, the exact tangency and width criteria, and how a repeatable comparison reads the missing information.

R504 used independently prepared pairs to compare two laboratories. This result removes that preparation requirement for **a unilateral two-level test** by using a stored local system and repeatable joint control. It says nothing about agreement of orientation in separated laboratories. In larger dimension the skew space has more than one direction and a scalar law is generally inadequate.

A viable foundation must account for what keeps the comparison itself reliable. This calculation isolates the remaining responsibility. How can the observer establish the relevant independence, or bound its failure, using the apparatus whose motion is being inferred? The example of synchronized reflections shows exactly what a test of single-carrier motion can miss. [Three moving systems](Three.md) gives a partial answer with an observable bound on that error.
