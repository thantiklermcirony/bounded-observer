# The catcher results

18 December 2026 · Public edition of the local run record

## What was tested

A 48-unit recurrent network (GRU) was trained to predict the next of three symbols. The data came from either a simulated qubit or a four-state classical process. Each family included a structured example and randomly generated examples. A preliminary screen rejected worlds whose third singular value fell below 0.05 for a perfect predictor. Performance therefore applies to this selected sample.

The classifier used the networks’ predictions to fit coordinates in three, four or five dimensions. “Round” was the intended label for qubit-generated data. Classical and untrained networks were expected to receive “not round”. Source code fixes how the network names were shuffled. The classifier receives no target label, though the shuffle is recoverable from the published seed.

## First run failed [F]

The [first rule](RULES.md) required at least 16 correct out of 18 **and no untrained network called round**. The [saved verdicts](verdicts.json) meet the first condition only. Of seven qubit-trained networks, six were called round and one was undecided (ID 15). All seven classical cases were correct. Three of the four controls were correct. Control 9 was labelled round with a residual of 0.1433, below the 0.15 cutoff.

The original account adds a practice step omitted from the first rules. Perfect predictors for both random families were tried with seeds 900–903 before the first lock. A possible cause of the false positive is that a nearly constant predictor provides too little variation to constrain a cone.

## Revised rule passed on new networks

The [second rule](RULES-2.md) added minimum spread, cone fit and signature requirements, relaxed the distortion cutoff and used twice as many histories. The thresholds were chosen using first-run networks and 210 additional untrained examples. The [new verdicts](verdicts-2.json) met both criteria, at least 18 correct out of 20 trained networks and at most three positives among 300 untrained controls.

| Training data | Round | Not round | Too little kept | Undecided |
|---|---:|---:|---:|---:|
| Simulated qubit | 9 | 0 | 0 | 1 |
| Four classical states | 0 | 10 | 0 | 0 |
| No training | 0 | 244 | 54 | 2 |

The score was **19/20**. The one undecided case (ID 13) came from a random qubit world. The account reports that this world offered just 0.023 nats per symbol of improvement over fixed probabilities. The 300 controls include 56 abstentions, which the control criterion allows. Their individual scores were not archived.

## Further observations from the run notes

These observations were outside the two locked tests. The accompanying records lack the weights and detailed logs needed to recheck the following numbers. The public record check covers the counts above.

### Recurrent networks

For 14 trained networks in the first run, linear fits from the reconstructed coordinates reportedly explained 99.5–100% of the variance in the generator states. Fits from network activations to the coordinates explained 96–99.9%. The four inferred and true rotation angles in degrees were 115.1 vs 115.2, 106.3 vs 106.4, 83.8 vs 83.5 and 101.6 vs 101.6.

Two separately trained networks saw the same 4,000 histories. The correlation between their pairwise Euclidean distances was 0.967, and correlations with the generator comparison were 0.78–0.80. The corresponding correlations using fitted cone scores were reported as 0.998. These comparisons used additional information after scoring. See [inside.py](inside.py).

### Language model gate failed [F]

For Qwen 2.5 Instruct, a preliminary requirement was to predict better from context than counting what followed the previous one or two symbols. No reported configuration beat the listed baseline. No locked language model test followed. The entries are mean negative log probabilities in nats per symbol. Lower is better. Parentheses give the 1.5B model with a short preface. Dashes indicate missing comparisons.

| World and seed | Symbols | Known generator | Counting | 1.5B | 7B |
|---|---:|---:|---:|---:|---:|
| Qubit 101 | 2,000 | 0.922 | 0.963 | 1.013 (0.984) | 0.985 |
| Qubit 102 | 2,000 | 0.916 | 0.957 | 0.999 (0.974) | — |
| Classical 101 | 2,000 | 0.918 | 1.043 | 1.094 (1.053) | 1.057 |
| Qubit 101 | 6,000 | 0.929 | 0.955 | — | 0.976 |
| Qubit 102 | 6,000 | 0.919 | 0.948 | — | 0.973 |

In the last quarter of the two longer runs the reported gaps from the generator were 0.038 and 0.055 for the 7B model versus 0.022 and 0.028 for two-symbol counting. A 700-symbol practice check called both worlds “not round” on the smaller model, with residuals of 0.71 and 0.60. These scores do not identify what the model stores. See [llm_gate.py](llm_gate.py) and [llm.py](llm.py).

### Small transformer practice

A three-layer transformer of width 64 was trained from scratch. Four trained examples and 21 untrained examples were tried in practice. No blind test followed. The [practice runner](run3.py) contains unused test code.

| Training world | Excess loss in nats per symbol | Result |
|---|---:|---|
| Random classical | 0.0001 | Not round |
| Structured classical | 0.0075 | Not round |
| Random qubit | 0.0003 | Not round |
| Structured qubit | 0.0024 | Undecided |

All 21 untrained examples were classified as not round. The random qubit case had reported spread 0.058 in the weakest relevant direction against a background near 0.01, with distortion 0.53. The structured qubit case gave distortion 0.075 and cone fit residual 0.197, exceeding the 0.12 fit limit. Low prediction loss alone did not ensure a correct classification. The proposed explanation involving weak variation remains exploratory.

## Limits

The test concerns selected synthetic processes and small networks. Distinct processes may share similar observable predictions. Detecting a fitted cone does not uniquely determine the internal representation, the physical substrate or a law of nature. Lossy qubit processes may also fall outside the selected family. The public records provide no independent timestamp for the rules and no claim of priority.
