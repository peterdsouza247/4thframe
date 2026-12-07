# Every Frame Counts: Not Pulling Punches

## Chapter 4 — The Punch Has Two Shapes

Peter Brendan

*Working manuscript draft, 7 December 2026. The opening, collision examples and figure are original explanatory models; notes identify documented rules and changes.*

The fist has reached the face. The game remains unconvinced.

Imagine pausing an exchange just as a punch appears to brush an opponent's jaw. No hit reaction follows. A moment later, another attack seems to touch an extended sleeve and produces a definite impact. The first result looks stingy; the second looks generous.

Neither verdict can be settled by counting the visible knuckles. We need to know what the game tests for contact at that instant, and what it allows that contact to do.

The artist's fist and the rules' attack can share a purpose without sharing an outline.

### The part that can hit and the part that can be hit

Capcom's lesson on boxes distinguishes three jobs: an attack region that can connect, a vulnerable region that can receive an attack, and a body-collision region that keeps fighters from simply occupying each other. Its examples call these hitboxes, hurtboxes and collision boxes.[1]

The names are worth learning because they stop one vague word, “collision,” from doing too many jobs. A character can extend something that is vulnerable without letting an opponent walk through their torso. An attack can reach a target before the fighters' bodies meet.

For an original prototype, imagine two rectangles. One belongs to an active punch; the other marks the opponent's hittable area. At an update when the rectangles overlap, the prototype has found a candidate strike contact. It must still check the rules that decide whether this candidate is valid and what result it produces.

Those rectangles are an authored gameplay representation. The renderer does not have to inspect the colours of the glove or ask whether a highlighted fold in the opponent's jacket counts as flesh. An artist can draw a wonderfully elaborate sleeve without obliging the combat system to litigate every thread.

The simplicity of the shape does not imply simplicity of design. Its size, placement and timing determine what players can trust. A small change near its front edge can decide whether a familiar response reaches, misses or exposes the responder.

### Time gives the shape its meaning

A punch need not threaten damage throughout its visible motion.

The arm moves into position, the attack becomes capable of connecting, and the character finishes the action. The familiar division is startup, active frames and recovery. Capcom's attack-composition lesson uses that sequence, while also describing attacks with separate active intervals.[2]

Keep one point in view: the picture can continue moving after the attack region has stopped being active. A fist can still be visibly extended while no fresh strike is being offered by it. That is one reason a paused image can be a poor account of what the rules are doing.

Our figure follows an invented punch through three instants. The vulnerable region changes with the pose. The strike region appears only in the middle panel. The body region does a different job throughout.

![Original three-instant schematic separating vulnerable, active strike and body regions](figures/punch-regions.png)

*Figure 4.1. Three selected instants in an invented punch. The pale vulnerable region follows the extended arm, the hatched strike region exists only at the selected active instant, and the dashed body region keeps a separate role. These are original shapes for explanation, not extracted game data, a full animation or a claim that every fighter uses rectangles.*

Now put an opponent in front of that punch. On the startup instant, our prototype has no active strike region to compare with the target. At the active instant, there may be valid overlap. At the recovery instant, the arm may remain vulnerable even though the strike region is gone.

The player can experience all three as one flowing movement. The combat rules need the distinctions. They determine when an attack threatens and when its owner has committed a limb that somebody else can reach.

### An arm can be an invitation

A long limb makes this separation unusually easy to appreciate.

Capcom uses Dhalsim's stretching limbs to explain a distinction between ordinary vulnerability and throw eligibility: in its example, the extended limb can be struck, while the throw-related target remains near the body.[1] It is a more useful observation than simply declaring that Dhalsim has long range. The range brings a relationship between what he can reach and what an opponent may reach in return.

For our prototype, give a long punch a vulnerable extension that lasts after the strike region disappears. An opponent can now hit that extension without reaching the attacker's torso. Shorten that vulnerable extension sooner and the same answering attack may miss. The visible character positions have barely changed; the opportunity has.

We will use precisely that relationship in the next chapter's discussion of spacing. There is no need to assume that every outstretched limb is equally punishable. The authored regions and the instant of the response decide whether this particular invitation exists.

A weapon introduces another possible design. The blade might carry an attack region without the same vulnerable coverage as an arm. An effect might carry a strike without being a target at all. These are choices for a combat designer, not conclusions we can obtain from the fact that an image looks sharp or fiery.

### Overlap begins a decision

Return to the two overlapping rectangles. A naive prototype might immediately subtract health whenever it sees them overlap.

On the next update they still overlap. Subtract health again. Continue until the punch withdraws. We have accidentally designed a remarkably efficient punch and a rather short round.

To obtain one hit from that attack, the prototype needs additional state. It could remember which opponents the current attack instance has already struck, and reject another result for the same instance. A multi-hit attack could deliberately create further eligible strikes under its own rules. The geometry alone cannot tell those cases apart.

Other checks can change the result. Is the target eligible for this attack type? Is the target guarding appropriately? Does the current state grant protection against this kind of strike? Do the rules produce a hit, a blocked impact, a clash or no accepted contact?

These questions should stay distinct from the arithmetic of overlap. A target may be inside the region but protected by a rule. A target outside every relevant region has supplied a different reason for the miss. Both can leave the health bar unchanged; they need not mean the same thing.

Ordering also matters. Suppose both fighters offer valid attacks during the same update. A prototype that resolves one fighter completely before checking the other can accidentally grant the first one a permanent privilege. Another design might gather candidate contacts before resolving their consequences, then apply explicit rules for simultaneous events. Either approach needs a deliberate answer to the contest it creates.

