# How a reader can discover a ratio missing from its instructions

**Daniel John Murray · Bounded Observer R538 · Paper theorem · 1 January 2027**  
[Matrix checks](blind.py) · [Transcript](blind.txt) · [Sharp costs](Cost.md) · [Alternative preparation](Exchange.md)

A reader can count excitations of two labelled kinds. Can it learn the ratio of their energy gaps using a measurement that conserves energy for **every** possible ratio?

Yes, for the specified source. There is also a paired source with identical separate records and no information about the ratio accessible to a reader restricted to one pair at a time. The difference is which timing information the two collections share.

## 1. The experiment

Let $a,b>0$ be the gaps, $a/b=p/q$ in lowest terms with $p+q\le D$. Each block contains $K$ balanced two-level copies of each kind. Label normalized symmetric occupation vectors by $`z=(x,y)\in\{0,\ldots,K\}^2`$. Put

$$
 b_j=2^{-K}\binom Kj,\qquad P_z=b_xb_y,\qquad E_z=ax+by.
$$

Each block starts with amplitudes $\sqrt{P_z}$ and undergoes a common translation. In the first experiment it has been averaged exactly over translations, retaining coherence within each total energy. Its matrix is

```math
 \rho_{z,z'}=\sqrt{P_zP_{z'}}\,\mathbf1[E_z=E_{z'}].
```

Two blocks are supplied independently. The reader has no access to whatever removed the coherence. Exact averaging is a source promise. A device computing labels $px+qy$ to perform this average would already know the answer. Section 5 weakens that promise.

## 2. A single measurement

Take $M=2K+1$, $`\ell\in\{0,\ldots,M-1\}^2`$ and $\theta_\ell=2\pi\ell/M$. For each combined occupation vector $t$ form

```math
 v_{t,\ell}=\sum_{z:\,z,t-z\ \mathrm{allowed}}e^{i\theta_\ell\cdot z}|z,t-z\rangle,\qquad
 F_\ell=M^{-2}\sum_t |v_{t,\ell}\rangle\langle v_{t,\ell}|.
```

