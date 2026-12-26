# The moving observers can work separately

**R222 · Reduction to single-carrier experiments and classical records**

[Guide](README.md) · [Motion](Motion.md) · [Autonomous timer](Reference.md) · [Numerical check](clock.py)

The controlled collective transformations of Motion look expensive. There is a second way to test exactly the same leading coefficients. Give each laboratory its own particle, a two-state tag, a path bit and a timer. The laboratories need correlated preparation settings and calibrated phase conventions. No quantum state or quantum control has to span laboratories. Every target interaction in this version acts by multiplication in its position coordinate.

## 1 · The classical list

For each trial draw the random settings of Motion. For particle $j$ specify central momentum $p_j$, starting offset $\delta x_j$ and alternative offset $\delta y_j$. Use

* $x_j=u k_j,\ y_j=-u k_j$ for the balanced triple, or
* $x=(k,-k,r l,-r l)$ and $y=(l,-l,r k,-r k)$ for the two pairs.

Within each species in a trial use the same $p_j$ and velocity $v_j=\nabla E_j(p_j)$. Each list has zero sum in each species. Keep the classical setting for preparation and control, then average the **complex products** over trials before taking an absolute value. No setting-dependent phase correction is applied to this average.

## 2 · Each station

Suppress $j$ and set $a=\delta(y-x)$. Launch at momentum $p+\delta x+\delta^3 z$, with $z$ a smooth packet of bounded support as in Motion. Use a tag with energies $0,-v\cdot a$, to which a common constant can be added. In the tag basis define the self-adjoint involution

```math
 S_a=\begin{pmatrix}0&e^{-ia\cdot X}\\ e^{ia\cdot X}&0\end{pmatrix}.
```

Here $X$ is position. This pointwise matrix of norm one takes tag zero to tag one and adds momentum $a$. A second application restores both. The alternative path is selected by the path bit, starting in equal superposition. The combined free energy difference on the initial support is

$$
 \Delta= E(p+\delta y+\delta^3 z)-E(p+\delta x+\delta^3 z)-v\cdot a.
$$

The compensating tag splitting removes the linear term **in each apparatus**. It sums to zero species by species. It may even use a common estimate of the central velocity with error $O(\delta)$ within each group. The sum still cancels and the individual detunings are still $O(\delta^2)$. On the shifted tag-one image the reverse difference is the negative. Thus the proof in [Reference](Reference.md) applies on the union of the two supports with the same small-gap bound. Use its two static positive interactions $\theta'(q)(I-S_a)/2$ on the controlled path. A separate timer of the same species suffices for each apparatus.

The narrower momentum packet matters. By integrating the gradient difference along the common displacement $\delta^3 z$ we get

$$
 \Delta=E(p+\delta y)-E(p+\delta x)-v\cdot a+O(\delta^4)
$$

uniformly over the settings. Its initial position width is $O(\delta^{-3})$ and the spread due to the known offset over the flight is $O(T\delta)$. Both are $o(T)$ in the stated window. For $T=\delta^{-7/2}$, an aperture of radius $\delta^{-13/4}$ around the co-moving centre covers the ideal packets with probability tending to one by the second moment estimate. This describes packet size. The Hamiltonian used here is the full multiplicative profile.

## 3 · What is actually recorded?

Let $c_j$ be the normalized complex path coherence of station $j$ in the convention $\langle X_{\rm bit}\rangle+i\langle Y_{\rm bit}\rangle$ for arms ordered free, controlled. In each trial independently pick either Pauli quadrature fairly. Record twice the signed result for the first, or $2i$ times the signed result for the second. This random number has conditional mean $c_j$. Conditional independence makes the product unbiased for $\prod_j c_j$. Its magnitude is at most $2^m$ for $m=3$ or $4$. The sample mean over $n$ independent trials thus has root mean square complex error at most $2^m/\sqrt n$. Multiplying separately averaged outcomes would generally give a different and incorrect answer.

By telescoping products of contractions, the average complex product differs from

```math
 \mathbb E\exp\left\{-iT\sum_j [ E_j(p_j+\delta y_j)-E_j(p_j+\delta x_j)]\right\}
```

by $O_m((T\delta^4)^{1/3}+T\delta^4)$ with fixed apparatus constants. The bracket is the central-ray energy difference used in both tests. Taylor expansion therefore gives **the same limiting tests** for the trace-free cubic and for proportional Hessians. The combined observable can be estimated by ordinary records from separate observers. Each station also works for the explicit failing band of Motion.

## 4 · What was traded?

The original reversal does not require a setting record at reception. This version programs both contacts with the same $a$ in each run. It uses calibrated offsets, coherent path detection, a tunable tag, matched flight lengths and a common convention for combining phases. A duration error $o(\delta^{-2})$ per station is sufficient because of the small detuning. Systematic phase errors do not vanish just by repeating trials. The tag could be encoded in momentum-shifted internal modes with a specified gap. Its availability remains a physical assumption.

The interaction is local in the **target position argument** and the switch depends on the auxiliary timer coordinate. Together they are a joint potential on configuration space. This is not a construction from short-range fields in ordinary space. The apparatus supplies a spatial phase pattern and absorbs momentum. A spatially local, momentum-conserving implementation and the reason nature would preserve the averaged fringe for all preparations remain separate questions. A fully operational test also needs calibrated packet shapes, resolution and a finite prediction gap.
