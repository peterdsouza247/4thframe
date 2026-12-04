---
title: "How Video Games Manipulate Time"
slug: how-video-games-manipulate-time
type: "Long read"
description: "How simulation ticks, rendering, interpolation, time dilation and rollback networking give video games several different notions of time."
summary: "Why a game needs more than one clock, from slow-motion gunfights to competitive multiplayer."
deck: "The time a player experiences is not necessarily the time the software is simulating."
category: "Games / Technology"
tags: ["Game design", "Software engineering", "Physics", "Game loops", "Netcode"]
related: ["stancebreaker-making-turn-based-combat-feel-real-time", "stancebreaker-combat-as-a-conversation", "the-anatomy-of-perfect-combat", "halo-starting-over"]
cover_label: "TIME"
art: campaigns
---

In *Max Payne*, a gunfight can unfold in slow motion. Bullets and opponents appear to move through the world at a fraction of their ordinary speed while the player retains an opportunity to decide where to aim. In *SUPERHOT*, the relationship between movement and the passage of time is part of the central puzzle. In *Braid*, the manipulation of time becomes a way of reconsidering earlier actions.

All three games are concerned with time, but they do not ask the computer to do precisely the same thing. Slowing the progression of a simulation is different from restoring an earlier state. Neither operation necessarily changes the rate at which the display presents new images.

There is another, less visible form of time manipulation in an online fighting game. Two players exchange inputs across a network, and the software may need to correct an earlier prediction when information arrives later than expected. A fighter can appear to have reacted before the computer has received all the information about the moment in question.

The engineering behind these experiences begins with the recognition that a game usually has several clocks. The relationship between those clocks determines whether an animation is smooth, an attack arrives at the expected moment and a saved or networked simulation can reproduce what happened.

[TOC]

## The loop behind the illusion of movement

A computer does not continuously update a virtual world in the way we experience movement in ordinary life. It performs a succession of discrete operations.

A simple game loop reads the available input, advances the state of the game and asks the rendering system to produce an image of the result. The process repeats while the game is running.

A first implementation might move an object a fixed distance on every iteration. That works as long as the number of iterations per second remains constant. If the loop runs twice as often on another machine, the object travels twice as far in a second.

One improvement is to measure the time between updates and multiply the object's velocity by that interval. A character moving at six metres per second should travel approximately one tenth of a metre during an interval of one sixtieth of a second. The same character should travel two tenths of a metre during an interval twice as long.

For simple continuous movement, this can be sufficient. More complicated physical interactions present a difficulty. The way a simulation approximates motion, detects collisions and resolves constraints can depend on the size of each step. Two smaller steps do not necessarily produce the same result as one large step.

Glenn Fiedler's influential article on fixed timesteps discusses precisely this problem: varying the interval supplied to a physics simulation can change its behaviour. [^1] It is possible for an encounter that appeared correct on a development machine to behave quite differently when a customer's machine has difficulty maintaining the same update rate.

The game needs a deliberate policy for deciding how much simulated time passes during each calculation.

## A fixed timestep is a contract

A common solution is to advance important simulation rules by a fixed interval. If the simulation runs at sixty ticks per second, each tick represents one sixtieth of a second in the game clock. The renderer is free to produce images at another rate.

A small accumulator can record real time that has elapsed but has not yet been consumed by the simulation. When the accumulator contains at least one complete simulation interval, the game advances one tick and subtracts the interval. It can perform additional ticks before rendering when necessary.

The following is illustrative pseudocode, not an engine-specific implementation.

1. Measure the elapsed wall-clock time since the previous iteration and add it to the accumulator.
2. While sufficient time remains and the catch-up budget permits, advance the simulation by one fixed tick, using the appropriate input for that tick.
3. Remove the duration of each completed tick from the accumulator.
4. Produce an image using the available simulation states and an appropriate interpolation policy.

The details of input assignment matter. If a button changes state between two simulation ticks, the game needs a consistent way of deciding which tick will receive that event. If several ticks occur during one rendered frame, a command intended to occur once must not be executed once for every catch-up tick.

There is also a difficult case when the machine cannot complete the work quickly enough. If a game takes longer to calculate a tick than the duration represented by that tick, the simulation gradually falls behind. Attempting to catch up can demand still more work, making the problem worse.

Fiedler describes this condition as the spiral of death. [^1] Reserving enough performance headroom for ordinary spikes is one defence. Limiting the amount of catch-up work during a frame is another, although the developer must then decide whether to slow the simulation, discard excess elapsed time or adopt some other policy appropriate to the game.

For an offline game, briefly slowing simulation may be an acceptable response to an overloaded machine. A competitive networked game cannot casually discard authoritative simulation ticks without considering what that means for the other participants.

