# Every Frame Counts: Not Pulling Punches

Peter Brendan

## Working manuscript

Working draft through batch four, 7 December 2026

This manuscript currently contains chapters 3, 4, 5, 6, 7 and 8 in the planned reading order. The other chapters, introduction and ending are not yet drafted. Chapter numbers are retained from the agreed contents plan.

## About the examples

Unattributed exchanges, prototype implementations and worked numerical timelines are explanatory models. They are not reports of a captured match, telemetry from a named vehicle or access to a commercial game's source code. Dated developer accounts and published rules are identified in each chapter's notes. Version-specific gameplay validation remains part of the publication work.

The text stands on its own when an optional engineering passage is skipped.

## Chapter 3 — I Pressed the Button



The button has a witness.

In the input history beside our imaginary match, the punch appears exactly where the player expects it. On the stage, their fighter does nothing useful. The opponent attacks again.

“I pressed it” is a reasonable objection. It is also the beginning of the investigation. A record of the press establishes that something reached the game. It does not, by itself, establish that the requested attack was allowed to begin.

Suppose our fighter was still recovering from a blocked attack. Their hand had finished punching, but the action had not yet returned control. The next press arrived during that restriction. Our explanation now has a place to look: the relationship between a command and the moment the character can use it.

There can be a perfectly healthy button between an impatient player and a perfectly legal disappointment.

### A press is an event; a held button is a condition

Start with a deliberately small distinction. A button can be down now without having been pressed now.

Imagine a game that begins one punch whenever it detects a transition from up to down. Holding the button through six updates produces one press, followed by five updates in which it remains held. A different rule could repeat an action while the button is down. Both rules can receive the same hardware values and produce different behaviour.

The same question arises on release. A control scheme may use the transition back to up as meaningful information, or ignore it for a particular action. The hardware has reported a change; the game still has to decide what that change means. Repeatedly holding something harder does not create additional transitions. The controller is not negotiating.

Below this rule sits a chain of reporting and processing. The device detects a change, software makes it available, and the game incorporates it into an update. Those stages need not happen together. Unity's Input System 1.11.2 provides a public implementation example: events are queued, then processed according to the configured update mode. Its documentation distinguishes queued events from their later consumption.[1]

That example matters because “the game read my input” can conceal several different timestamps. The physical press, the event's recorded time, the update that processes it and the first visible consequence answer different questions. None should silently stand in for all the others.

For the rest of this chapter, our invented fighter uses discrete simulation ticks: numbered updates of its rules. Where we need a real-time scale, it runs at sixty ticks per second, making each tick about 16.7 milliseconds. Those are assumptions for the explanation. A controller's reporting rate, a game's rule updates and a display's image rate are separate quantities.

### Directions form a sentence

A normal attack may require one button. A motion command asks the game to recognise a short history.

For a quarter-circle towards the opponent followed by punch, the useful information includes the order of the directions and the position of the button within that order. A final picture of “forward plus punch” cannot reveal whether the preceding motion was completed. The game needs some memory of what happened before.

Capcom's command lesson uses Ryu's Hadoken to explain ordered directions followed by a button, and contrasts motion commands with commands that require holding a direction first. It also discusses timing leeway. The published lesson describes particular conventions; it does not supply one recognition window for every fighting game.[2]

Consider two imaginary histories. One contains down, down-forward, forward, then punch. The other contains down, punch, down-forward, forward. They end with similar hands and may look almost identical at full speed. Our recogniser can accept the first and reject the second because the order is part of the request.

The required directions are usually described relative to the opponent. Forward means towards them. A player who changes sides therefore needs to distinguish a motion they remember in screen coordinates from a command expressed in fighting coordinates. How a particular game handles a side change during a command is a further rule, not something the arrows alone settle.

Recognition also needs a policy for ambiguity. Suppose a history qualifies for both a special move and another command. One action must win, or the rules must specify how they coexist. A priority list is one possible solution. Capcom's March 2022 Dan adjustments offer a concrete example of priority being a design parameter: Koryuken's command priority was raised above Danretsuken's.[3]

That is a particularly useful kind of patch note. It shows how a player can receive a different move without a button having vanished. The interpreter has selected a different meaning from the history it was given.

### Two kinds of memory

There are two separate conveniences we should avoid bundling under “the buffer.”

The first lets the game recognise a command across time: those directions belonged to one motion. The second can retain a recognised request until a permitted execution time: that motion was valid, but the character cannot act quite yet.

Our prototype can have either, both or neither. Making command recognition generous does not automatically let attacks begin during recovery. Keeping a pending request does not repair a motion that the recogniser never accepted.

Return to the punch in the opening input history. Give the fighter a recovery period that ends just before tick 12. At tick 12 they may start a fresh attack. Now invent a simple execution buffer: a recognised punch remains pending for its receipt tick and the next two ticks. If it becomes legal during those checks, execute it once and remove the request.

These numbers are deliberately small enough to follow. They are not settings taken from a released game.

| Received request | Buffer rule in this model | Result at tick 12 |
|---|---|---|
| Punch at tick 8 | Retained through tick 10, then expires | No pending punch remains |
| Punch at tick 10 | Retained through tick 12 | Punch begins when recovery ends |
| Punch at tick 12 | Legal on receipt | Punch begins immediately in this update |

At tick 10, the player pressed earlier than the action began, yet the game produces the attack at the first permitted moment. The buffer has made the transition more forgiving without shortening the original recovery.

The press at tick 8 was also early. That request was simply too old by the time it could be used. An input-history display can show both presses faithfully while their consequences differ.

A longer buffer changes the bargain. It can accept a wider range of early requests, but it can also carry an old intention into a situation the player now wants to handle differently. If our fighter is suddenly allowed to act, the stored punch may emerge when the player would rather defend. A developer must decide how requests expire, whether new ones replace old ones and which changes of state clear them.

“Remember more” is therefore a design choice with consequences, rather than a free improvement in responsiveness.

### Permission can change inside an action

So far our fighter waits for recovery to finish. Fighting games can also allow particular transitions before an action completes.

A cancel is such a permission: under specified conditions, one action can be interrupted by another. Its existence does not mean the character is generally free. An attack might permit one follow-up on contact while refusing an unrelated normal attack. A valid request for the wrong destination still goes nowhere.

Capcom's cancel lesson makes this distinction concrete by describing predetermined normal moves that can transition into special moves, with timing around contact. Its rules should be read in their stated Street Fighter context, rather than promoted into a universal cancel system.[4]

