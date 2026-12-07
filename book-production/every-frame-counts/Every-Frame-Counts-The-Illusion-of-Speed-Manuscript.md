# Every Frame Counts: The Illusion of Speed

Peter Brendan

## Working manuscript

Working draft through batch four, 7 December 2026

This manuscript currently contains chapters 4, 5, 6, 7, 8 and 12 in the planned reading order. The other chapters, introduction and ending are not yet drafted. Chapter numbers are retained from the agreed contents plan.

## About the examples

Unattributed exchanges, prototype implementations and worked numerical timelines are explanatory models. They are not reports of a captured match, telemetry from a named vehicle or access to a commercial game's source code. Dated developer accounts and published rules are identified in each chapter's notes. Version-specific gameplay validation remains part of the publication work.

The text stands on its own when an optional engineering passage is skipped.

## Chapter 4 — The Car in the Living Room



*Gran Turismo 3* brought the car into the living room. It left most of the controls outside.

A steering wheel has substantial travel. A pedal has a range through which a foot can work. A gamepad asks much smaller movements to stand in for those actions, while the player watches a machine capable of responding very differently to a little brake, a lot of brake, or all of it at exactly the wrong moment.

Polyphony's official *Gran Turismo 3* product description identifies analogue control and the DualShock 2's pressure-sensitive buttons as features supporting steering, braking and acceleration.[1] A button could supply more information than yes or no. That is a modest-looking hardware distinction with a sizeable job: let an ordinary controller express degrees of driving.

The larger achievement lies between that information and the car. A recognisable vehicle needs a convincing response to the player's hands, even when those hands are operating an object that looks nothing like its controls.

### A thumb is not a steering rack

Suppose our original racing prototype receives a stick value that runs from full left through centre to full right. We can represent that range as minus one to plus one. At centre the value is zero. Halfway to the right it is one-half.

That number is a request. It does not yet specify an angle at each front wheel, the speed at which those wheels turn, or how the car will change direction.

NVIDIA's PhysX vehicle documentation gives a public example of this separation. It describes normalised commands for steering, throttle and brakes, alongside the parameters and states used by the vehicle model.[2] A small number can be an interface to substantial machinery without pretending to contain all of it.

For our prototype, begin with the simplest mapping: half stick requests half of the chosen steering range. The relationship is linear. Equal changes of stick produce equal changes of requested steering. It is easy to describe and easy to inspect.

It may also be awkward to drive. If the range needed for a tight slow corner is compressed into a short thumb movement, a small movement near centre can request more steering than the player intended on a fast straight. The vehicle model could be behaving consistently while the interface makes consistency difficult for the person using it.

We should investigate the mapping before announcing that the tyres have become unreasonable.

### The useful part of a dead zone

Centre is a promise that hardware may fulfil imperfectly.

Microsoft's XInput guide explains that a controller can report small analogue values even with an untouched stick, and describes a dead zone for deciding which values count as deliberate movement. It also discusses rescaling the range beyond that zone.[3]

Imagine an original one-dimensional steering rule that ignores values within one-tenth of full travel. A small reported value of 0.04 produces zero steering request. That can prevent a neutral thumb from issuing a slow tour of the circuit's guardrails.

But the rule creates a second responsibility at the edge. If a value of 0.10 produces zero and 0.11 suddenly produces 0.11 of the full steering request, the first accepted movement arrives as a jump. We could instead map the remaining travel continuously from zero to full request. A value of 0.55 would then sit halfway through the usable positive range, and become 0.50 after this remapping.

Those values belong to our explanation. They are not a recommended setting or measurements from a controller. They show why removing unwanted centre input and preserving usable control outside centre are connected tasks.

An excessively large ignored region can remove movement the player meant to use. An excessively small one can admit movement they did not. The appropriate treatment depends on the device and the control being represented. A steering wheel and a thumbstick do not automatically need the same compromise.

### Give the middle more room

Now assume we have already dealt with centre and expressed the useful stick travel as a value between zero and one. We can change how that value becomes steering.

Our linear mapping sends a halfway movement to a halfway request. An alternative squares the movement: halfway now requests one-quarter, while full travel still requests the full amount. The second curve gives small movements gentler consequences, then uses the remaining travel more aggressively near the end.

These are original comparison curves, not reverse-engineered settings from Gran Turismo.

![Original comparison of linear and squared controller-response curves](figures/steering-curves.png)

*Figure 4.1. Two illustrative mappings after any dead-zone treatment. At half of usable positive stick travel, the linear curve requests 0.50 of the chosen steering range and the squared curve requests 0.25. Both reach 1.00 at full travel. The graph shows a mapping, not wheel motion over time, vehicle trajectory or a measured game's controller algorithm.*

The second curve has not created grip. It has changed which requests the player can make comfortably. It may make small corrections easier while requiring more movement for larger requests. Whether that is desirable depends on the situation and the player's control.

It also has not introduced a time delay by itself. In either mapping, our prototype can calculate the new request in the same update. A curve changes the relationship between positions. A rule that limits how quickly steering changes does something else.

That distinction is easy to miss when two settings both make a car feel less twitchy. Similar sensations can come from different mechanisms, with different consequences when the player reverses direction or needs a rapid correction.

### Smooth can arrive late

