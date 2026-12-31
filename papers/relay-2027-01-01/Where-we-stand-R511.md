# Four inputs can expose an incomplete description

**Bounded Observer · R511 · Local research edition · 31 December 2026**

[Paper and instructions](Draft-R511/README.md) · [Lean proof](Draft-R511/Inside.lean) · [Exact histories](Draft-R511/witness.txt) · [Reproduction](R511-replay.txt)

The outside reader asked how an observer can check the conditions that make a shared fact possible. After R510 the key question became whether a list of probes describes everything a comparison device can return. There is now a precise answer within a stated family of operations.

**Compare two fresh inputs twice, then compare the survivors.** Measure the product of the three signs. Compare its average with the prediction obtained by fitting the first returned record against the available probes. An excess exposes a missing direction. If this excess vanishes exactly for all the specified basis and operation tests, no longer tree built from those operations can escape that description. This conditional statement is proved in Lean. It does not exclude a new physical interaction outside the tested set.

In the worked example nine separate probes predict $9/64$ and the actual model gives $10/64$. Adding one kind of local probe on each side expands the list to sixteen and removes the discrepancy. The original three signs have exactly the same distribution. A product of two neutral references passes the earlier check in both cases. The new test is more discriminating here.

## A check with uncertain measurements

The paper's midpoint calculation assumes a known baseline. Here is one conservative way to allow all the input data to be uncertain. This supplement is a written error bound.

Use the paper's notation $H,c,d$, with a hat denoting an estimate. Let $n$ be the number of independent probes. Suppose every entry of all three estimates is accurate to within $\epsilon$. Use any real coefficient vector $k$ and let $h$ be a lower bound on the smallest eigenvalue of $\widehat H$ minus $n\epsilon$. Require $h>0$. A symmetric estimate is used for $H$. Define

```math
A=1+\|k\|_1,\qquad
r=\|\widehat c-\widehat H k\|_\infty,\qquad
q=\widehat d-2k^{\mathsf T}\widehat c+k^{\mathsf T}\widehat H k.
```

Then a lower bound for the unknown squared residual is
$$
\delta\ge q-\epsilon A^2-\frac{n(r+\epsilon A)^2}{h}.
$$
Indeed the true squared error for the candidate $k$ differs from $q$ by at most $\epsilon A^2$. Subtract $(c-Hk)^{\mathsf T}H^{-1}(c-Hk)$ from that true squared error to obtain $\delta$. Every entry of the vector in this last quadratic form is bounded by $r+\epsilon A$. The operator norm of the Gram error is at most $n\epsilon$, giving the stated denominator.

As a **design illustration**, put the estimates exactly at the model expectations in the nine-probe case. The local basis is ordered $0,1,+$. The projected local product has coefficients $(1/4,-1/4,1/2)$, so its tensor square gives $k$ with $`\|k\|_1=1`$. Here $n=9$, $q=1/64$, $r=0$ and the smallest eigenvalue of the fitted Gram matrix is $(1-1/\sqrt2)^2$. At $\epsilon=0.002$ the lower bound is about $0.00550$. Actual estimates would have to be inserted in the formula.

The cost of a conservative simultaneous interval can be high. There are 45 distinct pair means, nine triple means and one four-input mean. At 3.9 million independent bounded trials per setting, the two-sided Hoeffding union bound for any of these 55 errors to exceed 0.002 is at most $110\exp(-7.8)<0.046$. That is 214.5 million trials. This budget suffices for that error guarantee. The true minimum may be much lower, and detection also depends on the data obtained. Calibration drift, correlated samples and choosing a new test after seeing the results need separate treatment.

The most useful next experiment will exploit the structure of the probes to cut this cost while keeping uncertainty explicit. No device data were collected.
