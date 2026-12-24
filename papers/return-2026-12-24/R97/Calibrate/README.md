# Five arm readings locate the strength origin

[R97 overview](../README.md) · [Twin apparatus](../Twin/README.md) · [Single-device tags](../Label/README.md) · [External gaps](../../R96/Lines/README.md) · [Exact check](check.py) · [Replay](results.txt)

**Four equal-yield comparisons determine the ratio. One extra comparison fixes all four strengths up to scale, even with unknown losses and mistaken arm labels.** With four external daughter fractions from a single device, this also determines the detuning and bare offset in daughter mass units. If those fractions already supply the ratio, four carefully chosen Twin comparisons suffice.

## 1. The five settings

Assume the [Twin single-excitation construction](../Twin/README.md), known preparation labels and an unknown rectangle

$$
(x_G,x_A,x_B,x_{AB})=(x,x-a,x-b,x-a-b),\qquad x>a+b,\quad a>b>0 .
$$

On a retained ready event, the observed left frequency for ordered pair $(i,j)$ is

$$
y_{ij}=F(p_{ij}),\qquad p_{ij}=\frac{x_i}{x_i+x_j},\qquad
F(p)=\frac{u(1-p)+vp}{w(1-p)+zp}.
$$

Here $u,v$ are probabilities of a retained left report on a true right or left event, and $w,z$ are the respective retention probabilities. Require $0\le u\le w\le1$, $0\le v\le z\le1$, $uz\ne vw$. The detector is fixed over all settings. Exclude blanks, require positive retained yield, and permit a different unmonitored delay law in each setting. The fifth setting generally **changes** the ready yield. Raw clicks per launch would mix yield with arm preference.

Use $(G,AB),(A,B),(B,A),(AB,G),(G,A)$ in that order. The first four share the denominator $S=2x-a-b$. Fractional linear maps preserve cross ratios since each difference acquires a determinant and two denominator factors which cancel. Therefore

$$
r=\frac ab=\sqrt{\frac{(y_1-y_2)(y_3-y_4)}{(y_1-y_3)(y_2-y_4)}}>1.
$$

Define

$$
k=\frac{r-1}{r+1},\qquad \lambda=\frac{a+b}{S},\qquad
(v_G,v_A,v_B,v_{AB})=(1,-k,k,-1),\qquad f_i=\frac{x_i}{S}=\frac{1+\lambda v_i}{2}.
$$

Both $k$ and $\lambda$ lie in $(0,1)$. The first four observations are values of $H(t)=F((1+\lambda t)/2)$ at the four $v_i$. Interpolate $H$ from rows 1, 2 and 4. Explicitly, let

$$
J_{a,b,c}(t)=\frac{(t-a)(b-c)}{(t-c)(b-a)},\qquad
H=J_{y_1,y_2,y_4}^{-1}\circ J_{1,-k,-1}.
$$

Each chart sends its three inputs to $0,1,\infty$. The third row is already accounted for in $r$. For any pair,

$$
H^{-1}(y_{ij})=\frac{2p_{ij}-1}{\lambda}=\frac{v_i-v_j}{2+\lambda(v_i+v_j)}.
$$

Opposite inputs have $v_i+v_j=0$, hiding $\lambda$. The fifth setting gives

$$
t=H^{-1}(y_5)=\frac{1+k}{2+\lambda(1-k)},\qquad
\boxed{\lambda=\frac{(1+k)/t-2}{1-k}},\qquad
\boxed{F(p)=H((2p-1)/\lambda)} .
$$

This proves uniqueness of $f_i$ and the conditional detector function. It predicts all sixteen ordered readings. If $r$ is known independently, skip row 3, leaving rows 1, 2, 4 and 5. Extra readings provide checks.

**Feasibility in reverse.** Require every inversion used above to exist, $r>1$, $0<\lambda<1$, and reproduction of the readings. Check that the recovered $F$ has no pole on $[0,1]$ and both endpoints in $[0,1]$. These tests suffice. Choose denominator sign positive and normalize by a common factor so its maximum endpoint is one. Denominator and numerator endpoint values supply valid $w,z$ and $u,v$. A further common reduction in all four probabilities leaves $F$ fixed. Absolute retention cannot be learned from conditional frequencies alone. Any $S>0$ gives a compatible rectangle $x_i=S f_i$.

## 2. Why the extra comparison matters

