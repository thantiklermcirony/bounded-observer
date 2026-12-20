# A note for someone who is not here yet

[Illustrated guide](A-Note-for-Tomorrow.pdf) · [Proofs and numerical checks](SelfMap.py) · [Output](SelfMap.txt) · [Selected algebra in Lean](SelfMap.lean) · [Which question comes later?](Question.md)

**21 December 2026.** Someone who remembers yesterday can prepare for tomorrow. Someone who imagines another person's tomorrow can leave a message. How can an observer tell which part of what they see belongs to the world and which part they brought to it? What can travel when the next observer no longer shares the same viewpoint?

We study two finite decision problems. One predicts when a mapper should stop adding entries and check the mapmaker. The other asks which single mark to leave when the reader may face the opposite direction. The results are conditional. History, human motivations and what anyone ought to value require more than these premises.

## 1. A map that cannot reveal its own reversal

Consider $N$ unknown features. Each has two possible labels. Use independent fair bits $X_i$ to express that before measurement neither label is favoured and there are no known patterns to exploit. A device has one persistent hidden reversal $B$ with probability $p\le1/2$. It writes

$$
 Y_i=X_i\oplus B
$$

where the symbol here means binary exclusive or. Every new entry costs one time step. The observer can retain the raw entries, so a later calibration can apply to earlier records. There is a separate check, taking $c$ consecutive steps, which reveals the orientation. It might use a known landmark. The existence and trustworthiness of that landmark are extra inputs.

**[P]** More ordinary entries alone never tell the observer which way the device faces. For every possible map and either reversal there is exactly one compatible world of unknown bits. Each has probability $2^{-N}$ conditional on the reversal. The posterior probability of reversal remains $p$, even if the order of visits depends on earlier readings. Each unvisited feature is still fair. The same conclusion holds under a stopping rule based only on those readings.

Yet the observer knows every pairwise difference between visited features, since $Y_i\oplus Y_j=X_i\oplus X_j$. If all future questions concern such comparisons, the orientation check has zero value for those questions. Absolute labels must matter to make it useful.

This is an example of a symmetry in the evidence. It locates an ambiguity in the relation between observer and world. There is no deduction that a person occupies the spatial centre of the universe.

## 2. When should the observer check itself?

Suppose an answer is required on each feature at the end of **each** step up to $T$. Correct answers add their stated weight. The observer receives no correctness feedback until the end. The objective is the expected sum of correct weights. This last condition matters. Feedback on even one true label would disclose the orientation and change the problem.

Assume $N\ge T$. Relative to guessing, reading a feature earns expected gain $a=1/2-p$ on each subsequent scoring occasion, including the instant of acquisition. After checking, the gain becomes $b=1/2-r$, where $r=0$ for the perfect check. More generally $r$ is the expected residual orientation error with the check, $0\le r\le p$. A second calibration is unavailable. Any information the check supplies about the unread features beyond orientation is excluded.

Let $w_1\ge w_2\ge\cdots\ge0$ be the known values of the features and $W_j$ their first $j$ weights summed, with $W_0=0$. An exchange argument puts the more valuable features first. An earlier entry receives all later gains of a later entry and possibly more. Randomizing over schedules cannot improve the maximum. Before the check, nothing in the readings changes its expected value. A finite capacity of $M$ entries with equal weights gives the same payoff as $W_j=\min(j,M)$, assuming any discarded entries remain unavailable to the reader.

If the observer maps $k$ features, checks for $c$ steps and then resumes, its total expected advantage is

$$
 S(k)=a\left(\sum_{t=1}^k W_t+(c-1)W_k\right)
       +b\sum_{j=k}^{T-c}W_j,\qquad 0\le k\le T-c.
$$

The old entries are corrected at completion of the last check step. Skipping the check gives $a\sum_{t=1}^{T}W_t$.

**[P] The change of priority.** Subtract two adjacent schedules. The cost of delaying the check by one entry changes the score by

$$
 S(k+1)-S(k)=c(1/2-p)w_{k+1}-(p-r)W_k .
$$

The first term is the value of having the next entry available during calibration. The second is the correction postponed on *all previous entries*. Since the first term cannot grow and the second cannot shrink, the sign can change only from positive to negative, allowing ties. The first nonpositive difference identifies an optimal checking schedule, subject to the horizon and comparison with skipping. The [Lean statements](SelfMap.lean) verify the difference, the single crossing and the example inequalities. The decision model and exchange argument are written assumptions and proofs.

