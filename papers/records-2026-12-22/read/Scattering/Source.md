[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Source.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the exact scattering matrix acts on

[Guide](README.md) · [Earlier classical collision](../Adaptation/Geometry.md)

**A rapidity labels a momentum channel.** The known two-body amplitude applies a partial exchange to each of two internal indices carried by those channels. Several distinct incoming momenta can scatter from the same zero-rapidity channel. Repeating exactly the same two-body angle is a useful limit for a finite train. The coincident momenta themselves do not define separately addressable incoming states.

## 1. Which field theory supplies the amplitude?

The [gravitating reduction](../Adaptation/Geometry.md) has a transverse area factor $t$ multiplying the kinetic term for $W\in SU(2)$. In particular $\partial_t(tA)=\partial_x(tB)$ for the body currents $A,B$. Here we take a **separate flat $1+1$ dimensional quantum theory**. Use a constant area factor absorbed into the coupling, a fixed Minkowski metric and the bosonic principal chiral model with no Wess–Zumino term. In signature $(-+)$ one normalization is
$$
 I=-\frac{1}{2g_0^2}\int d^2x\ \mathrm{tr}(\partial_\mu W^\dagger\partial^\mu W).
$$
Writing $W=X_4 I_2+i\sum_{j=1}^3 X_j\sigma_j$ gives $\sum_{a=1}^4X_a^2=1$ and the $O(4)$ sigma model. The area is an external constant in this construction. Freezing the area removes the classical dilution term and the dynamical Einstein equations. No step here establishes that quantization commutes with this truncation, or that the expanding system has this scattering matrix.

In the standard infinite-line integrable solution there is one massive vector multiplet. Its complex one-particle internal space is $\mathcal H=\mathbb C^2_L\otimes\mathbb C^2_R$. These are the two doublets of the double cover $`SU(2)_L\times SU(2)_R`$ of $SO(4)$. The right dual doublet is equivalent to the fundamental for $SU(2)$. The labels refer to internal symmetries, independent of the direction of travel. They do not label the two copies of $W$ in the earlier four-channel ansatz. See [Gromov, Kazakov and Vieira, §2.1, p. 7, equations (1)–(3)](https://arxiv.org/pdf/0812.5091#page=7) for the field identification and spectrum, and [Balog and Weisz, Appendix A.2, pp. 43–45](https://arxiv.org/pdf/hep-th/0701202#page=44) for the change of basis.

## 2. Fixing the phase, sign and order

Use physical rapidity $\beta$ with $(E,p)=m(\cosh\beta,\sinh\beta)$, velocity $\tanh\beta$, and $\theta=\beta_1-\beta_2>0$ for an ordered incoming pair. Some papers scale rapidity by $\pi$. We use [Balog and Weisz, equations (2.1)–(2.6), pp. 2–3](https://arxiv.org/pdf/hep-th/0701202#page=3), including their sign. Their [equation (3.1), p. 6](https://arxiv.org/pdf/hep-th/0701202#page=6) fixes which outgoing index belongs to which rapidity,
$$
 Z_a^\dagger(\beta_1) Z_b^\dagger(\beta_2)
 =\sum_{c,d} S_{ab}^{cd}(\theta)
 Z_d^\dagger(\beta_2) Z_c^\dagger(\beta_1).
$$
Thus $c$ belongs to $\beta_1$ and $d$ to $\beta_2$. We keep internal tensor slots ordered by the **same rapidity labels** at input and output. The operator order on the right has already reversed. An extra whole-particle swap would give the answer in a different ordering.

Let $P_L$ exchange the two left indices and $P_R$ exchange the two right indices on $\mathcal H_1\otimes\mathcal H_2$. They commute, square to identity and are Hermitian. In this convention the exact bootstrap amplitude is

```math
 \begin{aligned}
 R_a(\theta)&=\frac{\theta I-i\pi P_a}{\sqrt{\theta^2+\pi^2}},\qquad a=L,R,\\
 S(\theta)&=-e^{i\delta(\theta)}
 \frac{\theta+i\pi}{\theta-i\pi}\ R_L(\theta)R_R(\theta),\\
 \delta(\theta)&=4\int_0^\infty
 \frac{\sin(\theta q)}{q(e^{\pi q}+1)}\,dq .
 \end{aligned}
```

For a direct check, the product of the two unnormalized numerators is
$$
 \theta(\theta-i\pi)I-i\pi(\theta-i\pi)P_LP_R
 +i\pi\theta(I-P_L)(I-P_R).
$$
Here $P_LP_R$ is the full exchange and $(I-P_L)(I-P_R)$ is four times the projector onto the $O(4)$ singlet, the contraction tensor in the vector basis. Relative to the identity their coefficients are $-i\pi/\theta$ and $i\pi/(\theta-i\pi)$, exactly the two ratios for $n=4$ in equation (2.2). The symmetric traceless channel has $P_L=P_R=1$ and amplitude $-e^{i\delta}$, fixing the scalar. The product is also given by [Balog and Weisz, equations (A.18)–(A.19), p. 45](https://arxiv.org/pdf/hep-th/0701202#page=45) and [Babujian, Foerster and Karowski, §4.3, pp. 13–14, equation (4.13)](https://arxiv.org/pdf/1308.1459#page=15).

Each factor is unitary. With $\alpha=\arctan(\pi/\theta)$ it equals $\exp(-i\alpha P_a)$. The relative exchange amplitude in each factor is $-i\pi/\theta$. Reversing the scattering map conjugates the phases. In the large-gap limit the internal action approaches identity. At $\theta\to0^+$ the **full** amplitude tends to $-P_LP_R$. The scalar cancels for fixed-rapidity internal density matrices. Its variation with rapidity matters for coherent wave packets and position-sensitive measurements.

## 3. A finite train on the infinite line

The particles are identical. Distinct rapidity intervals distinguish asymptotic modes without tagging individual particles. The physical incoming basis has strictly ordered rapidities and delta normalization [as specified around equation (2.10), p. 4](https://arxiv.org/pdf/hep-th/0701202#page=4). Coincident rapidities lie on its boundary. Formally inserting $S(0)=-P_LP_R$ into the exchange relation makes a coincident product equal to its negative. The operators are distributions, so the physical argument uses separated wave packets. A state supported only on exact coincidence has zero measure in the ordered continuum. This places no ban on several packets having very close momenta.

Choose $0=\beta_0<\beta_1<\cdots<\beta_N$. Elastic factorization preserves the rapidity set. Move the factor at $\beta_0$ through the incoming product $Z_N^\dagger\cdots Z_1^\dagger Z_0^\dagger$ first, then reverse the remaining train. In rapidity slots the full scattering operator is

```math
 S_{\rm all}= U_{\rm train}\,
 S_{N0}(\beta_N-\beta_0)\cdots S_{10}(\beta_1-\beta_0),
```

where $U_{\rm train}$ acts only on slots $1,\ldots,N$. This is an ordering of a factored amplitude, independent of an assignment of precise collision times. See [Balog and Weisz, equations (3.1)–(3.2), p. 6](https://arxiv.org/pdf/hep-th/0701202#page=6) and [Orland, §II, equations (II.1) and (II.5)–(II.6), pp. 2–3](https://arxiv.org/pdf/1205.1763#page=2) for the exchange and factorization rules.

* For a final measurement on slot $0$ alone the partial trace cancels $U_{\rm train}$ exactly. Using a fresh independent state at each step additionally requires a product preparation of the incident internal states.
* For a readout on an individual outgoing train mode the other crossings generally matter. In the nearly equal rapidity limit each train pair approaches a full internal exchange up to phase. Their product reverses the assignments among train slots. The train cannot generally be treated as an identity on individually labeled outputs.

The equal-angle approximation for the reduced state has a simple bound. Set $F=R_LR_R$ and $d_j=\beta_j-\beta_0$. Since $|\alpha'|=\pi/(\theta^2+\pi^2)$, unitarity and telescoping give, for any common gap $d>0$,

```math
 \left\|F_{N0}(d_N)\cdots F_{10}(d_1)
       -F_{N0}(d)\cdots F_{10}(d)\right\|_{\rm op}
 \le \frac{2}{\pi}\sum_{j=1}^N |d_j-d|.
```

This also bounds the trace distance on slot $0$ after tracing out the train, by purification and contractivity. For disjoint ordered packet supports, an initial internal state independent of rapidity and a readout tracing over momenta, take the supremum over the supports. The scalar phases then cancel pointwise. For fixed finite $N$ one can narrow distinct intervals around the desired gaps, including a slow packet around zero, to make this error arbitrarily small.

The limiting calculation gives a momentum-resolved internal channel. Sharpening momenta costs spatial extent. A zero-rapidity eigenstate is delocalized, and an actual narrow packet can move, spread and acquire scattering shifts. No localized stationary memory, intermediate measurement instrument or return path for the same pair is supplied by this amplitude.
