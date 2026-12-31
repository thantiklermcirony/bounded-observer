# A test that makes its own questions

**Bounded Observer R533 · Assembly and limits of the inference**   
[Source mechanism](Switch.md) · [Deadlines](Order.md) · [One carrier](Local.md) · [Storage](Capacity.md)

## 1. Build the experiment without a random question from outside

A source that succeeds under [Order](Order.md) can emit 54 bits. Put the first 16 into a word $U$, the next 16 each into two masks $s,t$, and the last six into a label $j$. On release these variables are independent uniform even conditional on the public information and the complete post-source carrier. Keep the controller and its records out of that carrier. The raw sequence, or any hidden log of it, must remain inaccessible to the responding equipment. An observer who obtains a copy of the questions in advance is outside the theorem.

Have a fixed writer operate on the returned carrier using only $U$. Preserve a trustworthy private reference to its required parity under mask $v_j$. Conditional on $U$, the post-write carrier remains independent of $(s,t,j)$ because the writer has no channel from those values. The scorer must use ordinary basis information, avoid feedback, and count every attempt. For reproducibility the 64 masks are given in [menu.py](menu.py). Their smallest signed distance is $\delta=11/32$ by checking all 65,535 nonzero binary differences. No geometry of physical space is used. A classical controller, a choice of allowed operations, an ordering and temporary storage are used.

The verifier receives $j$ first. Three subsequent controls receive $s,t,s+t+v_j$ in that order, with binary addition. Let $p$ be the conditional probability, given release, that either the verifier sign or the product of the reader signs disagrees with the private reference. The [serial theorem](Local.md) now applies to the launch **after writing, before the first question**. No tensor decomposition between the four response families is necessary. In the exact case the label can be read by each family by itself, and by their constructed readouts in any order. This cannot prove that four separate memories exist.

For a finite-dimensional carrier with full local algebra access and sharp reader controls, a suitable order gives $1-G\le10p/\delta$ for whole-word recovery. The better of two orders exists for the fixed ensemble, so an independent choice of extraction order is unnecessary. With unrestricted reversible ports the corresponding constant is 26. For buffered readouts in every order use 72 under full finite algebra access, or $4(n+16)$ using the explicit finite path operations. These are different conclusions. Only the actual score uses the questions. The recovery measurements use no answer key.

The separated R532 version needs distinct finite quantum sites. Its sharper coefficient is 2 and [the same mask list](menu.py) applies. The proof of that result is in R532, Trial §§2–3. The current construction replaces the supply of independent settings. It does not erase the physical separation premise of that version.

## 2. Charge unsuccessful attempts

Let $s_0$ be the release probability, $p_{\rm raw}=s_0p$ the probability of a wrong scored answer per attempt, and $L=(1-s_0)+p_{\rm raw}$. For any of the constants $c$ above, the probability of release **and** joint recovery is at least

$$
s_0 G\ge s_0-(c/\delta)p_{\rm raw}\ge1-(c/\delta)L .
$$

The formula is valid also at zero issue rate by assigning zero joint success. At $L\le0.001$ the sharp serial case guarantees at least $267/275$, or 97.09%, on the underlying probability. Abort and wrong answer have different costs in the first inequality. Use that inequality when abort is common.

If, instead, the word was already written before any internal questions were generated, the 38-bit generator suffices. In the separated experiment, operate it **entirely at the verifier** without sending information to the readers before delivery. Keep the reference to the pre-existing input. Conditional on release the other readers' states may have been steered, but the questions are still independent of the whole post-source apparatus given the input. The R532 proof uses no uniform input prior for the recovery inequality itself. Compose the verifier's own source preparation with its decoder, ignoring the private seed and returning an arbitrary answer on abort. The three readers use their fixed measurements without needing the release signal. These give legitimate local decoders for the original separated preparation with success at least $s_0G$. This step would fail if the generator could write to all three readers.

