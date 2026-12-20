# Offline check for the reset study

**Synthetic mathematical examples only.** Nothing here connects to a processor. This exploratory comparison leaves the existing primary forecast and decision rule unchanged. The existing lab kit's joint.csv is already sufficient for the new scorer. Use an independently audited file and keep the original trial log for timing and order.

## What to preserve

For each trial let H be the existing high-versus-low assigned-setting label, M the initial readout and Y the later readout after reset. The candidate forecast uses H and M only if both are available before predicting Y. If claiming an actual memory constraint, specify where compression occurs, prohibit uncounted copies and separately account for preprocessing and storage of calibration parameters. The proposal compares available information offline. It adds no physical control and estimates no feedback benefit.

For each block and panel, the pairwise H–M, H–Y and M–Y tables alone still leave the count of H=M=Y=1 undetermined. If the full pairwise tables are known, this one number suffices. Write n111 = z. Then n110 = n11+ − z, n101 = n1+1 − z and n011 = n+11 − z, where + sums over that coordinate. Subtract again from the marginal totals to obtain n100, n010 and n001, and subtract the seven known counts from the total to obtain n000. Nonnegative counts bound z.

When starting with the existing setting-specific primary table alone, keep m_ones and both_ones on each row. The full compact header is

    block,panel,setting,shots,ones,m_ones,both_ones

Here ones counts Y=1 and both_ones counts M=Y=1. Use the same eligible trials, settings and denominators in each column. The converter requires 30 blocks numbered 0–29, two panels 0 and 1, 20 settings 0–19 and 5,000 trials per cell. It rejects missing, duplicate, impossible and unbalanced inputs. This format cannot verify that the original pairing, timing, schedule or reset was correct.

## Run the comparison

Run from this folder with Python 3.10 or later. The first and third commands illustrate the optional conversion. The second is sufficient if the existing trial audit already produced joint.csv. Use a new directory and a new output filename.

    python paired.py convert synthetic/graded-plus-paired.csv converted-example
    python one_bit.py synthetic/graded-plus-joint.csv --out held-out.csv
    python one_bit.py converted-example/joint.csv

The score averages squared probability errors over trials. Each block has two panels. Select the mask with the smallest training loss over all 16 Boolean functions, resolving exact ties by the smallest mask in binary order. Fit each output group's probability on that panel. Freeze both mapping and forecast rates, score on the other panel and reverse directions. Use the same splits for the constant, H only, M only, agreement partition and both-input comparisons. Positive gains are reductions in loss in millionths. The reported selected_minus_H column is the primary quantity of interest for this exploratory comparison. Masks use H,M input order 00, 01, 10, 11. The equality column uses the equivalent XOR partition with separate fitted rates. Complement masks give the same scores.

For real data, preserve paired held-out differences. Average the two directions within each block before estimating uncertainty across blocks. Check that blocks are plausibly independent and document timing and drift. Overlapping directions are not independent trials. Choose the analysis and all controls before looking at new outcomes. For a broken-pair control use the original trial log to shuffle first readouts only within predeclared comparable strata such as block, panel, setting and time window. Record the permutation seed and investigate residual differences and exchangeability. Do not use aggregate counts to certify physical order.

## What the examples prove

Each example contains deterministic aggregate counts formatted for the existing pipeline. The six inputs stand for six possible data sets, each of 6,000,000 trials. Repeating identical cells across panels and blocks is a mathematical consistency check. It supplies no evidence about sampling variability, rates on hardware, power or true generalisation.

Within each family, each setting has N = 5000 and m = 1000 + 3000H. The flat family has y = 100. The graded family uses y = 80 + 5 round(20p), where p is the setting's ideal one probability in settings.csv. Set c = my/N + (2H − 1)k for k equal to −10, 0 or 10. These are illustrative counts chosen for exact cancellation. All three settings-by-M, settings-by-Y and pooled M-by-Y projections in each family match. The old primary scorer therefore receives one identical file per family. For the flat family binary H alone and M alone have no gain. An agreement bit has gain 25 when k is nonzero. The direction reverses with k. For the graded family all three primary numerical decisions agree while the selected one-bit partition changes. A primary statistical pass on a repeated deterministic table has no inferential interpretation.

The experiment does not identify any physical mechanism. It demonstrates that the old primary summary cannot generally choose the best one-bit representation. The full planned log and the existing secondary joint table can support that analysis.

## Reproduce from scratch

    python paired.py check
    python paired.py demo fresh-synthetic
    python one_bit.py
    python check_original.py

The first three commands use only the standard library. The last requires NumPy. It checks SHA-256 against the earlier One-bit-lab-checks.zip copies of prospective.py, compare.py and settings.csv, runs those original scorers, and checks agreement with the new calculations. Floating-point arithmetic in the earlier code can display minute residuals near zero. The exact rational comparisons in the new code are decisive for these constructed inputs.

The file selection.csv gives the new results, original-scores.txt records the earlier scorers, and synthetic/results.csv contains the conditional rates in H,M order. In a spreadsheet import chosen_mask as text to preserve leading zeros. The original scripts retain their own instructions and simulation options. They are supplied to reproduce the previous comparison.
