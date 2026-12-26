# What the decay rates forget

**Daniel John Murray · The Bounded Observer · R209 · Research draft**

[Guide](README.md) · [Quantitative check](memory.py) · [Output](memory.txt) · [Variance proof](Memory.lean) · [Lattice comparison](Flux.md)

Two systems can assign identical costs to all charges, while only one permits an observer to restart the calculation from the visible state. A second reading at twice the interval can settle this question for a class of reversible models. This result compares **stochastic records**. R191 concerned coherent advances subject to an exchange law. No identity between these two dynamical assumptions is used.

## 1 · Three different constraints

Consider a visible cyclic register $X\in\mathbb Z_N$, with characters $f_k(x)=\exp(2\pi ikx/N)$. Its stationary comparisons are

```math
 C_k(t)=\mathbb E\,\overline{f_k(X_0)}f_k(X_t).
```

The real symmetric list $m_0=0$, $m_k=m_{-k}>0$ for $k\ne0$ will stand for a long-interval rate $-\lim_{t\to\infty}t^{-1}\log C_k(t)$. We distinguish three constraints.

1. **Costs of separated excitations** satisfy $m_{a+b}\le m_a+m_b$ by [the preceding argument](Channels.md) when the numbers describe thresholds. This is a condition on a list, not an automatic property of every decay process.
2. **Restarting with independent increments** on the visible register, continuously and symmetrically, requires $C_k(t)=e^{-tm_k}$ exactly, and hence
$$
 r_z=-\frac1N\sum_{k=0}^{N-1}m_k\cos(2\pi kz/N)\ge0\qquad(z\ne0).
