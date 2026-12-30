# R448 · How much of the past can an observer make matter?

Suppose a qubit changes phase at rare, random times. Its examiner can intervene, keep the result and ask another question. A second device must imitate the entire experiment. How much private memory will it need?

The earlier examples gave two extremes. With a fixed amount of control a fixed private size can suffice. With enough control to change the test on every visit, the required size can grow as a power of the visit count. **The new argument determines the leading power between those extremes**, for this particular noise law and for error tolerances away from discrete thresholds.

There are two ingredients. How many rare events must be accounted for to reach the chosen accuracy? How finely could the examiner distinguish their times? The construction gives each relevant event its own finite clock. The more finely the examiner can act, the more distinct times the device needs to represent.

Take a mean of one underlying event and a tolerance of one percentage point. Four events matter at that precision. Let the amount of control grow as the eighth root of the number of visits. The earlier bounds ranged from a square root to a square in private dimension. The new argument gives a leading power of **one half**. Smaller corrections to that power remain possible.

1. [Try the idea first on two indistinguishable decay curves](Draft-R446/Echo.md).
2. [See the proposed experiment using a gentle repeated rotation](Draft-R447/Echo.md).
3. [Read the result](Draft-R448/Main.md) and [inspect the finite circuit](Draft-R448/Circuit.md).
4. [All sources](Draft-R448/README.md) · [Replay](R448-replay.txt) · [Earlier bounds](Where-we-stand-R447.md).

Seven Lean statements check the scalar estimates and budget arithmetic. The full proof is written for review. No physical measurement was made. This explains a constraint on what an observer can force a model to remember under specified dynamics. How the universe supplies the dynamics, clock and observer remains a further question.
