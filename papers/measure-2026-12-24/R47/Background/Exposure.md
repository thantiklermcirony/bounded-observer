Earlier programme note from `Inside-Learner/Relational/README.md`. Omitted local assets are identified by archive paths.

# A clock inside the square root

**Private mathematical check · 23 December 2026** · Calculation (archive file `check.py`) · Results (archive file `results.txt`)

Write $K=k^2$ for the nonnegative source contribution called “k” in the body calculation. A fixed finite body with generator $H_K=\sqrt{K I+G}$ **can distinguish the four candidate values statistically** by conditioning on one of its own clock events. This needs an initialization and an early exposure bound. If the exposure law is entirely unrestricted, one common bounded law can erase every distinction for any fixed finite body.

Here $\alpha$ is logarithmic scale time, $U_K(\alpha)=e^{-i\alpha H_K}$, and the source is never acted on. All body degrees of freedom, including any registers and record, are included in $G$, the initial body state and the final measurement, all independent of the actual $K$. An inspection at unrecorded $\alpha$ is modeled by averaging Born probabilities before conditioning. The event is clock occupation. Autonomous first passage would require a separate rule.

## 1. The obstruction

Let $G=\sum_j g_j\Pi_j$ with distinct $g_j$. For an exposure law $\nu$ the averaged body state is

```math
\sum_{j,l}\widehat\nu\big(\sqrt{K+g_j}-\sqrt{K+g_l}\big)\Pi_j\rho\Pi_l,
\qquad \widehat\nu(u)=\int e^{-iu\alpha}\,d\nu(\alpha).
```

A uniform interval of increasing length leaves only $\sum_j\Pi_j\rho\Pi_j$ in the limit. The eigenspaces are common since the square root is strictly increasing. All joint and conditional body statistics then agree whenever the conditioning event has positive probability.

**Exact finite erasure.** For a finite list of candidate $K$, collect every distinct positive gap $\Delta$ in every candidate spectrum. Draw $\alpha$ as the sum of independent uniforms on $[0,2\pi/\Delta]$, one per gap. This single law has bounded support and its transform vanishes at every required gap. It gives identical averaged body states exactly. Separate independent redraws repeat the obstruction. One cannot dismiss long exposures solely on the ground that each inspection is finite.

**No error-free alert on a time interval.** For any effect $E\ge0$, vanishing probability under a density positive on an interval implies $E^{1/2}U_K(\alpha)\rho^{1/2}=0$ there by continuity. Independence of distinct exponentials forces $E^{1/2}\Pi_j\rho^{1/2}=0$ for every $j$. This kills the event at every time for every candidate. The result applies to joint events of clock and memory. It does not exclude different positive rates.

## 2. One clock bit with an unknown early exposure

Take the two shell magnitudes $m=4,16$ with equal initial probabilities and an independent clock. Choose

```math
G=M^2\otimes I+I\otimes\mathrm{diag}(-1/2,1/2),\qquad
|r\rangle=\sqrt{1-p}|0\rangle+\sqrt p|1\rangle,\quad 0<p<1 .
```

The entire clock term lies inside the root and $G\ge15.5I$. A click is the clock projection orthogonal to its ready state $r$. Read the shell label jointly. For a fixed $K,m$ the click probability is

$$
4p(1-p)\sin^2(\alpha d_{Km}/2),\quad
d_{Km}=\frac{1}{\sqrt{K+m^2+1/2}+\sqrt{K+m^2-1/2}}.
$$

The relative rate of the two shell branches depends on $K$ through the nonlinear dispersion. No reading of $\alpha$ is used.

Assume $0\le\alpha\le8$ with positive second moment and exposure independent of the prepared branch and source. For any prior $\pi$ on $K$ put $W_m=\sum_K\pi_K d_{Km}^2$. On this interval $y=\alpha d_{Km}/2$ obeys $y^2\le 8/31$. Hence $1\ge(\sin y/y)^2\ge(1-y^2/6)^2\ge c=(89/93)^2$. The common second moment cancels in the bounds

