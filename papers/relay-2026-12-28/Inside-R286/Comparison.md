# Replacing the unlimited reference by a finite source

[Overview](README.md) · [Reversible reader](Controller.md) · [Same interaction on two stores](Return.md) · [Row checks](guard.txt) · [Preparation limits](world.py)

## A finite experiment with independent preparation

Two rival sources each receive a fresh 01 at every contact and release the carrier permanently. The reader starts independently, never feeds back and may use only charge-conserving interactions, including its readout. All charge-bearing drives, memories, delays and accessible references count. Each occupied bit carries one unit. The incoming charge is always one. A binary flag rejects the reference in favor of a width-limited rival.

In the rival, the complete retained source charge always lies in a fixed interval of width $D$. Arbitrary neutral memory, timed control and degeneracies are allowed. For paired words let $X_t$ be the number of occupied bits through contact $t$ minus $t$, including $X_0=0$. Every supported history satisfies $\max X_t-\min X_t\le D$ since the source charge is the start minus $X_t$. This is exact for support, including superpositions. Any unpaired directions outside the physical code can be checked on arrival. Neither reference uses them. One can flag them unconditionally and consider the paired block separately.

Compare two references.

* **Product-phase benchmark.** The ideal input is the phase average of $g(z)^{\otimes N}$ with $g(z)=(|00\rangle+z|01\rangle+z|10\rangle+z^2|11\rangle)/2$ and $|z|=1$. In every sector of fixed total count the supported vector is the equal sum of all words.
* **Finite reference.** Use the emitting rule in [Return](Return.md) on levels $0,\ldots,2H$, starting at $H$. Use it identically at each contact, independently of the deadline. Its output in each total sector is the equal sum over histories staying in $[-H,H]$. This follows because the amplitude for a word of final excess $e$ is $(4\lambda_{2H})^{-N/2}\sqrt{h_{H-e}/h_H}$ on that support. Tracing the source separates the final excesses. Every reachable sector has positive weight.

The finite reference has one definite initial charge and no initial correlation with the reader. For comparison in a world with definite total charge, allow an inert compensating store to equalize initial budgets between hypotheses. If the rival starts at $a$ in $[0,D]$ one can put $H-a$ there and leave it sealed. It never helps either device. A mixed start can be purified there, with the compensator included in the preparatory stock. Reserve the same independent reader resources in both cases. The carrier tape itself costs $N$ charges. The finite reference uses a width of $2H$ with initial stock $H$, independent of $N$.

## The transfer theorem

At reader charge width $W$ and $H\ge D+W$, the optimal worst-case miss under **exactly zero reference flags** is identical for these two references, at every horizon. Here allow unlimited neutral control and classical history, arbitrary initial independent reader memory and fresh invariant auxiliaries. Count the diameter of all coherent charge carried over each cut within a classical transcript. No old waste may be accessed. This is equality of an operational optimum. The two density matrices themselves can be far apart.

First one can dephase an initial reader reference. A charge rotation of that reference corresponds to the opposite rotation of the input by covariance. Both targets are invariant and the rival class is closed under common rotations, so averaging cannot increase the worst miss. Equivalently restrict to invariant tests by group averaging. Within the rival class, coherent initial charges then have precisely the diagonal-sector performance.

Refine a flag probability into a sum of squared scalar rows, resolving initial and incoming charges, outgoing waste charges and final memory in charge bases as well as all classical transcripts. Orthogonal refinements can be measured on waste as it leaves, without altering the original unconditioned probabilities. In a fixed refined history the retained reader charge at each cut is $X_t$ plus a known offset. Thus every contributing input word in that row has $X_t$ in an interval $I_t$ of diameter at most $W$. The resolved final charge fixes $X_N$. This works for continuous records using densities and integration.

Drop a flag row if any $I_t$ misses $[-D,D]$. The dropped rows have zero amplitude on every paired rival. The rule only changes the final classical decision. It is computable by the available refinements. On each retained row every contributing word satisfies
$$
 |X_t|\le D+W\le H\qquad\text{for all }t .
$$
In its total sector the two reference amplitudes therefore differ by a single nonzero scalar throughout that row. A row kills the product-phase ray if and only if it kills the finite ray. Positivity of the sum of squared amplitudes makes this equivalence valid for zero flag probability. This transfers every feasible test in either direction without harming the rival guarantee. A row that is identically zero needs no sector. For raw off-code events, apply the code checks first and allow the unconditional flags through.

**A constructive form without reading waste.** If the reader starts empty and always carries charge $s_t\in[0,w]$, with one paired output for each input, write $Y_t$ for cumulative outgoing excess. Then $X_t=Y_t+s_t$. A rival cannot leave $[-D-w,D]$ in $Y$. Suppress the comparison flag on records leaving that interval. For all retained reports every contributing input has $|X_t|\le D+w$. A single signed counter and the time of first exit suffice. A binary guard on the paired reports can be implemented coherently by updating the counter controlled on each departing letter and marking the first exit reversibly. Continue off-code checks. A violation of the guard can never affect a paired prefix of a rival. See [Controller](Controller.md) for a fixed program using this observation. The guard is applied across the **entire** record.

The width margin is meaningful. Take $D=W=H=1$. Compare the two three-contact words $(11,01,01)$ and $(11,11,00)$ by projecting onto their normalized difference. Require the common first letter, store the extra charge of 11 relative to 01 on the second contact and emit 01 in both cases. The two alternatives are in one charge sector at the last contact. Inconclusive branches are orthogonal. This width-one row is dark on the product-phase law. The second path exits the finite reference while the first survives. The finite false probability is 0.00888348. This breaks unrestricted row transfer below the bound. It does not establish necessity of that bound for every optimum.

## The exact cost with unrestricted readout

