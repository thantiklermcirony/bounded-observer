# Nineteen calibration settings and one Bell score

**Daniel John Murray · Bounded Observer R525 · 31 December 2026 · Research draft**  
[Programme guide](README.md) · [Mark calibration](Marks.md) · [Finite probability rules](Probability.md) · [Formal scope](Kernels.md)

## The claim

Two separated readers each receive a fresh bit and report a bit. They win when their answers agree, except when both input bits are one, in which case they must disagree. We give a finite comparison experiment for which consistency of specified branch probabilities across a set of two- and three-outcome instruments fixes the mean win probability at **17/20**. This is a rational point below the optimal quantum value. The classical local ceiling under independent inputs is **3/4**.

The result assumes an implementable collection of branches, a common preparation, a herald before the questions are chosen, and a constraint on reusing the same operation in different instruments. It requires no assumption that probabilities are proportional to squared amplitudes. It does require the quadratic test for which branch lists can be used, and a specific quantum-compatible choice of marks. The general [calibration argument](Marks.md) and the Bell calculation are separate deductions. The founding law alone does not choose this experiment.

Let $q>0$ be the probability of a valid start, signalled by the herald. Let $\tau$ bound the absolute change in a **joint, unconditional** branch probability between each specified occurrence and its reference occurrence. The complete lists normalize exactly. Then

$$
\left|p_{\rm win}-\frac{17}{20}\right|\le\frac{191\tau}{20q}.
$$

Consequently local performance requires $\tau\ge2q/191$. For $q=1/4$ the first local value is **$1/382$**, about 0.262 percentage points of unconditional probability. We give a local behaviour and a set of context-dependent calibration tables that attain it. The constant is specific to these comparisons. No universal tolerance of nature is being proposed.

## 1. The specified operations

Take two two-level factors. Let $Z$ be the diagonal matrix with entries $1,-1$ and let $X$ interchange the basis vectors. Write

$$
|\phi\rangle=(|00\rangle+|11\rangle)/\sqrt2,\quad H=|\phi\rangle\langle\phi|,
\quad A_0=Z,\quad A_1=X,\quad
B_0=(3Z+4X)/5,\quad B_1=(3Z-4X)/5 .
$$

The preparation filter is $H$. Its complement signals no start. Conditional on a start, settings $x,y$ are selected independently and uniformly with no information from the source. The two projectors for the displayed bits $a,b$ are $(I+(-1)^a A_x)/2$ and $(I+(-1)^b B_y)/2$. Write $P_{ab|xy}$ for their tensor product. A complete path including preparation is $J_{ab|xy}=P_{ab|xy} H$.

The effects $J^\dagger J$ are multiples $jH/20$. Here are the **integer coefficients**, before assigning any chances.

| Settings | 00 | 01 | 10 | 11 | Losing coefficient |
|---|---:|---:|---:|---:|---:|
| 00 | 8 | 2 | 2 | 8 | 2 |
| 01 | 8 | 2 | 2 | 8 | 2 |
| 10 | 9 | 1 | 1 | 9 | 1 |
| 11 | 1 | 9 | 9 | 1 | 1 |

The columns give the two answers. [Integer checks](game.py) multiply the four-by-four projectors and preparation. [Bell.allWeights](Bell.lean) evaluates the four integer components on the Bell vector for every setting and answer. These use the same algebra. Neither step assigns frequencies to the coefficients.

## 2. Construct exactly nineteen calibration settings

For $j=1,2,4,8,16,20$ take $`R_j=\sqrt{j/20}\,H`$ and $C_j=(I-R_j^\dagger R_j)^{1/2}$. In particular $R_{20}=H$. The following are separate settings, in addition to the four pairs of local questions.

| Count | Complete list | Purpose |
|---:|---|---|
| 6 | $(R_j,C_j)$ | Fix reference probabilities $r_j,c_j$ with $r_j+c_j=1$. The start rate is $q=r_{20}$. |
| 5 | $(R_i,R_k,C_{i+k})$ | Use $(i,k)=(1,1),(2,2),(4,4),(8,8),(16,4)$. Repeated entries have distinct output flags. |
| 8 | $(J_{ab|xy},C_j)$ | One per losing branch in the table, using its losing coefficient. Compare its probability with the match recorded in the actual game. |

Each list satisfies $\sum M^\dagger M=I$. A finite implementation can map $v$ to $\sum_i M_i v\otimes |i\rangle$ and extend this isometry to a unitary on the system and an auxiliary register with a blank input. The output flags are repeatable orthogonal marks. This construction consumes control of that register. The filtered system operations need not be repeatable. The two- and three-branch calibrations can be performed together in a laboratory. The actual Bell game uses separated local readouts. Reproducing the same branch across those implementations is a substantial premise to test.

