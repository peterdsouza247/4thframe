# Every Frame Counts: The Illusion of Speed

## Chapter 12 — Permission to Crash

Peter Brendan

*Sample chapter for editorial review. The racing situations and engineering model are illustrative. Documented development accounts and published mechanics are identified in the notes. The model is not a reconstruction of Criterion's source code.*

The wall beside the other car is suddenly useful.

In the imagined race we are about to examine, there is room to pass. There is also room to move a little closer, make contact and leave the rival with rather less road than they wanted. A decision that would ruin a clean race can become the point of a different kind of racing game.

Burnout 3: Takedown makes that invitation explicit. Its rules reward taking rivals out, and its crashes can leave the player with another action to attempt through Aftertouch. Even a wreck can remain part of the contest.[1]

I played Burnout 3 with my brother. It belongs among the racing games I have enjoyed most, alongside Gran Turismo 3, Need for Speed: Most Wanted and Carbon. Those games give me several reasons to be interested in virtual cars. They also make a useful test for an engineer's explanation of enjoyment. A detailed account of tyres can tell us a great deal about a car and still leave most of an evening's entertainment unexplained.

With Burnout, the question reaches past how a car turns. What has to happen for a crash to become something a player wants to cause, understands when it happens and remains interested in afterwards?

The answer involves the rules, the physical model, the picture, the sound and the route back into control. A spectacular crumpled car is one part of a larger decision.

### An invitation to misbehave

In February 2004, before Burnout 3's release, Criterion's Alex Ward described the move towards more aggressive racing in an interview with GameSpot. Online play helped inform the direction: the team expected players to interfere with one another and wanted offline play to prepare them for that behaviour. Ward described rewarding attacks on rivals with boost and points.[2]

It is a useful development account because it identifies a relationship between expected player behaviour and the rules that would support it. The collision was becoming an activity to design around.

Consider the decision beside our imaginary wall. The driver needs to weigh a possible takedown against losing speed, missing the next corner or becoming the wreck themselves. If successful contact helps earn the resources for another burst of speed, proximity to an opponent acquires an additional attraction. Passing is still useful, but so is examining the opportunity immediately alongside you.

That creates a different engineering assignment from simply allowing two cars to bounce apart. The software has to support a result the player can learn to seek. A slight touch, a damaging shove and an opponent's eventual wreck may belong to the same physical episode, yet carry different meanings in the rules.

An enjoyable interpretation needs enough consistency for the player to form expectations. Surprise can enrich a crash. Unexplained outcomes can make the action feel arbitrary.

There is also a distinction among event types. Winning an ordinary race, pursuing takedowns in Road Rage and arranging destruction in a Crash event ask different things of the player. The game's manual presents these as different activities.[1] A piece of driving that helps one objective need not be the best choice for another.

For the rest of this chapter, imagine a race in which contact is one means of improving your situation. That keeps the problem small enough to examine without quietly borrowing a scoring rule from another mode.

### Before the sparks, a question about space

At the most basic level, a collision system must establish whether relevant shapes have met.

The shapes used for this purpose need not reproduce every contour of the visible car. A computational representation can simplify the body while an artist gives the player the detailed bonnet, doors and wheels. The relationship still needs to be convincing at the points where contact matters.

As a public example of the general engineering, Box2D's documentation separates bodies, collision shapes, contacts and events that an application can respond to. Box2D is a two-dimensional engine; its vocabulary is useful here as an accessible illustration, not an assertion that Burnout used it.[3]

We can build our own small conceptual model. One car approaches another near a barrier. The system first identifies objects close enough to be worth considering, then examines the relevant geometry more closely. If contact occurs, the game needs enough information to decide what movement and gameplay consequences follow.

Those are distinct questions. A collision detector can report touching shapes without knowing whether the event deserves a takedown, a penalty or no special recognition. Equally, a scoring rule cannot repair a contact the physical representation failed to detect.

