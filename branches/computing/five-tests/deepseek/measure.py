"""Independent CPU measurement. Supply a checkout path with PYTHONPATH."""
from types import SimpleNamespace
from unittest.mock import patch
import torch
from deepspec.eval.base_evaluator import DraftProposal, verify_draft_tokens
from deepspec.utils.sampling import logits_to_probs, sample_tokens

torch.set_num_threads(1)
torch.manual_seed(20270101)
print("Torch", torch.__version__)

# Issue 31. Record the weights passed to multinomial, rather than estimating
# their normalized probabilities from a finite sample.
bf16 = torch.tensor([[[31.875, 32.0]]], dtype=torch.bfloat16)
with patch.object(torch, "multinomial", wraps=torch.multinomial) as pick:
    sample_tokens(bf16, temperature=0.7)
    supplied = pick.call_args.args[0].flatten().double()
declared = logits_to_probs(bf16, 0.7).flatten().double()
supplied /= supplied.sum()
declared /= declared.sum()
print("issue 31: sampling", supplied.tolist(), "declared", declared.tolist())
print("proposal total variation", float((supplied-declared).abs().sum()/2))

# Independent verifier defect. Feed identical draft and target probabilities.
# Condition on a possible proposal rather than sampling billions of tokens.
for size in (2, 131072):
    logits = torch.full((1, 2, size), 5e-9, dtype=torch.float32)
    logits[0, :, -1] = 1.0
    logits = logits.log()
    probs = logits_to_probs(logits, 1.0)
    draft = DraftProposal(1, torch.tensor([[size-1, 0]]), probs[:, :1, :].clone())
    with patch.object(torch, "rand_like", side_effect=lambda t: torch.full_like(t, 0.75)) as uniform:
        result = verify_draft_tokens(
            target_model=lambda **kwargs: SimpleNamespace(logits=logits),
            proposal=draft,
            position_ids=torch.arange(2).unsqueeze(0),
            start=0,
            past_key_values_target=None,
            temperature=1.0,
            max_proposal_tokens=1,
        )
        alpha = uniform.call_args.args[0].item()
    assert torch.equal(result.target_probs[:, :1, :], draft.draft_probs)
    weights = probs[0, 0, :].double()
    tail = float(weights[:-1].sum()/weights.sum())
    # The head accepts with probability one. On rejection, the residual
    # vanishes, so the implemented correction is a fresh target draw.
    deficit = tail*(1-tail)*(1-alpha)
    print("vocab", size, "single tail weight", weights[0].item(), "accept", alpha,
          "accepted at 0.75", result.accepted_draft_tokens)
    print("predicted ideal-draw tail", tail-deficit, "desired", tail, "deficit", deficit)
