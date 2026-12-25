# Which hidden change can the readers identify?

[Exact walk counts](check.py) · [Output](check.txt) · [Two-time formula](../Delay/README.md) · [Local rules](../Carrier/README.md)

Consider fresh trials with known links, known preparation and a known control sign for calibration. Assume the entrance is one of our three designs. No number of simultaneous inspections on fresh trials separates them. Even observing **all** delayed file histories leaves one ambiguity.

## 1. The earliest difference has to go to the entrance and back

Let $x=P_\ell e^{-itH}|0\rangle\ne0$ and let $k$ be the least index with $x_k\ne0$. Put $W_a=\prod_{j=0}^{a-1} w_j$ and $m=k+r$. The unconditional probability $B(u)$ of the wrong product at delay $u$ starts as follows.

| Design | First term |
|---|---|
| One port | $\lvert x_k\rvert^2(W_k W_r)^2 u^{2m}/(4(m!)^2)$ |
| Split twins, shift $\delta\ne0$ | $\delta^2 \lvert x_k\rvert^2(W_k W_r)^2 u^{2m+2}/(4((m+1)!)^2)$ |
| Twins, zero shift | Identically zero |

To prove the table expand the analytic propagators in powers of $u$. Entries of matrix powers sum products over walks, including on-site steps. Pad the missing odd entrance with a decoupled site. The difference at a site $j\ge r$ must involve a walk touching site zero. The shortest such walk goes from $k$ straight down to zero and straight up to $r$. Only the even path allows this walk in the one-port design. Its weight is $W_kW_r$. For the split design that walk cancels. The first difference needs a single insertion of the shift at zero, multiplying the weight by $-\delta$ in the even minus odd difference. The first possible order is unique in both endpoint and starting point. Divide by the factorial, square the norm and include the factor $1/4$ from the two readings. Higher terms are of strictly higher order.

For $d=2,n=20$ at the perfect handoff we have $k=20$. The wrong-sign probability starts at **power 60 or power 62**. When the first look still has support at $k=\ell=4$, these become 28 or 30. Thus the design and the magnitude of the shift are identifiable with ideal data. These tiny high-order terms make a poor prescription for finite experimental data. The [interactive comparison](../index.html) instead uses finite delays. The integer checks test the path coefficients without subtracting nearly identical floating-point probabilities.

## 2. The sign remains hidden at every order

Take zero common diagonal after removing the scalar carrier phase. On every branch let $S$ multiply site $j$ by $(-1)^j$. In the real file basis the full split Hamiltonian on the reachable space satisfies

```math
H_{-\delta}=-S H_{\delta}S,\qquad
U_{-\delta}(u)=S\,\overline{U_\delta(u)}\,S .
```

Indeed the hopping changes sign under $S$ and the odd entrance projection does not. The initial even entrance is real and fixed by $S$. Every file outcome projector is real and commutes with $S$. For **any** sequence of file inspections the intermediate copies of $S$ cancel and the final unnormalized state changes by conjugation and $S$. Its squared norm is unchanged. Even if each next time and file is chosen from the previous outcomes, each branch of that decision tree has the same probability.

A calibrated additional interaction can break the ambiguity. Add a known local bias $+\lambda$ or $-\lambda$ to the odd entrance in separate runs. Strip the common coefficient from the split term. The difference is $(\delta+\lambda)^2-(\delta-\lambda)^2=4\delta\lambda$. Such a signed reference requires access beyond the two file readers.

This distinction depends on the specified real Hamiltonian, preparation and available observations. It says exactly what they leave unresolved. It does not assert that physical signs are unknowable, or that every possible machine fits one of the three designs.
