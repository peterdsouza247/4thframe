# Every Frame Counts: The Illusion of Speed

## Chapter 5 — Everything Happens at the Tyres

Peter Brendan

*Working manuscript draft, 7 December 2026. The opening corner and simplified models are illustrative. The optional calculation is a teaching model, not vehicle telemetry or a reconstruction of a commercial game.*

The front wheels turn. The car carries on towards the outside of the bend.

You add more steering. The animation obligingly adds more steering too. The road remains unconvinced.

In this imagined corner, the controller is working. The wheels are moving. The car has simply reached a situation in which asking for a tighter line does not produce one. The distinction is easily lost when the only thing in your hands is a thumbstick.

A simple driving model could make heading follow steering directly, with an adjustment for speed. A more involved model can put another negotiation between the command and the result: the tyres must generate the forces that change the car's movement. Steering becomes a request whose success depends on the state of the vehicle and its contact with the road.

The difference can transform a familiar bend. You begin to care about how you arrived there, what the brakes are still doing and whether the car is ready for the acceleration you would very much like to apply.

### The part nobody is looking at

The tyre's visible rotation is only a small part of its job. It supports a load, deforms where it meets the road and transmits forces between the surface and the vehicle. That contact area is usually called the contact patch.[1]

A wheel can point one way while its centre is travelling in a somewhat different direction. The angular difference relevant to the tyre is its slip angle. That does not automatically mean a dramatic sideways slide. A tyre can develop useful cornering force while deforming and operating at a small slip angle.

Likewise, the speed at which its tread would travel around the wheel need not exactly match its forward motion relative to the road. Under acceleration or braking, that difference is described through longitudinal slip. A wheel spinning enthusiastically on the spot is an obvious example. Smaller differences matter long before the smoke becomes photogenic.

These are two different questions: how the wheel rolls relative to the ground, and how it moves sideways relative to the direction it points. Combining them into the single word sliding can conceal the very behaviour a racing simulation is trying to reproduce.

For the driver, those distinctions become the difference between a car that follows a request, a car that begins to resist it and a car that has already exceeded what the tyres can provide.

### Asking the road for a change of direction

A moving car needs a sideways force to bend its path. Turning the front wheels helps create the conditions for that force; the animation alone does not rotate the vehicle neatly onto the desired line.

Imagine an otherwise unchanged car entering the same bend faster. Following the same radius now asks for more sideways acceleration. A sharper bend at the same speed asks for more as well. There comes a point at which the available tyre forces cannot supply the requested change.

That is already enough to explain why more steering may disappoint us. The driver has increased the demand without creating an unlimited new supply of grip.

The familiar sensation of understeer is that the car turns less than the driver is asking it to. The front end runs wide. If the rear becomes less able to support its share of the cornering demand, the car can rotate more than intended, producing oversteer. These are descriptions of vehicle behaviour, not two settings that every game must implement through the same formula.[2]

They are also more informative than saying that the car feels slippery. Which end is failing to follow the intended path, and at what part of the corner? Entry, middle and exit can reveal different relationships among steering, braking and acceleration.

The answer may involve suspension, load transfer, differential behaviour or other parts of the car. We will bring those in as the argument develops. For now, the tyre gives us the place where a request for motion meets the surface that has to make it possible.

### A curve with consequences

Suppose we are designing a small prototype. We give each tyre a relationship between slip and the force it produces.

Near the beginning of our chosen curve, a little more slip generates more useful force. Farther along, the increase becomes smaller. At sufficiently large slip, our model may produce less force than it did near its peak. The exact shape is a design and modelling choice; different tyres and conditions need not share one universal curve.

That shape creates a behaviour the player can learn. An abrupt drop can make the limit unforgiving. A broader region near the maximum can give the player more room to work. How quickly the tyre develops or loses force also matters: two models can share similar steady-state curves while reacting differently to a rapid change.

This is one reason a picture of a graph cannot settle how a car will feel. A race is a changing sequence of inputs and conditions. The developer must decide how a model behaves during those changes, then make sure the resulting behaviour is stable enough to drive.

