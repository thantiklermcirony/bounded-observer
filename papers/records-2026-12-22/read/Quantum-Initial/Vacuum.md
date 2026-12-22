[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Vacuum.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What vacuum stress changes in the paired echo

[Guide](README.md) · [Six-rate argument](../Initial-Data/Dynamics.md) · [Earlier echo](../Initial-Data/Echo.md) · [Exact calculation](../../collection/Quantum-Initial/vacuum.py)

**Result.** A state-independent trace can remove one of the six independent pressure changes needed by the previous argument. In a coupled cosmological example with nonconformal matter, two echoes separate at fourth order in distance. An independent curvature mode delays the separation to sixth order for matched initial data. A regular perturbative treatment requires a difference in initial expansion rates. These are theoretical predictions in specified models.

## 1. Why conformal matter can miss a dimension

Use signature $(-,+,+,+)$, $c=\hbar=1$. For $N$ free massless conformally coupled real quantum scalars in four spacetime dimensions in Hadamard states, the trace has the form
$$
 \mathcal A=3A C_{abcd} C^{abcd}-A\mathcal G+ B\Box\mathcal R,\qquad
 A=N/[360(4\pi)^2],\qquad
 \mathcal G=\mathcal K_{abcd}\mathcal K^{abcd}-4R_{ab}R^{ab}+\mathcal R^2 .
$$
Here $\mathcal K,C,\mathcal R$ denote Riemann, Weyl and scalar curvature. See [Koksma and Prokopec, equations (2)–(6)](https://arxiv.org/pdf/0803.4000#page=3). A finite local curvature-squared term changes the assignment of the $\Box\mathcal R$ coefficient, as explained by [Asorey, Gorbar and Shapiro](https://arxiv.org/abs/hep-th/0307187). Use $B$ for the **net** coefficient after moving any such gravitational term to the source side. Changing this net coefficient changes the physical model. Merely redistributing a fixed term between sides cannot affect an observable. Constant and linear renormalizations are included in $\Lambda,\kappa$.

Set $B=0$. Suppose all matter has this state-independent trace. For a point law $T^{ab}=F^{ab}(g,\mathcal K)$, every solution obeys $\chi=g_{ab}F^{ab}-\mathcal A=0$. Compare histories with matching geometry and matching normal rates of spatial and mixed curvature as in [chapter 18](../Initial-Data/Dynamics.md). In parallel frames only electric velocities can differ, with $E_{ij}=\mathcal K_{0i0j}$. Subtracting the differentiated equations gives
$$
                         D_E\chi[\Delta\dot E]=0 .
$$
Where $D_E\chi\ne0$, these differences span at most five dimensions. Their image under $DF$ also has dimension at most five, regardless of the number of conformal states.

For Einstein gravity at a spatially flat isotropic cosmological event of expansion $H$,
$$
 D_E\chi=-(1-4\kappa A H^2)D_E\mathcal R/\kappa .
$$
Indeed $`D_E\mathcal R[D]=-2\mathrm{tr}\,D`$, the Weyl term has zero first derivative, and $D_E\mathcal G=4H^2D_E\mathcal R$. The last identity follows from isotropy and evaluation on isotropic variations using $\mathcal G=24H^2(\dot H+H^2)$ and $\mathcal R=6(\dot H+2H^2)$. At the zero of the prefactor this rank bound is inconclusive.

## 2. A coupled example

Choose noncompact spatially flat FLRW spacetime and the conformal vacuum for those quantum fields. Add six separate, classical, minimally coupled real massless scalar fields to control the matter trace. Use semiclassical Einstein equations with renormalized mean stress, neglect metric fluctuations, and set $\Lambda=0$.

Choose reference expansion $`H_*>0`$ and field derivative $L>0$. Use $`H_*^{-1}`$ for lengths and times and $`L/H_*`$ for classical fields. With dimensionless metric $-dt^2+a^2 d\mathbf x^2$ write

```math
 H=\dot a/a,\quad R=\mathcal R/H_*^2,\quad
 g=\kappa L^2/H_*^2,\quad \alpha=\kappa A H_*^2,\quad \beta=\kappa B H_*^2 .
```

Hereafter $g$ denotes dimensionless coupling. Take a rotating pair on each axis for the two preparations $k=\pm1$,
$$
 \Phi_i=(r(t)\sin(kx_i),1/k-r(t)\cos(kx_i)),\quad
 U=kr/a,\quad V=-\dot r,\qquad a_0=U_0=V_0=1.
$$
The wave equations and density, pressure and trace in units of $L^2$ give
$$
 \dot U=-HU-(k/a)V,\quad\dot V=-3HV+(k/a)U,\quad
 \rho=3(V^2+U^2)/2,\quad p=(3V^2-U^2)/2,\quad \tau=3(V^2-U^2).
$$
Time and spatial derivatives of each pair are orthogonal and all three axes contribute equally. Both signs give the same full initial stress. At the origin field values and first derivatives agree too. Second spatial derivatives differ. Write $\Delta$ for minus preparation less plus preparation. At matched initial expansion $\Delta\dot\tau=-24$.

For effective quantum trace $Q$ and density $D$ in units of $`H_*^2/\kappa`$, including the net local term,

```math
 \begin{aligned}
 R&=6(\dot H+2H^2),\\
 Q&=-24\alpha H^2(R/6-H^2)-\beta(\ddot R+3H\dot R),\\
 D&=6\alpha H^4+\beta(H\dot R+H^2R-R^2/12).
 \end{aligned} \tag{1}
```

Direct differentiation gives $\dot D+4HD=-HQ$. The radiation integration constant multiplying $a^{-4}$ is zero for the conformally mapped Minkowski vacuum with no added radiation. See [Koksma and Prokopec, equations (18)–(21)](https://arxiv.org/pdf/0803.4000#page=5) and [the conformal vacuum transformation](https://arxiv.org/pdf/0907.0823#page=24). The pressure in these units is $(D+Q)/3$. Isotropy and conservation close the equations here.

The energy constraint and trace equations are
$$
                 3H^2=g\rho+D,\qquad -R=g\tau+Q . \tag{2}
$$
Conservation and the trace make the derivative of the constraint residual equal to $-4H$ times that residual. Isotropy gives the remaining Einstein equations.

## 3. Which derivative of gravity moves first?

Choose $H_0=1,\ g=1-2\alpha,\ J=1-4\alpha>0$ and write $s=\int_0^t dt/a$. An ideal light probe to a comoving mirror at distance $d$ returns at $s=2d$, with elapsed time $T'=a$ in this parameter and frequency ratio $f=1/a$.

**Zero net derivative term.** At $\beta=0$, differentiating the constraint gives
$$
 \dot H=-\frac{g(U^2+3V^2)}{2(1-4\alpha H^2)} .
$$
This is a regular local system near the data. The two signs have identical $H,\dot H$ initially, yet $\Delta\ddot H=4g/J$. Hence
$$
 \Delta T=\frac{g}{6J}s^4+O(s^5),\qquad
 -\Delta f=\frac{2g}{3J}s^3+O(s^4). \tag{3}
$$
At fixed source calibration the initial response per unit $g$ differs from the Einstein value by a fraction $4\alpha/(1-4\alpha)$. A fractional tolerance $\epsilon$ therefore suffices exactly when $4\alpha\le\epsilon/(1+\epsilon)$ for $\alpha\ge0$. The example adjusts $g$ with $\alpha$ to keep the starting expansion fixed. The low-curvature criterion concerns this response per unit $g$.

**Independent extra mode.** For fixed $\beta\ne0$ evolve $R$ using
$$
 \ddot R=(R+g\tau-24\alpha H^2(R/6-H^2))/\beta-3H\dot R,
 \qquad \dot H=R/6-2H^2 .
$$
Set $R_0=6(2-2g/J)$ and $\dot R_0=R_0^2/12-R_0$ for both signs. This matches the initial curvature of the preceding example and makes the extra term in the energy constraint vanish. The initial quantum trace also agrees by (2). These regular ordinary equations admit local solutions. The preparations agree through $\ddot R$. Differentiation gives $\Delta R^{(3)}=-24g/\beta$, so $\Delta H^{(4)}=-4g/\beta$. Thus
$$
 \Delta T=-\frac{g}{180\beta}s^6+O(s^7),\qquad
 -\Delta f=-\frac{g}{30\beta}s^5+O(s^6). \tag{4}
$$
In both derivations the leading derivative difference of $a$ survives the change of variable $`d/ds=a\,d/dt`$ because $a_0=1$ and all lower derivatives agree. Integration and reciprocation give the two observables. For the second system the *total effective stress rate* initially agrees across preparations despite the classical matter difference. The derivative term compensates it.

## 4. Why the two small limits cannot be exchanged

If the higher derivative arises only in a perturbative expansion, retaining arbitrary extra initial data can give spurious solutions. See [Parker and Simon, §§1–2](https://arxiv.org/pdf/gr-qc/9211002#page=3). Suppose instead there is a family tending to the $\beta=0$ solution in $H,\dot H,\ddot H$ at the initial event. Keep $g,\alpha$ and the initial classical fields fixed. Allow the initial expansion to adjust. The constraint is
$$
 3H_0^2-6\alpha H_0^4-3g
 =\beta(H_0\dot R_0+H_0^2 R_0-R_0^2/12).
$$
The left derivative in $H_0$ at one is $6J$. On the right the limiting difference of the parentheses is $\Delta\dot R_0=24g/J$ by (3). Subtracting the two constraints and using the mean value theorem forces
$$
                   \boxed{\Delta H_0=4\beta g/J^2+o(\beta).}
$$
Thus exact initial matching cannot persist on such a regular family without retuning another input. This is a necessary condition, with no existence claim for a regular one-parameter family. The matched solutions of (4) instead explore a separate dynamical mode. Their short-distance expansion is for fixed nonzero $\beta$ and is nonuniform at zero. The sixth-power signal is a conditional test of an independent mode, never a universal prediction of quantum vacuum stress.

## 5. Finite intervals

[The calculation](../../collection/Quantum-Initial/vacuum.py) integrates by exact Taylor convolution to degree 52. At $s=1/200$ and $\alpha=1/32$ it encloses $\Delta T$ in the following integer multiples of $10^{-22}$.

| Net coefficient | Lower | Upper |
|---|---:|---:|
| $\beta=0$ | 1111829361562 | 1111829361563 |
| $\beta=-1$ | 817290 | 817291 |

Multiply the time equations by $a$ for the $s$ equations. For $\beta=0$ append $w=J/(1-4\alpha H^2)$ with $w'=(8\alpha/J)HH'w^2$. For $\beta=-1$ append $R,\dot R$. Over the tested inputs each initial magnitude is at most one and each polynomial derivative has degree at most seven and absolute coefficient sum at most eleven. Hence $Y'=11Y^7$, $Y(0)=1$ majorizes every Taylor coefficient by induction. The solution $(1-66s)^{-1/6}$ bounds coefficients by $66^j$ in degree $j$. The omitted tail is at most $(66s)^{53}/(1-66s)$. Absolute convergence validates the series, and $Y-1<1$ ensures positive scale factor on the path. The script also checks the Friedmann constraint coefficient by coefficient, the frequency bounds and the expansion split coefficient.

These are normalized mathematical stress tests. No observational accuracy or validity at large curvature is inferred. Both examples use classical matter controls, quantum spectator expectations and ideal test signals. They leave quantum stress fluctuations and a finite quantum detector open.