## Why the renderer has a different clock

Consider a game that performs sixty physics updates each second but presents images at a higher refresh rate. The renderer may occasionally need to draw a frame before another simulation tick has occurred.

If it simply presents the most recent position, the object remains in the same place for some displayed frames and jumps to its new position when the next tick becomes available. The underlying simulation can be operating correctly while the rendered movement appears uneven.

Interpolation provides one possible solution. The renderer retains two known simulation states and constructs an intermediate presentation between them. With linear interpolation, a position halfway between two known states lies halfway along the straight line connecting them.

This commonly introduces a presentation delay because interpolating between known states requires both endpoints to be available. Extrapolation can instead estimate a future position using available information, but an estimate may be wrong when the object changes direction or hits something.

Godot's documentation describes fixed-tick physics interpolation and its relationship to the rendering rate. [^2] It is a useful example of the distinction between the state of an object according to the simulation and the position used to draw it.

![A fixed-tick simulation timeline with intermediate rendered frames and an interpolation example](../../assets/images/ff-time-ticks.svg "Fourth Frame / original explanatory diagram")

The distinction also affects camera movement. A camera that follows an un-interpolated simulation position can produce a visibly uneven result even when the objects in the scene are interpolated correctly. Moving the camera and the objects according to different timing conventions can create apparent motion that does not exist in either system individually.

A developer can expose this problem by deliberately reducing the simulation tick rate in a test build and observing which elements move smoothly. The exaggerated circumstances make missing interpolation easier to see. Godot's documentation recommends such testing when investigating interpolation issues. [^3]

The intended production rate can then be restored. The purpose of the test is to examine the relationship between systems, not to suggest that a deliberately low simulation rate would be suitable for every game.

## Slow motion does not require a slow display

When a game slows down during a dramatic moment, it generally need not ask the monitor to present fewer images. A lower presentation rate would often make the motion less pleasant precisely when the game wants the player to pay close attention to it.

Instead, the game can reduce the rate at which selected systems advance in relation to real time. An interval of one second experienced by the player might correspond to a quarter of a second for particular activities in the simulated world.

It is useful to distinguish several clocks. Real time continues regardless of whether the game is paused. Gameplay time may advance at a modified rate. A user interface might remain responsive using an unscaled clock. Individual subsystems may have their own timing rules.

Imagine that slow motion begins while an enemy attack is in progress. The animation and the rules that determine when the attack can hit should remain consistent. If the animation slows but the collision window continues at its ordinary rate, the player could be struck before the displayed weapon arrives.

A similar issue arises when a cooldown continues while the world is slowed. This may be a legitimate design if the intention is to give the player an advantage. It may be a defect if the developer simply forgot that the cooldown uses a different clock.

The simulation policy must also account for physics. Reducing the number of fixed ticks undertaken per real second is one way to slow game time, but may reduce the frequency of visible state changes. Changing the duration of each step is another approach, with consequences for numerical behaviour. There is no universal policy appropriate to all engines and genres.

The design should specify which activities are affected by slow motion, which remain responsive and what happens when ordinary speed returns.

## Freezing a moment

Combat games often use brief pauses to communicate an impact. The preceding essay on combat examines hitstop as a means of presenting the result of an attack.

It is useful to think of hitstop as another decision about clocks. The game might suspend certain animation and movement updates for a few ticks while allowing some presentation effects and input handling to continue.

Whether the combat simulation itself continues depends on the rules of the game. An attack's recovery period may be delayed by the pause. A buffer may continue to accept a player's command. Other characters in the scene may or may not be affected by the same event.

These choices can substantially alter a game. A pause that feels satisfying in an isolated test may be less effective when several opponents are attacking and some of them continue moving. A short freeze that acknowledges an impact can become confusing when the player is unable to tell which of their commands were accepted during it.

A developer should record the intended semantics rather than leave the result to whichever timer happened to be easiest to access. In a multiplayer game, the relevant gameplay consequences also need to be consistent across participants.

The general lesson is that a small presentation effect can have surprisingly broad consequences if it changes a clock that other systems depend upon.

## Rewinding means remembering

A game such as *Braid* asks a different question about time. Instead of advancing the world more slowly, it allows the player to revisit an earlier arrangement of events.

Simply running the ordinary simulation backwards is rarely a sufficient implementation. An object may have been destroyed, a random value may have been generated and several distinct previous states may have produced the same current state. The information needed to reconstruct the past is not necessarily present in the result.

A game can retain snapshots of the state it intends to restore. A snapshot might contain positions, velocities, the state of active characters and the values of timers. The appropriate information depends on the things the player expects the rewind to affect.

