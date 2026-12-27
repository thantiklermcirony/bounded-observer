[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/Forward.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# How long can the first flash look memoryless?

Daniel John Murray · Bounded Observer · R302 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R302/forward.py) · [Results](../../../papers/relay-2026-12-28/Inside-R302/forward.txt)

Start each time with the same uniform body and watch until the first flash. Record its time alone. Can the variation forced by R301 be detected this way?

**A single fixed device passes the first 141 survival tests exactly.** It first misses at tick 142 by about $3.46\times10^{-92}$ in absolute probability. Even given the entire arrival time from every independent launch, distinguishing it from a geometric law with both error probabilities at most 5% requires more than $1.74\times10^{89}$ launches. A neighborhood of devices within $0.01$ in unitary operator norm of an explicit center still requires more than **558 billion**.

Every such device must eventually disagree. We prove a universal upper limit of 63254 ticks on the first exact miss. The longest possible exact agreement between these bounds is open. The practical obstruction already follows from one example.

## 1. What is measured

At the R301 minimum write the effect of silence as

```math
 E=bI+(a-b)P,\qquad
 D=252,\quad \mathrm{rank}\,P=64,\quad
 a=\frac{64}{253},\quad b=\frac{2945}{11891},\quad
 c=\frac{\mathrm{Tr}\,E}{D}=\frac{63}{253}.
```

Use a fresh empty light input each tick. On silence the same single amplitude block $K=U\sqrt E$ acts on the continuing body. There is no internal reset, change of $U$, reversal or coherent return of light. The unitary $U$ can be chosen freely by rotating the no-light output sector of the completed R301 interaction. That preserves all its one-step effects and sector means. We assume this freedom throughout.

Start each launch from $I/D$. The probability of silence through $t$ ticks is $`s_t=\|K^t\|_F^2/D`$, with $`\|\cdot\|_F`$ the Frobenius norm. Our comparison law is $c^t$. No packet label, remaining body state or external preparation label is read. The distinction between a uniform marginal and access to its preparation matters here. See [History](History.md).

Set $f=16/63$, $X=P-fI$, $T=K/\sqrt c$ and $S_t=s_t/c^t$. Then $T^\dagger T=I+X/47$, $S_0=S_1=1$. Two successive differences give

$$
 47^2D(S_{j+1}-2S_j+S_{j-1})=F_j,\qquad
 F_j=\mathrm{Tr}(X M_j X M_j^\dagger),\qquad M_j=T^{j-1}U.
$$

Indeed the first difference is $\mathrm{Tr}(XT^j(T^\dagger)^j)/(47D)$. For the next subtraction use $TT^\dagger-I=UXU^\dagger/47$. Thus just 140 real equations $F_1=\cdots=F_{140}=0$ suffice for 141 passes. They avoid subtracting nearly equal, tiny probabilities.

## 2. A fixed device and an existence certificate

Split the space into four blocks of size three and sixty of size four. In each block of size $d$ project onto the normalized all-ones vector. This gives exactly the required $P$ up to a choice of coordinates. Take $U$ diagonal in those coordinates, with entries $1,e^{i\theta_1},\ldots,e^{i\theta_{d-1}}$ separately in each block. There are 188 free real phases. Let $F$ denote the first 140 equations as a vector.

The [script](../../../papers/relay-2026-12-28/Inside-R302/forward.py) supplies a center $\theta_0$ by listing integers $m$ in block order. Each phase at that center is the unit complex number $(1+ix)/(1-ix)$ with $x=m/10^{16}$. A numerical search suggested this center. The proof uses a rational matrix $C$ of size $188\times140$ proposed by a floating solver and then checked with integers. All vector and matrix norms in this section are maximum and induced maximum row-sum norms unless otherwise specified.

The replay certifies

```math
 \|F(\theta_0)\|_\infty<10^{-13},\qquad
 \|C\|_\infty<1,\qquad
 \|I-\widehat J C\|_\infty<0.001 ,
```

where $\widehat J$ is the rational difference matrix specified below. Every entry of the true Jacobian at the center differs from this estimate by less than $0.0000041$. Each second partial derivative of a single block contribution is bounded by $800000$. Each column of the Jacobian depends on at most three phases, since the trace adds over blocks. Hence the map

$$
 z\longmapsto z-F(\theta_0+Cz)
$$

on the closed 140-dimensional box $`\|z\|_\infty\le10^{-10}`$ has derivative norm at most

$$
 0.001+188(0.0000041+3\cdot800000\cdot10^{-10})<0.05.
$$