Dave Kaemmer described the difficulty in a 2010 account of tyre modelling for iRacing. Measurements themselves can change the tyre: heating, wear and deformation interfere with the property a test is trying to isolate.[3] A tyre is an awkward subject for the tidy engineering ambition of changing one thing at a time.

That difficulty is part of what makes the subject interesting. The game needs an answer every update. The physical system it is representing does not offer one compact, unquestionable set of numbers for every circumstance.

### The brakes are spending some of the same grip

Our driver is still turning into the corner and is also braking hard.

A useful simplified model gives a tyre a limited combined capacity to transmit forces along the road. Longitudinal demands, such as braking, and lateral demands, such as cornering, share that capacity. Maximum braking and maximum cornering cannot simply be added together as if the tyre had two independent supplies of grip.

Picture a point on a diagram. Its position in one direction represents braking or acceleration; its position across the diagram represents cornering. A boundary marks the combinations our toy tyre can supply. A large request in one direction leaves less room in the other.

This is the idea behind a friction-circle illustration. Actual behaviour need not form a perfect circle, and a more detailed model can account for different capacities in different directions. The useful relationship is that combined demands constrain one another.

In the imagined bend, the driver can have enough grip to follow a line while coasting, and enough to brake strongly while travelling straight, yet ask for too much when trying to do both at once. The controls have not contradicted themselves. The combination has changed.

The same relationship matters when accelerating out of a turn. Asking a driven tyre for more propulsion can change what remains available for cornering. Whether the car pushes wide or the rear rotates depends on the vehicle and the situation; the general constraint does not prescribe a single result.

This makes a corner into a sequence of changing demands. How braking is eased and acceleration introduced matters alongside the steering angle. Grip is being allocated through the movement, not checked once when the car enters the bend.

### Optional engineering: a deliberately round limit

Give our fictional tyre a combined force limit of 100 arbitrary units. Represent its braking demand with one coordinate and its cornering demand with another. In this deliberately circular model, the squared coordinates must add to no more than the square of 100.

A braking demand of 80 units and a cornering demand of 60 units fit exactly: 80 squared plus 60 squared equals 100 squared. Demanding 80 in both directions does not fit. Each demand is individually below 100, but their combination exceeds the boundary.

An implementation now needs a rule for excessive requests. One teaching example could scale both requested components down together until the point reaches the circle. Another model could solve the forces through a more detailed combined-slip relationship. Those choices can produce different responses even when their maximum values agree.

The circle is a way to expose the constraint, not a claim that rubber follows this exact arithmetic. Its limit could depend on load and surface conditions, and a production model would need to define how its inputs and units relate to the rest of the vehicle.

The main argument needs only the consequence: spending more capacity on braking can reduce what remains for turning.

### One car, several patches of road

It is tempting to picture grip as a property of the whole car: this car has plenty, that car has less.

A vehicle model can instead evaluate the conditions at each wheel. One tyre may be on a kerb while another remains on tarmac. Loads can differ. Wheel speeds can differ. The surfaces can ask the model for different answers.

In a minimal prototype, the road might carry a surface identifier and each tyre might use it to select a friction parameter or curve. A more involved implementation could include surface shape, water, temperature or a deformation history. Each addition has to earn its computational cost and be supported by usable data.

The distinction between an identifier and an explanation is important. Calling a material wet does not decide how every tyre should behave on it. The mapping from that label to forces is part of the model.

Nor does adding more variables automatically make the simulation more trustworthy. A temperature system with poorly chosen relationships can produce detailed-looking nonsense. A simpler model calibrated for its intended range can be more dependable within that range. The claim has to be about what the system reproduces and where it has been checked.

This is a useful discipline for describing racing games too. We should ask what a system models, what it omits and how those choices affect driving. Counting the number of things it claims to simulate is a poor substitute for that investigation.

### Measurements and mechanisms

Kaemmer outlines two broad approaches to tyre modelling: fit mathematical relationships to measured behaviour, or build a model intended to explain how forces arise from the tyre's physical behaviour.[3]

The first approach can be extremely useful where measurements cover the conditions the simulation needs. Its difficulty appears when the game ventures outside that evidence. The second aims to make the underlying relationships carry more of the explanation, while introducing assumptions that also need checking. A physical account does not become correct merely because its components have convincing names.

