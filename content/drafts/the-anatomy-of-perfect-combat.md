---
title: "The Anatomy of Perfect Combat"
slug: the-anatomy-of-perfect-combat
type: "Long read"
description: "From input buffers and hitboxes to anticipation and enemy design, an explanation of the technology and psychology behind satisfying video game combat."
summary: "What happens between pressing a button and feeling that a fight was won through skill?"
deck: "A good combat system has to teach the player a physical language that exists only on a screen."
category: "Games / Technology"
tags: ["Game design", "Combat", "Software engineering", "Fighting games", "Game feel"]
related: ["stancebreaker-combat-as-a-conversation", "stancebreaker-making-turn-based-combat-feel-real-time", "harrowick-when-enemy-telegraphs-become-visual-noise", "mortal-kombat-11-review", "elden-ring-personal-review"]
cover_label: "ENGINEERING"
art: elden
---

In *Sifu*, the good exchanges are the ones that make you feel as though you've learnt something. An opponent begins a swing. You recognise it, defend and find an opening. A few moments earlier you might have been on the floor.

I'm particularly fond of combat systems that reward changing how you play. In my *Elden Ring* review, I wrote about switching from a greatsword to daggers and having to rethink my range and timing. A different weapon genuinely felt like a different way to fight.

The computer has to do a great deal of work to make that kind of learning possible. Steve Swink's book *Game Feel* examines the relationship between control, response and the sensation of interacting with virtual objects. [^1] Combat makes a wonderful case study: your decisions, your opponent's behaviour and the game's feedback have to agree within fractions of a second.

There is no universal recipe for perfect combat. A deliberate duel has different demands from a shooter. But follow a single button press through the software and you'll find many of the reasons a fight feels exhilarating or infuriating.

[TOC]

## What a button press actually does

Press attack. Your controller reports the input to the platform, and a chain of work begins. The game reads the input, interprets it in the context of the character's current state, advances its simulation, submits visual work to the graphics hardware and eventually presents a new image on the display. Each stage can contribute to delay.

A game that runs at 60 frames per second presents a new frame roughly every 16.7 milliseconds when presentation is evenly paced. This is not a promise that a particular input will appear on the screen after 16.7 milliseconds. Input sampling, simulation timing, rendering queues, display scanning and network processing can all affect the result.

The simulation and the renderer also need not advance at the same rate. Godot's documentation, for instance, explains fixed physics ticks and interpolation between simulated positions to produce smoother movement. Interpolation can introduce a latency trade-off. [^2] A game's frame rate is consequently only one part of how responsive it feels.

There is another important distinction. An attack may be deliberately slow even in an exceptionally responsive game. A giant axe ought to require some commitment in a game where weapon weight is important. If the moment the player presses the button the character begins a readable wind-up, the game has acknowledged the command. If the character remains still for an unexplained interval before moving, the same nominal attack duration can feel quite different.

When someone complains that combat feels sluggish, find out which delay they're experiencing. Is the input acknowledged late, is the wind-up deliberate, or is the animation failing to show that the action has begun?

## A fight is a collection of states

Break a hypothetical punch into three phases: wind-up, the period when it can hit, and recovery. Fighting-game players usually call these start-up, active and recovery frames.

Imagine a hypothetical attack in a simulation running at 60 ticks per second. It takes six ticks to prepare, can connect for three and then requires twelve to recover. Those are invented numbers for an example, not measured data from a commercial game. A second attack might prepare faster and recover more quickly, at the cost of reach or damage.

The interesting decision is rarely which attack has the largest damage figure. It is which one makes sense at this distance, against this opponent, at this moment. An attack with a long preparation might work after the enemy has committed to a slow move. A quick attack might be safer when the opponent is still free to respond.

A state machine is one way of implementing the rules. An idle character can begin an attack; a character in the active part of that attack may be unable to dodge; a character who has successfully parried might be allowed a special counter. These transitions should be explicit enough that the developers can reason about them and the player can learn them.

Players lose trust when similar exchanges produce inconsistent outcomes. An enemy who can interrupt the player's attacks during recovery but arbitrarily ignores the same rules when the roles are reversed may appear to cheat. Asymmetric rules are perfectly legitimate, particularly for bosses. They must be communicated through reliable behaviour.

## Input buffers and the price of commitment

People don't press buttons with the punctuality of a simulation tick. They anticipate the end of an animation and press shortly beforehand. An input buffer stores a recent command so that it can be executed when a permitted transition becomes available.

Suppose the player presses dodge two simulation ticks before an attack finishes recovering. Without a buffer, the command may be lost and the player will have to press again. With a short buffer, it can be recognised as an intention to dodge as soon as the character is free.

