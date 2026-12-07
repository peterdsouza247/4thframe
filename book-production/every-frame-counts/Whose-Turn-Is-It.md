# Every Frame Counts: Not Pulling Punches

## Chapter 7 — Whose Turn Is It?

Peter Brendan

*Working manuscript draft, second batch, 7 December 2026. The exchanges and elapsed-tick timelines are original explanatory models, not captured matches or retail move data.*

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

