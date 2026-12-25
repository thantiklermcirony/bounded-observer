# Through all four control pulses with a second-order equation

**Daniel John Murray · Bounded Observer · R185 · Boundary data and readout**

[Guide](README.md) · [Ordering](Order.md) · [Pulse design](Readout.md) · [Rational checks](ports.py) · [Transcript](ports.txt)

The free interval of [Order §4](Order.md) admits a common eigenbasis. The complete history does not. There is a useful property of the proposed device that makes it possible to control the error anyway. **Every change of eigenbasis occurs at a place where all instantaneous frequencies coincide.**

We keep exactly the homogeneous couplings of [Readout](Readout.md), including their counterterms and degenerate pointers. The incoming logical state is blank. We read both pointers beyond the fourth pulse. For either allowed setting, take the scale variable from $3/4$ to $9/4$. Use the second-order constraint of Order (1) with $|c|\le1/4$, now with a matrix in place of $\omega^2$ acting on all four bits. There is one common choice of ordering. We will bound the statistics in each of two prescriptions for the boundary data.

## 1. Divide only at equal frequencies

Make five successive intervals with endpoints
$$
 3/4,\quad 7/8,\quad 1,\quad 2,\quad 17/8,\quad 9/4 .
$$
The middle interval is diagonal in the logical basis. Each of the other four is diagonal in an eigenbasis of its single pulse projector. The ratio $k=\omega/\lambda$ in any one of those channels is $\sqrt{q_0(a)}$ or $\sqrt{q_0(a)}+r(a)$, including a zero extension of $r$ after its pulse ends. In the middle interval it is $\sqrt{q_l(a)}$.

The rescaled wave function $u$ and its derivative are continuous across joins, since the second-order equation has a bounded continuous coefficient. The derivative of the coefficient may jump. At a join the instantaneous amplitude coordinates $(A,B)$ of Order §2 have one scalar $\omega$ for all channels. Both components therefore transform by the **same unitary basis change**, with no mixing between the two directions. No symmetry between pulses or simultaneous diagonalization of distinct projectors is required. Inside a control interval $r$ and $r'$ are continuous even at cutoff. The estimate of Order §3 applies piecewise with integrable second derivative.

## 2. A uniform bound for the product of five transfers

Either radicand is $A_0+B_0/a+C_0/a^2$ with $`0<B_0<17`$, $`0<C_0<9`$, and at least 16 in its region of use. On the control intervals $a\ge3/4$ and the coefficient of $a^{-2}$ is below $9/2$ because only $q_0$ occurs. In the middle interval $a\ge1$. These two estimates give absolute first and second derivatives below 60 and 200 throughout their respective intervals. Differentiating the square root and allowing for the pulse, with $|r'|<0.02$, $|r''|<1$, gives
$$
 k\ge4,\qquad |k'|<8,\qquad |k''|<41 .
$$
The last inequality uses $200/8+60^2/256+1<41$. The error parameters of Order §3 therefore satisfy, on each piece of length $\ell_i$,

```math
 |b|\le b_*=\frac1{4\lambda},\qquad
 |c/a^2-Q_*|<9,\qquad D_i\le\frac{9\ell_i}{4\lambda}.
```

Here $`Q_*=k''/(2k)-3(k'/k)^2/4`$. Use the bound

```math
 \epsilon_i=\tfrac12\left[b_*+(D_i+b_*)\frac{1+b_*}{1-D_i}\right] .
```

In each scalar channel the two-by-two transfer differs entrywise by at most $\epsilon_i$ from the two opposite reduced phases, so the operator norm error is at most $2\epsilon_i$. Orthogonal direct sums use the maximum of these norms. Unitary changes of basis at the joins preserve them.

The ideal product is block diagonal on the two directions with unitaries $U_+,U_-$. Its forward entry $U_+$ includes both preparation gates, the free interval and both read gates. Expanding the product of the five perturbed factors gives the total norm bound
$$
 \delta=\prod_i(1+2\epsilon_i)-1 < 0.00004 .
$$
This is uniform in the fixed choice of setting and in any input reference carried as an identity. The use of the same basis on both directions is important. One need not identify $U_-$ with the adjoint of $U_+$.

## 3. From current to recorded signs

Write the actual transfer as $`\left(\begin{smallmatrix} A&B\\ C&D\end{smallmatrix}\right)`$ in forward and backward coordinates at entrance and exit. Polarization of the conserved current gives preservation of the form $\mathrm{diag}(I,-I)$. Each block differs from its ideal counterpart in norm by at most $\delta$.

**Two-boundary transmission.** Set the backward input at the exit to zero. Then the reflected operator is $-D^{-1}C$ and the transmitted one is $A-BD^{-1}C$. Since $D^\dagger D=I+B^\dagger B$, the inverse has norm at most one. The reflection probability is at most $\delta^2$. The transmitted operator differs from $U_+$ by at most $\delta+\delta^2$. Count reflections as losses. For any pointer effect between zero and identity, the probability error is at most $2(\delta+\delta^2)$ by the contraction bound on the transmitted operator. No postselection is needed.

**Positive-current Cauchy data.** Set the initial backward component to zero. The exit evaluation up to the common frequency normalization is the matrix $R=A+C$. It differs by at most $2\delta$ from $U_+$. Use the polar part of this evaluation matrix as the map from initial data to the exit readout. The positive factor has singular values in $[1-2\delta,1+2\delta]$, so replacing $R$ by its unitary polar factor changes it by at most $2\delta$. The final unitary differs by at most $4\delta$ from $U_+$. Event probabilities therefore differ by at most $4\delta$ by pure-state trace distance and convexity.

The reduced model has win probability greater than $0.9802$. Indeed both cosine arguments after period and sign adjustment in [Return](Return.md) have magnitude below $0.2821$. Using the cosine series lower bound through the negative sixth-order term suffices. Both boundary prescriptions therefore still give **win probability above 0.98 for the complete four-pulse experiment** in this model. The [certificate](ports.py) checks the rational inequalities. This statement includes the specific volume-dependent readout couplings. It leaves their realization in a spatially local laboratory open.