Too much buffering creates a different problem. A player may press an attack during one situation and discover that the character performs it after the situation has changed. Commands that are no longer wanted can be as frustrating as commands that were never recognised.

A cancellation rule answers a related but different question: whether the current action can end early in favour of another. A successful hit may allow a follow-up that a missed attack would not. A defensive action may interrupt selected attacks at a particular moment. A designer can use these rules to create deliberate commitments without forcing the player to tolerate arbitrary unresponsiveness.

It is useful to keep the two concepts separate in the implementation. Buffering records the player's intention. Cancellation determines whether and when the rules permit that intention to change the current action.

The difference matters in genres such as character action games, where fluid transitions are part of the intended experience, and in slower duelling games, where the inability to retract an ill-advised swing can be central to the challenge.

## Where the sword actually hits

The sword you see isn't necessarily the sword the collision system sees. A hitbox defines an area capable of delivering a hit; a hurtbox defines a region that can receive one. Other collision shapes may govern movement and prevent characters from walking through solid objects.

Imagine a wide horizontal sweep. If the hitbox is activated too early, the player can be hurt before the weapon appears to arrive. If it is activated too late, a perfectly plausible contact seems to pass through the target. A very generous hitbox may make the attack easier to use but can produce surprising results when an opponent appears to have escaped its reach.

Weapons can move far enough between simulation ticks that a narrow collision test misses an intervening object. Depending on the implementation, a swept test or continuous collision detection may be required. Multiple hits from the same attack must also be intentional: the game needs to remember which targets a strike has already damaged when it is not supposed to damage them repeatedly.

These are fairly prosaic engineering problems with important psychological consequences. An opponent's animation is one of the main sources of information available to the player. If its apparent reach tells a different story from the underlying collision rules, the player cannot form a dependable mental model of the encounter.

Developers can make this easier to diagnose by creating an internal visualisation of hitboxes, hurtboxes, active ticks and damage events. It is far more useful than attempting to infer the cause of a questionable hit from a finished animation.

## The moment of contact

Twenty points of damage can feel like a spectacular hit or a sword passing through a pillow. The game may need a change in the enemy's animation, a sound, a brief pause or a visible interruption of its movement to communicate the effect.

Hitstop is a short, deliberate pause around an impact. It can give the player time to register the contact and make a blow appear weightier. The pause need not freeze every subsystem: camera effects, audio, timers and other characters may follow different rules. A poorly implemented pause can create inconsistent input handling or affect other actions that were not supposed to stop.

A useful comparison is the difference between a missed strike, a blocked strike and a clean hit. If the three have similar sounds and reactions, the player has to watch a health bar to discover what happened. Distinct presentation can provide that information much more quickly.

This is why the work of an animator, a sound designer and a gameplay programmer is so closely related. A large screen shake may be an effective way of communicating one particularly heavy strike. Repeating the same shake for every attack destroys the distinction and can make it difficult to see the next threat.

In competitive play, long visual effects must not obscure information about the outcome of an exchange. In single-player action, the same effects can be tuned to help the player recognise an opening. It is also worth giving players control over effects that cause discomfort or make the screen harder to read.

## The opponent completes the system

What's the point of an impressive moveset if every enemy can be defeated with the same attack?

Sloclap's own explanation of *Sifu* describes a Structure system, timed parries, evasive actions and the openings they create. [^3] The system gives defence a purpose beyond avoiding damage. An enemy's behaviour can be an opportunity to change the course of the encounter.

*Sekiro: Shadows Die Twice* offers another useful example. The posture system makes sustained pressure and well-timed deflections important. The player is encouraged to consider the rhythm of an exchange rather than simply backing away until a sufficiently safe moment appears. This does not make every fight in the game equally good; it illustrates how an opponent's attack pattern and the rules governing defence can reinforce one another.

*Virtua Fighter* approaches the problem through a different emphasis on timing, position and the interaction between strikes, throws and defence. A technically effective attack is not equally useful in every circumstance. Its properties acquire meaning because the opponent has possible answers.

And in *Halo: Combat Evolved*, the distinction between fighting an Elite and fighting a Grunt changes the decision about when to advance, which weapon to use and where to seek cover. A memorable encounter involves the combination of behaviours as much as the properties of an individual gun.

Enemy design therefore deserves to be evaluated alongside player controls. A combat system that rewards only the fastest or strongest attack may contain a large moveset while offering surprisingly little room for judgement.

## Telegraphs, prediction and accessibility

The player learns combat by making predictions. A wind-up, a change in stance or an identifiable sound offers evidence about what might happen next. Successful responses reinforce that understanding; a failed response can help refine it if the reason for failure is clear.

A good telegraph depends on context. A slow overhead strike may be communicated through a raised weapon. A rapid thrust might require a different animation silhouette or sound. The information should arrive early enough for the intended response, and the attack should follow a sufficiently consistent rule.

