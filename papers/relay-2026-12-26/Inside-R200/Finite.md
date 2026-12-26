# A matched pair the alternative model cannot transfer

**Daniel John Murray · The Bounded Observer · R200 · Finite exclusion test**

[Guide](README.md) · [Rational bounds](finite.py) · [Transcript](finite.txt) · [Formal inequalities](Transfer.lean)

The R199 counterexample allowed a reliable record of how a charge moves, yet failed the proposed energy law. Here is a test of that **same** counterexample with a field measurement. We exhibit equal total energy and momentum with unequal record contrast. This calculation requires neither a fitted derivative of the velocity nor an infinitesimal collision.

## 1 · The setup

Use the spinless Pauli–Fierz fiber of R199 at zero photon mass, bare mass one and light speed one. For fixed total momentum $p n$, $|n|=1$, the energy $E(p)$ is the spectral infimum of

```math
 \tfrac12|p n-P_f+G|^2+H_f,\qquad
 G=\sum_\epsilon\int_{|k|<\Lambda}\frac{g\,\epsilon}{\sqrt{|k|}}
 (a_\epsilon(k)+a_\epsilon^\dagger(k))\,d^3 k .
```

The field operators $P_f,H_f$ sum momenta and energies $|k|$. Use two orthonormal transverse polarizations, $\Lambda=2\cdot10^{-8}$ and $8\pi g^2\Lambda=1$. Thus $J=8\pi g^2\Lambda^2/2=10^{-8}$. This is an extreme model calibration to test an inference. The charge is not identified with a particular physical particle. The [historical measurement](Evidence.md) gives a separate way to test that identification.

Compare independently prepared instances on a fixed log-width shell of soft modes in the common charge-relative convention. The R199 window argument gives the coherent displacement $-g |k|^{-3/2}\epsilon\cdot v/(1-n_k\cdot v)$ for the limiting record at almost every momentum inside the unit ball, $n_k=k/|k|$. For each fixed log width $T$, first take the outer radius to zero with the energy window much narrower than the inner radius. Use the same conventions and calibration on all trials. If the shell states are available, the limiting swap expectation of two records is

$$
 P=\exp[-(T/\Lambda) f(\chi)],\qquad
 f(\chi)=\chi\coth\chi-1,\qquad
 \cosh\chi=\frac{1-v\cdot w}{\sqrt{(1-|v|^2)(1-|w|^2)}} .
$$

The velocity is the derivative of the interacting energy, radial by rotation invariance. This is a comparison of separate records. The outgoing far field from a collision of two charges is a different observable.

## 2 · Certified energy and velocity bounds

For $`0<b<1`$ put $H_b=\mathrm{atanh}(b)/b$,

$$
 D(p,b)=pb-(b^2+1-(1-b^2)H_b)/2,\qquad
 p_b=b+[(1+b^2)H_b-1]/(2b).
$$

The estimates used here are

