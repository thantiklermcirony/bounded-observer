"""Practice only: the spread beyond the room for recurrent networks of the passed second run, beside the transformers."""
import pickle
import numpy as np
from run2 import load, OUT2
from catcher import catch

for i in (14, 2, 17, 13):
    k = pickle.load(open(f"{OUT2}/net-{i:02d}.key", "rb"))
    o = catch(load(f"{OUT2}/net-{i:02d}.pkl"), np.random.default_rng(9), n=6000, room=4)
    print(i, k["make"], f"over best {k['short']:.1e}", "spread", np.round(o["spread"][:7], 4), "round", round(o["round"], 3),
          "kept", round(o["kept"], 3), flush=True)
