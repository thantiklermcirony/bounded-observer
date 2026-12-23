# Reading the expansion law from two source settings

**R47 · Identification and failure controls**  
[One-bit precursor](../Parity/README.md) · [Linear momentum alternative](Linear.md) · [Operational composition](Weak.md) · [Lean](../Reading.lean) · [Matrix replay](check.py) · [Transcript](results.txt)

The binary experiment identifies the concealed bit within the proposed law. Does that success also identify the law? An exact counterexample answers the second question. A linear expansion momentum and its proposed square-root dependence give **identical parity at every integer load**, since $\ell^2$ and $\ell$ have the same parity. The following additional readings distinguish them under a specified calibration.

## 1. What is assumed

Assume only for this test that expansion momentum in fixed units is a nonnegative function $F(\ell)$ of the total integer load. A separate sensor reads $Y(\ell)=h(F(\ell))$ for a fixed calibration $h$. In the square-root test $h(p)=p^2$. The function being inferred is $F$. The [linear version](Linear.md) gives a way to avoid starting with a sensor for the square.

Use the two arrays and matched-pair exchange in [the experiment](../Parity/README.md). Excluding the exchanged positions, denote the two populations by $`i,j\in\{0,\ldots,n-1\}`$. On a matched pair the total load is $\ell=2+x+i+j$. The same geometry reading applies to both orientations. No source operation is allowed between preparation and the reading. Testing the law uses labelled calibration trials, or a blind schedule decoded afterwards.

Replace the local array phases by $\theta U(i_{\rm full})$ and $-\theta V(j_{\rm full})$. Let $u_i=U(i+1)-U(i)$ and $v_j=V(j+1)-V(j)$ be stable, possibly unknown local increments. The relative phase of 10 compared with 01 is precisely $\theta(u_i+v_j)$. No term depends on a label from the other array. Ordinary preparation uses $U(r)=V(r)=\binom r2$.

Define $S$ as the partial isometry sending 01 to 10 at the first unequal pair and zero on the other inputs. Use $X=S+S^\dagger$ and $J=i_{\rm imag}(S-S^\dagger)$. In this paragraph $i_{\rm imag}^2=-1$. Both contractions preserve total load. Record the two real correlations
$$
 \langle X\cos[\theta(Y-a_x)]\rangle,\qquad
 \langle J\sin[\theta(Y-a_x)]\rangle .
$$
The geometry factor and each material factor commute. They can be read separately in repeated preparations. The phase offset $a_x$ can be applied in analysis by measuring both geometric quadratures, with no need for the apparatus to know the source. The ideal offsets are $a_0=2,a_1=3$. These are calibration hypotheses to check, and can also be treated as unknown constants.

Divide their sum by $1-2^{-n}$, the known total matched probability. This is a normalization of the correlation, with unmatched trials contributing zero. It gives
$$
 C_x(\theta)=\sum_{i,j} w_{ij}
 \cos\big(\theta [Y(2+x+i+j)-a_x-u_i-v_j]\big).
$$
The weights are the fractions of orientation pairs of each type. They sum to one and are all positive. Every $i,j$ can occur with the very first pair unequal. A convention reversing the measured imaginary sign must also reverse the sine term.

## 2. The affine law is forced on exactly the tested levels

If both correlations equal one throughout an open interval of phase settings then
$$
 \boxed{Y(2+r)=Y(2)+(a_1-a_0)r\qquad(0\le r\le 2n-1).}
$$
Indeed every cosine is at most one. Each term must equal one on the interval. That is possible only for a zero residual. Subtracting the equations for the two sources cancels all the local increments, giving $Y(3+i+j)-Y(2+i+j)=a_1-a_0$. Every integer from 0 to $2n-2$ occurs as $i+j$. Summing proves the claim. At $x=0$, varying one index at a time forces the local increments themselves to be affine with that slope. Conversely these three affine laws with a common slope and $Y(2)=a_0+u_0+v_0$ give perfect comparison. 

Two nonzero phase settings with irrational ratio also suffice for an exact ideal comparison. With noise, large residuals can come close to simultaneous multiples of whole turns. The continuous randomized test below addresses this weakness.

