# How many carriers must travel if the device supplies its own reference?

**Daniel John Murray · R485 · Written theorem and finite model checks**

[Main paper](Main.md) · [Recurrent support](Recurrent.md) · [Earlier three-carrier result](../Draft-R484/Access.md) · [Calculation](transient.py) · [Transcript](transient.txt)

A three-level device can store a qubit on two levels and drain the remaining level into the qubit. How the third level empties decides whether one, two or three carriers must reach each observer for a guaranteed Bell violation. The exact quantum storage dimension is **two in all three cases**.

## 1. A sharp count for three levels

Use the [R484 test](../Draft-R484/Access.md) with a fixed finite family of independent memoryless quantum channels as buttons. The source may herald successful preparation. Each carrier then suffers its own arbitrary unreported word of buttons, possibly empty. Only after this do the observers independently choose settings. The two observers have no quantum bypass, no communication during readout, and only the same buttons, local permutations, projective swap signs with Lüders update, fresh maximally mixed carriers, discarding, and classical control. Every accepted preparation receives two answers, even on local failure. Count carriers **crossing the hidden histories** at each end. Local temporary carriers can be numerous. Require one fixed finite experiment with a uniform positive margin above the classical bound
$$
 \mathcal B=-E_{00}+E_{01}+E_{10}+E_{11}\le 2.
$$
Here $E_{xy}$ is the mean product of signs at settings $x,y$. The margin matters when arbitrarily long hidden words can approach a limiting channel.

Suppose the recurrent support in [Recurrent](Recurrent.md) is a qubit $Q$ fixed pointwise by every button. Its orthogonal complement is a single transient level $|t\rangle$. Write

```math
 \Phi_j(|t\rangle\langle t|)=
 \begin{pmatrix}P_j&v_j\\v_j^\dagger&t_j\end{pmatrix}
 \quad\text{in }Q\oplus\mathbb C|t\rangle.
```

Here $P_j$ is an unnormalized positive two by two matrix, $`\mathrm{Tr}\,P_j=1-t_j`$, and $v_j$ is a two-component column. Form the following finite list of Hermitian matrices on $Q$.

```math
 \mathcal L=\{P_j,\ v_jv_j^\dagger,\ (v_j+v_l)(v_j+v_l)^\dagger:\ j,l\text{ button labels}\}.
```

| Test on the list | Minimum travelling carriers at **each** end | Limiting example of a guaranteed score |
|---|---:|---:|
| Every member is scalar | 3 | $51/20$ |
| All commute and at least one is nonscalar | 2 | $49/22$ |
| Some two fail to commute | 1 | $2\sqrt 2$ |

**Theorem.** In this three-level setting the test is necessary and sufficient. Every displayed score can be approached by finite protocols uniformly over all hidden histories. The last row also has an explicit finite example above 2.078 in section 5. A score in the first two rows is a construction, with no claim of optimal score at that carrier count.

A drain sending the third level to $I_Q/2$ realizes the first row. A drain to a pure qubit state realizes the second. Two drains to noncommuting pure states realize the third. Even **a single button** can realize the third when the decay produces suitable coherences, as shown in section 6.

## 2. Proving necessity

Since a pure state in $Q$ is fixed, every Kraus operator sends each vector in $Q$ to a multiple of that vector. Linearity makes the multiple independent of the vector. Thus each Kraus operator has block form

```math
 K_a=\begin{pmatrix}c_a I_Q&q_a\\0&d_a\end{pmatrix}.
```

Trace preservation gives $\sum |c_a|^2=1$ and $\sum \overline c_a q_a=0$. For each button there is consequently a scalar $\mu_j$ such that on Hermitian inputs

```math
 \Phi_j\begin{pmatrix}A&b\\b^\dagger&x\end{pmatrix}
 =\begin{pmatrix} A+xP_j&\mu_j b+xv_j\\
     \overline\mu_j b^\dagger+xv_j^\dagger&t_jx\end{pmatrix}.
```

At least one button $z$ has $t_z<1$, or the third level would also be stationary. Since $|\mu_z|\le\sqrt{t_z}<1$ by Cauchy–Schwarz, repeating that button has a physical limit
$$
 \mathcal D_z(X)= A+x R_z,\qquad R_z=P_z/(1-t_z)
$$
on $Q$, with all transient entries zero. This also follows directly by summing the populations fed into $Q$. Each uniform guarantee must survive this limit applied independently to every travelling carrier. In finite dimension convergence of these linear maps also holds with any fixed finite spectator.