Storing a full copy of the world on every tick can be expensive. Other possibilities include recording changes, retaining periodic snapshots with intervening commands or using a combination of approaches. Compression and limits on the history available to the player can help manage memory.

There is an important difference between restoring the rules of the world and restoring its presentation. An animation can often be reconstructed from a restored gameplay state. A sound already played cannot be unplayed. The game needs a policy for what the player hears and sees when events are revisited.

The same distinction arises in games whose rules exempt particular objects or information from a rewind. If some things remain unchanged while the rest of the world is restored, the implementation has to represent those exceptions explicitly.

A rewind mechanic is therefore also a design for memory. It defines which parts of the past can be recovered and which consequences are intended to survive.

## Correcting the past in an online game

Networked games confront another reason to reconsider a state that has already been calculated. Information from another computer does not arrive instantly.

A straightforward input-delay approach waits until the necessary information is available before applying a command. This can preserve consistency, but makes the controls feel slower as the delay increases.

Rollback networking can allow a player's local input to be processed while information about a remote player's input is still in transit. The game predicts the missing input and proceeds. If the actual input later differs from the prediction, it restores an appropriate earlier state and calculates the intervening ticks again using the corrected information.

The GGPO SDK is a well-known implementation of this approach for peer-to-peer games. Its documentation describes the requirements for saving and loading gameplay state and advancing a simulation frame without presenting its ordinary audiovisual result. [^4]

Imagine that a local player presses an attack button on tick 100. The remote player's command for that tick has not arrived, and the local simulation predicts that the opponent will continue their previous action.

On tick 103 the actual remote input arrives and indicates that the opponent performed a different action on tick 100. The local machine can restore the state immediately before that input, substitute the correct command and recalculate ticks 100 through 102 before proceeding.

If the prediction was correct, there may be no need to repeat that work. If it was wrong, the visible result may need to change. The goal is to keep the response to local input relatively immediate while making corrections as unobtrusive as practical.

The network delay has not disappeared. The system has chosen how to present an experience under conditions in which some information is necessarily late.

## Why determinism matters

Rollback works most naturally when the game can reproduce the same authoritative state from the same earlier state and the same sequence of inputs.

Several common implementation details can interfere with that requirement. A gameplay rule might read the current system clock, depend on an unstable iteration order or obtain a random value from a generator whose state was not restored. Small numerical differences may accumulate when different machines perform floating-point calculations under different conditions.

Fixed timesteps help by making the sequence of simulation intervals consistent, but do not establish determinism by themselves. The developer must also account for the inputs to those calculations and the state upon which they depend.

An appropriate test can save a simulation at a particular tick, advance it through a known series of inputs, restore the saved state and advance it again. The resulting authoritative state should match according to the game's defined equivalence rules. A state hash can help identify a divergence, and a detailed comparison can reveal the first field that changed unexpectedly.

This also has value outside multiplayer. Replays, automated tests and reproducible bug reports all benefit from being able to reconstruct the circumstances in which an event occurred.

The state included in a snapshot should cover the rules that determine future outcomes, not merely the values visible on the screen. An enemy's hidden decision timer may be just as important as its position.

## The player has a clock too

The experience of time in a game is not determined entirely by the simulation rate. A difficult encounter can seem to pass quickly because it demands attention. A short wait for an unresponsive menu can feel considerably longer.

Games use timing to create contrast. An interval of quiet exploration can make the next interruption more significant. A deliberate slow-motion effect can give the player an opportunity to notice a relationship between events that ordinary movement would conceal.

There is no simple conversion between simulated seconds and the subjective value of a player's time. A designer must understand which activities deserve the attention the game is asking for.

For engineers, the corresponding discipline is to make the underlying clocks explicit. A timer should belong to the system whose time it measures. A replay should use the tick information needed to reproduce its events. A pause should not unexpectedly affect unrelated services, and a visual interpolation should not quietly become authoritative game state.

A computer can present several different accounts of the same instant and correct an earlier one when necessary. The achievement of a good game is to make those arrangements comprehensible through play.

The player should have the freedom to think about the passage of time when that is the subject of the game, and very little reason to think about it when the software is merely doing its job.

[^1]: Glenn Fiedler (2004), [Fix Your Timestep!](https://www.gafferongames.com/post/fix_your_timestep/), Gaffer on Games.
[^2]: Godot Engine, [Physics interpolation introduction](https://docs.godotengine.org/en/stable/tutorials/physics/interpolation/physics_interpolation_introduction.html).
[^3]: Godot Engine, [Using physics interpolation](https://docs.godotengine.org/en/latest/tutorials/physics/interpolation/using_physics_interpolation.html).
[^4]: GGPO, [Rollback Networking SDK](https://www.ggpo.net/) and [Developer Guide](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md?plain=1).