For our prototype, picture three possible checks on the same recognised special. While standing ready, the fighter may begin it. During ordinary recovery, the request must wait or expire. During an authorised cancel interval, it may replace the current action. The command recogniser can return the same answer in all three cases. The character state supplies different permission.

This separation is useful to an engineer because it localises the failure. A diagnostic display could show the recent inputs, the recognised candidate, the current action, the pending request and the reason execution was refused. It would distinguish “motion not recognised” from “recognised, but no legal transition.” A display that merely says “no attack” has hidden the interesting part.

For a player, the same distinction explains why copying a command from a move list can be insufficient. The missing information may be when that command is usable. We will develop the consequences for connected attacks later; here the essential point is that a move list describes requests, while the action rules govern their opportunities.

### Easier to ask is still worth having

Changing the command can remove a real obstacle.

*Street Fighter 6*'s official manual distinguishes its Classic six-button layout from Modern controls, which offer simplified special-move inputs.[5] That changes the physical work needed to request an action. It can let a player spend more attention on selecting an answer instead of assembling the motion for it.

The other decisions remain. A simplified request still needs an appropriate range, a legal state and a useful time. The strategic value of easier access depends partly on what the player can now do with it. That deserves more consideration than treating execution difficulty as either the whole game or an inconvenience with no effects.

For our input investigation, the important change is precise: the recogniser has less complicated work to ask of the player. The recovery and transition rules are separate parts of the design. Claims about the exact competitive consequences need the specified game, control scheme and situation.

### The action can begin before the player sees it

Permission is not the end of the chain.

Once the rules begin an attack, they must produce a state that the presentation can show. A new image is prepared, submitted and eventually displayed. The player observes that image through their own screen and settings. Even a command executed at the first legal simulation update cannot become visible before the presentation carries its consequence to the eye.

This creates a trap in casual diagnosis. A character that appears to hesitate might be waiting for permission, waiting for an input update, or already moving in the rules while the visible image has yet to catch up. Those explanations require different evidence. A recorded input sequence and an internal state trace answer one set of questions; a measurement from physical press to changed display answers another.

A higher number printed on a monitor box cannot, by itself, describe that whole path. Nor does a clean input history establish a fast path from hand to screen. The timestamps need meanings before their differences can mean latency.

Online play adds another set of constraints, including what happens when an opponent's information arrives late. We will return to that in the networking chapter. We do not need it to explain why a local game can register a press and decline the action.

### The witness has more to say

Replay the opening situation in our imaginary game with one detail changed. The player waits until tick 10 to press. The request survives until tick 12, recovery ends, and the fighter starts the punch.

The improvement is not that the player finally became persuasive enough for the controller. Their timing now fits the rules that connect receipt to execution.

That changes what can be learned from a failed action. An absent press, an incomplete motion, an expired request, a denied transition and a delayed image are different events. “I pressed the button” can be true in several of them. Useful feedback helps the player discover which one happened.

And an attack that successfully begins still has another appointment to keep. The opponent must be somewhere it can hit.

### Chapter notes

1. Unity Technologies, [Input events, Input System 1.11.2](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/Events.html), particularly Processing events and Capturing Events. Public implementation example of queued events, update cadence and traces; not an account of a named commercial fighter's engine. The numbered fighter and buffer policy in this chapter are original explanatory designs.