This is an implementation problem with a visible sporting consequence. Players need to be able to learn the game's answer rather than discover that one side silently gets first refusal because a loop starts there.

### The edges are game design

An attack region is a parameter a developer can adjust while preserving much of the visible performance.

Dan's March 2022 *Street Fighter V* adjustments are a compact example. The official list separately extends a standing light kick's hitbox, repairs a discrepancy in a crouching heavy kick's recovery hurtbox, and changes the hitstop of an uncharged Haoh Gadoken from 12 to 15 frames.[3] These are distinct controls over reach, vulnerability and impact timing. They are not all synonyms for making an animation bigger.

The patch list does not establish that the visuals stayed identical, or show us every implementation detail. What it does show is that the developer describes these properties separately. A balance change can alter where an action works or how its contact is presented without being adequately explained by its damage number.

The same separation creates a responsibility. If the active region reaches far beyond what the picture suggests, an opponent may struggle to understand the danger. If a visibly exposed limb is protected in a surprising way, a plausible response can feel dishonest. Consistency helps players build expectations; exceptions need enough information to become learnable.

Perfectly tracing every visible outline is not automatically the best answer. A fluttering costume could otherwise create rapidly changing opportunities that communicate little. The useful question is which representation makes the intended contest dependable and readable.

### A small pause can make a large impact

Contact has to become an event the player can perceive.

Capcom's explanation of hitstop distinguishes a brief pause around impact from hitstun or blockstun, the restrictions that follow a hit or blocked attack. The lesson presents the pause as a way to help communicate contact and weight.[4]

The distinction is easy to lose when watching at normal speed. A defender who remains unable to act after the impact and two characters briefly pausing at contact are different parts of the event. Extending one need not mean extending the other in the same way.

In our prototype, an accepted strike produces a bundle of information: who attacked, who was struck, where the contact happened and what the combat rules decided. The presentation can use that result to select a sound, spark, reaction and brief pause. Those outputs should agree about the event they are explaining.

A blocked attack should not casually borrow all the signals of a clean hit if the player needs to distinguish them immediately. A spark at an unrelated location can make correct collision feel incorrect. An especially grand sound is poor compensation for a contact whose cause remains mysterious.

Hitstop also requires the engineer to specify what continues during the pause. Does the prototype keep reading inputs? Do its command timers advance? Which motions are frozen, and which visual effects continue? A pause in selected action does not require the entire application to stop working.

That reconnects contact to the previous chapter. An image can look still while the input system continues receiving information. Whether the combat rules retain or use that information is another explicit choice. We cannot infer it simply from the absence of visible movement.

### More detail does not remove the contract

Sprites and three-dimensional characters can both conceal an authored contact system beneath the picture. A 3D renderer does not require combat to test every triangle of a character's skin. A 2D presentation does not require one fixed rectangle for a whole fighter.

For a developer, the choice concerns what the game needs to decide, how accurately it needs to decide it and how much work the representation costs. A simple shape can be moved, resized or replaced across an action. A more elaborate representation can still be poorly matched to what the player sees.

The interesting relationship is therefore not a ladder from crude old graphics to physically inevitable modern contact. It is an agreement between authored rules and visible explanation. More detailed art can enrich the performance while leaving that agreement just as necessary.

This is why a useful investigation of our opening punch needs more than one attractive screenshot. We would want the relevant instant, the action state, the collision representation where available and the rule that accepted or refused the contact. A screenshot can demonstrate what appeared confusing; it cannot disclose all of those facts on its own.

### The fist earns its verdict

Replay the imagined exchange with its rules visible. At the apparent brush against the jaw, the punch's strike interval has already ended. In the second event, a valid strike region reaches a vulnerable extension of the opponent's arm. The torso never needed to be touched.

Those are stipulated answers for our example. A real game's disputed contact still needs its own evidence. The value of the model is that it makes the questions specific.

The punch has a shape the player reads and a shape the rules use. It also has a schedule. When all three support the same contest, players can become surprisingly good at seeing opportunities without ever seeing a box.

The small step backwards in the next chapter will depend on exactly that knowledge.

### Chapter notes

1. Capcom, [SF Seminar, Hour 7: The Basics of Boxes](https://game.capcom.com/cfn/sfv/column/131422?lang=en), Types of Boxes and Dhalsim example. Indexed primary text checked 7 December 2026; direct retrieval was unavailable. Used for the stated roles and the named limb-versus-throw distinction, not universal shapes or undisclosed engine structures.

2. Capcom, [SF Seminar, Hour 9: The Basics of Attacking: The Basics of Attack Composition](https://game.capcom.com/cfn/sfv/column/131432?lang=en), The Attack Process and Attacks with Multiple Hitboxes. Indexed primary text checked. The figure and prototype rules are independently authored and do not reproduce Capcom's diagrams.

3. Capcom, [Dan, Adjustments CE202203 Ver.](https://game.capcom.com/cfn/sfv/adjust/ce202203/dan?lang=en), Standing LK, V-Skill II Crouching HK and V-Trigger I Haoh Gadoken (Uncharged Version). Indexed official text checked. Dated change list; no claim of unchanged animation, a measured effect in play or present-day frame data.

4. Capcom, [SF Seminar, Hour 11: The Basics of Attacking: Damage Part II](https://game.capcom.com/cfn/sfv/column/131545?lang=en), Hit Stop/Block Stop. Indexed primary text checked. Supports the distinction between impact pause and subsequent action restriction. The chapter's event handling, duplicate-contact prevention and simultaneous-resolution designs are original proposals, not accounts of Capcom's code.
