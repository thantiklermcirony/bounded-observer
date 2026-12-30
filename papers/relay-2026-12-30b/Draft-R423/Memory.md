# Does a larger protected memory remove the delay?

**Daniel John Murray · Bounded Observer R423 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [One site](Budget.md) · [Finite realization](Port.md) · [Tests](budget.py) · [Transcript](budget.txt)

A one-site detector has a severe cost at high reliability. Perhaps the problem disappears if the observer can store the excitation in any of a million distinguishable states. There is an exact answer when the task is to protect the whole input space off and release it on. It depends on **which information must survive**.

## 1. Average over an entire register

Take any finite-dimensional orthogonal projector $P$ of rank $m>0$ and $Q=I-P$. On a fixed finite space write

```math
 H_d=\begin{pmatrix}C+dI_m&B^\dagger\\B&A\end{pmatrix},
 \qquad \gamma^2=\frac{1}{m}\mathrm{tr}\, B^\dagger B .
```

Start with the uniform state $P/m$ and read whether the state has left $P$. Equivalently average the trials of **any** orthonormal basis of $P$, with equal weights. This gives the mean retention

```math
 S_d(t)=\frac1m\|P e^{-itH_d}P\|_F^2 .
```

The subscript $F$ denotes the Frobenius norm. Rotations within the register do not count as losses. Requiring success for each input separately implies success for this average. The converse is unnecessary.

**Theorem.** With the two bands, common window, and unit signal slope in [Budget](Budget.md), the same lower bound holds uniformly in $m$ and in the dimension of $Q$. The only background bandwidth needed is $`\|H_0-\lambda I\|\le J`$ on a common invariant space containing $P$. For fixed $\delta>0$ and sufficiently small $\epsilon$,

$$
 T\ \ge\ \frac{\delta\log(1/\epsilon)}{4\pi J^2\epsilon}.
$$

For any chosen $m$, tensor the [finite chain](Port.md) with an idle $m$-state register, taking $P$ to be the entire launch fibre. This achieves the same order even for every input. Hence increasing the size of the protected memory alone cannot improve the order for this task.

## 2. A determinant budget

For fixed $t>0$ let $K_z$ denote the compression to $P$ of $e^{-it(H_0-zQ)}$. For $\Im z\ge0$ it is contractive. Set $F(z)=\det K_z$. Then

```math
 \boxed{\int_{\mathbb R}-\log|\det\big((P e^{-itH_x}P)_{\mathrm{ran}\,P}\big)|^2\,dx
 \ \le\ 2\pi t\mathrm{tr}\,B^\dagger B .}
```

Here the determinant is only on the launch space. To justify the coefficient, propagate the $m$ columns of the launch isometry at $z=iy$, writing their upper and lower blocks as $U_y(s),V_y(s)$. They start at $I,0$ and remain contractive. Duhamel gives

```math
 V_y(s)=-i\int_0^s e^{-(y+iA)(s-u)}B U_y(u)\,du,\qquad
 (e^{isC}U_y(s))'=-i e^{isC} B^\dagger V_y(s).
```

Thus $`\|V_y\|\le\|B\|/y`$ and $U_y(s)\to e^{-isC}$ uniformly on $[0,t]$. After the change of variable $v=y(s-u)$ in the first integral, dominated convergence gives $yV_y(s)\to -i B e^{-isC}$ for each $s>0$. Integrating the second equality and using the same uniform bound yields

```math
 e^{itC}K_{iy}=I-\frac1y\int_0^t e^{isC}B^\dagger B e^{-isC}\,ds+o(1/y).
```

Expand the determinant at the identity. Cyclicity of the trace gives $`-y\log |F(iy)|\to t\mathrm{tr}\, B^\dagger B`$. Apply the disk argument of [Budget, section 2](Budget.md) to the scalar $F$. On the real line the shifted and unshifted determinants differ only by a phase. This proves the display.

The arithmetic mean of squared singular values is at least their geometric mean. Consequently

```math
 \int_{\mathbb R}-\log S_x(t)\,dx\le2\pi t\gamma^2,\qquad
 \delta\log(1/\epsilon)\le\pi t\gamma^2
```

for a successful on-band observation. The determinant counts losses of independent register directions. The factor $m$ cancels in the bound per input.

## 3. Two possible inspections at zero

Let $U=e^{-itH_0}$ and $W=e^{-i(t+h)H_0}$. If $S_0$ is at least $1-\epsilon$ at both times, then

```math
 \|Q U^\dagger W P\|_F
 \le \|Q U^\dagger P\|_F+\|Q W P\|_F\le 2\sqrt{m\epsilon}.
```

Indeed the cross blocks of a unitary have the same Frobenius norm by tracing the two diagonal unitary identities. Thus $1-S_0(h)\le4\epsilon$. In an eigenbasis of $H_0$,

$$
 1-S_0(h)=\frac1m\sum_{a,b}|P_{ab}|^2
          [1-\cos((E_a-E_b)h)] .
$$

The corresponding squared-frequency sum without $1/m$ is $`\|[H_0,P]\|_F^2=2\|B\|_F^2`$. The same chord estimate as before gives $1-S_0(h)\ge4h^2\gamma^2/\pi^2$ for $h\le\pi/(2J)$. With $\gamma\le J$ the argument of Budget finishes unchanged.

## 4. What escapes the bound?

A qubit can control a large memory from a **selected ready state**. The experiment can ask whether a remote flag changed, even if the signal qubit itself never has a definite computational value. [Spin](Spin.md) and [Relay](Relay.md) use those freedoms. They do not try to empty every state of the same subspace shifted by the signal. They do not violate the integral budget.

The proof specifies both the ensemble and the readout. It does not give a lower bound for all tasks with a signal of a given rank. In particular a single pure ready state inside a large degenerate register does not sample $P/m$. One cannot substitute the survival probability of that state into the determinant bound. These are precisely the distinctions a model of the observer must record.
