---
title: "The Extraordinary Amount of Work Behind Ordinary Things"
slug: "the-extraordinary-amount-of-work-behind-ordinary-things"
type: "Long read"
description: "A look at how GTA VI’s everyday interactions depend on animation, asset production, state management, sound and careful testing."
summary: "A door, a drink and a person are enough to expose the complexity of building interactive worlds."
deck: "The trouble with making an ordinary object interactive is that somebody will eventually interact with it."
category: "Games / Design"
tags: ["GTA VI","Rockstar Games","Game development","Interaction design","Asset pipelines","Technical design"]
related: ["the-invisible-engineering-of-believable-human-movement","how-do-you-test-a-game-like-gta-vi","the-difference-between-a-beautiful-world-and-a-believable-one"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A door in a film is a particularly obliging object. It opens when the script requires it, is closed when the next shot begins and rarely creates a dispute between the sound department and the person responsible for the actor's skeleton.

A door in a video game has a less straightforward existence. It has to accommodate a player who approaches from the wrong side, walks away while opening it or returns to it after saving the game. If the character happens to be carrying something, opening the door can become a different activity altogether.

Rockstar's gameplay animation director Mike Jones gave TechRadar an example of the attention paid to GTA VI's ordinary interactions: the behaviour of a character using a door while carrying drinks. [^1] I like this example because it would make a dreadful bullet point on the back of a game box. It is unlikely to persuade anybody to spend money on a new console. It nevertheless contains a miniature version of a very large development problem.

[TOC]

## First, build a door

A decorative door requires enough material to look convincing from the positions in which it can be seen. An interactive one requires additional agreements.

The model needs a sensible pivot. Its collision needs to represent the relevant physical space. The game needs to know which side the character is on, whether the door can open and what happens if the available space is obstructed. The sound should correspond to the motion. If the door has a lock, the game needs a comprehensible way of communicating its condition.

Now give the player a glass in each hand. Should they open the door with a shoulder, transfer the glasses to one hand or wait for somebody else to open it? What happens if the game permits them to draw a weapon at the same instant? Those are hypothetical design questions, not a list of GTA VI's implemented options.

The artist could supply a number of performances. A programmer needs to arrange for the appropriate performance to be selected and for its consequences to occur at sensible moments. The design has to define which actions can be interrupted and which cannot. A tester needs to examine both the intended interaction and the less convenient situations created by other features.

It is possible for everybody to deliver their respective work and still have a door that fails to behave convincingly. Integration is itself a task.

## Animation is a conversation with gameplay

Consider a character picking up a cup. At what point does the cup become part of their inventory or attach to their hand? Does the attachment happen when they begin reaching, when the fingers make contact or when the animation ends?

Making the change too early can cause the cup to jump through the air. Making it too late can leave it sitting on the table while the character appears to carry it. If the character is interrupted halfway through the movement, the software needs to settle whether the cup was acquired at all.

A common approach is to place meaningful events in the animation that the gameplay code can respond to. These events can signal contact, release or some other transition. Epic's documentation on Animation Notifies gives an accessible example of how a general-purpose engine supports this relationship. [^2] The existence of that mechanism in Unreal does not establish the details of Rockstar's own engine.

In software terms, the important thing is establishing a coherent state transition. If the item has been taken, it should not also be available on the table unless the design expressly allows duplication. If the operation was cancelled before the relevant transition, the item should remain available. The animation and the underlying state must tell the same story.

## A hundred ordinary objects become a production system

Creating one impressive interactive object is a satisfying accomplishment. Creating a large collection of objects that follow consistent conventions is a different production challenge.

Consider the number of properties that might need to accompany a model: interaction positions, collision, sounds, permissible animations, state changes, visual variants and dependencies. A team can define common data structures for families of objects instead of independently programming every instance.

A generic arrangement still needs to accommodate artistic differences. A heavy steel door and a fragile cupboard door should not necessarily move or sound alike. Shared systems are most valuable when they make sensible variation economical rather than forcing everything to behave identically.

Asset validation can help. A tool can check that a required animation exists, that an interaction point has been defined or that a referenced sound has not disappeared during an update. These checks cannot establish that the resulting interaction feels natural, but they can spare a tester from repeatedly discovering avoidable omissions.

Jason Schreier's Bloomberg feature on GTA VI discusses the extraordinary layering of work involved in creating a virtual nightclub. [^3] An important implication is that content production cannot be separated neatly into independent objects. The combination of performances, props, sound and atmosphere is the thing the audience experiences.

## An ordinary object has an ordinary sound

A particularly delightful detail emerged in Rockstar's discussion of audio with TechRadar. The sound of refrigeration equipment varies with the fictional condition of a shop. [^4] It is a lovely example of how one apparently unimportant object can communicate information about its surroundings without a line of exposition.

This does not require every appliance to become a fully simulated appliance. The result needs to support the fiction. If the refrigerator is noisy, its contribution should fit the environment's other sounds rather than overwhelm important dialogue. If the player walks outside, there should be a sensible change in what they hear.

There are creative costs to an excess of detail. An interaction that is interesting once may become an obligation if it is repeated hundreds of times. A realistic delay can interfere with the pacing of an adventure. An animation that the player has to watch every time they undertake a routine task may eventually make them wish they could purchase a less realistic door.

The choice to make an object interactive should therefore include a decision about how frequently the audience will encounter it and what the interaction adds to the experience.

## A useful test for ambition

If I were adding a new family of interactive objects to a small game, I would establish the rules with one representative example. What can interrupt the action? Which state needs to survive saving? What feedback tells the player that it worked? Can the same machinery support another object without demanding a collection of exceptions?

The second example would be deliberately different from the first. That is often when the supposedly general design reveals its very particular assumptions.

GTA VI's scale makes the attention to mundane activities unusually striking, but the lesson is available to almost any developer. The world is judged through encounters with its individual parts. One inconsistent interaction can draw attention to the artificiality of several others.

The next attractive feature should earn its place against the maintenance obligations it creates. Sometimes an existing object, made useful in more circumstances, offers a better return than a new object made only to be admired.

[^1]: TechRadar, [Rockstar's gameplay animation and everyday interactions in GTA VI](https://www.techradar.com/gaming/traversal-is-far-more-fluid-than-anything-weve-achieved-before-gta-6-dev-explains-how-leonida-demanded-faster-pacing-in-our-world-of-realism-compared-to-red-dead-redemption-2s-appropriate-slower-heartbeat), November 2026.
[^2]: Epic Games, [Animation Notifies in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-notifies-in-unreal-engine), industry technical example.
[^3]: Jason Schreier, [Inside the Making of Grand Theft Auto 6](https://bloomberg.com/features/2026-grand-theft-auto-6-making-of/), Bloomberg, November 2026.
[^4]: TechRadar, [Rockstar on GTA VI's dynamic soundscape and the sound of convenience-store equipment](https://www.techradar.com/gaming/gta-6-dev-says-rockstars-new-dynamic-soundscape-was-used-for-vice-city-and-even-convenience-store-fridges-which-have-their-unique-sounds-in-a-run-down-store-the-refrigerators-and-freezers-are-loud-and-sound-like-they-are-badly-maintained), November 2026.
