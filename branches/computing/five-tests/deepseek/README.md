# When two models agree, how much can a verifier change their answer?

[DeepSpec proposal #102](https://github.com/deepseek-ai/DeepSpec/pull/102) · [CPU experiment](measure.py) · [Calculator](sharp.py) · [Results](results.txt) · [Lean algebra](Certificate.md)

Both models give a token probability about five parts per billion. One proposes that token. With identical distributions the verifier should always accept. In [the tested verifier](https://github.com/deepseek-ai/DeepSpec/blob/005e03b81cec38b7da6399833d609ee89a2587f2/deepspec/eval/base_evaluator.py#L240-L266), a floor on the denominator cuts the conditional acceptance probability to about one half.

## A sharp one-step bound

Assume a single draft token, a matching normalized target and draft $p$, exact arithmetic and independent ideal draws. The old verifier accepts a proposed token $i$ with probability $\min(1,p_i/\epsilon)$. On rejection, the matching distributions leave no residual, so [the sampler](https://github.com/deepseek-ai/DeepSpec/blob/005e03b81cec38b7da6399833d609ee89a2587f2/deepspec/utils/sampling.py#L34-L45) draws afresh from $p$. We consider the first committed token only.

**Theorem.** For $n\ge 2$ and $0<\epsilon\le 1/n$, put

$$
t=(n-1)\epsilon,\qquad u=\frac{t}{1+t+\sqrt{1-t+t^2}}.
$$

The largest possible total variation distance between the committed token law and $p$ is

$$
\boxed{(1-u)u(1-u/t)}.
$$

It is attained by **one token of mass $1-u$ and $n-1$ equal tokens of mass $u/(n-1)$**. This gives a distribution to test before doing any sampling.

| Vocabulary size | Maximum distance with floor $10^{-8}$ |
|---:|---:|
| 2 | 0.00000000250 |
| 32,000 | 0.00007998470 |
| 131,072 | 0.00032746279 |
| 256,000 | 0.00063917857 |

For 131,072 tokens the worst event shifts by about **0.03275 percentage points**. That is a small absolute effect even though the conditional acceptance error is large. A vocabulary of this size does not imply that a particular model realizes this distribution.

### Proof

Let $d_i=p_i(1-p_i/\epsilon)_+$ be the mass initially rejected from token $i$, and $D=\sum_i d_i$. After the replacement draw the output law is $q_i=p_i-d_i+D p_i$. The net deficit set is $B=\{i:d_i>D p_i\}$. A token below the floor can gain mass overall, so merely collecting all rare tokens need not give this set.

Write $s=p(B)$ and $b=\sum_{i\in B}d_i$. Total variation equals the sum of the positive deficits. Hence

$$
\operatorname{TV}(p,q)=b-sD\le (1-s)b.
$$

At least one coordinate is at or above the floor since $n\epsilon\le1$. Thus $|B|\le n-1$. Inside $B$, the rejection formula is quadratic. Cauchy–Schwarz, or summing squared deviations after padding with zeros, gives

$$
b=s-\epsilon^{-1}\sum_{i\in B}p_i^2\le s-s^2/t.
$$

For the empty set the same inequality holds directly. Put $g(s)=(1-s)s(t-s)$. The displayed $u$ satisfies $t-2(1+t)u+3u^2=0$ and $2u\le t$. Therefore

$$
g(u)-g(s)=(s-u)^2(1+t-2u-s)\ge0.
$$

For the stated example the head is at least $\epsilon$ since $1-u\ge 1-t\ge\epsilon$. All remaining coordinates are equal and below the floor. The tail loses mass, the head gains, and $D=b=u(1-u/t)$. Every inequality becomes equality. This proves sharpness.

[Six Lean lemmas](Certificate.md) check the algebra of the envelope, the root, the bound and its equality case. The conversion of the sampling procedure to the probability equations and the construction of the distribution above are on paper. The [calculator](sharp.py) also checks 26,136 small rational grid cases and twelve near-extremizers. These algebra checks are separate from the research catalogue.

## Two changes to test

1. For a supported draft weight $p_i$ and target weight $a_i$, use $\min(a_i,p_i)/p_i$ and treat an impossible zero-weight proposal separately. Equal positive weights give one.
2. For unequal distributions, normalize a positive residual even when tiny. With draft $[1-2^{-10},2^{-10},0]$ and target $[1-2^{-10},2^{-10}-2^{-30},2^{-30}]$, every entry is exactly representable in float32. The only possible replacement token under residual sampling is the third. The old fallback assigns it probability $2^{-30}$. This second conditional test falls outside the matching-distribution theorem.

[Issue #31](https://github.com/deepseek-ai/DeepSpec/issues/31) and [PR #30](https://github.com/deepseek-ai/DeepSpec/pull/30) concern proposal precision. The acceptance error survives that change. Our 15 CPU tests gave eight failures before [our change](https://github.com/deepseek-ai/DeepSpec/pull/102/files) and zero after. In a separate combined run with #30 and [proposed tests #48](https://github.com/deepseek-ai/DeepSpec/pull/48), 22 passed and one expected the old fallback on a positive residual. The disagreement is disclosed in #102.

## Reproduce

Run **python -B sharp.py** with Python 3.11 and no packages. See the assertions and printed values in [results.txt](results.txt).

For the implementation check, install the project's dependencies in a separate environment. Set PYTHONPATH to the [baseline checkout](https://github.com/deepseek-ai/DeepSpec/tree/005e03b81cec38b7da6399833d609ee89a2587f2) and run **python -B measure.py**. Repeat with [the proposed revision](https://github.com/thantiklermcirony/DeepSpec/tree/5cad83f8abea5bb8680358e284c8534307d0349c). [Baseline output](baseline.txt) · [Proposed output](proposed.txt).

The CPU experiment injects a draw of 0.75 and records actual acceptance thresholds. Its aggregate estimate uses normalized measured weights and an ideal redraw. The near-extremal synthetic example at 131,072 tokens gives an estimated tail deficit of 0.00032746275 before and zero after. It does not measure production frequency, general generation quality, GPU rounding, throughput or accumulated sequence effects.
