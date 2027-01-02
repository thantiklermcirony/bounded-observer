# Saved link configurations

Each filename records the ring penalty and the initial condition. Four paths, each with 4,000 proposals, were saved. Each NPY file is the last array of five complex three-by-three unitaries. In each NPZ file, links contains 40 snapshots spaced 100 proposals apart. The seven columns of measurements are the scaled ring cost, single deficit, doubled-to-single deficit ratio, reflection mean, control mean, capped window bound and maximum traceless width. The means use a window of round(100 times the fourth root of the penalty). One early spread snapshot has two extra invariant traceless modes. See the [sampling details](../Slow.md).

To regenerate independently, run these commands in Draft-R561 with a new directory name.

~~~text
python -B experiment.py --save replication
python -B window.py --links replication/beta100000000-spread.npy --N 100000
~~~

The replay runs the experiment without overwriting these inputs. The [width estimator](../slow.py) checks late samples against stored ring costs. The [lifetime program](../lifetime.py) uses the four endpoints. These are correlated simulations.
