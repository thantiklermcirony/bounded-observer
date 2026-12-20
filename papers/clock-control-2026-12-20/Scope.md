# What the meter can see of the apparatus

[Face tests](FACES.md) · [Packet proof](FaceMap.md) · [Reversible lanes](fronts.py) · [Several room sizes](Quantum.md)

A command can change while the measured matter stays the same. The [single-scale proof](FaceMap.md) can accommodate a meter that reads the current command. Giving it the entire rotating tape introduces another possibility, even when the dynamics and the charge of the tape are fixed.

## 1. One fixed reversible machine

Use the same finite lanes at every site. Stream them, apply the transposition specified by the current tape symbol, then rotate each local tape by one position. A blank specifies the identity. Each allowed transposition exchanges two states of equal four-charge. The inverse first undoes the rotation, then the transposition, then the stream. No external choice is needed during the run. The program is part of the initial state. Give every symbol the same rest charge and no spatial current. This adds a uniform baseline. Degeneracy of the symbol charges is a model choice.

For an integer table history the label rule in [the preparation check](corners.py) gives a canonical outgoing lane state at each event. More generally one can choose any allowed outgoing state with exactly the same entire fine flux at that event. Local charge balance still holds because the charges of the incoming groups are determined by the preceding fine fluxes. Write one command carrying the actual arrival to the desired state. Whenever arrival and target agree, any symbol fixing that state is compatible. Choose capacities for the whole finite test family in advance. A finite compact preparation can be repeated with blank padding in time and uniform padding in space. For the finite-window tests a period larger than eight room lengths suffices in each direction, with readings taken on the designated cluster and its margins.

## 2. Reading the current symbol

**Conditional result.** Allow a translation-invariant meter to inspect the outgoing lanes, arrivals and current symbols at every event in a radius-$`R`$ window. It may use the entire content of each exposed symbol. Assume the symmetry, conservation and integer test hypotheses of [the packet proof](FaceMap.md), including null cancellation for all the microscopic variants used below. Set $r=R+1$ and $q=12(r+2)$. On the tested bounded integer class, the same scalar conclusion holds for every compatible choice of lanes and visible symbols.

First choose the canonical outgoing state at every site. Use a blank for unchanged arrivals and the arrival-target transposition otherwise. This prescription depends only on the table there and at neighbouring events one tick earlier. The resulting meter is a table rule of radius $r$. The packet proof therefore fixes its response.

Now reproduce any desired microscopic window. Match the radius-$`r`$ table with the compact extension of side $2r+5$ from that proof. Copy the desired outgoing lanes through radius $r$, using canonical lanes elsewhere. At radius $R$ and inside it, arrivals also match, so copy the original commands there. Fill the remaining commands by the charge-preserving prescription using actual arrivals and targets. This gives a second version of the very same compact input table. Its microscopic modifications lie within radius $r+1$.

At each of the fifteen translated alignments, add the same separated correcting packets to the two versions. The packet proof separates the enlarged support boxes using radius $r$. In particular the changed commands and every observation window touching them are clear of the corrections, since $(r+1)+R=2r$. Both corrected registers vanish on input. Subtract their vanishing output registers. The differences equal the uncorrected output differences because all corrections agree away from the changed windows. This last field has support of side at most $`4r+1<q`$. Eight translated face differences per row recover zero at the centre. Thus all the permitted microscopic versions give the canonical answer there.

The argument needs the alternative preparations in the null tests. It cannot infer their behaviour from a test of just the canonical program. It also assumes the meter sees only the specified moving window of symbols, even though the rest of the program is stored locally.

## 3. A hidden geometric response on the full tape

**Counterexample at one size.** Let the tape period be $P$ and $d=\gcd(P,q)>1$. The period can be arbitrarily long. Let $\alpha(t,x)$ indicate a marked symbol at the head. A meter seeing the whole tape can compute

$$
\phi(t,x)=\sum_{a=0}^{P/d-1}
\big(\alpha(t+ad,x)-\alpha(t+ad+1,x)\big).
$$

This is a function of the present local tape. Rotation makes it $d$-periodic with zero sum over every $d$ ticks, for every program. Give a symmetric step field just one nonzero entry $h_{00}=\phi$. Substitution in the [first-order geometric formula](FaceGeometry.md) gives the change

$$
H_{0j}=H_{j0}=0,\qquad
H_{ij}=\left(\Delta_i\Delta_j-\delta_{ij}\sum_{k=1}^3\Delta_k^2\right)\phi
\quad (i,j=1,2,3).
$$

The table is symmetric. Its divergence vanishes by commutation of differences. Every spatial face sums over $q$ times and therefore sees zero. Every time face is zero pointwise. Hence the law $W=\kappa U+H$ in the signed convention passes all the size-$`q`$ cancellation tests at every origin, including tests of averages over preparations. It uses the full local tape and at most two spatial steps. The extra response itself has an explicit geometric realization.

To see a nonzero effect, start with uniform lanes $b$ and blank tapes. The first two stationary lanes in [the lane definition](fronts.py) have identical charges. With $e,f$ their two unit vectors, the transposition of $b+e-f$ and $b-e+f$ fixes $b$. Use it as the marked symbol once per revolution at the spatial origin. The matter and program charge readings stay constant. At that event $\phi=1$ and $H_{11}=-2$. A window of $q+1$ ticks beginning there sees the extra sample, with a spatial face chosen to include the origin while excluding its backward neighbours. The hidden contribution to the corresponding row-1, column-1 sum is $-2$.

For two programs with identical matter and spatially compact output difference, vanishing face differences at every start permit a useful converse. A sliding sum over a spatial coordinate is injective on finite support, since its first difference gives equality at distance $q$. Eliminate the spatial sums one at a time. The time row is then fixed. Each remaining entry has zero sum over $q$ ticks, hence period $q$. If it also has period $P$, it has period $d$. Coprime periods force zero. The spatial support qualification matters. The [several-size analysis](Quantum.md) treats general fields.

## 4. What changes when the whole tape must be readable

Here is one sufficient construction under a **stronger comparison**. On a four-dimensional periodic grid of side $P>8q$ coprime to $q$, allow two programs with the same material history to be compared at every face start. Require their geometric face sums to agree. Each sliding sum is invertible on a cycle of coprime length by the preceding period argument. The geometric answer therefore agrees pointwise at fixed material history. This comparison alone says nothing about which parts of that history the meter uses.

Add a freely streaming two-colour carrier of equal charge in either colour. Write $b(t,x)=b_0(x_1+t)$. Each tape position contains two permitted commands, of which the current colour selects one. The inverse undoes the selection before the carrier stream. Permit both command slots to be read. Take canonical lanes for the comparison. Suppose the meter sees the full tape and the other local variables through space and time radius $R$.

Compare histories agreeing through radius $3R+1$ about the origin. Give the first carrier colour zero everywhere. Give the second colour zero for $x_1+t$ within $[-2R,2R]$ modulo $P$, and one elsewhere. Both colours agree in the observed window. At every observed spatial site, whenever colours agree, time lies within $[-3R,3R]$ modulo $P$. The arrivals and targets then agree, so a common command suffices. At all other times the two slots can carry the two different commands. Thus the complete rotating tapes can be made identical at every observed spatial site. The two meter readings coincide. Independence at fixed history transfers the result to any compatible programming.

This extra carrier and the comparison hypothesis reduce full access to a table rule of radius $3R+1$ when $q=12(3R+3)$ and the requisite finite probes fit. The ordinary single-cluster cancellation argument can then be applied. The construction is an example of sufficient access and preparation conditions. The one-size counterexample shows why some further condition is needed in general.