For equal weights, a perfect check and $`0<p<1/2`$, the crossover is at $c(1/2-p)/p$ entries. Take $p=0.15$, $c=2$ and $T=20$. **The best policy maps five features, spends two steps checking the observer, then resumes mapping.** There was no new evidence of a fault at entry five. The number of previous decisions affected by a common error had grown.

| Setting | Best number of entries before checking |
| --- | ---: |
| Equal stakes, 20 steps | 5 |
| First four entries worth four times the rest | 4 |
| Room for three equally valuable entries only | 3 |
| Check reduces expected error only from 15% to 10% | 14 or 15 |
| Six steps available, perfect check, 15% prior error | Skip |
| No possible reversal | Skip |
| Initially fair orientation, perfect check, 20 steps | 0 or 1 |

The [replay](SelfMap.txt) checks the score by explicit step sums and 10,098 unweighted parameter settings. For the 20-step example the expected advantage over guessing is 87.5 correct answers at the optimum, 85.5 when checking immediately and 73.5 when skipping. If answers matter **only at the end**, timing among completed checks has no effect for equal weights. A perfect check then pays exactly when $pT>c/2$ for a strict improvement. The proposed sequence therefore depends on a continuing need to act.

This is a reason why science might turn its tools back onto its own measurements as a shared map grows. It is equally a counterexample to the claim that self-understanding must wait until the whole world has been mapped.

## 3. What connection can and cannot do

For several observers use a graph. The nodes on one side are observers, the others are objects. A recorded comparison joins observer $a$ to object $i$ with value $Y_{ai}=B_a\oplus X_i$. A shared object immediately gives $Y_{ai}\oplus Y_{bi}=B_a\oplus B_b$.

**[P]** For any feasible transcript, each connected component has exactly two labelings. Choose one root bit. The readings propagate its value along paths. A cycle with nonzero exclusive or rejects the model, otherwise both choices are consistent and exhaustive. With $m$ components there are $2^m$ assignments. They need not have equal prior weight. One trustworthy absolute reference per component selects a unique assignment.

With three observers and three objects, three separate pairs leave eight assignments. Five suitable links forming a tree reduce this to two. All nine links still leave two. The extra links do create checks for inconsistency. A common reversal passes every cycle test.

This gives a different criterion for the value of an outsider. An insider with a genuinely different reference can supply more than a thousand outsiders repeating the same convention. An outsider with a new test can do what an entire connected community cannot. The model does not predict that most breakthroughs come from any demographic or institution. Nor does it require digital global contact. A shared object and a trustworthy reference can suffice.

There is a precise limit for AI here. If the training record is identical under two world descriptions, any fixed learning algorithm receiving just that record has the same output distribution in both, including with independent random seeds. For opposite binary truths the two success probabilities sum to one. At least one is no greater than half. More analysis can reveal a consequence that people missed. It cannot recover a missing calibration from two identical records. A useful new measurement can change that situation. Agreement between models drawing on related texts is insufficient to establish an independent observation.

## 4. Which mark should be left behind?

Imagine a trail splitting into two paths. A rock marks one of them. You know the safe branch. You have space for one mark and no way to know which way a stranger will be facing. You can write “left” in your own frame, or “same side as the rock” versus “opposite the rock”. The vocabulary and which rock counts must be shared. The two marks cost the same only under this declared convention.

Let $X$ name the intended branch in the writer's frame, $R$ the side of the rock, and $F$ the reversal between writer and reader. Assume independent fair bits. The reader wants $X\oplus F$ and sees $R\oplus F\oplus D$. The rock cue is wrong with probability $d$. The transmitted mark is flipped by $E$ with probability $e$. Both errors are mutually independent of everything else, with rates below one half.

* Writing $X$ gives exactly chance accuracy, even with the rock cue. The unobserved writer-side position of the rock makes the reader's cue uninformative about $F$ on its own.
* Writing $X\oplus R$ lets the reader combine the note with the local cue. The result is $X\oplus F\oplus E\oplus D$. Its accuracy is $1-e-d+2ed$.

**[P] This relation is the only optimal deterministic one-bit encoding, up to swapping the two marks.** Put $A=X\oplus R$ and $C=R\oplus F$. Then $C$ is fair and independent of everything the writer observes. The target is $A\oplus C$. For any writer code put $q_i=\Pr(\mathrm{mark}=1\mid A=i)$ before copying errors. The best success probability is

$$
 \frac12+\frac12(1-2e)(1-2d)|q_1-q_0|.
$$

For a direct proof, with equally likely labels the best advantage for a binary report is half the absolute difference of its conditional positive rates. The copy error multiplies the rate difference by $1-2e$. The independent cue is correct about $C$ with probability $1-d$. Given the reports the two underlying bits remain conditionally independent, so the signed reliabilities of their best guesses multiply for parity. This yields the formula. Equality at the optimum requires $|q_1-q_0|=1$, which determines the code on all four writer inputs.

