# R80 follow-up · Let the detector run backwards

[R81 guide](../README.md) · [Direction test](../Law/README.md) · [Python calculation](R80-reverse.py) · [Numerical checks](R80-reverse.txt)

Suppose the storage position can release the tape back onto site 8. Let the forward rate be $\kappa$, the reverse rate $\eta>0$, and $R=\kappa/\eta$. These are state-independent jumps. Use the same nine-site path and set $\gamma=1$. The first arrival still takes mean time
$$
 T_{\rm first}=9/\kappa+134\kappa/735 .
$$

After a reverse jump the starting position for recapture is 8. The integrated equation in the [capture proof](../../R80/Capture/README.md) then has right-hand side $-P_8$. Its unique solution is $I/\kappa$, as substitution shows. So the mean wait to **return** is $9/\kappa$. Storage lasts on average $1/\eta$. The cycles restart the clock at 8 independently of the data. Their long-run ready fraction and uninterrupted survival for duration $t$ are
$$
 P_{\rm ready}=\frac{1/\eta}{1/\eta+9/\kappa}=\frac{R}{R+9},\qquad
 P_{\rm stay}(t)=\exp(-\kappa t/R).
$$
This concerns availability at the storage position. Leaving storage need not immediately erase a bit. Repeated returns of the same tape are not new independent measurements.

At $R=891$ a random inspection sees storage occupied **99%** of the time. At the fastest first-arrival rate $\kappa\simeq7.02607$, the probability of staying continuously in storage for 100 time units is only **45.45%**. A single inspection and a reliability guarantee answer different questions.

For required survival $1-\epsilon$ over duration $t>0$, the fastest permitted rate for first arrival is the smaller of $\sqrt{9\cdot735/134}$ and $-R\log(1-\epsilon)/t$. For $\epsilon=0.01$ and $t=100$ this gives

| Forward to reverse rate ratio | Best permitted rate | Mean first wait | Long-run ready | Uninterrupted storage |
|---:|---:|---:|---:|---:|
| 891 | 0.08955 | 100.52 | 99.00% | 99.00% |
| 9,000 | 0.90453 | 10.11 | 99.90% | 99.00% |
| 90,000 | 7.02607 | 2.56 | 99.99% | 99.22% |

This separate follow-up is a paper calculation with a Python check. It provides no equilibrium or finite-reservoir derivation of the rate ratio. The next question is what supplies that ratio, the blank tape and the low-error storage for repeated independent records, with the cost counted inside the same system.

