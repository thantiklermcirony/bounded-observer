# What a world can know of itself

**The observer in the theorem**  
Bounded Observer programme · 24 December 2026 · Working essay for discussion

[Guide](README.md) · [What Lean proves](Observer/README.md) · [Try six questions](Demo/index.html) · [Human evidence](Reports/README.md)

Imagine the last line turns green. Every deduction we meant to make has passed the proof checker. You tell a friend who has worked beside you for years. You feel relief. Your friend feels a loss. The work you did together was one of the things they most looked forward to.

What would our completed theory have to contain to make sense of that difference?

It would have to contain the physical events on the screen. It would have to account for the years during which each of you came to care about those events. It would need some way to represent a very curious fact. **Something that will now never happen, another year working together on this problem, can matter intensely right now.** A present expectation can change. The future need send no signal back in time.

We can ask whether a model explains the change, whether we can tell which person it describes, and whether understanding the change tells us what it felt like to either of you. Three different questions arise at the very moment we imagined the work finished.

## What would we call it?

I would keep **The Bounded Observer** as the name of the programme and reserve **Bounded Observer Closure Theorem** for a proposed final mathematical statement. The name is a working title. It earns its last word only with a precise statement and proof.

A theory of everything in physics usually refers to a unified account of fundamental interactions. Our question adds a requirement. The world described by the equations must be able to supply the people or devices, reference standards, finite memories and procedures by which evidence about those very equations is obtained. We should even be able to put a physical copy of the theory into the world it describes and ask what happens when someone reads it.

