# A record can be repaired in a world with two speeds

**R578 follow-up · 2 January 2027 · Daniel John Murray**  
[Clock theorem](../Draft-R578/Rates.md) · [Matrix proof](Transfer.lean) · [Lean report](Transfer-log.txt) · [Reversible model](exchange.py) · [Measurements](exchange.txt)

## The question after the clock theorem

Does the ability to copy, exchange and repair a record already imply a common propagation speed? In the class of finite internal, first-order wave systems the answer is **no for a finite task at rest**. This remains true if the two speed sectors interact through the very operation that processes the record. We then find a stronger exchange condition that does force equality of the squared speeds.

This is a counterexample to one proposed deduction, and a reason to specify where and how a physical observer exchanges its records. It does not model the emergence of a living observer, ongoing repair under uncontrolled noise, or the origin of the programme stored in the system.

## 1. Embedding any finite reversible programme

Use three momentum coordinates for this example. The Euclidean geometry in it is an explicit choice for a competing world. It is sufficient for a counterexample within the broader class. With the Pauli matrices define $\Gamma_0=Z\otimes I$ and $\Gamma_j=X\otimes\sigma_j$ for $j=1,2,3$. Let $W$ be any unitary on a finite register. A positive definite Hermitian $A$ with spectrum in $(0,2\pi]$ and $e^{-iA}=W$ exists by assigning each eigenphase its representative in that interval. Choose any positive definite speed matrix $D$ on the same register and put

$$
 H(p)=M+B(p)=\Gamma_0\otimes A+
            \sum_{j=1}^3 p_j\Gamma_j\otimes D.
$$

This is one time-independent, translation-invariant, first-order Hermitian generator. Its principal square is $B(p)^2=|p|^2 I_4\otimes D^2$. Characteristic speeds are the eigenvalues of $D$. The system has no drift. The rest term has no kernel.

At $p=0$ a state in the positive $\Gamma_0$ sector performs $W$ exactly in one unit of time. Any finite reversible computation can be included that way. A finite sequence of different gates can be written into a clock register by advancing its label cyclically and applying the prescribed unitary for the current label. No external choice of gate is then needed at each tick. The rest computation was designed into $A$ and is not explained by boundedness.

For $[W,D]\ne0$ we have $[A,D]\ne0$ and

```math
 \{M,B(p)\}=\Gamma_0\left(\sum_j p_j\Gamma_j\right)\otimes[A,D].
```

Thus the mass term actually mixes the different-speed sectors. The left side of the [clock theorem](../Draft-R578/Rates.md) cannot be invariant at every tilt in this world. Replacing $D$ by $I$ keeps the identical rest computation and makes the algebra pass. **No experiment confined to the exact rest programme, of any finite duration, distinguishes the choices.**

For a wave packet supported on $|p|\le h$, Duhamel's identity bounds the vector difference from rest evolution over time $T$ by $`Th\|D\|_{\rm op}`$. The bound adds over intervals separated by the same momentum-preserving unitary faults. If the rest output is certain, the failure probability for the ideal output subspace is at most $`(Th\|D\|_{\rm op})^2`$. Narrowing the momentum support costs spatial extent. An exact zero mode on a periodic box is spread over the whole box. The comparison does not supply an arbitrarily small, perfectly localized observer.

## 2. An explicit repair that traverses both sectors

The register has six bits $(a,b,c,s,t,\ell)$. The first three are data, the next two are clean syndrome storage, and the last is a clock. Set the speed to 1 at $\ell=0$ and 2 at $\ell=1$. Every tick flips $\ell$.

* At clock zero xor $a$ into $b,c$. Starting from $(a,0,0,0,0,0)$ yields a threefold copy of a classical bit in the other speed sector. On a superposition this encodes a repetition state. It does not clone an unknown quantum state.
* Between the two ticks allow a flip of at most one data bit.
* At clock one first xor $a$ into $b,c$, then xor $b\land c$ into $a$. The first bit is now the majority. Swap $b,c$ with $s,t$, then xor the recovered $a$ into $b,c$. For initially clean storage the three data bits now agree and the syndrome is in $s,t$. The clock is back at zero.

