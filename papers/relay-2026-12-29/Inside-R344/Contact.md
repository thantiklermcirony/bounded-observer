# Which interactions let a participant discover the difference?

**Daniel John Murray · Bounded Observer · R344 · A necessary and sufficient condition within a class of reversible interactions**

[Guide](README.md) · [One probe](Probe.md) · [Two passes](Echo.md) · [Calibration algebra](Contact.lean) · [Numerical check](contact.py)

The earlier test seemed to require a specially chosen angle on every spin. Now allow an unknown local interaction. How much of the design is forced when the moving pointer cannot change the carrier's occupation?

## 1. A restricted world and a precise question

Keep the two 60-spin banks, the invariant reader and the scan assumptions of [the localization problem](Probe.md). The itinerary and the decision to apply a contact are classical. Coherent control of whether a site is visited is excluded. Outside the source and reader, allow definite wiring and rotations as in [Rewire.md](Rewire.md). Add one neutral two-state pointer. Assume it can be brought to any site, initialized, measured along calibrated pointer axes, reset, and transformed by arbitrary single-pointer unitaries. An encounter is the **same** unknown unitary at every site, acts only on that site and the pointer, and preserves the site's binary occupation. Between encounters the data can be held fixed. A calibration launch may revisit one spin with fresh pointer states. There are no unobserved systems altered by a contact. Assume independent fresh launches when estimating probabilities.

The task is to identify at least one operator, input or yes effect, that must be nonseparable between the banks, for every admissible device, using exact probabilities.

**The task is possible precisely when the two occupations induce different pointer channels.** This criterion concerns that restricted world. It relies on a physical division into carriers, a mobile pointer and trusted pointer operations. Those assumptions are independent of the founding return theorem.

## 2. Necessity

Preserving the occupation projectors gives a direct sum on the two sectors. In occupation-first order the encounter is

$$
V=|0\rangle\langle0|\otimes U_0+|1\rangle\langle1|\otimes U_1 .
$$

Both blocks are unitary. Equal channels mean $U_0^\dagger U_1$ commutes with every two-by-two matrix, so $U_1=e^{i\delta}U_0$. Then the contact factors as an occupation phase and a fixed rotation of the pointer. It can carry no information away. Any number of contacts with pointer processing still gives only independent phase operations on the data conditional on the classical choices. The [indistinguishable pair](Rewire.md) agrees for that entire class, including independent diagonal phases on each wire. For that pair opposite answers are required. Thus no uniformly correct rule exists in the scalar case.

## 3. How to learn the two channels from an ordinary launch

The contact need not be calibrated by preparing an empty or full spin. The top harmonic has $|c_N|>0$, so the source gives nonzero weight to both complementary strings $A,B$. Every site therefore has both occupations with positive probability. The bound $r_A r_B\ge4|c_N|^2$ even implies each population at a site is at least $4|c_N|^2$.

Fix a site for a calibration run and leave its state otherwise alone. In each trial prepare the pointer along one positive Pauli axis and test it along another. Use the nine ordered choices from three input and three output axes. These probabilities determine a unital qubit channel since they give the three components of the response to each basis vector of the Bloch representation. No direction in physical space has been assigned to the data spins.

Let the weights of the two sectors be $p,1-p$, and the probabilities of a selected pointer outcome conditional on them be $a,b$. Repeating the same pointer test $j$ times on the same site with fresh pointer states gives joint all-yes probability

$$
m_j=p a^j+(1-p)b^j .
$$

This remains true if the site was entangled with the other spins. On each branch the successive pointer factors multiply. The final trace over the data eliminates the cross terms between orthogonal occupations. The calibration can disturb coherence, so the main experiment starts again.

The observable difference $m_2-m_1^2=p(1-p)(a-b)^2$ is positive for at least one choice if the channels differ. For that choice set

$$
s=\frac{m_3-m_1m_2}{m_2-m_1^2},\qquad t=s m_1-m_2 .
$$

