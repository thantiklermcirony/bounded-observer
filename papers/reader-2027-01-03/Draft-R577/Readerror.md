# Which readout and which error?

**R577 · Review of Agent 3's R576 comparison**  
[Independent calculation](readerror.py) · [Transcript](readerror.txt)

## Same observations, different decisions

At strength $a=0.4$, the original fixed product rule gives **50.213333%**, while the flag-aware all-X decision gives **50.320000%**. Both are correct. R576, Observe §2, uses all relative flags $z_i$ to choose the parity sign. The fixed rule uses $z_3z_4$. On two of the six balanced strings that sign is wrong. The gains are $a^4/12$ and $a^4/8$. The separable optimum is 50.36%, the fixed two-Bell score 50.48%, and the collective optimum 50.64%. The handoff inserted the separable formula directly and assigned identical maps to the first two null controls. Those outputs are consistency checks on the supplied formulas.

## What an imperfect CNOT does

Use the specific adaptive detector of R576, Observe §3. It needs four or five logical CNOTs on balanced flags. Minimality is open. After each CNOT, independently replace its two outputs with a maximally mixed pair uncorrelated with the rest with probability $p$. Write $v=1-p$. All other operations, flags, preparations, storage and feed-forward are ideal. **The gain over chance**, divided by $a^4/4$, is

$$
 R_{\rm fixed}=\tfrac34 v^2,\qquad
 R_{\rm collective}=\tfrac38 v^2+\tfrac5{32}v^3+\tfrac{23}{96}v^4+\tfrac{11}{48}v^5 .
$$

The first two gate replacements erase the difference because every term is traceless on each input spin. Equal flags supply the first collective term. For balanced flags work in the Bell-label and XOR basis $(\ell,d)$ of Observe §3. Each XOR replacement commutes with the other XOR gate. The optional last CNOT acts on the remaining two qubits only when $d=00,11$. Its replacement makes the conditional sign expectation one quarter of the sign operator's trace. The eight signed traces with replacement mask bits for XOR 1, XOR 2 and the optional last gate are

$$
 160,\quad 68/3,\quad 68/3,\quad 0,\quad 96,\quad20,\quad20,\quad0 .
$$

The script evaluates these traces in integer arithmetic. Weight by the mask probabilities and multiply by $6v^2/(16\cdot96)$. Charging $v^5$ to every balanced contribution assumes any fault erases the whole signal. The resulting 14.38% and 15.66% thresholds belong to that heuristic.

| Equal scores under pair replacement | Replacement probability |
|---|---:|
| Fixed vs ideal separate | 13.39746% |
| Adaptive collective vs ideal separate | 16.47167% |
| Adaptive collective vs fixed | 22.14665% |

In the simpler uniform Bell-label replacement model the first threshold corresponds to **10.04810% actual label mismatches** because one in four replacements accidentally matches. None of these thresholds is a hardware error specification.

## Two-tick walk and the null trials

For scalar hidden delay $\phi$ set $k=\sin^2(\phi/2)$, $\theta=y_1+y_2$. Multiplying the two step matrices and averaging over the three ring momenta gives the return blocks on a plus launch

```math
 \tfrac12[(e^{i\phi}-1)\sin y_1\sin y_2 I+i\sin\theta\,Y],\qquad
 \tfrac i2[\sin y_2\cos y_1+e^{i\phi}\sin y_1\cos y_2]Y .
```

Hence $p_{\rm site}=\sin^2\theta/2-k\sin y_1\sin y_2\cos\theta$ and $p_{\rm launch}=k\sin^2y_1\sin^2y_2$. The script checks 200 settings. Under a common additive phase error $\delta$, the site contrast between $(90°,90°)$ and $(0°,0°)$ equals $k\cos(2\delta)$. The alternative $(90°,-90°)$ reproduces the signal itself and is unsuitable as the matched null.

For at least three returns in six independent signal trials, the exact null rate ceiling for 1% false positives is 0.08472995. The handoff's 0.084 is conservative. Its 8.13% false negative rate assumes signal probability $0.75(1-0.084)$. With only a common offset producing site-null rate 0.084 near zero phase error, the false negative rates are **4.43% for site** and **8.25% for launch**.

This decision uses only six signal trials. Zero returns in six null trials still allows a null probability up to 0.53584 at one-sided 99% confidence. A simple test actually using all 12 trials declares a difference when the signal count exceeds the matched null count by at least five. Under independent draws with a common unknown null probability $q$, the false positive probability is $t^5(6-11t)$ for $t=q(1-q)$. Its maximum is $13/4096$ at $q=1/2$. The price is only 53.39% power at ideal rates 0.75 and 0. Drift or unequal detector errors can invalidate the shared-null assumption. No physical experiment was performed.