Every gate is a permutation on arbitrary inputs. With the clock flip the whole tick is a permutation of 64 states. Four distinct possible errors including no error yield four distinct syndromes. Reuse requires fresh storage or removal of entropy. The prepared clean bits and the imposed fault model are physical resources.

The [run](exchange.txt) checks all 64 tick labels and the full 256-dimensional wave generator. For each input direction the normalized Frobenius defect of the squared speed from its trace average is 1.5. At tilts $\pm1/4$ the clock ratio is about 1.0117994, and the [complementary excess](../Draft-R578/Dual.md) is 0.0237381. Both disappear for the single-speed control. At zero momentum both input bits survive all four fault cases exactly. At $|p|=0.01$ in the tested oblique direction, the worst full-output failure was about 0.0000617. The uniform analytic bound is 0.0016 for that momentum magnitude.

## 3. A stronger exchange condition forces equal squared speeds

Fix a direction $u$ and write $H(s)=M+sB(u)$. Here $s$ is a **momentum coordinate**, independent of the clock paper's tilt parameter. Take two equal-rank record sectors with projections $P,Q$. Suppose that at three distinct momenta the same two complete sectors can be exchanged exactly at fixed momentum by energy-preserving dynamics. The transfer unitary $U_s$ and the transfer time may vary with momentum. The required equations are

$$
 U_s P U_s^\dagger=Q,\qquad [U_s,H(s)]=0.
$$

Then

$$
 \mathrm{tr}(P B(u)^2)=\mathrm{tr}(Q B(u)^2).
$$

Indeed the difference in second energy moments is zero by conjugation and cyclicity at all three settings. It is the polynomial

```math
 \mathrm{tr}\big((P-Q) M^2\big)
 +s\mathrm{tr}\big((P-Q)\{M,B(u)\}\big)
 +s^2\mathrm{tr}\big((P-Q)B(u)^2\big).
```

Three distinct roots kill every coefficient. [Transfer.lean](Transfer.lean) verifies the trace conservation, interpolation and combined conclusion with a two-sided unitary represented by a matrix and its inverse. Only the needed one-sided inverse is assumed in the declarations. The same proof applies to fixed density matrices rather than projectors.

**Consequences.** When $P,Q$ belong to single squared-speed sectors, their speeds in this direction must agree. For a connected family of such exchanges all the represented sectors agree. More generally, if the real span of the differences of exchanged density matrices contains the traceless part of $B(u)^2$, the square is scalar. Indeed it is orthogonal to that entire span in the trace inner product, so its traceless part has zero norm. The span condition is a nontrivial coverage requirement. Averages between arbitrarily chosen mixed sectors can hide differences. Testing on a basis and pairwise sums with the same coverage gives the common quadratic form by polarization.

For an even more economical test in the explicit countermodel, let $P,Q$ project onto the entire two clock sectors. At rest the unitary exchanges them on both signs of $\Gamma_0$ because both $W$ and $W^\dagger$ flip the clock. The constant coefficient therefore vanishes. The cross term has zero spin trace. The normalized quadratic coefficient is $1-4=-3$. Thus **no nonzero momentum admits perfect transfer of the entire clock sector under any closed energy-preserving unitary at that momentum**. A zero-momentum repair and arbitrarily accurate small-momentum repairs coexist with this exact obstruction.

## 4. What finite errors and outside work change

Use $`\rho=P/\mathrm{rank}\,P`$ and $`\sigma=Q/\mathrm{rank}\,Q`$. If the trace norm distance of $U_s\rho U_s^\dagger$ from $\sigma$ is at most $\epsilon_s$, with exact energy conservation at $s=0,\pm h$, then

