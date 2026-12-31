# When is a streamed function call complete?

An offline regression study of [openai-python issue 4565](https://github.com/openai/openai-python/issues/4565). The fixtures use the SDK's real decoded chunk and stream-state classes. They make no requests, use no credentials and never call a tool.

**In 3,877 synthetic schedules the ordinary SDK helper accumulated the right final arguments every time. Only 501 schedules also produced the exact set of completed argument events.** The [reference receiver](receiver.py) returned the right calls, identities and completion times on all 3,877. These counts describe an exhaustive finite design. They do not estimate production frequency or establish which orders the hosted API sends.

## Start with the smallest distinction

After an assistant role chunk, put one complete function call and the choice's finish reason in the same chunk. In this control, both ordinary and strict SDK states accumulate the complete call but emit **zero** argument completion events. There is no interleaving at all. The receiver returns the one completed call. This control is outside the matrix below. See also [issue 4309](https://github.com/openai/openai-python/issues/4309) on terminal chunks.

Now take two calls, each split into a prefix and suffix. After the first prefix of call 0, the start of call 1 gives no evidence that call 0 has ended. Even valid JSON can be followed by whitespace that changes the final argument string. Any rule that must reproduce the exact raw arguments has to wait for evidence that no more fragments can arrive. Here the assumed boundary is a successful finish for the individual choice.

## Results

[Run the study](study.py) · [Recorded output](results.txt) · [Pinned SDK state machine](https://github.com/openai/openai-python/blob/3b72e6a13e23e746405fd3fe0b30746cda2c5532/src/openai/lib/streaming/chat/_completions.py#L601-L656)

Each row uses the same argument fragments in the ordinary SDK, the strict-function SDK and the reference receiver. A joined finish shares a chunk with the last fragment. A separate finish has no tool deltas.

| Calls per choice × fragments per call | Finish | Streams | Exact events in each SDK mode | Ordinary missing | Strict JSON errors | Strict missing | Reference exact |
|---|---|---:|---:|---:|---:|---:|---:|
| 2 × 3 | Separate | 320 | 56 | 0 | 264 | 0 | 320 |
| 2 × 3 | Joined | 320 | 48 | 8 | 264 | 8 | 320 |
| 3 × 2 | Separate | 480 | 84 | 0 | 396 | 0 | 480 |
| 3 × 2 | Joined | 480 | 60 | 48 | 396 | 24 | 480 |
| Two choices, each 2 × 2 | Separate | 2,277 | 253 | 0 | 2,024 | 0 | 2,277 |
| **Total** | | **3,877** | **501** | **56** | **3,344** | **32** | **3,877** |

“Exact” requires the multiset of tool index, function name and full argument text to match the independently constructed expected results. Each call appears exactly once. [SDK done events](https://github.com/openai/openai-python/blob/3b72e6a13e23e746405fd3fe0b30746cda2c5532/src/openai/lib/streaming/chat/_events.py#L69-L79) do not carry the choice index, so the matrix encodes distinct values in the arguments to permit this comparison. The reference additionally checks the choice, call ID, parsed value and exact arrival frame. Another control gives two choices identical names, arguments and local indexes and checks that the receiver still attributes each call correctly.

Ordinary mode had 3,320 schedules with a full event count but wrong values. The 56 with missing events are a separate category that can also have wrong values. Strict mode raised a JSON decoding error on 3,344 schedules. Of the 533 that reached a correct strict final snapshot, 32 still lacked an event. Counts are per stream, never per token or per individual event.

## How the finite design is counted

1. Calls first appear in ascending index order. Each call's own fragments stay in order. Two calls with three fragments have 10 such orderings. Three calls with two fragments have 15. For both designs the six fragments have five independent cut positions. All 32 packetizations are included, even repeated entries for a single index in one chunk. Testing both finish placements yields 1,600 streams.
2. Each of two choices has three possible first-use-ordered sequences of four fragments, each in its own chunk, followed by one finish. There are 252 ways to shuffle two length-five sequences without changing their internal order. The 9 pairs therefore give 2,268 streams. Another nine put the two choices side by side in every chunk. The initial role chunk always presents choices in ascending order.
3. Each run uses one stream ID and one function named lookup. The independently supplied expected value is ten times the choice index plus the call index. SDK strict mode gets a declared function schema. The receiver checks the exact one-integer field contract separately. The SDK's strict argument parser and application-level schema validation have different responsibilities.

The [SDK](https://github.com/openai/openai-python/blob/3b72e6a13e23e746405fd3fe0b30746cda2c5532/src/openai/lib/streaming/chat/_completions.py#L609-L655) accumulates the entire chunk before building events. A switch of tool index can therefore see later fragments in that same chunk but cannot see future chunks. The first completion for an index suppresses later corrections. On a terminal chunk it tests the previously active index before traversing the incoming deltas. A newly introduced final call may never be closed. These mechanisms explain why the same ordered data can behave differently under different packet boundaries.

## A reference consumer

Use decoded raw chunks from one stream, such as the iterable returned by Chat Completions with stream=True. Feed them to a fresh receiver. Keep the validator pure. The example below assumes exactly one expected choice and uses this study's small validator.

~~~python
from receiver import Receiver
from study import validate

receiver = Receiver(choices=1, validate=validate)
records = []
for chunk in chunks:
    records.extend(receiver.feed(chunk))
receiver.end()
~~~

It buffers fragments by choice and tool index, incorporates all deltas before examining the finish, then joins each pending string once in index order. It returns a choice's records only after checking the entire choice. Finishing one choice leaves the others untouched. With dense indexes, buffered data and total assembly work are linear in the retained payload and number of fragments. Delaying the first call of a grouped stream until its choice finishes is a real latency tradeoff.

The receiver withholds output for incomplete input, length and filter endings, a stop with pending calls, malformed JSON, a boolean in the integer field and a nonstandard JSON constant. These seven controls and the ownership, trailing whitespace and duplicate-finish tests are separate from the matrix. Discard the receiver on error. Earlier confirmed choices may already have been returned. If a whole response must succeed together, retain all returned records until end() succeeds.

This is a reference for completed function arguments, not a replacement for every SDK stream event. It assumes one stream per instance, known choice count, ordered fragments within an index, stable identities and an authoritative terminal reason. It does not handle legacy function_call, custom tools, transport retries, concurrent access, cross-request deduplication or application authorization. Applications need independent schema and policy checks before side effects. No transport, hosted behavior, async cancellation or real tool execution was tested.

## Replay and attribution

Use Python 3.11 and install [the pinned dependencies](requirements.txt) once. From this directory run the following in that environment. The replay itself is offline. Assertions must remain enabled.

~~~sh
python -m pip install -r requirements.txt
python -B study.py
~~~

The recorded run used Python 3.11.9 with the SDK source at [3b72e6a](https://github.com/openai/openai-python/tree/3b72e6a13e23e746405fd3fe0b30746cda2c5532) on the Python import path. The printed version was 3.77.0. The script prints live measurements, so a fixed SDK can legitimately produce different counts.

[Angrajkarn](https://github.com/openai/openai-python/issues/4565) reported the interleaving failure. [TheOutlandsDev](https://github.com/openai/openai-python/issues/4565#issuecomment-8128020434) tested choice-local completion and timing. [aevumworks](https://github.com/openai/openai-python/issues/4565#issuecomment-8129882953) tested ten orderings, multi-tool chunks, strict parsing and transport splits. This study extends those examples with the specified cut and shuffle matrices, terminal placements and a standalone reference consumer. OpenAI Codex assisted with the investigation, code, checks and text. This is independent work with no claim of upstream acceptance.
