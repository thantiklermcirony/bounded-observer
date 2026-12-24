# Can ordinary spin preparations test the writer?

[Overview](../README.md) · [Exchange circuit](../Copy/README.md) · [Exact matrix checks](check.py) · [Results](results.txt) · [Lean](Calibration.lean) · [Proof log](Lean-log.txt) · [Recover the interaction](Recovery.md)

**Yes, with trusted single-spin operations and a symmetry assumption.** An observer can test a machine intended to copy the singlet or triplet label without preparing any entangled reference pair and without a joint quantum measurement. Three rates suffice to put an upper bound on the sum of its two error probabilities. There is also a [more expensive check](Recovery.md) without the symmetry assumption.

## What to count

Call the four slots 1 to 4. Keep their labels fixed. Prepare independent spins along z, choosing the down positions uniformly in each row. Use the same machine every time. Read each spin separately along the indicated common axis. Score one yes if spins 1 and 2 match **and** spins 3 and 4 match. The two pairs can differ. Estimate three yes rates over separate trials.

| Rate | Positions prepared down | Read along | 16 coherent pulses | Independent swaps | Sign trap |
|---|---|---|---:|---:|---:|
| $L$ | One in 12 | x | 1/8 | 1/4 | 1/8 |
| $R$ | One in 34 | x | 3/8 | 1/4 | 3/8 |
| $H$ | One in each pair | z | 1/4 | 735/2048 | 1/2 |

The schedule uses the same positive argument $1+\sqrt 2$ for each pulse, on 14 six times, 23 twice, 13 once and 24 seven times. Independent swaps use the same isolated exchange probability $(2-\sqrt2)/4$ on each pulse. The sign trap conjugates the pulse on 13 and five of the seven on 24. Its isolated exchange probabilities remain unchanged. No rows are experimental data.

Define $C=R-L$ and $D=1+6H-10C$. For a hypothetical singlet blank on 34, let $K$ be the chance of two singlets given a singlet signal on 12. Let $F$ be the chance of two triplets given a triplet signal. In the class below,

$$
\boxed{(1-F)+(1-K)\ \leq\ D.}
$$

The ideal machine gives zero. Every stochastic permutation of the four product spins gives $L=R=1/4$, hence $D\ge1$, even for correlated permutations. In particular the x tests alone separate the two specified models. Yet the sign trap passes both x tests **exactly** with $F=1$ and $K=1/4$. The third test is what protects the claim about singlets. A high value of $D$ alone cannot prove that copying failed.

## Physical assumptions

Assume a fixed linear quantum channel on four distinguishable spin halves with an isometry that commutes with all simultaneous spin rotations, acting trivially on the environment. In spin-adapted coordinates the isometry acts on multiplicity and environment, identically on each magnetic component of a given total spin. This holds for any sequence or mixture of exchanges on the four spins, including correlated sign histories within a run. Mere covariance with an environment that can carry angular momentum is weaker. The proof does not assume independent pulses, a unitary spin map, or that the channel sends the maximally mixed state to itself.

Randomization must be independent of the device and hidden except for the physical inputs. Preparation along z, a calibrated perpendicular x axis and single-spin readout are supplied. The rates must describe one channel. Without those conditions, a device which reads the setting label can counterfeit the table. This is a conditional test of a specific physical operation.

## Derivation

Use the total-spin decomposition of four spins. The multiplicities of $J=0,1,2$ are $2,3,1$. Write $S,T$ for the singlet and triplet. For $J=1$, use the multiplicities $ST,TS,Z$, where $Z$ denotes two triplets coupled to one. Let $a,F,g$ be the probabilities for these inputs respectively to exit in $Z$. The probabilities are the squared norms of the corresponding environmental matrix entries. In $J=0$ use $SS,R_0$ where $R_0$ is the two-triplet state coupled to zero. Denote the vector for $R_0$ returning to itself by $v$ and that for the spin-two sector by $e$, with $`\|e\|=1`$. Set $`w=\|e-v\|^2`$. In particular $0\le w\le4$.