If all list members are scalar, $v_jv_j^\dagger$ has rank at most one so $v_j=0$. All buttons commute as channels with conjugation by every $U\oplus1$, $U\in U(2)$. The swap controls and mixed starts respect this covariance. Therefore every effect of a local branch restricted to $Q^{\otimes k}$ commutes with $U^{\otimes k}$. For one incoming carrier these effects are scalar. For two they lie in the span of identity and swap by the symmetric and antisymmetric decomposition in [R484](../Draft-R484/Access.md).

If all list members commute, diagonalize them together. Each nonzero $v_j$ is on a coordinate line. Two vectors on distinct lines would give a nondiagonal $(v_j+v_l)(v_j+v_l)^\dagger$. Thus all nonzero vectors lie on the same line. Phase rotations on the other line, fixing the first line and the transient level, commute with all the channels. When every $v_j$ vanishes either line can be used. On one incoming recurrent carrier every local effect is diagonal.

In both cases, when a party has too few carriers its two measurements on the limiting input commute and so have a joint measurement. Its joint answers and the corresponding conditional states on the other side give a classical model. This also holds conditional on shared classical records. With no incoming carrier a party has only local preparations and shared classical records. These arguments give all three lower bounds.

## 3. Obtaining the physical directions

Everything in this construction uses positive branch probabilities. Linear differences of matrices below are used only to prove which axes exist.

A mixed carrier drained by $\mathcal D_z$ gives $(I_Q+R_z)/3$, of full rank in $Q$. Two such copies projected onto the negative swap sign give the qubit singlet with positive probability. Its one-body state is $I_Q/2$.

For any button $j$ let $Y_j=3\Phi_j(I/3)$. This has upper block $I_Q+P_j$, column $v_j$ and lower entry $t_j$. Applying $\mathcal D_z$ to $Y_j/3$ gives $(I_Q+P_j+t_jR_z)/3$. Randomizing between two buttons gives the same expression with averaged parameters. Given two equal normalized states $\rho$, projecting onto positive swap parity and discarding one yields

```math
                  \frac{\rho+\rho^2}{1+\mathrm{Tr}\,\rho^2}.
```

Use this on $Y_j/3$ **before** draining, or on the equally weighted mixture of two such states. Denote the resulting parameters before squaring by $P,v,t$ and the matrix by $Y$. The drained positive branch is proportional to

```math
 \mathcal D_z(3Y+Y^2)=
 3(I_Q+P+tR_z)+(I_Q+P)^2+vv^\dagger+(t^2+\|v\|^2)R_z .
```

If all the finitely many prepared qubit states commute, in their common basis $R_z$ is diagonal, then every $P_j$ is diagonal, and finally the formula forces every $vv^\dagger$ to be diagonal. Using the mixed choices recovers the cross terms in the list. If all prepared states are scalar the same argument gives only scalar list members. Thus in row two the observer has a polarized qubit state and in row three the observer has two noncommuting ones. Comparing two independently prepared states by their swap sign gives their trace pairing, hence the dot products of their Bloch vectors. Collinearity and the zero-vector condition can in principle be checked this way with exact limiting means. No calibrated spatial direction is needed.

### A finite comparison for selecting the row

For diagnosis take $z$ to be a random mixture assigning every button positive probability. This has $t_z<1$ without identifying a particular drain. For the $N=1+s+s(s+1)/2$ states above, with $s$ buttons, use the drained mixed start, the $s$ drained single-button outputs, and the positive branches for every unordered pair of labels, including equal ones. The $N$ by $N$ real matrix
$$
                G_{ab}=2\mathrm{Tr}(\rho_a\rho_b)-1
$$
is the Gram matrix of their Bloch vectors. Ranks zero, one and at least two select the three rows respectively. In the scalar or commuting cases the covariance proof also forces the corresponding rank bound. The drain can be inserted into each overlap using the finite signed projection polynomial of [Recurrent](Recurrent.md), requiring at most nine power traces to calibrate. Positive-branch probabilities are measured before the drain. Thus the limiting Gram test uses finitely many exact means, even when no finite word completely empties the third level. This is only a diagnostic replacement. Physical Bell preparations below use actual forward calls and positive branches. Near a rank change there is no claim that finite-shot estimates decide the row uniformly.

### Using a polarized state to read a sign

