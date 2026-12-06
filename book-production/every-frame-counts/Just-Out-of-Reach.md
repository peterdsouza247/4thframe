# Every Frame Counts: Not Pulling Punches

## Chapter 5 — Just Out of Reach

Peter Brendan

*Sample chapter for editorial review. The opening exchange, numerical example and diagram are illustrative. Historical examples are identified in the notes. No commercial move data or hands-on test results are invented.*

The punch misses by so little that it looks like a mistake by both players.

One has attacked empty space. The other has apparently spent a perfectly good opportunity walking backwards. Then a kick connects, the attacker folds, and the small retreat begins to look rather more purposeful.

Consider that exchange as a simple example rather than a reconstruction of a particular match. The retreating player has done three things: encouraged an attack, avoided its reach and answered while the opponent was still committed to finishing it. The most important movement may have taken place before either character appeared to do anything impressive.

This is one of the pleasures of learning to watch fighting games. The spectacular things remain spectacular, but the uneventful parts acquire a plot.

In the Zimbabwe arcade where I played the original Mortal Kombat and Street Fighter II, I loved the games for different reasons. Mortal Kombat had the detailed graphics, the shock, and characters such as Scorpion and Johnny Cage. Street Fighter II had Dhalsim and Sagat, that colourful cast, the vibrant art and animation, and a feeling of being more in control.

Those are memories of how the games struck me. They do not establish which input system was better or which game required more skill. They do provide a reason to investigate what control can mean. Sometimes it means making a character perform the move you intended. Sometimes it means arranging the distance so that the other player's intended move becomes a problem for them.

Mortal Kombat 11 is now my favourite fighting game. I find the same question worth bringing to it: how much of a fight can be decided before a hit lands?

### An attack is a promise

Pressing an attack asks the game to begin a sequence. In a useful introductory model, there is a period before the attack can connect, a period in which it can connect, and a period in which the character finishes the action. These are usually called startup, active frames and recovery. Particular games add exceptions, interruptions and branches, but those three phases give us somewhere sensible to begin. Capcom uses this division in its own attack-composition lessons.[1]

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

Here is an intentionally generous, invented example. It uses simulation ticks, meaning the discrete updates in which this hypothetical game's rules advance. Assume sixty ticks per second. We are not assigning these values to a Mortal Kombat or Street Fighter move.

From the point at which a useful cue could be shown, suppose an opponent remains unable to defend for another thirty-five ticks. Our illustrative response spends two ticks waiting for the usable image, seventeen in recognition and decision, one having the movement input processed, four moving into range, and eight from the accepted attack command to first possible contact.

That totals thirty-two ticks. Under the model's assumptions, contact arrives three ticks before the opponent can defend.

The seventeen-tick decision allowance is an example, not a measurement of the reader or a standard human reaction time. The neat separation is also a teaching convenience. Real perception, choice and movement may overlap, and inputs can sometimes be buffered. A detailed measurement would need an exact convention for every event.

![Illustrative timing budget for a whiff punish](figures/whiff-timing.png)

*Figure 5.1. A hypothetical response reaches first possible contact after 32 ticks, inside a 35-tick commitment window. The lower condition shows why timing alone is insufficient: if the hittable region has already retracted beyond reach by tick 27, the same response fails. Values are invented for explanation and are not move data from a commercial game.*

There is a second deadline. The opponent must still be reachable when our attack becomes capable of hitting.

Imagine that the useful target has retracted beyond our range at tick twenty-seven. The thirty-two-tick response is now too late geometrically, even though the opponent still cannot defend. Our calculation was correct about one restriction and silent about the other.

This is why a successful whiff punish needs time and space to agree. A vulnerable character somewhere else on the screen is of limited practical interest to your standing kick.

For a programmer, the natural representation is a sequence of states: positions, actions, collision regions and permissions change as the simulation advances. At a possible contact instant, the attack needs a valid target in its coverage and the rules must permit the result. A recovery number cannot replace the changing geometry.

That description is an explanatory model. Commercial engines can arrange their data and resolve their events in different ways. What a player can investigate without seeing the code is whether a response reaches the target, and whether the target can defend when it arrives.

### You are allowed to prepare

Now shorten the invented commitment window to twenty-four ticks. The same thirty-two-tick response will fail even if its range is sufficient.

It would be a peculiar lesson to conclude that the reader must simply become eight ticks more impressive.

There are other variables to examine. Perhaps a different response connects sooner. Perhaps moving less solves the problem. Perhaps the opponent's vulnerable region is easier to reach from another position. Perhaps the opportunity is too small to answer consistently after recognising that particular cue, and a different plan would be more dependable.

A player can also begin acting because they expect the move. That changes what the evidence means. If you anticipated an attack and were right, you made a successful prediction. If you waited until useful evidence appeared and then acted, you responded to that evidence. Actual play can combine preparation with recognition: anticipating a narrow range of possibilities may make the relevant cue easier to identify.

The distinction is useful when learning. Repeating a recorded attack at exactly the same interval can teach you to respond to the schedule. A real opponent is under no obligation to respect your rehearsal.

Equally, repeatedly swinging into the space where an opponent might extend a limb can sometimes intercept an attack. The result may be effective. It does not establish that you saw the miss and punished it afterwards.

Treat these as different capabilities to develop. You can practise recognising an event, preparing for a likely event and making a move cover a useful place. Naming what you are doing makes a failed attempt more informative.