Add a new rule to our prototype: steering may change by no more than a chosen amount during each simulation step. A sudden full-right stick request now produces a progressive turn of the simulated steering rather than an immediate jump to the target.

This rate limit can make abrupt inputs easier to manage. It also means the actual steering state takes time to reach the request. When the player immediately asks for left, the state must travel back through the intervening values. The interface now has a history.

A different smoothing rule could move some fraction of the remaining distance towards the request at each step. That can make a gentle approach to the target, but it needs a defined relationship with elapsed time. Applying the same fraction more often changes the response. A design that quietly ties this behaviour to displayed frames can make the control feel different when the image rate changes.

For an engineer, the remedy begins by describing what should stay consistent: how quickly the steering responds over real time, and how that response interacts with the simulation. Repeating a calculation more often is not the same as having designed the intended response.

The player does not need the formula to notice the consequence. A delayed return towards centre can feel like the car is carrying on with a request that the thumb has already withdrawn. If the interface is intended to add that behaviour, it should earn its place in the driving experience.

### Speed can change the translation

A racing game can also make its mapping depend on the vehicle's state.

In our prototype, the maximum steering request available from a thumbstick might reduce as road speed rises. That can keep a small device from asking for the full low-speed steering range during a fast correction. It can also constrain a player who wants a larger request. The policy has made a judgement about what access the device should provide.

The important distinction is between describing such a possible design and attributing it to a named game. We would need documentation or appropriate measurement to say exactly how *Gran Turismo 3* performed its translation. Its product page establishes the control features, not the hidden steering curve.

A later documented change gives us firmer ground. Polyphony's *Gran Turismo 7* update 1.31 notice, dated 30 March 2023, explicitly reports an adjustment to the steering algorithm for stick and directional-button use. The same notice separately lists changes to the physics model and assistance settings.[4]

That separation is revealing. A team's work on how a car handles can include the path from the controller as well as the forces beneath the vehicle. “The handling changed” does not identify which part changed, and a player comparing revisions needs to account for both.

*Gran Turismo 7*'s controller-settings manual also describes steering sensitivity in terms of steering and front-tyre response speed, with lower settings producing a slower, smoother response.[5] That is a stated relationship in a particular game's controls. It should not be reduced to a universal instruction to raise or lower one number.

### Helping the hand and helping the car

Input mapping and driving assistance can solve different problems.

A curve can turn half a stick movement into a quarter steering request. An assistance system can look at what the car is doing and intervene to help stabilise it. The player may experience both as easier control, but the systems are using different information and changing different parts of the task.

*Gran Turismo 7*'s assistance manual distinguishes features including auto-drive, traction control and countersteering assistance. Its description of countersteering assistance concerns intervention when the rear of the car swings out.[6] That provides a named example of help based on vehicle behaviour, rather than merely the shape of a thumbstick curve.

The distinction matters when discussing skill. Someone may be choosing an appropriate line and braking point while assistance handles part of a correction. Another player may be controlling that correction directly through a different device. Their performances deserve more useful descriptions than a single realism label.

It also matters when comparing cars. If an intervention changes one vehicle's response more noticeably than another's, the experience is the combination of car, input policy and assistance. Turning a setting off can change the work assigned to the driver; it does not automatically certify that every remaining part is a literal reproduction of reality.

The later chapter on real-world transfer will need to ask which skills have been learned and under what conditions. For now, our claim is smaller: identify who is making each decision before deciding what a player has demonstrated.

### A wheel changes the available language

A wheel can give the hands more travel through which to express steering. Pedals give the feet their own continuous controls. That changes the physical task and the opportunities for feedback. It does not remove the need for translation.

Our prototype still needs to know what the device reports at centre, where its usable limits lie and how those values correspond to the vehicle. If the physical device reaches its endpoint before the intended virtual range is exhausted, part of the request has become inaccessible. If full virtual steering arrives too early, the remaining physical travel may no longer do useful work.

A controller profile is therefore more than a label recognising a peripheral. It is an agreement about how the device's reports become meaningful requests. The agreement should remain coherent when the player changes devices, and should make differences explicit where they are intentional.

Force feedback travels back towards the hands. It can communicate aspects of the simulated steering and road response, but it belongs to a return path with its own choices and limitations. We will examine that path in Listening for the Limit. Adding a motor does not make the incoming mapping self-explanatory.

Nor should the account become a shopping list with a more expensive object at the end. The relevant question is what information and control a particular setup makes available for the experience being designed.

### The familiar car, translated

Return to *Gran Turismo 3*'s pressure-sensitive buttons. Their significance is not that the controller suddenly became a real pedal box. The hardware gave the software another degree of expression, and the game had to make that expression useful.

A convincing car on a television is a collaboration between the represented machine, the choices allowed by the input device and the player's ability to learn their relationship. Some of that collaboration can be hidden so effectively that a thumb movement feels like the obvious way to steer. Making it feel obvious is part of the work.

Our prototype now has a request it can interpret: steering, braking and acceleration expressed through a known mapping. The next question lies underneath it. When that request reaches the vehicle, what can the tyres actually do?

### Chapter notes

