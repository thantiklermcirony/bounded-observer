# When a small background error hides the answer

**R351 · Static two-bond loading**  
[Study guide](README.md) · [Main paper](Weak.md) · [Replay](physical.py) · [Results](physical.txt)

**One unmarked bond can make a star and triangle indistinguishable at every waiting time.** For one specified family of such errors, three static load settings recover the distinction. Each setting requires fresh launches to estimate one probability. No switch during flight is used.

## Independent replay and timing sensitivity

For the unit complete graph on four sites, change each conductance on $f,g$ by $+\delta$, multiplying each corresponding incidence row by $\sqrt{1+\delta}$. Launch and test the distinct bond $e$. The script diagonalizes the full ten-coordinate Hamiltonian and compares the complex return with the four scalar formulas. All 120 ordered triples agree to within $10^{-10}$ at each of six settings. These are $\delta=1,t=9.57$ and $\delta=8/(3n),t=n\pi$ for $n=1,10,100,256,1000$. This is a simulation.

Take $n=256$, hence $\delta=1/96$. Initially uniform conductance $b=1-0.06\delta$ differs from unity by only 0.0625%. Keep the load addition fixed in absolute units. The triangle probability moves from 0.06377 to 0.24132, across the nominal triangle-to-path midpoint 0.22768. Such a common shift changes the bare oscillation phase by $2t(\sqrt b-1)$.

If the background is known to be uniform, the first positive bare recurrence is $\pi/\sqrt b$. Waiting 256 measured periods instead brings every probability within 0.00071 of nominal in this example. This assumes accurate period estimation. The corresponding bound in the simulation with $b=1-\delta/8$ is 0.0015.

## An exact failure of any choice of wait

Set $e=01,f=02$. The third mark is $03$ for a star and $12$ for a triangle. In both cases let the unmarked bond $13$ already have excess conductance $\delta$, fixed across launches. The unloaded network is identical in both cases. Its bare return probability at $\pi$ is 0.99996679.

After loading $f,g$, the three enhanced bonds are $02,03,13$ or $02,12,13$. The vertex permutation $(01)(23)$ takes one loaded network to the other and preserves the launch bond up to orientation. Thus **the entire return amplitudes coincide**. At $256\pi$ both return probabilities are 0.22303010. Repeating at other times cannot help at that same load.

## A repair with a checked error budget

Assume at most **one unmarked** bond carries an unknown fixed surplus $\beta\in[0,\delta]$. All other baseline conductances equal one. At $t=256\pi$ estimate the return at three additions $\delta/2,\delta,2\delta$ on both marked loads. The question is the marking shape of the nominal unit graph. The weighted tree sum of the imperfect apparatus is a different quantity.

Use the closest tabulated row in maximum-coordinate distance. The rows cover all nine patterns up to vertex permutation and interchange of $f,g$, each with $\beta=j\delta/256$ for $j=0,\ldots,256$. Both path positions share one answer. The smallest distance between rows of different answers is **0.048379** in the integer table.

Moving from the true surplus to its nearest grid value changes the Hamiltonian by at most $\delta/(512\sqrt2)$ in operator norm. Only one row changes, its unweighted norm is $\sqrt2$ and the square root derivative above one is at most $1/2$. Integrating the difference of the unitary evolutions bounds the state error by $t$ times this quantity. Probability error is at most state error, by applying Cauchy–Schwarz to $`\mathrm{Re}\,\langle u-v,(2P-I)(u+v)\rangle/2`$ for the return projector $P$. Thus the total deviation, allowing table error and **0.012 absolute estimation error per probability**, is below

```math
256\pi\,\delta/(512\sqrt2)+0.000002+0.012 < 0.024 .
```

This gives the correct shape for the entire stated surplus interval. It assumes exact loads and time. It gives no guarantee for multiple defects or a changing background.

## How to check the table

Run `python physical.py` with NumPy. The table uses integer arithmetic independently of the floating-point propagation. With unweighted incidence $B$, conductance diagonal $W$ and $G=BB^\top$, the bond cosine has argument matrix $W^{1/2}GW^{1/2}$ under its square root. The similar matrix $L=GW$ gives the same diagonal and avoids radicals.

Set $s=\pi/4096$. Start with $I-s^2L/2+s^4L^2/24$ and double twenty times by $C\mapsto2C^2-I$, flooring entries to multiples of $1/Q$ at each stage, $Q=10^{27}$. The script brackets $\pi$ to $10^{-18}$ using Machin's formula. In the symmetric coordinates the matrix norm under the square root is below five. Each rounding costs at most $6\sqrt{1+2\delta}/Q<7/Q$. The cosine remainder gives initial error at most $125\cdot10^{-18}/720+7/Q$ since $s<10^{-3}$. At each doubling an error $a$ grows to at most $2(2+a)a+7/Q$. Including the time error, the resulting amplitude error is below $2\cdot10^{-7}$. Squaring and flooring to millionths costs less than $2\cdot10^{-6}$ total probability error. The independent ten-coordinate replay agrees for all 6,939 grid values.
