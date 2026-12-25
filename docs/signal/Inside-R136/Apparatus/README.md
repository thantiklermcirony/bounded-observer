[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Apparatus/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Which recoil belongs to the clock?

**Daniel John Murray · Bounded Observer R136 · Finite quantum model**

[Reproduce](../../../../papers/signal-2026-12-25/Inside-R136/Apparatus/check.py) · [Saved results](../../../../papers/signal-2026-12-25/Inside-R136/Apparatus/check.txt)

Two incoming beams can excite the **same** moving detector to the **same** internal level in two ways. Both conserve energy and momentum exactly. Only one leaves the new level with the original detector's directional response. In the example the two candidate clock calibrations have gain products **1 and 2**. A separate transition distinguishes the endpoints.

This gives a way to challenge the assumption in R135 that one pair of directional gains describes optical readings, mechanical exchanges and a clock. The example uses a chosen spectrum. Its purpose is to exhibit compatible measurements, to identify distinct ways they can fail and to separate recording a reading from physically converting a beam. All numbers are synthetic.

## 1. What the apparatus compares

Set beam speed and the action unit to one. Right and left rays of positive energy $q$ carry momentum $q$ and $-q$. Use additive energies and signed momenta in one lab. A ground detector $A$ starts at momentum $p$. For an excited label $b$ and incoming rays $r,l$ the resonance condition is

$$
E_A(p)+r+l=E_b(p+r-l).
$$

The recoil is part of the observed channel. To calibrate a single right ray, set $l=0$, find the excited label reached, then find the energy $r_0$ reaching that same label from rest. Record $d=r_0/r$. Likewise record $\ell=l_0/l$ on the left. The rest **absorption** line includes recoil. Substituting the zero-momentum internal gap can spoil the comparison. See [Giuliani, equations 8 and 12](https://arxiv.org/pdf/1502.05736#page=6) for the relativistic one-ray calculation.

For the witness the ground energies at $|p|=0,6,15$ are $8,10,17$. The chosen excited energies are $E_b(k)=\sqrt{b+k^2}$ on the finite list of modes used. First scan the eight labels $80,96,112,128,144,160,192,256$. The initial calibration uses incoming energy 2. Repeat at 4 and 6, including the sum check $2+4=6$.

| Initial $p$ | Right rest readings for 2, 4, 6 | Left rest readings | $d,\ell$ |
|---:|---:|---:|---:|
| $-6$ | 4, 8, 12 | 1, 2, 3 | $2,1/2$ |
| 0 | 2, 4, 6 | 2, 4, 6 | $1,1$ |
| 6 | 1, 2, 3 | 4, 8, 12 | $1/2,2$ |

The scanner tests equality of energy at the recoiled momentum. It takes no gain or target cost as an argument. These are separate preparations. Absorption changes the detector. A new reading requires a fresh detector or reversal with the rays accounted for.

## 2. A finite crossing from optics to mechanics

In an elastic trial write signed net right and left inputs as $u,v$. Negative entries leave as radiation. The ground state ends at $j=p+u-v$. Search for a successful exchange. On a fresh trial starting at rest, replay both rays at their separately calibrated rest energies with the same signs. Applying the calibration to outgoing modes uses reversibility and a common ray standard. Check that the replay actually scatters.

Independently stop the resulting body at momentum $k$ against a support going from $-k/2$ to $k/2$ at equal support energy. A battery scans levels 0 through 12 from an initial zero. Its successful level reads $E_A(k)-E_A(0)$. Compare this with the proposed transformed cost $du+\ell v$.

| Lab change | Lab $u,v$ | Rest replay | Final $k$ | Battery |
|---|---:|---:|---:|---:|
| $0\to6$ | $4,-2$ | $4,-2$ | 6 | 2 |
| $6\to0$ | $-4,2$ | $-2,4$ | $-6$ | 2 |
| $6\to-6$ | $-6,6$ | $-3,12$ | $-15$ | 9 |

All three reflected trials also pass. The lab's last exchange spends zero net energy. Its rest replay spends nine. They are different physical preparations. Identifying the replay with what a moving observer measures in the original experiment requires physical equivalence of the preparations across frames. The apparatus tests a consequence of that premise.

**Finite implication without a dispersion law.** Suppose the outward exchange from rest uses right input $a$ and left output $b$, with $a>b>0$. Then $p=a+b$ and $K=a-b$. If the reversed trial replays from rest to the reflected state $-p$ with equal cost, its two signed rays are uniquely $-b,a$ by energy and momentum balance. Thus $da=b$ and $\ell b=a$. If the calibration also adds at $a+b$ on both channels, the direct opposite trial with rays $-p,p$ predicts

$$
\frac C K=\frac{(a+b)(\ell-d)}{a-b}
=\frac{(a+b)^2}{ab}=4+\frac{(a-b)^2}{ab}.
$$

This gives $9/2$ in the witness. Alter only $E_A(\pm15)$ to 18. All the optical entries and all four rest comparisons survive. The two opposite replays fail. An independently prepared body at $|k|=15$ now deposits 10. Failure of a real transition alone would be ambiguous since coupling can vanish.

## 3. A clock with a second test of the endpoint

Use two incoming rays to reach level $B$ with label 144. With positive integer energies up to 4 per ray the rest match is $(2,2)$. At $p=6$ there are two matches. Probe the resulting level on another line, $144\to288$, whose rest absorption energy is 6. Use only the **right** auxiliary gain to select the endpoint. Reserve the left gain and the two phase comparisons for checks.

| Incoming $r,l$ | Endpoint $k,E_B$ | Auxiliary right, left gains | Phase ratios $2/r,2/l$ |
|---|---:|---:|---:|
| 1, 2 | 5, 13 | $2/3,3/2$ | $2,1$ |
| 4, 1 | 9, 15 | $1/2,2$ | $1/2,2$ |

The second row retains the initial response. Change $E_{144}(\pm9)$ from 15 to 16. Every ground one-ray calibration and mechanical result stays fixed. Only the unmatched moving pairs survive in the scan.

**Why the product diagnoses recoil in the chosen shell model.** For this paragraph assume square-root spectra with rest energies $m,M$ and $M>m$. Squaring the one-ray resonance gives $d_A=(E_A-p)/m$ and $\ell_A=1/d_A$, and similarly for $B$. Write $h=d_B/d_A$. Subtract the endpoint energies and momenta to obtain $2r=M/d_B-m/d_A$ and $2l=M d_B-m d_A$. Multiplying gives the exact defect

```math
\boxed{(M-m)^2-4rl=mM\,\frac{(h-1)^2}{h}.}
```

For positive incoming energies the product of the two rest-to-moving pair ratios is at least one. Equality holds exactly when the auxiliary right response is unchanged. This conditional identity explains the two numerical answers. It cannot establish the spectrum that was used to derive it.

**What the phase test reads.** Interfere the joint branch containing $A$ and two rays with the recoiled $B$ and vacuum. Assume calibrated phase delays on the ray branch. Translating the right and left references by $t-x,t+x$ contributes $\theta=r(t-x)+l(t+x)$. Vary each delay separately to resolve the two coefficients. At rest use duration $\tau$. Matching the two phases individually on an unwrapped branch gives $(t-x)/\tau=2/r$ and $(t+x)/\tau=2/l$. For the selected row one solution is $(t,x,\tau)=(5,3,4)$ times a common scale. Both contributions equal 8 times that scale. A phase of the whole isolated system would be unobservable on one energy shell. This comparison uses a controlled relative phase. Actual transport along $x/t=3/5$ and a freely carried clock rate require separate evidence.

## 4. A link to the disputed rest energies

Let $G$ be an independently measured zero-momentum gap, so each balanced rest ray costs $G/2$. Assume matched endpoint gains $d,\ell$ with $d\ell=1$, and write $X=(\ell-d)/2\ne0$. If the paired lines obey $dr=\ell l=G/2$, momentum conservation gives $k-p=r-l=GX$. Suppose independent motion comparisons of the R135 kind give $p=M_A X$ and $k=M_B X$ for the two levels. Then

$$
M_B-M_A=G.
$$

Thus the two rest offsets agree. A connected ladder would retain one common offset. If the momentum relation $(k-p)-(M_B-M_A)X$ is bounded in magnitude by $e$ and the two line residuals by $e_R,e_L$, the discrepancy in the displayed identity is at most $(e+e_R/d+e_L/\ell)/|X|$. This assumes exact momentum conservation and calibrated gains. The witness has $X=3/4$ and $(9-6)/X=4$. A mass inferred from precisely the same recoil supplies no independent validation.

## 5. The finite reversible machine

Assign each setting a conserved selector label, an input configuration with blank memory and an output configuration with a marked, energetically degenerate memory. Include all rays, body, support and battery present in the setting. The model permits the swap of these two joint states exactly when their additive energy and momentum coincide. Leave unmatched modes fixed. Use separate selectors to avoid conflicting swaps. This ideal resonant coupling is an assumption. The calculation supplies neither a local interaction nor a way to engineer an exact spectral filter for unknown matter.

A four-position hand provides an autonomous sequence. Let $H_0,P$ be the additive charges. Let $H_c$ have Fourier eigenvectors with components $i^{nj}/2$ at hand position $j$ and eigenvalues $2\pi n/4$ for $n=0,1,2,3$. One unit of evolution advances the hand. Define

$$
W=\sum_{j=0}^3 |j\rangle\langle j|\otimes W_j,\qquad
H=H_0+W(H_c\otimes I)W^\dagger .
$$

Each $W_j$ preserves both charges. The static Hamiltonian conserves them and includes the hand interaction. From hand zero with $W_0=I$, hand $j$ carries $W_j$ applied to the input up to free evolution. For a swap $S$ use $I,S,S,I$. A mark can be read at hand 2. For interference use $I,F,F D F,I$ with $F$ the two-state Hadamard and $D$ the diagonal relative delay $e^{-i(\theta+\chi)},1$. The mark probability is $\sin^2((\theta+\chi)/2)$. Untouched memory uncomputes on the cycle. Exporting a permanent copy adds another record. The timing hand sequences the measurement and supplies no inference of a moving clock's rate.

## 6. Why a physical frequency converter runs out

Replacing a right ray $q$ by a right ray $dq$ changes both energy and momentum by $(d-1)q$. If every other subsystem returns to its original charges, a nonzero ray requires $d=1$. More generally, with no other exchanges, $n$ consecutive conversions require

```math
n|1-d|q\le\min(\mathrm{span}\,E_{\rm reservoir},\mathrm{span}\,P_{\rm reservoir}).
```

This follows by summing the two balances. The example saturates the bound with five reservoir states $E=P=3j$ for $j=0,\ldots,4$. Swap a right ray of 6 and level $j$ with a right ray of 3 and level $j+1$ wherever possible. From zero the first four rays convert. The fifth remains at 6. Comparing readings avoids spending that conversion resource. It still requires detectors, preparations and records.

Run **python -B check.py** in this folder. Charge comparisons and the recoil identities are exact. The Fourier hand and interference probabilities are checked numerically to $10^{-12}$. No laboratory data, continuous motion, field dynamics or unique theory of nature follow from this finite construction.
