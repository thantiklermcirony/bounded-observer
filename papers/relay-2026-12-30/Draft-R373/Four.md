# A four-setting experiment with a rejection threshold

**R373 · Written derivation · Synthetic inputs only**

[Paper](Witness.pdf) · [Code](four.py) · [Recorded output](four.txt)

The proof in the paper uses short-time coefficients. This test uses positive, finite waiting times. It can reject the **whole single-rate class** in the specified model even when a candidate has hopping, an unobserved quantum apparatus, a separate apparatus evolution at each charge and a rate operator which does not commute with those evolutions.

## 1. Assumptions and readings

Take a time-independent generator $G$ as on page 2 of the paper. The null hypothesis is

$$
G=I\otimes A+Q\otimes B+Q^2\otimes C+H\otimes T
$$

with a single common matter direction $H$ made of number-preserving one-site and pair terms. The hidden apparatus is initialized in the same state $\sigma$ in all four settings. No lower eigenvalue bound is needed. An independent, protected two-level reference is supplied.

Choose sites 1 and 2. The two configurations $u_S,v_S$ differ only in whether site 1 or 2 is occupied. Add spectators $`S=\varnothing,\{3\},\{4\},\{3,4\}`$. All other sites are empty. Write the four settings as $0,3,4,34$. In each, prepare

$$
|\psi_+\rangle=(|u_S,0\rangle+|v_S,1\rangle)/\sqrt{2}
$$

on matter and reference. Let matter and apparatus evolve for a time $t$, leaving the reference protected. Read the projector onto the same state with a minus sign. Count every miss, including departures from the two configurations. For $U=\exp(-itG)$ the hit probability is

```math
p_S(t)=\tfrac14\|(U_{u_Su_S}-U_{v_Sv_S})\sqrt{\sigma}\|_{\rm HS}^2 .
```

Here $U_{ij}$ are operators on the apparatus. The reference labels remove cross terms between the two paths. In particular a matrix element hopping from one configuration to the other cannot contribute directly to this amplitude.

Use the same delay distribution for all settings, independent across trials, with a fixed delay allowed. Assume for every used delay and sector that $`t\|G_k-c_kI\|\le z`$ for some real scalar $c_k$ in that sector. The norm is the operator norm. This is an upper bound on the full evolution, including the unobserved apparatus. Without it the numerical threshold below has no justification.

## 2. Four lengths

Let $L_S=2\sqrt{\mathbb E_t p_S(t)}$. With $\Delta_S=G_{u_Su_S}-G_{v_Sv_S}$ and $b=(\mathbb E_t t^2)^{1/2}$,

```math
\left|L_S-b\|\Delta_S\sqrt\sigma\|_{\rm HS}\right|\le
e=\frac{z^2}{2}+\frac{z^3}{3}.
```

To see this, remove the common scalar phase and put $Y=t(G_k-c_kI)$. For $z\le\pi$, $\cos Y$ lies between $(1-z^2/2)I$ and $I$. The difference of its two diagonal blocks has norm at most $z^2/2$. For the sine part use $`\|\sin Y-Y\|\le z^3/6`$ twice. Multiplication by $\sqrt{\sigma}$ costs at most the operator norm since $`\mathrm{Tr}\,\sigma=1`$. Apply the reverse triangle inequality in the Hilbert space including the random delay. The cosine estimate in fact holds for all real $z$.

Under the null, $\Delta_S=d_ST$ where the $d_S$ are real. Since $H$ has only one-site and pair contributions, $d_{34}=d_3+d_4-d_0$. Define the distance to the allowed sign choices by

```math
D(L)=\min_{a,b'\in\{-1,1\}}\left|L_{34}-\left|aL_0+b'L_3+L_4\right|\right|.
```

One may set the last sign inside the absolute value to positive by an overall reversal. Each length enters with Lipschitz constant one. Thus **$D(L)\le4e$ for every null model**. The probability of a hit at charge three alone would be insufficient.

## 3. Finite trials

Use $N$ independent Bernoulli trials per setting. For observed hit rate $\hat p$ the two-sided error probability for $|\sqrt{\hat p}-\sqrt{p}|>a$ is at most $2e^{-Na^2}$. Indeed the exponential moment $(1-p+p e^t)^N$ and optimization in $t$ give the usual tail bound $e^{-ND(q\Vert p)}$ at a one-sided threshold $q$. Jensen's inequality for the log gives $D(q\Vert p)\ge -2\log(\sqrt{pq}+\sqrt{(1-p)(1-q)})\ge(\sqrt q-\sqrt p)^2$. Limits cover zero probabilities. A union bound gives simultaneous amplitude error

$$
r=2\sqrt{\log(8/\delta)/N}.
$$

If preparation, timing mismatch and readout together introduce at most $s$ additional error in each **amplitude** $2\sqrt p$, reject when

$$
D(\hat L)>4(e+r+s).
$$

This controls false rejection by $\delta$. A defensible bound on $s$ is required. If the bound is instead $\epsilon$ in probability, a conservative conversion is $s=2\sqrt{\epsilon}$.

## 4. A separated alternative

Let $F=(n_1-n_2)/2$, with a qubit apparatus, and take

$$
G_{\rm split}= F\otimes X+(Q-I)F\otimes(Z-X).
$$

In the third count the apparatus multiplier is $2Z-X$, squaring to $5I$. Thus the hit probabilities at the four settings are $`\sin^2(\sqrt{c}\,t/2)`$ for $c=1,1,1,5$ respectively, for any common apparatus state. For $G_{\rm single}=F\otimes X$ all four use $c=1$. At a fixed $t=.43$ these predictions give the illustration on page 1. **The bounded-duration test uses earlier times** so that a wider family of rival generators can be excluded.

Choose $t\in[.125,.130]$, $z=.146$, $N=2{,}000{,}000$ per setting, $\delta=.01$, $s=.0004$. The alternative meets the bound since $.130\sqrt5/2<.146$. Let $l,h$ be the endpoints of $2\sin(t/2)$ and $a,b$ those of $2\sin(\sqrt5 t/2)$. A sum of three lengths from $[l,h]$ with signs has absolute value at least $3l$ if the signs agree and at most $2h-l$ otherwise. Hence

$$
D(L)\ge\min(3l-b,a-2h+l)>0.08508 .
$$

The computed rejection threshold is 0.0630071 to the displayed precision. Use the exact formula for a decision. With probability at least 99% the alternative gives a measured distance above 0.06886, even after the stated errors. This is uniform over the common timing distributions in the given interval. These bounds apply separately to each prespecified experiment.

The [simulation](four.txt) gave 0.000159 for the single-rate example and 0.099442 for the alternative. It also checked the analytic null bound on 80 further cases. Eight million trials, a protected reference, the global scale bound and small systematic errors are substantial requirements. Failure to reject does not establish a single rate. Rejection can expose a failed preparation or a term beyond the assumed interaction class. It would not by itself exclude any general theory of gravity.
