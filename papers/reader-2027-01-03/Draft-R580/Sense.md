# Which crossing keeps the orientation?

**R580 · A two-branch counterexample**  
[Position and delay test](Delay.md) · [Grid calculation](sense.py) · [Checks](sense.txt)

A converter succeeds with certainty on every input. It passes the position test at every delay and preserves the incident momentum with certainty on some inputs. The two walks have exactly the same spectrum at every momentum. Nevertheless their crossings **at the same origin** have opposite orientations. To infer orientation there, one needs a successful branch preserving momentum **at that origin**, or a separate argument ruling out the other shifts.

## Two walks

Let $k=(q,y,z)$ be phase coordinates and let $h=(\pi,0,0)$. Use the Pauli triples $(P_1,P_2,P_3)=(X,Y,Z)$ and $(Q_1,Q_2,Q_3)=(Z,Z,X)$. With $p=(2q,y,z)$, define

$$
 H_i=e^{iqQ_i/2},\qquad
 A(k)=\prod_{i=1}^3 H_i e^{ip_i P_i} H_i^\dagger,\qquad
 W(k)=A(k+h)^\dagger A(k),\quad S(k)=W(k)^\dagger .
$$

All entries are Laurent polynomials. The half-angle factors occur only in conjugations, which have integer harmonics of magnitude at most one. Thus $A$ has coordinate radii at most $(5,1,1)$ and both walks at most $(10,2,2)$. Use 48 sites on each axis. This permits the shift $h$ and satisfies the sampling bound of [Delay](Delay.md) with common radii $R=M=10$.

Periodicity gives $W(k+h)=S(k)$. Both walks have determinant one and the same real trace, hence the same spectrum even without a shift. At zero both are identity. Since $Q_i$ anticommutes with $P_i$, the extra $\pi$ in the conjugation reverses each axis at zero. The first phase $2q$ also gains a harmless $2\pi$. Consequently

$$
 A(k)=I+i(2qX+yY+zZ)+O(|k|^2),\qquad
 A(k+h)=I-i(2qX+yY+zZ)+O(|k|^2).
$$

The three receiver derivatives after division by $i$ are $(4X,2Y,2Z)$. Those of the sender have the opposite signs. The alternating trace $\mathrm{tr}(C_1[C_2,C_3])/i$ is therefore $+64$ and $-64$ respectively, in the same coordinate order.

## A trace-preserving conversion

Write $W=w_0 I+i(w_x X+w_y Y+w_z Z)$ with real coefficients on the phase torus. Define two Kraus operators by their action on an incoming momentum $k$. The first applies $K(k)=[W(k),Z]/2$ and keeps $k$. The second applies $J(k)=(w_0+i w_z)I=W_{00}(k)I$ and sends it to $k+h$. The shift is a site-dependent phase in position space. It adds no displacement. Both branches have displacement radii at most $(10,2,2)$.

Because $S=W^\dagger$ and $W+S=\mathrm{tr}(W)I$, the commutator satisfies $WK=KS$. Also $W(k+h)J(k)=J(k)S(k)$. Hence after any sender delay followed by conversion and the matched inverse receiver delay, both operators are unchanged. Since the momentum shift is a permutation,

$$
 K^\dagger K=(w_x^2+w_y^2)I,\qquad
 J^\dagger J=(w_0^2+w_z^2)I,\qquad
 K^\dagger K+J^\dagger J=I .
$$

All outcomes are accepted. At $k=(0,\pi/4,0)$ one has $W=iY$, $K=-X$ and $J=0$, so momentum is preserved with certainty. At $k=0$ one instead has $K=0$ and $J=I$. The latter branch compares the sender crossing at zero with the receiver crossing at $h$, where the orientations agree. This explains exactly why the test at one momentum cannot register an orientation at another. The [script](sense.py) checks the algebra on 110,592 momenta and compares both branches at three finite delays. The identity for arbitrary delays is the intertwining argument above.
