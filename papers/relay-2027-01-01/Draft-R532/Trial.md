# What connects a shared answer to its source?

**Bounded Observer R532 · Two different experiments to try**   
[Exact computations and mask list](trial.txt) · [Reproduce](trial.py) · [Arithmetic proofs](Timing.lean)

## 1. A small change to the original protocol

In [Hidden](Hidden.md) the verifier selects a coordinate, and the readers always get that answer right. In the even construction write $X=U+K$. The flip $K$ is uniform over zero and the two disjoint lists of nonempty changes inside one half. The branch that chooses which half to protect is correlated with $K$. The index $I$ always samples the protected half. The hidden input $U$ is uniform and independent of these choices. Consequently $X$ is uniform independent of the branch and $I$, and the verifier sign is always $(-1)^{X_I}$. **With the source label withheld, all the original question and answer distributions in this construction agree with a faithful uniform shared word.** The equality includes the bypass tests. It does not extend to the joint law of the source and the bypass answers.

Keep an independent reference instead. In a separate challenge draw a uniform coordinate $J$ concealed from all four devices until commitment. Keep $U_J$ privately. Ask a reader $J$ and its partners zero using the same ports and compare the product with $(-1)^{U_J}$. Neither the reader nor the later analysis gets to drop a trial. The decision to challenge must not change the preparation. A trusted source can choose $J$ during writing and keep only $(J,U_J)$ if no information about $J$ leaks into the preparation conditional on $U$. Otherwise keep the entire word and select after commitment.

At $n=2m$ exactly $2^{m-1}$ allowed flips change each coordinate. In sixteen bits the two noiseless predictions are therefore

| Strategy | Original losses | Independent bit losses |
| --- | ---: | ---: |
| Faithful classical copies | 0 | 0 |
| Extremizer in Hidden, §4 | 0 | $128/511$ |

In sixteen independent repetitions this **specific** rival avoids detection with probability $(383/511)^{16}=0.0099185$ approximately. That calculation is not a bound against all rivals. With perfect bypass agreement and the resulting common word, the independent bit error is $`\mathbb E\,d_H(X,U)/n`$, so the probability of any discrepancy is at most $n$ times that error. The proof uses the exact local character responses on the occupied sectors from Hidden, §2. At nonzero bypass error use [Triangle](Triangle.md) with an independent trusted checker which stores $(J,U_J)$ and selects the challenge.

One in 511 is the extreme **average optimal** guessing probability. No uniform bound of 511 on the cardinality of every individual posterior follows. In the two-group construction use groups of sizes fifteen and one, sampling a group in proportion to its size. When sampling the long group copy its true bits and append one. When sampling the singleton write fifteen zeros and the correct last bit. Readers always hold the same displayed word. The all-zero display occurs with probability $1/32$ and leaves 32,768 equally likely inputs. Other outcomes compensate.

## 2. A stronger test with a compressed reference

Use [Late](Late.md), now with fresh uniform $U$. A trusted source computes and privately retains only $(J,T)$ where $J\sim\pi$ and $T=\chi_U(v_J)$. As above, the setting must be independent of the entire prepared apparatus conditional on $U$, and also independent of $U$. One may equivalently choose the setting after commitment if a source copy survives. The readers receive the three masks at offset zero, the verifier receives only $J$, and the reference sign is never revealed before answers. The preparation can be any function of $U$ in the stipulated model. Scores are

* $q=\Pr(ABC\ne T)$ for the product of reader signs.
* $e=\Pr(V\ne T)$ for the verifier sign.
* $p=\Pr(ABC\ne T\ \text{or}\ V\ne T)$ for a failed trial.

These are population quantities. The source and scorer must be trustworthy. A source that supplies a different input to the laboratory and its own reference invalidates the interpretation.

**Claim.** There are fixed local word measurements before questions such that the probability $G_U$ that **all four recover the input** obeys

$$
\boxed{\delta(1-G_U)\le2p.}
$$

The three readers alone have failure at most $2q/\delta$. In particular this latter guarantee needs no verifier. The reference costs $`2|\{j\}|`$ classical states, 128 for the 64 masks. This counts the retained audit pair only. A random source, a way to form the parity, the three masked challenges, isolation and a scoring controller still have to exist.

**Proof.** Use the three-site effects of Late, §2–3 on the marginal conditional on each $u$. In the auxiliary distribution $(x,b)$ the weight that lands on $(u,+)$ is $H_u$. Write $r_u$ for its total mass. By character orthogonality the product score against $T$ is precisely the average of $b\chi_{x+u}(v_J)$ in this subdistribution. Missing mass contributes zero bias. Thus

