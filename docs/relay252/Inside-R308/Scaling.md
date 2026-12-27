[Reading edition](../README.md) · [R308 overview](../R308.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R308/Scaling.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html)

# A clock can hide three modes

Daniel John Murray · Bounded Observer · R308 · 27 December 2026 UTC

[Guide](README.md) · [Model and measured quantities](Timing.md) · [Operational bound](Receiver.md) · [Numbers](../../../papers/relay-2026-12-28/Inside-R308/ring.txt)

**Theorem for the 32-site model.** Let the site visited at tick $t$ be $t\bmod32$. Define $a=\pi/8$, $\tau_0=a/(2\sin a)$ and $\phi=2(\tau-\tau_0)\sin a$. The target is the positive mode $p=a$. Let $T$ be elapsed ticks until its Bell recovery score first reaches 90%.

1. At zero slip $\phi=0$, no operation at the single scheduled site, for any number of ticks, suffices.
2. At small nonzero slip, swapping out the site **every tick** requires $T$ of order $|\phi|^{-2}$, with an explicit leading constant.
3. With control of which visits to make, the optimal time is of order $|\phi|^{-1}$. Three blocks of visits with intervening free motion suffice. A lower bound of the same order holds even for arbitrary physical instruments, extra independent memory and adaptive control at the scheduled site.

A tick and the trajectory are fixed. The apparatus can act only at those contacts. There is no coupling to the input reference, other sites or the earlier preparation, and no success conditioning. For the lower bounds, an operation involving the field must be local to the corresponding fermionic algebra and its apparatus. Nonlocal spin strings through inaccessible modes are excluded. These statements refer to the same prepared mode and independent parity-even background as [Receiver](Receiver.md). They do not describe an unknown wave packet arriving at a random time.

## 1 · What a single port can never touch

In co-moving coordinates, discard the known common phase from the one-particle spectrum. The relative eigenvalues of one step $U$ in the Fourier basis are

$$
 z_p=\exp(i(p-2\tau\sin p)),\qquad p=2\pi j/32 .
$$

Each mode has amplitude $1/\sqrt{32}$ at the port. Within an equal-eigenvalue block, every vector whose coefficients sum to zero is invisible for all ticks. In the interaction picture every contact mode is in the span of the successive free translates of the port. That span is orthogonal to the invisible vectors. This follows by inserting inverse free evolution between the contacts, whether or not the contacts disturb the rest. Auxiliary systems and controlled choices still use only this span.

Equivalently, place all the contact modes first in the fermionic ordering. Operations at the port with a local apparatus have access at most to that entire block and their auxiliary data. Granting the block coherently from the beginning can only help. By the [receiver bound](Receiver.md), if an input plane wave belongs to an eigenvalue of multiplicity $r$, only fraction $1/r$ of its norm squared is in that block, giving the upper bound $(1+1/\sqrt r)^2/4$.

