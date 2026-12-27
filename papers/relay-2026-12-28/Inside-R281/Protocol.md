# Two different questions for the detector

[Guide](README.md) · [Selection criterion](Filter.md) · [Probe of a whole channel](Joint.md) · [Count examples](counts.txt) · [Unknown-axis proof](robust.py)

## Can the retained observations rule out a Gaussian precursor before a hard cutoff?

Count **every start**. The cutoff can remove BB and full only. Unrelated failures may use some of the total probability. The measured lower and middle outcomes must be retained with known unit efficiency on this scale. Fix the input and a candidate Bell basis using an independent pilot. The [input procedure](Inputs.md) can guide this choice. Do not recycle pilot outcomes for the validation.

On independent, identically prepared trials at a fixed horizon $N$, count lower outcomes AA or empty with probability $X$ and middle AB with probability $r$. For the middle outcome randomly measure one of $XX,-YY,ZZ$ with equal probabilities, in the locked local bases. Here $X,Y,Z$ in a measurement label mean Pauli operators. Let $p$ denote the probability of a positive sign product conditional on AB.

The fidelity with the chosen Bell state is $(1+3(2p-1))/4$. A pure amplitude with singular values $h_1,h_2$ has overlap squared with that Bell state at most $(h_1+h_2)^2/2$. Applying this to a minimizing decomposition gives

```math
 K\ge r[(3p-2)/2]_+ .
```

With error budget $\alpha$, invert one-sided binomial tails at $\alpha/3$ for an upper limit $X_+$ and lower limits $r_-,p_-$. For $p$ condition on the number of middle events and use zero if there were none. By the union bound, simultaneously with confidence at least $1-\alpha$, the rival requires

```math
 r_-[(3p_--2)/2]_+\le\sqrt{u(1-r_--u)},\qquad
 u=\min(X_+,(1-r_-)/2).
```

The right-hand side maximizes the available allowance over the permitted lower probabilities. Reject only for a strict violation. No adjustments for calibration error are implicit.

| Starts | Lower | AB | Positive | Margin at 95% | Reject |
|---:|---:|---:|---:|---:|:---|
| 1,000 | 0 | 125 | 125 | −0.06038 | No |
| 10,000 | 0 | 1,250 | 1,250 | +0.03944 | Yes |
| 10,000 | 70 | 1,250 | 1,250 | −0.03020 | No |
| 1,000,000 | 0 | 1,625 | 1,625 | −0.00126 | No |
| 10,000,000 | 0 | 16,250 | 16,250 | +0.00016 | Yes |

[These synthetic tables](counts.py) illustrate costs at two very different emission rates. They are neither power calculations nor a recommendation to keep sampling until a test passes.

## How far is the measured ensemble from a Gaussian mixture?

This second test concerns the **state after acceptance**. Normalize $a+b+c+d+r=1$ using the [five outcomes](Filter.md). No further selection is allowed. Assume trusted qubit measurements within AB. In either local triple suppose the absolute dot product between distinct Bloch axes is at most $\kappa<1$. A shared coordinate frame is unnecessary. Choose one of three paired signs uniformly and independently after preparation. Put

```math
 S=\sum_{j=1}^3\mathbb E[1_{AB}\,\mathrm{sign}_A\mathrm{sign}_B\mid j],
 \quad \beta=1+2\kappa,\quad V=\frac{S-\beta r}{3-\beta}.
```

For $S\ge0$ the exact least arbitrary fraction required alongside a Gaussian mixture, over all compatible states and allowed axes, is

```math
 \Lambda=[V-2\sqrt{ab}-2\sqrt{cd}]_+ .
```

The exact least trace distance to that class, using half the trace norm, is

```math
 \Delta=\sup_{x,y>0}
 \frac{[V-xa-b/x-yc-d/y]_+}{1+\max(x,1/x,y,1/y)} .
```

[Proof with explicit optimizers](robust.py) diagonalizes the two-qubit score in local frames. The within-arm Gram matrices bound its two highest eigenvalues in sum by $2\beta$. A Bell projector then bounds the excess score. Paired side penalties follow by the arithmetic-geometric mean inequality. A mixture of two Bell projectors and the observed side populations attains both minima with appropriate axes. The distance proof moves mass into the smaller member of each side pair until the Gaussian allowance is sufficient. The matching penalties in the dual test certify optimality.

A reported minimum arbitrary weight of 2% can coexist with minimum distance 0.000101013. The sharp lower envelope is $(1-\sqrt{1-\Lambda})^2$ through $3/4$ and $\Lambda-1/2$ thereafter. The two reports answer different questions.

For fixed-horizon validation with a prespecified grid of $m$ penalty pairs, score AB as $`(3\,\mathrm{sign}_A\mathrm{sign}_B-\beta)/(3-\beta)`$ and the four sides as $-x,-1/x,-y,-1/y$ respectively. For each pair set $M=\max(x,1/x,y,1/y)$. With at most a fraction $\eta$ of records arbitrarily replaced by in-range outcomes, subtract from each empirical mean

$$
 \left(1+\max\left(M,\frac{3+\beta}{3-\beta}\right)\right)
 \left(\eta+\sqrt{\frac{\log(m/\alpha)}{2N}}\right).
$$

Conditional bounded-difference concentration and a union bound give simultaneous lower scores. Maximize positive parts for weight. For distance divide each by its own $1+M$ first. Independently justified bounds on losses and axis calibration are essential. When source and orientation drift together the certificate concerns the ensemble with the classical context retained. Alternating opposite Bell states and flipping the measurement signs can produce a perfect score while the unlabelled mean state is a Gaussian mixture. [Synthetic replay and failure cases](robust.txt)

For an experiment where every preparation separately passes, see [the common-operation test](Joint.md).
