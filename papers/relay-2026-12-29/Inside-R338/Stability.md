# A record survives even when the wave can split

**Daniel John Murray · Bounded Observer · R338 · Mathematical counterexample**

[Guide](README.md) · [Calculation](stability.py) · [Results](stability.txt)

R337 found that unequal speeds open a wide-angle conversion channel. Does this destroy an observer's ability to carry a record? **No, even with the conversion switched on throughout storage.** A resonance tells us the frequency mismatch. Record loss also depends on how strongly the incoming wave couples to the available outgoing states.

Here is a coherent two-state memory in the same model. It uses the faster waves themselves. All of the positive and negative frequency branches participate in the analysis. No weak-coupling expansion in time is used.

## The test

Use the regular triangular grid with $n$ cells each way and both incidence multipliers one. Use the contact of R337, *Balance*, on every horizontal bond. The speed ratio is $R=1/\sqrt6$. The one-pulse generator couples one vertex and two face amplitudes to three edges per translation cell by the two blocks

```math
X=\begin{pmatrix}e^{ix}-1\\e^{iy}-1\\e^{i(x+y)}-1\end{pmatrix},\qquad
Y=\begin{pmatrix}1&-e^{-iy}\\ e^{-ix}&-1\\-1&1\end{pmatrix}
```

at momentum $(x,y)$, with the adjoints on the reverse blocks. In position space the contact sends the horizontal vertex difference to two copies of the corresponding face difference, and the face difference to two vertex differences. Include the adjoints and a common real multiplier $g$. The free two-pulse generator adds the two one-pulse energies. This is the same finite one-plus-two sector restriction as in R337.

Take $k=(h,0)$ with $h=2\pi j/n\le 0.1$ and positive integer $j$. Let $\psi_+,\psi_-$ be normalized positive-frequency vertex waves at $k,-k$, chosen as complex conjugates. Store a qubit in their span. For example, two orthogonal records are the standing waves $(\psi_+\pm\psi_-)/\sqrt2$. Both have the **same** distribution of total momentum.

**Result.** At time $t$ project back onto the original one-pulse code. A successful projection gives the initial qubit exactly up to a common phase. The failure probability satisfies

$$
P_{\rm loss}(t)\le |g|^2(20+34h^2 |t|)^2.
$$

For $g=10^{-3}$ this is below $0.003$ throughout $|t|\le h^{-2}$. The wave period is of order $h^{-1}$, so the number of reliable periods grows without bound. Many wavelengths can fit in the room. For example take $n=m^3,j=m^2$ and let $m$ grow. The wave number and ratio of wavelength to room size both go to zero.

The wide split still exists on the periodic continuation. For the norm squared $x^2+xy+y^2$ take daughters at $k/2\pm ht(-1,2)/\sqrt3$. As in R337 the frequency mismatch changes sign across $`t_*=\sqrt5/2`$ at small $h$. The horizontal face differences have leading projections proportional to $h(1/6\pm t/\sqrt3)$, both nonzero there. Thus a vanishing interaction vertex at the continuum resonance cannot explain storage.

## 1. Only a small part of the contact is near resonance

Work at total momentum $k$. The vertex wave and its negative-frequency partner span the vertex site and its edge gradient. Their energies are $\pm E$ with $`E=\sqrt2\,|e^{ih}-1|`$. They couple only to pairs of face waves. Indeed $X^\dagger Y=0$ separates the free sectors, and taking a pair back by the contact produces only a vertex site. Uncoupled edge zero modes can be omitted.

For each grid momentum $p$ the other momentum is $q=k-p$. From the vertex site the outgoing coupling vector before multiplication by $g$ is, up to phase,

```math
\frac{|e^{ih}-1|}{n}\, y(p)\otimes y(q),
```

where $y(p)$ is the adjoint first row of $Y(p)$. The normalization comes from three factors $1/n$ and a sum over $n^2$ cells. Since $`\|y\|=\sqrt2`$, the full contact in this block has norm $2|e^{ih}-1|\le 2h$.

Call a pair near if its energy is within $h/5$ of $E$. The unsigned face energies, from $Y^\dagger Y$, are

$$
w_\pm(p)=\sqrt{3\pm |z(p)|},\qquad z(x,y)=1+e^{ix}+e^{-iy}.
$$

We count possible $p$ for **all** signed pairs. A near energy lies between $1.2h$ and $1.7h$.

