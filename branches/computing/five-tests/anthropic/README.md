# When is a streamed number final?

A caller sees `{"n": 1}` at the end of a tool input block. Was the last character a closing brace or the digit 1? Did the message ask for a tool, or run out of tokens? The object alone cannot answer either question.

[Run the offline study](study.py) · [Recorded output](results.txt) · [SDK source at the tested revision](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L484-L578)

## Two distinctions to keep

The synthetic tool named `example` accepts exactly one integer field `n` from 1 through 99. No tool is installed or invoked. The reference consumer returns a number or declines the input.

| Concatenated deltas | SDK object at block stop | Later stop reason | Reference decision |
|---|---|---|---|
| `{"n":1` | `{"n": 1}` | `max_tokens` | Decline |
| `{"n":1}` | `{"n": 1}` | `max_tokens` | Decline |
| `{"n":1` | `{"n": 1}` | `tool_use` | Decline |
| `{"n":1}` | `{"n": 1}` | `tool_use` | Return 1 |

The first six characters can also grow into `{"n":12}`. An application that stores only the parsed object loses the difference between the last two rows, even if it later learns the stop reason. An application that retains the exact text but acts at block stop cannot distinguish rows two and four. Each pair of histories forces different decisions under the chosen rule.

This is a **consumer example**. The SDK [deliberately parses partial input](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L520-L537) to display progress. The [message event sequence](https://platform.claude.com/docs/en/build-with-claude/streaming) separates the end of a block from the end of the message. Anthropic's [fine-grained streaming guidance](https://platform.claude.com/docs/en/agents-and-tools/tool-use/fine-grained-tool-streaming) explains incomplete JSON and the importance of the final stop reason. Upstream [issue 1649](https://github.com/anthropics/anthropic-sdk-python/issues/1649) discusses the cost of parsing these deltas. This study measures information loss, makes no timing claim and establishes no SDK defect.

## What ran

The test creates real `RawMessageStreamEvent` variants with Pydantic, then feeds an in-memory list to the SDK's synchronous `MessageStream`. It checks the last input preview, the block-stop object, the as-yet unset reason at that point, and the final message including its later reason. An independent consumer sees the raw typed events. No HTTP client, credentials, model, server or tool runner is involved.

We took every distinct nonempty prefix of `{"n":1}` and `{"n":12}`, including both complete objects. A string of length *k* has 2<sup>k−1</sup> possible nonempty consecutive chunkings, since each internal boundary is optional. These are partitions of argument text across deltas, with one complete SDK event per delta. The nine strings give 319 chunkings. Each has two synthetic endings, `tool_use` and `max_tokens`. The cross product deliberately includes inconsistent endings to isolate the tests. It says nothing about their frequency or whether a service emits every combination.

| Outcome | Streams |
|---|---:|
| Incomplete text, preview fails the schema | 62 |
| Incomplete text, preview passes the schema | 192 |
| Complete text, stop reason `max_tokens` | 192 |
| Complete text, stop reason `tool_use` | 192 |
| Total | 638 |

Across chunkings, the object at block stop stayed identical for each fixed string. Of the 576 snapshots passing the toy schema, 384 were ineligible. The consumer accepted all 192 eligible cases and declined every other case. It also declined all 5,750 early endings, counted separately for each original stream. These include an interruption after the stop reason but before `message_stop`.

## The reference boundary

`commit` handles one narrowly specified stream shape. It requires one empty initial message, one named client tool block at index zero, its deltas, an explicit block stop, a message delta with reason `tool_use`, a terminal message stop and clean exhaustion. It joins the original fragments, parses a complete JSON document, rejects duplicate keys and checks the exact field and integer range. A transport exception propagates without returning a number.

Additional controls cover missing and duplicate events, another stop reason, empty chunks, trailing whitespace, duplicate fields, an extra field, a second document, booleans, floats, missing and out-of-range numbers, a non-object, a nonfinite value and an interrupted iterator. Applications supporting multiple blocks, other event layouts, asynchronous delivery or retries need their own rules. This example buffers the text and sets no production size limits.

## Reproduce

Use Python 3.11 with assertions enabled. The recorded run used Python 3.11.9, Anthropic 2.25.0 at [d95e7cf](https://github.com/anthropics/anthropic-sdk-python/tree/d95e7cfb36b3e0096bb969283ec6e069e849c8b1), Pydantic 2.14.4 and jiter 0.21.0. Use an environment with the SDK and its dependencies installed, or put the pinned checkout's `src` directory on `PYTHONPATH` ahead of an installation with those dependencies. The script uses internal SDK imports tied to that revision.

~~~sh
python -B study.py
~~~

Compare the printed counts with [results.txt](results.txt). The execution itself is offline.
