# What R573 adds to the Bounded Observer programme

**Daniel John Murray · 2 January 2027 · Research draft for review**

[Paper](Draft-R573/paper/Four-Bits-and-a-Ruler.pdf) · [Study guide](Draft-R573/README.md) · [Reproduction receipt](R573-replay.txt) · [Public starting point at R572](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/scales-2027-01-02/Draft-R572)

## The shortest explanation

Give someone two versions of the same web at different sizes. They may keep four yes-or-no answers each time. Can they tell whether the strength of the fluctuations changes with size as predicted?

[Yes, for a particular scaling law](Draft-R573/Four.md). The person can even forget which web was larger. In the four-dimensional model two kinds of disagreement must occur equally often, pair by pair. In the three-dimensional model one must be more frequent. The proof shows why a fourth comparison is needed to retain the direction when the order is unknown. It counts binary comparisons under the specified measurement rules. It says nothing about how many bits it takes to build the apparatus.

A simulation of the four-dimensional model produced 109,847 positive and 109,934 negative results, with 980,219 zeros. The three-dimensional version gave 120,920 positive and 140,929 negative results. Each test used 1.2 million trials. Those are tests on simulated networks. The dimensions were built into them.

## The failure that taught us the most

[Finite sources](Draft-R573/Terminals.md) can have exactly the predicted variances and still fail the first test. Their distributions matter. Adding more source states can even make the error temporarily larger.

[Changing what gets recorded](Draft-R573/Gate.md) fixes this in the bounded case. Ask whether a squared reading crossed a randomly chosen threshold. The answer depends on the second moment alone. In five exact examples the imbalance vanished at every depth. A version using only finitely many fair draws also worked. The most conservative ceiling left one useful result per 163,840 trials on average in the four-bit version. Exactness and practical sensitivity must both be assessed.

A [different check](Draft-R573/Metric.md) uses a much richer record to reconstruct a candidate geometry. It recovered the held-out lengths on two calibrated meshes and rejected a modified network even though it had valid positive conductances. A [size-pair method](Draft-R573/Sweep.md) also removes the need to assume a probability law over sizes when the two samples are matched correctly.

## The point still missing

A linear network with independent local noise can reproduce the whole scale covariance. A [terminal replacement argument](Draft-R573/Terminals.md) explains when its sources must be Gaussian. This gives a constructive analogue and also shows that the data alone do not identify a gravitational origin. A volume meter with the wrong response or a changing gain can make a three-dimensional model pass the four-dimensional test.

The next decisive task is to identify the same observable from independent physical operations. Calibrate how volume is sampled, identify which difference can actually be read, check the noise model, and predict an unseen geometry with those calibrations frozen. The programme still needs a reason why physical dynamics should supply that particular instrument and law. The work does not establish the dimension or signature of spacetime, physical gravity or a completed theory of everything.

## Review status

The archive has 16 reproducible computational checks and 43 Lean statements. The main statistical arguments, comparison lower bounds and geometric reconstructions are written proofs for review. The supporting formal results include a real-line integral, a translation identity and the algebra of the comparison tests. The scripts use exact arithmetic and synthetic data. No new physical dataset or independent peer review is claimed.