The visible car gives the player an expectation of where its edges are. If the effective collision shape reaches much further, a near miss may become an inexplicable crash. If it falls far inside the bodywork, two cars may appear to occupy the same space. The precise compromise depends on the intended game, but the player needs a dependable relationship between the picture and its consequences.

This is where a seemingly minor discrepancy becomes a design problem. The closer the game encourages you to drive, the more often you test its interpretation of the edge.

### The crash between the pictures

A fast-moving object can cross a considerable distance between simulation updates.

Take another explicitly invented example: a car moving at fifty metres per second in a simulation that advances in steps of one-sixtieth of a second. It travels about eighty-three centimetres during one step. If a thin obstacle lies between the positions checked at the beginning and end, a naive overlap test can miss the crossing.

Physics programmers call this tunnelling. In his GDC presentation on continuous collision, Erin Catto explains the problem of events that occur between discrete states and techniques for investigating the time of impact. More detailed checks bring their own cost and limitations.[4]

The example does not mean a car automatically passes through a wall at that speed. It identifies a problem an implementation must handle. Sweeping a shape through its motion, using more subdivisions where appropriate or applying another suitable method can help. Rotation adds difficulty because the front corner of a turning vehicle follows a different path from its centre.

For two moving cars, relative movement matters. Two cars travelling quickly in the same direction can approach each other slowly. A vehicle meeting a stationary barrier, or another car moving across its path, poses a different contact problem. Looking only at the speedometer leaves out part of the geometry.

For the player, the engineering requirement is wonderfully ordinary: the collision should happen where the cars appear to meet. A game inviting close contact makes that expectation central to its appeal.

### A shove needs an interpretation

Once contact has been detected, movement must be resolved.

An impulse is a useful physical concept: a change in momentum. For an intentionally simplified example, changing a 1,200-kilogram body's sideways velocity by two metres per second changes its sideways momentum by 2,400 kilogram-metres per second, equivalently 2,400 newton-seconds of impulse. That calculation ignores rotation, tyres, suspension, the other body and a great many things a complete model would need to consider.

Its purpose is to distinguish a quantity affecting movement from the meaning attached to it. A number can help a model push a body sideways. It cannot, on its own, decide whether the player has performed an entertaining manoeuvre.

Suppose our illustrative rival is pushed into a barrier. The physical system may resolve the original contact, the resulting rotation and the second collision. The game rules also need a way to recognise an outcome and attribute it. Was the relevant vehicle a rival? Did it actually wreck? Is this event eligible for a reward in this mode?

An implementation could keep information about recent contacts to help decide responsibility. It might apply further conditions or assistance to achieve the intended experience. Those are possible design choices in our model. Without production evidence, naming a particular history length or threshold would turn an explanation into an invented fact.

There is a useful constraint even at this abstract level. One extended scrape may generate many contact reports. If the game interprets every report as a fresh success, the player could receive several rewards for one event. Whatever the actual architecture, the result needs to have a coherent identity.

For a small prototype, an engineer could record the start of an eligible wreck, award its result once, and separately allow further physical contacts to continue. That is one illustrative way to express the rule. The interesting principle is that repeated physical activity and repeated gameplay credit are different responsibilities.

![Conceptual consequences of one impact](figures/crash-consequences.png)

*Figure 12.1. An illustrative impact has physical, gameplay and presentation consequences. Each contributes to the readable result and the player's next decision. The branches show responsibilities rather than Criterion's implementation or a required order of execution.*

### The crash has to be worth looking at

Ward's 2004 interview also described an explicit cinematic ambition. Criterion had rewritten camera, particle and deformation systems, he said, to produce the kind of car destruction the team admired in films.[2]

That ambition gives the engineering a visual purpose. A collision can be detected and resolved correctly while remaining difficult to read. The car may be behind another vehicle. The camera may face the wrong direction. Effects may conceal the most important instant. The player can understand that something happened without understanding what they did to cause it.