```math
 |\mathrm{tr}((\rho-\sigma)B^2)|
 \le \frac{\epsilon_h\|H(h)\|_{\rm op}^2+
          2\epsilon_0\|H(0)\|_{\rm op}^2+
          \epsilon_{-h}\|H(-h)\|_{\rm op}^2}{2h^2}.
```

This follows by the centred second difference and trace duality. Small momenta can have very little power to determine the speeds. When the adapter or the environment supplies work, momentum, or a changed internal record, the comparison must include it. If the compared observer sectors do not return the apparatus to the specified state, their reduced second moments alone need not be equal.

The exact exchange result fixes a kinetic square under its coverage condition. It does not force every anticommutator with $M$ to vanish. Requiring universal conversion of completely different particles would also constrain their rest energy moments, a substantial additional restriction. The next serious test is whether a *reusable physical standard* shared across species has to preserve this much information about the whole exchange. Merely repairing a finite message is too weak.

## 5. A reusable standard can be included exactly

Suppose the compared system needs an auxiliary clock, converter or battery. At the two ends of the operation let the energy be additive $H(s)\otimes I+I\otimes K_s$. The joint evolution conserves this energy. The interaction may act during the conversion. Assume the input is $\rho\otimes\tau_s$ and the final state is $\sigma\otimes\tau_s$, with the standard returned in exactly the same state and independent of the record. The reference may carry energy fluctuations and may depend on the selected momentum.

Conservation of the mean immediately gives $\mathrm{tr}((\rho-\sigma)H)=0$. In the joint second moment, the battery term cancels and the cross term is twice this zero times $\mathrm{tr}(\tau_s K_s)$. Thus the previous three-momentum proof goes through **unchanged**. More strongly, the characteristic function of the total energy factors at each endpoint. The factor for the standard is continuous and equals one at zero, so it cancels on a neighbourhood of zero. For the finite system this fixes the entire energy distribution by analyticity.

If only the marginal of the standard returns exactly, correlations with the record matter. Let the output be $\xi_s$ with marginals $\sigma,\tau_s$. Put $C_s=\mathrm{tr}[(\xi_s-\sigma\otimes\tau_s)(H(s)\otimes K_s)]$. Then
$$
 \mathrm{tr}[(\rho-\sigma)H(s)^2]=2C_s.
$$
The coefficient difference measured at $0,\pm h$ is exactly $(C_h-2C_0+C_{-h})/h^2$. Thus unequal mean squared speeds in the test demand a change in energy correlations if both energy and marginal return are exact. The converter can look unchanged to an observer inspecting it alone. For pure final record states such correlations are impossible. For mixed records this equation is necessary and does not guarantee a correlated conversion exists.

For approximate joint return with trace norm error $\epsilon_s$, compare the expectation of the square of the total Hamiltonian shifted by $\mathrm{tr}(\tau_s K_s)I$. The target product's cross term now vanishes without needing exact conservation of the system mean. Section 4 holds with $`\|H(s)\|_{\rm op}`$ replaced by $`\|H(s)\|_{\rm op}+\|K_s-\mathrm{tr}(\tau_s K_s) I\|_{\rm op}`$. Large hidden energy budgets can therefore invalidate an apparently tight inference. The remaining physical question is which endpoint conditions a working observer can actually enforce.

## 6. A one-bit standard with an unchanged display

The correlation exception is attainable. Use three system levels $j=0,1,2$, a reference bit $k=0,1$ and a fixed gap $h>0$. Take

$$
 B=\mathrm{diag}(-1,0,1),\quad M=mI\quad(m>0),\qquad K=h\mathrm{diag}(0,1).
$$

Start with system probabilities $(1/2,0,1/2)$ and an independent fair reference. The target probabilities are $(1/4,1/2,1/4)$ and the reference should still be fair. Input and target squared-speed averages are 1 and $1/2$.

* At $s=h$ swap joint labels $(0,1)$ with $(1,0)$ and $(1,1)$ with $(2,0)$.
* At $s=-h$ use the same swaps after interchanging the reference labels throughout.
* At $s=0$ swap $(2,0)$ with $(1,0)$ and $(0,1)$ with $(1,1)$.

