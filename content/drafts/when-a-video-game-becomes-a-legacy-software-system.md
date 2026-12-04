---
title: "When a Video Game Becomes a Legacy Software System"
slug: "when-a-video-game-becomes-a-legacy-software-system"
type: "Long read"
description: "Rockstar’s evolving technology offers a case study in software longevity, compatibility, technical debt and the cost of replacing successful systems."
summary: "Rockstar’s evolving technology offers a case study in software longevity, compatibility, technical debt and the cost of replacing successful systems."
deck: "The old code is sometimes the reason the new game can exist."
category: "Games / Industry"
tags: ["GTA VI","RAGE","Software architecture","Technical debt","Game engines"]
related: ["the-world-that-loads-before-you-see-it","the-death-of-the-finished-game","a-thousand-things-happening-at-once-gta-vi"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

There is a particular sort of optimism associated with the phrase *rewrite it from scratch*. It usually occurs shortly before somebody discovers why the old implementation had so many peculiar exceptions.

A successful video game engine acquires years of such exceptions. Some are regrettable expedients. Others are the accumulated answers to questions that only became apparent when a game was put into the hands of several million people. Distinguishing between the two is a much more interesting engineering problem than counting lines of old code.

Rockstar offers a useful historical example. Its earlier three-dimensional GTA games belong to the RenderWare era; GTA IV, Red Dead Redemption and Max Payne 3 belong to the era of Rockstar's own RAGE technology. In a 2011 developer Q&A, Rockstar explicitly described extending behaviours used in GTA IV and Red Dead Redemption for Max Payne 3, combining its engine with a customised version of NaturalMotion's Euphoria technology. [^1] This is a documented example of technology evolving across very different games, not evidence that the same implementation survives untouched in GTA VI.

[TOC]

## An engine is a collection of commitments

The code that draws a character is only part of a game engine. Artists need an arrangement for exporting characters. Animators need rigs and tools. Designers need a means of placing them in the world. Testers need ways of examining what the characters are doing. A great many pieces of authored material eventually depend on the decisions made by the engine team.

Replace the animation subsystem and the cost might include converting assets, changing authoring tools, training staff and checking the results of thousands of interactions. A new implementation that runs twice as fast may be a considerable achievement. The production team still needs to know how many months it will spend making existing material compatible with it.

This is a familiar problem in enterprise software. A new service can be lovely in isolation while the effort of replacing its predecessor is dominated by the clients that rely on the old behaviour. Games add a curious requirement: even an objectively more accurate simulation can be an undesirable change if it makes a familiar action less enjoyable.

## Not all old code is debt

Technical debt describes a future cost imposed by a decision, not an age at which code becomes embarrassing. A reliable collision routine that has served several projects may be an asset. A more recent routine whose assumptions are scattered throughout the codebase may be a liability.

The useful questions are whether a system makes necessary changes difficult, whether its failures are diagnosable and whether it can support the capabilities the next game requires. Martin Fowler's discussion of technical debt distinguishes deliberate trade-offs from less considered decisions. [^2] A team may reasonably borrow time to test an uncertain idea; it ought to account for the cost when that idea becomes a commitment.

There is a powerful argument for incremental replacement. Establish observable behaviour, define a boundary around the old system and introduce the new implementation behind a suitable interface. Test both where comparison is meaningful. Convert the content in manageable groups. Retire the previous implementation when the consumers no longer require it. This is a possible migration strategy, not a description of Rockstar's internal engineering.

## Preserve the knowledge as well as the code

A game engine is also an education that a company has given itself. The people who built the previous world know which tools disappointed its artists and which performance measurements turned out to be misleading. Retaining them, writing down decisions and giving newcomers useful tests can make the next project less mysterious.

The October 2026 reporting on GTA VI included an observation from technical lead Phil Hooker that the tools, engine and team developed during the project should make future work faster. [^3] That is an aspiration worth remembering when people assume every subsequent title must take longer than its predecessor. A major investment can reduce the cost of the next undertaking, provided the technology and knowledge remain usable.

There is a lesson here for independent developers tempted to create a new framework with every game. A modest, dependable system for saving progress or importing artwork may be more valuable than a clever new architecture. Reuse it where it suits the next project, improve the parts that obstruct new work and abandon it when the evidence justifies doing so.

A studio inherits more than a collection of functions from its earlier projects. It inherits the reasons for their existence. Preserving those reasons can be just as consequential as preserving the code.

[^1]: Rockstar Games, [Asked & Answered: Max Payne 3, L.A. Noire, Red Dead and More](https://www.rockstargames.com/newswire/article/ak14o88381o725/asked-answered-max-payne-3-la-noire-red-dead-and-more.html), 2011.
[^2]: Martin Fowler, [Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html), 2009.
[^3]: The Verge, [We might not have to wait 13 years for the next GTA](https://www.theverge.com/games/1011028/next-gta-faster-development), 14 October 2026, reporting on Bloomberg's interview.
