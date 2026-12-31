# Five ways to tell when a record is missing something

**The Bounded Observer · Scientific software · 1 January 2027**
[Public contribution register](../Contributions.md) · [Research programme](../../../README.md) · [Try the label experiment](https://thantiklermcirony.github.io/bounded-observer/records553.html)

A model proposes a token. A second model assigns it exactly the same probability. **Can a verifier still change which words are likely to come next?** In one published implementation, yes. We can calculate the worst possible change in a single idealized step, then construct the input that attains it.

[**Read the sharp bound**](deepseek/README.md) · [Run the calculator](deepseek/sharp.py) · [Check the Lean algebra](deepseek/Certificate.md)

## One question, five tests

What did the program forget when it made its decision? Hold the visible record fixed and try to construct two histories requiring different answers. Also run the reverse test. Change something that should have no influence, then check whether the output moves.

| Reproduce it | Assumption to test | What the test found | What we supplied |
|---|---|---|---|
| [DeepSeek · Token verification](deepseek/README.md) | A tiny positive probability can be rounded up in a ratio or discarded in a replacement draw. | Identical rare-token probabilities yielded an acceptance threshold near one half. | A sharp bound and [PR #102](https://github.com/deepseek-ai/DeepSpec/pull/102). Eight of 15 CPU tests failed before, zero after. |
| [NASA · Multilevel estimation](nasa/README.md) | A correction that barely varies can be left out. | A nearly constant correction carried ten units of the mean. The paired estimate was 90 instead of 100. | [PR #11](https://github.com/nasa/MXMCPy/pull/11). The corrected estimate was 100. Skipped corrections fell from 761 to zero across 985 synthetic budgets. |
| [OpenAI · Streamed tool calls](openai/README.md) | Changing call index means the previous call has finished. | All 3,877 synthetic schedules assembled the correct final arguments, but only 501 emitted exactly the expected set of completion events. | A [choice-aware receiver](openai/receiver.py) passed every schedule. The upstream [issue](https://github.com/openai/openai-python/issues/4565) predates this study. |
| [Anthropic · Partial JSON](anthropic/README.md) | A preview that matches a schema is ready for action. | 384 of 576 valid-looking previews were ineligible under the test rule. | A [one-block consumer](anthropic/study.py) waited for complete input and a successful stop reason. Partial previews are intentional SDK behaviour. |
| [Apache DataFusion · Window variance](datafusion/README.md) | A rolling result should be independent of expired values and invariant under an exactly represented translation. | Two equal final readings gave variance 1 or −0.75 on different test series. Both should give zero. | [Two-row SQL](datafusion/pair_only.sql) matched all 384 exact reference frames. [Another contributor's broader repair](https://github.com/apache/datafusion/pull/28837) is under review. |

## Why this connects to the research

For a question with answer $A(h)$ on history $h$, a stored record $R(h)$ suffices exactly when equal records always imply equal answers. Then the answer is a well-defined function of the record. To disprove sufficiency it takes only two histories. The Anthropic example gives one pair you can read by eye. The same preview can come from an unfinished number or a finished object. A later stop reason alone cannot recover the missing brace.

There is a quantitative version. If two indistinguishable histories require answers distance $d$ apart, a single answer must miss at least one by $d/2$ or more, by the triangle inequality. When comparing probability distributions, total variation measures the largest shift in any event. The DeepSeek analysis computes this shift for a specific algorithm.

These tests concern different mechanisms. A numerical cutoff changes a probability law, a missing sample changes the quantity being estimated, and an early decision hides valid continuations. None establishes a common physical cause. The [numbered research programme](../../../docs/programme-overview.md) asks a harder question about which physical assumptions justify the records in the first place.

## Scope and credit

These five cases were selected for public evidence, testability and practical relevance. The linked studies credit earlier reporters and competing fixes. Only the first two are new upstream submissions here. They remain proposals. The other three are independent examples with code. All workloads are synthetic and local. We did not test hosted models or NASA missions. Frequencies in a constructed test matrix do not estimate prevalence in use.

Daniel John Murray · Developed with OpenAI Codex assistance. Each study includes its own replay instructions and limitations. Reproduce any result with a different version and [report what changed](https://github.com/thantiklermcirony/bounded-observer/issues).