1. Polyphony Digital, [Gran Turismo 3 product page](https://www.gran-turismo.com/gb/products/gt3/), Key Features, analogue controls and pressure-sensitive DualShock 2 buttons. Official description checked 7 December 2026. Used for those features only; promotional claims about absolute precision or realism are not adopted as measurements, and no particular default button assignment is asserted.

2. NVIDIA, [PhysX SDK 5.6.1, Vehicles](https://nvidia-omniverse.github.io/PhysX/physx/5.6.1/docs/Vehicles.html), Software Architecture, Commands. Public example of normalised vehicle commands separated from model parameters and state. The prototype mappings in this chapter are original designs and are not attributed to Gran Turismo or PhysX defaults.

3. Microsoft, [Getting Started With XInput in Windows applications](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput), Dead Zone. Primary documentation on neutral variation, dead zones and rescaling. The chapter's one-dimensional 0.10 threshold and squared comparison are independently specified examples, not device measurements or recommended calibration values.

4. Polyphony Digital, [Notice: Car Physics Simulation Model and Assist Settings Changes (Update 1.31)](https://www.gran-turismo.com/us/gt7/news/00_1462138.html), 30 March 2023, Wireless Controller Handling (Steering), alongside the separately listed physics and assist changes. Supports a dated algorithm adjustment, not its unpublished formula or an independently measured benefit.

5. Polyphony Digital, [Gran Turismo 7 Online Manual, Controller Settings](https://www.gran-turismo.com/us/gt7/manual/drivingoption/04), Controller Steering Sensitivity, indexed official text checked 7 December 2026. The page shell was directly accessible but its body was not returned by the web reader. No preferred value or hardware comparison is asserted.

6. Polyphony Digital, [Gran Turismo 7 Online Manual, Assistance Settings](https://www.gran-turismo.com/gb/gt7/manual/drivingoption/03), Auto-Drive, Traction Control and Countersteering Assistance, indexed official text checked 7 December 2026. Used for the distinction between named interventions. No current preset values, lap-time effects or real-world transfer results are claimed.

## Chapter 5 — Everything Happens at the Tyres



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

## Chapter 6 — The Weight of a Corner



The car turns into the bend without much complaint. Then you come off the brake, and the front begins to drift wide.

In our imaginary racing game, the steering input has not changed. The road has not changed. Something important has happened elsewhere in the car.

An easy explanation would be that the game has decided this is the sliding part. A more interesting one follows the forces at each wheel. Releasing the brake changes the deceleration, the loads supported at the front and rear, and how much of each tyre's capacity is occupied by braking. The result depends on those changes together.

The driver has made one small movement. The simulation has several pieces of accounting to do.

### The car keeps its mass

Weight transfer is the familiar phrase. It can conjure a picture of the engine sloshing towards the front bumper when the brakes come on.

For our purposes, **load transfer** is more precise: the vertical forces supported through the wheels change during braking, acceleration and cornering. The car retains its mass. Suspension movement can shift the centre of mass slightly, but the major effect does not require the vehicle's contents to migrate between axles.

Consider a car braking on a level road. The road's braking forces act at the tyre contacts, below the centre of mass. Their turning effect must be balanced by the vehicle's response. In a simplified condition with no continuing pitch acceleration, the front axle supports more vertical load and the rear supports less. IIT Delhi's suspension teaching material develops this relationship through a braking force diagram.[1]

Acceleration reverses the direction of that longitudinal redistribution in the same simple model. Cornering creates a side-to-side redistribution towards the outside wheels. The tyre chapter's single force limit is now being asked to operate under changing loads at four different places.

There can be load transfer even in a vehicle whose body barely appears to lean. Body movement is evidence about one part of the response; it is not a direct gauge of everything happening at the contacts.

That distinction matters in a game. An artist can animate a nose diving without altering tyre forces. A simulation can calculate changed tyre forces while using a restrained body animation. The two can support each other, but they are separate jobs.

### More load does not mean free grip

It is tempting to treat load as a grip delivery service. Move it to the front, receive better steering, carry on.

A tyre's force response depends on load, but we must specify how. Doubling the load does not entitle us to assume double the useful cornering force. Tyre load sensitivity describes the familiar case in which peak force rises less than proportionally over the range being considered.[4] The exact relationship belongs to the tyre and its conditions, rather than to the phrase weight transfer.

We can expose the consequence with an invented pair of tyres. At equal loading, give each a peak lateral capacity of 100 arbitrary units. Redistribute some of the load from the inside tyre to the outside. Choose a load-sensitive curve under which the outside tyre now offers 130 and the inside 60.

The pair supported the same total vertical load before and after, but its combined peak capacity fell from 200 to 190 in this teaching model. The outside gained less than the inside lost. We are assuming that the two capacities can be combined at the operating condition being compared; a full vehicle calculation must still account for slip and geometry.

These numbers are deliberately invented. They demonstrate why a developer must define the load response instead of just multiplying a fixed grip value by the new load. A model that assumes strict proportionality will answer that comparison differently.

The distribution between front and rear matters as well. A chassis adjustment can change which axle undergoes more lateral load transfer. The iRacing setup guide describes anti-roll bars as a way to alter that front-to-rear distribution.[2] This is one reason two cars can lean by similar amounts and still approach the limit differently.

### The brake is changing two things

Return to the first bend, just before the driver releases the brake.

Braking has shifted the vertical loading towards the front in our simplified account. It is also asking the tyres for longitudinal force. The previous chapter's combined-grip constraint still applies: braking and turning are not independent demands with separate unlimited allowances.

As braking is eased, less of that combined capacity is requested for slowing down. At the same time, the longitudinal load distribution begins to change. The front and rear tyres are moving to different operating conditions while the demand placed on them is changing too.

Those effects do not add up to a universal instruction to keep braking or to release it instantly. In one chosen vehicle and corner, the reduction in front loading can contribute to a wider line. In another state, easing an excessive braking demand can make more cornering force available. Speed, brake balance, slip, suspension and the tyre model help decide the result.

This is why an identical steering angle can produce different paths after a small change in pedal timing. The angle is only one input to a vehicle that has arrived with a history.

A neat sentence about weight at the front cannot replace the conditions of the particular car and corner.

### Optional engineering: one axle gains what the other loses

Take a deliberately simple vehicle on a flat road. Its mass is 1,000 kilograms, its centre of mass is half a metre above the road, and its wheelbase is 2.5 metres. At rest, its weight is shared equally between the axles. Ignore aerodynamic forces, suspension geometry changes and vertical or pitch acceleration.

Suppose it is braking with a deceleration magnitude of 5 metres per second squared. In this simplified equilibrium, the longitudinal load transferred is mass multiplied by deceleration and centre-of-mass height, divided by wheelbase.[1]

The multiplication is 1,000 times 5 times 0.5, divided by 2.5: **1,000 newtons** of load moves from the rear axle to the front. Newtons measure force; we have not moved 1,000 kilograms of material.

Using gravity as 9.81 metres per second squared, the total supported weight is 9,810 newtons. Each axle began with 4,905. During the stated braking condition, the front supports 5,905 and the rear 3,905. Their sum remains 9,810.

![Illustrative front and rear axle loads before and during a simplified braking condition](figures/braking-loads.png)

*Figure 6.1. Original calculation for the fictional vehicle described in the text. The front gains 1,000 N while the rear loses 1,000 N; total vertical support remains 9,810 N. This is a simplified equilibrium comparison, not a transient suspension simulation or telemetry from a racing game.*

The formula makes the role of the vehicle's proportions visible. Keep the other assumptions fixed and a higher centre of mass increases the redistribution. A longer wheelbase reduces it. Different static weight distributions change the starting axle loads, while a different braking rate changes the transfer.

The calculation does not tell us how quickly a sprung body settles into that condition. Nor does it give the new tyre forces, which still require a model of the tyres. It establishes a constraint that the next calculation has to respect.

### Springs remember the last disturbance

The equilibrium example has politely waited for the complicated movement to stop. A racing game cannot spend the whole lap waiting.

A suspension spring develops force as it is compressed or extended relative to its reference condition. A damper opposes relative motion, reducing the tendency of the sprung system to keep oscillating. This means the response depends on movement as well as position. iRacing's guide explicitly discusses damper effects during transitions such as brake application, brake release and turn-in.[2]

Picture our car coming off the brake just as it begins to turn. The body and wheels are already moving relative to each other. A second disturbance arrives before the first has settled. The simulation must carry those velocities forward; resetting everything to a new static pose would erase part of the event.

That does not mean a game needs to reproduce every suspension joint to create an enjoyable car. It means the chosen representation needs a coherent answer to a change while another change is still happening.

For a small prototype, an engineer might represent the chassis as one rigid body, with spring and damper behaviour associated with wheel contacts. NVIDIA's PhysX vehicle documentation provides a public example of suspension and tyre forces being evaluated and applied to a vehicle body.[3] It is an example of an available architecture, not evidence that *Gran Turismo*, *Need for Speed* or any other named racer uses it.

The representation also has to deal with the edge of contact. A wheel can unload, leave the road and return. It should not continue supplying ordinary road grip just because a remembered surface lies somewhere below it. How contact is found and when forces are permitted affect the response as much as the values chosen for a spring.

### Flat is not the same as settled

Two cars approach the same turn. One leans visibly. The other stays relatively flat. A replay may tempt us to award the second car a certificate of better physics.

But visible roll is only one outcome. Suspension geometry and roll resistance affect the body's motion and how loads are distributed. Tyre behaviour determines what those loads allow. A flatter body can still have substantial outside-wheel loading and can still run out of grip.

Likewise, stiffening a car is not a general-purpose improvement. A change that makes body movement quicker or smaller can alter compliance over a rough surface. What helps one part of a track may make another less forgiving.

The player does not need a complete chassis design course to follow this. The useful habit is to connect a setup change to a behaviour in a particular phase of a corner. A car that turns in willingly but becomes awkward when power is applied has given us more information than a verdict that it handles badly.

For the designer, the same distinction prevents a cosmetic repair from hiding a simulation problem. Reducing visible roll may tidy the picture while leaving an unstable force calculation untouched. Conversely, an exaggerated visual lean can make a stable calculation look clumsy.

### The computer must keep up with its own car

The game advances motion in finite steps. At each step it estimates forces, changes velocities and uses the result to continue the movement. The next estimate starts from that updated state.

An overly large step can miss important changes within a rapid suspension response. A spring may be allowed to move too far before the calculation reacts, after which the correction becomes another disturbance. Numerical behaviour can begin to contribute movement that the intended physical model did not ask for.

One possible response is to perform several smaller physics updates within the time occupied by a rendered frame. The image rate and simulation rate need not match. PhysX's component system also documents targeted substeps, letting selected parts receive smaller time intervals without updating the entire vehicle pipeline at that rate.[3]

For our prototype, imagine sixty displayed pictures per second and four internal vehicle updates during each picture's interval. The hypothetical simulation now takes 240 steps per second. That number is an explanatory choice, not a recommended production setting or a claim about a named game.

Four updates do not prove correctness. They offer more frequent opportunities to respond to change. An engineer would still compare behaviour as the step is reduced, inspect contact transitions and check whether the result agrees with the model's intended conditions. A beautiful 60-frame-per-second display cannot establish any of that by itself.

### A corner has a past

The front of our opening car has begun to run wide. We can now look behind the steering input for an explanation.

The brake release changed the force request and loading. Suspension motion carried forward from the braking phase. The tyres responded to their new conditions, and the simulation had to advance that response consistently. There may be several contributing causes; a captured example and its state data would be needed to distinguish them in an actual build.

The value of the explanation is that the corner no longer begins at the instant the steering wheel turns. It begins with the approach, continues through a redistribution of demands and loads, and leaves the car in a condition that matters for the exit.

This is where racing-game engineering can create something worth learning. A familiar bend can ask a different question because of how the player arrived. The car's behaviour carries consequences from one action into the next.

The road now becomes the other half of that calculation. Its shape decides which changes the car must make, and how soon the driver must commit to them.

### Chapter notes

1. IIT Delhi, [Suspension Systems and Components](https://web.iitd.ac.in/~achawla/public_html/736/15-Suspension_systems_and_components_v2.pdf), slides 37–39, especially Wheel Loads During Braking. The numerical vehicle, assumptions and worked arithmetic are original; the source supplies the braking-force relationship. Load-sensitive capacities in the earlier toy comparison are stipulated, not measured tyre data.
2. iRacing, [Car Setup Guide](https://ir-core-sites.iracing.com/members/pdfs/iRacing_Car_Setup_Guide_20100910.pdf), printed pages 6 and 9–10, Roll Bars, Springs and Dampers. Used for the roles of load distribution and transient suspension response, not as a guarantee that a listed adjustment has the same result in every modern vehicle or simulation.
3. NVIDIA, [PhysX SDK 5.6.1, Vehicles](https://nvidia-omniverse.github.io/PhysX/physx/5.6.1/docs/Vehicles.html), Mechanical Model, Algorithm and Component Sequence, and suspension tuning discussion. Public implementation example for force evaluation and targeted substeps. The sixty-picture/four-update example is original and does not identify any commercial racer's update rate.
4. Sung-Sic Yoo, Pyung-An Kim and Heung-Shik Lee, [Load-Sensitive Tire–Road Friction Modeling and Dynamic Stability Analysis of Multi-Axle Trucks](https://www.mdpi.com/2076-3417/15/22/12269), Applied Sciences 15(22), 12269, 19 November 2025, equation 6. Used for an explicit load-sensitive friction model, not to transfer truck-specific coefficients or claimed validation to a racing car. The 100/130/60-unit comparison is independently stipulated.

## Chapter 7 — A Road Worth Learning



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

## Chapter 8 — Listening for the Limit



The tyres begin to complain before the car looks particularly sideways.

In the corner we are imagining, a change in their sound gives the player a reason to ease the steering. The picture still seems recoverable. By the time a large slide would be obvious, part of the opportunity to make a small correction might already have passed.

The game has told the player something about a calculation they cannot see.

This is a considerable part of a racing game's work. A simulated car may contain changing loads, wheel speeds, contact conditions and forces at several points. A player on a sofa has a screen, some speakers and whatever the controller can communicate. Most of the vehicle has to introduce itself through those few channels.

*Gran Turismo 7* makes the informational purpose explicit in its online manual: its tyre-squeal volume setting is described as helping the player judge grip.[1] An adjustable sound effect is doing more than contributing to the atmosphere. It helps decide which part of the car's behaviour reaches the driver.

### A sound needs something to mean

An engineer building our imaginary racer could attach a looping squeal to any sufficiently sharp turn. The result might sound busy. It would tell the player little about whether the tyres were coping.

A more informative design could use the state of the tyre model: slip, load, road contact and surface type, for example. Changes in those inputs would shape which sound plays and how it changes. The mapping needs to be chosen and tuned; there is no rule that says a simulation variable is already a sound.

Consider two versions of the same prototype. Both produce an equally loud squeal during a large slide. In one, the sound grows in a consistent way as the selected tyre state approaches that slide. In the other, it begins only after the car is already far outside the intended line.

The first offers a cue during the approach. The second announces an outcome. Either may have a place, but they provide different information. A player who can recognise the approach has an earlier opportunity to make a decision.

Now give the prototype four tyres and several sounds. A single loudest-wheel rule might conceal what the others are doing. Simply adding every sound at full level could make the whole car an undifferentiated protest. The designer must decide which distinctions matter and how to preserve them in a mix.

This is an engineering problem with an audible result. The car can have a detailed internal state and still explain it badly.

### Recording is the beginning

Real tyres are not generated from a convenient volume slider. They produce sound through contact with the road, and the recording environment contains far more than the one thing a game needs at that instant.

Polyphony Digital's 2024 sound presentation documents tyre recording in cooperation with manufacturers.[2] That gives us a concrete production task: obtain usable material from a real process. It does not, on its own, establish every rule by which the game later selects and blends those recordings.

Our prototype would still need a path from a changing state to the right part of its sound library. At one speed and surface condition, it might blend between quieter rolling sound and a more stressed tyre layer. At another, it might need different source material. A sudden change in the controlling parameter could require smoothing to avoid an obvious jump between recordings.

These are possible implementation choices, rather than a reconstruction of Polyphony's system. They show why recording a convincing sound and making it behave convincingly are separate achievements.

The same distinction appears in Turn 10's public framing of *Forza Motorsport 3* audio. Mike Caviezel and Greg Shaw's 2010 presentation description connects capture, physics control, tools and implementation.[3] A car recording has to become material that responds to a car being driven.

For the player, that responsiveness helps turn a sound from decoration into something learnable. It has a relationship to an action and to what happens next.

### The engine can drown out the explanation

A race is an unhelpfully crowded place for a quiet warning.

The engine, transmission, surrounding cars, surface impacts and music compete for the same listener. A cue can be present in the audio engine and effectively absent from the player's understanding because another sound conceals it.

Nick Wiswell and Chase Combs describe this problem in the published outline of their *Forza Motorsport 6* mixing talk: a dense race-day soundscape must still leave critical tyre feedback audible.[4] Their stated challenge is more useful than a general demand for better sound. It identifies two desirable results that can interfere with each other.

In our prototype, solving that conflict might involve changing relative levels, separating the useful cue by frequency, reducing another layer at the relevant moment or offering clearer user controls. Each choice has consequences for the overall character of the race.

Making everything louder is a poor solution to a problem caused by everything being loud. The player needs a distinction they can hear.

The manual's separate tyre-squeal control is therefore an interesting design choice. It gives the player some influence over which information is prominent. The resulting mix may depart from the literal level a microphone would capture inside a particular car. That does not automatically make the cue less useful; literal reproduction and usable feedback are related ambitions with different tests.

### The sophisticated path can be the wrong one

There is a revealing sequence in Polyphony's 2024 presentation. After a first attempt at routing sounds through an Ambisonics system, a slide attributes a complaint about the player engine's blurred sound to sound designer Masao Kimura. A later routing diagram separates the player's engine from that Ambisonics path.[2]

Ambisonics is a way of representing a spatial sound field. We do not need its mathematics to follow the production decision: a broader audio-system ambition had to accommodate a sound whose clarity mattered in its own right.

The slides document a particular problem and a revised arrangement. They do not let us reconstruct a private meeting or claim that every listener experienced the same issue. The engineering lesson is the visible trade-off. Routing different sounds differently can preserve a distinction that a more uniform system loses.

That matters for a book about racing games because a player is constantly extracting meaning from a crowd of effects. The number of audio channels is less revealing than whether an approaching rival, a gear change or a developing loss of grip remains intelligible when the race becomes busy.

### A wheel can be strong and say less

Force feedback adds another route from simulation to player. Instead of only hearing or seeing a response, the player feels torque at the steering wheel. That torque can change as the simulated steering system and tyre interaction change.

It still has to pass through a device with finite capabilities and settings. A large range of calculated forces can be scaled into the smaller range the wheel is asked to produce. Choose the scaling poorly and different large requests all reach the same maximum output.

iRacing's calibration documentation calls this clipping and explains that it loses force-feedback resolution when the wheel cannot represent an additional demand.[5]

Imagine a simple output channel with a maximum of ten arbitrary units. Three moments in our invented corner request twelve, fifteen and eighteen after gain has been applied. A hard limit delivers ten for all three. The signal feels strong but no longer distinguishes those moments.

Reduce the gain so the same underlying changes map to four, five and six, and the channel can preserve their differences. This teaching example is not a recommended wheel setting, a torque measurement or a claim that lower gain always gives a better experience. It illustrates why strength and information can come apart.

A different mapping might improve small cues on one device while compressing larger changes. Filtering might remove unwanted chatter while also softening an event the player wanted to feel. The whole path matters, including the game, the wheel's own settings and the hardware response.

This gives us a better question than which wheel feels heaviest: which changes can the player distinguish, and which of those changes help them drive the car the game actually simulates?

### Vibration needs a vocabulary

A vibrating gamepad cannot reproduce a steering wheel's sustained directional torque in the same way. It can still communicate events or changes through patterns the player learns.

For our prototype, we might use a short pulse for a kerb contact and a different, sustained pattern for a selected slipping condition. The success of the design would depend on whether those patterns remain distinguishable during play. Two meaningful events mapped to the same indiscriminate buzz may feel energetic while explaining little.

The mapping also needs to remain honest about what it represents. A rumble derived from a rear-wheel slip estimate is an engineered cue to that estimate. It is not the driver's body experiencing the actual sideways acceleration of a car.

This leaves room for different ambitions. One game might emphasise readily recognised events. Another might preserve subtler variation in a continuous signal. A more elaborate mapping is only useful if its distinctions survive the hardware and the circumstances in which the player receives them.

Nor should an important cue become available only through one sensory channel. A player may use a controller without the relevant effect, turn vibration down or be unable to hear a quiet tyre layer. The design can offer related visual or audible information without pretending that each channel delivers exactly the same sensation.

### The camera chooses a witness

The camera decides which relationship the eye can follow.

A view fixed tightly to the car body makes the road move around that body. A view stabilised differently can make the body's motion more obvious. A chase camera may reveal the angle between the car and its path while changing the apparent scale and timing of that movement. None gives an unmediated view of the underlying numbers.

Suppose our prototype follows the vehicle's heading with a small delay. The car can begin rotating before the camera fully catches up. That may help communicate the movement. Too much delay could make the same correction difficult to judge. A body roll that helps one player read the tyres might distract another from a braking marker.

This is why camera shake should not receive automatic credit for realism. It can make an impact conspicuous and can also interfere with seeing where to go. The right amount depends on what information the event needs to convey and how quickly control must continue afterwards.

The camera belongs in the feedback discussion because it can change the apparent meaning of an unchanged vehicle response. A comparison between driving models becomes unreliable if one game is viewed from a stable cockpit and another through an aggressively moving chase view, with no account of that difference.

### A short delay can change the conversation

The player is part of a loop: act, receive a cue, adjust. The cue's timing affects the next adjustment.

In an illustrative prototype, the vehicle state is updated several times while an audio control value is refreshed less often and then smoothed. The sound therefore follows a processed version of the state. Smoothing can prevent an ugly jump, but a heavily delayed cue may describe a condition that the driver has already changed.

The player might then add a correction in response to old information, hear a later change, and correct again. A feedback channel can contribute to a difficult control loop even when each individual effect sounds pleasant in isolation.

An engineer can inspect that timing by recording the simulated event and the output command on the same clock. A player-facing experiment would need to go further and measure what was actually heard, seen or felt. A software timestamp alone cannot establish the delay at someone's hands.

![Illustrative paths from vehicle state to player cues and the next input](figures/feedback-paths.png)

*Figure 8.1. A proposed feedback design, not a commercial engine diagram. Audio, wheel or gamepad output and camera response each transform selected parts of the vehicle state. Their combined information informs the next input. No measured latency or equivalence between devices is implied.*

### Hearing a reason to change

Return to the tyre sound at the start of the corner.

Its value depends on a chain of decisions. The simulated condition must produce a meaningful change in the cue. That change must survive the mix and the output device. It must arrive while there is still a useful decision to make. The player must be able to connect it to what the car does.

A recorded comparison could investigate those relationships, but it would need the car, track, game version, assists, camera, audio settings and device configuration to be stated. Without them, a claim that one setup teaches more than another may simply describe two different experiences.

The strongest feedback system is not necessarily the one that produces the largest sensation. It is the one whose distinctions remain useful when the player needs them.

The tyres complain. This time the sound is part of the driving, rather than an accompaniment to discovering where the wall is.

### Chapter notes

1. Polyphony Digital, [Gran Turismo 7 Online Manual, Options](https://www.gran-turismo.com/us/gt7/manual/option/01), Sound Volume, Tire Squeals; checked through the indexed official text on 7 December 2026. Establishes the manual's stated purpose of the control, not a measured learning benefit or the exact mapping used by every game version.
2. Polyphony Digital sound team, [Gran Turismo 7: Sound Design of the Real Driving Simulator](https://cdn.polyphony.co.jp/GDC_2024_GT7_SOUND.pdf), GDC 2024, slide 36 on tyre recording and slides 66–76 on spatial-audio trials and final routing. Slides 36, 67, 75 and 76 were visually inspected. The chapter paraphrases the documented clarity problem without reconstructing dialogue or an unobserved meeting.
3. Mike Caviezel and Greg Shaw, Turn 10 Studios, [Forza Motorsport 3 Audio: Design, Process and Pipeline](https://gdcvault.com/play/1013160/Forza-Motorsport-3-Audio-Design), GDC Canada 2010. Only the published session description is used for its stated capture, physics-control and tools questions; it is not presented as a reviewed transcript or proof of a particular algorithm.
4. Nick Wiswell and Chase Combs, Turn 10 Studios, [Simulating the Race Day Experience: Mixing Forza Motorsport 6](https://gdcvault.com/play/1023324/Simulating-the-Race-Day-Experience), GDC 2016. Published session description, identifying the balance between race-day density and useful tyre feedback. The prototype mix choices in this chapter are original examples.
5. iRacing, [Controller Setup and Calibration](https://support.iracing.com/support/solutions/articles/31000133335-controller-setup-and-calibration), Force Feedback, page marked modified 9 September 2025, accessed 7 December 2026. Used for the definition and informational cost of clipping. The ten-unit channel and gain example are original; no hardware purchasing recommendation or comparison test is implied.

## Chapter 12 — Permission to Crash



The wall beside the other car is suddenly useful.

In the imagined race we are about to examine, there is room to pass. There is also room to move a little closer, make contact and leave the rival with rather less road than they wanted. A decision that would ruin a clean race can become the point of a different kind of racing game.

Burnout 3: Takedown makes that invitation explicit. Its rules reward taking rivals out, and its crashes can leave the player with another action to attempt through Aftertouch. Even a wreck can remain part of the contest.[1]

A detailed account of tyres can tell us a great deal about a racing game and still leave much of its entertainment unexplained. Burnout makes that gap wonderfully conspicuous. It asks the car to do something that a clean racing line would normally discourage.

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

An impulse changes momentum. A sideways push can redirect a car, and a push applied away from its centre of mass can also turn it. The tyres, suspension, barrier and other vehicle complicate what happens next. Even a plausible physical response leaves the game with a separate decision: what does the result count for?

Suppose our illustrative rival is pushed into a barrier. The physical system may resolve the original contact, the resulting rotation and the second collision. The game rules also need a way to recognise an outcome and attribute it. Was the relevant vehicle a rival? Did it actually wreck? Is this event eligible for a reward in this mode?

An implementation could keep information about recent contacts to help decide responsibility. It might apply further conditions or assistance to achieve the intended experience. Those are possible design choices in our model. The history length and eligibility conditions would be design decisions for that prototype.

There is a useful constraint even at this abstract level. One extended scrape may generate many contact reports. If the game interprets every report as a fresh success, the player could receive several rewards for one event. Whatever the actual architecture, the result needs to have a coherent identity.

For a small prototype, an engineer could record the start of an eligible wreck, award its result once, and separately allow further physical contacts to continue. That is one illustrative way to express the rule. The interesting principle is that repeated physical activity and repeated gameplay credit are different responsibilities.

![Conceptual consequences of one impact](figures/crash-consequences.png)

*Figure 12.1. An illustrative impact has physical, gameplay and presentation consequences. Each contributes to the readable result and the player's next decision. The branches show responsibilities rather than Criterion's implementation or a required order of execution.*

### The crash has to be worth looking at

Ward's 2004 interview also described an explicit cinematic ambition. Criterion had rewritten camera, particle and deformation systems, he said, to produce the kind of car destruction the team admired in films.[2]

The engineering has a visual purpose. A collision can be detected and resolved correctly while remaining difficult to read. The car may be behind another vehicle. The camera may face the wrong direction. Effects may conceal the most important instant. The player can understand that something happened without understanding what they did to cause it.

The presentation needs to make a result legible at the pace the game encourages. Sound can establish the instant of impact. Motion can show a change of direction. Damage can distinguish a wreck from a harmless brush. A camera choice can direct attention towards the consequence the game wants the player to notice.

Improving the physical calculation alone may leave these problems untouched. The player needs to understand the consequence as well as receive it.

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

A spectacular crash can be a very social event. In a shared race, the rival responsible may be close enough to enjoy your expression. The same few seconds can provide a tactical success, a setback and something worth arguing about before the next corner. The people playing bring meanings that no collision solver needs to calculate.

Engineering gives that activity a dependable form. It establishes what counts as a success, how a setback unfolds and how quickly there is something else to attempt. A dramatic impact can become part of the conversation because the game makes its significance readable.

There is plenty here for a technical reader to admire. Geometry, timing, rules, attribution and presentation have to agree while the screen is filling with disorder. The point of organising those responsibilities is to give the player a clear next decision.

Return to the imagined wall. A rival is beside you. Passing is possible. So is moving closer.

The game has made the second option intelligible. Now the sensible thing to do can be gloriously unreasonable.

### Chapter notes

1. Electronic Arts, [Burnout 3: Takedown, PlayStation 2 manual, archived scan](https://manuals.plus/m/bc816e0d9c3ac412d64e9fb5376be34e519274dbdc88a0fe583820d8cc2d5c70_optim.pdf), Playing the Game, Risk versus Reward, Aftertouch and Crash Events. The sample avoids exact button mappings, numerical rewards and assumptions about internal update order.
2. Alex Ward, interview with GameSpot staff, [Burnout 3 Q&A](https://www.gamespot.com/articles/burnout-3-qanda/1100-6089105/), 11 February 2004. Used for his stated relationship between online interference and aggressive driving, and his account of changes to camera, particle and deformation systems. This is a pre-release statement of direction.
3. Erin Catto and contributors, [Box2D documentation: Overview](https://box2d.org/documentation/index.html), sections on bodies, shapes, contacts and events, accessed 7 December 2026. A public example of the distinction between simulation information and application behaviour. It does not document Criterion's engine.
4. Erin Catto, [Continuous Collision](https://box2d.org/files/ErinCatto_ContinuousCollision_GDC2013.pdf), GDC 2013, opening slides on discrete steps and tunnelling, then time-of-impact methods. The distance travelled per update is an original illustrative calculation.
5. PlayStation Blog staff, [Classic Levels Deconstructed: Burnout 3: Takedown's blistering Alpine track](https://blog.playstation.com/archive/2017/08/31/classic-levels-deconstructed-burnout-3-takedowns-blistering-alpine-track), 31 August 2017, including recollections from Alex Ward and Chris Walley. Used for attributed accounts of scale, presentation and track streaming.
6. Matthew Harris, Criterion Games, [Vehicle Feel Masterclass: Balancing Arcade Accessibility with Simulation Depth](https://media.gdcvault.com/gdc2018/presentations/Harris_Matthew_VehicleFeelMasterclass.pdf), GDC 2018. A later cross-project account of physical simulation, assists and camera responsibilities; it is not treated as Burnout 3 source-code documentation.
