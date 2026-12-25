# Three clock settings without a catalogue of wavelengths

**Daniel John Murray · Bounded Observer · R178 · Working paper**

[Guide](README.md) · [Formal algebra](PulseLaw.lean) · [Exact bounds and simulation](short.py) · [Output](short.txt) · [Checks](Checks.md)

How much can an observer learn without knowing the size or the shape of every room a field can occupy? Here the observer controls a clock, measures the work that comes back and knows an upper frequency limit. The fields can have completely different spatial modes. No count, lower frequency bound, shared wavelength list, scan over durations or absolute work gain is required for the comparison below.

There is a price. This is a test inside a finite, specified quantum model, with reproducible preparation and a corrected work meter. A single fast oscillator beyond the assumed band can fool the test. The last section gives the numbers.

## 1. A finite experiment

Use the quadratic model of [Pulse §1](Pulse.md). Each real component $i$ has coupling $b_i\ge0$ and fixed spatial wave number $k_i>0$. Write $m_i(q)=1+b_iq$, where $q$ is the **square** of the clock rate. At setting $q$ its frequency is $\omega_i(q)=k_i/\sqrt{m_i(q)}$ and its speed relative to the reference cone is $1/\sqrt{m_i(q)}$. Only $b_i>0$ contributes. All sums below run over active components. Require a nonzero signal.

Start in the ground state at one fixed $s>0$. Switch to a plateau $q>0$, $q\ne s$, for time $t$, and switch back to $s$. Reset between trials. Repeat at the two endpoints $`a<c`$ and their midpoint $m=(a+c)/2$, keeping $s$ and $t$ fixed. Use the corrected mean energy $E_t(q)$ left in the other modes. The force integral in [OneScan §1](OneScan.md) specifies the endpoint correction. The plateau idealizes sudden switches in a finite band. Every switch error must enter the uncertainty budget.

From [Pulse, equation (1)](Pulse.md) the final occupation of component $i$ is $(q-s)^2 b_i^2\sin^2(\omega_i(q)t)/(4m_i(s)m_i(q))$. Multiply by $\hbar\omega_i(s)$ to get the excess energy. Put $x_i=1/b_i$, $A_i=k_i^3/m_i(s)^{3/2}$ and $\mathrm{sinc}(z)=\sin(z)/z$. Exactly,

$$
 R_t(q)=\frac{4 E_t(q)}{\hbar t^2(q-s)^2}
   =\sum_i\frac{A_i}{(q+x_i)^2}\mathrm{sinc}^2(\omega_i(q)t).
 \tag{1}
$$

The index can count any finite set of real modes. All dependence on wavelength in the zero-duration coefficient $R_0$ is confined to **positive weights**, obtained by replacing each sinc by one. This is a limit of the normalized response. The raw energy vanishes in that limit.

## 2. What has to land on a straight line?

Form $Y(q)=1/\sqrt{R_0(q)}$. For one coupling it equals $(q+x)/\sqrt{\sum A_i}$, an affine function. In the stated class the converse holds **from three exact coefficients**,

$$
 T_0=\frac{2Y(m)}{Y(a)+Y(c)} \ \ge\ 1,
 \qquad T_0=1\quad\Longleftrightarrow\quad
 \text{one distinct active speed}.
 \tag{2}
$$

This only counts a distinction. Several fields moving at the same speed can be indistinguishable. The affirmative conclusion for a curved response is a lower bound of two.

**Algebraic proof.** Let $p_i(q)=\sqrt{A_i}/(x_i+q)$. Its middle value is the harmonic mean of its endpoint values. Set $`A=\|p(a)\|_2`$, $`C=\|p(c)\|_2`$, $u_i=p_i(a)/A$, $v_i=p_i(c)/C$, $z_i=p_i(m)(A+C)/(2AC)$. Then $(Au_i+Cv_i)z_i=(A+C)u_i v_i$. For each index, drop subscripts and expand,