### Four frames that belong to a different game

The opening available after a miss is part of a game's design, and developers can change it without replacing the move's identity.

NetherRealm's release notes for the 26 May 2020 Mortal Kombat 11 update recorded that Noob Saibot's Dark Push received four fewer recovery frames on a miss, alongside other changes. This is a historical patch example, not a statement of the move's present properties.[3]

Reducing recovery can give an opponent less time to exploit the miss, all else being equal. The rest of that sentence matters. Changes to active frames, movement or vulnerable regions can alter the actual exchange too. A patch note tells us what the developer changed; a versioned demonstration is still needed to establish the response that works at a particular distance.

This is one small way a fighting game evolves. The artwork remains recognisable, the player still chooses the same character, and an old answer may become less dependable. Familiarity has to accommodate a revised rule.

For a book about fundamentals, there is a useful division of labour. The example explains the sort of decision developers make. Your training session establishes what happens in the game you are playing.

### A small experiment

You can investigate a whiff punish without first learning an elaborate combo. The immediate goal is one correctly timed, correctly placed hit.

Choose an opponent's grounded attack with enough visible commitment to examine comfortably. Choose one response from your own character that seems likely to reach. Use your game's recording or training options where available, and keep a note of the game revision and settings. This is a proposed exercise to adapt and test in your chosen game, rather than a claim that every training mode offers identical controls.

First, find the distance at which the recorded attack reliably misses. Move slightly closer and check that it would connect or be blocked. You are establishing a boundary, not trying to win anything yet.

Next, see whether your chosen response can reach during the missed action. Start with a predictable recording. This isolates the geometry and execution. If the response cannot reach even when you know the attack is coming, work on distance or choose another move before demanding a faster reaction from yourself.

Then add uncertainty. Where the training tools permit it, mix the attack with a recording that waits or retreats, and vary the delay before the attack. Try to act on the event rather than the familiar interval. An equally valuable success is choosing to do nothing when the expected opening does not appear.

Keep the score modest and specific. Count useful opportunities, successful contacts and false alarms. A false alarm is an attempt when the cue or opening was absent. Ten successful hits against ten predictable repetitions tell a different story from ten useful decisions among uncertain alternatives.

When an attempt fails, ask which problem you encountered. Did you respond before the attack had actually missed? Did the response arrive after guard became available? Did it fall short? Did you perform the wrong action? Those failures require different adjustments.

If the training tools let the recorded opponent defend as soon as possible after the attack, use that option. Otherwise, a hit against an opponent who continues standing idle may flatter you. You want to know whether the recovery was vulnerable, rather than whether the dummy remained cooperative afterwards.

Finally, look for the situation in a real match. You may find fewer clean opportunities because your opponent moves, changes attacks and notices what you want. That is useful information about the lesson's conditions. Review one or two exchanges before changing the exercise.

### The price of backing away

Retreating has a cost. You surrender ground, and the space behind you eventually ends.

Picture two versions of the same imagined exchange. In the first, there is room to step back and leave the punch short. In the second, a boundary prevents that retreat. Your previous answer is no longer available in the same form. The attack's reach has not changed; the stage position has changed the choices around it.

An opponent can also decline to attack and follow your retreat. If you answer every approach by walking away, you may become very successful at arriving in the corner.

This makes a useful check on the practice exercise. It teaches one response to one class of opening. A game plan needs other answers: a way to contest space, a response to an approach and an understanding of when accepting a block is preferable to gambling on a miss. The next chapter takes up that blocked attack.

For someone hoping to compete seriously, this is an encouragingly concrete piece of work. You do not need to know every matchup tonight. You can identify a recurring situation, establish whether an answer exists and improve your ability to recognise it. You can also discover that an attractive answer asks more of you than another available choice.

The original little retreat now looks less empty. It contains a judgement about distance, a prediction about an opponent and a preparation to act within a changing interval.

The punch misses. This time you can explain why the kick was ready.

### Chapter notes

1. Capcom, [SF Seminar, Hour 9: The Basics of Attack Composition](https://game.capcom.com/cfn/sfv/column/131432?lang=en), and [Hour 11: Damage Part II](https://game.capcom.com/cfn/sfv/column/131545?lang=en). Primary instructional material for the attack phases and timing vocabulary. The numerical example in this chapter is original and illustrative. The indexed source text was accessible during research; direct retrieval of these pages was inconsistent.
2. Maj, [Street Fighter Footsies Handbook, Chapter 1](https://sonichurricane.com/?p=691), 5 December 2009. Original strategy instruction describing the brief advance-and-retreat invitation. This chapter's exercise and worked scenario are independently constructed and remain to be tested in a specified game version.
3. NetherRealm Studios, [Official MK11 PS4, XB1, and Switch Release Notes, 26 May 2020](https://mortalkombatgamessupport.wbgames.com/hc/en-us/articles/360049075213-Official-MK11-PS4-XB1-and-Switch-Release-Notes-05-26-20), Noob Saibot, Dark Push. The note records changes to active frames and recovery on hit, block and miss; it is used here only as a dated example of recovery on miss being adjusted.

### Editorial checks before publication

Add a captured MK11 exchange with platform, revision, settings and timestamps; verify which instant the response catches and whether immediate guard is possible. Test the proposed exercise, including its randomisation and defensive settings. Replace any historical source link that cannot be reliably retrieved with a checked archival citation. Personal references above use only memories Peter has supplied.
