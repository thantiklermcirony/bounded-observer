# The minimum clock cannot reset itself exactly

**Daniel John Murray · Bounded Observer · R342 · Paper proof**

[Guide](README.md) · [Clock theorem](Clock.md) · [Test the constructions](cycle.py) · [Results](cycle.txt)

## The question

Take a device with the exact finish in [the clock theorem](Clock.md). Give it the best possible chance to return. Do not look at its answer. Attach no pointer. Continue applying the same unitary $V(z)$ with the same phase. Can a fixed number of ticks return the device to its original state for every phase?

At the minimum dimension $D=2N+1$, **no positive integer $T$ has $V(z)^T x$ proportional to $x$ for every phase.** Even the proportionality phase may vary with the input. This concerns exact common return times. Recurrence at a particular phase, approximate return and return under a new operation are different questions.

## 1. The last two directions

Use the decomposition proved in the clock theorem. Set $V=V(z)$. There are $N$ orthogonal pairs $L_1,\ldots,L_N$ and the launch line. At the input the pair $(x,y)$ maps to $L_1$, and after $N$ steps it maps unitarily to $(y,r)$ in $L_N$. The same $y$ occurs in both pairs. The remaining line $r$ maps to $x$ up to phase. This description includes $N=1$ with no intermediate pairs.

Write

$$
V^N x=\alpha(z)y+\beta(z)r.
$$

Both polynomials are nonzero as polynomials, since the terminal states span the whole pair. Choose an open arc on which neither vanishes. For each phase in that arc the vectors $x,Vx,\ldots,V^{2N}x$ span the entire space. To see this, one has

$$
V^{N+1}x=\alpha(z)Vy+\beta(z)Vr.
$$

Since $Vr$ is in the launch line and $\alpha(z)$ is nonzero, one obtains $Vy$ from the first $N+2$ orbit vectors. Advancing this identity gives $V^j y$ for $1\le j\le N$ within the first $2N+1$ orbit vectors. Each $V^j y$ completes the corresponding pair with $V^j x$.

## 2. A nonzero trace

The trace of $V^N$ is $N\langle y,V^N y\rangle$. The launch diagonal entry vanishes. Every one of the $N$ pairs gives the same trace contribution since each is a unitary translate of the pair $(x,y)$ and that translating power commutes with $V^N$. The trace on $(x,y)$ here means the sum of its two diagonal entries, irrespective of whether the subspace is invariant.

In the two-by-two unitary from $(x,y)$ to $(y,r)$, the off-diagonal entries have equal modulus. Thus

$$
|\mathrm{tr}(V^N)|=N|\beta(z)|>0
$$

on the chosen arc. Also $`q=\mathrm{rank}\, Q`$ is either $N$ or $N+1$, because each input pair carries one phase direction and $r$ either carries the phase or does not. Consequently $\det V=\det(U)z^q$.

## 3. Why an exact period is impossible

If $V^T x=\lambda x$, then $V^T=\lambda I$ wherever the orbit spans the space, since it commutes with each power of $V$. At a fixed phase every eigenvalue of $V$ is then a common scalar times a $`T`$th root of unity. Therefore

$$
\frac{\mathrm{tr}(V^N)^D}{(\det V)^N}
$$

takes only finitely many values. The common scalar cancels. This expression is continuous and nonzero on our connected arc, so it is a nonzero constant there. It follows that the polynomial $P(z)=\mathrm{tr}(V(z)^N)$ satisfies $P(z)^D=Kz^{qN}$ identically for a nonzero constant $K$. The order of vanishing on the left at zero is a multiple of $D$. On the right $qN$ is coprime to $D=2N+1$, since both $N$ and $N+1$ are. This is a contradiction.

## 4. How fast can a larger device return?

The launch is orthogonal to its first $N$ positive iterates by the finish condition. Suppose return does occur at $N+s$. Up to a scalar of modulus one the state at the time of the answer is $V(z)^{-s} x$. This vector is a polynomial through degree $s$ in $z^{-1}$. Hence no probability on it has a harmonic above $s$. Our answer has a nonzero harmonic at $N$, forcing $s\ge N$.

The bound is attainable with $4N$ dimensions. Use a ring with $2N$ pairs. At the first $N$ pairs apply the original qubit phase gates. At the remaining pairs use the complementary projections in reverse order. If $G_P(z)=I-P+zP$, then

$$
G_{I-P}(z)G_P(z)=zI.
$$

The state reaches a dedicated answer pair at tick $N$ and the input pair at $2N$ in state $z^N x$. This is again a single fixed step consisting of a block projection followed by a shift. It restores the launch ray. The phase can matter if another system coherently controls distinct inputs. The construction proves the least possible time for a coherent return. It leaves the least dimension for a reusable design between $2N+2$ and $4N$ inclusive. At $N=1$ the numbers coincide.

For the sixty-tick example, a 121-dimensional machine cannot have a phase-independent exact return time. A 240-dimensional design can return at tick 120. The [replay](cycle.py) checks the trace and orbit identities on finite examples and the reversal on every archived input. The impossibility argument covers the entire circle on paper. Lean checks the preceding dimension arguments.

## 5. What became of the record?

In this example the answer can be computed and uncomputed coherently. A distinct external copy is a new physical resource. If the *entire* closed pure state has returned to the same ray for all phases, any fixed reading of that state has phase-independent probabilities. Hence no nonconstant answer remains in that state. A laboratory may instead restore its calculator while leaving a record elsewhere. That is a different boundary around the apparatus.

The sharp next question is about that boundary. How little extra space is needed to restore the working part under a fixed operation while leaving one answer in a named memory? What changes if the same apparatus must do so again with an independent unknown input? A physical observer has to retain some differences while preparing to measure again.