There are strong intellectual precedents. [Embedded agency](https://arxiv.org/abs/1902.09469) studies an agent that is part of its environment. [Computational mechanics](https://arxiv.org/abs/cond-mat/9907176) and [predictive representations](https://proceedings.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf) ask what information from the past supports predictions. [Perry](https://www.uvm.edu/~lderosse/courses/lang/Perry%281979%29.pdf) examines the significance of knowing that a particular person is oneself. [Srednicki and Hartle](https://arxiv.org/abs/0906.0042) raise a related question in cosmology about identifying our observations when the same evidence can occur in multiple places. These ideas have different aims. The proposed theorem would have to show, in one explicit physical model, how they can fit together.

## Where is the “I” in the equations?

Take a map of a whole town. It shows every building, road and person. I want to get to the hospital. You can give me the entire map and still leave me unable to start. I need to connect one of the marks on that map to the body whose feet I can move.

A sufficiently detailed map can even show the physical process by which I find my location. My eyes catch the name of a shop, I turn around, I recognize a crossing. Now my uncertainty changes. The map itself has become part of the physics of getting there.

There is a modest [mathematical result](Location/README.md) underneath this example. If two situations give me the same public description, adding any amount of text calculated solely from that description still leaves them alike. If a later decision must differ, some further distinction must be available somewhere. It could be the view from a window, an address, a sensation or a memory. If every possible action and observation of interest is the same from the two positions, I need no such distinction for that task.

The observer enters the model in three ways.

* **A role.** Something can receive a signal, retain a distinction, act and be corrected.
* **A particular physical life.** This is the body with that history and those available actions. Many systems may play the same abstract role.
* **A subject.** There is something it feels like to be this person here and now. We take human experience seriously as a starting fact of our inquiry. The first two descriptions by themselves give no criterion for deciding which other systems feel.

This lets us place a point of view inside the universe without placing the universe's centre in any one person. It also leaves the question of what persons ultimately are open. The difference between a mathematical description and an instance of it, by itself, settles neither physicalism nor dualism. A proof could characterize all the relevant relations and still leave philosophers disagreeing about what instantiates them.

## A present made from a past

Your idea of a compressed past becomes precise when we specify what the compression has to preserve. Take two histories. Run every permitted sequence of questions or interventions in the model. If every resulting observation agrees, the model can put those histories in one class. If even one differs, a model promising exact answers must keep them distinguishable.

For our deterministic system the [memory theorem](Observer/README.md) says exactly how many labels are necessary and sufficient. Among histories sharing the same public reading, count the distinct ways the future could respond to the permitted questions. Use the largest such count. A single present state need only carry enough information to pick the right response pattern at its reading. We do not require a stored film of the past or a literal simulation of all futures.

This definition has a human consequence worth considering. A memory of a friend can make no difference to anything I do at my desk today. Ask whether I would move cities to work with them again and it may become decisive. A measurement programme can erase a distinction simply by never asking a question to which it matters. **The experimenter is bounded too.**

In the [interactive example](Demo/index.html), there are 32 possible patterns before we ask anything. Hearing one yes leaves 16. Six carefully chosen yes-or-no questions always recover the original five signs. Five questions cannot guarantee it. The same signs yield either five or sixteen independent linear directions depending on what the instrument reports. That is an exact result for a toy rule.

A human might represent a history, a current condition, possible futures, their likelihoods, and how deeply each matters. Those are useful things to ask about. Counting those phrases gives no dimensional lower bound. A past held in memory and a future held in anticipation both have physical effects in the present. A time-varying state need not acquire a new spatial coordinate to do either.

## What emotional depth might add

Consider two people who agree that a plan has a 70% chance of success. One wants the result. The other wants the collaboration to continue, whatever the result. A new piece of information can move their probability estimates together and their feelings in opposite directions.

A good test separates **what I think will happen**, **what it means to me**, **whose future I think it is**, and **how far I can revise my view**. If our model predicts all four with a single quantity, we should challenge it with cases where they come apart. In particular, confidence and caring can change separately. A nearly certain loss can hurt. An uncertain result can leave someone indifferent.

The [reanalysis of 50 people's reports](Reports/README.md) finds that the order of past ratings helps forecast later ones. On the same archive people also tended to rate their happiness higher when zero meant escaping a loss than when zero meant missing a gain. The evidence gives a reason to study the alternatives represented by the person. A task with one slider cannot decide which feelings were present or whether alternatives caused the difference.

One hypothesis worth pursuing is that caring affects what a person pays to preserve. Two people may remember the same fact equally well when recall is free. Give them limited time to protect one of several memories, or a chance to correct one of several mistaken predictions. Whose future they believe is at stake might predict which record they save. The result could also come from habit, reward, social pressure or the effort required. The experiment must vary these competing explanations independently. This hypothesis gives emotion a possible causal role and a way to be wrong.

## The theory becomes an event

Suppose a theory says I am likely to stop trying. I read it and ask a friend for help. I continue. A worthwhile theory should represent the version in which I read that forecast and the version in which I did not. Publishing the prediction has changed the experiment. This problem is studied in [performative prediction](https://proceedings.mlr.press/v119/perdomo20a.html).

There is an elementary limit even in a world with a completely known deterministic rule. Give a machine a yes-or-no prediction of what it will do. Its instruction is to do the opposite. We know exactly what follows either announcement. No announcement can both be read and come true. [Lean checks that argument](Observer/README.md). A switch can do this, so the argument supplies no evidence for free will or consciousness. It shows why the ability to tell every agent their own future correctly is a poor definition of a complete law.

## What would still be left?

There is an old name for one possible remainder, the [explanatory gap](https://onlinelibrary.wiley.com/doi/10.1111/j.1468-0114.1983.tb00207.x). Why should these physical and functional processes feel like anything, and why like this? A proof predicting the sentence “I feel relieved” takes us part of the way. We still need to say what connects the prediction to the experience it reports.

The [identification theorem](Observer/README.md) draws a precise boundary. If two proposed explanations assign different experiences while agreeing on every observation permitted by a test, that test cannot choose between them. This is a conditional statement. It supplies no evidence that such a pair of people exists. The way forward is to give each account a chance to say what observation would change our minds. If they agree about every possible measurement, their remaining difference may be a question of interpretation.

A second remainder concerns value. Suppose a theory explained every step by which you came to love someone. That achievement would give us a remarkable history of your concern for them. To conclude what you ought to do for them tomorrow, we would still have to say what counts as a good reason. A model can map beliefs, test their factual implications and describe how commitments change. It cannot select an ethical standard from a list of physical measurements without a premise about what matters.

I would leave the last page of the project with a question we could actually live with. **When a person learns something true about themselves, what can they do with that knowledge that they could not do before?** It makes room for curiosity, for caring, and for the possibility that a scientific explanation becomes one of the things that changes a life.

[What would count as closure](README.md) · [Proposed human test](Reports/README.md) · [Verification](Checks.md)
