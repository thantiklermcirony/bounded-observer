# What a single unobserved bit can hide

**R357 · Four answers can be copied. Two more ask how.**

[Four-reading obstruction](Four.md) · [Independent clock](Ticks.md) · [Memory with arbitrary access](Cost.md) · [Calculations](bit.py) · [Output](bit.txt)

The four-setting test can exclude a pure launch, a rank-one site detector and reflection, and one fixed unitary, even allowing unlimited dimension. Here is exactly how little one has to change in the detector to make the four answers possible again. Then we ask whether the resulting mechanism can answer follow-up questions.

## 1. Definitions and result

Prepare state zero of a two-state system. A sign reverses the amplitude at zero. Put $p,q,s$ for the probability of return after one, two and three intervals and $e$ for the two-interval probability with a sign between. In this note $q$ denotes a return probability, not a timing error. An independent mixture of two-state unitaries is applied on every interval with the same distribution.

**For these four probabilities a single reversible clock bit suffices for exact imitation.** The joint system has dimension four. The initial state is pure. Both the sign and the detector act on site zero without testing the clock bit, so the return projector has rank two. For the nontrivial two-phase mixtures excluded in [Four](Four.md) this rank is minimal among fixed unitary implementations with a pure launch and matching sign and return projector. This is a statement about projector rank. It makes no claim that dimension four is minimal without a product structure.

The mechanism just toggles the bit, applying one unitary on even instructions and another on odd instructions. For the balanced two-phase target a fifth setting normally detects this imitation. A sixth setting excludes even arbitrary time-dependent two-state unitaries if the scheduled motions are fixed in advance and independent of which signs are used. A coherently stored memory or actual fresh timing choices are still allowed alternatives.

## 2. Explicit construction

Over the two-state space any unitary with stay probability $p$ has entry magnitudes $\sqrt p$ on the diagonal and $\sqrt{1-p}$ elsewhere. Averaging histories and using independence, the two routes to a return at the second interval have respective mean squared magnitudes $p^2,(1-p)^2$. The echo changes their relative sign. Therefore

$$
(q+e)/2=p^2+(1-p)^2,\qquad
|q-p^2-(1-p)^2|\le 2p(1-p).
$$

Splitting the three-interval return before its last step gives

$$
|s-pq-(1-p)(1-q)|\le2\sqrt{pq(1-p)(1-q)}.
$$

Both inequalities use Cauchy-Schwarz on the path amplitudes with their classical weights. Let $x=\sqrt p,\ y=\sqrt{1-p}$. Try the two matrices

```math
A=\begin{pmatrix}x&y e^{i\alpha}\\ y&-x e^{i\alpha}\end{pmatrix},\qquad
B=\begin{pmatrix}x&y e^{i\beta}\\ y&-x e^{i\beta}\end{pmatrix}.
```

Both are unitary. $A|0\rangle=(x,y)^\mathsf T$. The first inequality lets us choose $\beta$ so that $|p+(1-p)e^{i\beta}|^2=q$. The echo then agrees. The two entries of $BA|0\rangle$ have magnitudes $\sqrt q$ and $\sqrt{1-q}$. Varying $\alpha$ leaves everything so far unchanged. The last inequality lets us choose it to give $s$ exactly at the output of $ABA$. If a cross term vanishes the corresponding probability is already fixed.

The joint fixed step is

$$
V=|1\rangle\langle0|\otimes A+|0\rangle\langle1|\otimes B.
$$

Begin the clock at zero. The sign and detector ignore the clock and act only on the second factor. Neither fresh randomness nor an erased register was needed for these four probabilities. This implementation does not give the required channel under arbitrary interventions.

## 3. Two more settings

Take a balanced two-phase launch, with a random relative phase of mean $w$ and independent intervals as in [Four](Four.md). Let $a=\Re w$ and $\mu=|w|^2$. Assume $a\ne0$ and $\mu<1$. Work with the expected sign $2\Pr(\text{return})-1$ of each readout. The six predicted numbers are

| Intervals | Sign after interval | Expected sign |
|---|---|---:|
| 1 | None | $a$ |
| 2 | None | $b=2a^2-\mu$ |
| 2 | 1 | $c=\mu$ |
| 3 | None | $u=4a^3-3a\mu$ |
| 3 | 1 | $a\mu$ |
| 3 | 1 and 2 | $a\mu$ |

The root sign swaps the two phase components up to phases in a balanced basis. The two histories on the last rows each have one relative phase entering oppositely to the other two. Independence gives real part $\Re(w^2\bar w)=a\mu$. For the numerical target the last two probabilities are both 0.413875, the three-step probability without a sign is 0.460621.

