# A one-qubit test with a finite clock allowance

[Correlation theorem](Price.md) · [Calculation](test.py) · [Transcript](test.txt)

This is a **proposed discrimination experiment**. The numbers come from the mathematical model. No hardware observations are included.

## The contract

The accessible probe evolves under $Z\otimes A+I\otimes H_E$ with $[H_E,A]=0$. The distinct eigenvalues of $A$ are known to be $\lambda_s=\lambda_0+s\Delta_\lambda$ for $s=0,\ldots,15$, with known $\Delta_\lambda>0$ and no outside or aliased levels. The coupling is a scalar plus a sum of single-qubit observables on the hidden side. All sign configurations occur with positive probability. The same hidden launch is prepared independently at the start of each trial. During a trial the same hidden system is retained. The probe can be prepared, rotated and read.

Compare these two hypotheses.

* A binary-weight model of four active hidden qubits gives the uniform level law.
* A model with **more** active hidden qubits has launch total correlation at most 0.0095 nats among them.

This comparison has an explicit gap. A nonuniform four-site model or a larger model above the allowed correlation cost can lie outside both hypotheses. The calibration of the grid and the correlation budget require independent justification. Failing the test alone does not count the hidden sites.

## Reading a label

For $N=2^m$ make $m$ successive visits, each with a fresh probe in $|+\rangle$. To obtain bit $b$, starting at $b=0$, let $j$ be the integer formed from the bits already read. Wait
$$
 t_b=\frac{\pi}{2^{b+1}\Delta_\lambda}.
$$
Conditional on level $s$ the relative phase of the probe is $2\lambda_s t_b$. Subtract $2(\lambda_0+j\Delta_\lambda)t_b$ with a known phase rotation. On a correct prefix the remainder is $\pi(s-j)/2^b$ and the $X$ reading gives the next bit with certainty. Even for a coherent hidden launch the sequence probabilities are a mixture over the same $s$, since all operations preserve the spectral blocks and the hidden register is traced out.

The total waiting time per label is $\pi(1-1/N)/\Delta_\lambda$. At $N=16$ the longest wait is eight times the shortest. One resettable qubit and four bits suffice to read the label, excluding the clock, controls and count table. Sixteen counters with 17 bits each can store all the bin counts through the complete experiment. There is no claim of autonomous or thermodynamically optimal operation.

A residual phase error at most 0.04 radians on every correct prefix gives conditional bit error at most $\sin^2(0.02)\le0.0004$. This allows timing error $\delta t_b$ and rotation error $\delta\theta_b$ whenever $`2\max_s|\lambda_s|\,|\delta t_b|+|\delta\theta_b|\le0.04`$. The union bound over four visits gives label error at most 0.0016, below $1/512$. More generally the test uses a bound of $1/512$ on total label error, which must also cover any other imperfections. Assume independent trials with fixed readout statistics.

## A predeclared decision

Prepare **65536 independent launches**, for 262144 waiting intervals. Accept the uniform model in this two-hypothesis comparison exactly when all sixteen counts are in **[3584, 4608]**, inclusive. With the stated assumptions, either classification error is below **0.000018**.

Indeed $C_{16}(1/4)>0.0095$ by the [rational check](test.py). Under the second hypothesis at least one true probability is outside $(1\pm1/4)/16$. Under the first they are all $1/16$. The readout can shift any one probability by at most $(1/32)/16$. The decision bands are $(1\pm1/8)/16$. Every relevant deviation thus has margin at least $d_0=(3/32)/16$.

For each tail take the closest allowed binomial mean to the cutoff, by monotonicity. Both the cutoff and that boundary mean are at most $u=(1+1/4)/16$. The binomial tail for crossing a cutoff $x$ on the far side of the mean $y$ is bounded by $\exp[-n D_{\rm Ber}(x\Vert y)]$ by exponential Markov optimization. Between the two arguments the second derivative in $x$ is $1/(x(1-x))\ge1/u$ and the divergence and first derivative vanish at $y$. The exponent is at least
$$
 n d_0^2/(2u)=14.4.
$$
There are at most 32 tails for rejecting the uniform model, and a single offending bin suffices for the other direction. The common bound is $32e^{-14.4}<0.000018$. This proof needs no independence between the sixteen counts within one histogram.

## A failure that must remain in the record

Give the five-site competitor weights $1,1,2,4,7$ and the uniform-bin preparation from [Price](Price.md). Its correlation cost is about 0.0359603 nats. It is *outside* the second hypothesis. All ideal readings agree with the four-site source. The calculation also checks agreement under the same imposed phase offsets. Collecting more answers from this particular probe cannot break that equality.
