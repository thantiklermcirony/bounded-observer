# Checks with plain numbers

None of these is needed for the proofs. They are a second look from another side: small webs, worked out by computer, where a theorem says what has to come out. A check that fails would mean that a definition does not say what we think it says.

```sh
pip install numpy
python check_from_afar.py
```

Each program prints what it compares. Most take seconds, some a minute or two. They choose their webs by chance, from fixed seeds.

| Program | Beside |
| --- | --- |
| [`check_lawful_gravity.py`](check_lawful_gravity.py) | [`FromTheLaw.lean`](../formal/FromInside/FromTheLaw.lean) |
| [`check_closed.py`](check_closed.py), [`check_steps.py`](check_steps.py) | [`Closed.lean`](../formal/FromInside/Closed.lean), and how large the steps of an edge would be |
| [`check_arrow.py`](check_arrow.py) | [`Arrow.lean`](../formal/FromInside/Arrow.lean) |
| [`check_mirrors.py`](check_mirrors.py) | [`Mirrors.lean`](../formal/FromInside/Mirrors.lean) |
| [`check_light_edge.py`](check_light_edge.py) | [`LightEdge.lean`](../formal/FromInside/LightEdge.lean) |
| [`check_nested.py`](check_nested.py) | [`Nested.lean`](../formal/FromInside/Nested.lean) |
| [`check_moment.py`](check_moment.py) | [`Moment.lean`](../formal/FromInside/Moment.lean) |
| [`check_my_line.py`](check_my_line.py), [`check_larger.py`](check_larger.py), [`check_more_ways.py`](check_more_ways.py) | [`MyLine.lean`](../formal/FromInside/MyLine.lean), [`Meetings.lean`](../formal/FromInside/Meetings.lean), [`Larger.lean`](../formal/FromInside/Larger.lean) |
| [`check_any_shape.py`](check_any_shape.py), [`check_doors.py`](check_doors.py) | [`AnyShape.lean`](../formal/FromInside/AnyShape.lean) |
| [`check_no_tick.py`](check_no_tick.py), [`check_three_looks.py`](check_three_looks.py) | [`OneMore.lean`](../formal/FromInside/OneMore.lean), [`NoTick.lean`](../formal/FromInside/NoTick.lean) |
| [`check_own_time.py`](check_own_time.py) | [`OwnTime.lean`](../formal/FromInside/OwnTime.lean) |
| [`check_alike.py`](check_alike.py) | [`SeeingAlike.lean`](../formal/FromInside/SeeingAlike.lean) |
| [`check_three_ways.py`](check_three_ways.py) | [`AllRound.lean`](../formal/FromInside/AllRound.lean) |
| [`check_two_bodies.py`](check_two_bodies.py) | [`TwoBodies.lean`](../formal/FromInside/TwoBodies.lean) |
| [`check_from_afar.py`](check_from_afar.py) | [`FromAfar.lean`](../formal/FromInside/FromAfar.lean) |

`NoOutside.lean` needs none. Its list of 64 can be tried [by hand](https://thantiklermcirony.github.io/bounded-observer/nobody-outside.html#facts).
