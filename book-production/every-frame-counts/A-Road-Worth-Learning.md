# Every Frame Counts: The Illusion of Speed

## Chapter 7 — A Road Worth Learning

Peter Brendan

*Working manuscript draft, third batch, 7 December 2026. The connected bends, paths and time comparison are illustrative. Named-game descriptions and developer accounts are sourced separately; no lap capture, measured optimum or private track system is reconstructed.*

The next corner has stolen this one's exit.

Picture a right-hand bend followed almost immediately by a left. The first time through, you let the car run wide as it straightens. That seems perfectly reasonable until the second turn arrives and you discover that the reasonable place is on the wrong side of the road.

On another attempt, you give up some freedom in the first corner and arrive better placed for the second. The car has not gained horsepower. The tyres have not received a secret upgrade. You have stopped treating two connected decisions as unrelated events.

A good racing road can keep producing discoveries of that kind. Its bends are arrangements of future consequences.

### The apex is not the destination

The apex is the part of the path that comes closest to the inside of a corner. Reaching it neatly can be satisfying, which makes it an easy place to mistake for the objective.

The useful result also includes where the car goes afterwards, how fast it arrives and how much turning remains before acceleration becomes effective. An exit that works beautifully onto a long straight can leave an awkward approach to an immediate bend in the opposite direction.

In our linked corners, a path using the full width at the first exit may require a hurried crossing before the second turn. A more restrained exit can preserve the position needed next. The best trade-off depends on the car, the geometry and the available grip; the diagram does not solve those quantities for us.

![Two schematic paths through a right-hand bend followed by a left-hand bend](figures/connected-corners.png)

*Figure 7.1. Two original path sketches on the same fictional road. The dashed path uses more width after the first bend and must reposition before the second. The solid path preserves a different approach. These are schematic choices, not simulated trajectories, measured racing lines or proof that either is faster.*

There need not be a dramatic mistake to make the difference matter. Suppose, in a deliberately invented timing example, one approach takes 3.00 seconds through the first section and 5.00 through the next. Another takes 3.15 and 4.70. The second has lost 0.15 seconds before gaining 0.30, and finishes the pair 0.15 ahead.

Those times are stipulated to expose the trade-off. They are not predictions from the sketch. The arithmetic simply makes visible why winning the first part does not guarantee winning the whole.

For the engineer, that is a planning problem with a state carried between sections. The next calculation receives position, speed and direction, rather than a congratulatory message saying that the last apex was reached. For the player, it is the difference between surviving each corner and beginning to understand the lap.

### The road can hide the question

Not all decisions arrive with the information neatly visible.

Polyphony's 2010 description of *Gran Turismo 5*'s Trial Mountain points out places where the corner exit cannot be seen on approach. The same article discusses Laguna Seca's Corkscrew, where the clipping point is hidden as the driver approaches the crest.[1] These are different tracks with a shared problem: the car needs an appropriate approach before the full shape is available to the eye.

Learning the road lets the player prepare for that shape. A landmark, a crest or the relationship between consecutive bends can become a cue for what comes next. The scenery is now participating in a decision.

There is an important distinction between a hidden destination and unreadable presentation. A deliberately blind bend can create a reason to learn, slow down or use another source of information. A vital braking reference concealed by an unhelpful camera may instead frustrate the action the design is asking for.

Imagine two versions of our prototype circuit. In one, a fixed sign and the rise of the road establish a recognisable approach to a blind turn. In the other, similar-looking scenery repeats at several places and the only useful sign is routinely obscured. Both can be difficult. Only the first has supplied the stable information intended to make that particular anticipation dependable.

The difference matters after the first lap. Knowledge should become something a player can act on. If the cue moves or means something else without a readable reason, familiarity has little to attach itself to.

### A stage can lend you another pair of eyes

A circuit and a rally stage need not solve the information problem in the same way.

The official *DiRT Rally 2.0* product information describes co-driver navigation notes that tell the driver what lies ahead.[2] The game can communicate a coming feature before it appears through the windscreen. A spoken instruction becomes part of the road's interface.

In a prototype using that idea, the instruction has to arrive at a useful time. Too late, and the driver has already committed to an unsuitable entry. Too early, and it can become difficult to connect the instruction to the feature now approaching. Several features in quick succession introduce a further problem: the listener must understand which one a warning belongs to.