More warnings aren't always the answer. If every enemy produces an icon, a flashing outline and a large ground marker, the player may be forced to concentrate on the interface instead of the fight. I ran into this problem in *Harrowick*: during playtesting, I found the enemy cues were too intrusive. The design notes discuss how we might preserve useful tells without filling the screen.

There is an important distinction between demanding a particular tactical judgement and demanding that it be expressed through a narrow physical input window. The Xbox Accessibility Guidelines address time-sensitive input and alternative ways of performing actions. [^4] Longer timing windows, remapping, optional cues and different difficulty settings can make the intended judgement accessible to more people.

A precise timing requirement is a defensible part of a game designed around rhythm. It is not a reason to leave an unrelated menu inaccessible or to rely exclusively on one colour to announce a threat.

## How to investigate a fight that feels wrong

Find the point in the exchange where the player's understanding breaks down.

If the player attempts an action and nothing appears to happen, inspect the input trace, buffering and state transitions. If a hit feels unfair, compare the collision shape and active interval with the animation. If an attack feels weak despite good statistics, inspect the feedback and the enemy's reaction. If the player ignores half the moveset, examine the encounters that supposedly require it.

A small debugging overlay showing the current state, tick, buffered command and last collision event can reveal problems that would be difficult to notice in a recording. Capcom's *Street Fighter 6* training mode also demonstrates the value of repeatable opponent behaviour: recording and replaying a sequence lets a player investigate a specific response rather than wait for the situation to recur by chance. [^5]

Technical measurements and human observation are complementary. A high-speed recording may establish input-to-display latency. It cannot tell the designer whether a particular recovery period creates a satisfying sense of commitment. Watching someone learn an encounter can reveal that question, but will not identify a race condition responsible for a missed input.

A useful combat playtest asks what a person expected to happen when they pressed a button, whether the result matched that expectation and what they might do differently next time. That information makes a complaint such as "the combat is clunky" considerably easier to investigate.

## The importance of a useful training room

A training mode is an opportunity to make a complicated combat system comprehensible without simplifying every encounter in the campaign. A player can practise one response repeatedly and learn its timing before attempting to use it in a more demanding situation.

A useful training room needs more than an enemy who stands still and absorbs damage. If the intended skill is defending against an attack, the room must be able to reproduce that attack reliably. If the intended skill is recognising a threat, it should eventually vary the opponent's behaviour so that responding to one memorised sequence is no longer sufficient.

The development process benefits from the same distinction. A scripted scenario can expose a mistake in the implementation, such as a counter that is permitted outside its intended window. A less constrained scenario can reveal whether the counter is meaningful in an actual fight. Neither is a replacement for the other.

This is particularly relevant to card-driven or turn-based games that try to convey the experience of a physical exchange. A tutorial can arrange a particular hand, opponent behaviour and position, giving the player a clear opportunity to understand a response before introducing uncertainty. It can then let the player encounter similar situations with different resources and decide which response is appropriate.

A good training room gradually becomes unnecessary. If the game explains precisely which command to execute every time a familiar attack begins, the training exercise has never quite finished. The eventual reward is recognising the situation independently.

## A language the player can learn

The best combat systems are coherent enough for a player to develop an intuition about them. They acknowledge intent, communicate what is happening, give attacks distinct uses and provide opponents worth learning. The technical implementation and the psychological experience meet in a fraction of a second.

Different games can use that relationship to different ends. One can make a powerful fighter feel quick and agile; another can make a duel feel exhausting and dangerous. Neither needs to reproduce the other's timing or presentation.

I like the moment when a fight that once seemed impossible suddenly makes sense. The animations haven't changed. The enemy hasn't become weaker. You've learnt to read it. Somewhere underneath that satisfying exchange, a great many systems have kept their promises.

[^1]: Steve Swink, [Game Feel: A Game Designer's Guide to Virtual Sensation](https://www.routledge.com/Game-Feel-A-Games-Designers-Guide-to-Virtual-Sensation/Swink/p/book/9780123743282), 2009 edition.
[^2]: Godot Engine documentation, [Physics interpolation introduction](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html) and [Fixing jitter, stutter and input lag](https://docs.godotengine.org/en/latest/tutorials/rendering/jitter_stutter.html).
[^3]: Sloclap, [How Sifu's kung fu combat works](https://blog.playstation.com/?p=356872), PlayStation Blog, 2021.
[^4]: Microsoft, [Xbox Accessibility Guideline 116: Time limits](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116) and [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).
[^5]: Capcom, [Street Fighter 6 official web manual: Training Mode Recording Tips](https://game.capcom.com/manual/SF6/en/ps5/page/8/6).