For an engineer, both approaches lead back to comparison. Does the model produce reasonable forces in the states that matter? What happens when a wheel nearly stops, loses contact or crosses between surfaces? Does a smaller update interval change the behaviour substantially? Can two apparently similar inputs produce a sudden discontinuity that the intended vehicle would not?

Those questions describe a development responsibility, not a claim that every commercial racing game uses one particular test suite. The point is that a convincing lap depends on behaviour between the easy examples as well as at them.

A tyre model is also part of a larger loop. Forces alter velocities and motion; that new motion changes the slip and loading that influence later forces. Errors can feed back into the next calculation. A model can look sensible as a standalone curve and become troublesome when connected to a moving car.

That is where the next chapter's weight transfer and suspension become necessary. The tyre needs to know the conditions under which it is operating. The rest of the car helps create those conditions.

### The simulation and the hands

Even a well-behaved vehicle model has to meet a player through a controller or steering wheel.

A thumbstick travels through a small arc under one thumb. A wheel offers a different range of movement and different possibilities for feedback. Passing both inputs straight through to an identical steering angle can make the same underlying car much harder to control with one device than another.

An input layer can therefore shape the request before it reaches the simulation. Steering rate, sensitivity or speed-dependent limits can alter how a rapid thumb movement becomes a wheel angle. Assistance can also act elsewhere in the system. Its location and strength affect what the player is actually controlling.

Matthew Harris's 2018 Criterion presentation places the input layer, simulation and assists within the same discussion of vehicle feel.[4] It gives us a useful public reminder that a car's response includes the route from the player's action to the physical calculation.

The important question is what that route enables. Assistance can help a player make a deliberate small adjustment with a device that would otherwise encourage abrupt changes. It can also obscure a limit or override an intended action if badly judged. The presence of assistance alone says little about whether the resulting contest is satisfying.

This gives us a fairer way to compare games with different ambitions. One may make the limit broad and readable so that a fast, crowded race remains controllable. Another may ask for precise management of a narrower operating range. Each still needs a coherent relationship between intention and response.

### Knowing why the car ran wide

Return to the first corner. The wheels turned, but the car did not take the intended line.

There are now several explanations worth separating. The entry speed may have demanded too much cornering force. Braking may have occupied capacity the tyre also needed for turning. The front and rear may have reached their limits differently. The input layer may have shaped the steering request before the wheel animation ever showed it.

The same visible outcome can therefore come from a driving decision, a vehicle state or the design of the game. More steering is not an answer to all three.

Understanding that makes the limit more interesting. The road is no longer refusing an apparently valid command for mysterious reasons. The car is responding to a chain of conditions, some created before the bend and some changing under the driver's hands.

The next question is how those conditions move around the vehicle when braking, accelerating and cornering. The tyre has to supply the force. The rest of the car is about to make its job less straightforward.

### Chapter notes

1. Michelin, [Tyre Glossary](https://middle-east.michelin.com/en/auto/assistance/glossary), entries Contact Patch, Slip, Slip Angle and Cornering Force. Terminology is used here in an original, simplified account. Slip angle refers to the orientation of an individual wheel relative to its local direction of travel; it is not necessarily the vehicle body's angle to its overall path.
2. iRacing, [Car Setup Guide](https://ir-core-sites.iracing.com/members/pdfs/iRacing_Car_Setup_Guide_20100910.pdf), glossary entries Understeer and Oversteer. Used for the behavioural distinction, not as a universal explanation of every cause.
3. Dave Kaemmer, [The Sticking Points in Modeling Tires](https://www.iracing.com/the-sticking-points-in-modeling-tires/), 24 May 2010. A developer's account of measurement difficulties and empirical and physical approaches. It documents the discussion at that date, not the specification of a current iRacing build.
4. Matthew Harris, Criterion Games, [Vehicle Feel Masterclass: Balancing Arcade Accessibility with Simulation Depth](https://media.gdcvault.com/gdc2018/presentations/Harris_Matthew_VehicleFeelMasterclass.pdf), GDC 2018, especially the presentation's input, simulation and assistance diagram. This chapter's prototype examples and force-limit calculation are original explanatory models.
