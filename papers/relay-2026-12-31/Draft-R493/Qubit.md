# A complete accuracy curve for a borrowed qubit

**Daniel John Murray · R493 · Written proof · 31 December 2026**

[Guide](README.md) · [Numerical construction](device.py) · [Output](device.txt) · [Scalar inequalities](Curve.lean)

## The experiment

Take the [four-site clock](../Draft-R490/Grid.md). In the energy basis with $r=\sqrt5$, put
$$
 p=(5-r)/10,\quad q=(5+r)/10,\quad p+q=1,\quad pq=1/5,
$$

```math
 A=\sqrt p\,|0\rangle+\sqrt q\,|r\rangle,\qquad
 B=\sqrt q\,|1\rangle+\sqrt p\,|1+r\rangle .
```

The two equally likely messages are $(A\pm B)/\sqrt2$. The reader may use a single independent two-dimensional reference in any state $c$, with any Hamiltonian. All other fresh resources are stationary. Take an additive-energy conserving isometry, keeping all discarded degrees of freedom, and any invariant binary readout on the rest. See [R491](../Draft-R491/Main.md) for the model. Return the qubit. Test its prior-averaged marginal $c'$ by trace distance $`\delta=\tfrac12\|c'-c\|_1`$. This constraint allows correlations. It differs from [R492's probability of failing a pure-state projection](../Draft-R492/Test.md).

For permitted distance $0\le e\le1$, write $h=\min(e,(1-\sqrt{3/5})/2)$ and $u=h(1-h)$. Then the exact maximum probability of success is
$$
 \boxed{\displaystyle P_{\rm best}(e)=\frac12+\sqrt{u(1-5u)}.}
$$
A pure balanced qubit of gap one attains the entire curve. Allowing initial mixing, different spacings, hidden discarded systems and general invariant readouts gives no gain. The plateau begins at $`e_*=(1-\sqrt{3/5})/2`$. The maximum then equals $1/2+1/(2\sqrt5)$. This is a single-use statement under an average marginal constraint. The same answer holds for the stronger requirement of meeting the trace-distance budget on each message separately.

## 1. All possible matching pairs

Put $g$ equal to the positive gap of the reference and $z=|c_{01}|\le1/2$ in the energy basis. A zero gap cannot help. Let $O$ be twice the yes effect minus the identity on the rest. It commutes with residual energy and is a contraction. By subtracting the two message states the contrast $D$, the absolute difference in yes probabilities, is the absolute real part of the off-diagonal matrix element between bands for $O$, averaged over the reference. Accuracy after choosing the labels is $(1+D)/2$.

Only matches between an $A$ energy and a $B$ energy at distance $g$ can contribute. Their total energy must coincide when the lower signal is paired with the higher reference and vice versa. The possible lists of squared amplitudes $(P_i,Q_i)$ on the two signal levels in band order are

| Gap | Pairs | Total weight $W=\sum_i(P_i+Q_i)/2$ |
|---|---|---:|
| $1$ | $(p,q),(q,p)$ | $1$ |
| $r-1$ | $(q,q)$ | $q$ |
| $1+r$ | $(p,p)$ | $p$ |

Any other gap gives zero contrast. No signal energy is reused in a list. Write $\sin^2\alpha_i,\sin^2\beta_i$ for the probabilities with which the matched inputs respectively leave the reference in its opposite energy, with angles in $[0,\pi/2]$. Splitting the matrix element by final reference label and applying Cauchy–Schwarz gives
$$
 D\le z\sum_i\sqrt{P_iQ_i}\sin(\alpha_i+\beta_i).
 \tag{1}
$$

The mean message has gaps only $0,\pm r$. For the gaps in the table neither $g$ nor $2g$ equals $r$. An output reference coherence of oriented gap $g$ can therefore come only from the same input reference coherence and diagonal signal terms. A contributing product frequency must be a sum of an element of $`\{0,\pm r\}`$ and one of $`\{0,\pm g\}`$. For each signal energy the coefficient of the initial reference coherence is the inner product of the two residual vectors obtained by retaining each initial reference label. Their norms are at most one, and the norm on the matched input is the appropriate cosine. The diagonal probabilities in the mean are half the squared band amplitudes. Consequently

```math
 \delta\ge |c'_{01}-c_{01}|\ge z-|c'_{01}|
 \ge \frac z2\sum_i[P_i(1-\cos\alpha_i)+Q_i(1-\cos\beta_i)].
 \tag{2}
