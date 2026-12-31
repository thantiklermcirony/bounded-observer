# When a perfect verifier conceals a missing record

**Bounded Observer R531 · Mathematical draft for review**  
[Matrix checks and finite examples](counter.py)

A verifier can ask a uniformly random question, give the correct answer on every attempt and use the minimum number of whole qubits. Can we infer from those facts that the readers had no advance information about its question?

**No.** At every word length $n\ge2$ there is a joint preparation giving perfect scores while each reader individually fails to retain the whole word. The decisive additional constraint in the R530 construction is the measurement itself. Its correct-answer operator for each word has a unique top state. We give the exact spectrum and two counterexamples that violate this uniqueness.

## The contract

The fresh word $u$ is uniform on $\mathbb F_2^n$, with $N=2^n$. Write $\chi_u(v)=(-1)^{u\cdot v}$, using binary arithmetic. During writing, the source may correlate the verifier and the three readers conditional on $u$. After writing they are isolated. There is no later access to the source, to a secret external seed or to any additional stored control. We count the verifier register in full. Its measurement must produce $v$ uniformly **for each word** and sign $y=\chi_u(v)$ without error.

Two independent fresh uniform masks $s,t$ are drawn after the delay. The readers receive $s,t,v+s+t$ respectively, only one apiece. They win if their three signs multiply to $y$. The counterexamples give the exact required joint law of $u,v,y$ and of the masks. They exploit dependence on the readers' preparation conditional on the word. They do not contradict a result requiring conditional independence or a specified trusted readout.

## 1. The trusted measurement

Split $u=(i,j)$ into two blocks with alphabet sizes $l,r$ and $lr=N$. Use basis vectors $L_a,R_b$ in mutually orthogonal lists and write

$$
\widehat L_i=l^{-1/2}\sum_a\chi_i(a)L_a,\qquad
\widehat R_j=r^{-1/2}\sum_b\chi_j(b)R_b .
$$

For $v=(a,b)$ and $y=\pm1$ use the outer products $E_{v,y}$ of

$$
f_{ab,y}=L_a/\sqrt{2r}+y R_b/\sqrt{2l}.
$$

The sum of the effects is identity because the opposite signs cancel cross terms and leave each basis projector with total weight one. On the input $\psi_u=(\widehat L_i+\widehat R_j)/\sqrt2$ the amplitude is

$$
\langle f_{ab,y},\psi_u\rangle=
\frac{\chi_i(a)+y\chi_j(b)}{2\sqrt{lr}} .
$$

Thus each correct outcome has probability $1/N$ and each wrong one zero. Put $T=l+r$, $z=(\sqrt l L_0-\sqrt r R_0)/\sqrt T$ and $P=I-|z\rangle\langle z|$. All the $\psi_u$ lie in $z^\perp$. Replacing each effect vector by $Pf_{ab,y}$ gives the same law and completes the identity **on that subspace**, of dimension $T-1$.

Define the verifier score operator

$$
S_u=\sum_v \chi_u(v)(E_{v,+}-E_{v,-}).
$$

On the full space it is exactly

$$
S_u=|\widehat L_i\rangle\langle\widehat R_j|
+|\widehat R_j\rangle\langle\widehat L_i| .
$$

Its two nonzero eigenvalues are $+1,-1$ on $\psi_u$ and $\phi_u=(\widehat L_i-\widehat R_j)/\sqrt2$ respectively. On compression, $\psi_u$ stays unchanged and $`\|P\phi_u\|^2=1-2/T`$. The nonzero eigenvalues are therefore $1$ and $-(1-2/T)$ for $T>2$, with zeros in any remaining dimensions. In either realization $S_u\le|\psi_u\rangle\langle\psi_u|$, interpreting $S_u$ on the chosen space.

For any joint preparation $\rho_u$ of verifier and readers, verifier sign error $e_u$ implies

$$
\mathrm{Tr}[(|\psi_u\rangle\langle\psi_u|\otimes I)\rho_u]\ge1-2e_u .
$$

At $e_u=0$ the verifier's marginal is pure. Positivity forces support on $\psi_u$ tensored with the readers' space, so the joint state factors conditional on $u$. This derives conditional independence for this measurement. It requires a trusted description of **all** occupied dimensions. Uncharacterized auxiliary dimensions cannot be ignored.

### Exact two-word separation

For the full measurement, distinct $u,x$ and either $\epsilon=\pm1$,

$$
\lambda_{\max}(S_u+\epsilon S_x)\le\sqrt2.
$$

If both indices differ the two operators have orthogonal supports and the maximum is one. If just one index differs, the sum couples the common character vector to a sum or difference of two orthogonal vectors. The coupling has norm $\sqrt2$. The uniform upper bound persists under compression.

For the compressed measurement the exact maximum over distinct words and signs is

$$
\boxed{\kappa_T=\frac{2+\sqrt{2(T-1)(T-2)}}{T}}
\quad (T\ge3).
$$

For disjoint indices $\psi_u$ still attains one. For a shared index let $A$ be the common character vector and $B$ the sum or difference of the other two divided by $\sqrt2$. Before compression the operator is $\sqrt2(|A\rangle\langle B|+|B\rangle\langle A|)$. For the sum, the projections of $A,B$ onto $z$ are opposite in sign with magnitudes $1/\sqrt T,\sqrt{2/T}$. For the difference, the second projection is zero. The nonzero eigenvalues after compression are among the roots of

