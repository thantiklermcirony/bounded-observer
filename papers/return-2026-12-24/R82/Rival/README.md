# Four scattering rules agree on every isolated fixed-charge pair

[Back to R82](../README.md) · [Exact checks](check.py) · [Results](results.txt) · [Lean](Rival.lean) · [Axiom audit](Lean-log.txt)

**One shared spin is enough to break the tie.** With the same pair exchange curve and the same Yang–Baxter consistency, the probability that a singlet survives three crossings can be **85%, 65% or 45%**. A second test uses four ordinary bit labels and predicts a return probability of **256/1377 or exactly zero**. These are held-out model predictions. No experiment is reported.

## What the pair observer knows

Keep equal masses, two internal labels, sharp signed rapidity differences, elastic factorization, unitarity and ordinary tensor products. Replace joint SU(2) invariance by conservation of the number of ones. At each fixed $t=u/\pi$ grant the observer the full isolated pair channel within each charge sector, including interference between 01 and 10. There is no coherence reference linking different pair charges or rapidities. This grants more than the exchange probability $1/(1+t^2)$ alone.

Use straight rapidity labels and $X=it$. In order 00, 01, 10, 11, the complete list under these assumptions, up to a common phase, is

```math
R_{ab}(t)=\frac{1}{1+X}
\begin{pmatrix}
1+aX&0&0&0\\
0&X&1&0\\
0&1&X&0\\
0&0&0&1+bX
\end{pmatrix},\qquad a,b\in\{+1,-1\}.
```

The ++ choice is R82's SU(2) matrix. The others break collective rotation symmetry and lose the scalar large-rapidity limit. All are unitary with $R(-t)=R(t)^\dagger$ and $R(0)=P$ for swap $P$. A change of signs affects relative phases across charge sectors. A common scalar dressing cannot remove it. The matrices have six-vertex precedents, including the ++ and +- forms in [Vieira, Appendix A.2, Eq. 143](https://arxiv.org/pdf/1712.02341#page=29). The question here is which measurements select a branch. Local relativistic field theory and crossing symmetry are additional requirements outside this comparison.

**Why exactly four?** Equality of unitary channels on 01, 10 fixes that block up to phase, since the relative unitary commutes with all matrix units. Remove that phase. Let $f(t)$ be either unknown equal-bit numerator. In the three-line sector with one exceptional bit, write $X=ix$, $Y=iy$. Two entries of the Yang–Baxter equation give

$$
X(f(x+y)-1)=(X+Y)(f(x)-1),\qquad f(x)f(y)=f(x+y)+XY.
$$

Set $x=1$ and vary $y$ in the first equation. Then $f(t)=1+t(f(1)-1)$. The second at $x=y=1$ gives $(f(1)-1)^2=-1$. Both signs solve every entry. One exceptional 1 probes the 00 numerator, one exceptional 0 probes 11, and the remaining sectors are scalar. Hence the signs are independent. This argument assumes the equation for all real differences. It uses no smoothness assumption.

## Two ways to test it

**Three lines, one shared pair.** Prepare line 1 maximally mixed, lines 2 and 3 in the singlet $(|01\rangle-|10\rangle)/\sqrt2$. Scatter all three with successive rapidity gaps $\pi x,\pi y$, using $R_{12}(x)R_{13}(x+y)R_{23}(y)$ with the rightmost factor first. Test the singlet on outgoing rapidity labels 2 and 3. Preparation and readout are invariant under a common spin rotation. They require a calibrated relative phase between lines.

Conditioned on the incoming bit on line 1, use $s=a$ for 0 or $s=b$ for 1. The return is

$$
p_s=\frac{(2x(x+y)+s)^2+(2x+y)^2}{4(1+x^2)(1+(x+y)^2)}.
$$

Average the two probabilities. At $x=y=1$, ++ gives $17/20$, either mixed sign gives $13/20$, and -- gives $9/20$. Preparing line 1 in each bit separately also distinguishes the two mixed choices. The extra line lets a fixed total charge carry a superposition of different pair charges.

**What the [fair-order test](../Null/README.md) misses.** Prepare the singlet on 12, with 3 maximally mixed and equal gaps $x=y$. Projecting on 13 gives **exactly 1/4 for every branch**, for either order at every spacing. In each sector, with $X=ix$, the amplitude is

$$
\frac{(X^2-1)(1+2sX)}{2(1+X)^2(1+2X)}.
$$

The modulus is always $1/2$. On fresh runs keep that preparation and project on 12 instead. At equal gaps this gives exactly the 23 return above. Thus a second readout at $x=1$ separates ++ from all three rivals without changing the input. Both results require an agreed phase convention for the singlet and independent preparation and readout calibration.

**Four lines, basis states only.** Track spatial slots, so each adjacent gate is $G=PR$. Start with 0101 and descending equally spaced rapidities with gap $\pi x$. Apply adjacent crossings at left slots 1, 2, 3, 1, 2, 1 with arguments $x,2x,3x,x,2x,x$. The order reverses. Read 0101 in outgoing spatial order, equivalent to 1010 on the original line labels. Put $z=x^2$.

$$
p_{\rm mixed}=\frac{(8z-1)^2}{(z+1)(4z+1)^2(9z+1)},\qquad
p_{\rm same}-p_{\rm mixed}=\frac{48z^2}{(z+1)^2(4z+1)(9z+1)}.
$$

Tune the adjacent pair exchange probability to $8/9$, so $z=1/8$. Mixed signs cancel the return amplitude exactly. Equal signs give $256/1377$. Even if every gate argument misses by at most 0.01, the mixed probability is at most 0.0144 and the equal probability exceeds 0.0961. This bound covers argument errors alone.

To see the bound, $G=\exp[-2i\arctan(t)H]$ with projector $H=(I-P)/2+(1-a)|00\rangle\langle00|/2+(1-b)|11\rangle\langle11|/2$. The +- rival is an XX interaction with local fields, $4H=2I-X_1X_2-Y_1Y_2-Z_1-Z_2$ in Pauli notation. The derivative norm is at most 2. Telescoping six unitaries bounds amplitude error by $0.12$, while the equal-sign ideal amplitude has magnitude above $0.43$. These gates can be programmed on spins. Programming the rule tests its implementation. Identifying a natural scattering law requires independent data.

**Limit of basis records.** On any chain let $D$ apply Pauli Z on alternating slots. For the unnormalized adjacent gate $C=(1+it)G$, $C_{-a,-b}=D\overline{C_{ab}}D$. The interior factors of $D$ cancel in every fixed sequence, so simultaneous sign reversal preserves every computational-basis transition probability. With at most three lines, each charge sector encounters at most one kind of equal pair, making all four choices indistinguishable by such records. Four is minimal for a basis-only separation in this setting. Coherent controls or an independent SU(2) test change the question.

## Reproduce

Run `python check.py` with SymPy 1.14.0 and `lean -j3 -DwarningAsError=true Rival.lean` with Lean 4.37.0-rc2 and matching Mathlib available. The script checks full two- and three-line matrices and evolves the four-line input symbolically. Lean proves the sector classification, singlet amplitude and gap, the four-line amplitude in the weight-two sector, its mixed-sign zero, the equal-sign product and the probability identities. The operational interpretation and error estimate are arguments above.
