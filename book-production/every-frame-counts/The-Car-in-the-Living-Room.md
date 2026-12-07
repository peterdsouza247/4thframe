# Every Frame Counts: The Illusion of Speed

## Chapter 4 — The Car in the Living Room

Peter Brendan

*Working manuscript draft, 7 December 2026. Controller examples and response curves are original explanatory models; notes identify documented features and changes.*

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
