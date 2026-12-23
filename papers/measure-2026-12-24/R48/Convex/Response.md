# From two records to a third

**R48 · A general bound from convexity, an extremal construction and a formal integral**  
[Special case and assumptions](README.md) · [Formal statements](Balance.lean) · [Axiom audit](Lean-log.txt) · [Examples](check.py) · [Transcript](results.txt)

How much of the correlation calculation belongs to the chosen formula for matter? The following argument works for other smooth curves. It treats the measured expansion and the signed internal frequency as inputs. The missing quantity is how the energy curves when the material composition changes at fixed density.

## The two inputs

Use the positive flat homogeneous root $h^2=A+f(z,q)$ with a constant vacuum term $A$, normalized density $z$, and $q=z(x-x_0)$ measured relative to a fixed interior composition $`0<x_0<1`$. The earlier example takes $A=1$, $x_0=1/2$. This linear change of the conserved density coordinates preserves convexity. On the line $q=0$ define
$$
 F(z)=f(z,0)=h(z)^2-A,\qquad w(z)=f_q(z,0).
$$
Here $h(z)$ denotes the rate on that line. The signed internal frequency in the units of [the action](../Current.md) is $6H_0 w(z)$. Put $p=F'$, $c=F''$, $b=w'$, $m=f_{qq}(z,0)$. On a compact density interval $[l,u]$ suppose $p,h>0$ with smooth data and twice differentiable energy. For the integral and limiting statements assume the indicated derivatives are continuous or use the integrability conditions of [the limit proof](README.md). We require local stability against infinitesimal redistributions of both conserved amounts. Equivalently for this second-variation check,
$$
 m-2r b+r^2 c\ge0\qquad\text{for every real }r .
$$
This is stronger than advection of a fixed composition. Additional time-dependent sources or gradients can change what can be inferred from the two inputs.

## A sign theorem without a choice of equation of state

At fixed $z$, $\partial_x=z\partial_q$. The half derivative of the integrated phase is

```math
 s=\frac{\Phi'(x_0)}2
   =2\int_l^u\frac{h_{xx}}{z^2}\,dz
   =\int_l^u\left(\frac m h-\frac{w^2}{2h^3}\right)\,dz.
```

For $x_0=1/2$ this is also the large-ensemble limit of $N T_{yz}$ under [the specified spin quantization and axes](../Pairs.md). At other compositions the formula defines a phase response. Identifying that response with a specific readout requires its own input-state and noise calculation.

The sign of the local integrand need not be positive. Use $h'=p/(2h)$ and differentiate a quantity that can already be computed from the two records,
$$
 B(z)=\frac{w(z)^2}{h(z)p(z)}.
$$
Then the term from differentiating $1/h$ cancels the negative term exactly. The result is

```math
 \boxed{\displaystyle s=B(u)-B(l)
 +\int_l^u\frac{m-2(w/p)b+(w/p)^2c}{h}\,dz\ \ge\ B(u)-B(l).}
```

The remainder evaluates the Hessian of the energy along a perturbation that leaves energy unchanged to first order. Its radial and composition components are $-w/p$ and $1$. This is the only direction needed for this lower bound. The proof also works when $c=0$.

Suppose the clock stops on dilution, $w(z)\to0$, $h$ and $p$ are bounded below by positive constants at low density, the limiting integral exists, and $w(u)\ne0$. Then $s\ge B(u)>0$ for the full dilution history. More generally it suffices that $B(l)\to0$. A factorizing spectrum throughout that history would give $s=0$, contradicting the bound. A strictly positive integral need not imply growth at every instant. At an arbitrary positive endpoint one must keep both boundary terms. If this holds along every composition ray, the integrated phase is increasing wherever the resulting derivative is positive.

**A stopping rate need not give a stopped phase.** Here the integral for $s$ can be read as a limit of finite-endpoint derivatives. To assert convergence of the phase itself at the lower endpoint require $w/(zh)$ integrable there and an integrable envelope for $h_{xx}/z^2$ near the ray. For a counterexample on $`0<z\le1/16`$ take $A=1$, $x_0=1/2$, $f(z,q)=z+G(z+q)$ with $G(0)=0$ and $G'(t)=1/\log(1/t)$. This is convex on the physical cone over that interval. We have $p=1+w$, $w\to0$ and $m=1/[z\log^2(1/z)]$ integrable. The limiting response is finite but $`2\int w/(zh)\,dz`$ diverges at zero. The polynomial example below has convergent relative phases.

## A sharp bound from the same two curves

When $c>0$ throughout the interval, choosing $r=b/c$ gives $m\ge b^2/c$. Substitution yields the stronger estimate

```math
 \boxed{\displaystyle
 s\ge B(u)-B(l)+
 \int_l^u\frac{(p b-w c)^2}{h p^2 c}\,dz.}
```

The correction measures changes in $w/p$. If $c=0$ at a point, the convexity inequality forces $b=0$ there. The first formula is safer without a strictly positive curvature bound.

**Attainability near the measured line.** Suppose $F,w$ extend smoothly to an open interval containing $[l,u]$, with $F''$ uniformly positive on a slightly larger compact interval $I$. Form the supremum of the tangent planes carrying both records,

```math
 f_{\min}(z,q)=\max_{y\in I}\{F(y)+F'(y)(z-y)+w(y)q\}.
```

It is convex in $(z,q)$ as a supremum of affine functions. Every differentiable convex completion of those data on $I$ lies above it on the common domain. At $q=0$, strict convexity gives the unique maximizer $y=z$ for $z\in[l,u]$. For uniformly small $|q|$, maxima stay near $z$ by compactness and the uniform tangent gap away from $z$. There the second derivative in $y$ stays negative. The implicit function theorem applied to
$$
 F''(y)(z-y)+w'(y)q=0
$$
gives a unique smooth maximizer with $y_q(z,0)=b/c$. Differentiating the value at the optimum gives $`(f_{\min})_q=w(y)`$ and $`(f_{\min})_{qq}(z,0)=b^2/c`$. Thus the stronger bound is **sharp among smooth local convex extensions**. This is a local result for the energy. Global regularity away from the measured line, other stability conditions and a microscopic theory are separate requirements.

## What is forced for the example

For $A=1$, $F=2z+z^2$, $w=2z$, the maximizer is $y=z+q$ wherever this lies inside $I$. The minimizing law there is $2z+(z+q)^2$. This polynomial also extends smoothly and convexly to the entire physical cone. With $l=0$, $u=1$, the lower bound from the endpoints is $1/2$. The correction is $`\int_0^1 2/(1+z)^3\,dz=3/4`$, giving $s\ge5/4$. In this example the endpoint zero is taken by continuous extension. The [finite calculation](Finite.md) addresses readout before an ensemble limit.

A material $f_{\min}+\eta q^2$ for fixed $\eta>0$ has exactly the same two records and increases $s$ by $2\eta\int_l^u dz/h$. Hence the two curves determine an attainable lower bound and allow a range of larger answers. A measured smaller value would reject at least one premise of this construction. A larger value would not determine a unique microscopic law.

The optional [Lean run](Balance.lean) formalizes the scalar derivative identity, the integrated endpoint inequality under its differentiability, positivity, integrability and directional assumptions, the calibrated integral lower bound of $5/4$, and the pointwise algebra for the stronger bound. The supporting-plane construction, the physical interpretation and the reduction to measured spin statistics are written proofs. [Numerical checks](check.py) include 176 comparisons of the boundary formula across distinct composition rays, materials and stopping densities.
