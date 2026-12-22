[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Commands/Undo.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Predict how much is still readable by measuring how often a filter can be undone

[Geometry](Filters.md) · [Computed values](../../../collection/Rescue-Window/Commands/read-results.txt) · [Long histories](Average.md)

Prepare either sign of $\rho_\pm=(I\pm uX)/2$ equally often, with $`0<u<1`$. A passing branch has positive diagonal amplitudes $\sqrt a,\sqrt b$ in the Z basis, with both intensities in $(0,1]$. The matched reverse interchanges those amplitudes. Loss and detector efficiency must be independently calibrated.

On fresh trials count the forward success $P$, success of both $J$, and probability $Q=J/P$ of undoing the first filter among those passing it. In a separate arm measure the signed X contrast $D$ between the two preparations after passing, defined as half the difference of means. The Z mean is $z$ for both.

$$P=(a+b)/2,\quad J=ab,\quad z=(a-b)/(a+b),\quad D=u\sqrt{ab}/P.$$

Hence the following equality can be tested without fitting a filter strength.

$$\boxed{\quad(D/u)^2=Q/P=1-z^2\quad}$$

The matrix product of the two filters is $`\sqrt{ab}\,I`$. The sign of the input affects only the off-diagonal entries. Their attenuation before normalization is $\sqrt{ab}$. Thus D is also the trace distance, and measuring X with equal priors gives optimal one-copy success $(1+D)/2$. With $\eta=\frac12\log(a/b)$, the same calculation reads $z=\tanh\eta$ and $`D/u=\mathrm{sech}\,\eta`$. The two outputs remain exactly $`2\mathrm{artanh}\,u`$ apart in the likelihood metric.

Take $u=0.6$ and $n$ repetitions of a pass with intensities 0.9 and 0.1. The matched reverse repeats the swapped filter $n$ times. Replace $a,b$ by $0.9^n,0.1^n$. At $n=1$ the original 80% guessing accuracy becomes **68%**. At $n=3$ it becomes **52.22%**. At $n=5$ it becomes **50.25%**. The probability of passing all five and all five reverse steps is only **0.0000059049**. These are conditional quantum predictions, with a physical cost to obtaining the recovered trials.

[Kim et al.](https://arxiv.org/pdf/0903.3077#page=3) implemented photonic partial collapse and recovery, reporting process fidelity above 94% over their tested range. Their parameterization corresponds ideally to $a=1,b=1-p$. For the highlighted $p=0.895$, the equations predict $P=0.5525$, $J=0.105$, $Q=0.19005$ and $D/u=0.58649$. These four values are calculations for the ideal device. The reported fidelity measures the quality of a successful recovery. It is a different quantity. I did not recover independent counts for this joint test.

### How this could fail

Randomize input sign, analysis arm and filter depth. Count every attempt and retain failures. Split passing trials between Z, X, and a matched reverse with a separate recovered-state check. For $n=1,2,3$ compare $P^2(D/u)^2$ to $J$ and $(D/u)^2+z^2$ to one, with joint uncertainty for the shared calibration. A phase shift rotates X into Y. Measure both if the apparatus may add a relative phase. As a negative control apply random phase flips with probability $e$ after passing. The X signal acquires a factor $1-2e$ while Z and both success probabilities stay unchanged. A mismatch can disprove the single coherent filter description without contradicting quantum mechanics.
