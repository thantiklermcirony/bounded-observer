"""Deterministic offline replay. Requires openai==3.77.0 and Pydantic 2."""

import json
import platform
from collections import Counter
from itertools import combinations, product

import jiter
import openai
import pydantic
from openai.lib.streaming.chat import ChatCompletionStreamState
from openai.types.chat import ChatCompletionChunk

from receiver import Receiver, IncompleteChoice

TOOL = {
    "type": "function",
    "function": {
        "name": "lookup",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {"x": {"type": "integer"}},
            "required": ["x"],
            "additionalProperties": False,
        },
    },
}
DONE = "tool_calls.function.arguments.done"
DELTA = "tool_calls.function.arguments.delta"


def validate(name, args):
    if name != "lookup" or set(args) != {"x"} or type(args["x"]) is not int:
        raise ValueError("Invalid lookup arguments")


def frame(*choices):
    return ChatCompletionChunk.model_validate(
        dict(
            id="synthetic",
            object="chat.completion.chunk",
            created=1,
            model="offline",
            choices=list(choices),
        )
    )


def row(choice=0, calls=(), finish=None, role=False):
    delta = {"role": "assistant"} if role else {}
    if calls:
        delta["tool_calls"] = list(calls)
    return dict(index=choice, delta=delta, finish_reason=finish)


def fragment(c, i, text, first):
    item = dict(index=i, function={"arguments": text})
    if first:
        item.update(id=f"call_{c}_{i}", type="function")
        item["function"]["name"] = "lookup"
    return item


def orders(k, m, prefix=()):
    # First appearances are in index order. Later appearances are free.
    if len(prefix) == k * m:
        yield prefix
        return
    for index in range(min(k, max(prefix, default=-1) + 2)):
        if prefix.count(index) < m:
            yield from orders(k, m, prefix + (index,))


def rows(order, m, c, cuts, joined):
    count = Counter()
    chunk = []
    for pos, i in enumerate(order):
        value = str(10 * c + i)
        parts = ('{"x":', value, "}") if m == 3 else ('{"x":', value + "}")
        chunk.append(fragment(c, i, parts[count[i]], count[i] == 0))
        count[i] += 1
        last = pos == len(order) - 1
        if last or cuts & (1 << pos):
            yield row(c, chunk, finish="tool_calls" if last and joined else None)
            chunk = []
    if not joined:
        yield row(c, finish="tool_calls")


def expected(n, k):
    return {(c, i): '{"x":' + str(10 * c + i) + "}" for c in range(n) for i in range(k)}


def reference(chunks, truth, n):
    receiver = Receiver(n, validate)
    seen = {}
    for chunk in chunks:
        events = receiver.feed(chunk)
        finishing = {p.index for p in chunk.choices if p.finish_reason == "tool_calls"}
        assert [(e.choice, e.index) for e in events] == [
            (p.index, i)
            for p in chunk.choices
            if p.index in finishing
            for c, i in truth
            if c == p.index
        ]
        for e in events:
            key = (e.choice, e.index)
            assert key not in seen and e.call_id == f"call_{e.choice}_{e.index}"
            assert e.name == "lookup" and e.parsed == json.loads(truth[key])
            seen[key] = e.arguments
    receiver.end()
    assert seen == truth


def sdk(chunks, truth, strict, totals):
    state = ChatCompletionStreamState(input_tools=[TOOL] if strict else [])
    done, fragments = [], 0
    try:
        for chunk in chunks:
            for e in state.handle_chunk(chunk):
                if e.type == DONE:
                    done.append((e.index, e.name, e.arguments))
                    if strict:
                        assert e.parsed_arguments == json.loads(e.arguments)
                elif e.type == DELTA:
                    fragments += 1
        assert fragments == sum(
            len(p.delta.tool_calls or []) for ch in chunks for p in ch.choices
        )
        final = state.get_final_completion()
    except json.JSONDecodeError:
        if not strict:
            raise
        totals["strict_error"] += 1
        return
    actual = {
        (p.index, i): call.function.arguments
        for p in final.choices
        for i, call in enumerate(p.message.tool_calls or [])
    }
    assert actual == truth
    # SDK done events omit choice_index. Compare the multiset of public fields.
    want = Counter((i, "lookup", text) for (_, i), text in truth.items())
    prefix = "strict" if strict else "plain"
    totals[prefix + "_final"] += 1
    if Counter(done) == want:
        totals[prefix + "_exact"] += 1
    elif len(done) < len(truth):
        totals[prefix + "_missing"] += 1
    else:
        totals[prefix + "_wrong"] += 1


