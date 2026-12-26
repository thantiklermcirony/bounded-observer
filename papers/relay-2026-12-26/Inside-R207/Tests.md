# When the comparison disappears

**Daniel John Murray · The Bounded Observer · R207**

[Guide](README.md) · [Interactive experiment](index.html) · [Main argument](Reconstruction.md) · [Reproduce](Checks.md)

## 1 · A solvable test of the reading rule

Consider a synthetic scalar coordinate $0\le z\le1$ with measure $dz$ and a normalized wave $g(z)=\sqrt{12}(z-1/2)$. Let the collision multiply this mode by $s=e^{i\theta}$ and leave all orthogonal modes free,

$$
 S_s=1+(s-1)|g\rangle\langle g|.
$$

This rank-one unitary example isolates a measurement problem. It is not a computation of a local quantum field theory. Take both test packets equal to $g$ and vary the integer number of cycles $n\ge1$ in $`J_n=\mathrm{sgn}\,\cos(2\pi n z)`$. The overlap is

```math
 \mu=\int g^2 J_n\,dz=\frac{3}{4n^2},\qquad
 S_s J_n g=J_n g+(s-1)\mu g .
```

To check the integral, split $z=(k+u)/n$ into periods. The constant and linear moments of the sign on $[0,1]$ vanish. Its quadratic moment is $1/16$ by integration over the three intervals cut at $1/4$ and $3/4$. Thus the comparison becomes free with norm error $|s-1|\mu$. With the test packet alone every momentum probability is independent of the phase.

Suppose the detector returns just one of $b$ equal bins. Use the known input to program a sign for each bin $i$ with mean $t_i$, returning plus with probability $(1+t_i)/2$. Define

$$
 p_i=\int_i g^2,\quad m_i=\int_i g^2 J_n,\quad
 t_i=m_i/p_i,\quad A=\sum_i m_i^2/p_i,\quad G=A-\mu^2.
$$

The mean is the conditional average of the original sign in that bin under the input density. $G$ is the variance of those averages. It measures the contrast left after coarsening for this rule. It lies in $[0,1-\mu^2]$. For one bin it vanishes. For $4n$ bins or a multiple, each sign switch is a bin edge and the upper bound is attained.

With $D$ multiplication by $t_i$ in bin $i$, the signed interference term in the [source flag experiment](Reconstruction.md) is

$$
 Z=\langle S_s g,D S_s J_n g\rangle
 =\overline s[A+(s-1)\mu^2]=\mu^2+G\overline s.
$$

Hence the two positive-bit probabilities are $(1+\Re Z)/2$ and $(1+\Im Z)/2$. The dial shows $\overline Z$ before correction. The true phase factor can be recovered as $(\overline Z-\mu^2)/G$ when $G>0$ in this model. The price is that errors are amplified by $1/G$. An incoherent mixture of the two alternatives has no cross term, so the two opposite flag branches cancel the entire signal.

## 2 · Discriminating two specified laws

For equal prior chances of the identity and $S_s$, the largest difference of positive-bit probabilities over the source phase with this fixed detector is $|Z_s-Z_1|/2$. Choose the source phase to make the difference real. The best one-bit success probability **in that experiment** is

$$
 P_{\rm correct}=\frac{1+G|\sin(\theta/2)|}{2}.
$$

The dial uses the two fixed quadrature settings. The success calculation instead chooses one setting optimized for the two known hypotheses. It is neither a universal optimum over experiments nor the confidence of a fit.

For four cycles and a phase reversal, eight bins give 52.05% success to two decimal places and sixteen give 99.89%. Changing only resolution nearly restores the full signal. At fixed bin count the integrals $m_i$ vanish as the pattern gets finer. A comparison that barely interacts can become useless to a fixed detector. The [general reason](Resolution.md) is weak convergence. The optimal settings of an actual instrument would require measured response and a bound on missed interactions.