For fresh swaps at every tick this bound is attained in the limit. In fact $K=QU$ is a contraction. An eigenvector with eigenvalue of modulus one can have lost no norm and must be an eigenvector of $U$ orthogonal to the port. This subspace reduces $K$ and its orthogonal complement has spectral radius strictly below one. Its powers go to zero there. This is the dark-state mechanism in monitored walks. See [Meidan, Barkai and Kessler](https://arxiv.org/abs/1903.05907) for moving detectors and degeneracies.

At $\tau_0$, the phases of $p=-a,0,a$ coincide. These are the only degeneracies. To check it, on $[0,\pi]$ let $h(p)=p-a\sin(p)/\sin a$. It increases strictly from $a$ to $\pi$ since $a\cot a<1$. At $a/2$ it is negative, with magnitude below $h(3a/2)$. Indeed $h(a/2)+h(3a/2)=2a(1-\cos(a/2))>0$. Use oddness and count the endpoint $\pi$ once. The invisible subspace is therefore two-dimensional and the best limiting score is $(1+1/\sqrt3)^2/4\approx0.6220$.

## 2 · Even an adaptive reader needs time

At the actual tick length compare $U$ with a reference step that differs only by flattening the three phases to their common center. This reference is a mathematical comparison and can be nonlocal. It has the same inaccessible subspace just used, regardless of other eigenvalues. Its performance is bounded by the triple score.

On Fock space the relative phase of any occupation pattern for one actual step against this reference is $0$ or $\pm\phi$. The two changed phases have opposite signs and each mode holds at most one fermion. The angle between actual and reference outputs on any common pure input is at most $|\phi|$ for small slip, also with arbitrary ancillas. Indeed the real part of the overlap is at least $\cos\phi$.

Purify the preparation and defer measurements into blank records. Run the same controlled instrument on both evolutions, including decisions to skip visits. Even a design optimized for the actual value of $\tau$ is a possible protocol on the comparison device. The triangle inequality for unit-vector angles bounds the final separation by $T|\phi|$. The angle to a fixed Bell-success subspace is 1-Lipschitz, including any final decoder dilation. Thus

$$
 T|\phi|\ \ge\ \arcsin\sqrt{0.9}-\arcsin[(1+1/\sqrt3)/2].
$$

At $\tau=0.5131$ the right side divided by slip is approximately 31,942.16. This lower bound is for **all** such protocols. It is distinct from the first crossing of any particular swap schedule.

## 3 · Why the uninterrupted scan is slower

Set $N=32$. In the Fourier basis the port is the uniform vector $b$, $K=(I-bb^\dagger)U$. The rank-one determinant identity gives

$$
 \det(zI-K)=\frac zN\prod_p(z-z_p)\sum_p\frac1{z-z_p}.
$$

For nonzero small slip, look for the two roots tending to one. Set $z=\exp(\phi s)$, and multiply the sum of $z/(z-z_p)$ by $\phi$. Its analytic limit near the two roots is

$$
 H(s)=\sum_{j=-1}^1\frac1{s-ij}
 =\frac{3s^2+1}{s(s^2+1)} .
$$

The roots $s_\pm=\pm i/\sqrt3$ are simple with $H'(s_\pm)=9$. Expanding one further order, each of the three close terms contributes $\phi/2$ beyond its pole. Each other term contributes $\phi/(1-z_p(0))$ where zero denotes zero slip. Conjugate pairs sum to $\phi$ and the endpoint $-1$ contributes $\phi/2$. The entire correction is $N\phi/2$. Analytic implicit differentiation at the simple roots now gives

$$
 \log z_\pm=\pm i\phi/\sqrt3-N\phi^2/18+O(\phi^3).
$$

There is no lost prefactor from a nondiagonal contraction. An eigenvector for either root has components proportional to $1/(z-z_p)$ by the rank-one equation. Multiplying by $\phi$, these vectors limit to the three entries $1/(s_\pm-ij)$ with zeros elsewhere. They span the invisible plane, have squared norms nine and are mutually orthogonal. Orthogonality follows by subtracting the two equations $H(s_\pm)=0$ and using that each denominator is imaginary. The pair's spectral projection converges to the orthogonal projection onto that plane, by integrating the resolvent around a small fixed circle about one. All remaining eigenvalues stay within a fixed radius less than one. Integrating the resolvent on a larger origin-centered circle still inside the unit disk and excluding the pair gives uniform exponential decay of their combined powers. The two individual coefficients stay bounded since the limiting vectors are independent. Their cross term vanishes as the normalized vectors become orthogonal, independently of accumulated phases.

Consequently for $n\phi^2\to u>0$,

```math
 \|K^n e_a\|^2 \longrightarrow \frac23 e^{-Nu/9}.
```

Here $e_a$ denotes the input Fourier mode. At Bell score $f=0.9$ the residual fraction is $r_f=4(\sqrt f-f)$. Monotonicity brackets the first crossing on either side of the strictly decreasing limit. Thus

$$
 \lim_{\phi\to0}\phi^2 T_{\rm every}=\frac9N\log\frac{2}{3r_f}.
$$

The leading estimate at the chosen sampling rate is about 3,047,850,610 ticks. Use the [integer calculation](Timing.md) for the exact crossing. The estimate and exact value differ.

## 4 · How to use just three blocks

Let $P$ project onto the plane in the triple orthogonal to the equal superposition. At zero slip $K^b\to P$ in the common phase convention. For small slip take $b=\lceil|\phi|^{-1/2}\rceil$. Telescoping the powers of two contractions gives norm difference at most $`b\|K(\phi)-K(0)\|=O(b|\phi|)\to0`$. Thus each block of $b$ consecutive visits converges to $P$.

Space the block starts by $m$, the nearest integer to $2\pi/(3|\phi|)$. Between blocks evolve freely for $m-b$ ticks. On the triple this tends to a diagonal matrix $D$ with the three different cube roots of unity, up to conjugation if the sign changes. Its behavior on all other modes is irrelevant since each block approaches $P$ in operator norm. On the triple the three vectors $b_0,Db_0,D^2b_0$ form an orthonormal basis for $b_0=(1,1,1)/\sqrt3$. Hence $PDPDP=0$. The three blocks leave vanishing residual and take $2m+b=O(1/|\phi|)$ ticks, proving the matching time order. For a fixed target strictly below certainty, $b$ can even be a sufficiently large constant by taking the zero-slip approximation first.

The example uses $b=10,000$ and $m=196,535$, chosen for the finite case and checked directly. It does not invoke an asymptotic estimate to certify success. The lower bound of §2 and these schedules leave the best finite constant open.

## 5 · Where the physical inference stops

The exact result describes a finite, coherently controlled reader in a specified Hamiltonian. Matching a local ray frequency does not put a stationary laboratory at a gravitational horizon. The field, preparation, translation rule, access to auxiliary slots and stability of the readout clock all enter the answer. The model identifies a mechanism by which a channel present in the spectrum can be unusable during an observation. It supplies no mass threshold or safety verdict.
