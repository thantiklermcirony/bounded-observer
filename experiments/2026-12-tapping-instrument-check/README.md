# Instrument check for a tapping test of the rescue-window relation

**Simulation only. No person was tested.** Run on 15 December 2026.

**Result: the design failed its instrument check.** With a fold planted in simulated people and
noise the size of a person's, the locked forecast was within its pass band for 4 simulated people
in 100, and the procedure could not tell a fold from a pitchfork or from no tipping point at all.
The plan, the result and the reasons are written up in
[`docs/next-experiment-tapping.md`](../../docs/next-experiment-tapping.md).

## What is here

| Path | What it holds |
| :--- | :--- |
| `code/01` and `02` | The simplest tipping-point model with noise: how much sooner the window closes than the noiseless relation says |
| `code/03` to `05` | A simulated person tapping off the beat with a planted law, and a check that return rates can be read back from simulated taps |
| `code/06` and `07` | The whole procedure as designed, under three planted laws and two noise levels, and its summary |
| `code/08` and `09` | The procedure taken apart: true rates with no noise, true rates with noise, and perfect rates with the tipping tempo placed by a straight line |
| `code/10` | The figure |
| `results/noise_clock_ratio_table.csv` | Half-loss push as a fraction of the noiseless forecast, by start and noise number |
| `results/noise_clock_normal_form.csv` | The survival curves behind that table |
| `results/tapping_check_people.csv` | One row per simulated person: what the procedure estimated and what was planted |
| `results/tapping_check_forecasts.csv` | One row per simulated person and push depth: forecasts and the true answer |
| `results/tapping_oracle_no_noise.csv`, `tapping_oracle_with_noise.csv`, `tapping_fold_location_check.csv` | The three layers of the breakdown |
| `figures/tapping_instrument_check.png` | True answer divided by forecast, layer by layer |

## How it was run

The code files are the cells of one Python session, in order. Later files use what earlier ones
define, so they have to be run in order in one session, from the folder that holds the result
tables. Files 08 and 09 compile a small C program for the trial loop and need a C compiler.
Random seeds are fixed in the files. Nothing here was registered before it was run: this is a
check of an instrument, and its pass band (0.75 to 1.33) was chosen before the runs but not
recorded anywhere public first.

Two things changed along the way and are kept in the files. The first simulated person lost the
pattern within seconds at any tempo, which no person does, so its basin was widened (file 04) and
its asymmetry reduced (file 05). The first method of reading return rates was too noisy and was
replaced (file 06). Both changes were made before the whole procedure was run.

## What this does not show

Nothing about real people. The simulated tapper is a standard model of rhythmic coordination, and
its noise was set to give a tap-timing spread of 12 to 17 degrees of the cycle, a figure taken as
typical without checking it against a source read in full.
