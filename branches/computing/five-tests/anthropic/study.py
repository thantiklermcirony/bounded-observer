"""Offline one-block Messages study. Return a number or None. Never invoke a tool."""
import json
from collections import Counter

import anthropic
import jiter
import pydantic
from anthropic._types import not_given
from anthropic.lib.streaming._messages import MessageStream
from anthropic.types import RawMessageStreamEvent
from pydantic import TypeAdapter

EVENT = TypeAdapter(RawMessageStreamEvent)


def strict_number(text):
    """A deliberately tiny contract: JSON object containing only integer n in [1, 99]."""
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate key")
        return dict(pairs)

    try:
        data = json.loads(text, object_pairs_hook=unique)
    except (ValueError, RecursionError):
        return None
    if type(data) is dict and set(data) == {"n"}:
        n = data["n"]
        if type(n) is int and 1 <= n <= 99:
            return n
    return None


def commit(events):
    """Consume one raw SDK event stream. Only return a value after clean exhaustion.

    This narrow reference deliberately declines other block layouts. A transport
    exception propagates before a value can be returned. No dispatch takes place.
    """
    chunks = []
    state = "start"
    for e in events:
        if state == "start" and e.type == "message_start":
            if e.message.content or e.message.stop_reason is not None:
                return None
            state = "block"
        elif state == "block" and e.type == "content_block_start" and e.index == 0:
            b = e.content_block
            if b.type != "tool_use" or b.name != "example" or not b.id or b.input != {}:
                return None
            state = "input"
        elif state == "input" and e.type == "content_block_delta" and e.index == 0:
            if e.delta.type != "input_json_delta":
                return None
            chunks.append(e.delta.partial_json)
        elif state == "input" and e.type == "content_block_stop" and e.index == 0:
            state = "reason"
        elif state == "reason" and e.type == "message_delta" and e.delta.stop_reason == "tool_use":
            state = "stop"
        elif state == "stop" and e.type == "message_stop":
            state = "done"
        else:
            return None
    return strict_number("".join(chunks)) if state == "done" else None


def trace(chunks, reason):
    raw = [
        dict(type="message_start", message=dict(
            id="msg_local", type="message", role="assistant", model="offline",
            content=[], stop_reason=None, stop_sequence=None,
            usage=dict(input_tokens=1, output_tokens=1))),
        dict(type="content_block_start", index=0,
             content_block=dict(type="tool_use", id="toolu_local", name="example", input={})),
        *(dict(type="content_block_delta", index=0,
               delta=dict(type="input_json_delta", partial_json=s)) for s in chunks),
        dict(type="content_block_stop", index=0),
        dict(type="message_delta", delta=dict(stop_reason=reason, stop_sequence=None),
             usage=dict(output_tokens=2)),
        dict(type="message_stop"),
    ]
    return [EVENT.validate_python(e) for e in raw]


def observe(events):
    # The raw transport is replaced by a list of typed events. Accumulation,
    # higher-level events, current snapshot and final message are SDK code.
    stream = MessageStream(raw_stream=events, output_format=not_given)
    last_preview = None
    for event in stream:
        if event.type == "input_json":
            last_preview = event.snapshot
        if event.type == "content_block_stop":
            block = event.content_block.input
            assert stream.current_message_snapshot.stop_reason is None
            assert block == last_preview
    final = stream.get_final_message()
    assert final.content[0].input == block
    return block, final.stop_reason


def partitions(s):
    for mask in range(1 << (len(s) - 1)):
        start = 0
        chunks = []
        for i in range(1, len(s)):
            if mask & (1 << (i - 1)):
                chunks.append(s[start:i])
                start = i
        yield chunks + [s[start:]]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("anthropic", anthropic.__version__, "jiter", jiter.__version__, "pydantic", pydantic.__version__)
    completed = {'{"n":1}': 1, '{"n":12}': 12}
    texts = sorted({s[:k] for s in completed for k in range(1, len(s)+1)},
                   key=lambda s: (len(s), s))
    counts = Counter()
    for text in texts:
        seen = set()
        for pieces in partitions(text):
            for reason in ("tool_use", "max_tokens"):
                raw = trace(pieces, reason)
                block, end = observe(raw)
                assert end == reason
                seen.add(json.dumps(block, sort_keys=True))
                expected = completed.get(text) if reason == "tool_use" else None
                assert commit(raw) == expected
                counts["streams"] += 1
                counts["eligible"] += int(expected is not None)
                if strict_number(json.dumps(block)) is not None:
                    counts["schema-shaped snapshots"] += 1
                    if expected is None:
                        counts["ineligible despite shape"] += 1
                for k in range(len(raw)):
                    assert commit(raw[:k]) is None
                    counts["early ends declined"] += 1
        assert len(seen) == 1
        print(f"{text:<9} partitions={2**(len(text)-1):3d} block={seen.pop()}")
    assert counts["streams"] == 638 and counts["eligible"] == 192
    assert counts["ineligible despite shape"] == 384
    good = trace(['{"n":1}'], "tool_use")
    # The same valid input with another reason, no block stop or no message stop.
    for bad in (trace(['{"n":1}'], "end_turn"), good[:3]+good[4:],
                good[:-2]+good[-1:], good+good[-1:], good[1:]):
        assert commit(bad) is None
    for text in ('{}', '{"n":true}', '{"n":1.0}', '{"n":0}', '{"n":100}',
                 '{"n":1,"n":2}', '{"n":1,"x":2}', '{"n":1}{}', '[1]', '{"n":NaN}'):
        assert commit(trace([text], "tool_use")) is None
    assert commit(trace(["", '{"n":1}', " "], "tool_use")) == 1

    def interrupted():
        yield from good
        raise OSError("synthetic transport interruption")

    try:
        commit(interrupted())
    except OSError:
        pass
    else:
        raise AssertionError("unexpected commit on stream error")
    for key in sorted(counts):
        print(key, counts[key])
    print("Additional controls passed. No network requests or tool calls.")


if __name__ == "__main__":
    main()