For the one-carrier test, allowing an unrestricted global operation before the test can itself write the input into a previously inaccessible memory. The serial conclusion is therefore dated at the post-write launch. It cannot be backdated simply because the generated question is fair.

## 3. Departures from the exact branch rule

A fair emitted position is a statement about paired branch maps, not just the count of measured zeros. Here is a stability test when the departures can be characterized. For a two-way release let its unnormalized pure branch vectors be $x,y$, with an extension including any reference. Put $`s=\|x\|^2+\|y\|^2`$ and $`d=\|x+y\|^2`$. With exact amplitude addition this last number is the bypass weight. Conditional on release with $s>0$, optimal guessing of the bit by terminal inspection obeys

$$
p_{\rm guess}\le\frac12\left(1+\frac{\sqrt{d(2s-d)}}s\right).
$$

In fact, for a sign decision contraction $H$ the unnormalized bias is the real part of $\langle x+y,H(x-y)\rangle$. Cauchy and the parallelogram identity give the result. The bound is tight already for collinear real vectors $x,y$ given by $(\sqrt d\pm\sqrt{2s-d})/2$. It is possible to obtain a large conditional bias from a small absolute error when release is rare. A bypass experiment by itself cannot bound $d$ if the physical branch addition rule fails.

For any $b$-bit generator collect the released vectors $y_{vc}$ by public record $v$ and private label $c$, aligning the ideal irrelevant phases. Extra hidden indices may be kept in a common purification. Use zero vectors for missing labels. Take the vector mean $\bar y_v$ over $M=2^b$ labels and set

```math
E=\sum_{v,c}\|y_{vc}-\bar y_v\|^2,\qquad
D=\sum_v\sum_i\sum_{c_i=0}\|y_{vc}-y_{v,c\oplus e_i}\|^2 .
```

Then $2E\le D$. Expand in orthonormal binary characters in $c$. Each nonconstant frequency contributes its squared norm once to $E$ and twice its number of nonzero bits to $D$. For $b=1$ choose opposite phases to identify $D$ with the preceding sum of bypass weights. These are coherent map comparisons. Classical frequencies do not supply them without extra physical tests.

To bound the effect on a later question test, let $H_{vc}$ be its loss contraction (the square root of a loss effect suffices), and let $p_{\rm raw}$ be its actual unconditional released loss. Replacing the label by a fresh independent uniform label while keeping the same carrier marginal gives loss $`p_*`$ satisfying

```math
\sqrt{p_*}=\left(\frac1M\sum_{v,c,d}\|H_{vc}y_{vd}\|^2\right)^{1/2}
\le\sqrt{p_{\rm raw}}+\sqrt{2E}
\le\sqrt{p_{\rm raw}}+\sqrt D .
```

Subtract $H_{vc}y_{vc}$ inside the norm and use $`\sum_{c,d}\|y_{vc}-y_{vd}\|^2=2M\sum_c\|y_{vc}-\bar y_v\|^2`$. For the 38-bit version include the input in $v$ for analysis. The target and pre-question marginal agree in both experiments. Use $(\sqrt{p_{\rm raw}}+\sqrt D)^2$ in place of $p_{\rm raw}$ in the charged bound. For the 54-bit version, **keep the actual word fixed** and apply this correction to its 38 question bits conditional on the word. This alone does not establish that the word was uniform or newly created.

[Meter.lean](Meter.lean) checks the accounting, several conversions between constants, a scalar bias bound and one step of the interval calculation. [order.py](order.py) checks noisy vector families. The physical architecture and operator reductions require separate review.

## 4. What has moved

A protected question need no longer be an independently supplied input to this particular model. Its independence follows from how a pair of operations acts and what happens to the unused records. Even the responder controls can act on one common carrier in an explicitly ordered experiment. What still has to be justified physically is the reproducibility of the operations, the availability and isolation of the controller, the branch rule and the stability of a reference. The freedom of a person, the origin of physical time and a unique law of the universe do not follow from this calculation.
