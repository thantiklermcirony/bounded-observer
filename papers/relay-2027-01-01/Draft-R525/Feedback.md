# A reader can halve the exponent without changing the questions' frequencies

**R525 · Feedback, capacity and two exact limits**  
[Reproduce](feedback.py) · [Numerical transcript](feedback.txt)

A reader can see a reply before asking the next question. If the record of questions still looks exactly like independent coin tosses, can this timing advantage matter?

It can. In the two-level, two-question experiment of R524, success on both can rise from $1/4$ to **at most $5/16$** with fixed gates. The earlier example attains the ceiling. The least statistical dependence needed at that maximum is **0.311278 bits**. For long runs even a single two-level receiver can attain the optimal decay exponent for live feedback. It can do so while **ignoring the commands**. A separate reader uses the replies to bias later choices. This result concerns the protocol for assessing a receiver.

## 1. A limit with live feedback

There are $k\ge 2$ possible questions at each step. For clarity, the questions are commands to display a label. Let $P_y$ be a fixed projective readout of a receiver with $n$ levels. Observe $Y_0$, then send $A_1$, read $Y_1$, and repeat through $A_T,Y_T$. Command $a$ at time $t$ selects a fixed unitary $U_{t,a}$ on the receiver, followed by projection onto the displayed label. A hit is $Y_t=A_t$. No run is discarded.

The reader chooses the next command using earlier replies, private memory and randomness. The reader and receiver may start in a joint quantum state. After the initial preparation, only the classical labels and commands cross the boundary. In particular a command can select a unitary, but cannot replace the receiver, supply a new quantum carrier or unload a hidden record. Separate receiver dynamics controlled by an unrecorded input would change the model. All reader operations, summed over their outcomes, preserve trace. The reader may know $Y_0$.

For each cell $i=(y,c)$ comprising the initial reading and the entire command string, write

$$
q_i=\Pr(i),\qquad h_i=\Pr(i,\ \text{every reply correct}),\qquad p=\sum_i h_i .
$$

**Theorem.** For arbitrary live policies under these conditions,

$$
\left(\sum_i\sqrt{h_i}\right)^2\le n,\qquad
p^2\le n\max_i q_i.
$$

Thus if all $M=k^{T+1}$ cells are equally likely, $p\le\sqrt{n/M}$. An observed excess requires $n\ge M p^2$ under the model. At certainty every occupied cell contributes, just as for prearranged commands. If the true cell law has total variation distance at most $\eta$ from uniform then $p\le\sqrt{n/M}+\eta$. No assumption that empirical frequencies equal the true law is made.

**Proof.** Define the operator for a correct sequence and its total weight starting in a display sector,

$$
K_c=P_{c_T}U_{T,c_T}\cdots P_{c_1}U_{1,c_1},\qquad
l_i=\mathrm{tr}(K_c P_y K_c^\dagger).
$$

Summing first over $y$ and then over commands in chronological order yields $\sum_i l_i=n$, since $\sum_a P_a U_{t,a}U_{t,a}^\dagger P_a=I$. This is the calibrated return sum for successful marks in R524.

Now take the actual joint state after the initial reading, keeping the initial probabilities in the unnormalized states. Run the reader against a substitute that reports every command back as a hit. Leave the receiver untouched. Let $\sigma_i$ be the unnormalized reduced receiver state when the reader generates string $c$ from initial label $y$ in this substitute experiment. Then $`r_i=\mathrm{tr}\,\sigma_i`$ is an ordinary probability law, $\sum_i r_i=1$, with $\sigma_i\preceq r_iP_y$.

On a real all-hit path the reader operations are precisely those in this substitute experiment. For a fixed such path, operations on separate factors commute. Performing all the reader operations first therefore gives

$$
h_i=\mathrm{tr}(K_c\sigma_i K_c^\dagger)\le r_i l_i .
$$

This step includes initial entanglement. It requires that the instrument at the receiver be local and that the only replies reaching the reader are the specified classical labels. Cauchy–Schwarz gives the first bound. The second follows from $h_i\le q_i$. For the total variation version, retain $\min(h_i,1/M)$ in each cell. The removed mass is at most $\eta$, and summing the retained values costs at most $\sum_i\sqrt{h_i}/\sqrt M$.

If the entire string is fixed before observing the later replies, the substitute command law equals the real one, so $r_i=q_i$. The same calculation then gives $p\le n\max_i q_i$, or the sum of the $n$ largest cell masses using $h_i\le q_i\min(l_i,1)$. Live dependence is exactly where that argument loses force.