At 10% copying error and 5% cue error the two accuracies are **50% and 86%**. Enumerating the 16 writer rules and 16 reader rules gives exactly two winning pairs, the same relation with the symbols interchanged. A lost rock, incompatible codebooks or reliable shared directions can reverse the practical recommendation. The rock is information outside the note. Calling the entire system a single bit would undercount the resource.

There is a striking feature of this toy world. The optimal mark by itself is statistically independent of the requested answer. So is the reader's rock cue by itself. The meaning is in the way the two are used together. This is ordinary classical dependence. Nothing quantum is needed.

## 5. Would the first observers write immediately?

Let $V$ be the benefit to a future reader if the right action is taken instead of the wrong one, and let $w$ be how much the writer values that reader's outcome. In the example the relation's improvement over chance is $\Delta=(1-2e)(1-2d)/2$. If the probability of reaching a reader with the correct codebook is $s$, and a lost note leaves chance performance, the expected net value of writing is

$$
 U_{\rm now}=s w V\Delta-C ,
$$

where $C$ includes the cost of making the mark and opportunities given up. If the writer can wait, let $a$ be the chance of still being able to write and $U_{\rm later}$ the future net value conditional on that opportunity. Under a one-note budget with the same units of value, write now when $U_{\rm now}>\max(0,aU_{\rm later})$. There is no universal imperative to write immediately. An uncertain future opportunity, a cheap durable medium and a reader one cares about all favour earlier writing. Better information tomorrow can favour waiting.

A warning may spread because it helps, because it is easy to retell, because its custodians are powerful, or because copying is enforced. For example, if a message starts with $n$ copies and has mean $b$ copies per surviving copy in each generation, its expected multiplicity after $k$ generations is $n b^k$. There is no truth variable in this equation. Meanwhile independent copying flips of rate $e$ preserve a binary fact after $k$ relays with probability $(1+(1-2e)^k)/2$. Ten uncorrected relays at 10% leave about 55.37% accuracy. A story can be everywhere and its original distinction almost lost. A landmark that can be checked again offers a way to correct a transmission.

## 6. What messages have people actually left?

These are selected examples, not a frequency survey or a claim that all traditions share a doctrine.

