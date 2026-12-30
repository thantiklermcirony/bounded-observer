# One hidden history and a small joint record

**Daniel John Murray · Bounded Observer R436 · 30 December 2026 · Written construction**

[Guide](README.md) · [One system](One.md) · [Several quiet outcomes](Chain.md) · [Bell comparisons](bell.py) · [Transcript](bell.txt)

[R435](../Draft-R435/Label.md) used many independently evolving copies at one visit. We now ask what survives when one physical system is visited many times. A single prepared condition still suffices under a quantitative restriction on how long unobserved information persists. There is an additional price in sequential access, storage and control.

## 1. Known duration

Take the [scheduled experiment](One.md). Supply fresh active registers paired with references in a complete maximally entangled basis. Each label is a string of $2n$ bits. Choose the input labels uniformly. Between visits, swap the active contents out to storage and a new input in, without acting on the hidden system. Store each used pair without further evolution. The hidden system persists. The intervening channels act on that system alone, including when it is correlated with storage.

The return amplitude on the hidden system is the **same matrix** $M$ for every label. Therefore the probability that all final labels equal their own initial labels is exactly $s_N$ of [One](One.md). One may calculate it by measuring each outgoing pair immediately. Those projectors commute with all later operations. No such intermediate measurements or adaptivity are required.

As in [R435](../Draft-R435/Label.md), include $2nN$ independent uniform residue coefficients and one offset modulo $m$. Attach the coefficients to individual **bits**. For the initial concatenated string $x$ require the weighted sum plus offset modulo $m$ to be less than $b$. Put $f=b/m$, $`0<f<1`$. This gives the normalized uniform state on a fraction $f$ of the whole space. The hidden factor is completely mixed and independent. At the end check this same condition on the output bits. Since the digits are idle and the controls never use them, the initial and final string probabilities are independent of the coefficients after averaging over the allowed offsets. For different strings at least one coefficient has multiplier difference $\pm1$. The final residue is then uniform even conditional on an allowed initial residue. Hence
$$
 p_{\rm accept}=f+(1-f)s_N
 \le f+(1-f)R_N
$$
on bad laws, with exact acceptance on agreement. The worst-case supremum for this **particular** test is the upper expression by the hidden flag construction. The state deficit is $-\log_2 f$ bits. At a given visit count with $R_N<\alpha$ take
$$
 f\le \frac{\alpha-R_N}{1-R_N}.
$$
At $\epsilon=0.1$, $\lambda=0$ and $\alpha=0.05$, using 1,197 visits gives a boundary cost of about 15.17 bits. At 5,000 visits it is about 4.32203 bits. These are costs of the stated label rule, with rational fractions approximating any boundary from below. This says nothing about optimal preparation cost over all scheduled tests.

Whole-label arithmetic can fail when the modulus is composite. [An example](bell.txt) gets acceptance $1/3$ instead of $1/6$ at modulus six. Another gets $7/12$ with one shared flag where independent flags give $3/8$.

## 2. Unknown duration within a window

Use the **same unknown visit duration** in the interval of [R435](../Draft-R435/Cell.md), and the same full counterterm and matched settings. Supply one fresh local cell of visible data and pointer registers per visit, cycling equally over the $3n$ axes. The active register is swapped in and out as above. The hidden system is never accessed directly. The binary labels now report whether each local basis string lies in the subspace $F_i$ of that cell. Prepare everything by the fraction-$`f`$ rule, including the local degeneracies. Distinguish the hypothesis about **free predictions over the full horizon** in Cell from the one-time error in Section 1.

To compute the probability that no label changes, first ignore the digits. Each visible cell of dimension $d_i$ is maximally mixed. For local basis indices $a,b$ with the same binary label, take the hidden Kraus block
$$
 K_{ba}=\langle b|U_i|a\rangle/\sqrt{d_i}
$$
of the full instrumented visit. These are exactly the blocks for no change. With all indices included, both sums of products $\sum K_{ba}^\dagger K_{ba}$ and $\sum K_{ba}K_{ba}^\dagger$ equal identity by unitarity. Deleting the changed-label blocks gives the two inequalities needed in [Chain](Chain.md).

From normalized identity, the two crossing weights for a projector are equal. Since $F_i$ occupies one quarter of each visible cell, the individual pass weight is $q_i=1-\ell_i(t)/2$ in the notation of Cell. For a bad free prediction the mean of the $\ell_i$ is at least $\delta$ at the common inspection duration. The several-outcome bound and the joint condition therefore imply
$$
 \boxed{\quad p_{\rm accept}\le f+(1-f)\exp[-(1-\lambda)N\delta/2].\quad}
$$
For agreement each local label is preserved regardless of the hidden state. For $\lambda<1$ and $f<\alpha$ it suffices to take the next multiple of $3n$ at or above
$$
 \frac{2}{(1-\lambda)\delta}\ln\frac{1-f}{\alpha-f}.
$$
This is a sufficient count with no claim of sharpness for unknown time. The argument allows equal visit durations chosen without reading a numerical timestamp. It requires switching, storage, known bounds on hidden retention and a common duration across the axes. It does not derive those operations from one static closed dynamics. The supply of independent unknown Hamiltonians has been replaced by one reusable interaction and a quantitative memory assumption.
