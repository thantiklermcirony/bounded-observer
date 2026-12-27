# A source and a receiver governed by the same local rule

[Overview](README.md) · [Change the preparation](index.html) · [Finite comparison](Comparison.md) · [Test protocol](Trial.md) · [Evidence](Checks.md)

## Question and answer

Can a finite system send something to another system through a carrier, have the second interaction restore the carrier perfectly, and do this again with neither store changed?

In the model below one short history condition fixes the amplitudes for sending. It leaves a freedom in receiving. Perfect return fixes that freedom on the used rows and selects an entangled state of the stores. With the matched interaction, replacing this state by a classical record of **exactly the same two charges** spoils the return. Two different time scales appear depending on whether the joint charge is known.

The comparison here involves a jointly prepared source and receiver. The [independent-reader result](Comparison.md) is a different experiment. Keeping that distinction avoids treating shared preparation as knowledge gained by observation.

## 1. What is assumed?

Two stores have levels $0,\ldots,S$, $S\ge1$, with one state per level. A carrier has two occupation bits. The four letters $x=00,01,10,11$ carry excess $e_x=-1,0,0,1$ above the incoming blank $b=01$. Each occupied bit can mean a pair of modes of total energy four in the earlier model. Only the additive charge enters the mathematics.

Each time, a blank meets store A, then store B, then leaves forever. Apply the **same** charge-conserving unitary $U$ at both contacts. There are no other labels, interactions or feedback. The stores need not start independently. Count an exact return only when the outgoing carrier is in $b$, including its orientation. One can retain every outgoing carrier and measure at the end. For $n$ rounds, budget $n$ incoming blanks, with $n$ charges, and the outgoing slots. A specified order and a final measurement are inputs. No metric or space dimension is used.

Write the emission column as

```math
 U|i,b\rangle=\sum_{x:\,0\le i-e_x\le S} a(i,x)|i-e_x,x\rangle .
```

Assume every legal letter occurs with nonzero amplitude. Assume that the **amplitudes**, including phase in a common basis, of all paths with given initial and final levels agree at lengths one and two. This is stronger than matching frequencies. It is an empirical condition one can try to falsify. It is not implied by boundedness or conservation.

## 2. From two contacts to a unique emission column

The two holding amplitudes agree at each level. Put a hold either before or after one upward step. Cancelling its nonzero amplitude shows that all holds equal a common $t$. An up-down loop has amplitude $t^2$ by comparison with two holds. Thus on the line there are nonzero $v_i$ with

```math
 a(i,x)=t\,v_{i-e_x}/v_i .
```

Choose $v_0=1$ and define the rest from the upward steps. The loop relation gives the reverse steps. All longer amplitudes now telescope. Choose the common level phases and a global gate phase to make these amplitudes positive.

Let $A_S$ have diagonal two, neighbors one and other entries zero. For $L=S+2$ write
$$
 h_i=\sqrt{2/L}\sin(\pi(i+1)/L),\qquad
 \lambda_S=\cos^2(\pi/(2L)).
$$
Column normalization gives $A_S |v|^2=|t|^{-2}|v|^2$. The positive sine vector has eigenvalue $4\lambda_S$. Taking its inner product with the strictly positive solution forces that same eigenvalue. The recurrence with zero exterior fixes the vector up to a scalar. Hence
$$
 \boxed{a(i,x)=\sqrt{\frac{h_{i-e_x}}{4\lambda_S h_i}} .}
$$
Conversely these normalized columns satisfy the history condition. Different incoming levels have distinct total charges, hence the columns are orthogonal. No uniqueness of the rest of $U$ follows.

One implementation is a real reflection in each charge sector interchanging the blank column and the specified output. For unit vectors $p,q$ here, subtract twice the projection onto $p-q$. It swaps them since their inner product is real. This gives $U=U^\dagger=U^{-1}$, leaving unused directions fixed. The probability dynamics have stationary weights $h_i^2$ since the two directions of an edge carry equal weight $h_i h_j/(4\lambda_S)$.

