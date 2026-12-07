# Every Frame Counts: Not Pulling Punches

## Chapter 3 — I Pressed the Button

Peter Brendan

*Working manuscript draft, 7 December 2026. The opening exchange and numbered timeline are original explanatory examples; notes identify published documentation.*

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
