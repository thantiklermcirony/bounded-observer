# What a loop leaves over

**Daniel John Murray** · The Bounded Observer · Working paper, 17 December 2026

*The programme as one set of linked theorems, what each of them lets us measure, and what came out when we measured. The page `what_a_loop_leaves.html` shows the same in pictures that you can steer.*

## In short

- **One question.** Go out, come back, compare. No one inside the world can do more. What is left over is one number with two parts. Its size is evidence, and its angle is a turn.
- **Three answers.** *Nothing*: a view from outside exists. *A turn*: all that a closed whole can leave. *An arrow*: what someone can get who sees only a part. The law of the arrow is the Universal Hyperbolic Law (UHL). The law of the turn is the one-number core of the Singularity Inversion Hypothesis (SIH). They are one formula with two signs.
- **The two halves meet where things tip.** The textbook equation of a tipping point is our one law read upside down, and the distance to the edge is its sign. UHL holds before the edge, the core of SIH beyond it, and the programme's rescue window is the time that turn takes. In living yeast the number that four readings would give, here fitted to many pairs of days, came down to about 4 as the edge came near. The prediction we had locked about it failed all the same: at the strongest dilution it asked for less than 4. The experiment stops at the edge, so the far side is still open.
- **A theorem can float.** The theorem about records has six faces, and each one proves the other five. A science still needs one anchor in the world. But it can be dropped at any face, and then the other five become predictions.
- **The roof is the basement.** The rules give the list of all worlds and never say which one is ours. So the last question is also the first: go round and look.
- **Seven tests outside quantum physics.** Four came out as expected, one was half right, two failed. The best pass: a photo of a sundial, with place, tilt and camera unknown, gives one turn of the sky in 23.4 ± 0.4 hours. The best miss: rock music may have a direction in time after all, in its loops and not in the sizes of its steps.
- **Our first locked test of tipping on something alive.** We locked eight predictions about yeast at the edge of collapse, then opened public data. Four failed, two passed, two could not be tested. We had counted cells, and what crosses from day to day seems to be what the cells are *worth*. Out of that miss came a theorem: where every small loop closes there is something that adds as numbers do, and nobody has to bring a ruler.
- **The second test failed.** We locked six predictions about cyanobacteria under ever stronger light, and none passed. We had taken the light that comes through the water for the size of the crowd in it. Once more we had put something in that no loop had shown.

Nothing here has been reviewed, and nothing here favours this account over ordinary quantum theory. **[Lean]** means machine-checked, **[P]** proved on paper, **[D]** worked out here and awaiting review, **[H]** a bet.

## 1. One question, one number

Walk a loop of $m$ links. Each link multiplies what you carry by a number $z_k$ that is not zero. At home, set what you carry against what you left with. The ratio is $z=z_1z_2\cdots z_m$. Read it as difference over sum. Then **[Lean]**

```math
\frac{z-1}{z+1}=\tanh\frac{E+\mathrm{i}\,T}{2},\qquad E=\sum_k\ln|z_k|,\qquad T=\sum_k\arg z_k.
```

$E$ is the evidence gathered on the way and $T$ is the turn. Both simply add along the loop (`what_a_loop_leaves`). So there are three pure answers, and every other loop is a mix of the last two.

| Left over | What it says | Its law | Where you meet it |
| --- | --- | --- | --- |
| **Nothing** | There is a view from outside: one map on which everything has its place. Which map is always a choice | None is needed | Heights on a hill. Exchange rates that leave no profit in a ring. Loops of two yes-or-no questions |
| **A turn** | All that a closed whole can leave over | Minus sign. Round and round, and every infinity is only passed through | Electric and magnetic forces. Quantum phases. A round trip through moving observers. A sundial |
| **An arrow** | What someone can get who sees only a part | Plus sign. It settles, and certainty is never reached | Evidence, heat, growth, music, the direction of time |

**A closed whole has no arrow [Lean].** In every web that obeys the programme's rules, a loop and the same loop run backwards have values of exactly the same size (`no_arrow_in_the_whole`). So anyone who can tell a film from its reverse by how likely it is sees only a part.

**A part has one [Lean].** Rule 1 says that a loop has no starting point. For a part that rule breaks, and it breaks by exactly the odds between the places where one can enter (`part_twist`, `twist_is_evidence`). It holds for a part only if the part is completely unsure (`no_start_iff_unsure`). So an arrow is what rule 1 looks like to someone who holds only a piece.

**The Möbius loop is the smallest turn [Lean].** A ring of plus and minus signs that multiply to minus leaves half a turn and no arrow. No new labels remove it, and after two rounds nothing is left (`mobius_leaves_half_a_turn`).

**The two have been confused before, by one of the greats.** In 1918 Hermann Weyl built a theory of gravity and electricity in which a loop leaves a change of *size*. Einstein objected: two atoms carried along different roads would then shine in different colours, and they do not. Within eleven years an $\mathrm{i}$ had gone into the exponent, first through Fritz London and then through Weyl himself. The loop now left a *turn*, and that is still how electromagnetism is written. Our rules give a reason for the $\mathrm{i}$: a closed whole has no other way to leave anything over.

## 2. One picture

