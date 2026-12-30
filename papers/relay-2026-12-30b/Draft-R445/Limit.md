# A stopping rule that destroys too much interference

**Daniel John Murray · Bounded Observer R445 · Written result for review**

[Main result](Main.md) · [Marker identity](Laboratory.md) · [Exact calculation](limit.py) · [Output](limit.txt)

Imagine an apparatus that decides when to stop by comparing a single random number with the survival probability of the input history. It can get every classical stopping time right and still fail an interference test. In a two-visit example the smallest possible excess probability for one fixed event is **1.1959 percentage points**. A different rule that occasionally records a bit reproduces the target exactly.

## The test and the restriction

A qubit visits a device with quiet probabilities $`0<p_1<p_0\le1`$ on the two basis inputs. On a quiet visit each input density matrix entry $(i,j)$ is multiplied by $A_{ij}$, where

```math
A=\begin{pmatrix}
p_0&c\sqrt{p_0p_1}\\
c\sqrt{p_0p_1}&p_1
\end{pmatrix},\qquad 0<c<1 .
```

A known phase has been removed. The ideal visits use fresh environments. A warning replaces the port by zero, records the time and freezes the examiner.

The examiner prepares a uniform coherent superposition of the $2^n$ binary words on private label qubits. At visit $j$ it writes label bit $j$ onto a blank port by a controlled flip. After each quiet return it undoes that flip, keeps the returned register untouched thereafter and supplies a new blank from its own workspace. The final undo can be included in the measurement. A clock schedules these operations. The device never touches the labels or saved returns.

Consider any alternative using an independent uniform threshold $u$ with this **hard rule**. For each basis word, through every prefix, survival is certain exactly when $u$ is at most the product of that prefix's $p_i$ values. Otherwise survival is impossible. The threshold is a classical mixture, or an orthogonal record whose sectors contribute incoherently. Within each sector allow arbitrary quantum operations consistent with this rule. Count the joint event of survival and passing the label test, using every launch.

## An explicit test from one inverse column

For the ideal device the unnormalized quiet state on the labels is $G/2^n$ with $G=A^{\otimes n}$. This follows by multiplying the quiet coefficients along each pair of words. Let $x=0^n$. Throughout the threshold interval $(p_0^{n-1}p_1,p_0^n]$ only $x$ can survive. The label state in this interval is therefore $|x\rangle\langle x|/2^n$. All other intervals contribute positive operators. Exact agreement would require
$$
 G\succeq p_0^n(1-p_1/p_0)|x\rangle\langle x|.
$$
Conjugating by $G^{-1/2}$ shows that the largest permissible coefficient is $`1/(G^{-1})_{xx}=p_0^n(1-c^2)^n`$.

The violating direction is easy to measure. Set $a=c\sqrt{p_0/p_1}$ and $v=(|0\rangle-a|1\rangle)/\sqrt{1+a^2}$. The vector $v^{\otimes n}$ is proportional to $G^{-1}|x\rangle$. Test for $v$ on every label. Since $A(1,-a)^\top=(p_0(1-c^2),0)^\top$, the ideal probability and a lower bound on the excess are
$$
 P_{\rm ideal}=\frac{p_0^n(1-c^2)^n}{2^n(1+a^2)^n},\qquad
 P_{\rm hard}-P_{\rm ideal}\ge
 \frac{p_0^n[1-p_1/p_0-(1-c^2)^n]}{2^n(1+a^2)^n}.
$$
A positive right side excludes exact agreement. For $p_i=2^{-d_i/N}$ with fixed $d_1>d_0$ and overlap tending to a value strictly between zero and one, $1-p_1/p_0$ is of order $1/N$. A sufficiently large constant times $\log N$ visits makes the bracket positive. This argument supplies no constant error floor as $N$ grows.

## The exact minimum for one causal two-visit test

Take $n=2$, $p_0=1$, $p_1=p=49/64$, $c=5/6$. Then $a=20/21$ and $v=(21,-20)^\top/29$. The inverse-column bound already forces an excess of $1755131/181063936$. Enforcing the order of the two visits gives a stronger sharp result.