The presentation needs to make a result legible at the pace the game encourages. Sound can establish the instant of impact. Motion can show a change of direction. Damage can distinguish a wreck from a harmless brush. A camera choice can direct attention towards the consequence the game wants the player to notice.

These are explanatory design considerations, not a claim that a particular Burnout effect was triggered by a particular internal variable. They show why improving the physical calculation alone may fail to improve the experience.

There is a cost to emphasis too. If every minor contact demands a ceremony, the race becomes a queue of interruptions. A useful crash presentation has to fit the importance of the event and leave the driver able to understand the next situation.

Consider two hypothetical versions of the same takedown. In one, the impact is instantly clear but the return view leaves your car pointing towards an unexpected corner. In the other, the display gives the event enough emphasis to register and then restores useful information about where you are going. Both can have identical collision calculations. Only one has completed the work of helping you continue.

The next decision is part of the event's design.

### Keeping a decision inside the wreck

Burnout 3's Impact Time and Aftertouch let the player slow the presentation of their crash and influence the wreck's movement. A wreck that catches a rival can still produce an Aftertouch takedown.[1]

The idea is especially interesting because the intact car's original plan has already failed. A new, narrower opportunity appears. Instead of immediately waiting for the race to resume, the player can look for a useful direction in the remaining movement.

This changes the experience of failure. The crash still has consequences, and a recovery action is not guaranteed to succeed. But the player is given something to attempt while the consequence unfolds.

In a hypothetical implementation, the transition could alter which controls are accepted and what they influence. Ordinary steering might give way to a limited influence on the wreck, accompanied by a changed time scale or presentation. The software would then need clear rules for entering that state, accepting the action and leaving it.

The player's corresponding questions are simpler. Am I still able to do anything? What can I affect? When has that opportunity ended?

A system can satisfy its internal state transitions and still communicate those answers poorly. This is why the cue, the duration and the visible response belong to the engineering discussion. The controls need to offer an intelligible relationship between intention and effect in a situation deliberately full of visual disorder.

Aftertouch gives us a particularly good example of retaining agency through a setback. Its usefulness extends beyond racing as a design question: what meaningful choice, if any, remains while an adverse result is playing out?

### The road was built for this

The surrounding world also has to accommodate the intended behaviour.

In a later account of Burnout 3's Alpine track, Ward and artist Chris Walley described roads made much wider than their real-life counterparts to accommodate the cars' sliding and movement through traffic. They also discussed adjustments to the sense of speed, including roadside detail and a wider camera view. The same retrospective describes streaming track geometry from DVD to use the console's limited memory.[5]

The account makes the road more interesting than a backdrop. Its scale is involved in what the car is allowed to do. Its presentation helps the driver read motion. Its content has to arrive in time for a route the game encourages them to traverse quickly.

The tyre chapter asks how a car turns. This example asks what sort of road lets that turn become the intended experience. The relationship works in both directions: handling shapes the space, and the space changes the demands placed on the handling.

Criterion's later vehicle-feel presentation, delivered by Matthew Harris in 2018, examines physical simulation alongside input assistance and camera behaviour.[6] It is evidence of that broader engineering approach across projects, rather than a blueprint for every system in Burnout 3.

For a developer building a smaller game, the useful question is concrete. If the intended pleasure involves squeezing past another car and using the next burst of speed, does the track give that action enough room? If avoiding an obstacle requires seeing it earlier, does the view provide the information? If contact is an objective, do the roadside shapes produce outcomes a player can learn?

A detailed model cannot answer those questions in isolation.

### Make the useful event dependable

A team testing our imaginary collision game could begin with a handful of deliberately chosen situations: a gentle side contact, a forceful contact near a barrier, two cars touching across several updates, a wreck contacting another rival, and the return to driving after the presentation ends.

For each situation, the team would inspect different kinds of correctness. Did the geometry produce a plausible contact? Did the rules recognise the intended event once? Could a player tell what had happened? Did the next useful action become available and understandable?

