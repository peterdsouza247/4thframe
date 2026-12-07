# Every Frame Counts: Not Pulling Punches

## Chapter 6 — You Blocked It. Now What?

Peter Brendan

*Working manuscript draft, 7 December 2026. Exchanges and timing values are illustrative unless a named source establishes otherwise.*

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