At certainty $h_i\le r_i$ by contraction of $K_c$ and $\sum h_i=\sum r_i=1$, so $h_i=r_i=q_i$. Each occupied cell then has $l_i\ge1$ and there are at most $n$ occupied cells. Even with feedback, guaranteeing every answer on full input support requires the full capacity of R524.

### A finite equality construction

Let $n=k$ and $T=2m$. Use rank-one readout with a uniform initial label. On odd rounds apply a Fourier matrix for every command, so the next outcome is uniform from each previous displayed state. On even rounds apply identity. The reader picks a fresh fair command on each odd round. If the reply matches, repeat that command on the following round. Otherwise pick uniformly among the other $k-1$ commands. Given the initial label and all previous commands, each even command is also uniform. The odd reply is fresh and the probability of a match is $1/k$. Every pair is correct precisely when its odd round is correct. Hence

$$
p=k^{-m}=\sqrt{n/M}.
$$

This implementation uses externally scheduled alternating operations. The same positive probabilities arise using a fixed unitary on $2k$ levels that alternates two orthogonal phase sectors, applying Fourier from phase zero to one and identity from phase one to zero, starting in zero. The extra phase counts towards the receiver size. Below we remove the alternating schedule altogether at the level of the long-run exponent.

## 2. Two levels, two questions, fixed gates

For exactly two levels with both labels represented, the readout is rank one. Each command $a$ uses the same gate in both rounds. Let $x_a$ be the chance of replying $a$ from label zero given command $a$. From label one the chance is $1-x_a$ by unitarity. Both parameters can be arbitrary in $[0,1]$. The rank-one initial reading leaves no additional correlated receiver memory.

Assume the eight $(Y_0,A_1,A_2)$ cells are uniform. At a fixed prefix $(Y_0,A_1)=(y,a)$ define

- $H$ as the indicator of a first hit, with probability $u=x_a$ from zero and $u=1-x_a$ from one.
- $B$ as the indicator that the reader sends the second command with higher success chance **if the first reply was correct**. Break a tie by a fixed rule. Given the prefix, $\Pr(B=1)=1/2$.
- $\delta=\Pr(H=B=1)-u/2$ at this prefix.

The gap between the two second-command success chances is $D=|x_0-x_1|$ on a first hit, regardless of $a$. The gain in joint success within this prefix compared with a fresh coin is $D\delta$. Averaging fresh coins gives $1/4$, since summing over the two possible initial labels gives one for each first-command hit probability and summing over the two first commands gives one for each second-command hit probability from a hit state. Hence $g=p-1/4=D\bar\delta$, where the bar averages the four prefixes.

The maximum possible $\delta$ is $\min(u,1-u)/2$, achieved by giving the better command as much of the hit mass as possible. Put $m(x)=\min(x,1-x)$. Then

$$
p_{\max}(x_0,x_1)=\frac14+\frac D4\big[m(x_0)+m(x_1)\big]
\le\frac14+\frac{D(1-D)}4\le\frac5{16}.
$$

The first inequality follows by bounding the smaller $m$ candidate at the lower of the two $x$ values by that $x$, and the other by one minus the higher $x$. Taking $x_0=3/4,x_1=1/4$ is the R524 command-independent example. A real rotation that stays on the same label with probability $3/4$ produces it. Use the maximizing allocation in all four prefixes. Allowing a different gate on the second round instead gives the larger $1/2$ in section 1 with $k=2,T=2$.

### The least measured dependence

Measure feedback in this two-round protocol by the observable conditional mutual information $I(A_2;Y_1\mid Y_0,A_1)$, in bits. This quantity counts statistical dependence in the trial record. It does not specify the physical bandwidth, computation or energy of a controller.

Let $h_2$ denote binary entropy in bits, and set

$$
J(u,d)=h_2(u)-\tfrac12[h_2(u+2d)+h_2(u-2d)] .
$$

**Sharp tradeoff.** For $`0<g\le 1/16`$, the least conditional mutual information among all such devices and readers with $p=1/4+g$ is

```math
\min_{0<D<1,\ D(1-D)\ge4g} J\left(\frac{1-D}2,\frac gD\right).
```

For $g=0$ the minimum is zero. At the maximal success of $5/16$ the minimum is $h_2(1/4)-1/2=0.311278\ldots$ bits.