**One down.** In the one-down basis of [Copy](../Copy/README.md) let $u=(1,1,1,1)/2$ denote the symmetric state and $Z=(1,1,-1,-1)/2$. The local x equality effect restricted to this subspace is $(|u\rangle\langle u|+|Z\rangle\langle Z|)/2$, by projecting the four accepted x strings. The left input mixture assigns weight $1/2$ to $ST$ and $1/2$ to $(u+Z)/\sqrt2$. The right mixture substitutes $TS$ and $(u-Z)/\sqrt2$. Possible phases on isolated basis vectors are immaterial. This gives

$$
L=1/8+a/4+g/8,\qquad R=1/8+F/4+g/8.
$$

**Two down.** Denote a triplet of magnetic number zero by $T_0$. The third input mixture is the uniform mixture of $SS,ST_0,T_0S,T_0T_0$. In the magnetic-zero subspace, z agreement on both pairs projects onto $Z$ and $(u_0+\sqrt2R_0)/\sqrt3$, where $u_0$ is the spin-two state there. The first input reaches the accepted space with probability $2(1-K)/3$. The next two contribute $a$ and $F$. Since $T_0T_0=(\sqrt2 u_0-R_0)/\sqrt3$, the fourth contributes $2w/9$. Thus

$$
4H=a+F+\tfrac23(1-K)+\tfrac29w,\qquad
D=(1-F)+(1-K)+4a+w/3.
$$

This identity is the reason the three simple preparations work. The unknown probability $g$ cancels, and both nuisance terms left over are nonnegative. The one-down and magnetic-zero matrices, their matching under spin lowering, and both pulse sequences are verified by [exact arithmetic](check.py). Lean verifies the scalar identity, error bound and equality conditions starting at these probability formulas.

**Sharpness near the target.** If $0\le C\le1/4$ and $0\le6(H-C)\le1$, the two summaries $C,H$ permit $a=w=0$, $F=4C$, $K=1-6(H-C)$. These saturate the bound. To realize the required isometry, choose the spin-one columns with the specified output probabilities in $Z$ and put the remaining probability in an orthogonal multiplicity. Give different input columns mutually orthogonal environment labels. In spin zero return $R_0$ with the spin-two label $e$ and send $SS$ to $SS$ and $R_0$ with probabilities $K,1-K$ and another label. This proves sharpness in the stated isometry class for these two summaries. Requiring a particular physical pulse sequence can tighten it. The absolute rate $L$ also constrains $a$ via $0\le8L-1-2a\le1$.

A perfect label writer may change the phase of $R_0$ and score a nonzero $D$. Conversely even a zero score allows an environment to retain the label and destroy coherence between label branches. These distinctions matter for reversing a measurement.

## How much precision is needed?

If all three rates are estimated to within $\epsilon$ then the true error sum is at most $\widehat D+26\epsilon$. The per-rate terms are $10,10,6$. Use a simultaneous uncertainty bound and include systematic drift. A negative upper endpoint signals incompatibility with the assumptions or the coverage event.

For the much easier task of discriminating the two ideal x contrasts 0 and 1/4, use a threshold of 1/8. With $n$ independent shots per x group the one-sided error is at most $\exp(-n/64)$ by the bounded-sum inequality applied to the difference. **295 shots per group** suffice for a 1% bound in this ideal two-model comparison. These 590 shots do not certify high fidelity. For example, a simultaneous radius 0.005 in all three groups contributes 0.13 to the error sum. Numerical precision, model discrimination and copy fidelity are separate questions.

## What if every pulse has the same independent noise?

For [the R82 channel family](../../R82/Null/README.md) with a freshly drawn sign of mean $h$ at each of the sixteen pulses, put $v=h^2$. The exact four-dimensional pullback gives

$$
256C=9v^6-51v^5+46v^4+86v^3-23v^2-3v.
$$

Then $256(1/4-C)=(1-v)(64+67v+48v^2+4v^3+42v^2(1-v^2)+9v^5)$. Hence $1-h^2\le4(1/4-C)$ and $C=1/4$ precisely when $|h|=1$. A common random sign for the entire run passes the ideal table with zero average sign per isolated pulse. The conclusion about individual pulses needs independence, while the copy-error bound only needs the stated isometry and controls.