Exact reuse gives $r_i+r_k=r_{i+k}$, hence $r_2=q/10$ and $r_1=q/20$. In the loss pairs the common complement gives each loss the same weight as its reference. There are four losing branches with each coefficient spread across four settings. Their average total unconditional weight is $r_1+r_2=3q/20$. Dividing by the start rate yields $1-p_{\rm win}=3/20$.

This calculation determines the score. Further comparisons would be needed to determine all individual winning probabilities from this list alone.

## 3. Let the same mark shift

Let $a$ be the mean unconditional probability of the four individual losing branches with $j=1$, and $b$ the analogous mean for $j=2$. These refer to the game under each fixed setting, before dividing by $q$. They include the probability of the herald. There is no extra factor for drawing a setting.

In a triple, each displayed probability can depart by at most $\tau$ from its binary reference. In each loss pair, the loss can depart by $\tau$ from its game probability and the complement by $\tau$ from its binary reference. This gives

$$
|r_i+r_k-r_{i+k}|\le3\tau,\quad
|a-r_1|\le2\tau,\quad |b-r_2|\le2\tau.
$$

From the final four triples, $|10r_2-q|\le27\tau$. From the first, $|2r_1-r_2|\le3\tau$. Therefore

$$
|a+b-3q/20|
\le (4+3/2+3\cdot27/20)\tau=191\tau/20 .
$$

The score is $1-(a+b)/q$. [Lab.experiment](Lab.lean) proves strict separation under $191\tau<2q$ directly from the five triple constraints and the eight loss comparisons. [Bell.classical](Bell.lean) enumerates the deterministic local answers. Each strategy loses on at least one of the four settings because the four demanded parities have an odd sum, whereas every assigned bit enters twice. A mixture independent of the settings has the same ceiling.

## 4. A local explanation exactly at the boundary

Take $q=1/4$ and $\tau=2q/191$. Set

$$
r_2=(q+27\tau)/10,\quad r_1=(r_2+3\tau)/2,\quad
r_{2j}=2r_j-3\tau\quad(j=2,4,8),\quad r_{20}=q .
$$

Give each binary complement $1-r_j$. In every triple give each entry its reference probability minus $\tau$. The three probabilities sum to one. In a loss pair give the loss $r_j+\tau$ and the complement $1-r_j-\tau$. In the actual game require individual unconditional loss probabilities $L_j=r_j+2\tau$. All shifts are allowed and $L_1+L_2=q/4$.

For each setting pair there are exactly two complementary local deterministic strategies losing only at that pair. Give each such strategy probability $L_j/q$ for the appropriate pair. The eight weights add to one. This local game has fair one-site marginals, the desired loss probabilities and win rate $3/4$. The calibration tables can be sampled separately using their setting. This shows sharpness in the class of probability tables with the specified variation allowance. It does not assert those contextual calibration tables can all arise from the exact same quantum operations. [Exact mixture and checks](game.txt).

## 5. What a laboratory could establish

1. Select the herald, instruments, physical correspondence between marks, initial preparation, setting source and stopping rule before data collection. Specify the same start probability $q$ for the game and the reference herald. Include a possible difference explicitly in the budget if the two can drift.
2. Schedule calibration settings independently. Preserve every outcome, including the failed heralds. Keep the game choices private until the herald. Exclude signals between the two readers before replies. Isolate the setting generator from the apparatus. [Feedback](Feedback.md) shows how uniform question frequencies can hide a live dependency.
3. Estimate unconditional probabilities for the repeated marks and the win rate given a start. Report simultaneous confidence intervals or a valid analysis for the actual sampling scheme. A measured difference of zero is insufficient to establish exact reuse. Resolving a few thousandths across many cells can be expensive.
4. State the inference carefully. Checking all the reuse constraints uses the actual loss counts, so it is a joint consistency check. For a held-out prediction, freeze a transfer budget based on independent calibration and apparatus evidence before opening the game data. The table algebra cannot supply that physical budget.

The familiar Bell-game comparison appears in [Cleve, Høyer, Toner and Watrous](https://arxiv.org/abs/quant-ph/0404076). On the distinction between operational equivalence and hidden-state noncontextuality see [Spekkens](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.71.052108) and [Mazurek et al.](https://arxiv.org/abs/1505.06244). We use equality of observable probabilities for designated repeated operations, without assigning definite values to all possible measurements. The 19 settings and error boundary refer to this design. The experiment has not been run here. No historical Bell data are being presented as a test of this specific calibration.

The same quantum mechanics that supplies the operations also predicts 17/20 by the familiar trace calculation. The purpose here is to locate the extra assumptions needed to get there from finite record comparisons. This experiment alone cannot distinguish the whole programme from ordinary quantum theory.