Those checks should be recorded separately. A successful rule test cannot establish that the camera explained the result. A beautiful recording cannot establish that the reward was credited correctly. A stable frame rate in an empty scene cannot establish what happens when several cars and their effects share a small piece of road.

This is a proposed testing approach, not a report of Criterion's test suite. It follows from the responsibilities we have given our illustrative game. The advantage is that an entertaining promise becomes a set of things the team can investigate.

The promise still needs people to play it. They may find a supposedly thrilling collision distracting, discover an easier reward than the intended manoeuvre or enjoy an outcome the designers had considered secondary. The tests protect the rules; play reveals what following those rules is like.

### Something worth sharing

I can explain why Burnout 3 is an interesting piece of software. I can also say that I loved playing it with my brother. The second statement gives the first a useful limit: an account of the machinery does not contain the whole experience.

The engineering makes a shared activity possible and gives it a recognisable character. It establishes what counts as a success, how a setback unfolds and how quickly there is something else to attempt. The people playing bring another part of its value.

That leaves plenty for a technical reader to admire. A close encounter needs geometry, timing, rules, attribution, presentation and a way back into control. Those responsibilities have to work together at the very moment the game is filling the screen with disorder.

Return to the imaginary wall at the beginning. A rival is beside you. There is room to pass, and there is another possibility.

You can make a decision about it because the game has spent a considerable amount of effort teaching you what a crash can mean.

### Chapter notes

1. Electronic Arts, [Burnout 3: Takedown, PlayStation 2 manual, archived scan](https://manuals.plus/m/bc816e0d9c3ac412d64e9fb5376be34e519274dbdc88a0fe583820d8cc2d5c70.pdf), Playing the Game, Risk versus Reward, Aftertouch and Crash Events; checked against the [archived manual's searchable transcription](https://www.scribd.com/document/1044538819/Burnout-3-Takedown-USA). The sample avoids exact button mappings, numerical rewards and assumptions about internal update order.
2. Alex Ward, interview with GameSpot staff, [Burnout 3 Q&A](https://www.gamespot.com/articles/burnout-3-qanda/1100-6089105/), 11 February 2004. Used for his stated relationship between online interference and aggressive driving, and his account of changes to camera, particle and deformation systems. This is a pre-release statement of direction.
3. Erin Catto and contributors, [Box2D documentation: Overview](https://box2d.org/documentation/index.html), sections on bodies, shapes, contacts and events, accessed 6 December 2026. A public example of the distinction between simulation information and application behaviour. It does not document Criterion's engine.
4. Erin Catto, [Continuous Collision](https://box2d.org/files/ErinCatto_ContinuousCollision_GDC2013.pdf), GDC 2013, opening slides on discrete steps and tunnelling, then time-of-impact methods. The speed, mass and impulse examples in this chapter are original simplified calculations.
5. PlayStation Blog staff, [Classic Levels Deconstructed: Burnout 3: Takedown's blistering Alpine track](https://blog.playstation.com/archive/2017/08/31/classic-levels-deconstructed-burnout-3-takedowns-blistering-alpine-track), 31 August 2017, including recollections from Alex Ward and Chris Walley. Used for attributed accounts of scale, presentation and track streaming.
6. Matthew Harris, Criterion Games, [Vehicle Feel Masterclass: Balancing Arcade Accessibility with Simulation Depth](https://media.gdcvault.com/gdc2018/presentations/Harris_Matthew_VehicleFeelMasterclass.pdf), GDC 2018. A later cross-project account of physical simulation, assists and camera responsibilities; it is not treated as Burnout 3 source-code documentation.

### Editorial checks before publication

Capture one Race example and one Aftertouch example from a specified retail version. Keep the distinct event objectives clear. Add any specific memory Peter supplies about playing with his brother only after he confirms it. All numerical models and the architecture diagram above remain illustrative.