2. Capcom, [SF Seminar, Hour 6: The Basics of Commands](https://game.capcom.com/cfn/sfv/column/131406?lang=en), The Structure of Commands and How to Perform Them. Indexed primary text checked 7 December 2026; direct retrieval was unavailable. Used for ordered commands and the distinction between motion and charge requirements. The lesson's timing values and generalisations about charge are not adopted as current or universal rules.

3. Capcom, [Dan, Adjustments CE202203 Ver.](https://game.capcom.com/cfn/sfv/adjust/ce202203/dan?lang=en), Koryuken command-priority entry. Indexed official text checked; this identifies a documented March 2022 change, not a capture of the resulting behaviour or a current priority table.

4. Capcom, [SF Seminar, Hour 14: The Basics of Combos: Cancels](https://game.capcom.com/cfn/sfv/column/132455?lang=en), listed cancel conditions. Indexed primary text checked. Used for selective transition permissions, not a universal list of legal cancels or an independently verified origin story.

5. Capcom, [Street Fighter 6 Official Web Manual, Basic Fighting Ground Controls](https://game.capcom.com/manual/SF6/en/ps5/page/2/3), Modern Controls and Classic Controls, indexed official text checked 7 December 2026. Supports the control distinction; no measured execution-time or competitive advantage is asserted.

## Chapter 4 — The Punch Has Two Shapes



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

## Chapter 5 — Just Out of Reach



The punch misses by so little that it looks like a mistake by both players.

One has attacked empty space. The other has apparently spent a perfectly good opportunity walking backwards. Then a kick connects, the attacker folds, and the small retreat begins to look rather more purposeful.

In this imagined exchange, the retreating player has done three things: encouraged an attack, avoided its reach and answered while the opponent was still committed to finishing it. The most important movement may have taken place before either character appeared to do anything impressive.

This is one of the pleasures of learning to watch fighting games. The spectacular things remain spectacular, but the uneventful parts acquire a plot.

### An attack is a promise

Pressing an attack asks the game to begin a sequence. In a useful introductory model, there is a period before the attack can connect, a period in which it can connect, and a period in which the character finishes the action. These are usually called startup, active frames and recovery. Particular games add exceptions, interruptions and branches, but those three phases give us somewhere sensible to begin. Capcom uses this division in its own attack-composition lessons.[1]

A displayed frame is one image on the screen. Fighting-game discussions also use frames to count short units of action time. In a game advancing those rules sixty times per second, one such unit lasts about 16.7 milliseconds. A small-looking difference can decide whether an answer arrives while the opponent is still vulnerable. The picture and the rules need not always advance at the same frequency; in our worked example, simulation ticks will mean updates of the rules.

An attack therefore commits something more valuable than a button press: time in which the character has fewer choices.

A player may be allowed to cancel a particular action into another, or a special rule may provide a way out. The relevant question is always which options this move permits in this situation. A long-looking animation alone does not establish how long somebody is helpless.

When the attack misses altogether, players call it a whiff. Strike the opponent during a punishable part of that missed action and you have a whiff punish. We will mostly examine responses that catch recovery here. Some situations let a response catch a vulnerable region while the original attack is still active; the response still has to survive whatever that attack can hit.

The definition is pleasantly short. Putting it into practice requires knowing where to stand, what to watch and what can reach in time.

Suppose you stand far enough away that a particular punch falls short. You have solved one problem. If your answering kick also falls short, the exchange is now a small exhibition of mutual optimism.

The useful distance lies between those failures. You want the original move to miss while leaving something you can hit before the opponent can defend. Sometimes the opponent's extended arm or leg helps provide that target. Sometimes the vulnerable region retracts too quickly. Sometimes your response moves you forwards. A rule remembered as “stand just outside their range” becomes an investigation into two moving characters.

### The invitation

One way to produce the opening is to let your opponent believe that their attack will reach.

In the first chapter of his Footsies Handbook, published in 2009, the fighting-game analyst Maj describes briefly entering an opponent's poking range and withdrawing. His account is useful because it turns a seemingly mysterious exchange into a situation a player can recognise and investigate.[2]

There is a human being on the other side of this invitation. They may refuse it. They may advance, choose a longer attack or wait for you to become impatient. You are offering a misleading picture of where you will be when their attack matters. Its success depends on what they expect as well as what their character can do.

This is part of the ground-level contest players often call footsies: using movement, attacks and the threat of attacks to contest useful space. It takes place within the broader problem of neutral, when neither side has established the sort of immediate advantage that lets them dictate the next exchange. These are working descriptions; communities use the terms with somewhat different boundaries.

The distinction matters less than seeing the activity. A player walks forwards, makes an attack seem attractive, moves away and prepares an answer. The resulting hit has a history.

An opponent who becomes reluctant to attack may allow you to take space. That creates another opportunity, and another risk. You still have to cross the distance, and their hesitation can end whenever they choose.

We will return to conditioning and competing threats later. For now, the useful observation is that a successful punish can change the next exchange even when nobody repeats the same move.

### The clock you spend before attacking

The engineering explanation starts with two questions. How long is the opportunity available? How long does your response take to reach it?

The second question includes more than the startup value in a move list. You need to receive useful visual information, recognise it, choose an action, have the input processed and sometimes move into range. All of this spends the opportunity.

Take a deliberately simple timing example. Our invented game advances its rules in sixty simulation ticks per second. Its numbers describe an explanatory model, not a move in Mortal Kombat or Street Fighter.

From the point at which a useful cue could be shown, suppose an opponent remains unable to defend for another thirty-five ticks. Our illustrative response spends two ticks waiting for the usable image, seventeen in recognition and decision, one having the movement input processed, four moving into range, and eight from the accepted attack command to first possible contact.

That totals thirty-two ticks. Under the model's assumptions, contact arrives three ticks before the opponent can defend.

These stages can overlap, and buffering can change when an action begins. The seventeen-tick recognition allowance is simply one chosen value, not a measurement of human reaction time.

![Illustrative timing budget for a whiff punish](figures/whiff-timing.png)

*Figure 5.1. A hypothetical response reaches first possible contact after 32 ticks, inside a 35-tick commitment window. The lower condition shows why timing alone is insufficient: if the hittable region has already retracted beyond reach by tick 27, the same response fails. Values are invented for explanation and are not move data from a commercial game.*

There is a second deadline. The opponent must still be reachable when our attack becomes capable of hitting.

Imagine that the useful target has retracted beyond our range at tick twenty-seven. The thirty-two-tick response is now too late geometrically, even though the opponent still cannot defend. Our calculation was correct about one restriction and silent about the other.

This is why a successful whiff punish needs time and space to agree. A vulnerable character somewhere else on the screen is of limited practical interest to your standing kick.

For a programmer, the natural representation is a sequence of states: positions, actions, collision regions and permissions change as the simulation advances. At a possible contact instant, the attack needs a valid target in its coverage and the rules must permit the result. A recovery number cannot replace the changing geometry.

The two observable questions remain whether the response reaches the target and whether the target can defend when it arrives. A useful engineering model has to account for both.

### You are allowed to prepare

Now shorten the invented commitment window to twenty-four ticks. The same thirty-two-tick response will fail even if its range is sufficient.

It would be a peculiar lesson to conclude that the reader must simply become eight ticks more impressive.

There are other variables to examine. Perhaps a different response connects sooner. Perhaps moving less solves the problem. Perhaps the opponent's vulnerable region is easier to reach from another position. Perhaps the opportunity is too small to answer consistently after recognising that particular cue, and a different plan would be more dependable.

A player can also begin acting because they expect the move. That changes what the evidence means. If you anticipated an attack and were right, you made a successful prediction. If you waited until useful evidence appeared and then acted, you responded to that evidence. Actual play can combine preparation with recognition: anticipating a narrow range of possibilities may make the relevant cue easier to identify.

The distinction is useful when learning. Repeating a recorded attack at exactly the same interval can teach you to respond to the schedule. A real opponent is under no obligation to respect your rehearsal.

Equally, repeatedly swinging into the space where an opponent might extend a limb can sometimes intercept an attack. The result may be effective. It does not establish that you saw the miss and punished it afterwards.

Treat these as different capabilities to develop. You can practise recognising an event, preparing for a likely event and making a move cover a useful place. Naming what you are doing makes a failed attempt more informative.

### Four frames change the invitation

The opening available after a miss is part of a game's design, and developers can change it without replacing the move's identity.

NetherRealm's release notes for the 26 May 2020 Mortal Kombat 11 update recorded that Noob Saibot's Dark Push received four fewer recovery frames on a miss, alongside other changes. This is a historical patch example, not a statement of the move's present properties.[3]

Reducing recovery can give an opponent less time to exploit the miss, all else being equal. The rest of that sentence matters. Changes to active frames, movement or vulnerable regions can alter the actual exchange too. A patch note tells us what the developer changed; a versioned demonstration is still needed to establish the response that works at a particular distance.

This is one small way a fighting game evolves. The artwork remains recognisable, the player still chooses the same character, and an old answer may become less dependable. Familiarity has to accommodate a revised rule.

For a book about fundamentals, there is a useful division of labour. The example explains the sort of decision developers make. Your training session establishes what happens in the game you are playing.

### The loss contains a clue

Consider three versions of the same failed response. In the first, the kick comes out immediately but passes in front of the opponent. In the second, it reaches the right place, only to meet a guard. In the third, another move appears because the intended command was not accepted as expected.

From the losing player's side, each may feel like being too slow. Only one clearly asks us to inspect the time before contact. The first asks about range and the moving target. The third asks about the command and the state in which it was entered. Demanding faster hands from all three players would be admirably consistent and mostly unhelpful.

Training tools matter because they can separate these explanations. A predictable recording can reveal whether the kick ever reaches during recovery; an input history can show what the game received. Neither result proves that the same opening will be recognised against someone who can choose not to attack. The controlled situation establishes an answer's conditions. The opponent decides how often those conditions occur.

An idle target can be especially flattering. If the missed attack has already ended and the other character could have blocked, the hit demonstrates that an attack reached a cooperative opponent. It does not demonstrate a recovery punish. A replay becomes more informative when that distinction is visible.

This is why naming the loss helps. A familiar animation can hide a late decision, an unreachable target or an unexpected input. Those causes lead to different changes in the next exchange.

### The price of backing away

Retreating has a cost. You surrender ground, and the space behind you eventually ends.

Picture two versions of the same imagined exchange. In the first, there is room to step back and leave the punch short. In the second, a boundary prevents that retreat. Your previous answer is no longer available in the same form. The attack's reach has not changed; the stage position has changed the choices around it.

An opponent can also decline to attack and follow your retreat. If you answer every approach by walking away, you may become very successful at arriving in the corner.

Whiff punishment supplies one answer to one class of opening. A game plan needs others: a way to contest space, a response to an approach and an understanding of when accepting a block is preferable to gambling on a miss. The next chapter takes up that blocked attack.

There is no need to explain every matchup before this becomes useful. A recurring loss can become a specific question: was the opening real, did the response reach it, and what did the opponent do differently? Understanding can grow one exchange at a time.

The original little retreat now looks less empty. It contains a judgement about distance, a prediction about an opponent and a preparation to act within a changing interval.

The punch misses. This time you can explain why the kick was ready.

### Chapter notes

1. Capcom, [SF Seminar, Hour 9: The Basics of Attack Composition](https://game.capcom.com/cfn/sfv/column/131432?lang=en). Primary instructional material for the attack phases and timing vocabulary. The numerical example in this chapter is original and illustrative. The indexed source text was accessible during research; direct retrieval of these pages was inconsistent.
2. Maj, [Street Fighter Footsies Handbook, Chapter 1](https://sonichurricane.com/?p=691), 5 December 2009. Original strategy instruction describing the brief advance-and-retreat invitation. The worked exchange is independently constructed; it is not a report of the linked match footage.
3. NetherRealm Studios, [Official MK11 PS4, XB1, and Switch Release Notes, 26 May 2020](https://mortalkombatgamessupport.wbgames.com/hc/en-us/articles/360049075213-Official-MK11-PS4-XB1-and-Switch-Release-Notes-05-26-20), Noob Saibot, Dark Push. The note records changes to active frames and recovery on hit, block and miss; it is used here only as a dated example of recovery on miss being adjusted.

## Chapter 6 — You Blocked It. Now What?



The first time you block the kick, your answer lands. The second time, your fist stops short. The third time, the opponent blocks it.

It is an irritating collection of results for what appears to be the same successful defence.

The kick can look identical while leaving a different situation behind. Perhaps it connected at the end of its reach. Perhaps it touched later in the animation. Perhaps you waited longer before answering. Blocking the attack tells us that one danger has been handled. It does not tell us what happens next.

That next moment is where a lot of fighting games begin to make sense. An attack can be spectacular, recognisable and perfectly good at frightening a new player, yet leave its owner unable to defend against a modest reply. Another can be far less impressive and leave the attacker ready before the defender. The size of the animation is a poor substitute for knowing the arrangement.

### Two characters, two finishing times

When an attack is blocked, the defender generally spends some time in blockstun: a state that limits their immediate actions while the block is resolved. The attacker is also finishing an action. Those two periods need not end together.

Frame advantage describes the difference. From the attacker's perspective, a positive value means they recover earlier; a negative value means the defender recovers earlier. It is a relationship between the two characters after that contact, rather than the total length of the attack.[1]

Suppose the defender can act while the attacker still has a short stretch of recovery left. If a reply reaches and hits during that stretch, the attacker cannot simply choose to block it. This is block punishment.

The preceding chapter dealt with a move that missed. Here, the attack connected with a guard and created blockstun. That changes the interval available to the defender. A long recovery on a miss does not automatically mean a long punish after blocking, because the block has occupied some of the defender's time as well.

Nor does recovering first mean that every attack you possess will work. You have acquired an opportunity with a deadline, not a pause menu in which to select your favourite catastrophe.

### A window is smaller than a move list

Consider an invented timeline. We call the instant at which the defender becomes free to act tick zero. The attacker can guard again at tick ten. We count elapsed simulation updates from that origin, rather than borrowing a commercial game's convention for labelling startup.

A short response, begun immediately, can make contact at tick seven. A slower response can make contact at tick twelve. At close range, with no special escape available during the remaining recovery, the first arrives before guard returns and the second does not.

| Event in the model | Elapsed ticks from the defender becoming free |
|---|---|
| Defender can begin a response | 0 |
| Short response can first connect | 7 |
| Attacker can guard again | 10 |
| Slower response can first connect | 12 |

The timeline establishes a three-tick margin for the short response. Spend four ticks hesitating before beginning it and contact moves to tick eleven. The attack has not become slower. The decision started later.

A move's published startup value can also need interpretation. Capcom's attack-composition seminar explicitly distinguishes a duration before active frames from the number of the first active frame. Those conventions differ by one.[2] A frame-data table is most useful when its counting method and the game's behaviour agree; mixing conventions can create an argument about a boundary that neither person has actually checked.

The model leaves same-tick resolution out. A real game's exact rule matters when a punish sits on that boundary.

The larger lesson survives the bookkeeping. The response has to arrive while the defender's earlier recovery still provides an opening. A move that would work immediately may fail after a late decision.

### The opponent is no longer where you left them

Now give the blocked kick some pushback. After contact, the fighters are farther apart.

Our short response can still become active at tick seven. Its timing is excellent. Unfortunately, its owner is conducting the attack some distance from the intended victim.

A longer response may reach but arrive at tick twelve. Walking forward first may solve the range problem while spending the available time. The fast move and the long move are each solving a different half of the problem.

This is why an attack can be punishable at one distance and difficult or impossible for a particular character to punish at another. The numerical disadvantage may remain unchanged while the space after blocking makes the available replies less useful.

The developer can tune that relationship through several separate properties. Recovery determines when the attacker becomes free. Blockstun affects when the defender becomes free. Pushback affects separation. A response's movement and attack coverage affect whether it reaches. Calling a move unsafe compresses all of those relationships into one convenient word.

NetherRealm's 26 May 2020 console update for Mortal Kombat 11 provides a dated example of properties being changed together: Kung Lao's Disrespect received five more blockstun frames along with increased block pushback.[3] The note establishes the changes, rather than proving a particular answer at a particular distance. It shows why reading only the stun adjustment would leave part of the design decision out.

For the player, the interaction can be learnt as a situation: this blocked attack, at this distance, against this character. That is a much more dependable unit of understanding than the belief that everything with the same disadvantage must accept the same reply.

### Safe enough to block again

Players often call an attack safe on block when an appropriate defender cannot land a guaranteed recovery punish in the situation being discussed.

Safe does not mean that the attacker should immediately perform another large move. If they recover later but soon enough to guard, choosing to attack again can expose them during the new action. The defender may win that next exchange even though the first move could not be punished.

Those are different events. In one, the reply hits before the original recovery ends. In the other, recovery has ended and the attacker has chosen another commitment. A hit can look like punishment without answering the same question.

This distinction helps explain a familiar misunderstanding. A player blocks something, presses a button and loses. They conclude that defence has failed them, or that the opponent is allowed to keep attacking indefinitely. The more useful investigation is whether the blocked move left an opening, whether the reply was available in time, and whether a new exchange began before it arrived.

Sometimes the correct interpretation is disappointingly ordinary: the opponent finished first. Sometimes the reply was too slow. Sometimes it missed and the opponent answered the miss. Sometimes a follow-up arrived while the defender was still committed to pressing.

Each explanation changes what there is to learn. None requires concluding that blocking itself was the mistake.

### The next hit may still be coming

A string adds another complication: the animation you have just blocked may not be the end of the attacker's sequence.

If a follow-up can arrive before you are free to interrupt it, the original contact is not yet an invitation to take over. If a gap exists, the size of the gap and the properties of the response matter. A defender can also be allowed to continue guarding through a sequence while being unable to begin the action they wanted between its hits.

Capcom's advantage seminar makes the distinction between advantage after a hit and advantage after a block: continued defence can remain possible even while movement and attacks are restricted.[1] Different games add their own defensive options, but the basic question is specific: what is the defender actually permitted to do at this point?

This is where a visual resemblance becomes unreliable. Two pauses can look similar while one permits a response and the other does not. Two attacks can share a character's flourish while ending in different recoveries. A longer sequence can also be left unfinished to encourage an impatient answer.

Pressure deserves its own chapter because it concerns choices after and between these contacts. For now, we need to avoid calling every apparent pause a completed, punishable attack. The move list's name for a sequence is not a description of the instant on the screen.

### A command can arrive before the opportunity

Retaliation involves more than subtracting two frame counts.

The input system has to receive a command, recognise it and decide whether the current state permits the action. A game may retain an early command for a short interval and execute it when the action becomes legal. This is one purpose of input buffering. A different rule or setting may discard the same early input.

Imagine that our defender presses while two ticks of blockstun remain. One hypothetical system stores the command long enough to begin the response at tick zero. Another demands a later input. A third might interpret part of the button sequence differently because of a command-recognition rule.

The fingers can therefore perform what feels like the same action while the character begins at a different time, or does something else entirely. An input history is useful evidence about what was received. It does not, by itself, establish what the character was allowed to perform.

The engineering responsibility is to make the relationship consistent and legible. State permissions, recognition windows and visible feedback have to support the behaviour the game promises. A particularly strict timing demand may be deliberate, but it should not be confused with the input disappearing for no reason.

The same distinction helps the player diagnose a loss. There is a difference between recognising the wrong ending, choosing a reply that cannot arrive, and failing to produce the reply that was chosen. All three can finish with the opponent hitting you. They did not begin with the same error.

### The dependable answer

Once several responses are possible, damage becomes a tempting way to rank them. The biggest punish can be impressive. It can also ask for a more difficult command, a resource the character no longer has, a particular range or a conversion the player cannot yet perform consistently.

An answer that connects reliably can be more useful than an answer that exists mainly in the imagination. Its value can also include where it leaves the opponent, which resources it preserves and whether it changes the next decision.

A guaranteed first hit and a reliable full conversion are separate achievements.

A replay can expose the difference. Suppose the first hit connects but the intended follow-up fails. The initial punish may have been correct; the later execution needs attention. Suppose the first hit meets a guard. The investigation moves earlier, towards timing, spacing or recognition. Describing both as a failed combo conceals the more informative part of the exchange.

This also changes the meaning of watching a strong player accept a small punish. They may have chosen consistency, position or a known answer at an awkward distance. Without testimony we cannot know their private calculation. We can still recognise that damage is only one of the available consequences.

### The attack's reputation

A punish changes what an opponent is willing to risk.

An attack that goes unanswered can become a comfortable habit even when its rules allow a response. Repeatedly exposing it makes the decision more expensive. The opponent may stop using it, use it from farther away, choose a safer ending or attempt to make the defender misidentify the sequence.

The interaction has now moved beyond a single number. Frame data describes a rule. The other person decides how to operate around it.

Return to the three blocked kicks. The first answer landed before guard returned. The second could not reach. The third arrived late enough to be defended.

They no longer form an arbitrary collection of successes and failures. They describe three different situations hiding inside a familiar animation.

You blocked the attack. Now there is something more useful than an automatic button press: a reason to choose the next one.

### Chapter notes

1. Capcom, [SF Seminar, Hour 12: Basic Knowledge about Advantage/Disadvantage](https://game.capcom.com/cfn/sfv/column/131611?lang=en), 5 April 2017. Developer-authored explanations of recovery advantage, punishment and continued blocking. Game-specific exceptions require separate checking.
2. Capcom, [SF Seminar, Hour 9: The Basics of Attack Composition](https://game.capcom.com/cfn/sfv/column/131432?lang=en), 8 March 2017, Numerical Values and Counting Startup Frames. Supports the distinction between a startup duration and the numbered first active frame. This chapter's tick timeline is original.
3. NetherRealm Studios, [Official MK11 PS4, XB1 and Switch Release Notes, 26 May 2020](https://mortalkombatgamessupport.wbgames.com/hc/en-us/articles/360049075213-Official-MK11-PS4-XB1-and-Switch-Release-Notes-05-26-20), Kung Lao, Disrespect. Used as a historical adjustment example, not current move data.

## Chapter 7 — Whose Turn Is It?



The punch hits your guard. There is a small pause. You press a button, and the next punch hits you.

In the exchange we are imagining, your attack really did begin. The opponent struck it before it could reach them. The gap was real. The invitation was less generous than it looked.

This is where the advice to wait for your turn becomes troublesome. It suggests an orderly arrangement in which one player finishes, courteously steps aside and permits the other to demonstrate a combo. Fighting games tend to conduct their negotiations with less paperwork.

After a blocked attack, there may be a guaranteed punish, a moment in which one response beats another, or continued restriction that prevents an ordinary attack from beginning at all. Those are different situations. Learning to tell them apart makes pressure feel less like an opponent has discovered a button you were not issued.

### The pause has rules

The previous chapter established that both fighters can finish the same contact at different times. Now we need to follow what happens between contacts.

A sequence can keep a defender in blockstun until the next attack arrives. Capcom's advantage lesson describes how successive attacks can require continued blocking while preventing movement.[1] We will call a sequence with no interval for ordinary action a **true block string**. Players sometimes use block string more loosely for pressure that contains gaps, so the adjective matters.

Imagine the first attack still has you in blockstun when the second connects. An ordinary punch cannot begin between them. Pressing the button harder will not add a missing permission to the game's rules. Depending on its input system, the command may be stored briefly, discarded or interpreted later.

Continued blocking can still involve decisions. A particular game may require the correct high or low guard, and special defensive systems can have permissions that an ordinary attack lacks. A true block string describes continuity of the restriction; it does not certify every possible defence for every game.

Now let the defender become free before the next contact. A gap has appeared. That changes the question from whether an ordinary action can start to whether it can accomplish anything useful before the next attack arrives.

Being allowed to begin is an unexpectedly modest achievement.

### Enough time to get hit

Use an elapsed-time convention. Tick zero marks when the first blocked attack would release our fictional defender if no further contact intervened. Their chosen normal attack can make first contact at tick five if begun at zero. It offers no invulnerability, armour or special evasion, and both characters remain within reach.

The attacker has three versions of a follow-up. One arrives before tick zero, while the defender is still in blockstun. A second reaches at tick three. A third reaches at tick eight.

Against the first, our ordinary challenge cannot start in the interval. Against the second, it starts but is hit during startup. Against the third, it reaches the attacker first, assuming the attacker is vulnerable and continues the sequence. We have left same-tick collisions out of the model.

![Three hypothetical follow-up timings compared with a defender's ordinary challenge](figures/pressure-gaps.png)

*Figure 7.1. Zero marks the end of the first attack's blockstun; only that initial restriction is shaded. The challenge would reach at five. A follow-up before zero renews blockstun; contact at three catches the challenge starting; a follow-up scheduled at eight can be interrupted. Both attacks are assumed to reach, with the attacker vulnerable and no special defensive property intervening. These are explanatory timings, not commercial move data.*

The middle case is the basic idea of a **frame trap**: a gap permits a challenge that the next attack can beat. Infil's glossary describes the familiar form in which an ordinary attack is caught during startup.[2] The trap does not need the defender's input to be ignored. It benefits from that input being accepted.

This also explains a misleading replay. A player remembers pressing, sees themselves get hit and concludes that the game failed to respond. The command history may show exactly the expected input. The animation may even show the beginning of the attack. The response worked as an input and lost as a decision.

That is a different problem from a command that never became legal. The distinction tells us whether to examine input recognition or the choice made inside the gap.

### What the numbers leave out

The timeline holds distance still. Actual fighters have the discourteous habit of moving.

Suppose our five-tick response begins on time but falls short after the first blocked punch pushes the defender away. The eight-tick follow-up can now succeed even though the timing diagram allowed an interruption. The defender spent the opening attacking a place where nobody was standing.

Or suppose the response moves the defender's vulnerable region away from the incoming attack. The three-tick follow-up may miss despite arriving sooner. Attack coverage, stance changes and movement can alter the result that the two contact times appeared to promise.

This is why a gap should be described against an answer, at a distance, under stated rules. Calling a sequence interruptible does not establish that every character can interrupt it with the same move. Calling it a frame trap does not mean that all defensive actions must lose.

For a developer, the sequence involves more than comparing two integers. The game advances character states, applies any allowed transitions, places the relevant collision regions and resolves contact according to its rules. The timing numbers describe part of that work. They do not replace it.

### The exception has a price

An ordinary attack is only one possible answer.

For example, the official *Street Fighter V: Champion Edition* manual describes V-Reversal as a counter-move performed while guarding, at the cost of V-Gauge.[3] That is an explicit defensive permission tied to a resource. It would be wrong to infer from our ordinary-punch timeline that no response of any kind can exist during guard.

Another game's answer might involve invulnerability, armour, a guard cancel or movement. Each needs its own conditions. Invulnerability may cover particular attack types or only part of an action. Armour may absorb a hit while still leaving other vulnerabilities. A successful escape may spend something the defender will want later.

Change our illustrative model so the defender has an action protected against the next punch from the instant it begins. The tick-three attack need no longer stop it. We have changed an interaction rule, rather than made the defender's ordinary punch faster.

The attacker can respond to that possibility by ending the sequence and guarding. If the protected action has a punishable recovery when it fails, the defender has exchanged one risk for another. The same escape that answers continued offence can lose to an opponent who waits.

There is no need to memorise every exception to understand the structure. A defence has an activation condition, a cost and consequences when the expected attack does not arrive. Those properties belong alongside its successful demonstration.

### The attacker can stop

So far our attacker has always performed the next move. Pressure becomes more interesting when they are free to leave it unfinished.

Imagine a short sequence that the defender recognises. After blocking its first part, the defender expects another attack and continues guarding. Instead, the attacker stops, recovers and walks closer before acting again.

This is the territory of staggered pressure: varying the timing or ending of an offensive sequence rather than always completing it at the same rhythm. The important feature in our example is the renewed approach. Walking has spent time that could have been interrupted if the defender had chosen an effective challenge.

A recording of that attempt could show the attacker being hit on the way in. Another recording could show the defender waiting and allowing the approach. Neither result, by itself, proves the approach was guaranteed or foolish. It shows what happened against that response.

Pressure can therefore continue across a real opportunity to act. The defender's expectation helps it continue. We will examine how expectations change in the next chapter; here, it is enough to distinguish an enforced restriction from a risk that was left unchallenged.

The attacker who inserts a delay also changes what they can catch. Our original three-tick follow-up beats the five-tick challenge. Delay it by four ticks and it arrives at seven. The same challenge can now reach first under our model's conditions. A delay is a choice with a liability, even when it catches a later response in another exchange.

### Holding guard is a choice too

Once a defender discovers that pressing can lose, continuing to block may look like a universal repair. It answers our next ordinary punch. It does not settle the entire position.

An attacker might gain ground, threaten a throw when eligible, change the guard requirement or pursue a game's particular resource pressure. The options depend on the ruleset. We do not need to give our imaginary fighter every mechanic in the genre to see why waiting has consequences.

Conversely, an attacker can finish a sequence far enough away that walking in is no longer a small extension of the same advantage. The defender may have room to reposition or make a different threat. Sustained offence consumes distance and time as well as buttons.

This makes a useful three-part account of pressure. Some actions are prevented by the rules. Some are permitted but lose to the attack being presented. Others would work under the current conditions but are discouraged by a competing possibility.

Players can experience all three as being unable to do anything. Only the first literally says the ordinary action cannot begin. Understanding the other two creates room for a decision, without pretending the decision is easy.

### Reading the interruption

In one version of the opening exchange, the defender's ordinary attack never starts because the next hit arrives during blockstun. In another, its startup appears and is struck. In the third, the defender starts after a larger gap, misses because of separation and is hit during their own recovery.

An input display helps establish the command. A visible startup helps establish that an action began. A counter-hit or punish label, where a game provides one, offers further evidence within that game's definitions. None of these should be asked to explain the whole exchange alone.

The practical discovery is specific. This follow-up catches this challenge. This delay can be interrupted at this distance. This defensive resource has a use here but can be baited. Such observations are more useful than deciding that a character is always plus or that the other player never gives up their turn.

### The pause belongs to both players

Return to the small pause after the blocked punch.

You can now see several exchanges inside it: a restriction that continues, a challenge caught on startup, a larger opening, or an approach sustained because the defender expected something else. There is no single turn boundary that describes them all.

The attacker must decide what to threaten and how much room to leave. The defender must judge what that room permits, with the tools available to their character. A blocked punch has become a contest over the next action.

That is also where the mathematics reaches its limit. It can establish which response beats which continuation under stated conditions. It cannot tell you which continuation another person has decided to attempt. The next chapter starts with that person.

### Chapter notes

1. Capcom, [SF Seminar, Hour 12: Basic Knowledge about Advantage/Disadvantage](https://game.capcom.com/cfn/sfv/column/131611?lang=en), section Effects from Advantage on Block: Block String. The indexed primary text was available; direct retrieval remained inconsistent. Terminology varies, and this chapter states its narrower use of true block string explicitly.
2. Infil, [The Fighting Game Glossary, Frame Trap](https://glossary.infil.net/?t=Frame%20Trap) and [Block String](https://glossary.infil.net/?t=Block%20String). Author-created terminology reference; indexed definitions were checked. The worked timings and their conditions are original.
3. Capcom, [Street Fighter V: Champion Edition, Official Online Manual, Basic Battle Controls](https://game.capcom.com/manual/sfv/en-us/page.html?cat=2&subcat=2), V-Reversal. Used for the documented guarding permission and resource cost, not a claim about a particular matchup or a current move's invulnerability. No versioned gameplay capture is represented here.

## Chapter 8 — They Knew You Would Jump



Two fireballs make you block. You jump over the one you expect next.

No fireball comes. An uppercut does.

From the receiving end of this imagined exchange, the other player appears to have read your mind. The evidence is slightly less supernatural. They did not throw another projectile, and they had an answer when you left the ground. They might have predicted the jump. They might have been waiting to recognise it. They might have prepared to respond if it happened while keeping another option available.

The distinction matters because each explanation suggests a different way the exchange could change. A prediction can be wrong. A reaction needs a usable cue and enough time. Preparation helps only if the situation still permits the prepared answer.

Much of fighting-game strategy takes place in that gap between what an opponent could do and what they have given you reason to expect.

### The projectile is making a proposal

A fireball can do more than take health. Depending on its properties and the distance, it can make standing still costly, interrupt an approach or ask the opponent to take a different route.

This is part of **zoning**: using the reach and coverage of threats to influence where an opponent can operate comfortably. Projectiles are one way to do it. Long normals, movement and attacks that cover a particular height can contribute too. The description concerns the space being contested, rather than a compulsory personality for every character with a fireball.

In our opening exchange, blocking has solved the immediate collision twice. It has not moved the approaching player closer. Jumping now offers an attractive shortcut: travel over the next projectile and arrive with an attack.

That shortcut has conditions. The projectile user might still be committed when the jump reaches them. They might instead recover in time to answer it. The jumper might fall short, travel past the intended target or meet an attack covering the route. A successful jump in one exchange does not certify the same take-off point against every projectile.

An **anti-air** is an answer aimed at an airborne approach. It can be a normal attack, a special move or another suitable tool. Its name describes a job. The particular coverage and timing decide whether it can do that job here.

Capcom's 2022 introduction to *Street Fighter 6*, for example, describes Chun-Li's Tensho Kicks as useful against jump attacks.[1] That establishes a role for the move. It does not turn every position above Chun-Li into a guaranteed hit.

The projectile and the anti-air can therefore support each other. One makes the ground uncomfortable; the other makes the apparent escape risky. The interesting part is the relationship between them.

### A successful threat changes the next exchange

Suppose the approaching player has already seen that a careless jump gets caught. They stay on the ground, move a little and guard when necessary.

The defender now has another problem. Waiting for a jump that never arrives allows the opponent to take space. Sending out a projectile may help stop that approach, but it also creates a commitment that a well-timed jump could exploit.

Neither fighter has acquired a permanent winning answer. Their choices keep changing the opportunities around the same pair of moves.

Maj's *Footsies Handbook* describes the other side of this relationship. In its fifth chapter, published in January 2010, he argues for giving an opponent a reason to throw a projectile before attempting the jump that answers it.[2] The important preparation happens while both fighters are still on the ground. His written discussion treats the jump as a response to an encouraged commitment, rather than a general escape from having to approach.

That idea is more useful than a rule to jump more or jump less. It supplies a condition worth noticing. What was the opponent already doing, and what made continuing it attractive?

Return to the opening. After two projectiles, our defender chooses to wait. If the other player jumps, the prepared anti-air may work. If they walk instead, the defender has given up an opportunity to contest the ground with that projectile. The wait has a cost even when nothing spectacular happens.

This is why successful play can look strangely uneventful. A player may be gaining something because the opponent is preparing for an event they have decided not to provide.

### The choice you are watching for

Imagine trying to answer every possibility at once: jump, walk, dash, projectile, long poke, sudden retreat. Knowing a move that beats each option does not make choosing the right move automatic.

A more manageable plan gives priority to a particular event in a particular situation. Our defender holds a distance at which they have a dependable answer to the expected jump. If the opponent remains grounded, they accept that the ground contest continues.

That is preparation, rather than proof that the defender can react equally well to everything on the screen. It includes choosing the position, knowing the response and avoiding an action that would leave the character unable to perform it.

Now let the approaching player present a credible ground threat. The defender begins watching for a long poke and occasionally commits to intercepting it. A jump that was answered earlier may now arrive while the defender is occupied.

The airborne move has not necessarily become faster. The opponent may have started a different action, chosen a different answer or noticed it later. We should not assign a precise mental cause from the resulting hit alone. What has changed observably is the situation around the approach.

The table shows some of those relationships in our illustrative matchup. It is deliberately conditional: the selected tools must reach and have the stated timing.

| Defender's commitment | An approach that may exploit it | What can make that approach fail |
|---|---|---|
| Launch a projectile | A jump that reaches before recovery ends | Distance lets the defender recover and anti-air |
| Wait to cover a jump | Ground movement while the defender waits | A grounded attack intercepts the approach |
| Intercept ground movement | Stop short and let the attack miss | The interception reaches, or the defender declines it |

Each apparent answer gives the other player a reason to change. The table is a sketch of interacting intentions, not a universal triangle in which one button always beats another.

### Conditioning is an offer, not a command

Players often call this process **conditioning**: establish that a threat is worth respecting, then use the response it encourages to create another opportunity.

Suppose our attacker repeatedly answers attempts to walk closer with a grounded poke. The opponent may begin stopping at its edge. That hesitation can leave room for the attacker to approach instead. The earlier attacks have affected what the opponent is prepared to risk.

Maj describes a related progression in the first chapter of his handbook: use a consistent poke threat to encourage hesitation, then exploit the room it creates to attempt a walk-up throw.[3] The throw is still a commitment. The opponent is allowed to recognise the change.

This is the limitation that makes conditioning interesting. Repetition can supply evidence about a pattern; it cannot oblige another person to keep answering it. Someone may refuse to respect the threat, spend a resource to contest it or deliberately change after being caught once.

An attacker who insists that the opponent has been trained may discover that the other player has not signed the attendance register.

The practical distinction is between a mechanically guaranteed result and a response that has become attractive. Frame advantage can restrict what is possible. Conditioning changes what a person may be inclined to attempt within those possibilities.

### A read can be right for the wrong reason

A **read** is a prediction used to commit before the opponent's action has supplied all the evidence needed for a response. In our example, an early anti-air might be a bet that the jump is about to happen. A later anti-air might follow a recognised take-off. Actual play can blend the two: expect the jump, prepare the answer, then wait for a cue before completing it.

The result alone cannot separate them. An uppercut that connects does not tell us when the defender made the decision.

Even the timing of the input has limits as evidence. A command beginning after a visible event is compatible with a reaction, but it does not prove the event caused the decision. The player may have acted on a rhythm, an earlier cue or a prediction whose timing happened to follow the jump.

This is a reason to describe recorded events precisely. It is not a reason to treat every successful response as unknowable magic. Testimony can explain what a player was looking for, and repeated observations can support or weaken an interpretation. A single fortunate uppercut should not be promoted to a complete theory of the opponent's mind.

The distinction helps the player receiving it too. If a jump is caught repeatedly from the same position after the same lead-in, changing the lead-in or remaining grounded can reveal more than trying the identical jump with greater determination.

### The input is part of the decision's cost

Preparation also includes being able to produce the response.

Capcom introduced *Street Fighter 6*'s Modern controls with simplified special-move inputs, using a special button and directional selection.[1] Its official manual retains the distinction between Modern and the traditional Classic controls.[4]

The strategic consequence is straightforward even without claiming a measured reaction-time advantage. Changing the command changes the operation required between recognising an opportunity and requesting the move. It can affect how a player prepares an answer and what execution they must manage under pressure.

It does not choose the target, make the attack cover a missing region or guarantee that the character is free to act. Our defender can still select the wrong response, stand at the wrong distance or commit while the opponent remains grounded.

This is one way mechanics evolve without removing the underlying contest. A game can alter the difficulty of requesting an action while preserving difficult questions about when to request it. The consequences need to be examined within its full rules and controls, rather than inferred from how many directions appear in a command.

### A jump need not keep its appointment

Our opening model gives the jumper a predictable route. Particular games and characters can complicate that assumption.

In the same 2022 character introduction, Capcom describes Jamie's Luminous Dive Kick as a move available after a forward jump at the required Drink Level.[1] An additional aerial option changes the set of continuations the grounded player must consider. We cannot carry an answer learned against a simple arc into every airborne situation without checking it.

Other rules can change the problem in different ways: an extra jump, an aerial dash, a projectile thrown from the air or a route that passes to the other side. Each possibility must earn its place in the explanation through the selected game's rules. We do not need to grant every fighter every escape to understand why anti-airing is a situational skill.

The defender's preparation may therefore have to recognise which approach is developing, rather than respond to airborne as though it were one move. The jumper, in turn, may exploit the defender's commitment to a particular answer.

This makes the empty jump interesting as well. If an opponent expects an extended attack to enter their coverage, withholding it can change the geometry. Whether that works depends on the vulnerable regions and the defending move. Doing less can be a deliberate variation, rather than a missed button.

### The next refusal

Return once more to the player waiting behind the two fireballs.

This time the opponent stays on the ground. The uppercut never begins. A little distance disappears. The projectile user must decide whether to restore the ground threat, retreat or challenge the approach another way.

The jump has become less frequent, but it still affects the match. Preparing to answer it costs attention and can cost opportunities. Walking becomes more valuable because an airborne threat remains credible; the jump can become more valuable again when the opponent resumes committing on the ground.

That is the pleasure hidden behind the accusation that someone knew what you would do. Earlier choices helped shape a later opportunity. Then someone declined the invitation and made the other player think again.

### Chapter notes

1. Andy Wong, Capcom, [Street Fighter 6 Redefines the Genre in 2023](https://news.capcomusa.com/2022/06/02/street-fighter-6-redefines-the-genre-in-2023/), 2 June 2022, character introductions and Modern Control Type. Used for the stated roles of Tensho Kicks, Jamie's aerial option and simplified commands; these are dated descriptions, not current matchup data or a tested comparison of control schemes.
2. Maj, [Street Fighter Footsies Handbook, Chapter 5](https://sonichurricane.com/?p=944), 2 January 2010, Element 13. Used for the written projectile-baiting principle. Linked match footage was not reviewed; the author's timings and interpretations of named players are not adopted as independently established facts.
3. Maj, [Street Fighter Footsies Handbook, Chapter 1](https://sonichurricane.com/?p=691), 5 December 2009, Element 03. Written example of encouraging hesitation before a walk-up throw. This chapter's exchanges are independently constructed and do not report the linked tournament match.
4. Capcom, [Street Fighter 6 Official Web Manual, Basic Fighting Ground Controls](https://game.capcom.com/manual/SF6/en/ps5/page/2/3), Modern Controls and Classic Controls, indexed official text checked 7 December 2026. Supports the published control distinction, not a numerical claim about human reaction time or a recommendation of one scheme.
