# The memory needs a partner for every charge it reads

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Earlier quantum reader](../../R71/Signal/Robust.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Read.lean) · [Compiler](Lean-log.txt)

The eight-pair R71 memory was assumed to start in a coherent state and end in a joint Fourier measurement. Suppose the observer must conserve the total charge of each rotor species. With just those eight pairs and charge-invariant ancillary systems, **every phase signal in the register alone is unreadable**. Even losing access to the charge exchange of one bit defeats the original worst-case guarantee.

There is a finite alternative. Give each sensing pair a partner that carries the complementary charges at the same station. Two explicit positive Hamiltonians prepare the memory and write its result. They return the charged pairs to their starting configuration and leave the full outcome plus two separately readable copies of the inferred label in neutral storage. A material clock can trigger both interactions.

We prove two claims with different scopes.

- **At one station**, the state transformation is exact on an arbitrary incoming register, even one entangled with its surroundings. It preserves each combined species charge. It applies to a spatially local apparatus if all its inputs and couplings are at that site.
- **In the R71 collective model**, we include the cost of the partner, quantum timing, preparation, transfer and every later return of the switching interaction. For any chosen observation time $s\ge1/4$ the chance that either label is wrong or the charged register is outside its reset state is below $6\times10^{-9}$ under specified controls. The R71 rotors are homogeneous modes. This quantitative application retains that restriction. The transfer alone does not localize a distributed quantum state.

## 1. A charge obstruction that survives granting perfect preparation

The register basis is $|n\rangle$, $0\le n<256$. Bit one at position $j$ places the excitation in the positive rotor of pair $j$, bit zero in its negative rotor. The comparison state once the source leaves the response region is

```math
|\psi(C)\rangle=\sum_n a_n e^{-2\pi i\,800nC}|n\rangle,\qquad
a_n=c_n/Z,\qquad c_n=[z^n]\,(1+z+\cdots+z^{31})^8,\qquad Z^2=\sum_n c_n^2 .
```

The amplitudes have support $0,\ldots,248$. The symbol $C$ is the two-region integral defined in [R71](../../R71/Signal/Robust.md). Assume the only input to the decoder that depends on the hypothesis is the completed register. Auxiliary states are independent of the hypothesis. This excludes querying the source, clock or gravity for another estimate.

If a charge is conserved by the decoder, the initial auxiliaries are invariant under its phase rotations and outcomes are indicated by invariant projectors, the effects on the incoming register commute with that charge. Indeed, rotate the input and all auxiliaries by the same phase. The rotation passes through all operations and leaves the probabilities unchanged. This also covers adaptive controls implemented through invariant records. If all species obey this restriction each joint charge eigenspace in the input code is one dimensional. The probabilities depend only on $|a_n|^2$, independent of $C$. The four equal-prior hypotheses can then be identified with probability at most $1/4$ in the comparison model. An isolated apparatus respecting these symmetries cannot even prepare the pure input from definite charges. The obstruction persists if we grant that preparation.

**One missing exchange.** Suppose only bit $j$ is inaccessible in this sense. The admissible effects see the two blocks with $n_j=0$ and $n_j=1$. Grant all operations within each block. For two hypotheses let $p_z$ be the sum of $a_n^2$ in block $z$ and let

```math
b_z=\sum_{n_j=z} a_n^2 e^{2\pi i\,800 n(C_2-C_1)} .
```

The difference between the two subnormalized pure-state matrices in that block has trace zero and squared trace norm $4(p_z^2-|b_z|^2)$, by expansion on the two-vector span. Projecting onto its positive eigenspace maximizes the probability advantage. The best equal-prior binary error is therefore
$$
e_j=\tfrac12\sum_{z=0}^1\left(p_z-\sqrt{p_z^2-|b_z|^2}\right).
$$

Any four-label decoder induces a binary test on a chosen pair, so at least one label has error at least $e_j$. The R71 uniform state distance from the ideal comparison is below $3.74\times10^{-5}$, including entanglement with the other degrees of freedom. Probabilities for measurements of the register alone differ by at most that much. For the following witnesses no phase bias is used. Each value lies **inside** the attained response interval by continuity and the [enclosed endpoints](../../R71/Signal/results.txt).