To see this, at a fixed prefix the recorded variables are bijective relabelings of $H,B$. The two conditional hit chances given $B$ are $u+2\delta$ and $u-2\delta$, so the information is $J(u,\delta)$. The function is jointly convex in $(u,\delta)$ because it is mutual information of a channel with fixed uniform input $B$ and conditional probabilities affine in the two parameters. This also follows by applying the log-sum inequality to the two joint laws and their products of marginals. It is unchanged by $u\mapsto1-u$ at fixed $\delta$, hence decreases as $u$ approaches $1/2$ from below. Replace each $u$ by $m(u)$ and apply Jensen's inequality. Their mean is at most $(1-D)/2$, while the mean $\delta$ is $g/D$. This proves the lower bound.

Choose $x_0=(1+D)/2$, $x_1=(1-D)/2$ and $\delta=g/D$ in every prefix. The resulting four cell masses for $(H,B)$ are nonnegative precisely when $D(1-D)\ge4g$. They give a valid policy by conditioning $B$ on the observed $H$. A command-independent rotation realizes those $x$ values. Every inequality is then an equality. The transcript gives the one-dimensional minimization at several gains.

## 3. A single fixed receiver at arbitrary length

The exponent $1/2$ in section 1 can be attained with $k$ levels, fixed gates and one policy for all lengths. We give a construction. All logarithms in this section are natural.

Choose $t\in(1/k,1)$ and $s=(1-t)/(k-1)$ satisfying

$$
-t\log t-(1-t)\log s=\tfrac12\log k .
$$

The left side decreases continuously from $\log k$ to zero. Let $G_{ia}$ equal $t$ if $i=a$ and $s$ otherwise. It is the probability of a hit from label $i$ when the command is $a$. For each $a$, one real orthogonal gate suffices. Reflect across the hyperplane orthogonal to the difference between the basis vector $e_a$ and the vector with entries $\sqrt{G_{ia}}$. This symmetric reflection has the required row. In the binary case a single rotation ignoring the command suffices. The source is allowed to observe the replies but has no access to future measurement noise.

The reader knows whether all previous replies were hits. Write $z$ for the posterior probability of that event conditional only on the initial reading and command prefix. If all have been hits the receiver is at label $i$, the most recent command, or the initial label before any command.

1. If $kzt>1$, choose a fresh uniform command.
2. Otherwise, on a surviving run choose command $a$ with probability $G_{ia}$. On a failed run use $(1/k-zG_{ia})/(1-z)$.

In either case the command law at the prefix is uniform. In case 2 the posterior updates to $z'=kzG_{ia}^2$. In case 1 it updates to $z'=zG_{ia}$. These formulae follow by dividing the joint mass of the chosen command and continued survival by $1/k$. Thus the source can track the posterior without assuming a hidden oracle.

The source uses a flag, the previous command, a probability calculation and fresh random draws. The following lower bound also works if it switches permanently to uniform selection the first time case 2 becomes unsafe after round one. In that version the posterior in case 2 can be determined from the first match status and the counts of repeats and changes. Implementing ideal real transition probabilities and storing the source's records are separate resources.

### Proof of the exponent

Retain for the lower bound only histories in which the first command differs from the initial reading and succeeds. This event has probability $(k-1)s/k$, and the posterior conditional on such an initial reading and command is $s$. Since $kts\le k/[4(k-1)]<1$, the second command is in case 2.

Write $N=T-1\ge1$, $j=\lfloor tN\rfloor$. In the next $N$ commands, take patterns with $j$ repeats and $N-j$ changes relative to the preceding command. Each repeat contributes $\log(kt^2)$ to the log posterior increment in case 2 and each change contributes $\log(ks^2)$. The total is nonpositive by the choice of $t$ and rounding down. In any cyclic class of binary patterns, start immediately after a largest partial sum. All partial sums of the rotated increments are nonpositive, including those that wrap around because the total is nonpositive. Each class has at most $N$ elements. Thus at least $\binom Nj/N$ patterns keep the posterior at most $s$ for the whole run.

Each change has $k-1$ possible commands. For each eligible command the probability of choosing it on a surviving run and obtaining a hit is $G_{ia}^2$. Adding these disjoint contributions gives

```math
p\ \ge\
\frac{(k-1)s}{k}
\frac{\binom Nj}{N}
(k-1)^{N-j}\,t^{2j}s^{2(N-j)} .
```

By Stirling's bounds at fixed $k$ this is at least $c_k T^{-3/2}k^{-T/2}$ for some $c_k>0$. Indeed the logarithm per step of the binomial and multiplicity factor tends to $-t\log t-(1-t)\log s$, and the remaining powers contribute twice its negative. Rounding $j$ changes the leading logarithm by a bounded amount. Combining with section 1,

