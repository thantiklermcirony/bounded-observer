# Two photons give a numerical obstruction

**R171 · Published spectroscopy and a proposed comparison** · [Experiment calculator](index.html) · [Computation](cavity.py) · [Output](cavity.txt)

This calculation uses a real resonator spectrum to ask how much energy a hypothetical three-port operation would have to supply. It is a counterexample to applying exact costless mixing indiscriminately to interacting signals. It is not a measurement of the proposed gate.

## 1. What was observed

Kirchmair and colleagues report a superconducting storage mode with frequency $\nu=9.2747$ GHz and Kerr shift $\kappa=K/(2\pi)=325$ kHz. With the qubit in its ground state their model gives $E_n/h=n\nu-\kappa n(n-1)/2$ after subtracting vacuum energy. Here $h$ is Planck's constant and $\kappa$ denotes a frequency interval in this note, independent of the paper's notation for cavity decay. [Primary paper, Fig. 1 and Eq. 1](https://arxiv.org/pdf/1211.2228#page=2)

The supplementary spectroscopy gives a spacing of 163 kHz between the single-photon and two-photon **drive** resonances. This corresponds to half the transition anharmonicity. Doubling the rounded spacing gives 326 kHz, consistent at the stated precision with the main parameter. These numbers come from the same experiment. The difference is not a confidence interval. [Supplement, Fig. 2a](https://arxiv.org/pdf/1211.2228#page=9)

## 2. What the three-port hypothesis predicts

Use three identical independent copies of this spectrum and put two excitations in a single port. Compare with the ideal mode rotation of [Fock](Fock.md) after turning off all couplings at readout. The one-particle probabilities are $p_i=1/9,4/9,4/9$. In the normalized two-boson output from the same incident mode, the probability of both in one port is $\sum p_i^2=11/27$. The probability of two different ports is $16/27$.

When together, the energy is $h(2\nu-\kappa)$. When separate it is $2h\nu$. Hence

$$
 \boxed{\frac{\langle E_{\rm out}\rangle-E_{\rm in}}h=\frac{16}{27}\kappa\ \simeq\ 192.6\ {\rm kHz}.}
$$

This is an energy divided by $h$, not a new spectroscopic line or a power. Using the rounded supplementary spacing gives 193.2 kHz. Only levels zero through two are used. In the noninteracting limit the cost vanishes.

With exact total number two and no energy contribution by the device or environment, separation is impossible in this model. Squared overlap with the ideal state is then at most **11/27**. More generally let $w$ be the available mean energy per trial divided by $h$ in matching frequency units. For $0\le b=w/\kappa\le16/27$, the squared overlap is at most

$$
 \left(\sqrt{(11/27)(1-b)}+\sqrt{(16/27)b}\right)^2 .
$$

Resolve the ideal state into its normalized together and separate projections. Any actual state has separate probability at most $b$. Positivity bounds the cross term by the geometric mean of the two weights, giving the formula. The bound is sharp as an energy-only constraint. It does not guarantee a unitary implementation with a particular controller.

## 3. An experimental trap

The number restriction matters. Admit a little vacuum into the target state and the missing carrier energy can hide the entire excess in a mean-energy check. The required fraction is

$$
 \eta=\frac{(16/27)\kappa}{2\nu-(11/27)\kappa}\simeq 10.38\ \text{parts per million}.
$$

This mixture satisfies an expectation constraint. It need not be obtainable by a closed energy-preserving dynamics. Discarding trials with photon loss could make a costly transformation look free.

In the zero through two sector record the **unconditional** mean total number $\bar n$ and the probability $P_2$ of double occupation of one port. Then

$$
 \Delta E/h=\kappa(1-P_2)-\nu(2-\bar n).
$$

The replay checks this identity on 1,771 mixtures. A real test also needs the actual three spectra, residual coupling, phase coherence, changes to the qubit, control work, lost radiation, population above two and measurement uncertainty. A number measurement alone does not certify the ideal coherent transformation. The laboratory comparison would test the energy account and the mixer assumptions. Existing quantum mechanics gives this same energy balance.