$$
 \big(Cu^2+Av^2-(A+C)z^2\big)(Au+Cv)^2
 =AC(u-v)^2\big(Au^2+2(A+C)uv+Cv^2\big).
$$

Sum the nonnegative first factors to obtain $\sum z_i^2\le1$ with equality exactly for $u_i=v_i$ throughout. Since $`T_0=1/\|z\|_2`$, this proves the inequality. Equality requires the ratio $(x_i+c)/(x_i+a)=A/C$ to be constant. For $`a<c`$ this ratio is strictly decreasing in $x_i$, so every active coupling is the same. The converse follows by substitution. Lean checks the algebraic identity and the arbitrary finite sum including equality in [harmonicGap and threeSettings](PulseLaw.lean). The norm used here is the square root of a positive sum of **mode energies** after normalization. It imposes no Euclidean distance law on the spatial manifold.

## 3. The test does not require an infinitesimal pulse

Suppose $\omega_i(q)t\le 1/5$ for every active mode and setting. For $0\le z\le 1/5$, $1-z^2/6\le\mathrm{sinc}(z)\le1$ and hence

$$
 (74/75)R_0(q)\le R_t(q)\le R_0(q).
$$

Form the measured ratio $\widehat T$ exactly as in (2) using the three measured finite responses. Allow any common positive work gain $g$ and up to 10% additional relative error on **each** normalized response, including residual switching losses, calibration and uncertainty in its mean. After multiplication by the same $\sqrt{1.1g}$, the three measured inverse square roots each lie between their ideal values and those values times

$$
 F=\sqrt{\frac{11\cdot75}{9\cdot74}}<1.113 .
$$

The common factor cancels. Thus $T_0/F\le\widehat T\le FT_0$. Every one-speed model obeys $\widehat T<1.113$. Any candidate with $T_0\ge1.30$ gives $\widehat T>1.168$. A decision threshold **1.15** separates these two cases. Lean checks this last separation after the common rescaling in [finiteMargin](PulseLaw.lean). A low value cannot rule out nearby speeds or a weak second channel. Values below $1/F$ contradict the assumptions even with several speeds.

**Numerical example.** In model units set $s=1$, $t=0.1$, $\hbar=1$. Take $(b,k)=(1/8,2)$ and $(32,1)$. The wave numbers differ and all frequencies are at most two. At $q=1/32,257/64,8$ the exact zero-duration inverse square roots satisfy

$$
 Y(a)<0.83,\quad Y(m)>4.62,\quad Y(c)<6.17 .
$$

Thus $T_0>9.24/7=1.32$. [The script](short.py) checks these inequalities with rational bounds on the square roots before using trigonometric functions. The finite pulses give $T_t\simeq1.3233$. Their mean energies are only about $0.00340,0.00105,0.00320$ in the chosen units. No experimental precision or number of trials is inferred from these small values. The signal may be expensive to resolve.

## 4. A case where it fails

Keep the three settings and duration but take just one mode with $b=1,k=48$. Then $T_t\simeq1.3266$, above the decision threshold, with a **single** speed. Its largest $\omega t$ exceeds four. The frequency bound excluded this explanation. Shortening the pulse to $0.004$ brings it into the band and the apparent distinction disappears. For unconstrained spectra, a seemingly successful observation may simply be an uncalibrated fast mode.

[Blind](Blind.md) gives a complementary result with complete weak-response curves, including two different spectra that remain indistinguishable at two backgrounds. The two experiments use different controls. Three plateaus here give three mean energies at one fixed starting rate. There is no general implication from three raw measurements or from any one interferometer reading to a census of particles.

The drive that makes (1) possible is a separate physical assumption. [Drive](Drive.md) models the finite energy supply for a specific interference protocol. The absolute visibility error there supplies no relative work precision guarantee here. [Meter](Meter.md) instead bounds the absolute energy error using conservation, at extreme resource cost. A continuum application needs its own high-frequency control, state preparation, force accounting and verified measurement errors.
