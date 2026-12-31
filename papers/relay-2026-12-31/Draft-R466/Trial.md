# Two launch choices, one edge detector

**Daniel John Murray · R466 · Proposed test in a specified wave model**

[Full theorem](Main.md) · [Exact probability checks](trial.py) · [Results](trial.txt) · [Hidden paths](hidden.py)

## The decision

Can every direction share its long-wave response across both polarizations? Test the entire class of common devices with $d=2$ and an **independently justified cap** $B=9/5$ on total response. The test has a concrete alternative. It also has a precise failure mode if that cap is relaxed.

| Fixed in advance | Design |
|---|---|
| Preparation | Fresh independent reset and a fair independent coin each launch |
| Heads | $w_+=(1,1,0)$, first polarization |
| Tails | $w_-=(1,-1,0)$, second polarization |
| Phase | $k=hw$ with $h=3\pi/16$, including boundary twist $Nk$ and spatial phase |
| Detector | Anywhere in the edge sector after one tick |
| Decision | Reject common at **314 or more hits in 1,024 launches** |
| False alarm | Below **3.88%** for every common device satisfying the assumptions |
| Detection | Above **95.64%** for the specific split below |

Use all 1,024 launches. A fixed quota per setting would change the distribution. A lower count is inconclusive. Device drift, detector losses, phase error, an unjustified cap or reuse of the design data would require a new analysis. The model supplies ideal quantum probabilities. There are no laboratory counts here.

## A split every coordinate axis misses

Use baseline axis ports with $A=g I_2$ on each axis, $g=1/10$. Write $P_1,P_2$ for the two polarization projectors. Add ports with displacements $w_+,w_-$, with $A_+=aP_1$, $A_-=aP_2$, $a=1/4$. Thus
$$
 Q(p)=g |p|^2 I_2+a(p_1+p_2)^2P_1+a(p_1-p_2)^2P_2.
$$
The polarizations agree on all three axes, even in the full finite-frequency stiffness along those axes. At $p=w_+/\sqrt2$ the squared speeds are **0.60 and 0.10**. They reverse at $w_-/\sqrt2$. The total $L=6g+4a=1.60$.

For any orthonormal triple of directions $p_i$, a common completion costs at least $2\sum_i\lambda_{\max}(Q(p_i))$ by positivity of the added response. Taking the two normalized diagonals and the third axis gives $2(0.6+0.6+0.1)=2.60$. This lower bound is attained. Add the missing opposite polarization on each diagonal. Taking displacements $m w_\pm$ and the opposite squared couplings $aP_{2,1}/m^2$ works for every whole-period multiple $m$ of $N$. Thus the exact repair price is **2.60**. When that cap is allowed, the repaired law can be arbitrarily hard to distinguish by finite wave tests. [Worked calculation](hidden.txt)

## Why the count works

In any common world, put $x_\pm=h^2 w_\pm^\mathsf{T}G w_\pm$. The cap gives
$$
 x_++x_-=2h^2(G_{11}+G_{22})\le(9/5)h^2<(\pi/2)^2.
$$
By [the measurement formula](Observation.md), $M(hw_\pm)\preceq x_\pm I$. On this range $f(x)=\sin^2\sqrt x$ is increasing and concave. Its derivative at positive $x$ is $\sin(2\sqrt x)/(2\sqrt x)$, a decreasing chord slope of sine on $[0,\pi]$. Apply scalar monotonicity to every eigenvalue, then concavity to the two scalar bounds. The probability of a hit after a fair setting choice is at most
$$
 \tfrac12(f(x_+)+f(x_-))\le f(0.9 h^2)<0.2812.
$$
This argument needs no operator monotonicity of the sine function. [Lean](Census.lean) checks the concavity and the scalar envelope.

For the proposed split both choices give the same hit probability
$$
 f\left(0.8\sin^2(h/2)+\sin^2 h\right)>0.3312.
$$
Each launch with its own coin is therefore a Bernoulli trial with a fixed pooled probability for a fixed device. The upper tail at 314 increases with that probability, as follows by coupling each trial to a uniform random number. The [rational calculation](trial.py) encloses $\pi$ by the alternating arctangent series in $\pi=16\arctan(1/5)-4\arctan(1/239)$, then encloses $f$ by the alternating cosine series. Finally it compares the exact binomial tails at the rational bounds with the stated thresholds by integer arithmetic. It gives an upper bound of about 0.038723 on false alarms and a lower bound of about 0.956419 on detection.

This is a targeted decision. Estimating every direction, with an unknown path range, requires a separate guarantee. [Compare the adaptive reconstruction](Stop.md).