$$
 D(p,b)\le E(p)\le D(p,b)+\tfrac12[(p-p_b)^2+JH_b],
 \qquad (E'(p)-b)^2\le(p-p_b)^2+JH_b .
$$

For clarity, subtract $b$ times the mechanical momentum along $n$ from the kinetic energy and complete the remaining square. Completing the field square then subtracts the angular integral $[1-(1-b^2)H_b]/2$. For the upper bound use the above coherent displacement with $v=bn$ above a vanishing lower cutoff. In this state the limiting mean of $P_f-G$ is $(p_b-b)n$, and the summed variance is $JH_b$ by transversality. This yields the upper energy estimate. For the last inequality use the concavity of $E(p)-p^2/2$, an infimum of affine functions. At a differentiability point,

$$
 D(p,b)+tb\le E(p+t)\le E(p)+t E'(p)+t^2/2 .
$$

Take $t=b-E'(p)$. The argument also works along a signed axis. The angular integrals and the trial construction are expanded in R199, Witness and Velocity. The replay encloses $H_b$ by a positive series and its remaining geometric upper bound. It performs all comparisons using exact rationals.

## 3 · Two pairs in one energy and momentum class

Choose axial radii $p_-,p_+$ independently in the intervals of half width $10^{-9}$ about 0.83 and 0.99. Both axial momenta point along the same axis $n$. Let $c=(p_-+p_+)/2$. The transverse pair is

```math
 c n\pm \sqrt{q^2-c^2}\,e,\qquad e\cdot n=0,\qquad |e|=1 .
```

Its total momentum is identical. Its common radius $q$ is chosen to satisfy $2E(q)=E(p_-)+E(p_+)$. The rational bounds show

| Quantity | Lower | Upper |
|---|---:|---:|
| Mean axial energy | 0.2439514745 | 0.2439514812 |
| Energy at 0.9131284 | 0.2439514274 | 0.2439514330 |
| Energy at 0.9131286 | 0.2439515315 | 0.2439515371 |

Continuity gives a solution strictly between the two transverse radii. The velocity bound on a covering by 30 short intervals gives $E'(p)>0.38$ almost everywhere on $[0.8,1]$. The energy is locally Lipschitz by the same concavity argument, hence the solution is unique. At fixed $p_-$ the dependence of $q$ on $p_+$ is locally bi-Lipschitz by these upper and lower slope bounds. We can therefore choose all three radii outside the null set of bad radii. Choosing the frame by a common random rotation keeps all four momenta in the good set almost surely by rotational invariance of area. This use of narrow intervals avoids demanding a theorem at preassigned exceptional points.

The three radial speeds are within 0.00011 of 0.47749926, 0.55875500 and 0.52039593 respectively. For the axial pair use $\tanh\chi_N=(v_+-v_-)/(1-v_+ v_-)$. For the transverse pair use

$$
 \cosh\chi_T=1+\frac{2v_q^2}{1-v_q^2}\left(1-\frac{c^2}{q^2}\right).
$$

Now $f(\chi)=\mathrm{atanh}(\tanh\chi)/\tanh\chi-1$ has a positive series in $\tanh^2\chi$. Bounding the two arguments separately gives

```math
 f(\chi_N)>0.00410206,\qquad f(\chi_T)<0.00338424,\qquad
 f(\chi_N)>1.212\, f(\chi_T).
```

Thus the normalized negative log overlap changes by **more than 21.2%** from transverse to axial, independent of a common log width. The two energy and momentum totals alone do not set this record.

## 4 · What a comparison would cost

Set $T=5\cdot10^{-6}$ so $T/\Lambda=250$. The narrow bandwidth avoids saturating the comparison for the very large model coupling. Alternating exponential bounds give $P_N<0.35862$ and $P_T>0.42910$. The probabilities of the antisymmetric swap outcome $(1-P)/2$ differ by more than 0.035. This concerns exact limiting probabilities. Finite preparation and readout errors must be charged to any implementation.

For pure record states the trace distance is $\sqrt{1-P}$. The axial distance exceeds 0.80086 and the transverse distance is below 0.75559. A deterministic channel given just **one** transverse record with the member of the pair hidden must contract trace distance. To output the corresponding axial record, the two trace distance errors must therefore sum to more than 0.045. At least one exceeds **0.0225**. Extra information about the hidden member or access to the partner can invalidate this bound. This identifies a failure of blind transfer without assuming a particular detector.

These four records and their total costs are kinematically consistent comparisons. The one-charge Hamiltonian does not supply a two-charge scattering experiment realizing this exchange. Preparation of exact momentum eigenstates, control of very low frequency modes and estimates of event rates remain physical questions.

## 5 · A separate local prediction if the energy is smooth

For a strictly convex smooth isotropic energy with speed $v(p)>0$, the ratio of axial to transverse leading responses at equal small excess is

$$
 \frac{p v'(p)}{v(p)(1-v(p)^2)}=\frac{d\log(\gamma_v v)}{d\log p}.
$$

This follows from the two eigenvalues $v'$ and $v/p$ of the Hessian and the corresponding $\gamma^4$ and $\gamma^2$ in the record metric. Using the R199 speed intervals $0.43\pm0.00011$ and $0.55\pm0.00011$ at radii $0.740794\pm10^{-6}$ and $0.972218\pm10^{-6}$ gives a logarithmic secant slope greater than 1.189. Hence some local ratio exceeds 1.189 by the mean value theorem. This extra prediction requires smoothness. The finite comparison above does not.