Every swap is between equal total energies. All three permutations give precisely the requested marginals. For example at $s=h$ the four equally likely outputs are $(0,0),(1,0),(1,1),(2,1)$. The energy covariances for the two nonzero settings are each $h^2/4$ and at zero the covariance is zero. The second difference divided by $h^2$ is $1/2$, exactly the missing squared speed. The [integer check](standard.py) verifies the [joint distribution](standard.txt) at each setting and every energy label.

Reading the clock and the message separately can give every requested marginal while missing exactly the correlation that accounts for unequal propagation. Returning the reference in product form is a stronger information requirement than simply resetting its display. The example uses mixed records and an allowed energy-conserving operation selected for each momentum. It does not show that an isolated autonomous observer can implement these operations at no cost.

## 7. Reuse forces the difference into the records

Now repeat the same conversion $N$ times at one setting. Supply $N$ independent identically prepared inputs and one initially independent standard. The total evolution conserves the sum of the record energies and the standard energy, with no uncounted discarded devices. At the end the standard has the same marginal, and every record has the requested output marginal. Allow all correlations. This includes sequential use if the whole process has those properties.

Write $v_i,v_o$ for the initial and final **one-record energy variances** at this setting, $w$ for the fixed standard variance, $S$ for the sum of the output record energies and

```math
 C_N=\sum_{a<b}\mathrm{Cov}(H_a,H_b).
```

Conservation of mean energy gives identical single-record means. In the joint state, the standard deviation of $S+K$ equals $\sqrt{Nv_i+w}$. By the triangle inequality and its reverse for centred observables,

$$
 \left|\sqrt{Nv_o+2C_N}-\sqrt{Nv_i+w}\right|\le\sqrt w.
$$

These arguments work for quantum states since the energies on separate subsystems commute. Dividing by $\sqrt N$ and taking the limit yields

$$
 \boxed{\displaystyle\lim_{N\to\infty}\frac{2C_N}{N}=v_i-v_o.}
$$

Thus **sublinear total signed covariance between the records is enough**. It forces equal variances and hence equal second moments at this setting. Apply it at three momenta to recover the squared-speed equality of section 3 without demanding a product return of the standard. This needs a standard with bounded variance as the run grows, or more generally $w=o(N)$. Merely having each individual pair correlation go to zero is weaker because the number of pairs grows quadratically.

For independent output records a finite version follows directly from conservation of variance and Cauchy–Schwarz,

$$
 |v_i-v_o|\le 2\sqrt{v_o w/N}.
$$

In section 6 at $s=h$, $v_i=h^2$, $v_o=h^2/2$ and $w=h^2/4$. Independent outputs would require $N\le2$. For the specified classical permutation model even two independent outputs are impossible. The initial eight populated joint labels cannot populate all nine pairs of record values under a permutation. This last support argument is classical.

**The slope can be attained.** Apply the same stated permutation successively to each fresh record and the same reference bit at $s=h$. The reference marginal stays fair. If the input label is 0 or 2 write it as $2X_t$ for an independent fair bit $X_t$, and denote the initial reference by $X_0$. Inspection of the swaps gives the outgoing reference $X_t$ and the outgoing record $J_t=X_{t-1}+X_t$. Each record has exactly the requested distribution. Neighbours share one bit and have energy covariance $h^2/4$. More distant pairs are independent. Therefore $C_N=(N-1)h^2/4$, giving the predicted limit $h^2/2$. The [enumeration](reuse.py) checks the entire joint evolution through twelve records.

This is a concrete distinction between two kinds of reliability. Every individual message has the expected statistics. A time series kept by the observer reveals the cost of reusing the standard. Nothing in boundedness alone requires sublinear accumulated covariance. That extra condition, or a physical reason for it, is where a derivation of common speeds must do more work.
