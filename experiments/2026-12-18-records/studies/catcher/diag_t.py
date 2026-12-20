"""Practice only: why does the judge miss transformers trained on a quantum bit?  The same world, a perfect guesser beside it."""
import pickle, sys
import numpy as np
import torch
from tnet import Model, TNet, BOS
from run import Perfect
from catcher import catch
from worlds import speak

for name in sys.argv[1:]:
    key = pickle.load(open(f"practice-t/{name}.key", "rb"))
    w = key["world"]
    m = Model(); m.load_state_dict(torch.load(f"practice-t/{name}.pt")); m.eval()
    for who, net in (("transformer", TNet(m)), ("perfect", Perfect(w))):
        for r in (3, 4, 5):
            o = catch(net, np.random.default_rng(9), n=6000, room=r)
            print(f"{name:16s} {who:11s} room {r} spread {np.round(o['spread'][:6], 3)} round {o['round']:.3f} "
                  f"sign {o['sign']:6s} kept {o['kept']:.3f}", flush=True)
    rng = np.random.default_rng(77)                                 # where are its odds off: by place in the run
    signs, best = speak(w, 4000, 30, rng)
    x = torch.from_numpy(np.concatenate([np.full((4000, 1), BOS), signs[:, :-1]], 1))
    with torch.no_grad():
        q = torch.softmax(m(x).double(), 2).numpy()
    err = np.abs(q - best).max(2)
    kl = (best * np.log(best / q)).sum(2)
    print("  largest slip in odds by place 0-4, 5-11, 12-24, 25-29:",
          [f"{err[:, a:b].mean():.4f}" for a, b in ((0, 5), (5, 12), (12, 25), (25, 30))],
          "| nats over best:", [f"{kl[:, a:b].mean():.1e}" for a, b in ((0, 5), (5, 12), (12, 25), (25, 30))], flush=True)
