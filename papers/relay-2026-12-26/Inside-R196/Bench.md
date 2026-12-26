# How much does the line follow the qubit?

**Daniel John Murray · Bounded Observer · R196 · Published-data check**

[Guide](README.md) · [Offline calculation](bench.py) · [Saved results](bench.txt) · [Experimental source, Fig. S2](https://arxiv.org/pdf/1801.10167#page=20)

In a microwave crystal, changing the frequency assigned to one qubit by 97 MHz moves a measured transmission peak by about **44.4 MHz**. Using the published circuit parameters, the lossless model predicts a shift of 45.1 MHz. The interesting quantity is the ratio. In a closed model it measures the average share of the state carried by that qubit as the frequency is swept.

The comparison uses three published experimental traces and the authors' tuning assignments. Those assignments and the couplings were obtained with the aid of a model. The transmission peak is a useful check on the scale of the prediction. It cannot independently certify a perfectly sharp state or a new law of nature.

## 1 · A slope with a physical meaning

Use frequencies divided by $2\pi$ when starting with angular frequencies. Report all matrix entries in GHz. In the one-excitation sector put the swept qubit first, with frequency $e$. Keep the rest $K$ and the coupling column $v$ fixed.

```math
 H_e=\begin{pmatrix}e&v^\dagger\\v&K\end{pmatrix}.
```

If $x_j$ are the bath frequencies, write $w_j$ for the squared couplings to those modes. For a simple eigenvalue $E$ away from the bath spectrum the eigenvector equations and normalization give

$$
 E=e+\sum_j\frac{w_j}{E-x_j},\qquad
 Z=\left(1+\sum_j\frac{w_j}{(E-x_j)^2}\right)^{-1}
 =\frac{dE}{de}.
$$

The last equality follows by differentiation. The number $Z$ is the qubit probability in that eigenstate. The slope across an interval is the **average** of $Z$ on the same branch. A drive matrix element proportional to the qubit amplitude would instead scale as $\sqrt Z$ in this sector. [Sundaresan and collaborators, Eqs. (S30)–(S31)](https://arxiv.org/pdf/1801.10167#page=31) discuss that distinction in a single-qubit approximation.

## 2 · Three peak locations

The [published circuit model, Eqs. (S2)–(S8)](https://arxiv.org/pdf/1801.10167#page=17) has 16 sites in an open chain. For distances zero through five the hopping entries are $(9.3272,0.7288,-0.0344,0.0178,-0.0034,0.0014)$ GHz. Other entries vanish. The swept second qubit is coupled to site 9 with strength 0.55 GHz. The first qubit stays at 4.5 GHz, coupled to site 8 with strength 0.505 GHz. We used the [authors' fitted parameters](https://arxiv.org/pdf/1801.10167#page=21) with no further adjustment.

| Swept $e$ | Highest plotted marker near the peak | Closed eigenvalue | Model $Z$ | Lossy transmission peak |
|---:|---:|---:|---:|---:|
| 7.9410 | 7.5842 | 7.5836 | 0.5132 | 7.5838 |
| 7.9875 | 7.6062 | 7.6063 | 0.4667 | 7.6067 |
| 8.0380 | 7.6286 | 7.6286 | 0.4155 | 7.6291 |

The endpoint slopes are **0.458** from plotted markers, **0.465** from the closed model and **0.467** from the lossy calculation. Integrating the closed-model qubit weight over this sweep gives 0.464522 after division by the tuning interval. The [replay](bench.py) compares a direct eigenvector calculation, the bath sum and numerical differentiation. It also checks the average by quadrature.

For the open model we maximize the magnitude of the end-to-end matrix element of $(fI-H_e+iD)^{-1}$ in the neighborhood of each line. The diagonal halfwidths in $D$ are 0.0005 GHz on both qubits and 0.004 GHz on every crystal site, with an extra 1 GHz at both ends. This is the weak-drive model in the supplement. A nonuniform loss matrix and a transmission amplitude between different sites make this a different observable from the closed qubit weight.

**An omitted part matters.** Removing the detuned qubit altogether lowers the calculated closed line by 6.2 to 7.4 MHz. Keeping it gives all three closed frequencies within 0.7 MHz of the chosen markers. The authors explicitly discuss this shift in [note S10](https://arxiv.org/pdf/1801.10167#page=37). The numerical proximity here has no assigned statistical significance.

## 3 · How to check the figure reading

The [Fig. S2b legend and caption](https://arxiv.org/pdf/1801.10167#page=20) assign opposite colors to the two tuning values. We use the **in-panel legend**, red at 7.941 GHz and blue at 8.038 GHz. This agrees with the model curve locations and the middle trace in panel a. The caption ordering would give a negative endpoint slope. The surrounding text quotes 7.605 GHz for the middle bound state. Our highest experimental marker lies near 7.6062 GHz. A plotted maximum, a fitted resonance and a closed eigenvalue need not coincide.

Within 7.54–7.68 GHz we select the experimental dot with the greatest vertical coordinate in each trace. No theoretical line is used to move a dot. The dots are spaced by about 0.4 MHz. In the figure's own coordinate system the horizontal scale is 216 units per GHz. The left tick at 7.5 GHz is at 25.145 in panel a and 155.145 in panel b. Subtract the dot radius 0.5 from the right edge of each circular path before conversion. The saved coordinates are in [bench.py](bench.py). Additional printed digits allow arithmetic checks.

The default run uses only Python and NumPy. To repeat marker extraction from a local copy of the [original PDF](https://arxiv.org/pdf/1801.10167), run

~~~console
python -B bench.py --pdf /path/to/1801.10167.pdf
~~~

The optional check verifies the PDF digest before reading vector markers from form object 893. The script includes no paper download. It is specific to that file version. Neither the plot nor the paper provides the raw traces and calibration covariance used for a full error analysis here.

## 4 · A separate, testable prediction for a local probe

Select a mathematical Lorentzian smoothing halfwidth $\eta$. For a probe on the swept qubit itself, define

```math
 R_\eta(E,e)=-\eta\,\mathrm{Im}\,\langle 0|(E+i\eta-H_e)^{-1}|0\rangle.
```

The Schur complement gives

$$
 \max_e R_\eta(E,e)=
 \left(1+\sum_j\frac{w_j}{(E-x_j)^2+\eta^2}\right)^{-1}.
$$

This assumes the optimum bare frequency can be reached. In the closed 18-mode reconstruction with $\eta=2$ MHz the maximum is about 0.467 at 7.60635 GHz. At a coupled bath mode near 7.80013 GHz it is about 0.000122. Here the same qubit is driven and read out, and the smoothing is uniform. These two values are predictions of the reconstructed model. They have no direct identification with the measured end-to-end transmission heights.

An independent test would calibrate the bare control separately, verify that changing it leaves $v$ and $K$ fixed, and measure the qubit's own spectral weight while tracking the same line. A finite crystal has discrete bath modes. Three peaks in that device cannot settle the existence of a continuous spectral gap in an infinite medium.
