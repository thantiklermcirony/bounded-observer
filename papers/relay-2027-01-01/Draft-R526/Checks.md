# Replaying the coherent menu

Run **python menu.py** with Python 3 and NumPy. Compare the output with [menu.txt](menu.txt). The [script](menu.py) uses no external data or random draws.

## Counting the labels

| Family | Copies in menu order | Rows | Positive | Negative | Fixed |
|---|---|---:|---:|---:|---:|
| Games including no start | 5 each | 20 | 40 | 0 | 60 |
| Loss binaries | 5 each | 40 | 0 | 80 | 0 |
| Reference pairs for 1, 2, 4, 8, 16, 20 | 20, 30, 15, 6, 3, 3 | 77 | 151 | 0 | 3 |
| Triples for 2, 4, 8, 16, 20 | 10, 15, 6, 3, 3 | 37 | 0 | 111 | 0 |
| Total | 23 distinct menus | 174 | 191 | 191 | 63 |

The eight game losses each occur five times per sign. The five scored reference maps occur 20, 30, 15, 6 and 3 times per sign. The six complements have those counts and three further occurrences per sign of $C_{20}$. The code pairs by branch name, verifies the full four-by-four matrices agree in the ideal menu and checks the resulting permutation is an involution fixing exactly the 63 unscored labels. All 445 output labels include their row and slot. Repeated slots stay distinct.

## Matrix checks

Every menu satisfies $\sum K_i^\dagger K_i=I$. The full list sums to $174I$. The script stores the diagonal label blocks of $\sum_i |ii\rangle K_i\psi/\sqrt{174}$ with $`\psi=\sqrt q\,|\Phi^+\rangle+i\sqrt{1-q}\,|01\rangle`$ for $q=1/4,1$. All three controls give game success $17/20$, zero signed mean and total paired mass $154/174$.

* **Ideal** has identical conditional vectors on every paired label.
* **Swapped** changes Bob from $(3Z\pm4X)/5$ to $(4Z\pm3X)/5$ only in the games. The calibration matrices are checked unchanged. Each of the 40 affected pairs has mass $15q/(100\cdot174)$ and absolute overlap $7q/(100\cdot174)$. Endpoint total variation is $2q/174$ and the chain infimum is $`2\sqrt{29}\,q/(5\cdot174)`$. The unchanged signed mean hides this discrepancy.
* **Tagged** retains an orthogonal environment record of each ideal label. Endpoint total variation vanishes. The chain infimum equals the entire paired mass.

In this paragraph $D$ denotes the unnormalized contribution $s D_{\rm Tag}$ and the rotation angle is half the Bloch polar angle in the other notes. For each pair the script independently diagonalizes the difference of the two subnormalized environment states and compares its trace norm to $D=\sqrt{s^2-4c^2}$ for mass $s$ and absolute overlap $c$. It evaluates adjacent mismatch from rotated amplitudes for 8, 128 and 1024 edges, checking the edge bound and interior saturation for $`0<2c<s`$. Interior angles use $\tan\theta_j=\exp[(j-L/2)\mathrm{arcosh}(s/(2c))]$. Equal vectors use uniform angles and orthogonal tags use one jump. Each finite sum is the cost of that chosen path. The infimum column uses the analytic limit. These synthetic quantum calculations do not establish that separated devices implement the coherent menu or that separate game runs reuse its probabilities.
