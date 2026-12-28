# Why an exact prediction can fail on a real detector

[Guide](README.md) · [Paper](Port.md) · [Two failures and a recovery](limits.py) · [Output](limits.txt)

The [learner](port.py) receives simulated probabilities. Even before counting uncertainty is added, its numerical implementation fails on two small examples. These are expected failures in the replay. They illustrate different physical costs.

## A pair too close to resolve

Compare a single stationary ray to an equal mixture in the spectral measure at phases $\pm\pi/65536$. The two-frequency model has bare return $\cos^2(\pi t/65536)$. The first Gram gap $1-\cos(\pi/65536)$ is about $1.15\times10^{-9}$. The numerical threshold is $2\times10^{-9}$. The learner stops at one and its resulting forecast at 32,768 ticks is 0.999925. The actual probability there is zero.

No fixed positive error tolerance uniform over all such spectra can certify all future predictions from a bounded duration. For any fixed duration and finite tolerance the two phases can be made still closer. All shorter programs converge to the single-ray probabilities by continuity. At a sufficiently late time the probability can still vanish. In the specified pair, a sufficiently long idle wait exposes the split without any plates.

## A well-separated set with almost no interference

For $m\ge4$ let the tick have eigenvalues $e^{i\theta_j}$ with $\theta_j=2\pi j/m$ and the prepared state have positive real components with squared values

$$
w_j=\frac{1+2\epsilon\cos(\theta_j+\phi)}{m},
\qquad 0<\epsilon\le0.02 .
$$

Then $U^m=I$. The only nonzero bare moments modulo $m$ are $\mu_0=1$, $\mu_1=\epsilon e^{-i\phi}$ and $\mu_{m-1}=\epsilon e^{i\phi}$. The first $m$ orbit vectors have Gram eigenvalues $m w_j$ by discrete Fourier orthogonality. For $m=9$ and $\epsilon=0.01$ these lie in $[0.98,1.02]$. Still, for $1\le t\le m-2$ the only contributing partition uses all unit intervals. Even the largest possible amplitude is just $2^{t-1}\epsilon^t$, achieved by every plate set to minus one. A tiny-product guard stops the calculation at six.

At $t=m-1$ the amplitude is

$$
\epsilon e^{i\phi}+\epsilon^{m-1}e^{-i(m-1)\phi}\prod_{j=1}^{m-2}(z_j-1).
$$

For $\phi=0$ versus $\pi/m$ the **largest probability difference at this duration** is $2^m\epsilon^m$, since the product has magnitude at most $2^{m-2}$ and the all-negative choice attains the bound. For nine it is $5.12\times10^{-16}$. This difficulty comes from interference between paths of very different strengths. It persists even with perfectly separated frequencies.

## Trading precision for coherent time

Keep the same initial ray and detector. In coordinates moving with the tick, a sign flip at time $k$ reflects about the normal $v_k=U^{-k}v$, with $v_{k+m}=v_k$. Nearest neighbours have overlap $\langle v_j,v_{j+1}\rangle=\epsilon e^{i\phi}$. Let $\alpha=\arcsin\epsilon$ and take

$$
n=\mathrm{round}\left(\frac{\pi}{8\alpha}\right),\qquad
r=\mathrm{round}\left(\frac{\pi}{4\alpha}\right).
$$

For $j=0,\ldots,m-1$ alternate flips at residues $j,j+1$ modulo $m$, each time choosing the next strictly later matching tick. Use $n$ pairs on the first and last edges and $r$ on each other edge. Wait one more circuit before reading. No angle depending on the unknown $\phi$ enters the schedule.

**Why it works.** On the orthonormal pair

$$
a=v_j,\qquad b=(e^{-i\phi}v_{j+1}-\epsilon a)/\cos\alpha
$$

the two reflections in chronological order give minus a rotation by $-2\alpha$. They fix the orthogonal complement. After $s$ repetitions the rotation angle is $-2s\alpha$ and the factor is $(-1)^s$ on this plane. The first edge splits the launch. The middle edges move one part successively along the orbit while the other stays nearly fixed. The last edge recombines them.

For fixed $m$, as $\epsilon$ decreases, the pair approaches $(u_j,e^{-i\phi}u_{j+1})$ where the $u_j$ are the orthonormal Fourier orbit at zero modulation. Replacing each accumulated angle by its target changes it by at most $\alpha$. The ideal rotations have angles $-\pi/4,-\pi/2,\ldots,-\pi/2,-\pi/4$. The moving part picks up $e^{-im\phi}$ relative to the waiting part. The two endpoint factors $(-1)^n$ cancel. Each middle edge contributes $(-1)^r$ on the moving part alone. Multiplying the rotations gives

$$
p_{\rm ideal}=\frac14\left|1+(-1)^{m+(m-2)r}e^{-im\phi}\right|^2.
$$

Dropping the parity factor can interchange the predictions. For $\phi=0$ and $\pi/m$ the ideal probabilities are opposite extremes.

**A conservative error bound.** Uniformly for the stated $\epsilon$, $`\|v_j-u_j\|\le1.02\epsilon`$ by rationalizing the square root in the weights. Hence $`\|b-e^{-i\phi}u_{j+1}\|\le2.1\epsilon`$ by the triangle inequality. The two-column isometries $A$ formed from the actual or ideal pair differ by at most $2.4\epsilon$ in operator norm. Write an edge block as $`I+A(M-I)A^*`$ where $M$ is its signed rotation. Replacing both frames costs at most $4(2.4\epsilon)$ and the angle at most $\alpha\le1.01\epsilon$. Telescoping the $m$ unitary blocks, replacing the initial and final vectors, and squaring the amplitude bounds the probability error by $24m\epsilon$. This loose bound establishes convergence as $\epsilon\to0$ for fixed $m$. The finite example below is calculated directly.

Conversely, in the common eigenbasis the two starting vectors differ by at most $2.04\epsilon$, their projections by at most $4.08\epsilon$, and each local plate by at most $8.16\epsilon$. Telescoping any common program with $L$ plates bounds the probability gap by $(8.16+16.32L)\epsilon$. Thus a constant single-program gap requires order $1/\epsilon$ plates as $\epsilon$ decreases. The schedule attains that order for fixed $m$. This does not optimize total cost across adaptive repetitions.

## The nine-frequency comparison

| Quantity | Value |
|---|---:|
| Splitting and final pairs per edge | 39 |
| Transport pairs per middle edge | 79 |
| Individual sign flips | 1,262 |
| Elapsed ticks | 5,697 |
| Return probability for zero | 0.99991219 |
| Return probability for $\pi/9$ | 0.00094397 |

The check propagates the actual state and also multiplies the reflections in rotating coordinates. It checks 243 additional cases against the ideal pattern with an empirical tolerance of $8m\epsilon$. The proof above guarantees a weaker bound. This resolves a known binary choice with a periodic tick. It gives no general guarantee of stable reconstruction, perfect pulses or coherence for that long. A target probability gap is meaningful only if drift and noise are smaller than the margin.