[fringes.py](fringes.py) integrates on every joint subinterval and evolves the four incident superpositions directly. It checks 512 cycle and bin combinations at five phases and 600 two-sector unitary examples with leakage. [Output](fringes.txt).

## 3 · Separate checks of what the apparatus assumes

| Calculation | What it exercises | Where it can break |
|---|---|---|
| [Moving frames](angular.py) · [results](angular.txt) | 1,200 kinematic comparisons, angular orthogonality and a toy mass controller | A radial phase with disjoint supports gives the same momentum probabilities. Interference between angular modes changes one bin. |
| [Momentum packets](packets.py) · [results](packets.txt) | Gradients under boosts, 8,800 generic pair tests, 1,000 cluster geometries, 160 two-body controls and 160 Dalitz checks | Two particles give no transverse shift. Widen the accepted energy enough and an unmonitored third excitation survives both clicks. |
| [Angular masks](masks.py) · [results](masks.txt) | 1,496 entries of compressed masks, 192 contractions with lost outcomes, 820 angular comparisons | A single bin erases the contrast for the tested masks. Finite angular support is a separate assumption. |
| [Stationary source](source.py) · [results](source.txt) | Two synthetic interactions, a common controller, two total momenta and finite observation times | A trial frequency of 18 put a sign switch inside a test band. The calculation retains that rejection and checks 14. |
| [Fixed threshold](fixed.py) · [results](fixed.txt) | 2,080 even pairs, 10,400 threshold gains, 10,080 paired bounds and 960 four-setting comparisons | Individual high waves can be blind even with a perfect threshold. A neighboring one restores a response under [the angular assumptions](Fixed.md). |
| [Fixed probability rule](comb.py) · [results](comb.txt) | 576 four-phase tests on a 4,096-point Fourier grid, plus two slow-decay controls | Changing the scale beyond a permanent cutoff loses the matching frequency. See [the general argument](OneBit.md). |
| [Setting in momentum](slow.py) · [results](slow.txt) | 2,400 boosted events with shuffled labels and 9,600 spacelike comparisons | With uniform additive error of ±0.00001 in momentum units, the setting recovery rate for a centered input falls from 100% at 128 to 4.76% at 1024. A stationary cluster constituent breaks the tag. |
| [Resolution](resolution.py) · [results](resolution.txt) | A published diagnostic and exact rational witnesses with opposite responses at ten cycles | Marginal histograms cannot replace a response model conditional on the events used. See [the transcription](Resolution.md). |

These tests check specified identities and expose failure modes. No human, clinical or instrumental trial was run. None simulates the interacting continuum field or demonstrates that the hypothesized sources exist in nature.

## 4 · Fixed rule and loss

The [fixed rule example](comb.py) uses three sectors at each Fourier mode. A Hermitian matrix divided by four generates a unitary with mode-dependent interaction strength. The fast profile is $\exp(-(m/9)^2)$ at mode $m$. Two sectors apply the same nine-frequency rule. The third returns a fair bit. The probe begins in the first, while the test packet begins in the first or second. The program separately evolves each superposition, obtains unconditional probabilities and checks the two error terms by direct inner products. A free control verifies that omitting the known free subtraction would generate a spurious signal for the chosen same-sector test.

In the displayed cross-sector run, about 22% of the test probability lands in the unobserved sector. The absolute error at $L=32$ is about $1.32$ parts per million in amplitude units. The reader stopping at frequency 16 infers essentially zero change at the same setting, against a true amplitude change of magnitude $0.371$. The example uses exact probabilities up to numerical precision. The printed zeros are rounded.

We also deliberately replace fast decay with $1/(1+|m|)$ and put a second test component near $L=128$. Mode 127 produced an error of only $0.0022$. The first detector cosine shifts by two, so the more stringent test uses 126. The error rises to $0.0971$. These two extra settings stress a finite estimate outside its rapid-decay premise. They do not demonstrate a failed asymptotic limit for a fixed packet. The finite grid cannot test arbitrarily high frequencies.
