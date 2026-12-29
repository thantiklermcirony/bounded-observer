# A proposed 128-trial comparison

**R365 · Prospective design on a three-qubit relay · No observed data**

[Mathematical paper](Distance.pdf) · [Sharp bound](ConstantRelay.md) · [Scorer](trial365.py) · [Checks](trial365.txt)

## What could be learned?

Can a particular fixed device explain messages transmitted within a calibrated interaction budget? We can distinguish a **constant** two-link model with this budget from a specified switched device. Both obey standard quantum mechanics. This is a way to reject a particular account of the apparatus. It cannot test the entire Bounded Observer programme against standard quantum theory.

A useful experiment would characterize the couplings in one set of measurements and test the communication score on **different** measurements. A schedule supplied by an external controller has real physical costs excluded by the switched comparison. The extra controller must be accounted for before drawing conclusions about a closed apparatus.

## Define the system independently

1. Place all participating degrees of freedom in writer $R$, relay $C$ and reader $L$. Freeze the boundaries, answer-record convention, duration $T$ and pre-launch initialization. Include control electronics and hidden memory relevant during transmission. Verify no uncharged side channel, direct writer–reader or joint three-system term.
2. Establish that the active generator under the constant hypothesis has the form on page 2 of the paper and that $`T(\|J_{RC}\|+\|J_{CL}\|)/\hbar\le\pi/2`$. Operator norms are on the relevant full space. Checking a few prepared directions alone cannot certify this ceiling on a larger unknown space. Include calibration uncertainty. If this cannot be established, record the scores as descriptive only.
3. Generate a local fair bit whose two branches have the same full $CL$ density matrix conditional on the past. A trusted sharpened bit followed by a complementary reading suffices. Seal the key, record one decision at a fixed time and open the key for scoring only after that decision is locked. Retain every launch including missing decisions. If no bit was generated, flag a protocol failure and leave the campaign uninterpreted.
4. The ideal conditional success ceiling is $(1+\sin^2(\pi/(2\sqrt2)))/2<0.901425$. Allow a separately justified **total upward change in success probability of at most 0.010000**, conditional on every allowed past. For example, a bound in trace distance on the complete classical bit and guess record relative to a qualifying ideal trial suffices. A 1% observed bit error or an average fidelity estimate alone does not supply this premise. If the premises are certified only with a failure bound, add that probability to the statistical bound.

## Concrete target

Use units $\hbar=1$ and input $|z00\rangle$. Run $H=(\pi/(2T))Z_RY_C$ during the first half and $H=(\pi/(2T))X_CY_L$ during the second half. Each interaction costs $\pi/4$. Measure the sign of $X_L$ and convert positive to 0, negative to 1. Ideal prediction is 100% correct. The constant comparison $H=(\pi/(4T))(Z_RY_C+X_CY_L)$ has the same summed action and predicts about 90.1425% correct. A comparison device with leakage or a changed cut can also achieve a high score. Make separate physical checks of those alternatives.

## Decision rule

Predeclare one campaign of 128 attempts. At least 124 correct rejects the specified constant-device hypothesis. If conditional success never exceeds $p$, then the number correct is dominated by a binomial with parameters $128,p$. For a proof, represent each successive binary result using a fresh uniform threshold and its conditional probability given the past. Using the same threshold with probability $p$ dominates each result. Equivalently apply the one-step binomial recursion backwards. Independence of the actual trials is unnecessary.

* At $p=0.911425$ the false rejection probability is at most **0.009468** conditional on the stated design guarantees.
* If the competing device has conditional success at least 0.99, the corresponding pass probability is at least **0.99039** by the reverse bound.
* Five permitted misses would put the first guarantee above one percent. Four is the largest allowance here.

Run the scorer with Python 3.11 or later. Use a CSV file with header “trial,bit,guess”, consecutive rows numbered 1 through 128, bits 0 or 1 and guesses 0, 1 or “missing”. Missing guesses count as failures.

~~~sh
python -B trial365.py --csv observations.csv
~~~

The scorer checks the record format and counts. It cannot verify the boundary or the calibration. This campaign differs from the 32-round one-cut test in [Challenge.md](Challenge.md), which has a different null model and action budget.
