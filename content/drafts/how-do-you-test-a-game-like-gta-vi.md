---
title: "How Do You Test a Game Like GTA VI?"
slug: "how-do-you-test-a-game-like-gta-vi"
type: "Long read"
description: "A software engineer's examination of open-world quality assurance, automated gameplay, combinatorial testing, regression suites and release readiness through GTA VI."
summary: "An open-world testing strategy must investigate the relationships between features, not merely establish that each feature works."
deck: "There are only so many hours in a tester's day. Unfortunately, the player has an astonishing number of ways to ruin it."
category: "Games / Development"
tags: ["GTA VI","Quality assurance","Game testing","Automation","Software engineering","Regression testing"]
related: ["designing-for-the-player-who-refuses-to-follow-the-rules","a-thousand-things-happening-at-once-gta-vi","the-death-of-the-finished-game","why-making-a-video-game-is-so-difficult"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A reproducible bug report is a small act of generosity. In software development, it can save hours of investigation: here is what happened, here is how to make it happen again, and here is the build on which it occurred. A sandbox makes that modest achievement unusually difficult.

In a game like *Grand Theft Auto VI*, the circumstances preceding a failure can be rather more elaborate than they are in a conventional application. The player was in a vehicle, had previously changed characters, was partway through an objective and had just resumed a saved adventure. It was raining. Whether the rain was important is anybody's guess.

Rockstar's 30 November 2026 update describes corrections to progression, weather, character switching, audio and a range of other behaviours. [^1] It gives us something more concrete than the observation that big games are difficult to test: a record of the different kinds of failure that have to be investigated.

Rockstar has not published its complete testing strategy. The practices below are a proposed programme for a comparable production, informed by published work from other studios.

[TOC]

## The arithmetic is discouraging

Imagine a modest fictional sandbox scenario with five weather states, four times of day, eight vehicle conditions, seven pursuit states, four health conditions, ten mission stages and five companion states.

If we treat all these dimensions as independent, the resulting Cartesian product contains 224,000 combinations. At five minutes per combination, that would require approximately 18,667 hours, or more than nine years of work for one person working forty-hour weeks with no holidays. This is an illustrative calculation, not Rockstar's test data. Many combinations might be invalid or irrelevant; others could require substantially longer investigations.

Even after pruning the invalid cases, the arithmetic omits the player's location, sequence of actions, hardware configuration and prior history. We have not yet attempted to test the rest of the game.

A responsible test programme needs a way of choosing what to investigate. Combinatorial testing, documented extensively by the US National Institute of Standards and Technology, offers techniques for covering interactions between selected sets of input parameters without exhaustively enumerating every possible combination. [^2]

Pairwise coverage can be a useful starting point. It is not a guarantee of correctness when a failure requires three or more conditions, a particular order of events or a lengthy accumulation of state. A team needs stronger coverage where the consequences and complexity warrant it.

## Start with things that must remain true

An automated test need not play through an entire adventure to be valuable. Some of the most important obligations can be expressed in terms of properties that should remain true under many different circumstances.

An inventory item should not belong to two characters simultaneously unless the design explicitly permits it. A completed mission should not become available as a second independent instance by accident. A character switch should preserve the relevant progress of the adventure. A saved game should contain enough information to restore the state it promises to restore.

Establishing these properties can require some architectural work. If the important rules are accessible only through a lengthy sequence of graphical interactions, an automated test will be expensive and difficult to diagnose. Separating the rules from their presentation creates opportunities for quicker tests, even if full integration tests remain necessary.

World data also deserves scrutiny. In a GDC presentation on *Assassin's Creed Origins*, Ubisoft described daily automated validation of authored world data and reporting to the people creating it. [^3] A broken navigation reference or unavailable resource can be identified much more cheaply before a tester happens upon it during a long adventure.

## Hire a player who never needs to go home

In 2019, Ubisoft Reflections presented its work on automated players for *The Division*. Its client bots operated the game and gathered information about issues such as objectives that could not be completed and performance problems. [^4]

This is an attractive approach for an open world. A fleet of automated clients could exercise traversal, visit representative areas, complete known objectives and create a substantial history of observations over repeated builds.

The value depends on what they observe. A bot that moves continuously for eight hours has not necessarily established that a meaningful adventure is possible. A useful run would verify expected transitions, capture abnormal terminations and record performance along with the circumstances in which problems arose.

Randomised choices can be helpful for discovering unexpected interactions. Preserve the random seed where applicable, but do not confuse a seed with a complete reproduction of a complex simulation. Timing, task ordering, external inputs and the initial state can all affect the result.

A practical system would record the build, initial state, input sequence, important events and diagnostic information. Where full deterministic replay is not possible, state snapshots and targeted traces can narrow the search considerably.

## A human tester has a different job

The most reliable means of establishing that somebody understands an objective may still be to give the objective to somebody who has not previously seen it.

A script can verify that a marker was displayed. A person can tell you that it was difficult to distinguish from another marker, that it appeared too late or that its wording led them to believe they needed to do something else. A bot can complete a fight using a prescribed sequence. A human being can recognise that the sequence is boring.

Exploratory testing makes room for this distinction. Give testers a purpose rather than only an itinerary. Investigate what happens when a mission is abandoned, when the player returns after an unrelated activity, or when the circumstances are deliberately made inconvenient. Record observations separately from suspected causes.

Accessibility, localisation, controller behaviour and platform-specific lifecycle events also require attention. Suspending a game, resuming it and restoring a previous save are ordinary activities for a player; they should not be treated as exotic laboratory conditions.

## What evidence should a release require?

I would want a hypothetical production of this kind to maintain several complementary forms of evidence: fast checks for important rules, validation of world content, automated journeys through representative adventures, sustained performance tests, targeted investigations of high-risk interactions and human exploration of the integrated experience.

None can replace the others. A passing regression suite says something about the behaviours represented in that suite. It says rather less about experiences nobody thought to include in it.

Rockstar's November patch notes are also a reminder that the testing population expands abruptly at release. [^1] An audience can generate more diverse histories than a development team can reasonably reproduce in advance. A good post-launch process turns reports into reproducible investigations, checks that corrections do not introduce new failures and establishes how affected existing adventures can recover.

That does not excuse a release whose basic promises are unfulfilled. It explains why responsible testing continues after release and why the means of investigating problems should exist well before it.

The tester must turn an adventure into evidence without losing sight of the experience that evidence is meant to protect. A finished test suite matters less than what it enables a team to discover.

[^1]: Rockstar Games, [GTAVI Title Update 930.087.001 Notes](https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s), 30 November 2026.
[^2]: D. Richard Kuhn, Raghu N. Kacker and Yu Lei, [Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final), NIST SP 800-142, 2010.
[^3]: Nicholas Routhier, Ubisoft, [Assassin's Creed Origins: Monitoring and Validation of World Design Data](https://www.gdcvault.com/play/1025452/Test-Automation-in-Game-Development), GDC 2018.
[^4]: Jose Paredes and Pete Jones, Ubisoft Reflections, [Automated Testing: Using AI Controlled Players to Test The Division](https://www.gdcvault.com/play/1026382/Automated-Testing-Using-AI-Controlled), GDC 2019.