| Missing bit, least significant first | Two values of $10^6 C$ | Conservative error floor for at least one input |
|---:|---:|---:|
| 0 | 314 and 952 | 0.05750 |
| 1 | 662 and 975 | 0.14601 |
| 2 | 295 and 451 | 0.12132 |
| 3 | 450 and 684 | 0.01276 |
| 4 | 467 and 662 | 0.00437 |
| 5 | 313 and 450 | 0.00213 |
| 6 | 314 and 450 | 0.00093 |
| 7 | 314 and 450 | 0.00094 |

The [interval calculation](results.txt) uses exact integer weights before rounding the trigonometric sums outward. Losing the two lowest bits together gives an exact ambiguity in the comparison model. Choose $10^6 C=675$ and $987.5$, two different hyperbolic alternatives. The relative phase depends only on $n$ modulo four. It is constant within every accessible block, so the two dephased states agree exactly. These obstructions refer to the specified encoding and unavailable exchange. Other signal preparations could use different charge directions.

## 2. A finite relative encoding

At each bit put a sensing pair $S$ beside an inert pair $A$ with the same species and matched free energy. Use

$$
|0_L\rangle=|01\rangle_S|10\rangle_A,\qquad
|1_L\rangle=|10\rangle_S|01\rangle_A.
$$

The conserved quantities are the sum of the two positive-rotor momenta and the sum of the two negative-rotor momenta, separately for each bit. Each equals one on the entire code. We now allow exchange between matched sensor and reference modes. If every individual mode momentum must remain separately fixed, this change of apparatus is forbidden and the obstruction remains. Neither auxiliary pair by itself needs a phase standard. Within the code a matrix unit $|1_L\rangle\langle0_L|$ shifts the sensing momenta by $(1,-1)$ and the partners by $(-1,1)$. Products of such units, their adjoints and diagonal occupations realize all code matrices with exact charge conservation. Gate phases are fixed couplings expressed in this relative basis.

This choice has an energy minimum under specified assumptions. For free rotor energy $2g_j p^2$ and integer combined charges $(a,b)$, the complementary free energies in units $2g_j$ are $(a-1)^2+b^2$ and $a^2+(b-1)^2$. Equality requires $a=b$ and the common value is $a^2+(a-1)^2\ge1$. This minimum is attained here. Each bit occurs in both states while its other input bits are fixed. Thus a fixed-sector encoding with this one-partner design and degenerate free energies costs at least $2G$ extra, $G=\sum_jg_j$. More generally, a fixed-sector companion for all 249 nonzero input words must carry at least 249 orthogonal complementary charge patterns. The eight binary partners have room for 256. These statements need not hold for a different charge group, encoder or spectrum.

## 3. Prepare, transfer and keep the result

Denote the encoded all-zero word by $|0\rangle$. The initial raw scratch cell has 257 orthogonal neutral states, a blank and 256 values. Two neutral label cells each have a blank and four possible answers. Their free Hamiltonian is degenerate. This is an isolation and storage assumption. In particular the blank states are a resource.

**Preparation.** Write $|a\rangle=\sum a_n|n\rangle$. Let $`v=(|0\rangle-|a\rangle)/\||0\rangle-|a\rangle\|`$. The positive generator $K_p=\pi |v\rangle\langle v|$ gives the reflection $e^{-iK_p}|0\rangle=|a\rangle$. It acts on the charged code and leaves the neutral cells untouched.

**Writing.** For an outcome $m$, compute $D(m)$ as the nearest R71 interval to $1250m/256$ in millionths, using period 1250 and a fixed tie rule. Define

$$
|f_m\rangle=16^{-1}\sum_n e^{-2\pi i nm/256}|n\rangle,\quad
|i_m\rangle=|f_m\rangle|\perp,\perp,\perp\rangle,\quad
|o_m\rangle=|0\rangle|m,D(m),D(m)\rangle.
$$

All 512 input and output vectors are orthonormal. The local generator is

$$
K_w=\pi\sum_{m=0}^{255}|b_m\rangle\langle b_m|,\qquad
b_m=(i_m-o_m)/\sqrt2.
$$

