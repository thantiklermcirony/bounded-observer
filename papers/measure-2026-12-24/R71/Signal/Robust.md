# A geometry test that survives uncertain launch speed

**R71 · Daniel John Murray · Bounded Observer programme**  
[Quantum reader](README.md) · [Hamiltonian](Dynamics.md) · [Concentration proof](Bound.md) · [Unknown geometry](../Inverse/README.md) · [Enclosures](results.txt)

Allow the central speed to be anywhere in $[5.94,6.06]$, independently for each candidate. Keep unit twist. The original integrated responses overlap. The new reader compares two parts of the path. Its four ranges stay separated, including the quantum motion estimate below.

## 1. The cancellation

Use $R=1.3$ and $P(y)=16y^4(1-y^2)^2$ for $0\le y\le1$, zero outside. Let $F_R(u)=P(|u|/R)$ with the [same convention on the sphere](Dynamics.md). Replace the original coupling profile by

```math
F_*(u)=F_R(u)/2-F_{R/2}(u).
```

The collective motion still supplies the signal and the switching. Since $`-1\le F_*\le1/2`$ the memory energy remains positive. Let $\rho(u)=ds/du$ be the time per radial distance on the outward center trajectory. Then the integrated response is

$$
C=\tfrac12 J(R)-J(R/2)
=\frac12\int_0^R P(u/R)[\rho(u)-\rho(u/2)]du .
$$

A constant speed makes this zero. Positive deceleration gives positive response. No extra timing series is needed in the device. Its two weights are encoded in the same field-dependent energy.

## 2. Why endpoint calculations cover every speed

The largest possible radial displacement by $1/4$ is 1.515. On $[0,1.515]$ all four $S_q C_q$ are nonnegative and bounded by 13, and $S_q^2<9$ where $C_q=S_q'$. Thus the velocity stays positive since $5.94-(5/3)13/4>0$. On changing independent variable from $s$ to $u$ the equations become

$$
s'=\rho,\qquad \rho'=e^{2s} S_q(u) C_q(u)\rho^3 .
$$

The larger launch speed starts with smaller $\rho$. It has smaller $s$ at positive $u$ and smaller $\rho'$ wherever $S_q C_q>0$. These strict inequalities persist by a first-crossing argument. Hence both $\rho(u)$ and $\rho(u)-\rho(u/2)=\int_{u/2}^u\rho'(y)dy$ decrease with initial speed. The slow endpoints have crossed $R$ by $15/64$ by the [Taylor enclosures](check.py). All larger speeds therefore finish by then too. The single and double weights have extrema at the endpoints with no scan between them required.

| Curvature parameter | Original $J$ range, rounded | New $10^6 C$ interval, rounded out |
|---:|---:|---:|
| +1 | 0.087995 to 0.089811 | 294 to 315 |
| 0 | 0.088323 to 0.090162 | 449 to 481 |
| −1 | 0.088768 to 0.090639 | 661 to 708 |
| −2 | 0.089371 to 0.091286 | 951 to 1019 |

The raw overlap is a constructive ambiguity for any noiseless observation restricted to $J$. Continuity supplies a launch speed producing 0.0896 in every row. The compensated gaps are at least 134 millionths, even with the rounding. The last-to-first gap on a circle of period 1250 millionths is 525.

## 3. A finite register

Use the same action with eight rotor pairs and $`g_l=\pi\,800\,2^l`$, $l=0,\ldots,7$. Bit one selects the positive coupling. For label $n$ encoded in binary, $`\gamma_n=2\pi\,800\,n-G`$ where $G=\sum g_l$. Up to common phase the comparison dynamics gives $`\exp(-2\pi i\,800\,n C)`$.

Prepare normalized amplitudes $c_n/Z$, where $c_n$ is the coefficient of $z^n$ in $(1+z+\cdots+z^{31})^8$ and $Z^2=\sum c_n^2$. The last seven amplitudes vanish. This is a specified coherent preparation of 256 levels and can require entanglement among the eight pairs. Measure in the inverse discrete Fourier basis and map result $m$ to $m/(800\cdot256)$ modulo $1/800$. Report the nearest of the four intervals in circular distance.

Allow an additional common bias of at most six millionths in the encoded value, meaning a phase linear in $n$ added at the end. This does not cover arbitrary force perturbations or independent phase drift. If the Fourier estimate misses that biased value by at most 60 millionths, total displacement is at most 66, strictly below 67 in the same units.

Write $\alpha$ for the circular error in turns. The ideal amplitude for a particular output is
$$
\frac{1}{16Z}\left(\sum_{j=0}^{31}e^{2\pi i j\alpha}\right)^8 .
$$

For an error larger than 60 millionths, $0.048<|\alpha|\le1/2$, hence $|\sin(\pi\alpha)|>0.15$. The geometric sum has magnitude at most $1/|\sin(\pi\alpha)|$. Summing the probability over at most 256 outputs gives failure amplitude at most $`1/(Z\,0.15^8)<3.44\times10^{-5}`$. The check uses exact integer coefficients for $Z^2$.

## 4. The quantum error under speed uncertainty

Use [the same even packet and momentum bounds](Bound.md) with incident phases $\exp(\pm i Mv u)$ at the actual central speed. Orthogonality need no longer be exact. Integration by parts in the oscillating overlap $\epsilon$ gives

```math
|\epsilon|\le\frac{\|a'\|}{Mv}=\frac1{\sqrt{3M}\,v}<10^{-14}.
```

Normalize the even sum by $\sqrt{2(1+\epsilon)}$. The overlap is real by symmetry and preserved in each sector. The unit odd comparison in the previous kinetic estimate now has norm $\sqrt{(1-\epsilon)/(1+\epsilon)}$. Its effect on the momentum estimate is bounded by $2v|\epsilon|$ for these overlaps. Using $3r$ in place of $2r$ covers both this correction and the normalization in the energy estimates.

The derivative bound is $(1/2+2)16/R<30.77$. The same short-arc argument as before gives a chord Lipschitz bound of 33 on the sphere, using the full response range of 1.5 for larger arc differences. Now $G<641000$, so replace $400000/M$ in the relative energy estimate by $31000000/M$. The coefficient of $E$ stays below 24 even at speed 6.06. This still gives $r<7\times10^{-12}$. The norm error for the full register is bounded by

```math
\delta_*=\frac G4[34(1+\eta)r+\eta]<3.74\times10^{-5}.
```

The factor 34 includes the normalized two-branch estimate. Applying the wrong-outcome projector and the triangle inequality gives total error probability **below $5.14\times10^{-9}$** from the unrounded [interval calculation](results.txt). The analogous mean expansion comparison differs from the corresponding speed-matched classical answer by less than $2.52\times10^{-17}$.

These are model guarantees through one prescribed read window. They assume identical field geometry within each run, a calibrated radial scale, known unit twist, the specified kinetic couplings, an exact initial register and an ideal joint Fourier measurement. No dynamical implementation of that last measurement or stable record beyond the window is supplied. The large normalization was chosen to give an explicit sufficient example. It has not been minimized.