At fixed $u$, purify auxiliary systems and keep every unused output. Write $h_{ij}$ for the unnormalized remaining vector on the quiet branch for input word $ij$, with the label and its initial amplitude factored out. It has norm one or zero by the hard rule. The probability of the event at this threshold is

```math
 \frac{\|h_{00}-a h_{01}-a h_{10}+a^2 h_{11}\|^2}{4(1+a^2)^2}.
```

The minimum numerator can be found separately on three intervals.

1. **$`p<u\le1`$.** Only $00$ survives. The numerator is one.
2. **$`p^2<u\le p`$.** Only $11$ fails. Let $h_0,h_1$ denote the two unit vectors after visit one and its undo. Offering the same next input one to each must give certain survival for the first and certain warning for the second. The vectors are orthogonal because a common isometry carries them into orthogonal flag sectors. Offering zero instead preserves their inner product, so $h_{00}$ and $h_{10}$ are orthogonal. The norm of $h_{00}-a h_{10}$ is $\sqrt{1+a^2}$. Subtracting $a h_{01}$ leaves norm at least $\sqrt{1+a^2}-a$.
3. **$`0<u\le p^2`$.** Both next inputs preserve the entire span of $h_0,h_1$ isometrically on the quiet branch. Indeed the warning operator annihilates both vectors. The two differences $h_{00}-a h_{10}$ and $h_{01}-a h_{11}$ therefore have the same norm $`\|h_0-a h_1\|\ge 1-a`$. The reverse triangle inequality gives a final norm at least $(1-a)^2$.

All three bounds are attainable in a single device with a retained interval label. In the top interval warn on the first one. In the bottom interval transmit the input unchanged. In the middle interval copy the first basis bit coherently into a blank private qubit. With second input zero preserve that qubit. With second input one and private bit zero return the port unchanged and set the private qubit to $(21,-20)^\top/29$. With second input one and private bit one issue the warning. The quiet columns are orthogonal before the examiner's undo because different second inputs have orthogonal returned ports. The warning column has its own flag. These isometries extend to unitaries with a clock and the required warning records. The middle interval gives $h_{00},h_{10}$ equal to the two private basis vectors and $h_{01}$ parallel to $h_{00}-a h_{10}$.

Averaging the three minima gives
$$
 \min P_{\rm hard}=
 \frac{(1-p)+(p-p^2)(\sqrt{1+a^2}-a)^2+p^2(1-a)^4}{4(1+a^2)^2}
 =\frac{26619887}{1448511488}.
$$
Here $P_{\rm ideal}=290521/45265984$. Thus the smallest excess is **$17323215/1448511488$**. This is sharp for the specified event among causal hard-rule devices. Optimizing the largest error over all possible experiments is a different problem. The attaining device need only obey the hard survival rule on basis histories. It can incur other errors.

## What changes with occasional records

Independently mark a visit with probability $f$. At a mark record a projective basis outcome $i$ privately and survive with probability $q_i$. Without a mark apply a trace-preserving dephaser of overlap $c'$. For this example choose
$$
 f=\tfrac14,\qquad (q_0,q_1)=(1,\tfrac1{16}),\qquad c'=\tfrac{35}{36}.
$$
The diagonal multipliers are $1-f+fq_i=p_i$. The off-diagonal multiplier is $(1-f)c'=35/48=c\sqrt{p_0p_1}$. The warning has the required diagonal effect $f(1-q_i)=1-p_i$ and returns the fixed placeholder. These identities on matrix units also hold with a retained reference.

One uniform threshold can now be applied to the product of $q_i$ **only over recorded marks**. Distinct marked outcomes have orthogonal private records. On each such history, threshold interval lengths give the required probabilities of survival and first warning. Unmarked visits never consult the hidden input bit. Thus the obstruction above does not apply. The finite choice $f=1/4$ illustrates the identity. The [main result](Main.md) studies a mark probability decreasing with the horizon.

Run `python -B limit.py` in this directory with Python 3.11 or later. The [replay](limit.py) uses rational arithmetic for the witness and attaining vectors, then checks all four one-step matrix units and all sixteen two-word pairs on every flag. [Results](limit.txt).
