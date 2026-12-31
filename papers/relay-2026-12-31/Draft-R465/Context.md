# Earlier results and what is at stake here

**R465 · Literature and scope**

## The physical motivation

Reconstructing acoustic speeds from a finite box is a real problem in lattice dynamics. [Royo, Hahn and Stengel, equation 12](https://arxiv.org/pdf/2004.08875#page=3) discuss the role of spatial moments when computing sound velocity in piezoelectrics. Their interactions include physical multipolar effects. We study positive matrix link energies in an ideal translation-invariant network. Real force-constant matrices need not belong to this subclass. No material data have been fitted or predicted here.

[Korotyaev and Saburova](https://arxiv.org/pdf/1808.07762#page=6) give a framework for magnetic phases on periodic graphs. Their [effective-mass analysis](https://arxiv.org/pdf/1502.02989#page=7) relates low-frequency curvature to edge indices. [Rueckriemen](https://arxiv.org/pdf/1101.6002#page=16) uses spectra over twists to recover structural information about quantum graphs. The [earlier R337 result](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-29/Inside-R337/Winding.md) counts phase settings under a hard support promise and full matrix access. R465 asks about the accuracy attainable with a weaker moment bound and a finite number of physical wave steps.

## Which bounds come from established methods?

* [Aharonov, Massar and Popescu](https://arxiv.org/pdf/quant-ph/0110004#page=3) study discrimination of Hamiltonians with controls. The standard propagator estimate is also in [Gilyén et al., Lemma 61](https://arxiv.org/pdf/1806.01838#page=53). [Limit](Limit.md) supplies the long bond and nearby pairs of wave devices, then applies the usual hybrid argument.
* [Lin and Tong](https://arxiv.org/pdf/2102.11340#page=11) use Fourier sampling of evolution amplitudes in energy estimation. [Return](Return.md) and [Sector](Sector.md) use specific scalar series for a squared frequency. Their single-launch scores should be distinguished from coherent repeated access.
* [Kothari and O'Donnell, Theorem 1.1](https://arxiv.org/pdf/2208.07544#page=2) supply the estimation step used in [Readout](Readout.md). The ability to run an experiment coherently and undo it matters. [Tang and Wright](https://arxiv.org/abs/2507.23787) explain the general inverse-access issue. Here the vertex-edge sign reversal supplies the inverse.
* The powers in [Main](Main.md) parallel the rates for estimating means with limited moments in [Blanchet, Szegedy and Wang](https://arxiv.org/abs/2401.07497). Squared displacement converts an order $2+\delta$ moment into order $1+\delta/2$. The model starts from an unknown wave step. The work required here is to obtain the appropriate moment control and interference readings from those steps, and realize the lower bounds inside the same physical family.

## What remains for review

Review the projected winding, the finite second-difference estimate, the cost of estimating the Fourier pairs and the two matched counterexamples together. The general cost theorem depends on the cited quantum mean result. It does not rely on an experimental device, a biological analogy or a claim of priority. A reader can separately test the simpler [echo](Echo.md) and [patch](Small.md). The source of the moment bound, the boundary coupling and the infrastructure for coherent measurements remain physical questions.