$$
\lambda^2-\frac4T\lambda-2+\frac6T=0
\quad\text{or}\quad
\lambda^2-2+\frac2T=0,
$$

respectively. Indeed the trace is $2\sqrt2\langle PA,PB\rangle$ and the product on the two-vector span is $`-2(\|PA\|^2\|PB\|^2-|\langle PA,PB\rangle|^2)`$, with a zero root in the rank-one case. Evaluating the first polynomial at the positive root of the second gives $4(1-\sqrt{2-2/T})/T<0$. The sum case therefore gives the largest value. This is strictly below $\sqrt2$.

## 2. How to hide a sign from every proper subset of readers

Both constructions give each reader the same surrogate word $x$. They also give them local signs $\alpha,\beta,\gamma$ whose product is a chosen sign $\eta$. Draw $\alpha,\beta$ independently fair and set $\gamma=\eta\alpha\beta$. Each single share and each pair have exactly the same uniform distribution for either value of $\eta$. Only the local word and local share need to survive. A reader answering mask $s$ with share $\alpha$ reports $\alpha\chi_x(s)$, and likewise at the other sites. Their joint product is

$$
\eta\chi_x(s)\chi_x(t)\chi_x(v+s+t)=\eta\chi_x(v).
$$

The joint preparation is a classical mixture. No communication or entanglement is needed during the delay. Because the reader states can be taken diagonal in the label and share, their optimal local word recovery probabilities are exactly the classical optimal guesses from those data. Even a pair cannot learn the product sign from its shares.

## 3. Odd lengths. One bit is entirely absent locally

Let $n=2k+1\ge3$, $m=2^k$ and $u=(w,i,j)$ with $w$ a bit. The writer draws a fair bit $K$ and selects one of two orthogonal verifier sectors. In each use the full square measurement in section 1 with $l=r=m$. Its mask output is prefixed by the sector bit $K$. Prepare

$$
\frac{\widehat L_i+(-1)^{Kw}\widehat R_j}{\sqrt2}
$$

in that sector. Given $K$, the pair $(a,b)$ is uniform and the sign is $(-1)^{Kw}\chi_i(a)\chi_j(b)$. Thus $v=(K,a,b)$ is uniform for every $u$ and the sign is always correct. The two sectors cost $4m$ dimensions together, exactly the minimum $k+2$ whole qubits from R530. The first sector can also be compressed to $2m-1$ since $K=0$ there.

Give readers $x=(0,i,j)$ and shares of $\eta=(-1)^{Kw}$. Their product is always correct. Any single reader or pair knows $i,j$ but has no information about $w$. Its optimal probability of guessing the word is **one half**. The sector is part of the verifier's storage. No external register supplies $K$ after the delay.

The two words differing only at $w$ have identical score operators in sector zero. Their sum has eigenvalue two on its correct state. Thus the two-word separation fails for this alternative measurement.

## 4. Even lengths. One extra dimension breaks independence

Let $n=2k\ge2$, $m=2^k$, and start with the compressed square measurement of dimension $2m-1$. Append one orthogonal direction $e$. Choose $h=(h_L,h_R)$ with **both** halves nonzero. Use the outer products of

```math
\widetilde f_{ab,y}=P f_{ab,y}
+\mathbf1_{\{y=+1\}}\frac{\chi_h(a,b)}{m}e .
```

This really is a measurement. The additional diagonal term has sum $m^2/m^2=1$ along $e$. Cross terms vanish since the sign array $\chi_h(a,b)$ has zero sums along every row and column. The old states give exactly the old output law. The full size is $2m$ dimensions, still the minimum $k+1$ whole qubits.

For $u\ne0$ use $\psi_u$, $x=u$ and $\eta=+1$. For $u=0$ draw $\lambda=\pm1$ fairly, prepare $(\psi_0+\lambda e)/\sqrt2$, and give readers $x=h$ with shares of $\eta=\lambda$. On this branch every minus amplitude is zero. Each plus amplitude is

```math
\frac{1+\lambda\chi_h(a,b)}{\sqrt2\,m}.
```

Exactly half the masks are suppressed. The others have probability $2/m^2$, so averaging over $\lambda$ restores precisely $1/m^2$ for every mask. On the supported half, $\eta\chi_h(v)=+1$ as required. All reader trials win.

The two inputs $0,h$ give each reader and each proper pair exactly identical stored distributions. All other words are distinct. For the uniform source the optimal local recovery probability is **$1-1/N$**. For example, always interpreting the ambiguous label as $h$ attains this bound. At $\lambda=+1$ the verifier state gives only positive signs on masks with $\chi_h(v)=+1$, so it attains one for both $S_0$ and $S_h$. Their sum has largest eigenvalue two.

## Scope of the obstruction

These examples disprove sufficiency of the minimum **whole-qubit budget** and exact observed mask and sign law. They do not claim a counterexample at the minimum Hilbert dimension for every length, or for the specified R530 measurement. They do not use uncontrolled storage outside the counted systems. The two fresh auxiliary masks remain independent. The untrusted verifier's output is correlated with the readers through the joint write. Calibration of the full measurement, an independently justified separation estimate, or physical control of the write would address different assumptions.