Its value at zero and this Lipschitz bound put its image inside the box. Contraction gives a fixed point and thus an exact solution. For the next trace the same replay puts the center estimate between $-1.050$ and $-1.049$. The first partials have modulus at most 3000, so at the solution $`-1.051<F_{141}<-1.048`$. This proves the first miss is at 142, with

$$
 1.048<47^2D(1-S_{142})<1.051.
$$

The stored center itself need not solve the equations exactly. Section 3 also tests that particular unitary and a whole neighborhood.

### Arithmetic details for independent checking

Use scale $Q=10^{30}$. Round each real and imaginary part of the diagonal phases down to a multiple of $1/Q$. In a block put

```math
 A=\sqrt{b/c}\,I+(\sqrt{a/c}-\sqrt{b/c})P .
```

Round the two square roots down on the same grid using integer square roots. Form $M_1=U$ and $M_{j+1}=U A M_j$ with these rounded factors and round each resulting component down once per step. All trace evaluations on these matrices are exact. For example the block trace equals

```math
 \frac{|\sum_{i,k} M_{ik}|^2}{d^2}
 -\frac f d\left(\sum_i|\sum_k M_{ik}|^2+\sum_k|\sum_i M_{ik}|^2\right)
 +f^2\|M\|_F^2 .
```

The denominator $(756Q)^2$ suffices. The script evaluates the two real arrays separately and adds.

Here use operator norms. We have $(a/c)^{141}<10$ and $`\|M_j\|<4`$ for $j\le141$. The initial error is below $2/Q$. The errors in $U,A$ are below $2/Q,1/Q$ respectively, since the latter rounds two orthogonal eigenblocks. The rounded product has norm below $1.01$ and error below $4/Q$. Component rounding costs at most $6/Q$. Thus the matrix error at each step is at most $1.01$ times the preceding error plus $22/Q$, staying below $20000/Q$. Since $`\|X_{\rm block}\|_F^2=1-2f+df^2<1`$, the trace error is below $9\cdot20000/Q<10^{-23}$ per block.

The product for $M_j$ contains $j$ diagonal phase factors. Its first and second partials have operator norms at most $j$ and $j^2$ times $(a/c)^{(j-1)/2}$ by the product rule. In the trace these give bounds $2j(a/c)^{j-1}<3000$ and $4j^2(a/c)^{j-1}<800000$.

For each coordinate use $h=10^{-11}$ and perturb its phase by multiplying by $(1+ih/2)/(1-ih/2)$. The angle differs from $h$ by at most $h^3/12$. Subtract only the affected block's two trace estimates and divide by $h$. Each resulting Jacobian entry has error at most

$$
 2\cdot10^{-23}/h+800000h/2+3000h^2/12.
$$

These bounds also cover the few last digits of a rationally specified phase. No assumption on the accuracy of the proposed inverse enters the proof.

## 3. Why waiting longer does not solve the measurement problem

Let $q_t=s_{t+1}/s_t$ be the conditional probability of another quiet tick. Then $b\le q_t\le a$ by the spectrum of $E$. In the exact construction both first-flash laws agree through tick 141. The surviving mass is $c^{141}\approx7.36\times10^{-86}$. Even after this point, couple the next binary results with the same uniform draw. Each step has mismatch probability at most $1/253$, and both continue with probability at most $c$. Total variation for one full arrival time is therefore at most $c^{141}/190$.

A likelihood calculation is stronger. Write $V_t$ for the chi-square divergence of the remaining waiting time from the geometric comparison, conditional on $t$ quiet ticks. We use $\chi^2(P,Q)=\sum(P-Q)^2/Q$. Separating flash and silence gives

$$
 V_t=\frac{(q_t-c)^2}{c(1-c)}+\frac{q_t^2}{c}V_{t+1}.
$$

This follows by expanding $1+V_t=\sum P^2/Q$ on the two branches. The second factor is at most $\lambda=a^2/c<1$. The first term is at most $1/(63\cdot190)$. The resulting series converges by geometric domination since the probability of $j$ more quiet ticks is at most $a^j$. In the exact construction,

$$
 V_0\le c^{141}/[63\cdot190(1-\lambda)]<8.28\times10^{-90}.
$$

For $n$ independent launches the divergence plus one is $(1+V_0)^n$. By Cauchy–Schwarz total variation is at most $\sqrt{\exp(nV_0)-1}/2$. Two errors at most $0.05$ require total variation at least $0.90$, hence $n\ge\log(4.24)/V_0$. Giving the whole time permits any earlier stopping rule based only on the quiet record. These counts refer to launches from the stipulated mixed state. They are not costs for experiments with a different preparation or a reversible control.

