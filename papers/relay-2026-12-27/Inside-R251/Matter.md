# From opposite kicks to a test of the matter claim

**R251 · A local response to the parallel notes on matter and one-way motion**

[Overview](README.md) · [Energy and spectral weights](Balance.md) · [Different clocks](Clocks.md) · [Kick checks](kicks.txt)

The companion notes ask whether the absence of extractable work requires balanced chiral charges. There is a route which avoids postulating a universal current derivative with respect to chemical potential. It uses the spectral response of a conserved charge. The missing step becomes a quantitative claim about the completeness and normalisation of the low-energy description.

## 1 · Several hop lengths and several charges

Let $a=2\pi/L$ and let $A_d$ move integer charge $q$ forward by $r$ sites, so $d=qr$ with its sign. Group terms with the same signed displacement for the kick calculation. Let $H=V+\sum_d(A_d+A_d^\dagger)$ with $V$ invariant under the kick and

```math
 T_d+iJ_d=2\,\overline{\langle A_d\rangle},\qquad
 I=\sum_d dJ_d .
```

$I$ is the energy derivative at zero of a uniform phase $A_d\mapsto e^{itd}A_d$. Only allowed whole twists are interpreted as position kicks on the ring. Applying $\exp(-isa\sum_x x q_x)$ for $s=\pm1$ gives the exact energy changes

$$
 \Delta E_s=C+sB,\qquad
 C=\sum_d(\cos(ad)-1)T_d,\qquad B=\sum_d\sin(ad)J_d .
$$

The seam contributes integer turns. Passivity gives $C\ge |B|$. At unit displacement alone and $L>2$ this reduces to $|J_1|\le\tan(\pi/L)|T_1|$. For several displacements the correct tests constrain their sums,

$$
 |I|\le\frac{C+\left|\sum_d(ad-\sin(ad))J_d\right|}{a},\qquad
 |I|\le\frac a2\sum_d d^2\sqrt{T_d^2+J_d^2}.
$$

The first follows by adding back the sine remainder. For the second choose the sign opposing $I$ and use $|e^{iu}-1-iu|\le u^2/2$, by integrating the difference of the derivatives. The average current $I/L$ is $O(1/L)$ for a uniformly bounded per-site sum of second displacement moments. This is a finite version of the reasoning in [Watanabe's lattice Bloch theorem](https://arxiv.org/abs/1904.02700).

**Two failures worth keeping.** At $L=12$ with first and second hops at half flux the exact test saturates while $|I|=2.51764$ exceeds the naive single-hop estimate 0.98174. In a frustrated ground state even a separate test of the first hop fails. Some excited states pass both full kicks. Passing two tests cannot certify passivity against all operations. See [kicks.py](kicks.py).

## 2 · What the same measurement buys

For ordinary single-particle hopping and density-dependent interactions, return to the ungrouped terms $A_{q,r}$ with charge and distance specified separately. Write $T_{q,r}$ for twice their real expectation. A hop from $x$ to $x+r$ obeys

$$
 [A,A_{q,r,x}]=q(e^{ik(x+r)}-e^{ikx})A_{q,r,x},
 \qquad A=\sum_x e^{ikx}q_x .
$$

The second commutator therefore gives the exact first moment

$$
 F(k)=-2\sum_{q,r}q^2(1-\cos(kr))T_{q,r}.
$$

For this identity $V$ must commute with the chosen Fourier charge as well, as density interactions do. If all moved charges have magnitude one, $k=a$ gives

$$
 \boxed{F(a)=2C=\Delta E_++\Delta E_- .}
$$

Thus the two mean kick costs put a numerical ceiling on the opposite weight that can hide above a given energy. No free-particle picture enters this step. At other integer charges the phase uses $qr$ and the spectral weight uses $q^2(1-\cos kr)$. One must retain the labels or make another measurement. For collective moves the commutator involves the squared modulus of the total change in the probe, including cross terms.

More generally use the real and imaginary parts of $A$ to make two small-amplitude twists. The sum of the second derivatives of the mean energy at zero is $F$. This follows by differentiating twice and using $`[\mathrm{Re}\,A,\mathrm{Im}\,A]=0`$. It applies even when the whole-turn identity does not.

## 3 · Which charge conclusion is justified?

For several jointly commuting on-site charges take any real linear combination. The signed response is quadratic in its coefficients. Testing sums and differences polarises the result to mixed pairs. If a list of modes in a long tube really carries signed level $K=\sum_s \sigma_s q_s^2$ per wave index, and the omitted in-band response and tails meet the [integer bound](Balance.md), then $K=0$. Here $\sigma_s$ distinguishes the two orientations. The proof does not assert that a spectral weight must be quantised.

For a matrix of proposed signed weights $B$ the trace of the missing unsigned response must be at least the sum of the absolute eigenvalues of $B$ if the selection exhausts all but the missing part and includes the elastic contribution. In an eigenbasis of $B$, cancellation requires at least the absolute diagonal weight in each direction. Summing proves the bound. A single set of omitted modes may contribute to several probes. This is no particle count.

In a field, an additional physical calculation is needed to identify the number and orientation of modes per unit flux with the charge that couples to the field. Only then does a mixed quadratic level become a cubic charge relation. Longitudinal locality alone does not supply that identification. If the transverse area grows, the local energy budget generally grows with it. For area $A_\perp$ and flux count $N_\Phi$ the high-frequency bound per flux and per index scales at most as a constant times $A_\perp m/(|N_\Phi|L\Lambda)$ under the corresponding uniform local assumptions. Holding one flux quantum while scaling all lengths alike is insufficient for this estimate. One can first study a fixed cross section or specify a suitable flux-density limit.

**Conditional neutral atom.** Insert an odd colour count $N=2j+1$, a coloured pair of charges $Q\pm1/2$, a lepton pair $Y\pm1/2$ and a representation in which the mixed balance is $NQ+Y=0$. A colourless body made of $j+1$ upper and $j$ lower coloured constituents has charge $NQ+1/2$. Adding the lower lepton leaves exactly $NQ+Y$. Reversing the constituent counts and adding the upper lepton gives the same sum. The arithmetic is sound under these inputs. It does not select the handed representations, the flux response, the number of colours, the existence of the bound states or either neutral constituent separately. A nonzero atomic charge by itself would not demonstrate a work-extraction cycle.

## 4 · Boundaries of the argument

The difference between commuting microscopic charges and an effective central term is discussed directly in [Kapustin and Spodyneiko, pp. 5–6](https://arxiv.org/pdf/1904.05491#page=5). Their equilibrium energy-current result constrains the difference of chiral central charges under its own hypotheses. That is distinct from counting elementary lanes of arbitrary interacting matter. A lower-dimensional boundary can exchange charge with its bulk. [Ünal, Nardin and Goldman](https://arxiv.org/abs/2407.04639) provide a frequency-resolved example where the observed edge and the full system differ.

The finite inequality here replaces a high-energy extrapolation with a measured or bounded cost. It leaves open the slow and elastic sectors, the calibration of the continuum charges and the origin of the observed particle assignments. The [ring family](Clocks.md) proves why the kick data alone cannot select one common speed.