* A difference of two energies on the same band has magnitude at most $h$. The largest and smallest singular values of $Y$ are the maximum and minimum output norms over unit inputs. Each varies by at most $`\|Y(p)-Y(-q)\|=|e^{ih}-1|`$, and the bands are even.
* A positive sum must use two acoustic modes $w_-$. Then $w_-(p)\le1.7h$. Since $9-|z|^2=4(\sin^2(x/2)+\sin^2(y/2)+\sin^2((x+y)/2))\le6w_-^2$, each coordinate in $[-\pi,\pi]$ has magnitude below $7h$.
* A positive difference between distinct bands is optical minus acoustic. Each energy differs from $\sqrt3$ by at most $1.7h$, so $|z(p)|\le1.7(\sqrt6+\sqrt3)h<7.2h$. Now $|2\cos(|x|/2)-1|\le|z(p)|$, and likewise for $y$. Factoring the cosine difference and using $\sin u\ge2u/\pi$ on $[0,\pi/2]$ gives $||x|-2\pi/3|\le\pi|z(p)|$. Each coordinate is within $23h$ of one of $\pm2\pi/3$.

Thus five boxes of half-width $23h$ cover the possibilities. Each coordinate interval contains at most $46j+1\le47j$ grid points. The contact restricted to near pairs has norm at most

$$
\frac{2h}{n}\sqrt{5(47j)^2}<34h^2.
$$

This counts each momentum once, using the full norm there even if several bands are near.

## 2. Exact control of storage

Temporarily delete the near couplings, leaving a generator $K'$ on the parent and the remaining pairs. The free generator $K_0$ on this space has gap at least $h/5$ from $E$ to everything except $\psi_+$. The state $u(t)=e^{-itK'}\psi_+$ satisfies

```math
\|(K_0-E)u(t)\|\le\|(K'-E)\psi_+\|+\|K'-K_0\|\le4|g|h .
```

Its component perpendicular to $\psi_+$ therefore has norm at most $20|g|$. Extend the truncated evolution by free near pairs. Restoring their contact changes the evolved vector by at most $34|g|h^2|t|$, by integrating the difference of the two unitary evolutions. Squaring proves the bound.

Translation symmetry prevents transitions between the two total momenta. The full generator is real symmetric in position space, so its exponential is symmetric under transpose. The return amplitudes of conjugate initial vectors are identical, including their phases. The evolution projected onto the code is therefore a scalar times the identity. This proves the assertion for an arbitrary superposition, without reading the conserved momentum label.

## 3. A finite-size strengthening

For the fundamental mode $j=1$ and all sufficiently large $n$ divisible by three the free gap is at least $h/50$. Thus the same residual argument with **no deletion** gives $P_{\rm loss}\le(200g)^2$ at every time. For $g=10^{-4}$ this is $0.0004$. This statement uses the sparse momentum grid relative to the parent wave number.

To see the gap, any sequence of near pairs has bounded integer offsets from the centres in Section 1. Pass to a fixed offset $(a,b)$ on a subsequence. The only zeros of $z$ are $\pm(2\pi/3,2\pi/3)$, so the mixed-band case centres there. Put $Q(a,b)=a^2+ab+b^2$. At zero the acoustic frequency has leading term $h\sqrt{Q(a,b)/3}$. At either zero of $z$ the modulus of its first derivative along $(a,b)$ is $\sqrt{Q(a,b)}$. Consequently the limiting pair energies divided by $h$ are

$$
\frac{\sqrt{Q(a,b)}+\sqrt{Q(1-a,-b)}}{r\sqrt3},\qquad
r=1\ \text{for a sum},\quad r=2\ \text{for a mixed difference}.
$$

They stay more than $1/40$ from $\sqrt2$, the limiting parent value. If either coordinate has magnitude at least eight, $Q\ge48$ suffices. For the remaining 225 offsets per case the [integer check](stability.py) brackets each square root by adjacent multiples of $10^{-9}$. The nearest limiting gap is about $0.02916$ and comes from the mixed difference. This proves the eventual $1/50$ bound by contradiction. Small rooms may miss it, as [the run](stability.txt) shows for $n=72$.

## Scope

This is a prepared, spatially extended code with a global projection at readout, in a translation-invariant device. Its record remains visible in the original one-pulse subspace despite genuine coupling to other states. The construction supplies no autonomous writer, protection against arbitrary noise, local decoder or thermodynamic mechanism for creating observers. It shows why the existence of a long-lived coherent record, even on the faster branch with conversion available, cannot by itself select a common speed.