```

The first inequality follows by diagonalizing a traceless Hermitian two by two difference. Neither estimate requires a pure reference.

## 2. The two-pair envelope

Put $w_i=(P_i+Q_i)/2$, $\kappa_i=P_i Q_i/w_i^2$ and $s_i=\alpha_i+\beta_i$. At fixed $s_i$,
$$
 P_i\cos\alpha_i+Q_i\cos\beta_i
 \le |P_i+Q_i e^{\mathrm i s_i}|=2w_i\sqrt{1-\kappa_i\sin^2(s_i/2)}.
$$
This is the real part bound after multiplying by $e^{-\mathrm i\alpha_i}$. Hence the pair costs at least $zw_i t_i$ and contributes at most $2zw_i f_{\kappa_i}(t_i)$ to contrast, where
$$
 t_i=1-\sqrt{1-\kappa_i\sin^2(s_i/2)},\quad
 f_\kappa(t)=\sqrt{v(1-v/\kappa)},\qquad v=2t-t^2.
$$
At the first maximum $v=\kappa/2$, freeze $f_\kappa$ at its peak for all larger $t$. This gives a nondecreasing concave upper envelope on $t\ge0$. Indeed $v$ is increasing and concave up to the chosen point. The quadratic $v(1-v/\kappa)$ is concave and increasing there, as is the outer square root on nonnegative inputs. The constant extension preserves concavity. Use this extended meaning below.

For $g=1$ both pairs have $\kappa=4/5$. Jensen's inequality with weights $2zw_i$ and the remaining probability at zero, using (1) and (2), gives
$$
 D\le f_{4/5}(2e).
 \tag{3}
$$
The weights sum to $2z\le1$ and their mean argument is at most $2\delta$. Substituting $v=4e(1-e)$ up to the first maximum proves the proposed upper bound in this case.

## 3. No other gap does better

In either one-pair case $\kappa=1$ and $2zw_i\le q<3/4$. Pad its weight with zero up to $w=3/4$. Jensen now gives $D\le w f_1(2e/w)$. To compare this with (3), put $t=\min(2e,w(1-1/\sqrt2))$. We have $0\le t<1/4$. Thus
$$
 [w f_1(2e/w)]^2=(2wt-t^2)(1-t/w)^2
 \le (2t-t^2)(1-\tfrac54(2t-t^2))\le f_{4/5}(2e)^2.
$$
For the first inequality the first factor increases and the second increases by $t(6-19t)/36\ge0$. For the last inequality use the constant extension after the peak and monotonicity of the envelope. This covers zero coherence too.

## 4. The device attaining the bound

Choose $g=1$ and $c=|+\rangle\langle+|$ with equal positive amplitudes. Choose $s\in[0,\pi/2]$ with
$$
 \sqrt{1-4pq\sin^2(s/2)}=1-2h .
$$
For each pair take $\alpha_i=\arg(P_i+Q_i e^{\mathrm i s})$ and $\beta_i=s-\alpha_i$. These angles are in $[0,s]$ and exchange roles in the second pair. They attain the real-part bound.

Append a pointer with degenerate energy in state zero. In each pair let $a_i,b_i$ be the matched signal-reference basis states in band order. Apply disjoint plane rotations
$$
 |a_i,0\rangle\longrightarrow
 \cos\alpha_i|a_i,0\rangle+\sin\alpha_i|b_i,1\rangle,\qquad
 |b_i,0\rangle\longrightarrow
 \cos\beta_i|b_i,0\rangle+\sin\beta_i|a_i,1\rangle.
$$
Complete each plane by the usual orthogonal rotation, leaving everything else alone. The two planes use four distinct states and conserve energy. Read the positive pointer superposition. Its centered observable swaps the pointer values, making both terms in (1) positive with the stated magnitudes. The reference populations are unchanged on the mean input since the two pairs interchange their weights and angles. The retained vectors for each signal energy are positive multiples of the same residual vector. Thus the off-diagonal element decreases by exactly $h$, and (2) is also tight. The resulting $D=\sqrt{pq}\sin s$ equals (3).

The two input bands still have disjoint supports on the joint signal and pointer at output. With pointer zero they retain the original band and with pointer one they exchange bands. Thus the cross term between the two bands vanishes on tracing out signal and pointer. Either sign returns the very same reference marginal. Conversely a constraint on each sign implies the average constraint by convexity. This proves the second assertion. Conditioning on the actual answer or requiring independence across repetitions is a different question.

The ingredients are energy selection, the trace distance of a qubit, a two-angle optimization and concavity. The result concerns the specified clock with one reference qubit. It does not certify an actual apparatus or assert a new law of nature.