Write $A_s$ for the tridiagonal matrix with diagonal two and adjacent entries one on $0,\ldots,s$. The finite reference supports one normalized uniform ray per reachable endpoint. A positive flag effect with zero reference expectation kills them all. The complement of their projector is therefore the largest possible flag. At $H\ge D$ the corresponding worst-case miss is

```math
 M_{D,H}(N)=\max_{a,b}\frac{(A_D^N)_{ab}}{(A_{2H}^N)_{H,H+a-b}},
```

over positive numerators. Dephase initial rival charges by invariance of this effect, then trace the final charge. From $a$ to $b$ at most the numerator's number of words contribute. Cauchy gives the ratio. Equality follows by choosing the maximizing endpoints and emitting the uniform bridge. With $t$ steps to go at $i$, give an allowed letter to $j$ amplitude $`\sqrt{(A_D^{t-1})_{jb}/(A_D^t)_{ib}}`$. These columns are normalized, orthogonal by conservation and telescope. Neutral timing is allowed. The independent calculation in [roots.py](roots.py) uses integers.

One can implement the comparison on legal rivals by retaining excess in $[-H,H]$. At a permitted new height combine each predecessor and letter with amplitude equal to the square root of its old prefix count divided by the new prefix count. Keep that unit direction and flag the orthogonal complement. Each successful contact returns a unit charge to the outgoing cell. The reader starts centered and uses width $2H$. Exits are impossible for either of these finite hypotheses. The unrestricted benchmark instead uses the binomial denominator $\binom{2N}{N+a-b}$. The unrestricted and bounded reader questions can have different answers.

For $D=4$ a finite reference of width 16 needs 67 releases for 95% guaranteed detection with no false flags. At 66 the miss is 5.02259%, just too high. Width 18 needs 66 releases. By contrast a width-one reader has the same zero-false-alarm optimum for **either** finite reference as for the product-phase law. The previous study's 608-release construction therefore transfers to both after guarding. It uses general classical control. There is no assertion that 608 is minimal.

## Both sources finite, and a lower bound on the reader

Set $H=2D$, $D\ge1$. Even when $W>D$ we can choose to use $w=\min(W,D)$ in the construction. For $W\ge1$ the shortest horizon for 95% detection and zero false flags, up to universal constants, is
$$
 \boxed{\Theta\big((D+2)^2+(D+2)^3/W\big).}
$$
For $W=0$ the task is impossible at any finite horizon. The [reader construction](Controller.md) establishes sufficiency with polynomially many controller states. Here is the converse.

Let $L=D+2$ and take the rival sine rule of width $D$, starting with probabilities $h_i^2$. Write $u_k=2^{-N}\sum_{|x|=k}|x\rangle$. Its stationary output is a sum of outer products of $`v_{ab}=\sqrt{h_a h_b/\lambda_D^N}\,P_{ab}u_{N+a-b}`$ where $P_{ab}$ restricts to legal paths between the given endpoints. Against the product-phase benchmark the miss of any zero-flag test is at least $\lambda_D^N$. To see it let $c_{ab}$ be the count of legal paths divided by $4^N$, $p_e=\binom{2N}{N+e}/4^N$ and $e=a-b$. Projection onto the benchmark rays has mass $\lambda_D^{-N}\sum_{ab}h_a h_b c_{ab}^2/p_e$, omitting empty sectors. Now $\sum h_a h_b c_{ab}=\lambda_D^N$ and $\sum h_a h_b p_{a-b}\le1$ by Cauchy on each shifted diagonal. Apply weighted Cauchy. For the finite reference the unrestricted denominator only shrinks, so its optimum also needs order $L^2$.

For $2W\le D$ the transfer applies. The flag matrix within a total-charge sector has zero entry between histories differing in cumulative excess by more than $W$ at any cut, by the row refinement. Project onto the rows of $P_{ab}$ staying at least $W$ from both walls. Such a row has no flag coupling to the outside of $P_{ab}$. Its flag action on $v_{ab}$ therefore vanishes since the unrestricted ray is killed. The no-flag effect is a positive contraction. Its expectation is at least its squared action, hence at least the mass on these interior rows. Summing gives
$$
 \mathrm{miss}\ge\lambda_D^{-N}h_{\rm in}^T(A_{D-2W}/4)^N h_{\rm in}
 \ge \frac{L-2W}{L}\left(\frac{\lambda_{D-2W}}{\lambda_D}\right)^N.
$$
Here $h_{\rm in}$ is the restricted sine vector. All eigenvalues are nonnegative. The overlap with the inner top sine is at least $\sqrt{(L-2W)/L}$ by comparing cosines about the common center. Width zero gives one. For $1\le W=o(D)$ the log gap is $(\pi^2+o(1))W/L^3$ by differentiation. For $W$ comparable to $D$ or larger the unrestricted bound suffices. These lower bounds apply also to the particular reversible readers charged for their controller.

## What is being replaced?

This transfer is exact only for the one-sided zero-error condition. It does not equate positive error budgets, likelihoods or states. Even the best approximation of the entire product-phase state on $N$ releases by a width-$`s`$ moving source has squared fidelity only

```math
 F_{\max}=4^{-N}\sum_{|e|\le s}\ \max_{a-b=e}(A_s^N)_{ab}
 =2\sum_{j=1}^{s+1}(-1)^{j+1}\cos^{2N+2}\frac{\pi j}{2(s+2)} .
```

See [the proof and scope](world.py) and [checks](world.txt). This tends to zero at fixed $s$ as $N$ grows. Exact global preparation requires width $N$ with a freely chosen initial distribution, or $2N$ from a sharp initial level without an inert compensator. A reader with restricted access can therefore have the **same best zero-error comparison** even as the two reference states become almost perfectly distinguishable to other experiments.
