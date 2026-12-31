# Frozen analysis choices for ETH's single-ion archive

**R533 · Local analysis plan made after reading the paper and archive description and before downloading or inspecting outcomes.** This is a retrospective secondary analysis. No public registration or prospectively collected data are claimed.

Sources are the [ETH dataset and row convention](https://tiqi.ethz.ch/publications-and-awards/public-datasets.html), [Leupold et al., Table I and Supplement VIII](https://arxiv.org/pdf/1706.07370) and [journal paper](https://doi.org/10.1103/PhysRevLett.120.180401). This plan concerns the raw archive ExpDataYuOh.csv.zip. Use the authors' omitted-row marker and assign bright at six photons or more. Do not concatenate rows. Report parse or convention issues. The site describes pairs of a ray number and count. The paper reports removal of long dark runs at acquisition. Those cannot be restored.

## Two tests fixed before inspecting outcomes

Within every unflagged row skip the first pair to avoid an initial-state boundary. Use the next 996 pairs as 249 consecutive disjoint four-reading windows, dropping incomplete windows. This stays inside the nominal 1,000-measurement minimum. The first three ray labels must be A,B,A with A and B distinct and neither numbered 2. Exclude orthogonal pairs based on Table I. Code 2 is excluded from the geometry-dependent tests because its printed direction in the preprint duplicates code 5 despite a different name and pulse. The fourth label is unrestricted. Keep both directions of a first-to-last change. When the endpoints differ, let Y be one for a bright middle answer, zero for dark.

* Test 1. Under the ideal sharp-state-update model Y is fair among all qualifying changes. Compare the pooled count to an exact two-sided binomial with parameter 1/2.
* Test 2. Can recorded context predict that same middle answer on held-out rows? Train on the first half of unflagged rows rounded down. For each (A,B,first brightness,fourth ray,fourth brightness) predict the most frequent Y. Break ties and absent keys with dark. Freeze those predictions and count accuracy on the remaining rows. Compare with 1/2 by a one-sided exact binomial upper tail.

Use probability threshold 0.005 for each, total nominal risk at most 1% under the ideal model with exogenous labels, sign-blind sampling and stable branch maps. These are exact null diagnostics under that model. Real curation and detector errors make physical interpretation conditional. Test 2 uses future information as a probe of residual dependence, not a causal prediction available before measurement. Report two-sided exact 99% binomial intervals as scale indicators. The two tests can overlap.

## Controls reported regardless of the outcome

Compare the change frequency after a bright first result with the ideal value 2x(1-x) by squared overlap x. Include orthogonal pairs and same-setting triples separately as zero-change controls. Show the middle fraction separately by orientation and data half. Include code 2 as a sensitivity using the natural minus direction (1,0,-1), compare a live threshold of five, and report a descriptive all-starts version within the same interior region. Do not interpret overlapping windows as independent. Any additional exploration must be identified as such.

The exact equality follows from P_opposite (Q_0+Q_1) P_first = 0. It tests the ideal measurement model. It is shared with ordinary projective quantum mechanics and cannot uniquely support a theory of the universe. The particular decoded seeds and four-reader protocol are not being tested in this dataset.
