---
title: "Why Making a Video Game Is So Difficult"
slug: "why-making-a-video-game-is-so-difficult"
type: "Long read"
description: "Why game development is difficult even with modern engines: uncertain design, interacting systems, asset pipelines, testing, performance and commercial constraints."
summary: "The surprising distance between a successful prototype and a game that a stranger can enjoy from beginning to end."
deck: "Building the software is an enormous task. Finding out what software is worth building is another one."
category: "Games / Industry"
tags: ["Game development", "Software engineering", "Game design", "Game production", "Testing"]
related: ["ai-can-build-a-game-can-it-make-one-fun", "the-hidden-complexity-of-a-save-game", "the-technology-behind-seamless-worlds"]
cover_label: "BEHIND THE GAMES"
art: "campaigns"
---

A character walks across a room. An enemy attacks. You hit it a few times, its health reaches zero and it falls over. Congratulations: you've built a functional fight. Unfortunately, you've also arrived at the point where the expensive questions begin.

Is the opponent interesting to fight? Can the player understand what it is doing? Does the encounter remain interesting when it is repeated? Can the team create twenty variations of the room without making all of them feel identical? Will the software behave appropriately when the player performs an action the programmer did not anticipate?

A video game is difficult to make because its success depends on more than the correctness of its individual parts. Those parts have to create an experience that somebody else has good reasons to enjoy.

Modern engines give small teams capabilities that once required a much larger production. They can't tell a team which of those capabilities its game needs.

[TOC]

## A specification cannot settle whether the game is fun

A conventional software requirement may establish that a user should be able to transfer an amount between two accounts. The implementation has a recognisable set of obligations. It needs to calculate the correct values, protect the relevant data and provide a useful account of the result.

A game may have similarly precise requirements concerning inventory, saving or movement. Its most important creative objectives are often less readily expressed.

Suppose a game is intended to make the player feel responsible for a group of travellers. The developer can specify a condition in which the group loses health. Whether this condition encourages interesting decisions or produces an unpleasant obligation needs to be examined through play.

Tracy Fullerton's playcentric approach to game design emphasises practical experimentation and playtesting. [^1] The relevant lesson is that the experience needs to be investigated while the team is still capable of changing the rules that produce it.

A prototype is therefore not merely a rudimentary version of a known product. It can be a means of discovering what the product should become.

## The difficulty multiplies between features

Consider a hypothetical character action game with a movement system, combat system and inventory. Each can function correctly in a deliberately constructed test.

Now allow the player to change weapons while moving. They can be interrupted by an enemy. Their character may acquire an item at the same moment that they are defeated. The software might permit saving during the encounter.

Each new permission changes the situations in which the existing systems have to operate. The difficulty is not simply adding another procedure to a collection of procedures. It is preserving the relationships between them.

An animation can finish after the character has entered a different state. A delayed event can refer to an object that no longer exists. A resource can be recorded as having been spent by one system but not by another.

Robert Nystrom's *Game Programming Patterns* examines ways of organising recurring problems in game software, including game loops, state and communication between systems. [^2] Such patterns are useful when they make responsibilities and relationships comprehensible. They do not remove the need to define which relationships should exist.

A small game benefits from a clear account of the important rules. Which system owns a character's health? When is an action permitted to change it? What needs to remain true after an interrupted action? These decisions make later testing and modification considerably easier.

## A game is also a large collection of authored material

An enemy is not simply an algorithm capable of selecting an attack. It may require a visual identity, animations, audio, collision geometry, data describing its attacks and appropriate circumstances in which to appear.

The materials need to agree. An attack whose collision becomes active considerably earlier than its animation suggests can be difficult to interpret. An enemy whose appearance implies enormous strength but behaves like a fragile ordinary opponent may undermine the intended experience.

An appropriate asset pipeline gives the team a means of producing, validating and updating these materials. Naughty Dog's public presentation on *Uncharted 2* art direction describes the process of taking environmental concepts into interactive three-dimensional spaces. [^3] It illustrates the amount of coordination associated with making an attractive image into a place where meaningful gameplay can occur.

