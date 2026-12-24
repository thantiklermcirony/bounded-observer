[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Field/Precision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How well must the energies be known?

[Problem](README.md) · [Sharp spectral rate](Rate.md) · [Checks](../../../../papers/records-2026-12-25/Inside-R119/Field/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R119/Field/check.txt)

The exact clock count can be sensitive to frequency errors. This companion test replaces exact symmetry by a bound on a commutator and counts the actual time coherence of a mixed clock. Work in finite dimensions with $\hbar=1$. All logarithms except $\ln$ are base two.

## 1. A clock as a message

For every one of the $m$ settings, let $F_i$ be the actual binary plus effect acting on the signal and the independently prepared clock $\rho$. The true signal plus clock Hamiltonian is $H_i$. Assume the two signal levels are actual eigenstates and their gap differs from $h(2^m+2^i)$ by at most $\zeta_i$, with $h>0$. Suppose

```math
          \|[F_i,H_i]\|\le\delta_i .
```

This is the operator norm of the **effective measurement** commutator, in angular frequency units. A bound on timing jitter alone does not establish it. Let $\epsilon_i$ be the actual equal-prior sign error rate. Define
$$
 a_i=\min\left(\frac12,\epsilon_i+
       \frac{\pi}{2h}\big(\delta_i+\zeta_i/2\big)\right).
$$
Let $\mathcal D_Q$ remove off-diagonal blocks between distinct clock energies. We claim
$$
 \boxed{\sum_i[1-h_2(a_i)]\le
 S(\mathcal D_Q\rho)-S(\rho)\le H(r)\le\log_2 D.}
$$
For an average error guarantee, Jensen permits replacing all $a_i$ by the lesser of $1/2$ and the mean of the uncapped arguments. The result also holds for dyadic gaps $h2^i$.

**Encoding.** Let $M=2^m$. Take $n$ uniformly among the integers $-M/2,\ldots,M/2-1$, whose residues modulo $M$ give $m$ independent fair bits. Encode it into one clock by translating the state by $t_n=2\pi n/(Mh)$. The translated state is $\rho_n=e^{-it_n Q}\rho e^{it_n Q}$. This is an auxiliary information argument. There is no requirement that a laboratory be able to prepare negative time evolutions.

**Conditional decoding.** To read bit $j=m-1-i$ when its lower bits $l=n\bmod 2^j$ are already supplied, prepare a test signal with amplitudes $(1,e^{-i\pi l/2^j})/\sqrt2$ and apply $F_i$ to this signal and $\rho_n$. Undoing the common time translation changes the outcome probability by at most $|t_n|\delta_i$ by integrating the Heisenberg derivative. The clock now has its original state. For the nominal gap the relative phase of the test signal is
$$
        e^{-i\pi l/2^j}e^{i2\pi n(1+2^{i-m})}
           =(-1)^{\lfloor n/2^j\rfloor}.
$$
For the true gap the additional pure-state trace distance is at most $|t_n|\zeta_i/2$. Averaging gives $\mathbb E|t_n|=\pi/(2h)$, and the nominal signs are balanced even conditional on $l$. Thus the mean bit error is at most the uncapped argument in $a_i$. Guessing instead gives the cap. Each bit can use its own hypothetical decoder. No sequential reading of the same clock is assumed.

**Information.** The chain rule for the information of the classical bit string in the quantum clock splits it into conditional contributions in least-significant-first order. Each contribution is at least $1-h_2(a_i)$ by measurement data processing and the binary error bound. Indeed, given the decoder's bit and lower bits the true bit is determined by the error indicator, whose entropy is at most $h_2(a_i)$ for the chosen decoder. The total information is $S(\sum_n\rho_n/M)-S(\rho)$, since each clock state is a unitary translate. This is the random access coding argument with previously decoded bits granted for free. See [Nayak](https://arxiv.org/abs/quant-ph/9904093) for the underlying entropy method. Dephasing the average state in energy gives $\mathcal D_Q\rho$ and cannot lower entropy, being an average of unitary conjugations. Finally the entropy of the block diagonal state is $H(r)$ plus the mean within-block entropy. Purify $\rho$ and project its system onto each energy. The conditional joint states are pure, so the within-block entropies equal the conditional entropies on the purifying system. Their mean is at most $S(\rho)$ by concavity. This proves the bound even for highly degenerate spectra.

If a set of $D_0$ clock energies carries mass $1-\eta$, normalize the projection of the state to that set. By projecting a purification, its trace distance from the original state is at most $\sqrt\eta$. Thus the bound with $\log_2 D_0$ is valid after increasing each error allowance by $\sqrt\eta$. A tiny tail of occupied energies need not be counted as an infinite resource.

## 2. Turning it around

Take measured upper bounds $\epsilon,\delta,\zeta$ on the mean error, commutator norm and absolute gap mismatch. Let $C$ bound the clock coherence in bits from above, for example $\log_2 D$. If $`C<m`$, solve $h_2(b)=1-C/m$ on $[0,1/2]$. Whenever $b>\epsilon$, a consistent speed split in the one-octave model satisfies

```math
 p_*\Delta\le \frac{2^m\pi(\delta+\zeta/2)}{2(b-\epsilon)} .
```

This follows by substituting $`h=p_*\Delta/2^m`$ into the information bound for a hypothesized positive split. The inequality holds trivially when the split is zero. For $m=8$, $D\le16$ and $\epsilon=0.05$ the multiplier is about $6{,}699$. In particular $\delta+\zeta/2\le10^{-7}$ in the chosen frequency units would restrict $`p_*\Delta`$ to below $0.000671$ in those units. These accuracies are a design example, not measured properties of an instrument. If the uncertainty in wave number induces an error proportional to the unknown split, insert that dependence before solving the inequality. There need not be a nontrivial bound.

The factor $2^m$ is consequential. The setting spacings shrink as more probes fit in the same octave. A very fine menu cannot defeat a fixed absolute tolerance by taking the ideal limit. The bound controls splitting on a calibrated family. Extrapolation to unmeasured bands or time-dependent backgrounds requires physical evidence.

## 3. A finite rejection example

With exact symmetry, exact gaps and $D\le16$, a positive split at eight settings requires mean error at least $b\approx0.11003$. Thus a weaker null of error at least $0.10$ contains all those split models. With 100 independent trials using uniformly randomized settings and signs, a common fresh clock preparation and a stationary protocol, two or fewer errors would have probability at most
$$
        \sum_{k=0}^{2}\binom{100}{k}0.1^k0.9^{100-k}<0.002 .
$$
This is a one-sided prespecified example for one pair on one ray. It does not authorize declaring a shared cone from a single sample. Multiple pairs and directions need simultaneous inference. A hidden coherent drive, an extra copy of the sign or a correlated launch can invalidate the null. No laboratory data enter this calculation.