$$
Indeed each character expectation multiplies under concatenation and starts at one. Invert the discrete Fourier transform at small $t$. For $z\ne0$ the derivative of its probability at zero is $r_z$. Conversely those rates generate the required walk by independent Poisson jumps of size $z$ at rate $r_z$, since $m_k=\sum_{z\ne0}r_z(1-\cos(2\pi kz/N))$. This is the finite cyclic version of the conditional negative definiteness criterion. For the related center flux formula see [Del Debbio and Diakonov](https://arxiv.org/abs/hep-lat/0205015).
3. **Long-interval rates alone** can arise when the register keeps a hidden state between readings. Sections 2–4 characterize what can be disguised and give a way to detect it.

Neither of the first two constraints implies the other in general. A unit jump in either direction on six positions gives $m_2=3m_1$. Conversely take

$$
 (m_0,\ldots,m_5)=(0,1,9/5,1,9/5,1).
$$

All nonzero costs lie between 1 and 2, so every nontrivial triangle has strict slack. Yet $r_3=-1/10$. Treating the long rates as exact exponentials gives a negative probability for a jump of three at short times. That rules out the restart assumption.

## 2 · A single positive interval tests the entire visible dynamics

Assume the full process is a finite stationary continuous-time Markov chain reversible for a strictly positive stationary distribution. Suppose a symmetry of the full process shifts the visible register by one and preserves the stationary distribution. One may have many hidden states per visible value. The reversible generator is self-adjoint on the complex stationary $L^2$ space. Write $P_t$ for its semigroup. For each visible character of norm one,

$$
 C_k(t)=\langle f_k,P_t f_k\rangle=\sum_j p_{kj} e^{-t\lambda_{kj}},\qquad
 \lambda_{kj}\ge0,\quad p_{kj}\ge0,\quad\sum_j p_{kj}=1.
$$

The slowest rate with nonzero weight is $m_k$. At any fixed $t>0$,

```math
 \Delta_k(t)=C_k(2t)-C_k(t)^2
 =\|(P_t-C_k(t))f_k\|^2\ge0.
```

**If every difference vanishes at that one interval, the visible register is itself a continuous-time symmetric walk with independent increments.** In fact each $f_k$ is then an eigenvector of $P_t$. Exponentiation at positive time is injective on the real generator spectrum, so each is an eigenvector at every time. The characters span the visible functions. The conditional law of the future visible value given the current full state therefore depends only on the current visible value, by Fourier inversion. It is a convolution law since each character evolves by a scalar. Conditional expectation over the past proves independence of successive increments. Conversely a symmetric independent-increment walk gives all the equalities. The finite-state reversibility assumption is crucial to this inference. The underlying question is when a coarse observation of a Markov process is itself Markov, known as [lumpability](https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/lumpability-and-marginalisability-for-continuoustime-markov-chains/52418B77E531D0733B6792C967E1BB6E). [Counting hidden states](States.md) obtains an exact minimum in the worked example.

The [formal variance lemma](Memory.lean) also checks the following quantitative bound. If the slowest eigenspace has weight at least $w_k>0$, write $b_k=e^{-tm_k}$. Then

$$
 w_k(b_k-C_k(t))^2\le(1-w_k)\Delta_k(t).
$$

It follows by isolating weight $w_k$ at $b_k$ and applying weighted Cauchy–Schwarz to the centered remainder. In a continuous spectrum the exact equality test still follows by the spectral theorem, but a threshold with no atom need not provide this lower weight.

Suppose inverse transformation of $b_k$ alone assigns probability $-d<0$ to displacement $z$. Only negative cosine coefficients can improve that value, since $C_k(t)\le b_k$. If the relevant weights are all at least $w$ with $`0<w<1`$, then

$$
 \max_k\Delta_k(t)\ \ge\
 \frac{w}{1-w}
 \left(\frac{Nd}{\sum_{\cos(2\pi kz/N)<0}|\cos(2\pi kz/N)|}\right)^2 .
$$

This uses positivity of the actual displacement distribution. For an experimental check with absolute response errors $\epsilon_1,\epsilon_2$ at the two times, the error in the difference is at most $\epsilon_2+2\epsilon_1+\epsilon_1^2$. Failure to resolve a difference is not proof of an exact restart. No uniform tolerance follows from the list without additional information on the weights.

## 3 · Every cyclic threshold list admits a reversible realization

Take any strictly positive off-zero symmetric subadditive list $m$. We first realize it as a pointwise minimum of at most $\lfloor N/2\rfloor$ valid symmetric walk rates. For each representative $k$ of a pair $\pm k\ne0$, let $H$ be the subgroup generated by $k$, of order $h$. Choose a register step $z$ such that $kz$ is $N/h$ modulo $N$. This is possible by dividing by $\gcd(k,N)$ and using the inverse of the remaining unit modulo $h$. Define

```math
 l_k(j)=m_k\frac{1-\cos(2\pi jz/N)}{1-\cos(2\pi/h)}
         +B\,\mathbf1_{j\notin H},\qquad B>\max_j m_j .
```

The first part is a symmetric walk using steps $\pm z$. The second part is a jump chosen uniformly on $H^\perp$, the subgroup of steps whose characters are one for all $j\in H$, at total rate $B$. A jump can leave the register unchanged. Its character average is one on $H$ and zero elsewhere.

This list touches the desired cost at $k$ and $-k$, and dominates it everywhere. Outside $H$ this follows from $B$. Inside, write $j=\pm nk$, $0\le n\le h/2$. Subadditivity gives $m_j\le n m_k$. For $n=0,1$ the bound follows directly. For $n\ge2$ the ratio in the formula is at least $n$. Indeed $\sin(nx)/\sin x$ decreases on $`0<x\le\pi/(2n)`$, since $y\cot y$ decreases there and up to $y=\pi/2$. Its square at the right endpoint is $1/\sin^2(\pi/(2n))$. This equals 2 at $n=2$ and exceeds $n$ for $n\ge3$ by $\sin x\le x$ and $4n\ge\pi^2$.

Draw a hidden label $k$ once with strictly positive weights and start the register uniformly. Run the corresponding walk. This finite reversible process has

$$
 C_j(t)=\sum_k p_k e^{-t l_k(j)},\qquad
 -\lim_{t\to\infty}t^{-1}\log C_j(t)=\min_k l_k(j)=m_j .
$$

A static mixture is generally not ergodic. There is a stronger conclusion when every triangle with both inputs and output nonzero has positive slack. Choose $\gamma>0$ less than every such slack and every nonzero cost. Subtract $\gamma$ from the nonzero costs only and apply the construction to this reduced subadditive list. Now reset the **entire** hidden and visible state at rate $\gamma$ to an independent stationary draw. This is reversible, and the process is irreducible. For every nontrivial character any reset kills the correlation, so the correlation gains a factor $e^{-\gamma t}$ and its long rate returns exactly to the requested value. This proves existence of an ergodic realization in the strict case. No necessity of strict slack is asserted.

## 4 · Same rates, different answers

Even if the rates pass the independent-increment test, adding a second hidden mode with faster jumps can preserve every long rate. For strictly subadditive positive costs passing the test with strictly positive jump rates, subtract a small $\gamma$ as above, small enough to keep the nonzero jump rates positive. Use one mode equal to the resulting walk and one mode twice as fast, with equal weights, then perform the full reset at rate $\gamma$. This gives a different reversible ergodic process with precisely the original rates. Its two-time differences are strictly positive for nontrivial characters. In the six-position example of §1 the putative single walk fails outright while the construction in §3 succeeds.

A final caution concerns interval resolution. Even without subadditivity, every positive symmetric list passes a **coarse discrete** test at some sufficiently large interval $T$. Inverting $e^{-Tm_k}$ gives probabilities bounded below by $(1-\sum_{k\ne0}e^{-Tm_k})/N$. Once that is positive, repeated independent steps give the desired rates at every multiple of $T$. Those steps need not embed into a continuous walk on the visible group. The missing short-interval records can decide the question.
