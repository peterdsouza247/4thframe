---
title: "Designing for the Player Who Refuses to Follow the Rules"
slug: "designing-for-the-player-who-refuses-to-follow-the-rules"
type: "Long read"
description: "What GTA VI teaches us about sandbox unpredictability, mission design, systemic gameplay, player freedom and graceful recovery."
summary: "An open-world game must recognise the difference between a player breaking the rules and a player breaking the software."
deck: "The mission designer has provided a perfectly good vehicle. The player has other ideas."
category: "Games / Design"
tags: ["GTA VI","Sandbox games","Mission design","Emergent gameplay","Player agency","Software engineering"]
related: ["a-thousand-things-happening-at-once-gta-vi","how-do-you-test-a-game-like-gta-vi","why-gta-vis-most-interesting-design-decision-is-a-relationship"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

The most troublesome player a mission designer encounters may be the one who succeeds by an entirely different method. An elegant sequence of instructions can turn out to be an elaborate solution to a problem the player has already solved.

Imagine being asked to meet a character at a restaurant. The intended experience might involve a short drive, an exchange of information and the introduction of the next objective. The player arrives in a thoroughly damaged vehicle with the police in pursuit, changes their mind about entering the restaurant and leaves their companion halfway across the road.

None of this is particularly surprising behaviour from somebody playing *Grand Theft Auto*. The difficulty is deciding what the game ought to do about it.

In a December 2026 interview with The Washington Post, Rockstar's Rob Nelson described an initially open-ended sequence that the team subsequently made more prescriptive so that the music and narrative would have the desired effect. [^1] That reversal is more instructive than a simple celebration of freedom. The design team had to decide whether flexibility or the dramatic moment mattered more.

[TOC]

## A mission is a contract, not a route

A designer might begin with a sequence of intended actions: collect a vehicle, travel to a destination, meet a person and return with something useful. A programmer could implement that sequence quite faithfully. It might work beautifully when performed as intended.

Now suppose the player already has a suitable vehicle. What happens if they reach the destination without collecting the one placed there by the designer? If the important requirement was merely that the player arrive with a means of transport, the prescribed collection is unnecessarily restrictive. If the particular vehicle has narrative significance, the restriction may be entirely appropriate.

I find it useful to distinguish the intended outcome from the suggested implementation. A mission may depend on a character being present, a particular object being delivered or a conversation having taken place. These are conditions the software can understand without necessarily demanding that every preceding action occur in a particular order.

Consider a hypothetical objective to return an item. A robust design would specify whether the item can be lost, whether another character can carry it, what happens if the carrier is incapacitated and which circumstances allow the objective to be completed. The answers establish the boundaries of meaningful experimentation.

This isn't an argument for allowing everything. It is an argument for requiring the things that matter.

## The software must survive the player's success

We tend to imagine unusual player behaviour in terms of failure. A player who finds a more effective solution than the designer anticipated can create an equally awkward problem.

Suppose an encounter assumes that two characters will talk before one of them leaves. The player interrupts the arrangement by completing another objective early. If the game relies on the original conversation to update its progression, the subsequent adventure may become unavailable despite the player's apparent success.

This is the danger of distributing important changes across unrelated behaviours. If picking up an object, playing an animation and completing a conversation can each independently advance a mission, the software needs an account of which combinations are valid. Repeating an event should not accidentally create a second copy of an object. Cancelling a scene should not permanently consume the opportunity to finish an objective.

A useful approach is to express progression as explicit states and permitted transitions, with well-defined conditions for entering and leaving them. The implementation can then distinguish the physical act of collecting something from the narrative significance of having obtained it.

The state machine is an engineering model, not a claim about the exact tools Rockstar uses. Robert Nystrom's discussion of state in *Game Programming Patterns* provides a useful introduction to the technique. [^2]

## What should happen when the world gets in the way?

The appeal of a sandbox is that situations can arise without being specifically arranged for a mission. Traffic, weather, other characters and physical objects may interfere with what the designer hoped would happen.

There are several legitimate responses. The mission can accept the changed conditions and continue. It can temporarily suspend progression until the necessary circumstances exist. It can provide an alternative route to its objective. Or it can recognise that the attempt has failed and allow the player to try again.

The last response is not inherently a design failure. Some adventures depend on the consequences of losing an important object or person. But a restart should be comprehensible. A player who cannot establish why the story has stopped has ceased making decisions about the fiction and started trying to diagnose the software.

Rockstar's title update of 30 November 2026 includes fixes involving mission availability, duplicate mission instances and a missing map indicator. [^3] The notes are worth reading because they offer a rare public view of the kinds of obligations a game of this size must preserve. They do not identify the underlying code or establish that any particular development practice caused those problems.

A missing map indicator might appear trivial beside a spectacular graphics defect. If it deprives the player of the information needed to proceed, its significance is quite different. The appropriate measure is the effect on the adventure, not the apparent size of the malfunction.

## Freedom needs to be understandable

There is a reason some highly authored games impose restrictions during important scenes. The writer may need a particular revelation to arrive from a particular perspective. An animation may depend on two people occupying compatible positions. A carefully constructed dramatic sequence may be undermined by permitting unrelated activity at the wrong moment.

Restrictions are more readily accepted when the player understands their purpose and can anticipate them. An inconsistent restriction invites experiments that produce frustration rather than discoveries.

A sandbox designer can therefore treat restrictions as part of the language of the game. Establish which actions are generally available, communicate exceptions clearly and avoid allowing a choice in one circumstance only to punish an indistinguishable choice elsewhere.

The ideal is not a game that recognises every imaginable action. That would be an absurd undertaking. It is a game that maintains its promises across the actions it has invited people to perform.

The distinction is also useful for a small studio. You may only have three rooms, a few characters and one important object. Before adding another room, consider whether the object can disappear, whether the character can become unavailable and whether the player can still understand what to do next. Those questions can make the existing adventure considerably more satisfying.

There is a pleasure in discovering a solution the designer did not prescribe. Preserving that pleasure sometimes requires considerable restraint from the people who wrote the rules.

[^1]: The Washington Post, [The hardest choices that shaped GTA VI, explained by its creators](https://www.washingtonpost.com/entertainment/video-games/2026/12/03/gta-vis-quiet-moments-were-hardest-make-developers-said/), 3 December 2026.
[^2]: Robert Nystrom, [State](https://gameprogrammingpatterns.com/state.html), Game Programming Patterns.
[^3]: Rockstar Games, [GTAVI Title Update 930.087.001 Notes](https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s), 30 November 2026. The full notes contain mission names and may contain spoilers.
