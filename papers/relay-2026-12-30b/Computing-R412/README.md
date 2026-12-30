# Seven answers, 27 memories, four coordinates

**Bounded Observer · Computing · 30 December 2026 · Local follow-up for review**

[Public computing examples](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/branches/computing) · [R412](../Draft-R412/Depth.md) · [Exact calculation](window.py) · [Output](window.txt)

A sensor reports the mean of its last three readings. Each reading is 0, 1 or 2. It can report only seven different means. How much of its past does it have to keep?

| Question | Answer | What is being counted |
|---|---:|---|
| What can it say right now? | 7 | Possible sums from 0 to 6, divided by 3. |
| Which pasts might it have to distinguish? | 27 | All ordered triples, because an old reading can be the next one to leave. |
| How many independent coordinates predict every future report linearly? | 4 | The three readings and a constant for new arrivals. |

For instance, (0, 1, 2) and (2, 1, 0) both average 1. Append 0. The first still averages 1, the second now averages one third. A single present answer failed as a record of the future.

## General result

Use a window of width $w\ge1$, initially padded with zeros. Inputs are the integers $0,\ldots,q-1$ with $q\ge2$. Append one value at a time. The permitted queries ask for the current exact mean or the mean after any finite continuation. A fixed scale of $w$ converts the question to a sum. Write $H(h,u)$ for the sum after a history $h$ followed by a continuation $u$.

1. There are $w(q-1)+1$ immediate answers. All intermediate sums occur by filling positions greedily.
2. There are $q^w$ distinguishable histories. Successive answers under zero appends recover every departing entry by subtraction. The ordered window also suffices. This is the exact minimum number of states for a deterministic reader under this contract.
3. The linear rank of $H$ is exactly $w+1$. Let $x_1,\ldots,x_w$ be the retained window from oldest to newest. For a continuation of length $k$, the answer is the sum of its last at most $w$ values plus the sum of the $x_i$ with $i>k$. Each column is a linear combination of $1,x_1,\ldots,x_w$. Conversely the differences between columns for $k$ and $k+1$ appended zeros give $x_{k+1}$ for $`0\le k<w`$. A continuation of $w-1$ zeros followed by 1 gives the constant. These $w+1$ functions are independent on the empty window and the $w$ unit windows. The update $(1,x_1,\ldots,x_w)\mapsto(1,x_2,\ldots,x_w,a)$ is linear for each fixed input letter $a$, since $a$ multiplies the constant coordinate.

**What changes if the question changes?** Keep the same histories and let the reader ask whether the current window equals a named pattern. The same $q^w$ discrete states suffice, but the table includes the $q^w$ by $q^w$ identity, one column per pattern. Its rank is now $q^w$. Changing the allowed questions changes the linear resource even when the state count stays fixed.

The bit cost of an exact fixed-width state is the ceiling of $w\log_2 q$. Four real coordinates do not mean four bits, four states or four physical dimensions. The rank in R412 counts independent response functions. Here it is supplied by a specified update rule. Inferring that rule, or a global rank bound, from finitely many readings alone remains a different problem. The mean example is classical and does not assume the quantum exchange law.

**Test.** Run `python -B window.py`. The program constructs an actual finite return table using list updates, checks distinguishability under successive zero appends, and computes ranks by rational elimination. A different number of current sums, identical future records for two different windows, or any extra independent column would defeat the respective claim under this contract.