Suppose each interval instead had its own deterministic two-state unitary, chosen before the trial and held fixed across settings. On a pure state represent the density matrix as $(I+r\cdot\sigma)/2$, where $\sigma$ denotes the three Pauli matrices. Then $r$ is a real unit vector. Conjugation preserves inner products of these vectors since $\mathrm{tr}(\rho_r\rho_s)=(1+r\cdot s)/2$. Readout is projection onto the vertical axis $z$. The site sign negates both horizontal components.

At the first reading the vertical coordinate is $a$. The two possible inputs to the second motion have dot product $2a^2-1$, retained in the two outputs $r_+,r_-$. Their heights are $b,c$. Pull the final test back through the third unitary to a unit vector $n$. Its height must be $a$. Indeed the average of the last two answers is $c n_z=a\mu$ and $c=\mu>0$.

For the two-step alternating imitation of Section 2 the third unitary is the first. Hence $n_z=a$ already and the sixth answer is unnecessary. For a free third unitary the sixth is what gives this inference.

Now project $r_+,r_-,n$ onto the horizontal plane. Their Gram matrix must be

```math
\begin{pmatrix}
1-b^2 & 2a^2-1-bc & -2a(\mu-a^2)\\
2a^2-1-bc & 1-c^2 & 0\\
-2a(\mu-a^2)&0&1-a^2
\end{pmatrix}.
```

Three vectors in a plane must give determinant zero. Expansion instead gives

$$
4a^2(1-\mu)\big[(1-a^2)(1-b)-(\mu-a^2)^2(1+\mu)\big] >0 .
$$

Indeed put $d=\mu-a^2$. Then $0\le d<1-a^2$ and $1-b=(1-a^2)+d$. The positive product in brackets exceeds $2d^2$, while $d^2(1+\mu)\le2d^2$. This is the contradiction. The [formal calculation](Six.lean) checks the planar inconsistency from these scalar conditions. The reduction to the plane is the argument above.

At $a=0$ the determinant test vanishes. The four-setting pure rank-one obstruction still applies when $\mu<1$. For $a\ne0$ these are exact identifiability statements. The [four-setting trial design](Test.md) tests a different null hypothesis. Use the following separate design for the six questions.

## 4. A finite test against changing two-state schedules

For the target of Section 3 let the six measured expectations be $a,b,c,u,v,w'$ in the order of the table. A two-state unitary schedule requires four real unit vectors $r_+,r_-,n,z$ in three dimensions. Their Gram matrix must be singular and must equal

```math
G=\begin{pmatrix}
1&2a^2-1&u&b\\
2a^2-1&1&v&c\\
u&v&1&d\\
b&c&d&1
\end{pmatrix},
\qquad d=(v+w')/(2c).
```

This uses only the scheduled unitary model, not the target values. Consider all true probabilities within 0.025 per cell of the target. Then the expected signs are within $y=0.05$ of their targets. In this paragraph subscript zero denotes a target value. Since $c$ stays positive and $v+w'$ negative, the possible values of $d$ are between $(v_0-y)/(c_0-y)$ and $(v_0+y)/(c_0+y)$. Also $a$ remains negative so its squared range has endpoints at the two ends of the interval. Bound all six off-diagonal entries independently with those intervals. This enlarges the possible set.

[Exact computation](bit.py) checks the four leading principal minors at every one of the 64 vertices of that box. They are all positive. The smallest determinant is greater than 0.0155. Each corner is positive definite, hence every convex combination is positive definite. This excludes a singular Gram matrix throughout the box.

Preselect 20,000 independent reset trials per setting with common probabilities within each setting. Reject the scheduled two-state unitary model when every cell frequency lies within 0.0125 of its target. The chance that any empirical frequency is farther from its own mean than 0.0125 is at most $12\exp(-6.25)<0.024$. By the box separation this controls both the probability of a false rejection under any fixed schedule and the miss probability under the exact target. The total is 120,000 trials. The bounds are separate from the four-setting rule. Combining decisions after seeing data requires its own error accounting.

## 5. What the experiment would be saying

A complicated inaccessible state outside a single pure return direction cannot explain the four numbers with one fixed unitary. A second unchecked direction **inside** the return site can. The simple alternating explanation fails when a second question is asked of the same past. That is how an observer can distinguish some accounts of its own clock. This argument leaves arbitrary controlled histories, stronger hidden memories, trial-dependent classical choices and other channels open.