Its exponential exchanges the two sets vector by vector and acts as the identity on their orthogonal complement. Its operator norm is $\pi$. This implements the entire Fourier readout and both label writes coherently. The raw cell retains which of many outcomes gave that label. The formula does not erase information. The code and all matched partners reset exactly in the ideal transformation. An additional run needs fresh scratch space, clean labels and a new clock cycle.

Each label cell alone has a diagonal reduced state because the other cells carry orthogonal records. Both agree even when the inferred answer is wrong. The map copies a function of an orthogonal outcome, leaving the complex amplitudes in the joint output. It cannot produce two copies of an arbitrary quantum input. For any alternative local register dimension the same construction works with that dimension's orthonormal read basis and specified report function. This is a finite many-mode interaction at a single processor. We assume the ability to engineer the displayed bounded couplings. A circuit restricted to small-body terms and finite routing time would require an additional implementation.

## 4. Replace an external schedule by the material clock

Here we test the transformation in the [R71 reduced system](../../R71/Signal/Dynamics.md), keeping the [uncertain-speed parameters](../../R71/Signal/Robust.md). This is an explicit extension of its reduced Hamiltonian. It assumes that the memory can access the clock coordinate $T$. A new four-dimensional microscopic action for these gate operators is outside this calculation.

Let $`\Gamma|n\rangle=(2\pi\,800n-G)|n\rangle`$ in the matched code. In each conserved $\lambda$ sector use

```math
H=\frac{\lambda V}{4}+\frac1\lambda
\left[\frac{p_T^2}{2V}+\frac{p_u^2}{2M}+M W(s,u)
+4G+\Gamma F_*(u)+h_p(T)K_p+h_w(T)K_w\right].
```

Here $`M=2^{88}, V=2^{112}, g_j=\pi\,800\,2^j`$, and $W$ and $`F_*`$ are the R71 potential and compensated response. The partners add $2G$ to the earlier baseline. The charged term is at least $3G$ in every code state. For a pulse beginning at $a$ with width $l$ use

$$
h(T)=l^{-1}[1-\cos(2\pi(T-a)/l)]
$$

on $[a,a+l]$ and zero elsewhere. The preparation uses $a=0,l_p=1/2048$. The write uses $a=15/64,l_w=1/128$. Both have unit integral, maximum $2/l$ and Lipschitz constant $2\pi/l^2$. The new terms are bounded and nonnegative. They give a bounded perturbation of the [common-form evolution](../../R71/Signal/Dynamics.md) on any finite time interval, with the same form domain. The narrow preparation pulse is expensive. The instantaneous memory contribution inside the brackets is at most $5G+2\pi/l_p$.

The two gates depend on $T$ alone. The gravitational area time $s$ still appears in $W$ as in R71. The clock now receives the force $-\sum h_j'(T)K_j/\lambda$. In particular a controller that could do work without affecting the dynamical clock has not been inserted. The energy derivative is still $2M\langle W\rangle/\lambda$ and the longitudinal rate is $-1/4+H_m/(V\lambda^2)$ with $H_m$ the entire bracket. There is no extra prescribed pulse as a function of $s$ in this Hamiltonian.

**Scale checks.** The added gates divided by $V$, even including the full register energy, are bounded by $6.20\times10^{-28}$ before the factors of $\lambda$. The change of clock momentum in norm through $s=1/4$, divided by $V$, is bounded by $4.01\times10^{-27}$ from the integrated force norm. These estimates concern the explicit new terms. To check radial recoil one can also use the [R71 relative-energy calculation](../../R71/Signal/Bound.md) with a vector-valued radial state. The only extra radial force is $`-\Gamma F_*'/\lambda`$. Both gates commute with radial multiplication and momentum. They need not commute with $\Gamma$. In the derivative of the radial kinetic energy their contribution vanishes, leaving the symmetrized force term bounded using $`\|\Gamma\|\le G`$ as before. In detail the kinetic term adds
$
-\frac{1}{M\lambda}\operatorname{Re}\langle (P-v)\psi,\Gamma F_*'(u)\psi\rangle
$
in the modulated energy derivative, exactly bounded by the R71 coefficient with $P=p_u/M$ and signed center speed $v$. This argument uses a commutator with the radial kinetic energy directly, avoiding a claim that $\Gamma$ is constant while the gates operate. The small readout error below follows by comparison in state norm, without inferring an unbounded energy from a small norm error.