These operations use the qubit purification and destructive measurement of [Rudolph and Virmani, Properties (i) and (ii)](https://arxiv.org/pdf/quant-ph/0503151#page=4). A streaming implementation is discussed by [Childs et al.](https://arxiv.org/abs/2309.16387). A state with Bloch vector $r u$ of length $`0<r<1`$ gives, by the positive branch above, the same direction with
$$
                p=(3+r^2)/4,\qquad r'=r/p.
$$
Iteration approaches one. The opposite direction is available as well. Test this state and one half of a singlet for positive parity, keep the untouched half and discard the rest. The positive effect on the tested half is $(I_Q+\rho)/2$. Its singlet partner has the opposite Bloch direction with length $r/3$, and the probability is $3/4$. Purify again. Classical mixtures and purification therefore approximate any unit vector in the plane of two noncollinear axes.

To measure a qubit using $2^h-1$ copies of the positive eigenstate, pair the target with one copy, then each of these two with a new copy, and so on for $h$ layers. Return $+$ if all swap signs were positive, and $-$ otherwise. The aligned input always passes. For the orthogonal input, after positive results each layer spreads a single orthogonal excitation equally over twice the slots. The squared norm of the final unnormalized vector is $2^{-h}$. Rotation symmetry around the axis makes the effect diagonal. Thus the measurement approaches the desired projective test. For every fixed tree, sufficiently pure copies approximate its statistics uniformly over entangled inputs. Section 5 uses the exact mixed-state formula.

## 4. Explicit Bell strategies

**No axis.** Prepare three singlets between the pairs $13,26,45$ from the drained copies. Then retain positive swap signs on $12,46,24$ in order. This is the [six-test preparation](../Draft-R484/Access.md) within the qubit. Distribute 123 and 456. Alice measures the swap on 12 or 23 and Bob on 45 or 56. The conditional score is $51/20$.

**One axis.** Denote its opposite eigenstates by $|0\rangle,|1\rangle$. In the pure limit start from $|0011\rangle$ and keep the physical swap signs
$$
                      13-,\qquad23+,\qquad24+,\qquad14+ .
$$
In the ordered basis $0011,0101,0110,1001,1010,1100$ the unnormalized state is $(1,0,2,-4,1,0)/16$. Its probability is $11/128$. Alice receives 12 and Bob 34. Alice chooses swap 12 or the axis sign on 1. Bob chooses swap 34 or **the negative** of the axis sign on 3. Before that last sign flip the four correlations are
$$
                  (-15,-5,9,-20)/22 .
$$
After the flip the stated convention gives $\mathcal B=49/22$. The source herald probability here starts with the ideal pure inputs. Preparing those approximately can require additional attempts.

**Two noncollinear axes.** Distribute one half of a qubit singlet to each observer. Pick orthogonal unit vectors $a,b$ in the accessible plane for Alice's settings. Bob uses $(a-b)/\sqrt2$ and $-(a+b)/\sqrt2$. The singlet gives the negative dot product, yielding $2\sqrt2$. Alternatively for any two distinct nonopposite prepared unit directions $a,b$ at angle $\theta$, Bob can use $a$ and $`-(a+b)/\|a+b\|`$. This gives $1-\cos\theta+2\cos(\theta/2)>2$. The sign reversal is classical. The latter strategy needs just a mixture in addition to the two directions.

**Finite protocols.** Only the limiting description uses pure directions and exact drains. First fix a large enough measurement tree and sufficiently many purification rounds to obtain a strict margin. For these fixed preparations every necessary branch has positive probability. Local auxiliary preparation can be retried a bounded number of times before touching the incoming state. On timeout report a fair sign, so no readout trials are lost. The timeout probability tends to zero as the budget grows. Once the protocol is finite, replace every limiting drain with a sufficiently long finite word. These channels converge in norm with all the finite spectator systems included. Preparation probabilities and joint answer probabilities then converge by continuity. The limiting source herald probability at this stage is positive. The ideal prepared inputs lie in $Q$ and are unchanged by every hidden word. The preparation error in trace distance cannot grow under any hidden word, so convergence after conditioning on the herald is uniform in those histories. Extra travellers can be ignored. The required budgets can depend on the buttons.

## 5. A bounded example with one traveller at each end

Use two complete drains with $t_j=0$, $v_j=0$ and $P_j$ the pure states along unit vectors $a,b$ with $a\cdot b=-1/2$. The same two labels are available locally. Any fresh mixed input sent through a drain is a qubit of polarization $1/3$. The source uses two copies along $a$ and retains negative swap parity. With probability $2/9$ it has a perfect singlet. Even an empty hidden word preserves this state.

Alice uses the settings $a,b$. Bob uses $a$ and the reversed sign of the setting along $a+b$, which already has unit length. For $a$ or $b$ prepare each program copy by 12 purification rounds. For the last direction choose an independent random drain with equal probabilities on every raw input, ignore the choice and start purification from polarization $1/6$ for 11 rounds. Each readout uses $h=4$ layers with 15 successfully prepared program copies.

For mixed programs with eigenvalues $c=(1+r)/2,\ d=(1-r)/2$, the all-positive effect is diagonal in the program basis. Its diagonal entries start at $u=v=1$ for depth zero. One additional layer gives
$$
             u'=u(cu+dv/2),\qquad v'=v(dv+cu/2).
$$
Indeed the first positive swap is followed by two independent trees of the old depth. The product of their effects commutes with that swap. Taking the partial trace with the program state gives the formula. The answer observable has scalar bias $u+v-1$ and contrast $u-v$. Write these as $(\alpha,p)$ for the first type and $(\beta,q)$ for the mixed direction. On the singlet the correlation of observables with biases $x,y$, contrasts $z,w$ and unit axes $a',b'$ is $`xy-zw\,a'\cdot b'`$. Before imposing any preparation cap this gives
$$
              \mathcal B=\tfrac32 p^2 + pq -2\alpha\beta > 2.099 .
$$

**A finite cap.** To generate one purified copy of level $l+1$, recursively make two independent level-$`l`$ copies and test their swap. On failure repeat the pair preparation. At every level the output density conditional on the raw count is independent of that count, by induction from the fixed raw input and the fixed successful update. The number of attempts is geometric and independent of their raw costs. If $C_l$ denotes raw count, $\mu_l$ its mean and $V_l$ its variance divided by $\mu_l^2$, then
$$
 \mu_0=1,\quad V_0=0,\qquad
 \mu_{l+1}=2\mu_l/p_l,\qquad V_{l+1}=p_l V_l/2+1-p_l ,
$$
where $p_l=(3+r_l^2)/4$ is the positive-swap probability. This follows by conditioning on the geometric count. In particular $\mu_l=2^l r_l/r_0$.

For 15 independent copies of either type the total mean is at most 184,320 and the relative variance is below $1/200$, certified by [rational interval arithmetic](transient.py). Stop before using raw carrier number 368,641 and answer with an independent fair coin if this happens. Chebyshev's inequality bounds the timeout probability by $1/200$ for each setting. The accepted program state is unchanged because its density is independent of the count. Every term in the signed CHSH sum is positive before timeouts. Independent cutoffs therefore give
$$
       \boxed{\mathcal B>(199/200)^2\cdot2.099>2.078 .}
$$
The verification uses the stronger unrounded bound in the [transcript](transient.txt). The large budget is a sufficient bound, with no claim of efficiency. At most 368,640 local raw drains per chosen setting are permitted. A depth-first implementation keeps at most 13 temporary slots for a level-12 copy, 14 completed copies, and the incoming carrier, for at most 28 simultaneous local slots.

## 6. A single coherent button can supply both axes

Take $\Phi(X)=QXQ+\langle t|X|t\rangle W$, interpreting $Q$ here as its projection. Set

```math
 W=\frac16\begin{pmatrix}4&1&1\\1&1&1\\1&1&1\end{pmatrix}.
```

This is an equal mixture of $|0\rangle$ and the equal superposition on the three levels. It is a density matrix, so the displayed operation is a channel. It fixes the qubit pointwise and has $t_j=1/6$. Apply the button to a mixed start, then either drain directly by repeating it or take the positive two-copy branch before repeating it. The limiting qubit states are

```math
 \begin{pmatrix}3/5&1/15\\1/15&2/5\end{pmatrix},
 \qquad
 \begin{pmatrix}249/400&67/800\\67/800&151/400\end{pmatrix}.
```

The upper off-diagonal entry of their commutator is $1/2400$. It is small but nonzero, enough for the third row in principle. The budget in section 5 applies only to the two complete drains.

## 7. What the count covers

Together with the recurrent decomposition this exhausts the cases of a three-level carrier for the stated uniform guarantee. If no multiplicity reaches two, independent limiting resets on the two sides yield a separable state. If the recurrent support has dimension two and such a multiplicity exists, it is exactly the qubit treated here. If all three levels are recurrent and some multiplicity reaches two, the only block possibilities are a scalar action on three dimensions or a repeated pair and a scalar singleton. Every Kraus matrix is scalar on each block. Trace preservation then implies unitality and the [unital three-carrier criterion](../Draft-R484/Noise.md) applies. For a two-level carrier the only case with a surviving qubit fixes the whole carrier, so three levels are minimal for the reduction in travelling resources.

The new steering ability comes from the way the device replenishes local states. The third level can disappear from every long-lived state and still determine what the observer can measure. No claim about the distribution of such devices in nature, an actual Bell experiment, or historical priority follows. The classification is a written argument. The [script](transient.py) checks selected finite examples and numerical inequalities.
