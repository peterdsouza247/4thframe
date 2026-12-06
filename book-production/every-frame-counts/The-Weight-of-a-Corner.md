# Every Frame Counts: The Illusion of Speed

## Chapter 6 — The Weight of a Corner

Peter Brendan

*Working manuscript draft, second batch, 7 December 2026. The corner, vehicle and numerical example are illustrative. No named game's telemetry or private implementation is reconstructed.*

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

The next problem belongs to the senses. The computer can calculate a change at four wheels. The player, sitting in a chair, needs some way to notice it before the scenery becomes a barrier.

### Chapter notes

1. IIT Delhi, [Suspension Systems and Components](https://web.iitd.ac.in/~achawla/public_html/736/15-Suspension_systems_and_components_v2.pdf), slides 37–39, especially Wheel Loads During Braking. The numerical vehicle, assumptions and worked arithmetic are original; the source supplies the braking-force relationship. Load-sensitive capacities in the earlier toy comparison are stipulated, not measured tyre data.
2. iRacing, [Car Setup Guide](https://ir-core-sites.iracing.com/members/pdfs/iRacing_Car_Setup_Guide_20100910.pdf), printed pages 6 and 9–10, Roll Bars, Springs and Dampers. Used for the roles of load distribution and transient suspension response, not as a guarantee that a listed adjustment has the same result in every modern vehicle or simulation.
3. NVIDIA, [PhysX SDK 5.6.1, Vehicles](https://nvidia-omniverse.github.io/PhysX/physx/5.6.1/docs/Vehicles.html), Mechanical Model, Algorithm and Component Sequence, and suspension tuning discussion. Public implementation example for force evaluation and targeted substeps. The sixty-picture/four-update example is original and does not identify any commercial racer's update rate.
4. Sung-Sic Yoo, Pyung-An Kim and Heung-Shik Lee, [Load-Sensitive Tire–Road Friction Modeling and Dynamic Stability Analysis of Multi-Axle Trucks](https://www.mdpi.com/2076-3417/15/22/12269), Applied Sciences 15(22), 12269, 19 November 2025, equation 6. Used for an explicit load-sensitive friction model, not to transfer truck-specific coefficients or claimed validation to a racing car. The 100/130/60-unit comparison is independently stipulated.