Five settings are generically minimal for this blind experiment with fixed choices of ordered pairs. With four distinct input probabilities, agreement of their one cross ratio is enough for a fractional linear transformation to carry one input quadruple into another. On an open set of $(k,\lambda)$ where the inputs are distinct, that scalar is a smooth rational function. If nonconstant, near any regular point its level set is a curve. If constant it gives no information there. Nearby points on the curve require only a nearby detector adjustment, by the three-point interpolation formula. Strict detector endpoint bounds and absence of poles persist under small adjustments. Fewer distinct probabilities are even less restrictive, since three can always be matched locally. Accidental coincidences of two otherwise different inputs occur on exceptional sets. With $r$ given, the same three-point argument leaves $\lambda$ free for three generic settings.

This lower bound concerns conditional probabilities alone. Independently calibrated ports, known detector endpoints, measured retention or additional dynamical information can change it. Recovery can be poorly conditioned when $\lambda$ is small, $k$ is near one, or the detector is close to constant. The exact solution supplies no finite-count precision guarantee.

## 3. Adding the four external gaps

Use the **single-device** spectrum $\Omega_i^2=\Delta^2+4g^2 x_i$, $`M_i^\pm=M_*+(\Delta\pm\Omega_i)/2`$ and daughter $m=M_G^->0$ from R96. This assumes the same strengths as in the Twin experiment. The Twin device's own splitting depends on a sum of strengths and must not be substituted here. Assume $g,\Delta>0$ and four positive daughter fractions $\rho_s^\pm=m/M_s^\pm$ for $s=A,B$.

Sort $h=1/\rho-1$ in increasing order. Require $`0<h_B^-<h_A^-<h_A^+<h_B^+`$, with $h_A^-+h_A^+=h_B^-+h_B^+=2C$. Then $C=\Omega_G/(2m)$. Define $P_s=h_s^-h_s^+$. The squared splittings give

$$
P_s=\frac{\Omega_G^2-\Omega_s^2}{4m^2}
=\frac{g^2S}{m^2}(f_G-f_s).
$$

Thus the spectra alone supply $r=P_A/P_B$. With the reconstructed $f$ require

$$
L=\frac{P_A}{f_G-f_A}=\frac{P_B}{f_G-f_B}>0,\qquad C^2>L f_G.
$$

The strict inequality enforces positive detuning magnitude. The solution is

```math
\boxed{\frac{g\sqrt S}{m}=\sqrt L,\qquad
\frac{\Delta}{m}=2\sqrt{C^2-Lf_G},\qquad
\frac{M_*}{m}=1+C-\sqrt{C^2-Lf_G}}.
```

Conversely, choose any $m,S>0$, set $x_i=S f_i$ and use these quantities. Then $\Omega_s^2/(4m^2)=C^2-P_s=(h_s^+-h_s^-)^2/4$, reconstructing both gaps for each parent pair and a positive spectrum on the four selected blocks. A known larger single-device maximum $f_{\max}$ requires $1+C>\sqrt{C^2+L(f_{\max}-f_G)}$ for the full single-device spectrum. The Twin apparatus needs its own positive-offset condition if its levels are interpreted as masses.

The two undetermined scales are the energy unit $m$ and strength normalization $S$, with $g$ compensating any change in $S$. Positive detuning is an assumption. If signed detuning is allowed, flipping $\Delta$ and replacing $`M_*`$ by $`M_*+\Delta`$ preserves the paired masses and the arm test. Zero detuning corresponds to equality in the bound above. If exactly the same detector also reads the [single-device changed tag](../Label/README.md), each such observation $y_i^{\rm tag}$ must give the same $f_i F^{-1}(y_i^{\rm tag})=O/S$. A known absolute changed weight $O>0$ would then fix $S$. Sharing a detector between the two types of tag is an extra premise.

## 4. Exact counterexample and replay

The [standard-library script](check.py) uses rational arithmetic and instances with rational $r$. Run **python -B check.py**. It recovers all sixteen ordered readings for sixteen combinations of strengths and detectors, including reversed labels. It also constructs two models with exactly the same four opposite readings and identical external gaps $(1/10,1/5,9/5,19/10)$ in daughter units. Both have physical detectors and positive detuning.

| $\lambda$ | $g^2S/m^2$ | $\Delta^2/m^2$ | First four readings | Fifth reading |
|---:|---:|---:|---|---:|
| $2/5$ | $11/8$ | $3/20$ | $93/166,\ 3819/9418,\ 211/442,\ 19/58$ | $5343/10498$ |
| $4/5$ | $11/16$ | $61/40$ | Same | $657/1310$ |

The fifth reading distinguishes them. The [replay](results.txt) also rejects an impossible detector endpoint despite valid readings at all sampled settings, an impossible squared detuning and a repeated-output control. These are synthetic consistency tests, with no experimental data.