* [An early Mesopotamian tablet at the Metropolitan Museum](https://www.metmuseum.org/art/collection/search/327385) records commodities. Practical accounting is among the early surviving uses of writing. Oral teaching leaves a very different trace in the evidence.
* [Psalm 78, verses 3–8](https://bible.usccb.org/bible/psalms/78) explicitly asks the present generation to pass learning to children yet to be born. Memory is meant to affect conduct.
* [The Samaritan story in Luke 10](https://bible.usccb.org/bible/luke/10) turns a question about who qualifies as a neighbour into one about who acted with mercy when someone needed help.
* [The Buddhist discourse on goodwill](https://www.dhammatalks.org/suttas/KN/StNp/StNp1_8.html) extends concern to beings near and distant, seen and unseen. Its account of cultivating goodwill has its own religious setting.
* [Qur'an 4:36](https://quran.com/an-nisa/36) places obligations to family alongside care for neighbours, people in need and travellers.

A particularly direct historical example is [the oral tradition of smong on Simeulue](https://kamome.humboldt.edu/sites/default/files/smong_eqspectra_0.pdf). Researchers after the 2004 tsunami reported that every survivor they interviewed on the island knew the story of the 1907 disaster and what to do. The story connected a cue later generations could experience for themselves with an action they could take. The interviews do not establish what every islander knew or which motive kept the story alive.

These texts are historically situated. Some share ancestry. Their survival is a selection process. [Research on Agta storytelling](https://www.nature.com/articles/s41467-017-02036-8) associates storytelling with cooperation and discusses the difficulty of unbiased selection. [An analysis of ethnographic records from 60 societies](https://www.journals.uchicago.edu/doi/10.1086/701478) examines several forms of cooperation, including obligations to kin and groups as well as deference and fairness. These sit uneasily with a single message of universal love. Different communities also draw very different boundaries around whom they protect.

A theme worth taking seriously is **to let another person's situation matter before acting, even if that person is absent**. Love can motivate that choice. Teaching someone how to see a danger for themselves can be one expression of it. This is an interpretation of selected practices, not a theorem about prophets or the intentions of every author.

A minimal role comparison is exact. If one person can bear cost $C$ to avert another's loss $B$, and the decision maker is equally likely to occupy either role before knowing who is who, the expected net benefit is $(B-C)/2$. Under that impartial, linear valuation help is preferred when $B>C$. A person who knows their role and values only their own outcome may choose differently. Boundedness alone supplies neither the role lottery nor the weight $w$. The reader may have different needs from the writer. Asking what the reader needs can outperform simply projecting the writer's preferences onto them.

## 7. The limits of the analogy

**Why straight lines appear.** A differentiable response has a linear first-order approximation at a regular point. For an ordered interval with continuous, associative, strictly increasing composition and an interior identity, the [Aczél representation](https://orbilu.uni.lu/bitstream/10993/24357/1/Teheux-Marichal.pdf#page=3) gives a coordinate in which composition is addition. An interval of additive values closed under addition and containing a neighbourhood of zero covers the real line. Neither fact supplies Euclidean distance, a global spatial frame, a dimension or a historically necessary starting point. The interval, stable order and associativity must be checked. Calling a process “composition” does not make it associative.

**Minds and time.** A present state can compress history and generate several imagined futures. This is a functional description, with no count of spatial dimensions and no need to simulate every possible future. The weighting example in section 2 shows how changing the cost of error can change attention with identical evidence. A change in belief about $p$ and a change in the stakes $w_i$ are different operations. Two people might act alike for different reasons. A test would elicit their probability forecasts before varying stakes, and check the forecasts separately from their decisions. The [zero-payoff archive](../inside-2026-12-20/02-emotion/README.md) motivates this distinction but cannot establish the mechanism.

**Felt experience.** A memory can alter the meaning of a present event. Everyday interdependence does not establish quantum entanglement. A quieter mental state might change the range of explanations someone considers. Whether it improves accuracy requires a comparison with independently scored answers. No mathematical claim about drug-induced insight follows. See the [NCCIH assessment of meditation](https://www.nccih.nih.gov/health/meditation-and-mindfulness-effectiveness-and-safety) for the distinction between particular outcomes and broader claims.

**A crucial medical distinction.** The [project's rescue-window entry](../../docs/three-doors.md) is a mathematical statement about a specified recovery model with an unvalidated biological application. A cell's recovery is a different endpoint from a patient's clinical outcome. The calculation does not establish a safe delay for diagnosis or treatment, or a psychological share of a cancer cure. [A review of treatment delays](https://www.bmj.com/content/371/bmj.m4087) found increased mortality associated with delay in several settings. [The National Cancer Institute](https://www.cancer.gov/about-cancer/coping/feelings/stress-fact-sheet) discusses help for distress and the limited evidence about a direct effect of stress on survival. No one is to blame for a cancer outcome because of how they felt. [Learning and expectation can affect reported pain](https://pubmed.ncbi.nlm.nih.gov/18372113/). A result about pain cannot be transferred to tumour control by relabelling it. The project's own [hormesis correction](../library-2026-10-12/corrections/hormesis_corrigendum.md) also shows that a beneficial dose interval need not follow from bounded adaptation. No clinical decisions should be made from this example.

## 8. A way to lose the human prediction

**[H]** In a randomized puzzle with an explicitly shared landmark and arbitrary reader orientation, writers will use the one-bit relational message more frequently than in an otherwise identical puzzle with a shared orientation. This is a claim about behaviour, independent of the optimal mathematical policy.

Freeze the following design before data collection. Give one condition a shared left and right. In the other, secretly reverse the future reader's frame with probability one half. Use the same fair map features, 10% copy error and 5% cue error. Teach both groups the same two possible codebooks. Each writer selects a single rule before the future trail is revealed. Readers know that rule as part of a public convention. They receive a single mark per trail. The convention must be set across trials so it cannot carry a new hidden bit on each trial. Match time, explanatory examples, rewards and comprehension checks. Use writer-level assignment and count each independent writer once. A reader simulation can score the mechanical consequence without pretending that people made those choices.

The primary difference is the fraction of writers choosing the relation in the reversed-frame condition minus the fraction choosing it in the shared-frame condition. Specify the sample size, exclusions and interval procedure in advance. An upper confidence limit at or below zero rejects the directional claim. An interval crossing zero is inconclusive. In the shared-frame condition a literal mark is 90% accurate and the relational rule 86%. In the random-frame condition the ranking reverses to 50% versus 86%. These are ideal communication scores. No human or AI choice data have been collected for this test.

A second, separate question is whether people will pay to leave a note at all when only an unknown future reader can benefit. Randomize the cost and the chance of another opportunity. Measure the decision to write before scoring the note. Mixing willingness to help, choice of code and survival of the message into one number would erase the distinction this paper is about.