Summing these positive effects over the grid kills all unequal pairs of labels by the finite geometric sum. Diagonal entries sum to one. On unused sectors complete the measurement by invariant effects. Every term has fixed $t$, so it conserves both excitation counts separately. The measurement requires coherent access within known count sectors. This is a finite form of a [relative phase measurement](https://arxiv.org/abs/quant-ph/0209101). See also [Marvian and Spekkens on symmetry modes](https://arxiv.org/abs/1312.0680).

**Blind moment identity.** For identical independent inputs $\sigma$ and $\Delta=(v,-u)$ with $1\le u,v\le K$,

$$
 \mathbb E\cos(\Delta\cdot\theta_\ell)
 =\left|\sum_z\sigma_{z,z+\Delta}\right|^2 .
$$

Expand the probabilities and multiply by the desired character. The grid sum selects displacement $\Delta$ in the first block and $-\Delta$ in the second up to swapping signs. At width $M$ no two possible displacements alias. Summing over the totals lets the two starting indices run independently, giving a number times its conjugate. Taking the real part preserves it.

Extend weights by zero. For the supplied state and $h_j=\sum_i\sqrt{b_i b_{i+j}}$, writing $\theta_1,\theta_2$ for the two reported angles,

```math
 \boxed{\mathbb E\cos(v\theta_1-u\theta_2)=(h_vh_u)^2\,\mathbf1[va=ub].}
```

The same pair of angles scores every reduced candidate $u/v$. For ordered levels with $a=E_1-E_0$, $b=E_2-E_1$ this locates the middle level at normalized position $p/(p+q)$. The additive zero and energy unit remain free. Repeating for more levels assumes the corresponding two-level preparations are available.

## 3. A finite budget

Let $s_i=\sqrt{b_i}$. The squared distance from $s$ to its unit shift is $2(1-h_1)$. The triangle inequality bounds the distance to the $j$-shift by $j$ times the unit distance. Also

$$
 2(1-h_1)\le\sum_i\frac{(b_i-b_{i-1})^2}{b_i+b_{i-1}}=\frac{2}{K+1}.
$$

Skip zero denominators. For the equality use $(b_i-b_{i-1})/(b_i+b_{i-1})=1-2i/(K+1)$ and recognize the weights $(b_i+b_{i-1})/2$ as the fair binomial of size $K+1$, with variance $(K+1)/4$. Hence

$$
 h_p h_q\ge 1-\frac{p^2+q^2}{K+1}>\tfrac12
 \quad\text{for}\quad K=2D^2 .
$$

The true mean exceeds $1/4$. Every false mean is zero. Retain empirical means above $1/8$. For $`N<D^2`$ candidates use $n=\lceil128\log(D^2/\delta)\rceil$ independent pairs of blocks. Each cosine lies in $[-1,1]$. The [one-sided bounded sum inequality](https://doi.org/10.1080/01621459.1963.10500830) gives at most $\exp(-n/128)$ chance of crossing the threshold the wrong way per candidate. The union bound gives error at most $\delta$. Output a ratio only when a single candidate remains. The sufficient budget is $4Kn$ two-level copies.

The [converse](Cost.md) allows arbitrary collective measurements and shows that the best worst-case order for fixed block budgets in this model is $\Theta(D^2\log(D/\delta))$. For engineered inputs a uniform coherent spread over occupations attains the sharper optimal order $\Theta(D\log(D/\delta))$. Both counts exclude the costs of preparing and measuring the states. The [one-gap study](Ladder.md) optimizes the weights at the smallest possible width.

## 4. A control with the same marginal states

Give both blocks one and the same random translation. Each single block is still $\rho$. Every measurement conserving both totals separately has the same statistics as on the untranslated pure input. The common time cancels before averaging. All candidates simultaneously attain their full means $(h_vh_u)^2$, irrespective of the actual ratio.

Thus **every marginal check can pass while the joint experiment loses its ability to identify the ratio**. For a measurement on one pair, or a succession of such measurements with only classical memory between trials, the entire accessible law is independent of the gaps under this control. A reader carrying another timing reference needs separate analysis.

**A way out, and a test of the explanation.** Suppose two successive pairs have independent common times. Store one intact block from the first pair, discard its mate and compare it with one block from the second. Tracing away the mates leaves exactly $\rho\otimes\rho$. The same device now has its original signal again. No locally observable population has changed. If a single common time is shared by the entire archive, every globally invariant collective measurement still loses the signal by the same cancellation argument. A memory able to retain the unmeasured block is an extra physical resource. A classical log of the earlier angle alone cannot do this.

This suggests three experimental arms with identical local checks. Compare records from the same launch, compare records from independently randomized launches after storage, then destroy coherence in each stored occupation basis. Wrong modes should register in the first arm, only the resonant mode should register in the second, and all nonzero modes should vanish in the last. A failure to recover after storage could indicate lost coherence or shared timing between launches. The [matrix checks](blind.py) include the partial traces. A physical trial would also require independent tests of memory survival and preparation. This control differs from the [fixed-total pair source](Exchange.md), in which common evolution leaves the paired state itself unchanged.

## 5. What if the averaging is imperfect?

For the original launch and any classical joint law of common times $T_1,T_2$, the exact formula becomes

$$
 (h_v h_u)^2\ \mathbb E\cos((va-ub)(T_1-T_2)).
$$

For independent uniform times on $[0,T]$ the multiplier is $\mathrm{sinc}^2((va-ub)T/2)$ where $\mathrm{sinc}(x)=\sin(x)/x$ with value one at zero. At detuning at least $\omega$ the remaining multiplier is at most $4/(\omega T)^2$. No finite time uniformly separates arbitrarily small detunings. With exact averaging two irrational ratios such as $\sqrt2$ and $\sqrt3$ both give the same diagonal state at every finite block size. The rational promise matters.

**A reader can abstain.** For independent shots conditional on any predetermined time pairs, let $A_{uv}=(h_vh_u)^2$ and $\bar X_{uv}$ be the observed mean. Retain candidates with

$$
 \bar X_{uv}\ge A_{uv}-\sqrt{2\log(2N/\delta)/n}.
$$

All observed means are within the displayed radius of their expected averages except with probability at most $\delta$. The true candidate always attains its full expectation. A unique survivor is correct on that event. A common drive should make every candidate survive. A hidden phase specific to one species can defeat this rule. Its assumptions include launch calibration, known labels, common evolution within each block and correct readout. Persistent errors need separate bounds.

With just a repeated discrete step this procedure detects a relation modulo a full turn. [Exchange](Exchange.md) constructs a fixed-total version and shows when a second step helps.

## 6. Scope

An observer can infer a relative feature of dynamics using interactions that do not encode the answer. The calculation uses no spatial metric. It assumes a finite quantum model, two recognizable kinds, additive occupations, coherent access and a stable preparation rule. It does not derive these from boundedness, select nature's energies or explain the existence of the observer. The next physical question is how a system can supply, store and independently vary the two histories at the required cost.
