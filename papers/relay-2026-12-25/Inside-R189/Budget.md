# What is the least positive energy that can imitate the record?

**Daniel John Murray · The Bounded Observer · R189 · Main result**

[Guide](README.md) · [Finite test](Scan.md) · [Density coordinate](Density.md) · [Arithmetic](budget.py) · [Lean](LoadClock.lean)

At one fixed energy a positive quantum clock can give exactly the same waves as a constraint with a negative kinetic term. On a finite graph this can take just a shift of energy origin. [An exact construction](Positive.md) also handles unbounded momentum if an auxiliary channel can escape the matter load.

Here we impose two restrictions. Every clock channel carries the same matter operator. The clock has a known energy budget above its lower bound. Under these restrictions a single number separates the records, even with unknown hidden states. We solve for the *least budget* needed to defeat the test. A Hilbert space, the operators and the record rule are inputs.

## 1. Two matter labels and one shift

Let $\mathcal K$ be any complex clock Hilbert space, possibly including hidden channels. Pick a unitary $U$ on it. Use two copies for two matter labels. Define

```math
 M=\begin{pmatrix}3/4&U\\ U^\dagger&3\end{pmatrix},\quad
 P=\begin{pmatrix}0&0\\0&I\end{pmatrix},\quad
 F=\frac15\begin{pmatrix}4I&2U\\2U^\dagger&I\end{pmatrix},\quad Q=I-F.
```

$F$ projects onto vectors $(2Uw,w)/\sqrt5$. $P$ asks only for the second label. Measure energy from the clock's lower bound. The positive comparison is

$$
 H_t=(h\oplus h)+M+tQ,\qquad h\ge0,\qquad E=15/4,\qquad 0\le t\le 1/2.
$$

$t$ is a setting. The same self-adjoint $h$ acts on both labels. No commutation with $U$, finite dimension, momentum, locality or smoothness of $h$ is needed. The first bound even allows different $h$ across settings. The [stronger scan](Scan.md) keeps $h$ fixed.

Every matter eigenvalue lies strictly between 0 and $E$. Rotate the first component by $U^\dagger$ to reduce the matter part to a two by two matrix. At zero it has positive diagonal and determinant $5/4$. Adding $tQ$ preserves positivity. The complement $EI-M-tQ$ has positive diagonal and determinant $5/4-7t/4\ge3/8$. The test puts no forbidden energy into either matter level.

## 2. A sharp obstruction that tolerates unresolved levels

Put $b=1-2t/5$. The Hermitian part of the second row gives

```math
 \tfrac12\{P,M+tQ-EI\}
 =b\left(\tfrac54 F-I\right)+\tfrac t2 P. \tag{1}
```

On a unit vector $\psi=(u,v)$ with $`\|(H_t-E)\psi\|\le\epsilon`$, take the real part of $\langle P\psi,(H_t-E)\psi\rangle$. The clock contributes $\langle v,hv\rangle\ge0$. Consequently

$$
 b\left(\tfrac54\langle F\rangle-1\right)+\tfrac t2\langle P\rangle\le\epsilon,\qquad
 \boxed{\langle F\rangle\le\tfrac45+\epsilon}. \tag{2}
$$

The same bound holds for mixtures supported in that spectral window. There is no need to choose an eigenstate in a degenerate line. An additional bounded interaction of norm $\eta$ can be included by replacing $\epsilon$ by $\epsilon+\eta$. A mean energy equal to $E$ alone is insufficient.

## 3. A comparison that achieves one

On a ring of circumference $2\pi$, use normalized plane waves, $p=-i\partial_x$, $U=e^{ix}$, $w=e^{-2ix}$ and $A=2/5$. Consider

$$
 C_t=M+tQ-p^2/(2A),\qquad \Psi=(2Uw,w)/\sqrt5.
$$

Kinetic energies on the two components are $5/4$ and $5$. The rows of $M\Psi$ are precisely these multiples of the components. Since $Q\Psi=0$, the state is stationary at zero for **every** setting and has $\langle F\rangle=1$. This is a normalized eigenvector of the specified constraint on a ring. [Density](Density.md) gives a separate finite-resolution extension to the density domain and a reason an exact normalizable state can fail there.

**Sharpness at zero setting.** The ordinary positive clock $h=(5/3)(p+2)^2$ has the exact state $(3Uw,4w)/5$ at $E$. Its score is $(6+4)^2/(25\cdot5)=4/5$. The ceiling cannot be decreased.

**Exact escape price.** Allow a different budget $E'$ at the same physical floor and require a unit stationary state with score one. It must have the form $(2Uw,w)/\sqrt5$. The second row requires $hw=(E'-5)w$. Hence $E'\ge5$. This is sufficient on the ring. Use $h=(15/4)(p+2)^2+(E'-5)I$ for $E'\ge5$. To attain the lower bound zero at $E'>5$, give a separate unused mode energy zero. The least budget is exactly **5**. At that budget the target record survives the full scan. No measurement here fixes an absolute gravitational zero of energy.

## 4. What is actually read?

$F$ compares a matter label with a shifted clock. It does not generally commute with the full generator. On a sharp energy eigenspace with projection $\Pi$, the effect $\Pi F\Pi$ has exactly the stated mean. An energy-preserving implementation exists in the abstract instrument model. Extend the compressed effect by zero, call it $D$, and couple a degenerate memory via the block unitary with first column $(\sqrt{I-D},\sqrt D)$ and second column $(-\sqrt D,\sqrt{I-D})$. Its entries commute with the generator. Realizing it could require detailed knowledge of the generator.

The [scan](Scan.md) removes the need to implement that effect or prepare the superposition. It asks for spectral weight of **one bare label** and gives an explicit resolution and launch. Spectroscopy and a common budget remain substantial requirements.

## 5. Relation to the programme

The R188 probe test separates a spectral rule from a mean trajectory given the endpoint read. Equation (2) addresses a different ambiguity. Even after including the whole apparatus, an ordinary positive clock might imitate a gravitational constraint. Here the **energy available above the floor** bounds what such a clock can report. Does the theory of the observer supply an independently calibrated floor and a universal coupling, or are we assuming both to tell the two accounts apart?

A clock with selective loading, additional matter-dependent couplings, a larger budget or a different definition of a record remains possible. Those alternatives must be settled by dynamics or data.
