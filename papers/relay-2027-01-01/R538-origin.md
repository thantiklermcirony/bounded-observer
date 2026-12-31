# What two records can never certify about their own history

**Daniel John Murray · Bounded Observer R538 · Origin test**

[Main measurement](Draft-R538/Blind.md) · [Finite matrix checks](R538-origin.py) · [Results](R538-origin.txt)

A successful gap measurement does not certify that the clock supplying the records was independent. Here is an exact counterexample, a sharp cost for making it work and a three-record experiment that catches it.

## 1. One clock can reproduce every allowed pair observation

A block has occupied integer energies in $[0,B]$. Its launch state may have any amplitudes. Write $U(t)$ for multiplication by $e^{iEt}$ at energy $E$. Two initially uncorrelated blocks evolve through angles $t_1,t_2$. An effect $F$ invariant under simultaneous translation satisfies

$$
 \Pr(F\mid t_1,t_2)=\Pr(F\mid 0,t_2-t_1)
$$

by applying the common translation $-t_1$. Thus only the distribution of the **difference** matters. A common angle at the two inputs gives zero difference. A common source need not.

Take a uniform label $J$ with $L$ values and $\theta=2\pi J/L$ for odd $L>B$. Set $t_1=\theta$ and $t_2=2\theta$. Each time is separately uniform on the grid, and so is their difference. The second time is completely determined by the first. Yet **every invariant pair measurement has exactly its independent timing law**. This includes the blind reader for two gaps with $B=K(p+q)$ and the calibrated time unit set by the common integer scale. A bound $B\le KD$ suffices, so the construction need not know the answer.

Uniform averaging over that grid agrees with the continuous average on each relevant difference of energy labels. Indeed the only multiple of $L$ between $-B$ and $B$ is zero. No assumption about the spatial positions of the blocks enters.

This example uses a source capable of delivering two different phase advances. In a finite schedule a uniformly sampled point on a period-$`L`$ orbit supplies the label. A known single starting position repeated forever is not a uniform ensemble. No independent trials have been derived this way.

## 2. How many values must a hidden difference take?

Suppose the same pure launch has nonzero amplitude in every level $0,\ldots,B$ in each block. Matching the independently averaged pair for all invariant tests forces

$$
 \mathbb E e^{i j(t_2-t_1)}=0\qquad(1\le j\le B).
$$

To see this, test the real and imaginary interference between $|0,j\rangle$ and $|j,0\rangle$. These directions have the same total energy. The nonzero product of launch amplitudes multiplies the desired moment. Conversely all invariant expectations agree if these moments vanish. The same necessity holds for a device required to work for every launch.

With $Z=e^{i(t_2-t_1)}$, the functions $1,Z,\ldots,Z^B$ are then orthonormal in the probability space of the difference. A discrete distribution needs at least $B+1$ values. At equality the matrix with rows $\sqrt{w_s}(1,Z_s,\ldots,Z_s^B)$ is unitary. Row norms give $w_s=1/(B+1)$. Orthogonality of different rows says their ratio is a nontrivial $(B+1)$-st root of unity. The only minimum design is a uniform regular polygon up to rotation. This optimizes the number of distinct relative angles. Extra conditions on each marginal may cost more.

## 3. Where the illusion breaks

Use three blocks at angles $\theta,2\theta,3\theta$ with prime $L>\max(B,3)$. Every pair has a uniform difference. There is one shared label. Now compare

$$
 |1,0,1\rangle\quad\text{with}\quad |0,2,0\rangle.
$$

Both have total energy two. Their phase difference is $t_1-2t_2+t_3$, identically zero on the shared history. With three independent uniform angles the interference vanishes. Let $X$ exchange those two directions and vanish elsewhere. The yes effect $(I+X)/2$ preserves total energy and does not require a time reference.

For a block of two balanced qubits the three occupation amplitudes are $(1/2,1/\sqrt2,1/2)$. The two displayed paths have amplitudes $1/4$ and $1/8$ before translation. The yes probabilities are

| Timing model | Every invariant pair check | Three-record yes |
|---|---|---:|
| Three independent uniform angles | Same | 1/2 |
| One angle, advances 1, 2, 3 | Same | 17/32 |

There is a stronger version. Add an independent uniform offset $\phi$ to all three angles on the prime grid. Any two of the resulting times are now jointly uniform since the two-by-two map from $(\phi,\theta)$ has nonzero determinant modulo $L$. **Every two-block reduced density matrix agrees even for an unrestricted reader.** The three-block interference survives because the offset cancels. This uses two random labels instead of three. It is the elementary distinction between pairwise and joint independence implemented by a charge-preserving reading.

**A failed extra check.** At $L=5$ the offset removes coherence between unequal energies modulo five. The combined range of the three records is zero through six, so some ordinary energy differences of five survive. The stronger claim that this grid always produces a continuously stationary triple is false. Averaging away the remaining unequal ordinary energies preserves the reported pair states and the triple effect. At $L=7,11,13$ the whole range already fits. The replay retains this failure case.

## 4. What is and is not identified

The blind ratio estimate can be right in both worlds. The extra conclusion that the successful comparison certifies independent preparation would be false. A three-record signal can distinguish these two histories under the stated controls. A null result cannot certify full independence against every hidden process. The required new resource is access to a joint relation across three records while coherence is still available.

The calculations are theoretical. The [script](R538-origin.py) constructs density matrices, projects them to every total-energy sector, checks all pair reductions and measures the triple effect. It also checks the finite minimum design. No laboratory records enter. This supplement has a paper proof and numerical checks. It is outside the 13 Lean targets.