## 5. Joint preparation and transfer error

Take the same initial clock and gravitational packets as R71, with $d=V2^{-68}=2^{44}$, $\eta=2^{-67}$ and $|1/\lambda-1|<\eta$. Start with all logical bits zero and all storage blank. Compare with the following product evolution conditional on $\lambda$.

1. Let the area and radial subsystem evolve with the common baseline, no radial forces from the memory and a free material clock.
2. In the finite register alone replace $h_j(T)/\lambda$ by $h_j(s)$, use the comparison phase generator $`\Gamma F_*(x(s))`$ after preparation and omit that generator during preparation. Here $x(s)$ is the outward R71 center trajectory.
3. Once the center leaves the sensing region the comparison phase stops. It has left by $15/64$ in all four settings. The write pulse takes the resulting state to the output words before $s=1/4$.

In this comparison the radial state, conditional on $\lambda$, is independent of the memory. For time evolution under the actual Hamiltonian the norm difference is bounded by the integral of the generator mismatch applied to the comparison state, by differentiating the two evolutions in the interaction picture. This accounts for entanglement and clock recoil without replacing the clock in the actual dynamics.

The individual error amplitudes through $s=1/4$ obey the following bounds.

- **Signal.** Over the whole interval, replacing $`\Gamma F_*(u)/\lambda`$ by $`\Gamma F_*(x(s))`$ costs at most $3.74\times10^{-5}$ by [R71 section 4](../../R71/Signal/Robust.md). That proof uses the norm of the scalar profile mismatch on the common radial state. It therefore applies also with any normalized, possibly time-varying charge and neutral-register state multiplying that radial state. The extra baseline changes only a common phase conditional on $\lambda$.
- **Prompt phase.** Dropping the center phase during preparation costs at most $264 G(6.06/1.3)^4 l_p^5/5<4.44\times10^{-7}$. This uses $x(s)\le6.06s$ and $`|F_*(x)|\le264(x/1.3)^4`$. It bounds the missed phase for arbitrary intermediate states of the preparation pulse.
- **Clock.** The free comparison packet has rms timing error $\sigma_T\le\pi/(2d)+\eta$. Its momentum support gives this bound by $T(s)=T(0)+s p_T/(V\lambda)$. Lipschitz continuity and $\int h_j(s)ds=1$ bound both pulse errors together by

```math
\pi\left\{\tfrac14(1+\eta)\sigma_T[2\pi/l_p^2+2\pi/l_w^2]+2\eta\right\}<1.86\times10^{-6}.
```

- **Fourier tail.** The ideal error amplitude is below $3.44\times10^{-5}$ by [the earlier Fourier bound](../../R71/Signal/Robust.md). For that bound the calibration offset is taken to be zero. The ideal comparison output includes all Fourier outcomes, including its wrong ones.

The success projector requires the original charged word and both correct reports together. The error event is its complement. The sum of the amplitudes bounds the norm of the component outside that projector.

## 6. Why the record can survive a returning source

Simply claiming that the pulses have ended at the center of the moving clock packet would neglect its tails. Also the source can later return to the sensing region. Begin a second comparison at $s_0=1/4$ from the first comparison's state. Restore the full radial interaction $`\Gamma F_*(u)`$ thereafter and omit only the two gates. The neutral record projectors and the definite reset word now commute with this entire evolution, even if the source re-enters. The clock stays free conditional on $\lambda$. We can bound the cost of every subsequent encounter with either gate.

In the $T$ representation its free amplitude, up to phase, is

```math
\psi(T,s)=\frac1{\sqrt{2\pi}}\int_{-d}^d
a(y)e^{i\Phi(y)}dy,\quad
a(y)=d^{-1/2}\cos\!\frac{\pi y}{2d},\qquad
\Phi(y)=yT-\frac{s}{\lambda}\left(y+\frac{y^2}{2V}\right).
```