def assess(chunks, k, n, counts):
    truth = expected(n, k)
    reference(chunks, truth, n)
    counts["reference"] += 1
    sdk(chunks, truth, False, counts)
    sdk(chunks, truth, True, counts)
    counts["streams"] += 1


def single(k, m, joined):
    counts = Counter()
    initial = frame(row(role=True))
    for order in orders(k, m):
        for cuts in range(1 << (k * m - 1)):
            parts = list(rows(order, m, 0, cuts, joined))
            chunks = [initial] + [frame(p) for p in parts]
            assess(chunks, k, 1, counts)
    return counts


def dual():
    counts = Counter()
    initial = frame(row(0, role=True), row(1, role=True))
    for a, b in product(orders(2, 2), repeat=2):
        sides = [list(rows(order, 2, c, 7, False)) for c, order in enumerate((a, b))]
        # Every shuffle of four single-fragment rows and a finish per choice.
        frames = [[frame(r) for r in s] for s in sides]
        for positions in combinations(range(10), 5):
            streams = [iter(side) for side in frames]
            assess(
                [initial] + [next(streams[int(j not in positions)]) for j in range(10)],
                2,
                2,
                counts,
            )
        # Both choices in every frame, including simultaneous finish.
        assess([initial] + [frame(*pair) for pair in zip(*sides)], 2, 2, counts)
    return counts


def controls():
    good = fragment(0, 0, '{"x":0}', True)
    receiver = Receiver(1, validate)
    assert not receiver.feed(frame(row(calls=[good])))
    assert not receiver.feed(frame(row(calls=[fragment(0, 0, " ", False)])))
    assert receiver.feed(frame(row(finish="tool_calls")))[0].arguments == '{"x":0} '
    assert not receiver.feed(frame())
    receiver.end()
    failures = 0
    for finish, raw in (
        (None, '{"x":1}'),
        ("length", '{"x":1}'),
        ("content_filter", '{"x":1}'),
        ("stop", '{"x":1}'),
        ("tool_calls", '{"x":'),
        ("tool_calls", '{"x":true}'),
        ("tool_calls", '{"x":NaN}'),
    ):
        r = Receiver(1, validate)
        assert not r.feed(frame(row(calls=[good])))
        try:
            emitted = r.feed(frame(row(calls=[fragment(0, 1, raw, True)], finish=finish)))
            assert not emitted
            r.end()
        except ValueError:
            failures += 1
    assert failures == 7
    # Identical arguments and local index in each choice, different owners.
    r = Receiver(2, validate)
    assert not r.feed(frame(row(0, [good]), row(1, [fragment(1, 0, '{"x":0}', True)])))
    assert [(e.choice, e.index) for e in r.feed(frame(row(1, finish="tool_calls")))] == [(1, 0)]
    assert [(e.choice, e.index) for e in r.feed(frame(row(0, finish="tool_calls")))] == [(0, 0)]
    r.end()
    try:
        r.feed(frame(row(0, finish="tool_calls")))
    except IncompleteChoice:
        return "7 interrupted or invalid cases withheld; whitespace, ownership, duplicate terminal passed"
    raise AssertionError("duplicate finish accepted")


def witness():
    # Only one call. The finish arrives with its first and last fragment.
    chunks = [
        frame(row(role=True)),
        frame(row(calls=[fragment(0, 0, '{"x":0}', True)], finish="tool_calls")),
    ]
    result = Counter()
    assess(chunks, 1, 1, result)
    return json.dumps(result, sort_keys=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so checks remain enabled")
    print(
        platform.python_version(), openai.__version__, pydantic.__version__, jiter.__version__
    )
    print(controls())
    print("separate one-call witness", witness())
    overall = Counter()
    for k, m in ((2, 3), (3, 2)):
        for joined in (False, True):
            tally = single(k, m, joined)
            print(k, m, "joined" if joined else "separate", json.dumps(tally, sort_keys=True))
            overall.update(tally)
    tally = dual()
    print("dual", json.dumps(tally, sort_keys=True))
    overall.update(tally)
    assert overall["streams"] == overall["reference"] == 3877
    print("overall", json.dumps(overall, sort_keys=True))
