Earlier programme note · Inside-Process/Prediction.md · Links to omitted assets shown as archive paths.

# Predict a two-bit response using one visible bit

**R45 · A finite-error result for the same interaction**  
Rational certificate (archive file `envelope.py`) · Bound (archive file `envelope.txt`) · Matrix check (archive file `predict.py`) · Output (archive file `predict.txt`)

The exact reconstruction in R45 (archive file `README.md`) can be unstable. Predicting a particular future observation can be much easier than reconstructing all the hidden states. Here is a specific prediction that requires **four wait settings**, regardless of the size of the hidden space.

Use the same units and independent preparations as in R45. On the learning trials, turn on the single static field $X_1/4$ alongside $Z_1P+Z_2Q$. Start at $|++\rangle$. Write $f_j$ for the **unconditional** probability that the first sign flips at $t=j/4$. Ignore the second bit.

Predict the probability $\mu$ of both signs flipping in a separate trial with a different field $(X_1-X_2)/(2\sqrt3)$ at $t=\sqrt3/2$. R43 gives $\mu=E(1-x^2)$ for arbitrary hidden state, equivalently $64E[P^2Q^2]$.

$$\hat\mu=1.4093223 f_3 + 1.1405506 f_4 -0.6611957 f_5 +0.156723 f_6.$$

**Guarantee.** If each input probability has absolute error at most $\eta$ then

```math
|\hat\mu-\mu|<0.00034+3.3677916\,\eta.
```

For $\eta=0.001$ the total is below 0.371 percentage points. This condition concerns measured probabilities, including any relevant systematic uncertainty. It does not assert that four shots suffice. Under independent Bernoulli trials within each setting, $N$ shots per setting give joint failure probability at most $8e^{-2N\eta^2}$ by Hoeffding's inequality and a union bound before any allowance for systematics. At 95% joint confidence and $\eta=0.001$ that conservative requirement is 2,537,587 shots per setting. The predictive bound needs no independence if deterministic error intervals are available.

An alternative with three settings is $-0.7675054f_2+3.4250573f_3-0.5034535f_4$, with error below $`0.00067+4.6960162\,\eta`$. The weights were selected numerically and certified independently. Optimality of these choices is open.

## Why it works for every finite hidden state

Put $q=Q^2$ in one sector, $z=4q\in[0,1]$, $p=1/4-q$, $\lambda_\pm^2=5/16\pm\sqrt q/2$. Ignoring the second bit averages its two conserved $Z_2$ sectors, exchanging the two signs of $Q$. Thus the R45 flip formula becomes

$$
 f_j(q)=\frac{p}{4}\sum_{\pm}
 \frac{1-\cos(\pi j \lambda_\pm)}{\lambda_\pm^2},\qquad
 \mu(q)=4z(1-z).
$$

A uniform scalar inequality survives averaging with arbitrary sector weights. The verifier bounds the full continuum, including coincident frequencies and both endpoints.

1. Bracket $\pi$ between $3.141592653589793$ and this value plus $10^{-15}$ using Machin's identity and alternating arctangent series. Replace $\pi$ by the lower endpoint in the cosine. The argument change is at most $`j\,10^{-15}`$.
2. Expand cosine through degree 49, whose last nonzero term is degree 48. Taylor's remainder has magnitude at most $(3j\pi_0/4)^{50}/50!$. The prefactor $p/(2\lambda^2)$ is at most 2. Include both error contributions in the envelope.
3. Average $(5/16+\sqrt z/4)^{l}$ and $(5/16-\sqrt z/4)^l$. Only even powers survive. All polynomial coefficients are rational.
4. Convert the residual polynomial to Bernstein form and bisect five times by de Casteljau subdivision. Each local value lies between the extreme coefficients since Bernstein basis weights are nonnegative and sum to one. Add the Taylor and argument errors. The rational checks give envelopes below 0.00065 and 0.000317 for three and four settings. The slightly wider displayed bounds allow simple rounding. Add the absolute coefficient sum times $\eta$ for imperfect inputs.

## How to try to refute it

Fix calibration, preparation, timing tolerances and shot counts before the outcome is known. Predict from the four one-bit measurements with the two-bit outcome concealed. Compare the independently estimated two-bit result with the predicted interval, including uncertainty in both. Repeat on different hidden preparations. If the intervals disagree beyond the allocated errors, at least one premise of the common-interaction model or its calibration has failed. Agreement tests a consequence of the model. It cannot select it uniquely over all possible physical theories.

The 102 numerical comparisons use full matrix evolution under both fields. They test implementation consistency. No hardware result is included.