Then $a,b$ are exactly the two roots of $x^2-sx+t$. Choose either ordering and recover $p=(b-m_1)/(b-a)$. For another test with conditional probabilities $x,y$ observe its mean $\mu$ and the joint all-yes probability $\nu$ for the distinguishing test followed by this test. They give

$$
x=\frac{b\mu-\nu}{(b-a)p},\qquad
y=\frac{\nu-a\mu}{(b-a)(1-p)} .
$$

[Contact.lean](Contact.lean) verifies the mixture identities and inversion formulas. This uses at most three visits to one site per calibration launch. It does not mean that three individual launches determine probabilities. The estimation becomes poorly conditioned as the two channels approach equality.

The paired channels are determined up to a common interchange of labels. Each unitary representative is determined only up to phase. Neither ambiguity prevents the following construction.

## 4. Sufficiency and the cost of a small interaction

Follow an encounter by the inverse of the first inferred pointer unitary. On one label the result is identity up to phase, and on the other it is the noncentral relative unitary $W=U_0^\dagger U_1$ up to phase. Choose a representative of $W$ with eigenvalues $e^{\pm i\alpha}$ and $0<\alpha\le\pi/2$ after a possible overall sign. Pointer basis changes let the axis be chosen. All scalar phases acquired on the data must be included. With the same contact count and compensation on each site, they give just a common occupation rotation and an overall phase. These commute with the intervention and cancel in the invariant reader. Changing the pointer axis by conjugation leaves those scalar phases unchanged.

For a desired projective angle $0<\beta\le\pi/2$, the exact minimum number of encounters with the same site to synthesize the relative pointer rotation, with unrestricted pointer rotations between them and no additional memory, is

```math
k=\begin{cases}1&\beta=\alpha,\\
\max(2,\lceil\beta/\alpha\rceil)&\beta\ne\alpha.
\end{cases}
```

For the lower bound, the relative operation between the two occupations is a product of conjugates of $W$. This follows by comparing the two accumulated actions after each contact in the frame of the identity branch. Multiplication of two special unitary rotations of angles $a,b$ and Pauli axes with dot product $s$ has half-trace $\cos a\cos b-s\sin a\sin b$. Until the accumulated angle can reach the target, its projective angle increases by at most $\alpha$ per encounter. One encounter has precisely angle $\alpha$.

For the upper bound use $k-2$ aligned rotations. The remaining angle $\gamma=\beta-(k-2)\alpha$ lies in $(0,2\alpha]$. For the final two axes choose

$$
s=\frac{\cos^2\alpha-\cos\gamma}{\sin^2\alpha}.
$$

The interval for $\gamma$ ensures $-1\le s\le1$. Rotate the pair's resulting axis into alignment by a common conjugation. This synthesizes the desired angle, including for very weak couplings at a cost growing as $1/\alpha$. The one-encounter exception follows directly. The three coordinates used here parameterize two-by-two matrices. They are not a premise about the geometry of the external world.

Take $\beta=\pi/121$. The same sequence on each site implements [the 121-setting measurement](Probe.md). The difference mode reverses the pointer axis on one bank, without reversing the accumulated scalar phases. If the occupation labels were interchanged, the total measured count becomes $2N-T$ and the difference becomes $-D$. This swaps $O,F$ and also $A,B$. The score $P$ is unchanged. The calibrated construction uses the chosen labels throughout and has no need to infer which label means an empty site in the laboratory.

## 5. Scope of the conclusion

The construction reduces a particular experimental capability to an informative local encounter and controllability of a neutral pointer. It transfers the demand for control to a smaller system. It still needs an independently working pointer, access to the sites, reliable storage of earlier answers, a reproducible launch state and enough time. A weak contact may be mathematically sufficient and experimentally useless.

An alternative [two-angle construction](Echo.md) removes exact short-cycle aliases without tuning every step to a grid. It assumes a known pointer frame for the relative rotation. The [numerical checks](contact.txt) cover 24 pairs of hidden unitary channels, 32 target angles and a strictly resonant example. This proof does not select a specific coupling or explain why the universe supplies a neutral pointer with these controls.