## 3. A single perfect return forces a fixed joint state

First allow **any** completion of the specified columns. Let $E$ be the isometry that sends a joint vector $v$ through the first interaction on a blank, and $R$ the isometry that runs the second interaction backwards from a blank. Let $B$ extract the blank component in the intermediate carrier. In the positive convention,
$$
 B E=B R=t I,\qquad t=1/\sqrt{4\lambda_S}>0 .
$$
For $R$ this uses only the blank-to-blank matrix elements of $U^\dagger$. If a unit input $v$ gives a blank with probability one, then $Ev=Rv'$ for some unit vector $v'$. Applying $B$ proves $v'=v$. This result also holds with an untouched purifying system. Consequently an exact one-round return repeats forever with fresh blanks.

There is a finite-error version. Let $K=R^\dagger E$ and $`p=\|Kv\|^2`$. Write $Ev=RKv+\eta$, with $\eta$ perpendicular to the range of $R$. Since $BB^\dagger=I$ and $BR=tI$,

```math
 t^2\|v-Kv\|^2\le(1-t^2)(1-p).
```

Indeed $t(v-Kv)=B\eta$ and $B(I-RR^\dagger)B^\dagger=(1-t^2)I$. This bounds the unnormalized return vector, without claiming that a single observed success establishes a probability of one.

**Which inputs can do it?** Resolve the total store charge $q$. Through both interactions a blank-to-blank amplitude preserves $q$. A perfect vector in one sector has form $\sum_i c_i|i,q-i\rangle$. Its first marginal is diagonal. Since the second contact cannot affect that marginal when outcomes are ignored and the joint state returns, $|c_i|^2$ is stationary for the emitting walk. The only stationary law is $h_i^2$, by detailed balance and zero current at the two ends. In particular it occupies every level, so $q=S$ and $c_i=h_i e^{i\theta_i}$.

Compare $Ev=Rv$ at fixed final A level $j$. For each legal letter, with $i=j+e_x$, the necessary and sufficient condition is
$$
 \langle S-i,x|U^\dagger|S-j,b\rangle
   = e^{i(\theta_i-\theta_j)}a(S-j,x).
$$
This follows from $h_i a(i,x)=h_j a(S-j,x)$ and reflection of the sine. The adjacent links determine all relative phases. There is at most one perfect state, up to an overall phase. A mixed state with unit success would have to be supported there too. A self-adjoint completion gives the unique state
$$
 \boxed{|\Omega_S\rangle=\sum_{i=0}^S h_i |i,S-i\rangle .}
$$
The two sites exchange charge through a carrier while the outgoing blank and joint state are restored. The state can be prepared in a **single total-charge sector**. No absolute phase is measured.

There is a concrete trap. Precompose the reflection with a minus sign on incoming 11, leaving every other letter alone. All blank-input emission columns are unchanged, even in long source-only runs. This changes only one direction of the phase condition on every neighboring pair. No perfect common state remains. At $S=4$ the original state returns a blank on the first round with probability about 0.335052 under this rival, against one for the reflection. See [the comparison](trial.txt) and [complex completions](rigid.py).

## 4. Exact return law for the reflection

The pass probability after $n$ consecutive rounds is $`\|K^n v\|^2`$. In sector $q$ put $u=|q-S|$, $r=S-u$ and index the possible A levels from $\max(0,q-S)$ through $\min(S,q)$. Set $D_q(i)=\sqrt{h_i/h_{q-i}}$ and also use $D_q$ for the diagonal matrix of these entries. Direct multiplication of the two emission amplitudes gives
$$
 \boxed{K_q=D_q \frac{A_r}{4\lambda_S}D_q^{-1}.}
