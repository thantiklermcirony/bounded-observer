# Physical sources and use of data

[Experiment](Experiment.md) · [Reproduce](Checks.md) · [Source-file comparison](sources.py)

These are measured phase means and their published bars. They are used in a retrospective test of an observational model. No laboratory or author named here has reviewed this analysis or endorsed its interpretation.

## Room-temperature diamond

* Joseph D. Minnella, Mathieu Ouellet, Amelia R. Klein and Lee C. Bassett, [Single-gate, multipartite entanglement on a room-temperature quantum register](https://doi.org/10.1038/s41565-026-02254-6), [figure 2d](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661294/#Fig2) and [figure 3c–f](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661294/#Fig3).
* Lee Bassett and Joseph Minnella, 2026, [Data for single-gate, multipartite entanglement on a room-temperature quantum register](https://doi.org/10.5281/zenodo.20969058), Zenodo. The seven MQC CSV files below are unchanged extracts from [source.zip](https://zenodo.org/records/20969058/files/source.zip?download=1), flattened into this folder, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The fits, explanations, computations and plotted reconstructions are new analyses.
* Source archive SHA256 is `abd872eb52b247074738c87416205e812234cc950a288a44bbc178ccb6d9acc9`. The folder for each CSV inside the archive is source/Fig_2/Fig_2_d or the corresponding source/Fig_3/Fig_3_panel.

| Trace | Data |
|---|---|
| Fig. 2d | [Spin 1](MQC_L1_q1.csv), [spin 2](MQC_L1_q2.csv), [spin 3](MQC_L1_q3.csv) |
| Fig. 3c,d | [Two parallel](MQC_L2_para.csv), [two sequential](MQC_L2_seq.csv) |
| Fig. 3e,f | [Three parallel](MQC_L3_para.csv), [three sequential](MQC_L3_seq.csv) |

The output is an electron probability. The ideal common phase enters on selected nuclear spins. The [experimental controls](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661294/#Sec14) use varying numbers of off-resonant pulse repetitions with approximate angle matching. Other spins can also accumulate phase, as discussed in the [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13661294.1/41565_2026_2254_MOESM1_ESM.pdf#page=26). The elementary phase call in this analysis is a model for the scan and need not be a literal pulse. The paper reports a million shots per point and photon shot-noise bars. The [processing code](https://github.com/penn-qel/parallel_entanglement/blob/baa90d18de014834154d0021616ca7e7560f5692/data%20processing/MWExperimentData.py#L273-L371) includes common calibration factors. Independent Gaussian standard errors for the tabulated outputs are not established.

## Superconducting device

* Zehang Bao, Shibo Xu, Zixuan Song and colleagues, [Creating and controlling global Greenberger-Horne-Zeilinger entanglement on quantum processors](https://doi.org/10.1038/s41467-024-53140-5), [figure 1c,d](https://pmc.ncbi.nlm.nih.gov/articles/PMC11470142/#Fig1). [Data release](https://doi.org/10.5281/zenodo.13785116), [pinned file](https://github.com/ZJU-zbao/ghz-60q-data/blob/401ccc15a252f076a1aacd252fc876b2a4634330/data/fig1.mat), [authors' plotting code](https://github.com/ZJU-zbao/ghz-60q-data/blob/401ccc15a252f076a1aacd252fc876b2a4634330/visualization.py#L26-L54). [MIT license and attribution](Bao-LICENSE.txt).
* [Bao60.csv](Bao60.csv) contains phi and the two rows of k_phi from fig1.mat, converted to decimal at 17 significant digits per value, preserving the input floating-point numbers when read as binary64. Its original file SHA256 is `ebf05fc18f88d65b25c19eedac727b961e1d336937ac8a38397a5c4185ef426a`. No spectral values are used to estimate the phase-use bound.

The [supplement, note 3.B.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11470142.1/41467_2024_53140_MOESM1_ESM.pdf#page=6) describes the echo, signed virtual phase layer and reversal. The signs follow a reference string. The two alternating strings can have the same ordinary total count, so ordinary occupation is the wrong score. The 122 phases use 60,000 shots per point on Processor I and readout correction involving the top 256 raw states. Ranking and correction can change the response. The k_phi bars have the same probability units as the plotted means. The estimator of those bars and the joint covariance of phase points are not established here. The authors' plotted spectral amplitudes need not exactly equal the Fourier magnitudes of their published means. The Nyquist endpoints are a single bin.

## Scope of the reproduction

The included traces are enough to reproduce this reanalysis. The optional [source check](sources.py) requires the two original files named above. It compares all rows and hashes locally. It does not download anything. None of the processing of the experimental raw counts is claimed as independently reproduced.
