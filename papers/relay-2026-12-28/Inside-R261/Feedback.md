# What changes when the same wave comes back?

**Daniel John Murray · The Bounded Observer · R261 · Research in progress**

[Guide](README.md) · [Replay](feedback.py) · [Output](feedback.txt)

Take a million contacts, each transferring only about $2.47\times10^{-12}$ of the probability in an isolated trial. With the same coupling strength each time, the final exterior probability can be **one** or **zero**. With a fresh outgoing mode each time it is about **0.00000247**. The distinction is whether an earlier amplitude can meet the interior again and with what phase.

## One excitation

Start with unit amplitude in one interior direction and zero outside. At each contact mix its amplitude $a$ with the amplitude $b$ in one chosen unit exterior mode by the lossless rotation

```math
\begin{pmatrix}a'\\ b'\end{pmatrix}
=\begin{pmatrix}c&-\bar s\\s&c\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix},
\qquad c=\cos\theta,\quad s=e^{i\phi}\sin\theta,\quad 0\le\theta\le\pi/2 .
```

Other modes are untouched. Interior phases and exterior unitary mixing between contacts are allowed. The number $p=|s|^2$ is the probability of transfer for input $(1,0)$. An occupied returning port changes the actual transfer.

## Three histories at the same strength

Take even $n$ and $\theta=\pi/(2n)$.

* **Aligned return.** Reuse the same exterior mode with $\phi=0$. Rotations add, giving $(\cos n\theta,\sin n\theta)=(0,1)$.
* **Reversed return.** Alternate phases $0,\pi$ on the same mode. Each second rotation inverts the first, giving $(1,0)$. An intermediate exterior amplitude was present. A detector that absorbed it would change the experiment.
* **Fresh modes.** Each contact sees a new empty mode. Earlier outputs remain orthogonal and never return to the coupling. The interior amplitude is $c^n$. The total exterior probability is

$$
P_{\rm fresh}=1-(1-p)^n=\frac{\pi^2}{4n}+O(n^{-2}).
$$

Thus the sum of isolated transfer probabilities $np$ can tend to zero while a coherent return releases the entire excitation. With fresh modes, $1-\prod_j(1-p_j)\le\sum_j p_j$ holds exactly.

## A sharp bound with feedback

Write $B$ for the norm of **all** exterior amplitudes and $\alpha=\arcsin B=\arccos |a|$. A selected exterior component satisfies $|b|\le B$. The reverse triangle inequality gives

$$
|a'|\ge c|a|-|s||b|\ge\cos(\alpha+\theta).
$$

For $\alpha+\theta\le\pi/2$ this gives $\alpha'\le\alpha+\theta$. Otherwise $\alpha'\le\pi/2$ suffices. Apply the same argument to the inverse rotation to obtain $|\alpha'-\alpha|\le\theta$. Starting inside gives

$$
\boxed{\arcsin\sqrt{P_{\rm outside}}\le
\min\left(\sum_j\arcsin\sqrt{p_j},\ \pi/2\right).}
$$

Aligned return attains equality up to a total angle of $\pi/2$. With a larger available budget one may stop there. A prescribed sequence of exact angles need not attain the cap. Two compulsory right-angle rotations on the same two modes return everything inside.

[Replay](feedback.py) evolves the three histories up to a million contacts and separately checks 240 phased contacts across five ports. Its probabilities refer to a final measurement of one excitation. They give no capacity for an arbitrary interior message. Coherent reuse requires a physical return path and enough time to traverse it. The calculation supplies no travel time, superluminal channel or mechanism for escaping a gravitational horizon.
