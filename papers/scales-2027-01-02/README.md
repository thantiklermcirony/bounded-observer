# One scale per vertex

**R572 · 2 January 2027 · Daniel John Murray · Research draft for independent review**

[Paper](Draft-R572/paper/One-Scale-Per-Vertex.pdf) · [In plain language](Where-we-stand-R572.md) · [Technical guide](Draft-R572/README.md) · [Lean coverage](../../proofs/relay572.md) · [Review package](../Bounded-Observer-R572-review.zip) · [SHA-256](../Bounded-Observer-R572-review.zip.sha256)

Imagine changing the edge lengths of a mesh that repeats in space. Some changes raise the Regge action to second order. Others lower it or leave it flat. How many independent changes raise it?

The [proposed index theorem](Draft-R572/Global.md) gives **one positive direction per vertex of a period, minus one**. The subtraction has a geometric explanation. If every vertex changes scale together, the mesh dilates and every angle stays the same.

## What the count means

The argument starts with a flat Euclidean mesh and the action given by hinge measure times angular deficit, summed over hinges. The sign convention matters. The variables are independent squared edge lengths. In three dimensions the proof covers periodic tetrahedral tilings. In four it requires a strict unweighted Delaunay triangulation, where each simplex has an empty circumsphere and no extra sites on its surface.

| Part of the argument | Where to check it |
| --- | --- |
| Which changes leave every angle deficit stationary? | [Vertex motions and period strains](Draft-R572/Three.md) |
| Can different triangle responses cancel in all the edge equations? | [Four-dimensional kernel and changes of neighbours](Draft-R572/Four.md) |
| How does a count on a regular grid extend to irregular meshes? | [Reference calculation](Draft-R572/Grid.md) and [global argument](Draft-R572/Global.md) |
| Which positive changes can an observer compare? | [Vertex scales and weighted differences](Draft-R572/Conformal.md) |

On strict Delaunay meshes in either dimension, assigning a scale to each vertex and removing the common scale gives a maximal positive subspace. Each edge contributes a positive weight times the square of the scale difference. For example, a period with 13 vertices has 12 independent positive directions. The [numerical checks](Draft-R572/conformal.txt) include such a three-dimensional case with 103 edges.

## A consequence that can be tested in the model

The [response calculation](Draft-R572/Contour.md) adds an integration rule. With that choice, the variance of a difference between two scale readings is proportional to the effective resistance between the two sites. One can remove hidden vertices while preserving the variance by computing the equivalent network. The same note gives a negative fourth-order correction to the lowest stiffness at long wavelengths, tested in [four synthetic meshes](Draft-R572/response.txt) and by [exact arithmetic on 42 balanced graphs](Draft-R572/quartic.txt).

The geometric argument assumes a flat Euclidean background. The integration rule, the identification of a physical scale reading and comparison with nature remain open. The sign count alone does not choose a physical measure.

## What was checked

* [Seventeen Lean declarations](Draft-R572/Index.lean) cover supporting algebraic steps. The [saved axiom reports](Draft-R572/Index-log.txt) list them individually. The full index theorem is a written argument.
* [Six calculation scripts](Draft-R572/README.md) include two exact checks and four floating-point checks. The [study registry](../../registry/studies-R572.json) pairs each source with its output. The [replay receipt](R572-replay.txt) records the run.
* The [edition verifier](verify.py) checks the [edition manifest](EDITION-SHA256SUMS.txt), [study manifest](Draft-R572/SHA256SUMS.txt), registry and archive. The archive contains the complete study, overview and replay receipt. Reproduction needs no earlier study files.

Run these commands from the repository root with Python assertions enabled. The first checks integrity. The second reruns the calculations with NumPy and SciPy.

~~~text
python -B papers/scales-2027-01-02/verify.py
python -B papers/scales-2027-01-02/Draft-R572/verify.py
~~~

For a fresh Lean check and exact comparison of the floating-point transcripts, run from the matching Mathlib project in the [setup notes](Draft-R572/README.md). Supply the absolute path to the study verifier in the checkout or extracted review package.

~~~text
lake env python -B /path/to/Draft-R572/verify.py --lean --strict
~~~
