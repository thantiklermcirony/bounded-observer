# What must a running AUC calculation remember?

Consider a fixed ordered vocabulary of K scores. Examples are unweighted. Only the score and binary class matter. Ties earn half a win. Let p_i and n_i count positives and negatives at increasing score i. Both class totals P and N are positive.

## Sufficient information

An exact numerator for twice the number of wins is

    W = sum_i p_i (2 sum_{j<i} n_j + n_i).

ROC AUC is W/(2PN). For noninterpolated average precision, let T_i and F_i be the running positive and negative counts from the top down through i. AP is the sum over occupied positive levels of

    (p_i/P) T_i/(T_i+F_i).

Consequently the two count vectors merge by addition. The original sample order, worker assignment and individual scores within a tie carry no additional information for either answer. Integer counts survive exactly up to the explicit signed 64-bit total limit. The exact_auc method uses arbitrary precision for products and returns a rational. The paired scores method rounds in binary64 and does not claim correctly rounded output.

## Necessity for exact AUC after future updates [D]

Fix P and N. Suppose two histories have the same deterministic summary state, from which the current AUC and the AUC after any one further example must be exact. The current AUC determines W. Append one positive at level i. The resulting AUC and known totals determine the increment

    d_i = 2 sum_{j<i} n_j + n_i.

At the lowest score d_1 gives n_1. Each subsequent increment determines the next n_i by subtraction. Appending negatives instead recovers p_i starting at the highest score. Thus two different histogram pairs cannot share a state. Conversely equal pairs give identical answers after any common continuation.

There are binom(P+K−1,K−1) choices for the positive histogram and independently binom(N+K−1,K−1) for the negative one. The base-two logarithm of their product, rounded up, is a lower bound on fixed-length state bits. For P=N=500,000 and K=63,487 the bound is 572,379 bits. The dense implementation uses 1,015,792 bytes of counts plus metadata. The theorem identifies the information required. It does not establish that this encoding minimizes bytes.

The argument uses hypothetical alternative continuations from a common state. It assumes exact answers, all possible labels at every level and no access to prior rows outside the state. It does not apply to a terminal score alone, approximate answers, or AP alone. The four-level test exhausts the 400 pairs with three examples per class and confirms 400 distinct continuation signatures. This is a finite check, not a Lean certification.

## Cost and boundary

There are 31 × 1,024 finite half-precision bit patterns per sign. Merging signed zero gives 63,487 numerical levels. The key map reverses negative magnitudes and preserves positive order. The test checks every finite encoding against numerical sorting. Nonfinite scores are rejected. Rounding arbitrary float32 scores to half would change the problem.

For B batches totalling n examples the implementation costs O(n + BK) including histogram initialization, then O(K) to finalize. Persistent counters occupy 2K signed 64-bit words. Temporary arrays also grow with the current batch and K. Exact integer arithmetic has additional bit costs. For many tiny batches or a few thousand total rows a sort can be faster.

This is a software instance of the [computing branch](../README.md) question about what may be forgotten. It needs no physical premise from [R553](../../../papers/relay-2027-01-01b/Draft-R553/Flags.md). A counterexample to the argument would be two distinct histograms at fixed totals with equal exact current and all one-step answers.
