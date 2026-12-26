# What the unknown instruments cancel

**Daniel John Murray · The Bounded Observer · R219 · Analytical draft for review**

[Guide](README.md) · [Geometry of the surviving record](Shape.md) · [Finite readout](Windows.md) · [Device dynamics](Apparatus.md)

The earlier experiment assumed a known force and known spatial weights for removing the shape of the emitter. Here even the effective source pulse and the spatial footprint can be unknown. One essential restriction is **separability**. Every part of the measured wave is filtered in the same way in time, and the spatial blur does not change during the measurement.

## 1 · A common unknown pulse

Use the equations and transform convention of [Shape §1](Shape.md). Let $h$ be the unknown causal time response, a locally finite real signed measure, and $s$ a compactly supported spatial measure normalized to total mass one. Absorb the nonzero overall amplitude of the spatial measure into $h$. These can combine a source pulse, time delay, gain, receiver memory, spatial drive shape and shift-invariant receiver blur. We assume their convolution acts on the **bare** response. Arbitrary feedback or a response varying independently from sensor to sensor is excluded.

Let $`S(z)=\int e^{z\cdot x}\,ds(x)`$, $S(0)=1$, and let $K_z(t)$ be the causal impulse response after spatial weighting, with time transform $R(p,z)$. The measured spatially weighted record is

```math
 Y_z(t)=S(z)(h*K_z)(t).
```

The only spatial data needed are coefficients through total degree eight at $z=0$. These are weighted integrals with $x^\alpha/\alpha!$ over the response, where $\alpha$ is a multi-index. A known bound on the source and blur footprints plus a bound on coordinate propagation speeds times the trial duration gives a finite aperture. Each principal term is a shifted wave. Iterating the time integral for the mass interaction adds only concatenations of the permitted propagation segments. A bound on speeds therefore bounds the entire support also with coupling. These are assumptions of coverage and coordinate registration. No point receivers or point impulses are needed.

The measured record starts from causal rest. Assume $h$ is nonzero strictly before the end of the window $(0,T)$, allowing also an atom at zero. A candidate may have different unknown functions $`h_*,S_*`$ satisfying the same structural conditions.

**Theorem for time traces.** If the spatial moments through degree eight agree as time traces on $[0,T)$ with a coupled two-field candidate, all bare responses agree. In fact the normalized spatial moments of the instruments agree through order eight, and the temporal measures agree on $[0,T)$. Need for a continuous time trace can be removed with further bounds in [Windows](Windows.md).

## 2 · Causal cancellation

Write equalities in the ring of spatial power series truncated after degree eight. Cross convolve with the candidate's bare responses. Matching the measured traces implies

```math
 h*\left(S(z) K_z*K_{*,0}-S_*(z)K_0*K_{*,z}\right)=0
 \quad\text{on }[0,T). \tag{1}
```

Each time coefficient inside the brackets is entire for positive time with a convergent right Taylor series at zero. Indeed the spatial moments solve finite constant coefficient ordinary differential equations with impulse data. Convolution preserves this regularity, for instance by realizing a convolution as two such systems in series.

Here is a local cancellation argument for this special case. A nonzero analytic coefficient $k$ has some first nonzero right derivative $k^{(m)}(0)=c$. After extension by zero to negative time its distributional derivative of order $m+1$ equals $c\delta_0$ plus a locally bounded causal function $l$. If $`h*k=0`$ before $T$, differentiation gives $`ch=-h*l`$. On a sufficiently short initial interval of length $a$, $`\|l\|_{L^1(0,a)}<|c|`$ and the total variation inequality forces $h$ to vanish there. Repeating from each endpoint proves vanishing on every compact subinterval of $[0,T)$. The distributional equality includes impulses at the initial point. This contradicts the assumed pulse. Thus every bracket coefficient is identically zero by analyticity. No restriction on the sign or onset order of the common instrument is used here.

Taking the time transform of the **bracket** is legitimate since its coefficients have at most exponential growth. The bracket is known to vanish for all time. We have not assumed knowledge of the measured trace outside the window. The result is

```math
 S(z)R(p,z)R_*(p,0)=S_*(z)R(p,0)R_*(p,z).
```

As $p$ grows at fixed spatial order, $p^2R(p,z)\to1$ coefficientwise, and similarly for the candidate. Hence $`S=S_*`$ to the measured order. Their constant term is one, so it can be divided out. The remaining identity is $`R(p,0)/R(p,z)=R_*(p,0)/R_*(p,z)`$ at those orders. For each $\alpha$, the coefficient of $z^\alpha p^{-|\alpha|-2j}$ is the coefficient of $\xi^\alpha\rho^j$ in [Shape](Shape.md). Thus all needed coefficients agree. The bare input-output laws coincide by that theorem. Finally $`Y_0=Y_{*,0}`$ gives $`(h-h_*)*K_0=0`$ on the trial. The same cancellation argument identifies the combined temporal measure there.

This argument identifies aggregate instrument responses. It cannot tell how a delay is divided between the emitter and the receiver. Opposite changes of their gains by reciprocal factors can leave the aggregate unchanged.

## 3 · Exactly where it fails

A blind instrument with an arbitrary joint space-time response can hide any difference. Choose two different bare causal Green responses $K_a,K_b$ from the permitted class. In world $a$ let the extra instrument respond by $K_b$, and in world $b$ by $K_a$. Feed either one the same smooth compact test pulse. Their reports coincide for every drive by associativity and commutativity of causal convolution. On a finite observation horizon both filters can be restricted to a finite causal support without changing the argument. They can be built at the level of equations as auxiliary wave systems driven by the previous output. They do not satisfy the separability premise. This example also warns against presuming a laboratory transfer is external to the dynamics. See [Apparatus](Apparatus.md).

The proof assumes a common time parameter and a registered spatial chart. Replacing coordinates by $t'=a t,\ x'=H x+b t$ for $a>0$ and invertible $H$ sends

$$
 \alpha_i'=(H\alpha_i+b)/a,\qquad G_i'=H G_i H^T/a^2,\qquad M'=M/a^2
$$

after rescaling the drive. Translations merely change origins. The statement that the two propagation ellipsoids agree survives. Absolute numerical speeds and mass units require a convention. When the clocks have unknown relative time scales or independent synchronization errors, this common chart is itself an additional condition. The shear term can turn a separable instrument into a nonseparable one. Separability is required in the measurement chart.
