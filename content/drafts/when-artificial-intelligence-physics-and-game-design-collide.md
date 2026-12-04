---
title: "When Artificial Intelligence, Physics and Game Design Collide"
slug: "when-artificial-intelligence-physics-and-game-design-collide"
type: "Long read"
description: "How GTA VI’s vehicle simulation and NPC interactions illuminate the engineering of emergent gameplay, system contracts and believable consequences."
summary: "How GTA VI’s vehicle simulation and NPC interactions illuminate the engineering of emergent gameplay, system contracts and believable consequences."
deck: "An engine can obey all its local rules and still produce something ridiculous."
category: "Games / Technology"
tags: ["GTA VI","Rockstar Games","Game AI","Physics","Emergent gameplay","Systems design"]
related: ["a-thousand-things-happening-at-once-gta-vi","the-invisible-engineering-of-believable-human-movement","how-do-you-make-chaos-feel-fair"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A physical collision has several meanings in a sandbox. The physics system calculates contact, an animation system interprets bodily movement, a traffic system finds a new path, and nearby characters may decide they have witnessed something important. A coherent response is not guaranteed simply because each calculation is correct.

Game design determines which of those responses become meaningful consequences. A single collision may therefore be a physical event, a narrative event and a change in the rules governing the immediate encounter. This chapter is about the interfaces between those interpretations.

[TOC]

## The car is more than an object that moves

Rockstar's technical director for physics, Ben Lyons, described the redevelopment of the vehicle simulation in an interview published by TechRadar on 24 November 2026. The work drew on experience with real vehicles, and the new aircraft simulation considers individual aerodynamic components and the effects of environmental conditions. [^1]

This is valuable evidence of the ambition behind the system. It does not establish how every other system in the game consumes the information the simulation generates. That is the engineering question I find particularly interesting.

Suppose a game's simulated vehicle can lose the use of a wheel. The physics system may correctly calculate its altered movement. The driver now needs to recognise that the original route is no longer viable. An animation system needs to represent what is happening inside the vehicle. An audio system needs to know which sounds remain appropriate. A mission that required the vehicle to arrive somewhere must decide whether its objective can still be achieved.

The extra detail in one system has created new obligations for four others. If they are ignored, the highly accurate vehicle may continue to be driven by an extraordinarily optimistic character.

## Let each system have a clear responsibility

In enterprise software, I would be wary of several components independently deciding whether a transaction has completed. An equivalent difficulty occurs when several parts of a game can change the same piece of state without agreeing on its owner.

A hypothetical character is knocked off a bicycle. The physics system determines the physical impact. The character's state controller decides whether they remain able to act. The animation system expresses that state. Navigation recalculates the available routes. Other characters receive an event they can interpret according to their own circumstances.

This arrangement is not the only one possible, but it demonstrates a useful distinction between the authoritative decision and its representation. A particularly elaborate animation should not accidentally restore movement to a character who is still incapacitated. A delayed decision from navigation should not send the character towards a bicycle that no longer exists.

Events should carry enough context to be meaningful. An object identifier, the type of change and a simulation timestamp may be sufficient for one notification. A critical action may also require confirmation that the relevant object still exists and that the action remains valid. The necessary guarantees depend on how the engine schedules its work. A queue is not a substitute for agreeing on those guarantees.

## Behaviour is a question of interpretation

A collision is a physical event. Fear is an interpretation of it. Two characters can witness the same incident and react differently without either being incorrect. A pedestrian may step away from a disturbance while a character responsible for public safety might approach. A driver may be unaware of something that occurred behind them.

Game AI needs an appropriate representation of the world available to the character, rather than unrestricted access to everything the engine knows. It also needs the ability to change its intentions when circumstances change. A character committed to a complicated animation should not necessarily remain committed when the scene has become dangerous.

There are costs to evaluating these possibilities. Updating every character's complete decision process every simulation tick could consume resources better spent elsewhere. An engine can update less important agents less frequently, schedule costly queries or use coarser representations for distant activity. Important events can prompt an update rather than waiting for the next ordinary interval. These are general design techniques, not confirmed details of Rockstar's implementation.

IO Interactive's GDC presentation on *Hitman: Absolution* describes multiple software layers supporting NPC decisions and animation. [^2] A separate *Hitman 2* session addresses scalable crowds and physical destruction. [^3] Both are helpful comparative examples of the need to coordinate rather different systems.

## An amusing accident is not always a defect

The attraction of systemic play is that some incidents will be more interesting than the individual rules suggest. A plan fails in a surprising way and the player discovers an unexpected alternative. That is a rather good reason to build systems instead of scripting every incident.

There are limits. A broken traffic light might create an entertaining obstruction; it should not make the rest of an adventure permanently unavailable. A frightened civilian behaving oddly can be amusing; dozens of civilians entering the same impossible state will undermine the illusion. The developer needs to establish which unexpected outcomes the game ought to accept and which violate an important promise.

Rockstar's November update corrected a number of issues involving ambient characters' reactions and partner behaviour. [^4] These public symptoms illustrate the kinds of experiences that need attention, but not the internal causes of the defects. An apparent behavioural problem might originate in navigation, animation, data or a relationship between them.

## Build the rules before building a city

For a smaller studio, I would begin with a modest environment containing a few different characters and objects. Give them meaningful rules and observe what happens when those rules overlap. Identify ownership of important state, introduce checks for impossible combinations and make the decisions visible to a developer through debugging tools. If one room produces interesting interactions, there is a reason to build another room.

If it produces nonsense, a thousand more rooms are unlikely to improve the situation.

The incident belongs to several disciplines, but it must make sense to one person: the player. The architecture earns its complexity when their experience is more coherent, not merely more elaborate.

[^1]: Rob Dwiar, TechRadar, [Rockstar's physics director on rebuilding vehicle simulation](https://www.techradar.com/gaming/gta-6-technical-director-explains-how-rockstar-completely-rewrote-the-vehicle-simulation-for-believability-and-how-unique-aircraft-offered-a-higher-fidelity-experience-every-gta-is-an-evolution-from-the-last), 24 November 2026.
[^2]: IO Interactive, [Creating the AI for the Living, Breathing World of Hitman: Absolution](https://gdcvault.com/play/1019411/Creating-the-AI-for-the), GDC session description.
[^3]: IO Interactive, [Creating a Scalable and Destructible World in Hitman 2](https://gdcvault.com/play/1030453/Creating-a-Scalable-and-Destructible), GDC session description.
[^4]: Rockstar Games Support, [Title Update 930.087.001](https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s), 30 November 2026.