On both gate supports $T\le B=31/128$. For $s\ge1/4$ put $m=(1-\eta)s-B>s/33>0$. Then $|\Phi'|\ge m$ and $|\Phi''|\le h=2s/V$. Integrate by parts twice. The first boundary term vanishes, while the second costs at most $\pi d^{-3/2}/m^2$ before normalization. The remaining integral is bounded by

```math
\frac{\|a''\|_1}{m^2}+\frac{3h\|a'\|_1}{m^3}+\frac{3h^2\|a\|_1}{m^4}.
```

The three norms are $\pi d^{-3/2},2d^{-1/2},4\sqrt d/\pi$. Since $dh/m<0.01$, the normalized bound is $|\psi(T,s)|\le3d^{-3/2}/m^2$.

For either pulse $`\|h_j\|_2=\sqrt{3/(2l_j)}`$. Multiplying the amplitude bound by these two norms, $\pi(1+\eta)$ and integrating over **the entire future** bounds the extra state distance by

```math
\frac{3\pi(1+\eta)\sqrt{3/2}\,[l_p^{-1/2}+l_w^{-1/2}]}
{d^{3/2}(1-\eta)[(1-\eta)/4-B]}<1.14\times10^{-15}.
```

Unitarity carries the initial comparison error without growth. The total joint failure probability is below **$5.50\times10^{-9}$** using the unrounded bounds in [the calculation](results.txt). Even adding a state-distance budget of $10^{-5}$ for each engineered operation, with the same lifetime scope, keeps the sum squared below $10^{-8}$.

This is a bound for a read at any chosen late time under the stated Hamiltonian. It gives no probability for a sequence of invasive measurements, no resistance to additional thermal noise, and no free erasure of the scratch cell. The all-time coordinate claim uses the model continued on every finite area-time interval. It does not require the physical apparatus of our universe to survive indefinitely.

## 7. Interface for a spatially localized source

For a separate causal model let $D$ be the site Hilbert space containing the code and its partners, and let $E$ include all other sites. Suppose at transfer the joint state has wrong-report amplitude at most $r$ under the intended projective readout at $D$. The write is an on-site unitary $e^{-iK_w}\otimes 1_E$. It changes that amplitude by exactly zero, whatever the entanglement with $E$. This is immediate by expanding the input as $\sum_m i_m\otimes z_m$ with arbitrary vectors $z_m$. The written error probability is the sum of $`\|z_m\|^2`$ over the wrong labels. If each subsequent local layer commutes with the report projectors, the result is retained for any number of layers. With total additional norm perturbation $d_0$ the error bound is $(r+d_0)^2$. This criterion applies also to different label intervals by replacing $D(m)$ in the write.

A message can leave the station by exchanging one already written label with an adjacent blank neutral cell. A sequence of $L$ nearest-neighbor swaps across different links transfers that copy over $L$ edges in $L$ successive layers. The original label stays with the station. On a line at least $L$ layers are necessary for a bit selected only at the station to affect a site $L$ edges away, because the support of a read effect grows by at most one edge per backward layer. This is an operation count for a local circuit. The autonomous continuous-time bound above covers the two local copies only and assigns no free communication across those edges.

## 8. Verification and scope

The [16 Lean statements](Read.lean) include the exchange and inverse on arbitrary complex vector spaces equipped with the input and output maps, their charge symmetry, the missing coherence implication, matched occupation cost, and error arithmetic. The [Python checks](check.py) enclose the obstruction and timing estimates with 192-bit balls. They implement the positive generators on the relevant 512-dimensional input and output space, test all 256 forward and reverse transfers, and compare 404 complete label trials with the Fourier calculation. The charge representation, dynamical bounds and interpretation are written arguments.

A site using these gates must have all modes co-located or receive them by specified causal carriers. No instantaneous access to separated rotors is assumed. Applying the gates at one site of a different lattice requires that site's signal and clock error budget. The construction here addresses the finite read, reset and storage problem. It does not derive the couplings, quantify routing costs or produce a covariant model for the microscopic implementation of the gate matrices.
