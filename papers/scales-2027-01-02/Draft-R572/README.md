# One scale per vertex

**R572 · Daniel John Murray · Ongoing research · 2 January 2027**

[Read the five-page paper](paper/One-Scale-Per-Vertex.pdf) · [Start with the theorem](Global.md) · [Check the prediction](Contour.md) · [Replay](verify.py)

On a periodically repeating web, how many independent changes raise the gravitational action to second order? The proposed answer in this model is **one fewer than the number of vertices in a period**. The edge count can change without changing that answer. On a strict Delaunay web the rising directions can be represented by giving each vertex its own scale. Uniform rescaling has no effect on the angles.

The assumptions matter. This is the Euclidean Regge action with a plus sign in front of hinge measure times deficit angle, linearized around an embedded flat triangulation without a boundary. Four dimensions require a strict Delaunay triangulation for the global proof. Three dimensions allow more. The comparison is local in the space of length variations. No dynamical selection of the sign, action, metric, dimension or measurement rule is claimed.

## Read in order

| Step | Argument | What could go wrong |
|---|---|---|
| 1 | [Global](Global.md) gives the theorem, two reference matrices, changes of neighbours and the period argument. | An extra null on the smaller side of a change could let a sign cross. |
| 2 | [Conformal](Conformal.md) proves the positive scale identity including signed heights and all phases. | Treating an obtuse simplex as having only positive heights gives the wrong weights. |
| 3 | [Three](Three.md) develops zero-deficit variations in both dimensions and proves the 3D count separately. | Identifying periodic images too early loses strains and loops. |
| 4 | [Four](Four.md) uses the volume polynomial of each Voronoi cell to rule out hidden curvature in a stationary variation. | A disappearing facet can invalidate a rank argument. The proof treats that edge separately. |
| 5 | [Grid](Grid.md) computes the entire reference determinant in Fourier variables. | A zero of a particular minor can be a poor coordinate choice. |
| 6 | [Contour](Contour.md) selects a convergent integral and predicts the first downward correction to scale stiffness. | An absolute determinant alone leaves the contour unspecified. A different observed coordinate need not give the same variance. |

The full index theorem is a **written proof for external checking**. The external mathematical results it relies on are linked within the arguments. The result has no claim of priority. The numerical checks below are synthetic. The programme asks what information is preserved under limited observation. Here the effective network preserves retained differences exactly under the stated Gaussian rule. The construction begins with geometric information an observer would still have to obtain.

## Reproduce

Use Python 3.11 with NumPy and SciPy. The recorded environment was Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Leave assertions enabled. From the study folder run

```sh
python -B verify.py
```

The verifier checks [file digests](SHA256SUMS.txt) and exact transcripts for the [integer and rational grid calculation](grid.py) and [independent quartic determinant check](quartic.py). It runs the numerical tests and reports textual differences between floating-point outputs. Add `--strict` to require byte-equivalent text after newline normalization. Floating-point output can depend on the numerical libraries. The code uses no network data.

| Check | Output |
|---|---|
| [Exact reference blocks and Laurent identity](grid.py) | [3,237 nonzero terms in the four-dimensional determinant minor](grid.txt) |
| [Independent transverse angle derivatives](three.py) | [Three meshes including a shear that fails Delaunay](three.txt) |
| [Volume-tensor identities and flips](four.py) | [240-edge calculation and four local comparisons](four.txt) |
| [Independent facet volumes and angle Hessians](conformal.py) | [Four irregular meshes at three phases each](conformal.txt) |
| [Retained variance and dispersion](response.py) | [Four more meshes, five directions each](response.txt) |
| [Rational small-wave expansion](quartic.py) | [42 graph examples](quartic.txt) |

The numerical four-dimensional, scale and response checks share [the squared-distance assembler](tables572.py). The grid and three-dimensional checks implement their own geometry. The small graph check uses only rational spectral algebra.

### Formal scope

[The Lean source](Index.lean) and [axiom report](Index-log.txt) cover 17 supporting statements. These include the local zero-sum and positive-semidefinite implications, cofactor and sign algebra, period comparison, the polynomial lower bound and two network energy identities. The geometric equalities, cited theorems, transversality, reference determinant computation and physical interpretation are outside that formalization.

With Lean 4.37.0-rc2 and built Mathlib at commit `6ab08a033f29692d52a38863426c26b85ddbd89e`, run from that Mathlib environment, replacing the path with the study location.

```sh
lake env python -B /path/to/Draft-R572/verify.py --strict --lean
```

[Paper source](paper/paper.py) uses ReportLab 4.4.9 with Cambria and Calibri installed. Rebuild in an empty directory. The PDF is a reading guide to the six arguments. The manuscript and computations were prepared with AI assistance and await independent assessment.
