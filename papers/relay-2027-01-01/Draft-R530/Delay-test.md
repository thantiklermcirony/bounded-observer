# A fresh word held across a delay

**Prospective test · 1,200 attempts · Three isolated readers · No experimental data**

Can all three recover the same newly chosen word after its source is gone? Each reader returns just one sign. The test permits arbitrary changes between attempts, including recall of previous words.

## Fixed protocol

1. Before collecting data fix the word length $n$ (for example three bits), delay, physical boundaries, scoring convention and attempt count. After the preceding history and initial preparation, independently draw a uniform word $U$ from $N=2^n$ possibilities. The source may now encode it into **any** joint finite quantum state of the readers.
2. Cut off the source and isolate the readers for the specified delay through answer commitment. Count all locally accessible memory, controls and shared resources. Draw independent uniform masks $s,t,r$ only after the delay, independently of the word, devices and past. Each reader receives only its own mask. No other signals may enter.
3. Write $\chi_u(s)=(-1)^{u\cdot s}$ with binary arithmetic. Win if the product of the three signs equals $\chi_U(s+t+r)$. Score every attempt, using a fixed local replacement sign for missing answers. Do not abort a difficult batch or choose a delay after seeing results.
4. **Pass with at most five losses in 1,200 attempts.** The null includes any strategy whose mean conditional probability of simultaneously recovering the full word at all three sites is at most 95%, even with the best local readouts. This is an average along the actual histories. The probability of passing **and** having that low average is below 1%.

## One joint decoder

Condition on the history before the fresh draw. Let $\rho_u$ be the joint state after the delay conditional on word $u$. The actual local answer observables $A_s,B_t,C_r$ are Hermitian contractions. Their dependence on stored information is included in the local systems. The same mask operations apply across words. Define $a_u=N^{-1}\sum_s\chi_u(s)A_s$ and similarly $b_u,c_u$. Independence gives the conditional bias

$$
w=2\Pr(\mathrm{win})-1=\mathbb E_u\mathrm{Tr}(\rho_u a_u b_u c_u).
$$

Character orthogonality gives $\sum_u a_u^2=N^{-1}\sum_s A_s^2\le I$. The squared coefficients define local effects. Assign the leftover effect to a fixed word to complete a measurement at each site. For each $u$ the three factors act on different systems, so their product is Hermitian. Applying the variance inequality and then averaging gives

$$
w^2\le\mathbb E_u\mathrm{Tr}(\rho_u a_u^2 b_u^2 c_u^2)
\le J\le\min_i P_i .
$$

Here $J$ is the probability that **all three** of these local measurements return the actual $U$ on the same preparation, and $P_i$ is site $i$'s optimal individual success. This proves simultaneous recovery without treating three separate guesses as independent. The alternative measurements are mathematical witnesses. Their construction may require knowledge of the devices.

For a local system of dimension $D_i$ and any decoding effects $M_u$, success is at most $`\sum_u\mathrm{Tr}\,M_u/N=D_i/N`$ since each local state is bounded by identity. This counts the whole available system. A message size alone need not bound it.

## Why history does not defeat the threshold

Let $L_j$ indicate loss and $\ell_j$ be its probability conditional on the preceding history. Bars denote averages across the 1,200 attempts. Each conditional statement above concerns an alternative readout at that point, keeping the past unchanged. Jensen gives

$$
\overline J\ge\overline{(1-2\ell_j)^2}\ge(1-2\bar\ell)^2.
$$

If $\bar\ell<0.01266$, the lower bound exceeds $0.97468^2=0.9500011024$. Thus a low average joint recovery probability implies $\bar\ell\ge0.01266$. The same implication covers a low average of the weakest individual success even if the weakest reader changes on every attempt.

The product $M=\prod_j 3^{-L_j}/(1-2\ell_j/3)$ has expectation one by successive conditioning. On a pass its numerator is at least $3^{-5}$. If also $\bar\ell\ge0.01266$, its denominator is at most $(1-2\bar\ell/3)^{1200}\le0.99156^{1200}$ by arithmetic and geometric means. Markov's inequality gives

$$
\Pr(\mathrm{pass}\ \mathrm{and}\ \bar\ell\ge0.01266)
\le 3^5(0.99156)^{1200}<0.00930 .
$$

In particular the test controls false rejection for any null imposing that low recovery average almost surely. A successful test supports all three readers exceeding 95% average recovery together. With a fixed capacity at each site, the corresponding minimum dimensions are eight for three bits or 244 for eight bits. The result need not hold on every attempt or future device. Under independent losses at rate 0.2%, the calculated pass probability is 96.45%. Independence is used only for this power example.

## Controls and scope

* At three bits, using yesterday's word at all sites wins $9/16$ of attempts with a fresh source. Repeating that old word instead of drawing afresh lets the same strategy win every time.
* Rotate the weakest site with the history. If it drops the last bit and the others store everything, answering by the stored characters wins $3/4$ of attempts.
* Forcing $r=s+t$ lets three constant answers win every time. Leaking the required single product sign to just one site after the questions does the same. Neither attack needs three records. The score cannot audit the source, timing, isolation, missing trials or randomness.

The result concerns accessible information at the end of the chosen delay. It does not identify the material storing it, require irreversible writing or distinguish a classical archive from quantum storage. Three ordinary copies can pass perfectly. Run [the deterministic check](delay_test.py) with Python 3.11 or later.
