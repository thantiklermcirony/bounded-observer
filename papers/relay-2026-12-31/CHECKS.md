# Reproducing the research

[Guide](README.md) · [Table of papers and logs](R452-R500.md)

Keep the full directory together. Use a trusted disposable copy. Open a study's README first. Run the checks inside that study directory, for example Draft-R500. Python assertions must be enabled. The archived replay headers specify the environment.

```sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
```

The first command checks files and saved reports. The second also runs the listed calculations. The third requires the prepared formal project, pinned compiler and matching Mathlib. Follow the study-specific guide for dependencies, resource limits and optional comparison tools. R472 has a separate optional fixture. R483 onward includes extra comparisons.

Earlier manifests cover their original subsets. The current [manifest](R452-R500-SHA256SUMS.txt) covers this release except itself.
