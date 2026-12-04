---
title: "The Art of Making a City Feel Alive"
slug: "the-art-of-making-a-city-feel-alive"
type: "Long read"
description: "How GTA VI approaches NPC identities, urban routines, crowds and the illusion of a city that exists independently of the player."
summary: "Population is a technical achievement. Giving a population a reason to be somewhere is a creative one."
deck: "A city becomes interesting when the people in it appear to have something better to do than wait for you."
category: "Games / Design"
tags: ["GTA VI","Rockstar Games","NPC design","Open worlds","Simulation","Crowds"]
related: ["a-thousand-things-happening-at-once-gta-vi","the-difference-between-a-beautiful-world-and-a-believable-one","the-extraordinary-amount-of-work-behind-ordinary-things"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

Stand still in an open-world game and watch the pavement. A convincing population is harder to sustain under quiet observation than during a frantic chase, when the player has other things to worry about.

Stay near the same shop for a while, however, and the population begins to reveal its peculiarities. A man may walk past every minute wearing the same clothes. Two people may spend an afternoon having the same disagreement. A shopkeeper may have an apparently unlimited capacity for standing behind a counter without needing to eat, go home or have an opinion about anything that has happened in the street.

None of this need be a problem in a game whose ambitions lie elsewhere. I have enjoyed plenty of towns populated by people who exist principally to sell me a sword. A game interested in representing contemporary urban life has set itself a different task.

The population of Leonida needs to create the impression that it has a life of its own, even though a large part of the software is necessarily concerned with what the player is doing.

[TOC]

## Give people reasons to be there

Rockstar's senior open-world design director Steven Messinger explained to TechRadar in December 2026 that the designers established extensive background histories for elements of the world that players might only partially discover. He described the fictional relationships underlying the game's criminal organisations as an example. [^1]

The useful lesson is that somebody doing something in the world should have a reason that survives scrutiny. A character can occupy a place because it is their workplace, because they are visiting somebody or because they have an obligation elsewhere. The reason may never be explained in dialogue.

Compare that with populating a street by selecting a random character and a random idle animation. The latter approach can generate considerable visual variety, yet the results may not amount to a comprehensible society. A person wearing formal clothes in an unlikely setting may be a plausible exception; a whole population of equally unlikely exceptions is less convincing.

Designing background relationships creates constraints that can guide the work of several departments. The writers know what a person might talk about. The artists know what they might wear. Designers can decide what they should do and what might cause them to change their plans. This is world-building with practical consequences for production.

It would be a mistake to interpret the account as proof that every inhabitant is simulated at full complexity everywhere. A designer can establish an elaborate fictional structure without having a processor execute every part of it at all times.

## Variety needs a little organisation

In another interview, visual development lead Miriam Bellard and technical art lead Valmor Garcia described Rockstar's work on giving ordinary characters visual and behavioural identities, supported by shared character technology. [^2] The effort matters because a person who happens to be in the background of one player's adventure may be standing directly in front of another player's camera.

A hypothetical population generator could give each character a region, occupation, age range, clothing preference and selection of appropriate activities. These attributes need not determine everything, but they can help avoid combinations that undermine the fiction. They could also encourage distinctions between the kinds of people encountered in different neighbourhoods.

There is a danger in making such rules too tidy. Real cities contain people whose lives do not correspond to the marketing brochures. A fashionable neighbourhood can contain somebody dressed for work on a building site. An expensive shop may have a customer who looks uncomfortable there. Exceptions are useful when they suggest a story rather than expose an indiscriminate random-number generator.

A system needs variation at more than one level. Changing a shirt helps disguise repeated models. Changing posture, pace, interests and responses helps disguise repeated behaviour. Giving two characters different relationships to their surroundings can make them interesting even when their outward appearance is similar.

## A crowd is not a hundred isolated decisions

Imagine a bus arriving at a busy stop. One passenger wants to get on, another is getting off and a third has decided that the most convenient place to check their phone is the doorway.

Each person's movement can be individually reasonable while the combination is a disaster. Anyone who has travelled on a crowded bus will recognise that a limited amount of inconvenience is actually desirable in a convincing simulation. The problem is getting the virtual passengers to recover from it.

Navigation, collision avoidance and behaviour selection have to cooperate. A person can wait for a gap, make space for another or abandon an activity that is no longer possible. Craig Reynolds' work on steering behaviours offers a classic explanation of how local movement decisions can contribute to coordinated group behaviour. [^3] This is an industry example rather than a claim that Rockstar uses his particular implementation.

In a game, the difficulties increase when the player enters the crowd. The characters need some means of deciding which interruption is important. A minor obstruction is a different circumstance from an immediate danger. An appropriate reaction needs to be visible and comprehensible without making every pedestrian appear to share one nervous system.

## The city only needs to be as complicated as the experience demands

A full simulation of every person's day, including everyone in distant buildings, would impose considerable computational costs. An alternative is to preserve only the information needed to maintain the illusion and to expand the detail when it becomes relevant.

A character might have an abstract work schedule while distant, and a fully animated presence while nearby. The difficult part is preserving continuity. A shop cannot appear busy, instantly become empty when the player crosses an arbitrary boundary and then repopulate with entirely different people on their return without risking the illusion.

These are possible engineering approaches, not a description of RAGE's undisclosed population scheduler. They suggest an important question for designers: what does the player reasonably expect to remain true when they are not looking?

A world can be computationally economical and still feel persistent if it protects the right relationships. It can also be computationally extravagant and feel artificial if its characters have no convincing reasons for their actions.

## An accomplishment measured in inattention

The independent review by Ars Technica describes impressive variety among the crowds in GTA VI. [^4] That observation is useful evidence of the result, but the production question remains more interesting to me than the numerical question of how many people can fit into a street.

A believable population gives the player permission to stop treating the scenery as scenery. There may be a reason to watch somebody leave a building or to listen to an argument whose resolution has no bearing on a mission. The game becomes a place to visit, not simply an itinerary to complete.

Small games can accomplish something similar with a remarkably small cast. Give five villagers distinct routines and credible relationships before adding fifty strangers who behave identically. A town that changes after an important event can be more persuasive than one that is enormous but indifferent.

A city has acquired a personality when its inhabitants appear to have reasons for being there that are more interesting than their proximity to the player.

[^1]: TechRadar, [Rockstar on the complex structure of GTA VI's open world](https://www.techradar.com/gaming/gta-6-dev-says-its-complex-world-design-is-like-this-big-machine-is-always-running-even-when-players-arent-there-our-gang-compounds-have-a-complex-drug-network-weve-fully-mapped-out), 3 December 2026.
[^2]: TechRadar, [Rockstar's approach to crafting NPCs and their world](https://www.techradar.com/gaming/everything-from-industrial-to-scruffy-to-decadent-to-dangerous-we-get-to-design-all-of-that-gta-6-devs-share-the-process-of-crafting-every-individual-npc-and-the-world-they-inhabit), 21 November 2026.
[^3]: Craig Reynolds, [Steering Behaviors For Autonomous Characters](https://www.red3d.com/cwr/steer/), 1999.
[^4]: Kyle Orland, [Grand Theft Auto VI: The Ars Technica review](https://arstechnica.com/gaming/2026/11/grand-theft-auto-vi-the-ars-technica-review/), November 2026.
