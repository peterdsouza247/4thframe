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

The first victory in a game project can be a wonderfully misleading thing. Your character moves. An opponent attacks. Press the right button and the opponent falls over. All of a sudden, you can play something that wasn't there yesterday.

Then you realise how much is still unknown.

I've encountered this in my own projects. In *Harrowick*, the existence of a working escort system didn't settle whether leaving the lantern and returning to it would make for an interesting adventure. In *Stancebreaker*, legal card plays didn't automatically produce the rhythm I wanted from a duel. The software could be doing precisely what I'd asked it to do.

As a programmer, I'm fascinated by the fact that games bring together so many familiar engineering problems and then add a rather elusive requirement: someone needs to enjoy the result. Modern engines help us enormously with the first part. They cannot settle the second on our behalf.

[TOC]

## A specification cannot settle whether the game is fun

Think of a conventional software requirement: transfer an amount between two accounts. The implementation has a recognisable set of obligations. It needs to calculate the correct values, protect the relevant data and provide a useful account of the result.

A game may have similarly precise requirements concerning inventory, saving or movement. Its most important creative objectives are often less readily expressed.

Suppose a game is intended to make the player feel responsible for a group of travellers. The developer can specify a condition in which the group loses health. Whether this condition encourages interesting decisions or produces an unpleasant obligation needs to be examined through play.

Tracy Fullerton's playcentric approach to game design emphasises practical experimentation and playtesting. [^1] The relevant lesson is that the experience needs to be investigated while the team is still capable of changing the rules that produce it.

A prototype isn't necessarily the first crude version of a settled design. Sometimes it is how we discover the design.

## The difficulty multiplies between features

Imagine a character action game with movement, combat and inventory systems. Each can function correctly in a deliberately constructed test.

Now allow the player to change weapons while moving. They can be interrupted by an enemy. Their character may acquire an item at the same moment that they are defeated. The software might permit saving during the encounter.

Every additional permission changes the situations the older systems have to handle. Adding the new feature may be the easy part. It is preserving the relationships between them.

An animation can finish after the character has entered a different state. A delayed event can refer to an object that no longer exists. A resource can be recorded as having been spent by one system but not by another.

Robert Nystrom's *Game Programming Patterns* examines ways of organising recurring problems in game software, including game loops, state and communication between systems. [^2] Such patterns are useful when they make responsibilities and relationships comprehensible. They do not remove the need to define which relationships should exist.

Small games need clear ownership of their important rules too. Which system owns a character's health? When is an action permitted to change it? What needs to remain true after an interrupted action? These decisions make later testing and modification considerably easier.

## A game is also a large collection of authored material

The enemy's decision-making algorithm is only one of its many ingredients. It may require a visual identity, animations, audio, collision geometry, data describing its attacks and appropriate circumstances in which to appear.

Those assets have to tell the same story as the rules. An attack whose collision becomes active considerably earlier than its animation suggests can be difficult to interpret. An enemy whose appearance implies enormous strength but behaves like a fragile ordinary opponent may undermine the intended experience.

An appropriate asset pipeline gives the team a means of producing, validating and updating these materials. Naughty Dog's public presentation on *Uncharted 2* art direction describes the process of taking environmental concepts into interactive three-dimensional spaces. [^3] It illustrates the amount of coordination associated with making an attractive image into a place where meaningful gameplay can occur.

You needn't recreate a large studio's toolset. It does need to understand the work required to turn a concept into an asset that can be used reliably.

As someone who has had to integrate sprites and other assets, I appreciate simple conventions: consistent names, known dimensions and checks that catch a missing file. They can prevent a surprisingly large amount of repeated investigation when new content is introduced.

## The game has to operate in real time

In many ordinary applications, waiting a moment for an expensive calculation is a minor inconvenience. In a game, a similar delay can change the result of an action.

At sixty presented frames per second, the interval between frames averages approximately 16.7 milliseconds. Not every game requires that particular presentation rate, and different systems may execute at different frequencies. The example nevertheless illustrates how little time is available to prepare a continuously responsive experience.

The work can include simulation, collision, animation, resource loading and rendering. Some operations can proceed concurrently. Others have dependencies that determine when their results can be used.

The technical articles in Fourth Frame's earlier collection examine several of these problems separately. Streaming manages the preparation of a world whose resources cannot all be available at once. Save systems preserve the relevant history of an adventure. Rendering preparation can interrupt the display of an otherwise correctly functioning simulation.

The lesson is one worth remembering in real-time software: a correct result can arrive too late.

## The player is an excellent source of unusual circumstances

I know how I'm supposed to play the game I've built. A newcomer has the lovely freedom of ignoring that intention.

They might try to interact with a decorative door, leave a conversation halfway through it or use an ability in a place that seemed too unimportant to test. Their choices can reveal a flaw in the software. They can also reveal that the interface has communicated an intention the designer did not mean to express.

An effective testing programme distinguishes those problems. Automated checks can examine important rules and known regressions. Exploratory tests can investigate the relationships between systems. Playtests can reveal whether someone understands the circumstances and finds an activity worthwhile.

Accessibility adds further considerations. Microsoft's Xbox Accessibility Guidelines offer a useful collection of design and testing questions concerning how people perceive information and operate games. [^4] A game that works on the developer's machine with the developer's preferred input arrangement has not necessarily established that its intended audience can use it.

Testing has to continue across the supported hardware, storage conditions, screen sizes and controls. Every new platform adds a responsibility. A successful export doesn't establish that the game is ready for somebody to play there.

## A small game still has to be finished

The prototype may demonstrate the lovely part of your idea while omitting almost everything a stranger needs to enjoy it.

A release needs a useful beginning, some appropriate means of explaining its rules, a coherent collection of activities and a way to preserve the progress it promises to preserve. It needs distribution arrangements, support information and a comprehensible description of what somebody will receive.

Supergiant's account of developing *Hades* in Early Access describes the importance of evolving the game with community feedback. [^5] That is an example of a production arrangement intended to preserve opportunities for learning while work continues. It is not evidence that every prototype should be sold before it is finished.

A small studio can benefit from defining the smallest complete experience it can provide. That experience might be much less elaborate than the first concept. If it is coherent, enjoyable and supportable, the reduction in scope may represent a substantial improvement in the project.

Making a video game is difficult because software engineering, creative judgement and production decisions continually influence one another. Making a good one requires the team to recognise when an accomplishment in one area has failed to address a problem in another.

The moment somebody plays a build without needing the developer beside them is an especially interesting one. They may miss the feature you've spent weeks on and find a little delight you hadn't considered. That is when making the game begins to teach you what the game ought to be.

[^1]: Tracy Fullerton, [Game Design Workshop](https://www.gamedesignworkshop.com/), author site and overview.
[^2]: Robert Nystrom, [Game Programming Patterns](https://gameprogrammingpatterns.com/), online book.
[^3]: Naughty Dog, [Uncharted 2 Art Direction](https://www.gdcvault.com/play/1012449/), GDC session description.
[^4]: Microsoft, [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).
[^5]: Supergiant Games, [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/), including its account of Early Access.
