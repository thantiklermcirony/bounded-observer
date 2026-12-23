# Can distant energy change a local clock?

**R53 · A scalar-generator test**  
[Lean proof](Rigidity.lean) · [Compiler and axiom audit](Lean-log.txt)

Suppose two noninteracting systems have additive energies and a common clock generates evolution by a scalar function $F$ of their total energy. A local pair of levels separated by $x$ ticks at frequency
$$
 g(a,x)=F(a+x)-F(a)
$$
when the other energy is $a$. Set $\hbar=1$. If changing the distant load can never change this frequency, a nondecreasing $F$ must be **affine on the tested nonnegative ray**. One nonlinear square root already fails on four joint levels. Turning that difference into a communication experiment requires further physical assumptions.

## 1. Exact result and sharp tolerance

Assume $F$ nondecreasing on $[0,\infty)$. Compare the four joint energies $0,x,a,a+x$ by their rectangle difference
$$
 D(a,x)=g(a,x)-g(0,x)=F(a+x)+F(0)-F(a)-F(x).
$$
If $|D(a,x)|\le\epsilon$ for all $a,x\ge0$, then a **unique** $c\ge0$ satisfies
$$
 \boxed{|F(x)-F(0)-cx|\le\epsilon\qquad(x\ge0).}
$$
If all baselines can be compared directly with $|g(a,x)-g(b,x)|\le\epsilon$ for all $a,b,x\ge0$, the same slope satisfies $|g(a,x)-cx|\le\epsilon$ at every baseline. At zero tolerance the converse is immediate. An affine $F$ adds a common phase and rescales the common time. For a nonzero tolerance a uniform approximation with error $\epsilon$ anchored at $F(0)$ implies $|D|\le3\epsilon$ by expansion.

**Proof.** Call $d$ a reference for spacing $x>0$ when $|g(a,x)-d|\le\epsilon$ at every baseline. Telescoping $n$ successive increments gives
$$
 n(d-\epsilon)\le F(nx)-F(0)\le n(d+\epsilon).
$$
Given another reference $e$ at $y>0$, choose $k=\lceil nx/y\rceil$. Monotonicity gives $e+\epsilon\ge0$ and
$$
 n(d-\epsilon)\le F(nx)-F(0)\le F(ky)-F(0)
 \le k(e+\epsilon)\le(nx/y+1)(e+\epsilon).
$$
Taking arbitrarily large $n$ gives $(d-\epsilon)/x\le(e+\epsilon)/y$. Take the supremum of zero and all lower slopes. Every upper slope bounds this set, and a reference exists at every spacing by hypothesis. The resulting $c$ works for all references. Use $d=g(0,x)$ for the first claim or $d=g(b,x)$ for the second. Two different slopes cannot stay a bounded distance apart on an unbounded ray.

The constant one cannot be reduced even for continuous monotone examples. Take $F(x)=cx+\epsilon\min(x,1)$ for $c\ge0$. The nonlinear increment lies between zero and $\epsilon\min(x,1)$ at every baseline. The uniform error with the forced slope and intercept attains $\epsilon$. This is a stability result for the additive functional equation. For the classical background see [Hyers, 1941](https://pmc.ncbi.nlm.nih.gov/articles/PMC1078310/).

## 2. What a phase experiment would test

Prepare an equal coherent superposition of local energies $0,x$ and independently choose a distant energy eigenstate of energy $0$ or $a$. Assume the same fixed generator $F(H_A\otimes I+I\otimes H_B)$ acts in both preparations over the interrogation. At common elapsed time $t$ the local relative phase is $-t g(a,x)$. Remove the calibrated zero-load phase without learning which load was chosen. The difference of the sine-quadrature expectations has magnitude $|\sin(tD)|$. The trace distance of the two pure local states is $|\sin(tD/2)|$ by their overlap.

For each pair, the condition

```math
 \exists T>0,\quad |\sin(tD)|\le t\epsilon\quad (0<t<T)
```

is equivalent to $|D|\le\epsilon$. Divide by $t$ and take the right derivative at zero. The reverse implication uses $|\sin u|\le |u|$. The window may depend on the pair. Thus even one calibrated quadrature suffices in the ideal short-time limit. A fixed absolute error floor cannot give this inference by shrinking $t$. A single duration $T$ can also alias a nonlinear generator. For example $F(E)=E+(2\pi/T)\lfloor E\rfloor$ agrees with the phase of $E$ at $T$ for every energy.

**Required access.** The ray theorem quantifies over independently selectable energy spacings and baselines of arbitrary size. A fixed unavoidable background $E_0$ shifts the conclusion to $F(E_0+\cdot)$. A finite spectrum constrains only accessible rectangles. Even testing one fixed spacing $x_0$ at every load admits a linear function plus a sufficiently small sinusoid of period $x_0$. The coherence, common elapsed time, load-independent reference and local readout are physical resources. A clock whose own rate changes with the load may cancel the relative phase. Comparing two initially different universes also does not demonstrate a controllable spacelike signal.

## 3. Square roots fail strictly on a single rectangle

Take $F(E)=C\sqrt{q+rE}$, with $C,r>0,\ q\ge0$. For every $a,x>0$, the increment $Crx/(\sqrt{q+r(a+x)}+\sqrt{q+ra})$ decreases strictly as the baseline increases. Thus $D(a,x)<0$. If $q>0$, integration of $-F''$ over the rectangle gives
$$
 \frac{Cr^2 ax}{4(q+r(a+x))^{3/2}}
 \le -D(a,x)\le \frac{Cr^2 ax}{4q^{3/2}} .
$$
In the R52 expanding-branch generator, at one fixed scale $b$ put $C=2\mathcal A b^3$, $q=(1+b^{-3})^2$, $r=b^{-3}/\mathcal A$. The prefactor $Cr^2/4$ becomes $b^{-3}/(2\mathcal A)$. The finite difference can be small while remaining nonzero. For a smooth time-dependent generator the instantaneous rectangle controls the first derivative of the phase probe prepared in its instantaneous product energy basis. A finite-duration evolution can involve noncommuting generators. Whether the remote change and an independent clock are physically available in a constrained gravitational model is a separate question.

## 4. Formal scope

Run **lean -DwarningAsError=true Rigidity.lean** with the matching Mathlib environment. The [13 audited theorems](Lean-log.txt) include the slope comparison, uniform stability and uniqueness, the all-baselines estimate, both directions of the short-time test, and the strict square-root rectangle. The measurement setup, example of sharpness and curvature bounds above are analytic explanations outside the Lean file. The argument imposes no spacetime metric and selects no particular interaction law.