### The precision of the interaction

Fix $E$ and perturb the center unitary by at most $\eta$ in operator norm, even if the perturbation mixes blocks. Telescoping the $j$ unitary factors changes $M_j$ by at most $j\eta(a/c)^{(j-1)/2}$. The full trace $F_j$ changes by at most $2j\eta(a/c)^{j-1}Df(1-f)$ since $`\|X\|_F^2=Df(1-f)`$. Sum the second differences and use $S_t\ge(b/c)^t$. For $1\le t\le140$ this gives

```math
 |q_t-c|\le g_t=c(c/b)^t
 \left[\frac{t\,10^{-13}}{47^2D}
 +\frac{\eta\,t(t+1)f(1-f)(a/c)^{t-1}}{47^2}\right].
```

Since $q_0=c$, the following bound uses just 140 rational terms and a tail,

$$
 V_0\le \sum_{t=1}^{140}\frac{\lambda^t g_t^2}{c(1-c)}
 +\frac{\lambda^{141}}{63\cdot190(1-\lambda)} .
$$

For the listed center itself this is below $8.64\times10^{-39}$. For $\eta=0.01$ it is below $2.588\times10^{-12}$. This is the source of the 558 billion lower bound. The perturbation is fixed throughout the experiment. Changes to the singular values, other outgoing channels read by the observer or drift between preparations are different hypotheses.

## 4. Why exact agreement must end

Here is a bound requiring no Jordan simplicity assumption. Let $\lambda_i$ be the $g$ distinct eigenvalues of the invertible $T$, and $l_i$ their largest Jordan block sizes, with $L=\sum l_i\le D$. Expanding the powers of the Jordan blocks gives

$$
 T^t=\sum_i \lambda_i^t A_i(t),
$$

where $A_i$ is a matrix polynomial of degree $l_i-1$ with nonzero leading coefficient. Thus $D S_t$ is a sum over products $\lambda_i\overline{\lambda_j}$ to power $t$ times polynomials of degrees at most $l_i+l_j-2$. For $i=j$ the leading coefficient is strictly positive from the squared norm.

For each distinct squared radius $r$ let $m_r=\max_{|\lambda_i|^2=r}l_i$. Form the polynomial

$$
 H(z)=(z-1)^2
 \prod_{i\ne j}(z-\lambda_i\overline{\lambda_j})^{l_i+l_j-1}
 \prod_r(z-r)^{2m_r-2}.
$$

All off-diagonal factors occur in conjugate pairs, so $H$ is nonnegative on the real line. Its degree is at most

$$
 2+2(g-1)L-g(g-1)+2(L-g)
 =2+2gL-g^2-g\le D(D-1)+2.
$$

Apply the coefficients of $H$ to the sequence $S_t-1$ starting at zero. For a term $t^k z^t$ this gives $`(z\,d/dz)^k H(z)`$. The constant comparison and all off-diagonal terms vanish. At each radius all lower derivatives vanish up to order $2m_r-2$ exclusive. The derivative at that even order is nonnegative, so each surviving diagonal contribution has nonnegative sign.

At the smallest radius there is a strictly positive contribution. This radius is less than one, since the squared singular values of $T$ are nonconstant with arithmetic mean one, hence $|\det T|<1$. No off-diagonal product can equal the smallest squared radius. Equality in modulus would force both factors to have smallest modulus, then positivity would require identical phases and hence the same eigenvalue. The root therefore has precisely the specified even multiplicity, allowing multiplicity zero. At least one diagonal term has that degree and positive leading coefficient. Thus some forward reading must differ by tick $D(D-1)+2$.

**A crude uniform error floor.** For an alternative calculation consider $s_t-c^t$ and the characteristic polynomial of the linear map $Y\mapsto KYK^\dagger$ multiplied by $z-c$. Its coefficients annihilate that sequence by Cayley–Hamilton, including at the algebraic index $-1$ since $K$ is invertible. At that index the difference is

$$
 \Delta=(64/a+188/b)/D-1/c>0 .
$$

Divide the polynomial by its constant term. The absolute coefficient sum is at most $(1+1/c)(1+1/b)^{D^2}$ since every root coming from the linear map has modulus at least $b$. Hence at some forward tick through $D^2$, the absolute discrepancy is at least $\Delta$ divided by that sum bound. Its base-ten logarithm is about $-44599$. This is a mathematical finite bound, with no useful promise of experimental visibility. No negative time operation is used by the observer.