$$
The off-diagonal factor for $i\to j$ is $\sqrt{h_j h_{q-i}/(h_i h_{q-j})}$. Two holding letters explain the diagonal two. The formula also holds when just the relevant rows equal the adjoint columns. This identity makes the finite-duration answer a singular-value calculation. A largest eigenvalue alone need not give it.

**Known total.** At $q=S$ the diagonal is identity. The leading vector is $h$. The largest all-blank probability on states orthogonal to it is exactly
$$
 p_{\rm same}(n)=\left(\frac{\cos^2(\pi/L)}{\lambda_S}\right)^{2n}.
$$
For 5% miss the first horizon is asymptotic to $[2\log(20)/(3\pi^2)]L^2$. For the classical mixture with the same paired-charge distribution as $\Omega_S$, success is instead $`\sum_i h_i^2(K_S^{2n})_{ii}`$, tending to $\sum_i h_i^4=3/(2L)$ by the sine sum. This mixture is not orthogonal to $\Omega_S$. For five levels the limiting probability is 1/4, so this specific one-copy test cannot guarantee 95% rejection of that mixture.

**Wrong total.** The exact worst probability is $`p_{\rm other}(n)=\max_{q\ne S}\|K_q^n\|_{\rm op}^2`$. For fixed $c>0$,
$$
 \boxed{\lim_{S\to\infty}p_{\rm other}(\lfloor c L^3\rfloor)=e^{-\pi^2 c}.}
$$
Here are the estimates. Reflection suffices to examine $q=S-u$. The entries squared of $D_q$ are $\sin(\pi(i+1)/L)/\sin(\pi(i+u+1)/L)$, monotone in $i$. The condition number is $\sin(\pi(u+1)/L)/\sin(\pi/L)\le u+1$. Thus each squared norm lies between $(\lambda_{S-u}/\lambda_S)^{2n}$ and $(u+1)^2$ times that number. Since the derivative of $\log\lambda_{L-2}$ in $L$ is $\pi\tan(\pi/(2L))/L^2\ge\pi^2/(2L^3)$, the upper bound is at most $(u+1)^2e^{-\pi^2 un/L^3}$. This controls the large offsets uniformly.

For each fixed $u$, the top eigenvalue factor squared tends to $e^{-\pi^2 cu}$. Divide out the top eigenvalue. The remaining modes vanish in operator norm since the next eigenvalue ratio is $1-\Theta(L^{-2})$ and the diagonal condition number stays bounded. The transformed top projector has norm $`\|D_q h^{(r)}\|\|D_q^{-1}h^{(r)}\|`$, where $h^{(r)}$ is the normalized sine on the shorter ladder. Both factors tend to one. Away from the endpoints the diagonal tends uniformly to one, and the omitted endpoint mass can be made arbitrarily small with bounded diagonal and inverse. Hence offset one wins in the limit. Monotonicity gives the 5% deadline $[\log(20)/\pi^2+o(1)]L^3$.

This is the worst-case duration of a **specified local return test**. Directly measuring total charge would decide a wrong-total alternative at once. The cubic coefficient also occurs in the independent reader's narrow-width lower bound because the same spectral edge is being differentiated. The two experimental questions are different.

## 5. Where this sits

Coherent absorbers and restrictions from reversing a quantum interaction have prior theory. See [Stannigel, Rabl and Zoller](https://arxiv.org/abs/1112.1690), [Tsang on quantum reversal](https://arxiv.org/abs/2402.02502) and [Girotti, Godley and Guţă on discrete quantum Markov chains](https://arxiv.org/abs/2408.00626). The finite calculation here combines identical local interactions, two-step path amplitudes, the blank-component identity and exact charge-sector powers. No claim of historical priority has been established.

The setting assumes complex quantum mechanics, amplitude composition, a charge ladder, the interface, common calibration and an ordered sequence of contacts. It neither selects an actual particle species nor derives gravity, the origin of the universe or subjective experience. The attractive point for the larger programme is narrower. One can now distinguish what is learned about an emitter from what is learned about the two systems **in relation to each other**.