![Every loop is a compass course. On the globe it winds towards certainty. On Mercator's sea chart it is a straight line.](figures/loop_map.png)

Every weighing of two possibilities is a spot on this globe. How far north it lies says how sure you are. How far round it lies says how far things have turned. Mercator drew his chart so that a steady compass course is a straight line. So a loop that is walked again and again is a straight line on it, whatever the loop.

- **UHL sails north.** Steps add, and the pole, certainty, is infinitely far up (`uhl_adds`, `uhl_never`, `height_on_the_map`).
- **The core of SIH sails east.** The number you read runs off to infinity, yet the record behind it only passes a meridian (`sih_nothing_happens`). The SIH papers ask the same of whole fields, and that is not covered here.
- **A closed whole sails only east and west.**

## 3. One law, three faces

Size and angle add by one formula with two signs, $(a+b)/(1\pm ab)$. Whatever adds by it, and starts smoothly from nothing at a pace of one, also grows by it, with the same sign (`adding_is_growing`). Read upside down, the number obeys the same law of growth again, if for the minus law one puts a minus in front (`same_law_upside_down`). That makes three curves, shown below, and nature uses all of them.

**One stone knows both laws [Lean].** Throw a stone straight up through air that holds it back in proportion to the square of its speed. Count the speed downwards, in units of the speed at which the fall settles. On the way up it follows the minus law, on the way down the plus law. One equation covers the whole flight, the grey band in the figure (`one_stone_both_laws`).

**Speed is such a reading as well [Lean].** Let there be one light for all **[H]**. Then a step is a smallest record, a weighing of two possibilities. If it takes the time $t$ and goes as far as $r$, counted in steps of light, the two weights are $t+r$ and $t-r$. Its speed is the evidence for the one against the other, read as difference over sum. That is why speeds along one line add by the plus law, and why light is the pole: one of its weights is nothing, so it is sure (`speed_is_evidence`, `light_is_sure`; `THE_ONE_LAW.md`, section 9).

**When is an infinity real? [Lean]** The answer of a bounded record can only run off where its loop count is zero, that is, where something comes back exactly as it went (`runaway_is_zero`, `runaway_is_edge`). An infinity is a zero read upside down.

**Two pi [Lean].** A number nears its ceiling at some speed. Give the same law the other sign, and it goes round instead. The speed times the time for one round is $2\pi$, whatever the pace of the law (`edge_two_pi`). The programme's own `RescueWindow.lean` had found this product close to the edge of the commonest kind of tipping point. Take the rate of return at some distance before the edge, and multiply it by the time it takes to pass at the same distance beyond it. The smaller the distance, the nearer the product comes to $2\pi$.

The $2\pi$ that books find in the clock of a cut needs no walk round a circle (`THE_ONE_LAW.md`, section 9). Take steps of light that turn one way only, and a mirror in which each of them is its opposite. Let this side of the cut be whatever arrives half way round the loop as its own mirror image, and let that be enough to build everything. Then steps lead inward exactly if in a time $t$ the clock draws them in by $e^{-2\pi t}$ **[Lean]** (`inward_iff_two_pi`). On paper that is [Davidson's, of 1995](https://arxiv.org/abs/funct-an/9505002).

![A sundial turns. Yeast settles from below, the expanding universe from above. Every mark is a published measurement or a spot read off a photo. A few numbers were fitted for each set, and for the universe the place along the axis comes from the fitted curve.](figures/loop_law.png)

### Where the two signs meet

Write the law as $x'=1-kx^2$, so that $k$ carries the sign. Read it upside down, with $y=1/x$, and it becomes **[P]**

$$y'=k-y^2.$$

That is the textbook equation of the commonest kind of tipping point, seen close to its edge, and there $k$ is the distance to the edge. So the sign of our law and the distance to the edge are one number. The two halves of the programme meet at every such tipping point.

| | Before the edge, $k>0$ | On the edge, $k=0$ | Beyond it, $k<0$ |
| --- | --- | --- | --- |
| The law | UHL: there is something to settle on | Neither | The core of SIH: it runs off |
| Four readings give (section 6) | More than 4 | 4 | Less than 4 |
| Its pace | It returns at the rate $2\sqrt{k}$ | None | One round takes $\pi/\sqrt{-k}$ |

**The rescue window is a turn [Lean].** The programme has a formula for the time $t$ left beyond an edge, from three return rates:

$$\frac{r_m t}{2}=\arctan\frac{r_i}{r_m}+\arctan\frac{r_R}{r_m}.$$

Take the tangent of both sides. Two of the rates, measured in units of the third, add by the minus sign (`sih_adds`). So UHL, the core of SIH and the rescue window are one law: before the edge, beyond it, and the time the turn takes. That one may go beyond such an edge for a while and still come back, by how far and for how long, is [Ritchie's, Karabacak's and Sieber's, 2019](https://doi.org/10.1098/rspa.2018.0504), and for equal states before and after the formula is the border found by [Enache and others, 2025](https://doi.org/10.1063/5.0197940). What the programme adds is that three return rates are all one has to measure, and that the two states may differ.

![The eye sees it settle, the number says it will not. A full stock of fish with a fixed catch, for five catches. At 102% of what it can bear, the stock seems to come to rest near half. Its four readings already give less than 4.](figures/loop_edge.png)

**The number outlives the return rate.** Near an edge things come back ever more slowly. That is well known as *critical slowing down*, and living yeast has shown it. On the edge the return rate is zero, and beyond it there is none, because there is nothing to return to. The number from four readings has no such wall **[Lean]** (`edge_is_no_wall`). It goes straight through 4, and on the far side it says how long the fall will take. It needs no unit, no scale and no resting level.

**Tried in four models only [D].** Away from the edge the textbook equation is as a rule no longer exact. So we took four well-known models and wrote down five expectations before the first run, in `patterns/tipping.py`. Three held and two failed. The table gives the number at each stress, counted from the edge. One of the models, the fish, follows the textbook equation exactly at every stress, once the stock is counted from half full. So neither its row in the table nor its edge could come out wrong. They only check the tool, and the test is in the other three.

| Model | 20% before | 10% before | 5% before | On it | 5% beyond | 10% beyond |
| --- | --- | --- | --- | --- | --- | --- |
| Fish, with a fixed catch | 4.26 | 4.13 | 4.06 | 4.00 | 3.94 | 3.88 |
| Plants under grazing | 4.26 | 4.12 | 4.06 | 4.00 | 3.94 | 3.89 |
| Phosphorus in a lake | 4.26 | 4.18 | 4.11 | 4.00 | 3.87 | 3.73 |
| Salt in an ocean current | 4.25 | 4.11 | 4.05 | 4.00 | 3.96 | 3.92 |

- *Held.* The number was on the right side of 4 in all four models, at every stress we tried.
- *Held.* One set of four close together is easily fooled. At 10% before the edge, with every reading off by 1% of the push, it picked the wrong side in 33% to 40% of tries. Read three times further apart, in 2%.
- *Held.* At the same stress and with the same errors, twelve readings fitted together never picked the wrong side, in 1,600 tries. Nearer to the edge, and beyond it, we made no such tries.
- *Failed.* Saying where the edge is, from three stresses that stop 10% short of it. Three models came within 2.1%. The lake came 14% too late, and too late is the dangerous way to be wrong.
- *Failed.* Saying when half of the fall is done. At 5% beyond the edge, two models were right within 10%. The other two fell sooner: our times were 26% and 28% too long.

Our first two locked tests of tipping on something alive, in yeast and in water, are in section 7.

## 4. A theorem that floats

Each part of the library can be read as one noun with six verbs. The noun is a **cut**: a table $T$ of who meets what, which passes through a small record of $n$ numbers,

```math
T(x,y)=\sum_{k=1}^{n}a_k(x)\,b_k(y).
```

An eye cuts between lights and matches, an exam between pupils and marks, a moment between past and future. An observer *is* such a cut. The verbs are the lawful things one can do with it **[Lean]**.

| Verb | What happens to the size of the record | Theorem |
| --- | --- | --- |
| Turn it round | It stays the same | `Through.turn` |
| Look at a part | It never grows | `Through.part` |
| Chain two, one after the other | It never grows | `Through.chain` |
| Mix two | At most the sum | `Through.mix` |
| Join two side by side | At most the product | `Through.join` |
| Close it into a loop | The count of loops stops there | `floating` |

Every verb is lawful, so every sentence made of them is lawful too. That is what a closed proof buys: we may turn any sentence round and ask what it shows. Section 6 was found that way.

The main theorem, `floating`, says that six statements are one **[Lean]**:

1. A record of $n$ numbers explains everything that is seen.
2. Every window of $n+1$ rows and $n+1$ columns has determinant zero.
3. Among any $n+1$ columns there is an illusion: a mixture that nobody on the other side can notice.
4. Among any $n+1$ rows there is one too.
5. What was never measured follows from any $n$ rows and $n$ columns, unless their window has determinant zero.
6. However the cut is closed into a loop, the count of loops stops at $n$.

**None of them is the foundation.** Each proves the other five. The theorem stays up as an arch does, because its stones hold one another.

**Can a whole science float? Not quite.** Mathematics says what follows from what. It never says that any of it is so. Something has to be seen. But the anchor can be dropped at *any* face, wherever the world is easiest to reach, and then the other five become predictions. That is as far as a theory can float, and it is further than one might think.

**Time is a cut too [Lean].** Cut a history at "now". If only $n$ numbers cross from before to after, then every happening acts on them as one matrix, and a history is worked out by applying its matrices in order. The converse holds as well (`finite_now`). So nobody has to assume the matrices. They follow from *now is finite*, if what crosses is counted as in every cut here, by a sum of products.

### One number, and nobody's ruler

The table above counts with sums and products. Living things hand things on in no such tidy way. So ask the question without any ruler. Something $a$ is handed on through $b$, and $F(a,b)$ is what comes of it. All we may look at is which handovers *end alike*.

> One number crosses exactly when every small loop closes: if $a_1$ through $b_2$ ends like $a_2$ through $b_1$, and $a_2$ through $b_3$ ends like $a_3$ through $b_2$, then $a_1$ through $b_3$ ends like $a_3$ through $b_1$.

This is `one_number_iff_loops_close` **[Lean]**. It holds where every result can be reached from each side in exactly one way. What appears can be added, and nobody had to bring it along. It is fixed up to its zero and its unit (`currency_unique`), where a new unit means any relabelling that keeps sums. We call it the *currency*, because a price is a number of this kind. That it also lies on a line, like an ordinary number, takes an order without gaps. That part is classical and not in our library.

**The law picks its own ruler [Lean].** For UHL the currency is $\mathrm{artanh}$. No other measure without jumps adds under it, except the same one in another unit (`uhl_has_one_currency`). So nobody chooses how evidence is counted. The law does. It is also the height on the sea chart of section 2: Mercator spaced his parallels so that every steady course is straight, and a currency does the same for handovers.

![The small loop. Each grey line joins handovers that end alike. Start at the dot, go along a row, then along a grey line, and so on, six legs in all. Left: the Universal Hyperbolic Law brings you home. Middle: the same loop, with rows and columns spaced by artanh, its currency. Now every grey line is straight. Right: a rule that needs two numbers leaves a gap.](figures/loop_small.png)

**Heat found its currency first.** Count heat in joules, and one round of an ideal engine leaves something over. Count what it is worth, heat over temperature, and every loop that can be run backwards closes. The number that is born there is entropy. That has been in the textbooks since Clausius.

**A map and a number are the same kind of thing.** In section 1 a loop that leaves nothing means that there is a map. Here it means that there is a number. So not even our numbers have to come from outside. They are what closing loops give us. And what a small loop leaves over when it does not close is an old acquaintance too: geometers call it the curvature of a web. Section 7 shows why we needed all this.

## 5. The roof is the basement

Start with nothing but places, links between them, and the echo of each link. Walk the loops. Then **[Lean]** (`the_circle`):

1. What the loops say fixes the world, up to private names that nobody inside can notice.
2. Whatever the rules let the loops say is a world.
3. In each of these worlds a loop whose value is not zero, set against its echo, leaves a turn and nothing else.

These are the main links, read from the proofs themselves:

| | Theorem | What it says | Its proof uses |
| --- | --- | --- | --- |
| A | `web_rules_iff_quantum` | The worlds that obey the rules are exactly the webs of finite quantum records | 149 pieces, down to "a loop has no starting point" |
| B | `RecordWeb.unique` | Two webs of records whose loops say the same are the same, up to private names | 148 pieces |
| C | `same_world_iff_same_loops` | A world is what its loops say | B |
| D | `no_arrow_in_the_whole` | A loop and its echo have the same size | A |
| E | `reading_exp` | Size and angle are read by one law | Plain algebra |
| F | `whole_leaves_a_turn` | A closed whole leaves a turn | D, E |
| G | `what_a_loop_leaves` | What is left over is one number | E |
| H | `chances_leave_an_arrow` | What jumps by chance leaves an arrow | E |
| I | `WebRules.cut` | Between any two places of a lawful web there is a cut | A, and the noun of section 4 |
| J | `the_circle` | The three statements above | A to F |

So the rules give the list of all worlds. They do not say which one is ours. Already for one clock there are as many worlds as amounts of turning, and no rule picks one (`clock_worlds`, `rules_leave_the_values_open`).

**Why that matters.** Seen from inside, a theory can be complete in its form and never in its content. What a loop gives has to be asked of the world, and the strength of a force is something that loops give. The last question on the roof, *which world is this?*, is the first one in the basement: *go round, come back and look.*

## 6. Every rule is an instrument

A rule that always holds tells you nothing new. The moment it fails, the size of the failure measures something. So each rule of the programme can be turned into a meter.

| What you measure | What it tells you | Theorem | Tried on |
| --- | --- | --- | --- |
| Four readings, equally many ticks apart | Whether a thing turns, can settle or stands on the edge, how fast, and towards what | `four_shadows`, `what_four_shadows_say` | A sundial, yeast, people, the universe |
| Which handovers end alike | Whether one number crosses, and in which currency | `one_number_iff_loops_close` | Yeast at the edge, after the fact |
| How often each loop runs one way and the other | How hard something is driven, and after how many steps you know which way the film runs | `chances_leave_an_arrow`, `balance_iff_every_loop` | Bach, rock, written English |
| A table of who meets what | How many hidden numbers pass. After that, the rest of the table before anyone measures it | `floating`, `clean_share` | 48 qubits. In 25 of them more passed than one closed qubit allows |
| How alike a thing is to itself now, one step later and two steps later | Whether something feeds it. If the middle likeness, squared, is more than the product of the other two, something does. Things that coast, like a pendulum, are a known exception | `balance_iff_three_readings`, `loops_iff_readings` | Made-up networks only, 25 of 25 |
| How fast a swing dies and how fast it turns | How much evidence each step brings, for a hand that goes by chance round a ring with a known number of places, all alike. In balance nothing turns | `balance_never_turns`, `clock_pays` | Not yet tried on real clocks |
| How fast a thing nears its ceiling | How long the same law takes to go round when its sign is changed | `edge_two_pi` | Proved only |
| Whether two ways between the same places agree | Whether an outside view can exist at all. If they disagree, the misfit is what there is to learn | `outside_view_iff` | Qubits, and the rock songs below |

The first one is the simplest. Take four readings $a,b,c,d$ of anything, with equally many ticks of your own clock from each to the next, and work out

$$N=\frac{(a-c)(b-d)}{(a-b)(c-d)}.$$

Suppose that the thing carries two numbers from one moment to the next, mixes them with the same weights at every step, and shows us their ratio. Then $N$ is the same for every set of four with the same gap. No unit and no scale can change it, nor any lens that only mixes the two numbers once more **[Lean]**. Between 0 and 4 the thing turns. Above 4 there is something to settle on, and the same four readings say where. But a thing already pushed past its point of no return also reads above 4, though it runs off. At 4 the thing stands on the edge. Growth with a doomsday, such as $A/(D-t)$, gives exactly 4 (`doomsday_is_the_edge`). That one number read from data can tell in which way a rest is about to end was shown by [Grziwotz and others in 2023](https://doi.org/10.1126/sciadv.abq4558).

## 7. Out in the world [D]

We wrote down what we expected in `patterns/SHADOWS.md`, then worked out the numbers. Of some we knew part of the answer beforehand, and the file says of which.

| Test | We expected | We found | Verdict |
| --- | --- | --- | --- |
| A sundial in a photo | One turn in 23 to 25 hours | One turn in 23.4 ± 0.4 hours, from 33 marks | **Passed** |
| Yeast in a bottle, 1913 | The ceiling within 5%, from the first four readings | 24% off. All nine later sets with the same gap come within 4% | **Failed** |
| People on Earth | $N$ at or below 4 until 1960, then above, with a ceiling of 9 to 13 billion | Before 1960 on both sides of 4. Since 1950 ceilings of 8.8 to 10.2 billion, but short gaps disagree | **Half** |
| People in the United States | Sets of four disagree, so no ceiling can be trusted | They give 3.0 to 7.5, and ceilings from 120 to 6,750 million | **Passed** |
| The expanding universe | It settles, at 50 to 60 km/s per megaparsec | It settles, at 56 | **Passed** |
| Bach, played backwards | You know after fewer than 15 chord changes | After 8, on average | **Passed** |
| Rock, played backwards | Not before 100 | After 38 | **Failed** |

**Why these passed and those did not.** Four readings ask one thing: does this carry exactly *two* numbers from one moment to the next, mixed in the same way at every step, and show us their ratio? The turning sky does. Yeast in a closed bottle does, once it has settled in: its very first reading is off, and readings only two hours apart tell too little, with ceilings from −9 to 1,314 instead of 662. In the textbooks' account a universe with matter and a steady push does, if its space shows no bend of its own. A nation does not. Births and journeys hang on much more than the number of people, so different sets of four disagree. That is no fault of the tool. It is a count, and here it says *more than two*, or a step that changes. This is why wave top 3 below matters most for what we cannot yet foretell.

**The miss that taught the most.** We expected rock music to sound nearly the same backwards. By the size of its steps it does: you would need about 1,764 chord changes to be 99% sure. But follow the chords round a loop and a direction shows, though luck is not ruled out (section 10).

![Rock's arrow seems to be in the loops. How often each change was counted in 99 well-known rock songs: 302 × 260 × 1,162 one way round and 144 × 72 × 1,052 the other way, so 8.4 to 1.](figures/loop_rock.png)

That steps can hide what loops show is now a theorem. A network can look the same both ways to anyone who counts how often each size of step is made, and still have a loop that is eight times likelier one way round (`steps_hide_what_loops_show`). A second theorem says that such an arrow cannot hide for good. If every jump is possible and the network is at rest, there is always *some* number one could read off it, at three moments one step apart, that gives it away (`loops_iff_readings`).

**Memory has a direction there too.** Take a network with fixed chances, none of them zero. It has a balance in which every note tells as much of what will be as of what was, exactly if no loop runs more one way round than the other **[Lean]** (`notes_tell_both_ways_iff_every_loop`). We remember yesterday and not tomorrow. So if the world around us can be told as such a network, either something is left over round one of its loops, or it began out of balance and has not yet come to rest.

### Yeast at the edge: our first test of tipping on something alive

Every day a small part of a yeast population goes into fresh food, and the rest is thrown away. If the part is too small, the population dies out. In 2012 Dai and others did this at eight dilutions for seven days, and they made every reading public. Each night is a cut. Our bet was that one number crosses it, the number of cells.

We wrote down eight predictions with odds, wrote the program that judges them, and locked both. Only then did we open the files. `patterns/YEAST.md` holds all of it.

| We expected | Our odds | We found | Verdict |
| --- | --- | --- | --- |
| One curve serves every dilution | 3 in 4 | It misses 22% more than a curve for each. The limit was 15% | **Failed** |
| The edge, foretold from dilutions up to 1,000 | 3 in 5 | Foretold at 2,429. The data put it between 1,400 and 1,600 | **Failed** |
| The day on which each population falls | 1 in 2 | None had fallen to a tenth of the highest density, our limit, when the experiment ended. At the last dilution 8 of 55 were below a fifth | Not tested |
| The rescue window, within 50% | 1 in 2 | No dilution lies clearly beyond the edge | Not tested |
| $N$ above 4 before the edge, below 4 beyond it | 3 in 4 | It sinks from 52 to 4.07. The judge had put the last dilution beyond the edge | **Failed** |
| Trembling and returning give one rate | 1 in 2 | At none of the eight dilutions | **Failed** |
| A salt shock leaves no mark | 3 in 5 | Off by +6%, +12% and −56% at three dilutions: no common direction | **Passed**, weakly |
| Nothing but the number of cells crosses | 2 in 5 | 2.5 errors from zero. The limit was 3 | **Passed**, by its rule only |

By our own odds three or four of the six should have passed. Two did. A coin would have done better than we did.

The rest of this section was worked out after the verdict, with the data open. It gives leads, not evidence.

**We had brought a ruler.** To compare a crowded population with a thin one, we counted cells. But a cell from a crowded day does less the next morning than a cell from a thin one. Let the data choose the currency, and a cell that comes from density 0.1 is worth 2.3 times one that comes from density 1. In that currency one curve nearly serves. Among the four dilutions that ran side by side it misses 2% more than separate curves do, where counting cells misses 13% more. Over all eight, with a currency of one constant, it still misses 12 to 13% more, where counting misses 22%. So one number may cross, or nearly. It is not the one we had counted.

![Equal numbers are not equal samples. Left: how many times a sample multiplied in a day. Cells from another culture, on the first day, did far less than equally many cells later. Right: what a cell is worth, by how crowded it was the day before. The grey band holds 80% of redrawn data.](figures/loop_worth.png)

The first day says it louder. Its samples came from another culture, and equal numbers of cells multiplied 2 to 24 times less than on later days. We do not know how those cells had been kept or how long that day lasted.

**Fewer and later are the same thing.** Perhaps cells from a crowded day wake later. We have not tested that. But it would not need a second number. A sample that wakes later and a sample that started smaller give the same tomorrow, and then, from inside, they are the same sample.

**The safe side flatters [Lean].** Suppose that one number crosses, and that crowding lowers the worth of each cell but never of the whole population. Then an edge foretold from the safe side by counting always comes out too late (`forecast_from_the_safe_side`). Too late is the dangerous way to be wrong. The currency removes about half of the error with one constant, and about two thirds with a free line. The rest is open. A straight line through the number from four readings errs the other way, too early, and one case does not make that a rule.

**The number held where the count did not.** Fitted to many pairs of days, with a shift allowed for each day, $N$ comes down from 36 to $3.97\pm0.05$. That is 4 within its error. So the last dilution lies at the edge or close to it, and on which side is too close to call. The number needs no ruler, because it compares a population only with itself. Counted in cells or in worth of the simplest kind, it is the same (`worth_keeps_four`) **[Lean]**. This does not favour our account. At the edge of any tipping point of this kind the number has to be 4, and that populations slow down there is what the authors of the data had found.

![The number sinks to 4 as the edge comes near. Left: the number at each dilution, with its error. Right: the edge, foretold from dilutions up to 1,000, with the range of 80% of redrawn data. The grey strip runs from the last dilution at which populations lasted to one at which most collapsed in a later experiment.](figures/loop_sink.png)

**What it taught us.** We had made two populations agree on a count that neither of them had made. From inside, two samples are equal if nothing that follows can tell them apart. There is no other equality. That sentence led to the theorem in section 4.

### Living water: the second test

Cyanobacteria live on light, and they shade one another. In 2012 Veraart and others gave them a little more light every day until the crowd fell, and thinned it now and then. We locked six predictions, with odds, and then opened the data once. **None passed.** Two failed outright. Four could not be judged by the locked rule, because the record stops as the fall begins. By their plain words three of these fail too, and one stays open. `patterns/CYANO.md` holds all of it.

**We had taken a reading for the thing.** What is measured is the light that comes through the water. We took it for the size of the crowd. But take a well-mixed crowd in pumped water, held back only by the light it shares. If no cell earns less than nothing, it comes back from a thinning no faster than the pump thins it **[Lean]** (`no_return_faster_than_the_pump`). The dimming of the light came back 4.5 and 1.9 times as fast in the two vessels, and five to six times by a later reckoning. So it was not such a crowd alone that we read. More than one number seems to cross here, and one of them is quick.

**A law that knows only an edge came close.** It is told nothing of water, light or cells. Asked every evening, it named the day of the fall to within a day, seven days ahead in one vessel and three in the other. That day is our own estimate, less than a day past the end of the record. And we saw all this only after the verdict, with the list of thinnings put right by hand, so it is a lead and no pass. In made-up vessels where our account holds, this law is right in both about six times in ten, so luck may have helped. But there is a reason why so little can be enough. Near an edge one way back gets slow. If all the others stay quick, they are as good as over before the slow one has moved much **[Lean]** (`near_an_edge_one_number_is_enough`). So far from an edge many numbers count, and near it one. That is known to those who study such edges. [Grziwotz and others](https://doi.org/10.1126/sciadv.abq4558) had read a number of the same kind on cyanobacteria before us, under dilution and light stress. `THE_ONE_LAW.md`, section 10, has the picture.

**The far side still waits for a locked test on anything alive:** the number below 4, the fall, and the rescue window. The yeast experiment stops at the edge, and this one as the fall begins. In November 2026 the programme had already held its rescue window against the same yeast data, and the result was mixed: the shape held, the timing did not. That record is not public yet.

## 8. The library as land

![Each dot is a proved fact or a definition. Each line says that one uses the other.](figures/loop_land.png)

We let Lean list what every proof uses, small steps included. Before this question was asked, the work was an archipelago: 45 pieces, with 234 of 442 facts in the largest. Two ideas turned out to be the bridges. Every part of the work is a *cut*, and every law in it is something that a *loop leaves over*. Now 1,020 of 1,110 facts lie on one mainland. The other 90 are short facts whose proofs need little or nothing of the rest.

**The basement** is one idea: a loop has no starting point. 129 facts rest directly or indirectly on the plain notion of linked places. **The roof** is what can be said when you are home again. Two theorems share the top floor, the thirteenth: `one_law_everywhere` and `the_clock`. `THE_ONE_LAW.md` takes the flesh off this land and shows the 408 facts that its skeleton stands on.

## 9. The wave tops

Seen from far out, five crests are worth closing in on.

1. **The law of two numbers.** Closed. UHL and the one-number core of SIH are one law with two signs, and they meet where things tip. On living yeast the number came down to about 4 near the edge, though the prediction we had locked about it failed, and so did our forecast of the edge (section 7). A second test, on living water, passed none of its six predictions, and its record stops as the fall begins. So the far side is still open. Our bets **[H]** are that $N$ lies below 4 there, and that near an edge any law that knows only an edge will name the day. Next: count the cells and read the light, side by side. Public data from a study of 2015 may allow it.
2. **The arrow lives in loops.** Proved for networks at rest with every jump possible, and hinted at by one table of rock songs. Next: count those songs one by one. Then look wherever steps look fair and loops might not be, such as markets and weather.
3. **How many numbers does a thing carry?** The size of the cut is now one tool for every table. It has worked on qubits, pupils' marks and the colours of atoms. For one number, the question can now be asked without any ruler (section 4). In yeast the answer was: perhaps one, or nearly, and not the one we had counted. Next: language, weather, minds.
4. **Gravity.** No space has to go in first, and no $2\pi$ (section 3). Say how steps differ a little from place to place. There is exactly one way to carry directions along that keeps every interval and leaves no gap at any small loop, so the steps alone fix what every small loop leaves. Draw a small ball round yourself. Two rulers read its edge: a count of doubt, and echoes. They can agree for everyone who moves, with every small empty ball as unsure as its room allows, exactly where Einstein's equation holds. And if it holds everywhere, nothing comes from nothing **[Lean]** (`at_rest_iff`, `gravity_from_steps`). This is told to first order, beside a world at rest, with no remainder term (no $\Lambda$), and the two-way statement is [Jacobson's, of 2015](https://arxiv.org/abs/1505.04753). Three bets are left: there is one light for all, nothing can be won from what is empty, and near enough every place is almost empty, with four counts to name the places nearby. The second has the form of the law. The way from the three to Einstein's equation is partly on paper, and `THE_ONE_LAW.md`, section 9, names the joints. And the rules leave the values of loops open. As we read it, the constants are among them, so thinking alone will not give them.
5. **Why the quantum?** Closed for finite records: the rules and quantum theory are the same worlds. Three of the four rules have since turned out to be one law, *nothing is ever less than nothing, however many alike travellers go* (`THE_ONE_LAW.md`). Whether it is true of our world is for nature to say.

## 10. What is old, what fell, what could be wrong

**Old.** The six faces are textbook linear algebra, going back to Sylvester and Kronecker. The number from four readings is the geometers' cross-ratio, and Laguerre tied it to angles in 1853. Others had read angles of turn from pictures by an unknown camera ([Jiang and others, 2002](https://doi.org/10.1007/3-540-47969-4_36)) and compared simpler ways to fit a growth curve with a ceiling with least squares ([Oliver, 1964](https://doi.org/10.2307/2985696)). Adding evidence by logarithms is Bayes. That fair networks are fair in every loop is Kolmogorov's. That a network is in balance exactly if no reading of it betrays an arrow in its likeness over time is close to [Chen Yong, 2009](https://xbna.pku.edu.cn/CN/Y2009/V45/I1/11). Inequalities that force a table to be symmetric go back at least to [Fong and Istratescu, 1979](https://doi.org/10.1090/S0002-9939-1979-0534398-X). That closed ways measure forces is how physics has worked since Weyl. That melodies have a direction was known. So were the equation of a tipping point, its three solutions, the time it takes to pass, and the slowing down before it. So was one number, read from data, that tells in which way a rest is about to end. That closing loops make a number goes back to Thomsen and Blaschke in geometry, and to Debreu, Luce and Tukey in the theory of measurement. Others have put related results into Lean.

**What may be ours.** The way these fit together, the proofs checked by machine, and the tests. We have not found the four-reading number used on a sundial's marks or on growth data, though close methods exist for both. We have not found the inequality of three readings stated, but its proof is short and close relatives are known. Our search was limited.

**What fell.**

- *Four readings are enough for yeast.* Not if one of them is the very first, or if they lie only two hours apart.
- *Readings before the edge always say where it is.* Not in the lake, which hides it until late.
- *One number crosses a yeast's night, and it is the number of cells.* Perhaps one does, or nearly, and it is not that one.
- *The edge can be foretold from the safe side by counting.* We foretold 2,429, and it lies near 1,600.
- *The light through the water is the crowd.* Its dimming came back two to six times too fast for that.
- *Trembling gives the rate of return.* In yeast it gave the lasting differences between the wells.
- *Rock sounds the same backwards.* By the sizes of its steps it nearly does. Its loops seem to say otherwise.
- *An arrow shows in whatever one reads.* It does not. Some reading always shows it, and another can miss it altogether.
- *No run is the first.* As a claim about all quantum computers it failed our own blind test on 16 December. `ONE_LOOP.md` has the result.

**What could be wrong.**

- **The universe test is no evidence for this account.** The law there is a textbook equation, and we only recognised it. If one fixed factor is left free, the steady push is just 2.2 standard errors above zero.
- **One set of four is not enough.** On the sundial, four marks an hour apart give anything from 13 to 21 degrees an hour instead of 15. Only all the marks together give the clean number.
- **Tipping was tried in models, in one yeast and in two vessels of cyanobacteria, and there only up to the edge.** There are other kinds of tipping points, and things with many parts, for which one number may not be enough.
- **The currency of yeast was found after looking.** It is a lead. A meter that reads crowded wells too high would leave the same trace.
- **Music counts are not separate tosses.** A song repeats its loop. If each song counts about once, luck alone reaches the result for rock in 30% of cases.
- **Why our arrow points as it does** is not explained. The theorems say where an arrow can live. They do not say why the beginning was special.
- **Lean checks proofs, not words.** Whether a definition says what its English says is for a reader to judge. For a quantum record, sizes are amplitudes and chances are their squares, so there evidence counts twice.

## 11. Check it yourself

The numbers of section 7: `python shadows.py` in the folder `patterns/`, with numpy and scipy. Those on tipping in section 3: `python tipping.py`. Yeast at the edge: `python yeast_test.py` for the verdict and `python yeast_why.py` for the reasons, each followed by the folder with the unzipped data (rename the salt files first, see `patterns/YEAST.md`). Living water: `python cyano_test.py` and `python cyano_why.py`, each followed by the file from DANS. The proofs: `lake build` and then `lake env lean Audit.lean` in the folder `formal/`. Expect 810 named theorems, each resting on no more than the three standard axioms. With the smaller steps inside their proofs the library holds 1,110 facts, and those are what section 8 counts.

| In this paper | Theorem, in `Cut.lean`, `Shadow.lean`, `Islands.lean`, `Leftover.lean`, `Currency.lean`, `Water.lean`, `Outside.lean`, `Balls.lean`, `Bets.lean`, `Empty.lean`, `Everyday.lean`, `Asking.lean`, `Stage.lean` or `InsideKernel.lean` |
| --- | --- |
| One number | `what_a_loop_leaves`, `only_a_turn`, `only_an_arrow`, `part_of_the_leftover`, `nothing_is_no_arrow_and_no_turn`, `no_arrow_iff_units` |
| Nothing left over | `outside_view_iff`, `outside_is_a_choice`, `one_table_one_view` |
| The whole | `no_arrow_in_the_whole`, `whole_leaves_a_turn`, `whole_only_turns`, `shadows_show_the_loop` |
| The part | `part_twist`, `twist_is_evidence`, `no_start_iff_unsure` |
| How many answers it takes | `two_answers_leave_nothing`, `three_answers_leave_a_turn` |
| The Möbius loop | `twist_obstructs`, `mobius_leaves_half_a_turn` |
| One law, two signs | `reading_mul`, `reading_of_evidence`, `reading_of_turn`, `evidence_adds`, `uhl_adds`, `sih_adds`, `quarter_turn`, `adding_is_growing` |
| Where the two signs meet | `sign_from_shadows`, `same_law_upside_down` (for the two pure signs), `doomsday_is_the_edge`, `sih_adds`, `edge_two_pi` |
| Memory has a direction | `balance_iff_notes_tell_both_ways`, `notes_tell_both_ways_iff_every_loop` |
| Four readings | `four_shadows`, `ceiling_iff`, `what_four_shadows_say`, `sign_from_shadows`, `sunset`, `expansion_obeys_the_law` |
| The floating theorem | `floating`, `foretold`, `seen_and_illusions`, `through_iff_rank` |
| Now is finite | `finite_now` |
| One number, and nobody's ruler | `one_number_closes`, `loops_make_a_number`, `one_number_iff_loops_close`, `currency_unique`, `uhl_closes`, `uhl_has_one_currency` |
| Yeast at the edge | `worth_keeps_four`, `forecast_from_the_safe_side`, `edge_is_no_wall` |
| Living water | `no_return_faster_than_the_pump`, `no_fall_faster_than_the_pump`, `near_an_edge_one_number_is_enough` |
| Half way round the loop | `half_a_round_swaps`, `inward_iff_two_pi`, `half_a_round_inverts`, `road_of_the_ball` |
| Speed is such a reading too | `speed_is_evidence`, `light_is_sure` |
| What is empty gives nothing | `empty_gives_nothing`, `doubt_sits_on_the_edge` |
| Gravity | `steps_tell_turns`, `same_room`, `one_price`, `two_rulers_agree_iff`, `empty_iff_balance`, `at_rest_iff`, `gravity_from_steps` |
| Every part is a cut | `WebRules.cut`, `gravity_cut`, `diary_cut`, `scale_cut`, `definite_iff_cut_one` |
| The circle | `same_world_iff_same_loops`, `the_circle`, `clock_worlds`, `rules_leave_the_values_open` |
| Arrows in networks | `balance_iff_every_loop`, `steps_hide_what_loops_show`, `balance_iff_three_readings`, `loops_iff_readings`, `clock_pays` |

## Sources

**Data.** Sundial: [photo by TwoWings](https://commons.wikimedia.org/wiki/File:1913_sundial.jpg), Tea Museum, Munnar. Yeast: [Carlson, 1913](https://math.arizona.edu/~dsl/byeast.htm). People: [world](https://en.wikipedia.org/wiki/Estimates_of_historical_world_population) and [United States](https://en.wikipedia.org/wiki/Demographic_history_of_the_United_States). Expansion: [35 rates from the ages of old galaxies](https://arxiv.org/html/2505.18226). The 32 that are also in [a second list](https://arxiv.org/html/2506.12709) agree. Bach: [Tymoczko, 2003](https://dmitri.mycpanel.princeton.edu/files/publications/tonaltheories.pdf). Rock: [de Clercq and Temperley, 2011](https://rockcorpus.midside.com/2011_paper.html), CC BY 4.0. English: [Norvig](https://www.norvig.com/mayzner.html).

**Ideas.** Weyl, Einstein and London: [Straumann, 2005](https://arxiv.org/abs/hep-ph/0509116). The arrow in melodies: [González-Espinoza and others, 2020](https://doi.org/10.1103/PhysRevResearch.2.033166). Slowing down before a tipping point: [Scheffer and others, 2009](https://doi.org/10.1038/nature08227), and in yeast [Dai and others, 2012](https://doi.org/10.1126/science.1219805), with [public data](https://doi.org/10.5061/dryad.p2481134). The later yeast experiment: [Dai and others, 2013](https://doi.org/10.1038/nature12071). Cyanobacteria: [Veraart and others, 2012](https://doi.org/10.1038/nature10723), with [public data](https://doi.org/10.17026/dans-ztg-93aw). One number that tells how a rest ends, read on cyanobacteria among other records: [Grziwotz and others, 2023](https://doi.org/10.1126/sciadv.abq4558). We found these papers through PubMed. Numbers from closing loops: [Debreu, 1960, reprinted](https://www.cambridge.org/core/books/mathematical-economics/topological-methods-in-cardinal-utility-theory/E7246949C0CF2760203E319B7A7AC2F4), [a short history](https://en.wikipedia.org/wiki/Theory_of_conjoint_measurement), and [related results in Lean](https://arxiv.org/abs/2606.08902). The models: grazing after May, 1977, the lake after Carpenter, Ludwig and Brock, 1999, the ocean after Stommel, 1961.

Prepared with assistance from Claude and other AI systems. The author is responsible for final review.