The implementation needs a relationship between progress along the route and the event being described. A distance marker alone may be insufficient if the car's speed changes substantially. The system could choose its timing using both position and an estimate of how soon the feature will arrive, with rules for closely spaced calls.

That is an illustrative design, not an account of Codemasters' private code. It shows how a familiar piece of rally atmosphere can also be a solution to limited visibility and limited preparation time.

It changes the kind of learning available. A player can learn a route, learn to interpret the instructions, or combine both. Memorising every bend is no longer the only source of anticipation, and knowing a road does not make listening irrelevant when its conditions change.

### A road is several kinds of data

The visible surface is only one representation of a track.

An artist needs the road to have a convincing shape and appearance. The vehicle simulation needs answers about contact. The race rules need to know where progress counts, and whether a car has left the permitted route. Those systems can share information, but a pretty mesh does not automatically answer every question.

For our prototype, a sequence of joined curves could describe the route, with widths defining the edges. Such curves are often called splines. The representation can give tools a convenient way to place sections and edit their shape. A separate surface representation can provide the geometry against which the wheels are evaluated.

A contact query might return the local height, the orientation of the surface and a surface identifier. The orientation includes a normal: a direction perpendicular to the local surface, useful for distinguishing a banked road from a level one. The identifier connects the contact to an appropriate surface response.

NVIDIA's public PhysX vehicle documentation supplies one concrete implementation example: its vehicle update queries the geometry beneath each wheel and uses the resulting road plane in later calculations.[3] This establishes that the road participates in the force computation, rather than serving only as the picture behind it.

We do not need to reproduce the previous chapters' tyre equations here. The connection is enough. The car asks what it is touching, the road supplies conditions, and the vehicle model responds under those conditions.

### The seam is allowed to become a bump only once

A road assembled from pieces can contain a join that looks harmless but behaves badly.

Imagine our prototype drawing two surface sections that meet visually. If their contact representations leave a tiny height step or an abrupt change in orientation, a wheel can encounter a disturbance the player cannot see. The suspension then responds to an event that appears to have come from nowhere.

The repair depends on the intended road. A real kerb or broken surface may deserve a discontinuity. An accidental join in smooth tarmac usually does not. The authoring tools and contact representation need to preserve that distinction.

Surface boundaries create a related problem. One side of a wheel may be on tarmac while another reaches gravel. An extremely coarse surface map can make the response change at a boundary far from the visible edge. A detailed map with an inconsistent contact query can still give the wrong answer.

For a developer, these are concrete checks on agreement between representations: visible edge, contact geometry, surface selection and race boundary. None is repaired merely by increasing texture resolution.

The result is felt by the player as trust. If a wheel crosses a visible kerb and the car reacts, the event has a legible cause. If it hits an invisible seam on an apparently smooth straight, the road has broken its side of the explanation.

### Rain has a location

Weather makes the representation more interesting because a condition can vary across the same piece of road.

Polyphony describes *Gran Turismo 7*'s wet-weather system in terms of changing saturation and drying, including puddles in low areas and a racing line that clears more quickly as cars displace water.[4] This is a published description of the behaviour the game aims to present, not disclosure of its complete water simulation.

For a small prototype, imagine storing a changing wetness value over regions of the surface. Rain increases it, drying reduces it, and vehicle passage can modify selected regions. The tyre response samples the condition where the contact occurs. How those changes are calculated is part of the model; calling a texture wet does not decide the grip.

A single wetness value for the whole circuit would answer a different question. It could make every section equally affected even when the intended design calls for a drying strip and wetter areas beside it. The spatial detail determines which choices the road can support.

Now return to our linked bends. The path that preserves a good approach to the second may cross a wetter patch. A rival may occupy the clearer strip. The useful line has become conditional on more than the permanent layout.

That does not mean the darkest patch should always be avoided or that every game should reward the same wet line. The tyre, water and surface models must establish what the picture means. Once again, a name for a condition is the beginning of an explanation.

### The car before you leaves a different road

In a pre-release interview about *DiRT Rally 2.0*, chief games designer Ross Gowing describes a changing surface according to running order. Early cars remove loose material; later passage produces ruts and a more difficult road.[5] The track's condition is part of the competition, not merely a backdrop chosen before the start.

