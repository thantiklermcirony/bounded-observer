# Checking the forecast and reversal bound on complete paths

Run `python -B path.py` with Python 3.10 or newer. No packages are needed. [Source](path.py) · [Deterministic output](path.txt)

## A tempting substitution fails

In the noisy four-site ring, the visible labels and waits look identical in either direction. Replacing the complete path likelihood ratio by the visible one **breaks both bounds**.

The four sites have signs $+,+,-,-$ in order. The walker steps clockwise with probability $9/10$ at a constant total rate. Two channels carry even labels, with the label matching the destination sign chosen with probability $9/10$. Start in uniform phase. Reflection $x\mapsto1-x\bmod4$ reverses the stationary walk while preserving site signs. Independent reporting noise preserves that symmetry. The script verifies equality of forward and reversed probabilities for all $2^{11}=2048$ eleven-label words. The waits are independent, identically distributed exponentials.

Use a fair forecast for the first prediction. Thereafter give the penultimate label probability $369/1250$ of recurring next. The expected ten-score sum is $294912/390625$. The visible log likelihood ratio is zero. Consequently Jensen gives

```math
 \log\mathbb E_V e^{S_{10}/128}\ \ge\ \frac{2304}{390625}\ >\ \frac5{1024}
 = 8\cdot10\,(1/128)^2.
```

The sharper bound in [the path proof](Path.md) also fails for visible likelihoods at $t=1/12$. The complete path calculation passes throughout.

## How the replay integrates silent paths

Write $f_e=\pi_x w_e$ for the stationary flux of edge $e$ leaving state $x$, $r_e=f_{\mathrm{rev}(e)}$, $s_e=(f_e+r_e)/2$, and $g_e=\sqrt{f_e r_e}$. Include unmarked transitions. Let $d_x$ sum **all** outgoing physical fluxes and let $b$ sum all marked physical fluxes. For any choice $u=f,r,s,g$, the first marked edge has weight $u_e/b$. From a previous post-event state $z$, the next marked edge leaving $x$ has transfer weight

```math
 H_u(z,x)u_e,\qquad H_u=(\mathrm{diag}\,d-U_{\mathrm{silent}})^{-1},
```

where $U_{\mathrm{silent}}$ contains only off-diagonal unmarked fluxes of $u$. Each integrated holding factor divides by the original total rate $d_x/\pi_x$. Summing the resulting geometric series yields $H_u$. In particular the geometric weights retain **the original $d$ and $b$**. Renormalizing would discard the likelihood discount.

The dynamic program groups by post-event state, last two labels and rational cumulative score. The $g$ histogram is exactly the forward score law weighted by $e^{-\Lambda/2}$. Each bin is bounded by the corresponding reference bin. Independently, the script enumerates triples of full marked edges. When the unmarked graph is a forest, backtracking cancels in the ratio and this gives an exact joint law of score and $e^{-\Lambda}$, including zero ratios. On the irreversible unmarked cycle, hiding silent paths strictly increases the geometric overlap on all 64 supported marked triples. The resolvent sums those paths before any information is dropped.

Six models cover paired labels, unequal marked inflow and outflow, silent motion, a zero-count state, the noisy ring and absent reverse channels. Each prefix through ten scores is checked at $t=1/128,1/12,1/6$, and $1/2$ including unmarked motion. For a reference log bound $B$, the code verifies $\sum_a p(a)e^{ta-B}\le1$ using the rational upper estimate $e^x\le(1-x/256)^{-256}$ for $x<256$, rounded upward on a rational grid. Only the displayed moments and caps use floating point. These are model checks, with no experimental data.