$$
\lim_{T\to\infty}\frac{-\log p}{T\log k}=\frac12 .
$$

This establishes the optimal exponential rate. The exact finite prefactor for fixed gates at arbitrary length remains open. In particular, the example does not require a growing receiver, yet the reader's ability to use earlier replies changes the answer by an exponential factor.

## 4. How little statistical dependence can change the exponent?

Keep the rank-one receiver of section 3. Count the total observable dependence of later commands on earlier replies in bits,

$$
\mathcal I_T=\sum_{j=0}^{T-1} I(A_{j+1};Y_1,\ldots,Y_j\mid Y_0,A_1,\ldots,A_j).
$$

Compare the joint record law with an experiment using fresh uniform commands and the same receiver and launch. The ratio of the two path probabilities cancels all receiver factors because a rank-one reading fixes the receiver state. The remaining factors are the reader's conditional command probabilities divided by $1/k$. Taking the expected base-two logarithm gives exactly $\mathcal I_T$, since the observed command distribution conditional on the initial label and earlier commands is uniform. The fresh protocol has all-hit probability $k^{-T}$ by summing the columns of $G$ starting with the initial label. Grouping paths by survival via the log-sum inequality gives the finite lower bound

$$
\mathcal I_T\ge D_{\rm bin,2}(p\Vert k^{-T}),
$$

where the divergence uses base two. For a receiver with hidden memory initially correlated with the reader the cancellation needs a separate argument.

**Nevertheless for every $\varepsilon>0$ one fixed policy attains exponent $1/2$ with $\mathcal I_T<\varepsilon$ for every horizon.** Choose an integer $m$ large enough that $k^{-m/2}\le1/2$. Use fresh commands for the first $m$ rounds, then apply section 3 to the posterior of survival from the very beginning. At each later prefix the only information used from the replies, given the initial display and command prefix, is the one bit saying whether every answer so far was correct. By conditional entropy and concavity its information contribution is at most $h_2(p_j)$ where $p_j$ is the probability of surviving $j$ rounds. Section 1 applies at every prefix length, so

$$
\mathcal I_T\le\sum_{j=m}^\infty h_2(k^{-j/2}).
$$

The series converges by comparison with $\sum_j (1+j)k^{-j/2}$. Choose $m$ to make its tail smaller than $\varepsilon$. The event of $m$ successive changes of command relative to the preceding label or command, all correct, has positive probability $[(k-1)s/k]^m$. At such prefixes the posterior is $s^m$, safely in case 2. The same cyclic counting proof now works with $N=T-m$, replacing the first-step factor by this positive constant. For fixed $m$ it leaves the exponent unchanged.

This gain concerns the relative scale of a rare event. The probability of the event still tends to zero, and the prefactor can be very small. An actual reader must continue receiving and checking replies to detect survival. A small value of $\mathcal I_T$ does not imply a free signal path, a small physical memory or a large absolute change in success.

## 5. A finite test of the distinction

Run one arm with the reader connected, keeping the complete replies and choices. Run a second arm with the initial display and planned question string prepared independently of subsequent replies according to the same cell distribution. Preserve the recorder settings and gate schedule. In the binary rotation example the all-correct chances are $5/16$ and $1/4$ even though the observed frequencies of the initial label and both commands match exactly in the model. A comparison requires controls for drift, unintended memory, timing, discarded runs and sampling uncertainty. Estimating all cell probabilities can itself be expensive for long records.

The reader can improve the apparent accuracy of a device without changing its action. In a larger physical account, the reader, its memory and what it sees must be included. The bound counts the receiver alone. No claim about the physical origin of the command source, a preferred time direction or a unique dynamics follows from these calculations.

### Context and checks

Causal conditioning is standard in feedback channel theory, for example in [Permuter, Weissman and Goldsmith](https://arxiv.org/abs/cs/0608070). The use of temporal records to constrain the dimension of hidden physical resources is studied by [Vieira et al.](https://arxiv.org/abs/2305.19175). Here the question concerns the probability of a complete sequence of correct replies under a prescribed distribution of the questions themselves. We make no priority claim.

The accompanying script checks the binary endpoints on a rational grid, constructs policies on the information curve, propagates bipartite quantum examples with local adaptive measurements, enumerates the alternating construction and tests the fixed receiver policy. The asymptotic argument and optimality proofs are on paper. All numerical inputs are synthetic.
