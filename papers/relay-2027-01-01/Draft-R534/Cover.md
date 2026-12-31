# How much advance coordination buys a perfect run

**Bounded Observer R534 · Exact finite calculation for review**  
[Integer recurrence, independent enumeration and constructions](cover.py)

In the four-input, two-probe game of R533, each trial has a classical one-bit ceiling of $3/4$ under independent questions. A bank of questions can look exactly uniform and still be correlated with the players' initial state. How powerful can a bounded correlation be?

**One shared bit can guarantee a perfect single trial. Two shared bits can guarantee three perfect trials in succession. They cannot guarantee four.** The sharp four-trial probability with two shared bits is $29/32$, even though the ordinary union bound gives one. Allowing one pre-probe decline and no misses has exactly the same value as doubling the number of available initial states.

## 1. What is being counted

There are $L$ trials. Each bank consists of $L$ pairs $(x,j)$, where $x$ is a two-bit target and $`j\in\{0,1\}`$ is the requested bit. **Every complete bank has marginal probability $8^{-L}$.** Both the rows and probes belong to this bank. A common classical label taking at most $D$ values may depend arbitrarily on the entire bank, including future probes. Neither player gets any other advance information about it. A private or shared random tape independent of the joint label and bank is harmless. Any further correlated information used by the players must be included in the label.

On each trial the writer sees only the current row in addition to the label and past history. The writer declines or sends one bit before the probe is disclosed. The responder gets the message and probe and tries to return $x_j$. No other current route is available. The past rows and probes may be revealed to both sides between trials. Strategies can change after every prefix. A decline earns half a point, a hit one and a miss zero. A *perfect* run earns $L$ points.

The unrestricted dependence of the label on the bank is an upper envelope for a common cause. It can be realized by drawing the bank uniformly and computing a label, or by drawing a label with its induced probabilities and drawing the bank conditionally. No uniform-label assumption is used. Requiring a physically fresh probe independent even of the label, limiting the players' access to prior trials or bounding their working memory throughout the run changes the problem.

For each fixed random tape and label there is a deterministic strategy tree. For any bank the conditional success is at most the indicator that **some** tree succeeds. Conversely the label can select any succeeding tree, using a default on uncovered banks. Averaging over independent tapes cannot increase the maximum. We therefore have an exact covering problem on the $8^L$ banks. The counting proof never substitutes a uniform conditional distribution on a branch given the selected label.

## 2. Sharp recurrence for every length

Let $f_t(d)$ be the maximum covered fraction with $d$ labels and $t$ trials remaining, including $f_t(0)=0$. For a function on the nonnegative integers let $\bar f$ denote its piecewise linear interpolation. Then

```math
\boxed{f_0(d)=\mathbf1_{\{d>0\}},\qquad
f_t(d)=\bar f_{t-1}(3d/4).}
```

**Upper bound.** One deterministic strategy offers at most two answer strings, one for each message. At most two rows can hit both probes. Every other row can hit at most one. Thus at most six of eight children retain that strategy as a candidate for a perfect run, even allowing declines. Across $d$ strategies the numbers $d_z$ of surviving labels at the eight children obey $\sum_z d_z\le6d$. On each child the covered fraction of suffixes is bounded by the corresponding optimum. The interpolation of $f_0$ is nondecreasing and concave. Assuming this property one step earlier, Jensen gives

$$
\frac18\sum_z f_{t-1}(d_z)\le\bar f_{t-1}(3d/4).
$$

Sampling the right-hand side at integer $d$ and interpolating preserves both properties because successive increments are nonnegative and nonincreasing.

**Attainment.** Four strategies partition the eight cells into four disjoint missed pairs. Choose a coordinate $k$ to guess, guess it at a fixed bit value and transmit the other coordinate. The two cells missed by this strategy are exactly $j=k$ and $x_k$ opposite to the guess. At each prefix split the surviving labels as evenly as possible among these four strategies. The child counts are the two nearest integers bracketing $3d/4$, with mean precisely $3d/4$. This attains the interpolation bound. Both players can compute the new list of surviving labels from the disclosed past rows and probes. Continue recursively. This proves the formula, including concavity by induction.

For $1\le D\le4$ use distinct fixed strategies from that partition on **every** trial. No feedback is needed. Intersections for $k$ such strategies have fraction $(1-k/4)^L$, so inclusion–exclusion gives for $L\ge1$

$$
f_L(D)=\sum_{k=1}^D(-1)^{k+1}{D\choose k}(1-k/4)^L .
$$