**Consequence.** With an independently calibrated square reading of expansion momentum, $F(2+r)=\sqrt{F(2)^2+(a_1-a_0)r}$. The orientation and a nonnegative radicand are necessary. Without that calibration the conclusion applies only to $h\circ F$. For instance linear $F$ with linear $h$ and square-root $F$ with square $h$ fit precisely the same data. The two outer loads 1 and $2n+2$ are untested because their arrays never differ. No finite experiment selects an extrapolation to other loads.

[Reading.lean](../Reading.lean) proves the finite weighted implication for all real phase settings in `calibrated` and `scannedExpansion`. The extension to an interval, the physical implementation of the two real correlations and the calibration premise are written arguments.

## 3. Stability without a phase cutoff

Sample $\theta$ uniformly on $[-\pi,\pi]$ and sample the sources equally. Let $\epsilon$ be one minus the mean of the normalized correlations. For each residual $r$ the integrated deficit obeys
$$
 1-\frac{\sin(\pi r)}{\pi r}\ \ge\ \frac23\min(1,r^2).
$$
At zero use continuity. For $|r|\le1$ integrate $1-\cos z\ge2z^2/\pi^2$ on $|z|\le\pi$. For larger $|r|$, $1-1/\pi>2/3$. Thus
$$
 \sum_{i,j} w_{ij}\sum_x \min(1,r_{xij}^2)\le 3\epsilon .
$$
If $`3\epsilon<w_{ij}`$, both corresponding residuals have absolute value below one. At this pair
$$
 |Y(3+i+j)-Y(2+i+j)-(a_1-a_0)|\le \sqrt{6\epsilon/w_{ij}}.
$$
The same bound holds with the full combined weight for a given sum $i+j$ whenever that weight exceeds $3\epsilon$. To see it choose the least summed squared truncated residual in that class. Its value is at most the weighted mean. The true first difference is common to the class. If only some sectors are well measured the result is local to them. Summing the individual tolerances gives a conservative accumulated error over consecutive levels.

### An alternate preparation for checking the edges

Use only the first pair as the active comparison. In each array prepare that bit balanced and the remaining $n-1$ sites in an equal superposition of the $n$ normalized population states. Apply the same phase functions. The matched probability is now $1/2$, and all $w_{ij}=1/n^2$. At $n=8$ the smallest pair weight increases from $1/32640$ to $1/64$. The larger edge sensitivity costs a smaller total signal and controlled preparation. The [calculation](check.py) checks the stability formula under 360 perturbations of the local and global calibrations.

### Counting actual trials

If labelled settings are available, choose one of the two correlation terms fairly on each trial, and multiply its product of binary signs by $2/m$ where $m$ is the fixed matched probability. A Hermitian contraction $A$ has binary effects $(I\pm A)/2$. This sampling rule has the desired mean and range $[-2/m,2/m]$. For independent trials a one-sided Hoeffding allowance $\sqrt{8\log(1/\delta)/(Nm^2)}$ on the deficit has coverage at least $1-\delta$ for $N$ trials. Extra quadrature settings, measured normalizations and systematic errors need separate costs. Tight tolerances for all levels can require very many trials. No data from physical sensors are used here.

## 4. Attempts to break the conclusion

| Dimensionless momentum and calibration, $n=8$ | Success at $\theta=\pi$ | Mean phase deficit | Balanced deficit |
|---|---:|---:|---:|
| $F=\sqrt{\ell}$, $h(p)=p^2$ | 99.8047% | 0 | 0 |
| $F=\ell^{0.51}$, $h(p)=p^2$ | 58.2910% | 0.306294 | 0.333534 |
| $F=\ell$, $h(p)=p^2$ | 99.8047% | 1 | 1 |
| $Y=\ell+2\lfloor\ell/5\rfloor$ | 99.8047% | 0.993750 | 0.929688 |
| $F=\ell$, $h(p)=p$ | 99.8047% | 0 | 0 |
| Only $Y(2)$ changed by two | 99.8047% | 0.000123 | 0.007813 |

The full calculation uses the indicated unperturbed offsets and local increments. The [direct matrix test](results.txt) checks 60 comparisons with general choices. The analytically integrated scores use the exact weights. Simulated success can be extremely high for an incorrect law. Even all settings leave the response calibration to be justified.
