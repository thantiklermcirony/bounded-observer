# Offline EEG and optional pulse input

[signals.py](signals.py) reads local CSV files in Python 3.10+ with NumPy. It returns one result per requested four-second window. Nothing connects to a sensor, changes a device setting or sends data anywhere.

**Check coverage first.** These engineering defaults reject most windows on a [separate public EEG example](PLACEMENT.md). Missing coverage cannot be repaired by choosing a threshold that makes an outcome look favorable.

## Prepare the clocks and units

Use a single layout from the [IDA Live recorder](../ida-live/ida_live/recorder.py). The [Athena source](../ida-live/ida_live/sources/athena.py) writes four EEG channels at a nominal 256 Hz. The simulator has the same column names. Record the source separately. A familiar header alone cannot authenticate a recording.

~~~csv
t,EEG_TP9,EEG_AF7,EEG_AF8,EEG_TP10
74000.12500,803.2000,812.7000,793.1000,802.0000
74000.12891,804.1100,812.5000,792.4000,802.8000
~~~

The rows above are invented format examples. Supply the exact channel name and sampling rate. Generic CSVs need `t` and a named channel in microvolts. Check the source units, especially for LSL exports. Convert volts to microvolts upstream by multiplying by one million. Document the reference, filters and channel choice. A layout change produces a separate file. Never splice across a reset.

Optional pulse input is a separate file of **already estimated** beats per minute at a regular cadence of about 1 Hz or faster.

~~~csv
t,bpm,quality
74000.125,60,1
74001.125,62,1
74002.125,64,1
74003.125,66,1
~~~

Only a numeric quality flag of 1 means usable. If an EEG CSV also supplies a quality column, the same rule applies. Raw optics and the IDA Live feature table have different meanings. This adapter does not infer pulse from either. Pulse values must be based on past data only and timestamped when available. Record any averaging delay. The CSV cannot prove freshness or causality.

All times are seconds on **one explicitly aligned clock**. IDA Live uses its session clock. The first sample need not be at zero. Establish offsets and check drift independently using shared markers. Transform timestamps onto the common clock before import. Never align streams by matching row numbers, first samples or correlations with outcomes. The [session reader](engine.py) checks alignment metadata. The lower-level function assumes that work has been done.

## Read a window

~~~python
from signals import read_windows

rows = read_windows("eeg.csv", "EEG_TP9", 256,
                    starts=[74000.125, 74004.125], pulse_path="pulse.csv")
~~~

Use ordered, disjoint windows [start, start + 4). A boundary sample belongs to the later window. A rounding overlap up to one nanosecond shortens the earlier window. No interpolation, padding, carry-forward or look-ahead enters a feature. Omit the pulse path for EEG alone.

Each result has **t** in seconds, **alpha** as the natural log of numerical power in µV², **bpm** as the arithmetic mean of the reported estimates, and **reasons** listing failures by stream. A rejected feature is None. The other stream can remain readable. An omitted pulse stream returns None without a failure. Keep failed windows in the audit and report coverage. The session analysis requires both streams when pulse is enabled.

## What passes the screen?

The following are explicit engineering defaults. They have no diagnostic meaning.

- **Structure.** Use UTF-8, unique headers, rectangular rows and finite ordered times. A reversed clock is ambiguous and stops import. Duplicate timestamps within a requested window reject that stream.
- **EEG.** Require exactly 4 × fs samples, fs at least 24 Hz, step error at most 10%, drift from the first sample grid at most a quarter sample and edge gaps at most 1.1 sample periods. Reject nonfinite readings, excursions outside 0.5–150 µV peak to peak, or identical runs of at least max(4, ceil(fs/32)) samples. Reject a majority of tapered power within half a hertz of the observable 50 or 60 Hz mains lines.
- **Pulse.** Require at least four finite estimates in 20–250 BPM. The median interval must be at most 1.05 seconds. Steps must stay within 25% of that median, edge gaps within 1.25 median intervals and count times median interval within half an interval of four seconds. Irregular beat events need a different estimator. This average cannot measure heart rate variability.
- **Limits.** Contact loss, eye or muscle activity, missed beats, clock latency and source-side reconstruction can escape these checks. The adapter sees only the exported rows. Independent artifact review remains necessary.

## Reproduce the calculation

The pure function **alpha_uv2(x, fs)** returns linear power. Demean the channel, multiply by the symmetric NumPy Hann window and take the real FFT. Divide squared magnitudes by sample count times the sum of squared window weights. Double positive bins except Nyquist and sum bin centres from 8 through 12 Hz inclusive. Four seconds gives 0.25 Hz spacing. Only the CSV path applies the quality gates and logarithm. It rejects zero power before taking logs.

Run [the synthetic tests](test_signals.py) from this directory.

~~~sh
python -B -W error -m unittest test_signals
~~~

The tests check a known sinusoid, a separate two-sided Fourier calculation, timestamp boundaries, malformed inputs, dropped samples, independent stream failures and changes beyond the measurement interval. They validate software behavior. They establish no human response or clinical benefit.