$$
q_u\ge(1-r_u)/2+\delta(r_u-H_u)\ge\delta(1-H_u).
$$

Keep the effect $L_u=(D_u+K_u)/2$, of mean $H_u$, and its square. It obeys $0\le L_u^2\le L_u$ and $L_u^2\le D_u^2$ by diagonalizing $K_u$. Its squared mean in the sense $\langle L_u^2\rangle_u$ is at least $H_u^2$. Write $`r_*=\mathbb E_u\langle L_u^2\rangle_u`$. Consequently $`\delta(1-r_*)\le2q`$ and the actual three-reader recovery probability is at least $`r_*`$. The actual reader measurements are independent of the input.

There is a useful saving for the fourth site. Conditional on $u,j$, averaging over the two random masks gives the actual reader success effect for the product test,

$
R_{uj}=\frac{1+\chi_u(v_j)\sum_x\chi_x(v_j)K_x}{2}.
$

It is a sum of the virtual effects for all correct signed answers plus half the missing effect $(1-\sum D_x)/2$. Therefore $R_{uj}\ge L_u\ge L_u^2$ **for every question**. Put $B_{uj}=(1-\chi_u(v_j)Z_j)/2$ for the verifier error effect. No independence between the readers and the verifier is needed. The exact joint error decomposes as

$
p=q+\mathbb E_{u,j}\langle R_{uj}\otimes B_{uj}\rangle_u
\ge q+e_*,\qquad e_*=\mathbb E_{u,j}\langle L_u^2\otimes B_{uj}\rangle_u.
$

Form the verifier subensemble indexed by $u$ by applying the effects $L_u^2$ in the analysis, including the input probabilities. Its mass is $`r_*`$. For positive mass normalize, apply the square-root decoder of Late, §3 using just the unsigned codewords, then restore the mass. Their distance is at least $\delta$. The unnormalized decoding failure $f$ obeys

$
2\delta f r_*\le r_*^2-(r_*-2e_*)^2,\qquad \delta f\le2e_*.
$

For zero mass take $f=0$. Use that decoder with the actual readers, whose success effects $D_u^2$ dominate $L_u^2$. Joint success is at least $`r_*-f`$, proving $`\delta(1-G_U)\le2q+2e_*\le2p`$. There is no physical filtering or postselection. Each measurement is fixed before learning the input. The subensemble isolates the contribution which has to be charged only when the readers would pass.

Applying the decoder separately to the full input ensemble gives verifier success $g$ with $2\delta(1-g)\le1-(1-2e)^2$.

For uniform inputs and verifier dimension $D$, $g\le D/N$ since each density is at most identity and the decoding effects have total trace $D$. Therefore for $D\le N$,

$$
e\ge\frac{1-\sqrt{1-2\delta(1-D/N)}}2.
$$

At $n=16$ the inherited 64 masks of R531 have signed distance $11/32$ by exhaustive evaluation. An 18-dimensional verifier that could sample its own correct coordinate every time must now lose at least **22.04%** when asked for these parities of the fresh word. The interfaces differ. This lower bound applies to any implementation of the second interface with that retained size. It is not claimed tight. At joint loss 0.004, the guaranteed four-way recovery is at least $1343/1375$, about 97.67%, if no size cap is imposed.

## 3. Proposed decision rule before collecting data

Prespecify one design. For the 64 masks fix 1,758 rounds and allow at most five joint losses. If the assumptions hold, the probability of meeting that threshold **and** having mean conditional optimal joint failure at least 5% is at most 1%. Alternatively fix 534 rounds with zero losses allowed. Do not choose between these plans after seeing data. Score missing answers as failures. The analysis requires that the modeled loss bounds include any missing responses, for instance through local default signs and a separate failure flag.

Let $\mathcal F_{i-1}$ be the past. With conditional loss $p_i$ and indicator $L_i$, each factor $3^{-L_i}/(1-2p_i/3)$ has conditional expectation one. If the average conditional failure of optimal recovery is at least 5%, the average $p_i$ is at least $p_0=(11/32)(0.05)/2=11/1280$. On the stated event the product is at least $3^{-5}(1-2p_0/3)^{-1758}$ by arithmetic–geometric mean. Markov gives the advertised probability. For zero losses take factors $(1-L_i)/(1-p_i)$, defined as zero at $p_i=1$, and use $(1-p_0)^{534}$. Both inequalities are checked as rational comparisons. The per-history decoders can vary if the devices change. A single stable decoder across future trials requires a stability promise or access to the relevant history.

No trials have been performed. These designs can distinguish mechanisms under controlled interventions. They cannot identify a unique physical origin of the record or verify the independence of a source from its own transcript.
