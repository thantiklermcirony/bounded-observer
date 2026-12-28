# The curve requires entanglement but cannot say where it sits

**Daniel John Murray · Bounded Observer · R343 · Conditional result in a 120-spin model**

[Guide](README.md) · [Source data](../Inside-R341/Sources.md) · [Replay](depth.py) · [Bounds](depth.txt) · [Formal coverage](Checks.md)

Give the observer two banks of spins and count both. Allow a fixed correlated preparation. For the same [122 printed means](../Inside-R341/Bao60.csv) with the same three-bar tolerance, the exact minimum falls from [4,138](Relative.md) to **120 spins**. At that smallest size three statements hold together.

* The input entanglement depth must reach **60**, and 60 suffices.
* Across the signal–reference division, **either the state or the yes effect must be nonseparable**. This is a different partition question from depth.
* Two designs give **identical probabilities for every angle**, with opposite answers to where the nonseparability resides. One extra observation separates them. A [four-launch test](Locate.md) applies beyond this particular pair.

The results concern ideal reproductions of a curve. They do not diagnose the processor that generated the published data. On the connection between Fourier orders and entanglement see [Gärttner, Hauke and Rey](https://arxiv.org/abs/1706.01616). Here we study the highest Fourier coefficient of a binary probability. We allow the effect to differ from the prepared state.

## 1. Count the carriers of the angle

Take a fixed state $\rho$ on $a$ signal and $b$ reference two-level spins. Let $H_S,H_R$ count ones in their respective computational bases. The sole angle action is one simultaneous application of $e^{i\phi H_S}$. A fixed binary yes effect $0\le E\le I$ commutes with $H_S+H_R$. Thus

$$
p(\phi)=\mathrm{tr}\big(E e^{i\phi H_S}\rho e^{-i\phi H_S}\big)
       =\sum_j c_j e^{ij\phi}.
$$

There is no additional memory correlated with the input, no supplied angle label, no selection of outcomes and no repeated call. An initially independent reading apparatus can be included in the effect. If only common-rotation invariance of probabilities is assumed at every angle, one may average the effect over common rotations. This preserves separability of a separable effect. The cost of building a general state or readout lies outside the spin count.

A contributing matrix element changes signal count by $j$ and reference count by $-j$. Thus the degree is at most $\min(a,b)$. The [degree certificate](../Inside-R341/cert.txt) rules out a degree below 60. At total size 120 both banks have 60. Only one pair contributes at order 60, the strings $A=(1^{60},0^{60})$ and $B=(0^{60},1^{60})$. Consequently

$$
c_{60}=E_{BA}\rho_{AB},\qquad |c_{60}|\ge0.06541990.
$$

The lower bound comes from the [R342 weighted interval proof](../Inside-R342/margin.py), applied afresh to the printed rows. It holds for every bounded probability fit of degree at most 60. A larger source may have higher orders and needs a different argument.

## 2. How large a group must be entangled?

Depth at most $k$ means a mixture of products over disjoint groups of at most $k$ spins. Partitions may change across the mixture. Between distinct basis states a density matrix entry has modulus at most half the sum of its two diagonal entries and hence at most $1/2$. Apply the same pair inequality to both $E$ and $I-E$ and add to obtain $|E_{BA}|\le1/2$.

The two strings differ in every spin. For a product over $g$ nonempty groups the density entry factorizes into $g$ distinct-string entries. Convexity gives

$$
|c_{60}|\le2^{-1-\lceil120/k\rceil}.
$$

At most 59 spins per group requires at least three groups. The ceiling $1/16=0.0625$ falls below the certified floor. [Depth.lean](Depth.lean) checks the entry inequalities, group count, product bound and finite mixture. The order-to-entry identification is a paper step.

Even if an unrestricted component of weight $w$ is added to a depth-59 mixture, $|c_{60}|\le(1-w)/16+w/4$. Thus any such decomposition needs at least 1.55% unrestricted weight. This bound does not count entangled trials in the experiment.

## 3. A test that does not assign entanglement to the wrong side

Separability across the banks means a sum of positive products on signal and reference. Transposing only the reference preserves positivity of any such sum. This necessary condition is the [Peres criterion](https://arxiv.org/abs/quant-ph/9604005). It applies to unnormalized positive effects too.

Write $O$ for the vacuum and $F$ for all ones. For $M=\rho$ or $E$, positivity gives $|M_{AB}|^2\le M_{AA}M_{BB}$. If its partial transpose is positive, the same entry moves to the $O,F$ pair and gives $|M_{AB}|^2\le M_{OO}M_{FF}$. Write $d_X=E_{XX}\rho_{XX}$. If **both** partial transposes are positive then

$$
2|c_{60}|\le d_A+d_B,\qquad 2|c_{60}|\le d_O+d_F .
$$

The curve mean $c_0$ is the sum of traces of products of positive compressions at equal signal and reference counts. Indeed phase averaging enforces equal signal counts and $E$ already enforces equal totals. Each of the four extreme count pairs is one-dimensional, and each remaining trace is nonnegative. Hence

$$
4|c_{60}|\le d_A+d_B+d_O+d_F\le c_0.
$$

But the mean of any degree-60 response equals its mean on an exact 122-point uniform grid. The printed angles differ from the grid by less than $10^{-12}$. An angular change $\Delta$ changes the signal unitary by at most $60|\Delta|$ in operator norm and the probability by at most $120|\Delta|$. The [upper envelope of the means](depth.txt) therefore gives $c_0\le0.20191930$. In contrast $4|c_{60}|\ge0.26167960$. Thus at least one partial transpose fails positivity already in the indicated extreme subspace. The argument above is on paper.

**A separate check for separable operators.** If both state and effect split into positive products, average over the unknown joint rotation. Expanding the two sums gives a sum of averages of $f_i(\phi+\theta)g_i(\theta)$, with each factor a nonnegative one-bank response of degree at most 60. Write their means as $x_i,y_i$ and top coefficients as $a_i,b_i$. Averaging each separately over 60 equally spaced shifts leaves only the mean and orders $\pm60$. Positivity at every starting phase gives $2|a_i|\le x_i$ and $2|b_i|\le y_i$. Integrating the product yields $c_{60}=\sum_i a_i\overline{b_i}$ and $c_0=\sum_i x_i y_i$. [Banks.lean](Banks.lean) checks the phase inequality from these reduced responses, the sum bound and the numerical contradiction. It takes the Fourier reduction and certified limits as inputs.

## 4. One polynomial with two different physical realizations

An exploratory linear search over frequencies followed by decimal rounding gave a short solution. Put $d=0.188280799$ and

$$
p(\phi)=d+\sum_j(a_j\cos(j\phi)+b_j\sin(j\phi)),\qquad
a_j+i b_j=r_j e^{i\delta_j}.
$$

| $j$ | $10^9a_j$ | $10^9b_j$ |
|---:|---:|---:|
| 1 | −6204620 | 1704797 |
| 2 | −5928668 | 2032663 |
| 58 | −2470368 | −4242370 |
| 60 | 145215322 | 30792316 |

[Integer interval arithmetic](depth.py) verifies all 122 rows within **2.91162761** bars and $R=\sum_j r_j<0.16605535$. In particular $`R<d`$ and $d+3R<1$. Both implementations use positive mixtures. The reader is fixed, with no access to the random mixture label.

### Design I. A state separable between banks

In each bank let $0$ denote the vacuum string and $J$ the string with its first $j$ bits set. With probability $4r_j$ prepare a product between banks, each in $(|0\rangle+|J\rangle)/\sqrt2$. Each factor uses at most 60 entangled spins. With probability $d-R$ prepare a basis state with five signal excitations and a blank reference. Otherwise prepare the joint vacuum.

The yes projector includes that specific five-excitation state and the four mutually orthogonal vectors

$$
(|0,J\rangle+e^{i\delta_j}|J,0\rangle)/\sqrt2 .
$$

Each has definite total count. The unwanted $|J,J\rangle$ terms have both banks occupied and are orthogonal even where counts coincide. The conditional yes probability on component $j$ is $(1+\cos(j\phi-\delta_j))/4$. Mixing gives exactly the stated polynomial. Together with section 2 this proves that depth 60 suffices and is minimal.

One may average the input over common rotations first. This preserves the curve, the depth bound and separability across banks, while each bank alone becomes a diagonal mixture of basis strings. The two banks still share correlations. By section 3 this design requires a nonseparable yes effect.

### Design II. A measurement separable between banks

In each bank choose four disjoint pairs of basis strings $L_j,H_j$ with count differences $j$. For $j=1,2,58$ use three different one-excitation strings as the low strings and distinct strings with $2,3,59$ excitations as the high strings. For $j=60$ use vacuum and all ones. Reserve two additional basis strings with five and six excitations as constant markers.

With probability $2r_j$ prepare $(|H_j,L_j\rangle+|L_j,H_j\rangle)/\sqrt2$. With probability $d-R$ prepare the five-excitation marker in each bank. Otherwise use the six-excitation markers. Each input has a definite total count.

Locally project onto these disjoint two-dimensional spaces or markers. Accept paired five-excitation markers, reject other mismatches, and on matching pair $j$ compare local signs. Choose $\lambda$ uniformly in $`\{1,i,-1,-i\}`$. Measure the signal in the basis $(|L_j\rangle\pm\lambda e^{i\delta_j}|H_j\rangle)/\sqrt2$ and the reference in $(|L_j\rangle\pm\lambda|H_j\rangle)/\sqrt2$. Accept equal signs. For every draw and pair this uses local operations and classical comparison, so both averaged effects are separable. Summing the signs and averaging $\lambda$ removes terms between different total counts. The resulting effect is invariant. The construction allows a joint apparatus implementing that fixed effect. Establishing physically separate laboratories with aligned controls is a further task.

On the occupied pair the conditional probability is $(1+\cos(j\phi-\delta_j))/2$. This gives the **same** polynomial on the whole circle. Section 3 now forces the input state to be nonseparable between banks. This second construction makes no claim of minimal entanglement depth.

### Which extra question could an observer ask?

Take a separate launch and test for zero excitations in both banks before the readout. This projection is invariant and uses only local count tests. Design I gives

$$
\Pr(O)=1-d-3R+\sum_j 4r_j/4=1-d-2R>0.4796 .
$$

Design II gives **zero**. Every additional point on the original phase curve leaves the designs indistinguishable. One different measurement would separate their predicted distributions. No such intervention has been performed here. It requires trusted access to both banks. A result on a different implementation need not match either probability.

## 5. What the result leaves open

Equation by equation, the two models respect the same symmetry and use the same spin count, response and tolerance. An observer restricted to one record can still prove that some nonseparability across the banks is necessary while being unable to locate it in the physical process. A theory that explains such an observer must also explain access to the additional record.

The raw input, measurement and preparation assumptions matter. Changing the encoding, adding correlated memory, allowing more passes, admitting leaks or correcting the reported probabilities can invalidate this inference. The bound belongs to these explicitly defined models. It is neither an entanglement certification of the original hardware nor evidence for a modification of quantum theory.
