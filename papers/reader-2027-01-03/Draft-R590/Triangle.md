# One additional free trajectory makes a hidden curvature observable

**R590 · A clock, a crossing and a small triangle**

[Concurrent echoes](Gravity.md) · [Three radar fixes](Radar.md) · [Simulation](triangle.py) · [Transcript](triangle.txt) · [Leading algebra](Angles.lean) · [Gravitational response](Source.md)

Light bounces among freely falling stations launched at one event can look exactly flat in curved space when the central clock has the right drift. The same clock can detect the deception if an extra freely falling probe crosses two stations later. One **family** of such crossings supplies the one missing curvature component. All distances in the argument go to zero at controlled relative rates. A single finite reading cannot determine a limit.

## The observables

Use the smooth metric, signs $(+---)$ and local curvature convention of [the echo calculation](Gravity.md). Let the local time display be any smooth $f(t)$ with $f(0)=0$ and $f'(0)=\lambda>0$. Two unit future launch velocities $p,q$ from $O$ have rapidity $d>0$, $c=\cosh d=p\cdot q$, $s=\sinh d$. Write
$$
 B=\exp_O(ap),\quad C=\exp_O(bq),\quad
 K=\frac{R(p,q,p,q)}{1-c^2}.
$$
Choose $a,b$ small in a convex normal neighborhood, $b/a$ fixed strictly greater than $\exp d$ with positive margin. The timelike geodesic from $B$ to $C$ is the extra path. The tangent at $B$ has relative rapidity $\beta$ with the $p$ station, and at $C$ relative rapidity $\gamma$ with the $q$ station. Continue each trajectory freely through the measurement interval. A rocket turn would change the answer.

At a crossing of two freely moving lines the limiting outward-and-back echo derivative just after intersection is $\exp(2\theta)$ for relative rapidity $\theta$. This follows in the tangent plane from the two null legs. The echo fixes the meeting, so a smooth change of hand cancels from the derivative. Remote measurement is possible if a reference relay follows $G\circ F$ and the test relay $G\circ E\circ F$, with the same smooth transfer functions before and after the inserted local echo $E$. At the crossing $E$ fixes $F(x)$, and the ratio of derivatives is exactly $E'(F(x))$ when the two reference slopes are nonzero. Take a half logarithm. This requires identical transfer paths, access to the same meeting event and no uncorrected insertion delay. Unknown independent slopes cannot be divided out. Determine $d$ at launch by the same procedure.

With instantaneous reflection at $B$, let $x_B^-,x_B^+$ be the central sending and receiving displays. Put $\widehat a=\sqrt{x_B^-x_B^+}$, and similarly $\widehat b$ at $C$. The two leading light factors relative to the central station are reciprocal by tangent kinematics, hence $\widehat a=\lambda a+O(a^2)$ and $\widehat b=\lambda b+O(b^2)$. At a central meeting both readings are the local display.

## Defect and sign

Put $r=\max(a,b)$ and $\ell=(a^2+b^2-2cab)^{1/2}$. The normal-coordinate separation formula for squared geodesic length gives
$$
 L^2=\ell^2-\tfrac13R(p,q,p,q)a^2 b^2+O(r^5),
 \qquad L=\ell+H+O(r^4),\qquad H=\frac{K s^2 a^2b^2}{6\ell}.
$$
The expansion has differentiable remainders on closed angular and timelike margins. Smoothness suffices since $\ell$ stays proportional to $r$. First variation gives $\cosh\beta=-L_a$ and $\cosh\gamma=L_b$. For the flat terms, $\sinh\beta_0=bs/\ell$, $\sinh\gamma_0=as/\ell$ and $\beta_0=d+\gamma_0$. Differentiation then gives

```math
 d+\gamma-\beta
 =\frac{\ell}{a\,b\,s}(a\partial_a+b\partial_b)H+O(r^3)
 =\frac{K a b s}{2}+O(r^3).
```

Here the denominator means the product $`a\,b\,s`$. The last equality uses degree three of $H$. It follows that
$$
 \boxed{\displaystyle \lim_{r\to0}\frac{2(d+\gamma-\beta)}{s\widehat a\widehat b}
       =\frac{K}{\lambda^2}.}
$$
If $p$ is central then an even simpler denominator works. Use $4(d+\gamma-\beta)/[x_B(x_C^+-x_C^-)]$, since $x_C^+-x_C^-=2\lambda bs+O(r^2)$.

The concurrent experiment determines a curvature class modulo a multiple of the constant-curvature tensor $J$. Every nondegenerate section of $J$ has curvature one. Thus any one measured sectional curvature in the same units fixes the missing coefficient. Alternatively repeat on the 21 pairs of seven directions in Gravity. Their sectional matrix has rank 20, so these slopes and radar fixes recover the full curvature tensor directly, up to frame and unit choices.

## Resolution and independent controls

A systematic angular error $\delta$ produces error of order $\delta/r^2$. A time error $\eta$ contributes order $\eta/r$ for a bounded true curvature. For consistency those quantities must vanish along with $r$. This is why simply shrinking a laboratory can make the measurement worse. The alternative [three-fix method](Radar.md) trades tangent measurements for higher timestamp precision.

The first control uses exact constant-curvature trigonometry, including the displays that hide curvature from every concurrent echo. At scale 0.00625 the estimates for $-1,0,+1$ are $-1.0000358,0,0.9999643$. In that control the warped arguments are the central-equivalent radial parameters from concurrent echo conjugacy. The second uses the direct product of a flat Lorentzian plane and a round sphere. It computes angles by differentiating the exact product separation and supplies nonlinear radar readings, multiplied relay slopes and no curvature labels to the estimator. The central ray stays fixed on the sphere, hence the radial timing factors here are exactly reciprocal before hand drift. Worst error among 20 recovered coordinates falls from 0.00697038 to 0.00045584 over four halvings, and to 0.000002766 after two-scale extrapolation. These are exact-model numerical controls, with tangent slopes supplied analytically. There are no telescope or laboratory data.

[Lean](Angles.lean) checks the ratio, flat identities, homogeneous correction and scale algebra. Smooth geometry, realization of the relays, control of the remainders and the rank argument are separate. For related geometric comparison theory see [Hyperbolic angles in Lorentzian length spaces](https://arxiv.org/abs/2204.09491) and [Smooth and synthetic timelike sectional curvature bounds](https://arxiv.org/abs/2403.18077).
