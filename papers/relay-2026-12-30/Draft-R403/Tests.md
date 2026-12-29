# A triangle test with four reading times

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Measurement proposal**

[Network theorem](Loops.md) · [Code](tests.py) · [Saved results](tests.txt) · [Lean](Loops.lean) · [Previous echo](../Draft-R402/Echo.md)

A laboratory cannot generally exclude a weak extra frequency. This test checks the consequence of the minimum-frequency hypothesis at a finite number of delays. Its principal inequality holds even away from a perfect return. No inference of an exact frequency count from finite data is required.

## 1. What to compare

Use the common evolution, tracial preparation and sign convention of the network theorem. Choose $`0<t<T`$. Define unitary increments and scores using the real inner product $`\langle U,V\rangle=\mathrm{Re}\,\tau(U^\dagger V)`$,
$$
 U_i=S_i(t)S_i,\qquad V_i=S_i(t+T)S_i(T),\qquad
 u_{ij}=\langle U_i,V_j\rangle,\quad v_{ij}=(u_{ij}+u_{ji})/2 .
$$
The score $u_{ij}$ compares the change at station $i$ during the first interval with that at station $j$ during the second. It is one exactly when these two operators agree. One minus the score is half their squared distance.

By (1) of [Loops](Loops.md), a qualifying link within a strongly connected component at its common time has $U_i=V_j$ and $U_j=V_i$. Thus $v_{ij}=1$. The same station compared with itself has, under the Clifford and signed-return hypotheses with $C(T)=0$,
$$
 u_{ii}= C(t)^2-C(t+T)C(t-T)=C(t)^2-\sigma C(t-T)^2. \tag{1}
$$
To see this, move the first of four signs cyclically through the others by the scalar anticommutator rule. The trace is the sum of three pairings with signs $+,-,+$. The last term $C(T)^2$ vanishes.

At $t=T/2$, a positive return at $2T$ gives $u_{ii}=0$ under (1). In particular $C(s)=\cos^2(s)$ with $T=\pi/2$ has this property. At $d=1$ one instead has $u_{ii}=1$ throughout. In general, whenever $d\ge2$, some interval detects a discrepancy. Otherwise $U_i=V_i$ throughout and the analytic identity continues to zero. Differentiating there gives $`\mathcal D S_i\, S_i=(\mathcal D S_i)(T)S_i(T)`$. The left side anticommutes with $S_i$, whereas the right side commutes with $S_i$ since $C(T)=C'(T)=0$. Both would be zero, contradicting motion. No uniform noise margin over all spectra follows.

## 2. The inequality

For **any** three stations,
$$
 \boxed{\quad v_{12}+v_{23}+v_{31}\ \le\
 \frac{9+u_{11}+u_{22}+u_{33}}4 .\quad} \tag{2}
$$
There is no spectral, periodicity or minimum-cost hypothesis in (2). In fact no operator product rules are required once the six unit vectors exist. Put $x_i=(U_i+V_i)/2$ and $y_i=(U_i-V_i)/2$ in the real inner product. Then

```math
 v_{ij}=\langle x_i,x_j\rangle-\langle y_i,y_j\rangle,\qquad
 \|x_i\|^2+\|y_i\|^2=1,\quad \|y_i\|^2=(1-u_{ii})/2.
```

The slack in (2) is exactly

```math
 \tfrac12\sum_{i<j}\|x_i-x_j\|^2+\tfrac12\|y_1+y_2+y_3\|^2 .
```

[Lean](Loops.lean) verifies the inequality in arbitrary finite real coordinates. The physical connection is a written argument.

If all three self scores are zero, **at least one pair has $v_{ij}\le3/4$**. If all three pairs are expected to be perfect at this shift, just an upper bound below one on the average self score already rules out their joint realization. Two exact matches make the third prediction much sharper. The equations $U_1=V_2=U_3$ and $V_1=U_2=V_3$ give $v_{13}=u_{11}$. A useful error estimate is
$$
 |v_{13}-u_{11}|\ \le\ \sqrt{2(1-v_{12})}+\sqrt{2(1-v_{23})}.