This is a different kind of change from reshuffling the bends. The route can remain familiar while the useful way of driving it changes. A remembered approach still offers information, but its assumptions about the surface need revisiting.

An engineer representing that idea must choose what is actually stored. A prototype might select between authored condition states, update a field over the road, alter parts of the contact geometry or combine those approaches. Each could produce visible deterioration, but they would not make identical demands on memory, processing or validation.

Nor should a sequence of increasingly damaged images be assumed to simulate every rut individually. The evidence must identify the behaviour and, where available, the implementation. Gowing's account establishes the intended progression with running order; it does not require us to invent the internal data structure.

The player's problem is easier to describe. The place is familiar. The grip and shape encountered there may no longer be exactly what they remember. Learning has become a way of preparing to adapt, rather than an instruction to repeat the last lap unchanged.

### Which road is the race using?

Even on an unchanging surface, the fastest solitary line need not be the useful line in traffic.

A rival can occupy the position our preferred approach requires. Defending an inside route can sacrifice the exit. Taking a wider entry can improve the next acceleration while leaving space for someone else to arrive alongside. The track's width and the length of the next straight affect the price of those choices.

The race rules also define what counts as using the road. A visually open shoulder may still be outside the permitted course. A generous run-off area can save a car without granting a valid shortcut. The representation used to count progress must make those boundaries coherent with the rules presented to the player.

For our prototype, an ordered route with permitted regions could establish progress through a section. A checkpoint that can be skipped by crossing unrelated geometry would create a different contest from the one the visible circuit suggests. A boundary so coarse that it penalises ordinary use of the intended road can be just as disruptive.

These decisions connect track engineering to race design. A route offers choices only within the actions its geometry, surface and rules can support. There is little satisfaction in learning a careful line if the competition rewards an accidental cut through the scenery instead.

### The second corner arrives again

The first right-hander is familiar now. You know why using every available metre at its exit can leave work to do before the left. You also know which parts of that plan depend on the car, the surface and the presence of another driver.

The road has become more than a sequence of directions. One corner sets up another. A crest changes when information becomes available. Rain and passing cars change the conditions under a remembered route. Each can make returning to the same place worthwhile.

That is a considerable achievement for something that may spend most of the race looking like grey ground. The player is finding relationships inside it.

To use those relationships, the driver still needs to notice what the car is doing. The next chapter follows that information out of the simulation and into the eyes, ears and hands.

### Chapter notes

1. Polyphony Digital, [Latest Gran Turismo 5 Features Revealed at Tokyo Game Show 2010, Part 3: Tracks](https://www.gran-turismo.com/us/news/02_0005311.html), 16 September 2010, Trial Mountain Circuit and Mazda Raceway Laguna Seca. Used for the named visibility examples as described for GT5; no equivalence with later layouts or a captured lap is implied.
2. Codemasters product information on the [DiRT Rally 2.0 press page](https://press.plaion.com/en-EN/DiRT-Rally-20), rally description and co-driver notes. Establishes the published information role; the position/time-based call design is original and does not reconstruct the game's code.
3. NVIDIA, [PhysX SDK 5.6.1, Vehicles](https://nvidia-omniverse.github.io/PhysX/physx/5.6.1/docs/Vehicles.html), Mechanical Model and Component Sequences, geometry queries under each wheel. Public example only; the spline, surface-field, seam and checkpoint designs in this chapter are explanatory proposals, not systems attributed to a commercial racer.
4. Polyphony Digital, [Gran Turismo 7 Product Information](https://www.gran-turismo.com/sg/products/gt7/), Changes in Weather Can Alter the Course of a Race, accessed 7 December 2026. Official description of saturation, puddles and drying; no build-specific wet-grip measurement or hidden drainage algorithm is asserted.
5. Jamie Stevenson, interview with Ross Gowing, [Why DiRT Rally 2.0 Is the Most Realistic Offroad Racer Ever](https://www.redbull.com/int-en/dirt-rally2-interview-codemasters), Red Bull, 1 October 2018, pre-release interview. The primary interview text was downloaded and checked after the web reader returned no body. Used for his account of loose-material removal and subsequent rutting with running order, not a quantified model or a test of the released game.
