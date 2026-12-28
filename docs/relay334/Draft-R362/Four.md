[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Four.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Four flips give an exact picture of the difference

**R362 · A second experiment · Sharp regions with a protected question interface**

[Try the switch](../../../papers/relay-2026-12-29/Draft-R362/index.html) · [Single-program ceiling](Ceiling.md) · [Test calculation](../../../papers/relay-2026-12-29/Draft-R362/four.py) · [Results](../../../papers/relay-2026-12-29/Draft-R362/four.txt) · [Lean inequalities](../../../papers/relay-2026-12-29/Draft-R362/Four.lean) · [Log](../../../papers/relay-2026-12-29/Draft-R362/Four-log.txt)

What matters more, how often the readers win or how much their success depends on a small change in the questions? Keep both numbers. In this model their possible pairs fill a rectangle for ordinary shared preparation. For joint quantum preparation they fill a disk cut by two parallel lines.

## 1. Operations

Take the two raw question registers and the remaining answer systems as in [the coherent path representation](Ceiling.md). Write $X_i,Z_i$ for the two complementary Pauli signs on raw question $i$. Let $D=1-\langle X_L+X_R\rangle/2$ be the combined path defect, with $0\le D\le2$. The same two alternative audit modes as before measure this quantity. They use the same input and the protected mode conditions.

In play, choose independent private flip bits $u,v$ after preparation. If the raw questions are $i,j$ in the $Z$ basis, supply $x=i\oplus u,y=j\oplus v$ to the respective answer operators $A_x,B_y$. The answer systems may be correlated arbitrarily with the raw questions. The effective bit must be their only new input. In particular no separate copy of the flip flag or raw record may be sent to the answer operators. The flags are kept outside the response circuit until the records are compared. The [swap and Hadamard apparatus](Trial.md) obeys this rule when both labs have the same optional intervention. The theorem requires this interface even for candidate explanations.

Write $q_{uv}=2\Pr(\text{win}\mid u,v,\text{both play})-1$. Define
$$
L=(q_{00}+q_{01}+q_{10}+q_{11})/4,\qquad
R=(q_{00}-q_{01}-q_{10}+q_{11})/4.
$$
Here $L$ is an average sign, not the loss variable of the earlier study. The mean win chance is $(1+L)/2$. **The difference between the even-flip and odd-flip win rates is exactly $R$.** This second experiment is separate from the unflipped 9,600-launch decision rule. The previous risk numbers do not apply here.

## 2. Exact answer at each measured defect

Allow hidden classical mixtures independent of the mode and flip choices. Only the displayed three numbers are specified.

| Allowed preparation | Entire feasible region at fixed $D$ |
|---|---|
| Separable between laboratories | $\lvert L\rvert\le 1/2,\quad \lvert R\rvert\le D(2-D)/2$ |
| General quantum | $L^2+R^2\le 1/2,\quad 2R^2+(1-D)^2\le1$ |

For an upper budget $D\le d$ with $d\le1$, replace $D$ by $d$ in the table. For a larger upper budget use $D=1$. At small defect the largest classical contrast grows linearly in the defect, while the quantum contrast grows as its square root. At zero defect both contrasts vanish.

## 3. Proof of the quantum inequalities

Extend binary answers to reflections using local dilations. Opposite sides commute. For the ordered cells $00,01,10,11$ form
$$
M_+=(A_0B_0+A_0B_1+A_1B_0-A_1B_1)/4,\qquad
M_-=(A_0B_0-A_0B_1-A_1B_0-A_1B_1)/4 .
$$

Summing over the two flip bits at fixed raw question gives $L=\langle M_+\rangle$ and $R=\langle Z_L Z_R M_-\rangle$. The two operators $M_\pm$ act only on the response systems. This is where protection of the interface is used.

For any normalized response state let $x=A_0\psi,y=A_1\psi,u=B_0\psi,v=B_1\psi$ in the real inner product. Set $c=\langle x,u\rangle-\langle y,v\rangle$ and $d=\langle x,v\rangle+\langle y,u\rangle$. Then $\langle M_\pm\rangle=(c\pm d)/4$. Adding the nonnegative squared lengths of $2x-cu-dv$ and $2y-du+cv$ gives $8-2(c^2+d^2)\ge0$. This is the disk inequality. Conditional on the raw question pair the same argument holds, with $R$ possibly negated. Average over those pairs using convexity of the disk. In particular $`\|M_-\|\le1/\sqrt2`$.

Put $T=(X_L+X_R)/2$ and $B=Z_L Z_R M_-$. They anticommute. On a normalized vector the real inner product of $T\psi$ and $B\psi$ vanishes and their squared norms are at most one and one half respectively. Projecting $\psi$ onto these perpendicular directions proves $(1-D)^2+2R^2\le1$, including by continuity when one vector vanishes. [Four362.circle and Four362.strip](../../../papers/relay-2026-12-29/Draft-R362/Four.lean) verify the two vector inequalities.

## 4. Proof for shared preparation

Condition on one product component and put $s_i=\langle X_i\rangle$, $h_i=\sqrt{1-s_i^2}$. Each local response expectation has absolute value at most one. The expectation of $Z_L A_x$ has absolute value at most $h_L$ because it anticommutes with $X_L$ and squares to identity. The same argument applies on the right. For real numbers bounded in magnitude by $a,a,b,b$, the signed sum of four products with one or three minus signs is bounded by $2ab$. Indeed $|c-d|+|c+d|=2\max(|c|,|d|)$.

Thus $\lvert L\rvert\le1/2$ and $\lvert R\rvert\le h_L h_R/2$. Also
$$2\lvert R\rvert+[(s_L+s_R)/2]^2\le1$$
by the arithmetic mean inequality for $h_L h_R$ and convexity of the square. This inequality is preserved by mixing across product components. [Four362.local_box and Four362.local_shape](../../../papers/relay-2026-12-29/Draft-R362/Four.lean) check the scalar steps.

## 5. Every point can be made

For the classical rectangle choose both raw qubits pure with $X$ mean $1-D$ and $Z$ means independently chosen as $\pm\sqrt{D(2-D)}$. Use constant answers. This gives $L=1/2$ and $R$ either endpoint of its interval. Reversing all answers on one side reverses both coordinates. Mixing the four corners fills the rectangle. No additional requirement on the polled question table is used.

For the quantum region take the axes of [Ceiling, section 4](Ceiling.md) and

```math
\psi_\alpha=\cos\alpha\,|++\rangle\Phi_+ -i\sin\alpha\,|--\rangle\Phi_- .
```

Direct substitution gives $L=\cos(2\alpha)/\sqrt2,\ R=\sin(2\alpha)/\sqrt2,\ 1-D=\cos(2\alpha)$. Negating the angle and reversing the reported answer on one side permit independent signs of the circle coordinates. Conjugating both questions by $Z$ negates their $X$ means while leaving their recorded $Z$ values unchanged.

For a specified allowed $R$, set $v=\sqrt{1-2R^2}$. The circle endpoints have $L=\pm v/\sqrt2$. For each endpoint independently one can choose $1-D=\pm v$. The strip condition is exactly $|1-D|\le v$. Mix the two signs of the visibility and then the two endpoints to obtain any desired allowed $D,L$. If $v=0$ the only possibility is $L=0,D=1$, already attained. This proves sharpness. [Direct reconstruction](../../../papers/relay-2026-12-29/Draft-R362/four.py) includes random interior points.

## 6. A concrete prediction

At the 5-to-1 preparation, $D=1/13$, the two coordinates are
$$L=12/(13\sqrt2),\qquad R=5/(13\sqrt2).$$
Both quantum inequalities are equalities. The best classical contrast at this same defect is $25/338$. This is a **27.20 percentage point** predicted change between even and odd settings, against a classical cap of **7.40 points**. The four win rates in order are 96.23%, 69.04%, 69.04%, 96.23%. They are ensemble predictions. The local notebooks excluding the intervention flags have identical distributions in this construction.

The square-root effect comes from coherent amplitudes in a specified preparation. It does not determine the underlying physical cause from the notebooks alone. A response circuit that can read the flip choice separately invalidates the operator reduction. An audit schedule known in advance can break the use of one common input. Those are experimental requirements to challenge first.

## 7. Count contrast and error in a single run

Here is a **separate** prospective experiment that does not require knowing the true defect or dividing by rare frequencies. Use independent mode probabilities $1/2,1/4,1/4$ in both labs for play, unread and signed. Draw private independent fair flip bits every launch. Store them separately, apply them only in play and do not let the response circuit see them. Record the **effective** play questions $x,y$. Use a fresh precommitted bank of 9,600 launches with the same guard and completeness rules as [Trial](Trial.md). Do not reuse its data or select the better of two designs after inspecting results.

On double play set
$$Y=(-1)^{u+v+xy+a+b}.$$
Otherwise set $Y$ to minus one half per audit error. Thus $Y\in[-1,1]$, and conditional on the past $\mathbb E Y=(R-D)/4$. A separable input has nonpositive mean. The 5-to-1 preparation has mean approximately $0.04876$. Reject the stipulated separable model if the total is **at least 232**.

For $z>0$ set $c=(z+1/z)/2-1$, $s=(z-1/z)/2$. On double play the conditional exponential moment is $1+c+sR$. On other launches use the chord from $-1$ to zero. The unconditional mean number of audit errors is $D/2$. Consequently
$$
\mathbb E[z^Y\mid\text{past}]\le 1+[c+sR+(1/z-1)D]/4 .
$$
For the separable null take $z=11/10$. Then $sR+(1/z-1)D\le cD-sD^2/2\le c^2/(2s)$. For the target take $z=91/100$ and insert the fixed $R,D$ above. With either resulting upper bound $M$ apply conditional expectation successively. The appropriate tail probability is at most $M^{9600}/z^{232}$. The bounds are below **18 per million** for false rejection and **19 per million** for a miss of the specified alternative, on their respective hypotheses.

If the conditional experiment at every history instead has at most one part in a thousand arbitrary contamination as a mixture, use $0.999M+0.001\max(z,1/z)$. The bounds become below 46 and 51 per million respectively. This allowance is specific to this design. It is much smaller than the five percent null allowance in the unflipped test. It must be justified independently. A failed or incomplete guard makes the run inconclusive, and the target miss bound assumes valid launches, with any additional guard failure risk accounted separately.

[The scorer and rational inequalities](../../../papers/relay-2026-12-29/Draft-R362/contrast.py) use [the original row checks](../../../papers/relay-2026-12-29/Draft-R362/score362.py). [Results](../../../papers/relay-2026-12-29/Draft-R362/contrast.txt). The four-pattern CSV header is

~~~csv
trial,left,right,x,y,a,b,initial_L,end_L,initial_R,end_R,handoff_L,handoff_R,complete_L,complete_R,u,v
~~~

The conditional-moment argument is on paper with exact rational arithmetic checks. It is not among the Lean theorems. No physical trials have been run.
