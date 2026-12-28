# A bond that supplies its own reference

**Technical appendix to [Reading a network without timing its switches](Read.pdf)**

[Source](web.py) · [Integer results](web.txt) · [Physical wave simulation](lab.py) · [Numerical results](lab.txt) · [Lift lemmas](Embed.lean)

## What is given to the constructor?

The input is a unit four-site complete graph, oriented bonds, the launch address $e$ and two marked addresses $f,g$. The same sign controls are used on both. The constructor needs their addresses and the incidence data. It never takes a shape, tree sum, spectrum or table of answers as input. See the functions **terms** and **generate**. The function **classes** first enters when testing the output.

The physical graph differs when the marked addresses change. In particular $f,g$ are used at six transitions and $e$ at two, in addition to input and output labelling. This is a compiled computation, with a rule for constructing a member of a family. Treating it as a device that discovers the unknown wiring of a separate specimen would overstate the result.

## Reconstructing the links

Use zero-based numbering. The small signal is ordered $01,02,03,12,13,23,0,1,2,3$. Write $a=10m+i$ for memory $m$ and signal $i$. The large graph's sites are $120j+4a+2s+r$ for layer $0\le j\le16$, sign $s$ and copy $r$ in $`\{0,1\}`$. Each large graph has $2040$ sites and $20400$ undirected edges. The physical incidence wave has $22440$ coordinates. Labels such as “sign” are addresses. All physical couplings are unit incidences.

The encoded unit vectors at one address are $u(s,r)=(-1)^s/2$ and $w(s,r)=(-1)^{s+r}/2$. All cross-layer links are specified in Sections 5 and 6 of the paper. More explicitly, a nonzero entry $`k=(4V_j)_{ba}`$ connects a source with sign $s$ to target sign $s\oplus[k<0]$. For $|k|=2$ connect all copy pairs. Otherwise match $r$ to $r\oplus h$. Choose $h=0$ from transition three onwards. On the first two transitions choose

```math
h=[k<0]\oplus[j=2\text{ and }i\in\{3,4,5,8,9\}] .
```

Here $i$ is the input signal. The matching has no effect on $u$ and contributes the extra sign $(-1)^h$ on $w$. The square at each end connects the two signs at fixed copy and the two copies at fixed sign. Within each end layer, join all pairs of sites with equal signal and different memory. There are ten end-layer neighbours and ten across the adjacent layer. All intermediate sites have ten in each direction.

The support of the odd entries on bonds is the complete tripartite graph on disjoint pairs $(0,5),(1,4),(2,3)$. On sites it is the all-ones matrix. Magnitude-two entries vanish on $w$. Thus all $w$ inputs at layer zero map at layer one into the span of the three pair sums and the site sum for each memory. The second transition kills that entire span. At layer one the only other terms of the Laplacian on that span are diagonal and backward to layer zero. At layer zero square adjacency acts as $-2$ and the complete inter-memory links cancel. This proves confinement for any number of powers, including returns. Omitting the special matching would require a separate proof.

## Classwise changes to conductance

Let every link crossing step $j$ have the same conductance $a_j>0$, $1\le j\le16$, and every internal link in end layer zero or sixteen have conductance $a_0$ or $a_{17}$ respectively. Multiply incidence rows by the square roots of conductance. The compressed path matrix $K$ now has entries

$$
K_{jj}=10(a_j+a_{j+1}),\qquad K_{j-1,j}=K_{j,j-1}=-4a_j .
$$

All other entries vanish. Each cancellation above still holds. The launch edge contributes an extra factor $\sqrt{a_0}$ in amplitude. Strict diagonal dominance gives positivity. The product of the sixteen off-diagonals is nonzero, so the first nonzero Taylor term persists. No fixed lower bound on the rate of detection is asserted as rates approach zero. The formula concerns each fixed graph. Time-dependent changes during a run are a separate question.

By contrast, with star marks $(0,1,2)$, launch on the oriented edge $(0,2)$ and remove just edge $(0,120)$. Let $d$ be the launch endpoint difference on physical sites and $\mathcal L'$ the modified Laplacian, including its changed diagonal. The exact calculation gives

```math
((\mathcal L')^{16}d)_{1920}=-22415223595008.
```

Site 1920 belongs to memory zero. No earlier power can reach that layer. The wrong output amplitude therefore has a nonzero term of order $t^{33}$, independent of floating-point simulation.

## What the detector must do

Readout uses orthogonal projections. For one trial count all final-layer **sites** as a conclusive event. They are disjoint from every edge. Site numbers decode both the signal and the answer. For a repeated trial first test the entire terminal subspace, the original physical launch bond and the full complement, retaining the whole complement coherently when neither detector fires. A terminal hit can be refined into the individual sites. The proof in Section 7 requires no history of individual misses. A detector that separately measures every intermediate address would perform a different experiment.

For a coherent four-site preparation $u_0$, the final amplitude uses the cosine series instead of the sine series. The first contributing Laplacian power is again sixteen. Averaging the squared amplitude over time gives $\sum_k\sin^4(k\pi/18)/162=1/24$. This larger mean consumes an extra preparation. Neither first-trial mean gives the expected number of monitored tests, since a miss alters the state.

For the single-bond input, a terminal hit restores the **encoded signal address**. The physical excitation is now in a different part of the network. The computation makes no claim of a perpetual stable memory. A projective reading, a prepared state and an external decision to check still appear in the description.

## One possible experimental check

Select the graph, bond orientation, measurement convention and coupling scale before running trials. Independently construct the graph from the numbered specification. Count terminal hits, misses and wrong labels separately, with every launch in the denominator. First establish timing and background rates on separate calibration data. Varying the read time predicts a common arrival curve across shapes. Test the specified missing-link and raw-site controls without fitting separate scales to their outcomes.

At time 21.5 the ideal star gives a correct arrival probability about 0.03402. The missing-link star gives a combined wrong-label probability about 0.000302. These are different quantities. At that latter rate roughly ten thousand independent launches give a 95 percent chance of seeing at least one wrong label, by $1-(1-p)^n$. This is a scale estimate under zero background. No sample size for a real apparatus follows without a measurement-error model. Even a perfect match would support the implementation and wave description in that apparatus. It would leave the origin of those laws open.