A small studio does not need to reproduce a large studio's tools. It does need to understand the work required to turn a concept into an asset that can be used reliably.

Consistent names, documented sprite dimensions and automatic checks for missing resources are inexpensive starting points. They can prevent a surprisingly large amount of repeated investigation when new content is introduced.

## The game has to operate in real time

An ordinary application can occasionally take a moment to perform an expensive calculation without substantially affecting the user's ability to complete its intended task. In a game, a similar delay can change the result of an action.

At sixty presented frames per second, the interval between frames averages approximately 16.7 milliseconds. Not every game requires that particular presentation rate, and different systems may execute at different frequencies. The example nevertheless illustrates how little time is available to prepare a continuously responsive experience.

The work can include simulation, collision, animation, resource loading and rendering. Some operations can proceed concurrently. Others have dependencies that determine when their results can be used.

The technical articles in Fourth Frame's earlier collection examine several of these problems separately. Streaming manages the preparation of a world whose resources cannot all be available at once. Save systems preserve the relevant history of an adventure. Rendering preparation can interrupt the display of an otherwise correctly functioning simulation.

Together they demonstrate a useful principle: a correct result that arrives too late may not be a satisfactory result.

## The player is an excellent source of unusual circumstances

A developer becomes familiar with the route through a game that demonstrates its intended features. A newcomer has no such obligation.

They might try to interact with a decorative door, leave a conversation halfway through it or use an ability in a place that seemed too unimportant to test. Their choices can reveal a flaw in the software. They can also reveal that the interface has communicated an intention the designer did not mean to express.

An effective testing programme distinguishes those problems. Automated checks can examine important rules and known regressions. Exploratory tests can investigate the relationships between systems. Playtests can reveal whether someone understands the circumstances and finds an activity worthwhile.

Accessibility adds further considerations. Microsoft's Xbox Accessibility Guidelines offer a useful collection of design and testing questions concerning how people perceive information and operate games. [^4] A game that works on the developer's machine with the developer's preferred input arrangement has not necessarily established that its intended audience can use it.

The work continues across supported hardware, storage conditions, display sizes and input methods. Every additional platform is a commitment to establish some degree of readiness on that platform, not merely another destination to which a build can be exported.

## A small game still has to be finished

A prototype can demonstrate the interesting part of an idea while leaving out most of the circumstances associated with a complete product.

A release needs a useful beginning, some appropriate means of explaining its rules, a coherent collection of activities and a way to preserve the progress it promises to preserve. It needs distribution arrangements, support information and a comprehensible description of what somebody will receive.

Supergiant's account of developing *Hades* in Early Access describes the importance of evolving the game with community feedback. [^5] That is an example of a production arrangement intended to preserve opportunities for learning while work continues. It is not evidence that every prototype should be sold before it is finished.

A small studio can benefit from defining the smallest complete experience it can provide. That experience might be considerably less elaborate than the first concept. If it is coherent, enjoyable and supportable, the reduction in scope may represent a substantial improvement in the project.

Making a video game is difficult because software engineering, creative judgement and production decisions continually influence one another. Making a good one requires the team to recognise when an accomplishment in one area has failed to address a problem in another.

The person who plays your game has no idea how much trouble the inventory gave you or how many evenings you spent on a save bug. They're going to care whether the adventure is worth having. That's a wonderfully unforgiving measure of the work, and one of the reasons I find game development so interesting.

[^1]: Tracy Fullerton, [Game Design Workshop](https://www.gamedesignworkshop.com/), author site and overview.

[^2]: Robert Nystrom, [Game Programming Patterns](https://gameprogrammingpatterns.com/), online book.

[^3]: Naughty Dog, [Uncharted 2 Art Direction](https://www.gdcvault.com/play/1012449/), GDC session description.

[^4]: Microsoft, [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).

[^5]: Supergiant Games, [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/), including its account of Early Access.
