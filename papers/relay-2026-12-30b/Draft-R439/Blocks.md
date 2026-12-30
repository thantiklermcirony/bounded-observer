# One more visit to a mixed register

**Daniel John Murray · Bounded Observer R439 · Written theorem for review**

[Guide](README.md) · [General script construction](Scripts.md) · [Simulation](blocks.py) · [Transcript](blocks.txt)

For independent fair choices between $I$ and $Z$, the order of a binary table can extend the exact lifetime of a simulator. Two orderings can give the same probabilities for every recorded error string and disagree when an examiner keeps the record coherent.

## Device and comparison

Use $b\ge1$ private labels of dimension $m$, and a clock with $\ell\ge1$ positions. All start jointly maximally mixed. A script table assigns each label value $x$ a word of $\ell$ bits. At clock position $j$ apply $Z$ to the port qubit if bit $j$ of the front label's word is one. This is a controlled unitary. At the end of a word apply the cyclic Fourier transform
$$
 F_{yx}=m^{-1/2}\omega^{yx},\qquad \omega=e^{2\pi i/m},
$$
to the front label and rotate it to the back. Advance the clock modulo $\ell$ at every tick. This defines one repeated unitary. No label is observed or reset. An initial clock value $a$ means the first $a$ bits of the first script are skipped.

Write the unitary as $I\otimes B_0+Z\otimes B_1$. For an error string $u$ of length $n$ put $B_u=B_{u_n}\cdots B_{u_1}$. Given private launch $\rho$, the matrix
$$
 C_{uv}=\mathrm{Tr}(B_u\rho B_v^\dagger)
$$
contains the coefficients of all pairs of error histories. Every examiner's circuit expands with these same coefficients. The operations on the port and external memory supply the other factors on each side of the density matrix. This also holds separately on each branch of an adaptive instrument. Thus $C=2^{-n}I$ suffices for exact agreement with independent fair errors. Conversely, sending fresh Bell halves and storing all outputs makes $C$ the density matrix in the orthonormal strings of the two possible Bell outcomes. An off-diagonal discrepancy is physically readable by a final coherent comparison. The examiner has no private-label access and the launch is independent of the examiner.

## Two uses and a partial third

At a fixed offset the deterministic rotation routes each tick to a definite label. The coefficients factor over labels by the product launch and final trace. A final Fourier transform on a label may be omitted inside that trace. On its first visit the initial mixture fixes the same value $x$ on both sides. On its last visit the trace fixes the same value on both sides. For two visits, values $x,y$ therefore have joint weight $|F_{yx}|^2/m=1/m^2$. The argument includes partial scripts and repeated table entries. The resulting words have the distribution of independent script draws, with their original within-script correlations.

At most $1+\lceil(n-1)/\ell\rceil$ scripts are touched for any offset. If this is at most $2b$, the two-use argument covers the whole experiment. In particular, any bijective table of all $m=2^\ell$ binary words yields independent fair errors through $(2b-1)\ell+1$ ticks.

**For natural binary order, most significant bit first, every offset works through $N=2b\ell$ ticks.** At offset zero this follows immediately. At $`0<a<\ell`$ one label emits a suffix of length $\ell-a$, a full middle word, then a prefix of length $a$. All other labels are used twice. A possible cross term on that first label must have identical suffixes and identical prefixes. For middle values $y,y'$ its coefficient is
$$
 \frac1{m^3}\sum_{x\in S}\omega^{(y-y')x}
             \sum_{z\in T}\omega^{(y-y')z},
$$
where $S$ fixes the low $\ell-a$ bits of $x$ and $T$ fixes the high $a$ bits of $z$. The first sum is zero unless $2^a$ divides $y-y'$. Then the second sum over $2^{\ell-a}$ consecutive integers is zero unless $y=y'$. On the diagonal the coefficient is $2^a2^{\ell-a}/m^3=1/m^2$, as required for those $2\ell$ bits. This proves the claim. Shorter experiments can be padded with further visits and the additional outputs ignored.

## Where the first discrepancy occurs

At $N+1$, compare the all-zero word $u$ with $v$ differing only at tick $(b+1)\ell$, counting from one. At offset zero the first label emits $x=0$, then $y=0$ against $y'=1$, then the high bit of $z$ equal to zero. Other labels contribute $m^{-2(b-1)}$. Thus
$$
 C_{uv}^{(0)}=m^{-(2b+1)}\sum_{z=0}^{m/2-1}\omega^{-z}\ne0 .
$$
Every positive offset ends the exceptional label's middle word earlier. A change at this tick is then on a label visited at most twice or in the final portion fixed by the trace. Its coefficient is zero. The mixed clock retains $C_{uv}^{(0)}/\ell$. Hence the first failure is exact for this device. The diagonal probabilities still agree, since the diagonal fixes the complete middle word on both sides.

**Changing the order.** Let $b=\ell=2$, $m=4$, with table $00,01,11,10$. The general guarantee lasts seven ticks. At tick eight compare the all-zero string with the string differing at tick four, binary index 16. Offset zero gives zero cross term. At offset one the first label acts at ticks $1,4,5,8$. Now $`S=\{0,3\}`$, $`T=\{0,1\}`$ and $(y,y')=(0,3)$. The two sums above multiply to $(1+i^3)(1+i)=2$. The other label contributes $1/16$, giving $1/512$ at offset one and **$1/1024$** with the mixed clock. Natural order instead first fails at tick nine, where the mixed cross term at indices $0,8$ is $(1-i)/2048$.

## Cost and scope

At the natural-order horizon the private dimension is $`\ell m^b=\ell\,2^{N/2}`$. Any simulator with a private register of dimension $D$ initially of rank $r$, a unitary evolution and no discarded internal systems must have $Dr\ge2^N$ for exact agreement against the Bell storage test. The initially pure examiner and mixed register have joint rank $r$ after the evolution. Tracing over the register gives output rank at most $Dr$, while the fair independent output has rank $2^N$. Thus $\ell=1$ attains the dimension lower bound for even horizons. The clock factor at larger $\ell$ is a cost of this implementation.

The extra partial visit uses the binary encoding and the cyclic Fourier phases. The two-use result alone covers arbitrary script tables. [The calculation](blocks.txt) includes a nonuniform two-bit table with $P(00)=0.4$ and $P(00,00)=0.16$ across two draws, both orderings above, and 552 adaptive branch checks. These are synthetic finite circuits. They do not assign costs to synthesizing the unitary or supplying the examiner's storage.