$$
Indeed bound the two directed differences by $`\|V_3-V_1\|`$ and $`\|U_3-U_1\|`$, insert $U_2$ and $V_2$ respectively and average by Cauchy–Schwarz.

For any odd cycle of length $m\ge3$ the same principle gives
$$
 \frac1m\sum_{i=1}^m v_{i,i+1}\le
 1-\frac{1-\cos(\pi/m)}{2m}\sum_{i=1}^m(1-u_{ii})
$$
with cyclic indexing. The $x$ terms are bounded by $`\sum_i\|x_i\|^2`$. For each real coordinate of $y$, the neighbor quadratic form is diagonalized by the discrete Fourier basis with eigenvalues $\cos(2\pi k/m)$, the least being $-\cos(\pi/m)$. Summing proves the claim. These are upper bounds. Achievability by a single physical evolution with specified local signs is a separate question.

## 3. Two forward experiments give the score

Write $A=S_i$, $X=S_i(t)$, $B=S_j(T)$ and $Y=S_j(T+t)$, all in the same initial frame. Start each trial in the maximally mixed state and use the same unperturbed evolution between actions.

**F.** Read the signs at the four listed times $0,t,T,T+t$ using projective measurements with the Lüders update. Take the mean product of all four outcomes. The signed measurement map is $M_X(D)=(XD+DX)/2$, obtained by subtracting the two outcome branches. Thus
$$
 F=\tfrac14\tau\big((AX+XA)(YB+BY)\big).
$$

**G.** Read at the two endpoints only. In place of the two inner reads apply $e^{-i\alpha\pi X/4}$ and $e^{-i\beta\pi B/4}$ in the initial frame, using independent fair signs $\alpha,\beta$. Physically these are local pulses of the corresponding stationary laboratory signs at the two scheduled times. Multiply the two endpoint outcomes by $\alpha\beta$ and average. Averaging one signed pulse acts by $-i[X,D]/2$, so
$$
 G=-\tfrac14\tau\big([Y,B][X,A]\big).
$$
Adding and cycling the trace gives

```math
 F+G=\tfrac12\tau(AXYB+XABY)=\mathrm{Re}\,\tau(AXYB)=u_{ij}.
```

The two traces are conjugates after a cyclic shift. The noncommutative expansion is verified by the Lean statement **reading**. The second sequence requires phase control. Omitting it generally changes the score.

## 4. A finite decision rule

Choose a directed pair uniformly among the six distinct ordered pairs. Choose F or G with equal probability and record twice its signed product. Each tracial trial gives a number in $[-2,2]$ with mean $\bar v=(v_{12}+v_{23}+v_{31})/3$. Preselect the shift, delay and triangle. With 2,400 independent trials, use the threshold $7/8$.

- For $\bar v=1$, the chance of a sample mean below the threshold is at most $\exp(-2400/512)<0.01$.
- For $\bar v\le3/4$, the chance of a sample mean at or above the threshold obeys the same bound. By (2) this includes all common models with mean self score at most zero.

These are one-sided bounded-sample estimates. For completeness, a centered trial's log moment generating function has second derivative equal to the variance under exponential reweighting, at most $4$ by the support. Its value and slope at zero vanish, so it is at most $2s^2$. Independence and the exponential Markov inequality give $\exp(-n\delta^2/8)$ for either specified tail. Use $\delta=1/8$. A calibrated systematic bias at most $\epsilon<1/8$ replaces $\delta$ by $1/8-\epsilon$.

The threshold separates these two numerical regimes only. Intermediate scores can occur. To apply (2) to measured self scores, use separate same-station sequences with their own uncertainty bounds. A failure of (2) beyond the error bars challenges the shared preparation, controls, sampling, readout or common evolution used to infer the scores. A pass does not establish frequency minimality or identify a unique Hamiltonian. These are proposed tests. All checks provided here are synthetic.