$$
\frac{cW_4}{cW_4+W_{16}}\ \le
\Pr(m=4\mid\text{click})\ \le
\frac{W_4}{W_4+cW_{16}}.
$$

| Source contribution or prior | Enclosing interval |
|---|---:|
| $0$ | [0.9361, 0.9459] |
| $33$ | [0.8437, 0.8656] |
| $105$ | [0.7320, 0.7652] |
| $273$ | [0.6263, 0.6666] |
| A, weights $2/5,3/5$ on $0,105$ | [0.8948, 0.9103] |
| B, weights $7/8,1/8$ on $33,273$ | [0.8369, 0.8596] |

The four individual intervals are disjoint. The two prior intervals are disjoint from each other. They describe two distinct inference tasks. One retained source permits learning its occupied branch from repeated preparations. Testing a prior requires representative sampling of sources. The click probability is at least $`p(1-p)c\,\mathbb E(\alpha^2)(W_4+W_{16})/2`$, which can be very small.

**Matching the first two expansion moments.** The discrimination bounds hold for any $p$. To keep the two specified priors equal in mean expansion after adding this clock, let $\Delta(b)=\mathbb E_A\sqrt{K+m^2+b}-\mathbb E_B\sqrt{K+m^2+b}$ with equal shell weights. The check encloses $\Delta(-1/2)<0<\Delta(1/2)$. Choose the same $p=-\Delta(-1/2)/[\Delta(1/2)-\Delta(-1/2)]\approx0.511779$ in both. This uses the known comparison, with no knowledge of the actual source. Both means become approximately $13.000514$. The second moments both become $199+p-1/2$. This preserves equality between the priors. Their common values shift from the clock-free ones.

## 3. Removing the exposure cutoff costs an infinite family

Replace the clock offsets by $\pm h/2$, $`0<h\le1`$. For any common exposure law with $0<\mathbb E\alpha^2<\infty$, divide the click probability by $h^2$ and let $h\downarrow0$. The difference of the two roots divided by $h$ tends to $1/(2\sqrt{K+m^2})$. The bound $|\sin y|\le |y|$ supplies an integrable multiple of $\alpha^2$. Thus at fixed $K$,

$$
R=\lim_{h\downarrow0}\Pr(m=4\mid\text{click},h)
=\frac{K+256}{2K+272},\qquad
K=\frac{256-272R}{2R-1}.
$$

Even this can use one fixed bounded $G$ if a countably infinite register is granted. Take the direct sum of clock blocks $h_j=2^{-j}$ with prepared label probabilities $2^{-j}$ for $j\ge1$. Condition jointly on the label and the click. Its probability decays as $2^{-3j}$. This limiting inverse is no finite-sample guarantee. It requires a common exposure law across all labels, unlike the erasing law tailored to each finite truncation.

**Recovering an arbitrary mixture on the four given sources.** One more independent binary register adding either zero or one to $G$ gives four distinct squared offsets $b=16,17,256,257$. Conditional on each offset, the limit of the click probability divided by $h^2$ is $p(1-p)\mathbb E(\alpha^2)\sum_K\pi_K/(K+b)/4$. The matrix with entries $1/(K+b)$ is invertible. A vanishing linear combination of its columns would give a rational function with four distinct zeros and a numerator of degree at most three, forcing all residues to vanish. Solve for the four scaled weights and normalize them to remove the unknown common factor. This uses arbitrary precision in the weak-gap limit.

All bounds apply to final body measurements at an unknown inspection time. A permanently latched record, a first-arrival rule or an exposure distribution generated by the closed device itself would require additional arguments. The standard-library part of check.py (archive file `check.py`) encloses the table by rational square-root bounds. Running it with NumPy also checks the full matrices and the exact-erasure construction numerically.
