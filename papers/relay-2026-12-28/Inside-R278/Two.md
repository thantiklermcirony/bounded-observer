# Two possible readings, one fixed decoder

[Guide](README.md) · [Experiment](Reader.md) · [All Bell bases](Every.md) · [Implementation](two.py) · [Checks](two.txt)

Assume an untouched pass probability of one. The first possible test is in the standard Bell basis. The second rotates $D$ by a Clifford cycling the three Pauli axes, so the two bases are mutually unbiased. The choice and outcome remain inaccessible. We solve the range $1/4\le p\le1$, where the specified outside pair is at least as likely as under independent uniform bits. This is the best worst-case guarantee over all allowed preparations and decoders with this value of $p$.

## Result

Put $`x_*=4\sqrt{p(1-p)}/3`$ and $`y_*=2\sqrt{1-p}/3`$. Choose coordinates as follows.

* For $p\le5/8$ take $x=y=1/\sqrt6$.
* For larger $p$ take $`y=y_*`$ and $`x=\min(x_*,(\sqrt{3-9y^2}-y)/2)`$.

The answer is the smaller of

$$
 F_1=1-\frac{3x^2+6y^2}{4},\qquad
 F_2=\frac{1+(x+2y)^2}{4}.
$$

At $p=0.95$ it is 0.33665242. The upper cap on $x$ takes over at about 0.76992659, the root in $[5/8,1]$ of $(1-p)(64p+32\sqrt p+40)=27$. Above that point the answer is $1/4+4(1-p)(1+\sqrt p)^2/9$.

**A failed shortcut.** At $p=0.75$ the last expression gives 0.6368945 for the second score, but that decoder gives only 0.5833333 for the first. The best common guarantee is 0.6142767. Optimizing just the most surprising question can overstate what one apparatus can guarantee.

## Proof

Use the [symmetry reduction](Reader.md). Write $t=(1-p)/3$, $s=(\sqrt p,\sqrt t,\sqrt t,\sqrt t)$ and prepare $\sum_i s_i|\Phi_i\rangle|i\rangle_R$. The decoder first undoes the Pauli on $D$ controlled by $i$. Omission gives $\Phi\otimes s$. An intervention $\bar\sigma_a\otimes\sigma_b$ instead gives up to global phase

```math
 \Phi_{a\oplus b}\otimes s_b,\qquad (s_b)_i=\chi_b(i)s_i ,
```

where $\chi_b(i)$ is the sign of commuting the two Paulis. Indeed the controlled undo conjugates $\sigma_b$ by the preparation Pauli. The four labels have the Pauli product law modulo phase. Each dephasing is a mixture of four such interventions. Consequently the decoder reduces exactly to a four-outcome guessing measurement on $R$ by the compression argument of [Reader](Reader.md). Its effects are $M_c$ for guessing $c=a\oplus b$. Omission requires $M_0s=s$.

For nonzero $b$ decompose

```math
 s_b=h s+x_* v+\sqrt2 y_* u_b,\qquad
 h=(4p-1)/3,\quad v=(\sqrt{1-p},-\sqrt{p/3},-\sqrt{p/3},-\sqrt{p/3}).
```

The $u_b$ are unit vectors in the transverse plane $L$ orthogonal to $s,v$, summing to zero with mutual inner product $-1/2$. This follows by expanding the signs. Hence $\sum_b u_bu_b^\dagger=3P_L/2$. Use a limit at $p=1$.

Set $R_+=I-M_0$, so $R_+s=0$. Define $`x^2=x_*^2\langle v,R_+v\rangle`$ and $`y^2=y_*^2\mathrm{tr}(P_LR_+)/2`$. These lie in the stated box. In the first basis every target is zero. Summing the three nontrivial errors gives exactly $3x^2+6y^2$ before dividing by four. In the second basis each nonzero $b$ requires a different nonzero guess $c(b)$. The square root of the sum of correct probabilities on those three terms is bounded by

```math
 x+\left(2y_*^2\sum_b\langle u_b,M_{c(b)}u_b\rangle\right)^{1/2}
 \le x+2y.
```

The first inequality is the triangle inequality on the direct sum of the three output vectors. The second uses $u_bu_b^\dagger\le P_L$. Both are attained by taking $M_{c(b)}=m_bm_b^\dagger$ with

```math
 m_b=\frac{x}{\sqrt3 x_*}v+\sqrt{\frac23}\frac{y}{y_*}u_b.
```

Their sum is $`(x/x_*)^2 vv^\dagger+(y/y_*)^2P_L\le I`$. Use its complement for the zero guess. At $p=1$ always guess zero.

Finally $F_1+F_2=5/4-(x-y)^2/2$. At fixed cost $x^2+2y^2$, equality of coordinates is best until the smaller cap $`y_*`$ binds. For $p\ge1/4$ one has $`x_*\ge y_*`$. Beyond the cap the best choice is $`y=y_*`$, since increasing $y$ towards equality decreases the gap while holding cost fixed. The first score then decreases with $x$ and the second increases. Their intersection or the right endpoint gives the formula. For $p\le5/8$ the equal-coordinate optimum already attains 5/8. This is a minimax statement for the two unread measurements, with no assumption that the device knows which was made.