Indeed an initial unused list of at most four distinct types remains distinct on every surviving subset, so this fixed construction still balances at each step. In particular $f_L(2)=2(3/4)^L-(1/2)^L$ and $f_L(4)=4(3/4)^L-6(1/2)^L+4(1/4)^L$.

| Trials | Labels | Capped union bound | Exact maximum |
| ---: | ---: | ---: | ---: |
| 2 | 2 | 1 | $7/8$ |
| 3 | 2 | $27/32$ | $23/32$ |
| 4 | 4 | 1 | $29/32$ |
| 5 | 4 | $243/256$ | $49/64$ |

The smallest number of labels covering *every* bank satisfies $d_0=1$, $d_t=\lceil4d_{t-1}/3\rceil$, since both neighboring values contributing positive interpolation weight must be one. Four trials need six labels. Sixteen require **206 labels**, hence eight whole bits. Volume alone gives $\lceil(4/3)^{16}\rceil=100$ labels. The ratio $d_t/(4/3)^t$ converges because each rounding increment is nonnegative and at most $(3/4)^t$ after rescaling. At length 60 it is about 2.076396, with remaining increase bounded by $3(3/4)^{60}$.

## 3. One allowed decline exactly doubles the label count

Suppose $d_0'$ surviving labels can tolerate no loss, and $d_1'$ may still decline once. A miss always fails. Give the labels weights one and two respectively. Their optimum is

$$
\boxed{f_t(d_0'+2d_1').}
$$

For weight one the previous bound applies. A label of weight two contributes two to a child after a hit, one after a decline, zero after a miss. The best two rows contribute at most four each across their two probes. Other rows contribute at most two each, giving at most twelve across all eight children. Thus total weight survives at average rate at most $3/4$. Jensen as before proves the upper bound by induction.

For attainment use a different partition, into the four equally sized classes $(p,j)$ where $p=x_0\mathbin{\mathrm{xor}}x_1$ and $j$ is the probe. Cycle through $(0,0),(0,1),(1,0),(1,1)$. Allocate two consecutive positions per weight-two label **first**, then one position per weight-one label. Each double receives both probes of one parity. This gives nearly equal numbers of assigned positions in the four classes.

* A single assigned $(p,j)$ offers the two strings of parity $1-p$. Send the exact string whenever possible. On parity $p$ send the string with bit $j$ toggled. This choice uses only the preassigned index, before seeing the actual probe. A loss occurs exactly on the assigned class.
* A double assigned parity $p$ offers the two strings of the other parity. Send the exact string on that other parity and decline on parity $p$. The label loses one unit of weight on each assigned class.

The one-bit message identifies a member of the offered pair. The surviving weight at each child equals total weight minus the number of positions assigned to its class. This attains the interpolation exactly. In particular, starting with $D$ labels and a budget of one decline gives $f_L(2D)$. At six trials and four labels this is $241/256$, versus $317/512$ with no decline.

## 4. Other acceptance thresholds

For at least a specified total credit, measure the remaining loss allowance in half-point units. Each label has an integer budget. Enumerate its eight-entry penalty vector $a$ over possible next cells, with penalties zero for a hit, one for a decline and two for a miss. It suffices to use two distinct answer strings. Exact matches dominate other actions on their rows. On any remaining row either decline or commit to a string one bit away, since missing both probes is dominated. This leaves 34 possible vectors.

Write $V_t(b)$ for the maximum number of covered suffixes, with $b$ a list of surviving budgets. Return zero on an empty list and one at $t=0$ with a nonempty list. For each label $\ell$ choose a vector $a_\ell$ from the 34. Then

```math
V_t(b)=\max_{(a_\ell)}\sum_{z=1}^8
V_{t-1}\big((b_\ell-a_{\ell,z})_{\ell:\ b_\ell\ge a_{\ell,z}}\big).
```

Every strategy has such a first action up to domination, and each child can implement its own optimizing continuation using the public past. The exact fraction is $V_t(b)/8^t$. The script also checks domination against all $16\cdot3^4$ deterministic one-step policies. Common flips of the target bits and swapping their two coordinates only permute the children, so one representative for the first label suffices. This enumeration is intended for small budgets and label counts.

Doubling again for a second half-point is invalid. With one label and one whole point of permitted loss, the three-trial optimum is $15/16$, below the perfect-run optimum one with four labels. At eight trials it is $405/1024$, **above** the corresponding four-label value $3089/8192$. A single miss can now be tolerated, changing the counting argument.

These are finite classical bounds for the stated information flow. They neither infer the size of an actual common cause from a transcript nor upper-bound arbitrary quantum side information.
