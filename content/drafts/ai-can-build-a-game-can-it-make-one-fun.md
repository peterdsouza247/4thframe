---
title: "AI Can Build a Game. Can It Make One Fun?"
slug: ai-can-build-a-game-can-it-make-one-fun
type: "Long read"
description: "AI can accelerate game production, but can it improve play? A developer's look at prototypes, feedback, creative judgement and the evidence of fun."
summary: "What AI-assisted development reveals about the difference between working software and enjoyable games."
deck: "The difficult part of game development starts when all the features work."
category: "Games / Development"
tags: ["Game development", "Artificial intelligence", "Game design", "Playtesting"]
related: ["technically-sound-but-not-fun", "harrowick-when-more-gameplay-makes-a-game-worse", "stancebreaker-combat-as-a-conversation", "small-defects-that-make-games-feel-cheap"]
cover_label: "DEVELOPMENT"
art: mass
---

There is an awkward moment in independent game development when the list of things that work starts to become rather impressive. The enemies move, the menus open, the character gains experience and the save game survives a restart. A test suite can establish that these things happen reliably. Then somebody plays the game and discovers that they have very little desire to do any of them again.

Generative AI makes it much easier to reach this moment. Whether it helps us get past it is a more interesting question than whether it can generate another inventory system.

Fourth Frame's own development notes document a version of this problem across four small games: *Harrowick*, *EPOC*, *Stancebreaker* and *Socialite*. The projects had quite different ambitions, but the practical lesson was similar. Working systems were not enough. Each game needed a more convincing reason for the player to take the next action. [^1]

[TOC]

## The production argument and the design argument

AI-assisted programming can be useful when a task has a clear specification. A developer can ask for a seeded random-number generator, a data migration, or a set of tests for a combat state machine. The result still needs inspection: generated code can quietly violate an invariant, introduce a dependency or implement the wrong contract. Nevertheless, it is possible to establish what success looks like before writing the code.

An instruction to make a game more fun is quite different. It does not identify an observable behaviour with an agreed expected result. Fun also describes a variety of experiences. The satisfaction of winning a close fighting-game match has little in common with the pleasure of walking through a peaceful village in *Stardew Valley*. A good horror game may be enjoyable precisely because its immediate effect is unpleasant.

This distinction is worth keeping in mind when reading the industry's arguments over AI. The GDC November 2026 survey preview reported continuing use of generative tools alongside substantial concern about their effects on the industry. Fifty-five per cent of respondents described the impact negatively. This is a survey of opinions, not an experiment measuring the quality of AI-assisted games, and it should not be treated as one. [^2]

The practical questions extend beyond productivity. Who owns the material used in a project? Is a particular tool permitted by an employer or publisher? Does a cheaper production process displace the people whose expertise previously guided that process? Is a prototype being mistaken for finished art? None of these is resolved by the claim that a program compiles.

## Why a mechanic is only a proposal

In their 2004 paper on the MDA framework, Robin Hunicke, Marc LeBlanc and Robert Zubek distinguished the rules and components of a game from the behaviour that emerges when they operate and the experience they create for the player. [^3] It is a useful distinction for understanding what an AI coding assistant can and cannot establish.

Imagine a small escort game with a lantern wagon, a limited supply of oil and enemies in the surrounding darkness. The developer adds a dash. At the implementation level the dash is fairly easy to describe: a burst of movement in a direction, a cooldown and rules governing its interaction with obstacles and damage.

What happens in play depends on the rest of the system. A dash that allows escape from every encounter may make the lantern irrelevant. A dash that is too short may be ignored. If the enemies advertise their attacks for long enough, the dash may become a satisfying counterattack tool. If the screen is buried under warning icons, the player may spend more time watching the interface than the creatures.

The design question is therefore about a relationship between systems. A seemingly good feature can have a bad effect when it joins an existing game. The reverse is possible too: a modest change to enemy positioning can make an existing weapon interesting without requiring any new weapon at all.

This makes the common suggestion to add more features particularly dangerous. An assistant supplied with a description of the genre can produce a plausible list of things other games have. That list says very little about which of them belongs in this particular game.

## Four projects, four different problems

The distinction becomes clearer in the four projects documented on Fourth Frame. Their development notes are evidence of design decisions and questions raised in testing, not controlled studies or proof that subsequent changes solved those questions.

In *Harrowick*, controlling a rogue while escorting a lantern wagon creates a useful tension between exploration and protection. A more responsive dash potentially makes a trip into the darkness feel like a deliberate risk rather than a slow commute. Adding a second, more elaborate strategy layer, on the other hand, can divert attention away from the escort itself. The important test is whether the player makes an interesting decision about leaving and returning to the lantern.

*EPOC* presents a different problem. A vertical shooter can contain technically correct bullets and enemies while failing to create any offensive rhythm. More enemies, heavier secondary weapons and physical ship interactions are possible remedies, but only if the player can recognise priorities in the resulting chaos. Increasing projectile density alone could make a dull game exhausting.

For *Stancebreaker*, the question was whether the exchanges in a card-driven duel could convey the rhythm of martial arts. A hand of cards offers strategic choice, but if every exchange feels like waiting to take another turn, the presentation undermines the intended fantasy. Reactive opportunities, interrupts and counters are hypotheses about how the game might recover that rhythm.

*Socialite* puts the player inside a simulated social network. It would be quite possible to generate a large feed containing hundreds of plausible posts and still leave the player with nothing interesting to investigate. Meaning depends on relationships between clues, what sources know and what a journalist can reasonably infer. A smaller number of carefully connected posts may do more work than a much larger feed.

All four problems concern the quality of the activity, not merely its presence. That makes them poor candidates for a generic feature checklist.

## A psychological vocabulary for play

A useful starting point is self-determination theory. In a 2006 series of studies, Richard Ryan, Scott Rigby and Andrew Przybylski examined game motivation in relation to perceived competence, autonomy and relatedness. Their work provides a framework for thinking about why an activity can be rewarding beyond a numerical prize. [^4]

Competence might explain why a player wants to return to a difficult encounter after learning how an enemy attacks. Autonomy helps explain the appeal of finding an approach that feels like one's own. Relatedness offers a way to consider the importance of playing alongside other people or caring about relationships within a game. These are useful research questions rather than three sliders that can simply be turned up.

For instance, a game that gives the player a hundred nominal choices might provide less meaningful autonomy than one with three well-differentiated choices. A game that constantly awards points might communicate progress without offering much opportunity to develop skill. Some people enjoy precisely the unhurried, familiar routines that a more challenge-focused player finds uninteresting.

AI can suggest ways to address each of these needs. It can help formulate an experiment. But neither the suggestions nor a fluent explanation of them constitutes evidence of their effect on the intended audience.

## What should actually be tested?

An automated test and a playtest have different jobs. They are most valuable when they inform one another.

Take the proposed dash. Software tests should establish that the cooldown works, that inputs during a prohibited state are handled consistently and that collisions do not put the character inside a wall. A playtest should examine whether players recognise when to dash, understand why a dash failed and use it for interesting reasons. Recording a successful button press only answers the first category of question.

A small studio can do useful work here without a large analytics platform. Give a few players the same short scenario under two variants. Avoid explaining the intended tactic in advance. Record where they hesitate, which enemies they ignore, when they stop and what they say they were trying to do. Ask what they would change before revealing the design intention. Separate novelty from sustained interest by testing the scenario again later.

This is exploratory research, not a reliable estimate of the preferences of millions of players. It can still expose a broken assumption. A person who could not tell which of two attacks was safe to parry has provided more actionable information than a large dashboard showing that the combat system was used a thousand times.

AI can help create instrumentation, summarise notes and propose alternative interpretations. It should not fabricate a participant, infer an emotion from a click without qualification or supply a favourable conclusion simply because the developer expected one.

## What cheap experimentation changes

There is a genuine opportunity here. A developer who can quickly build two implementations can afford to discard the less successful one. That is much better than spending months developing a feature and becoming unwilling to remove it. But the benefit is lost if the money or time saved merely finances a larger pile of untested features.

A useful workflow would begin with a specific experience: a duel should feel like both fighters are reading and responding to one another. It would identify a mechanism likely to produce that experience, build the smallest testable version and observe how people actually play it. It would keep technical regression checks and make room for revising or removing the mechanism. Asset provenance, licensing and platform disclosure requirements would be tracked throughout, rather than investigated after production.

The person making the design decision remains responsible for its consequences. That includes recognising when a generated suggestion is derivative, when a piece of writing does not suit a character and when a system is working beautifully towards an experience nobody wanted.

## A smaller, better question

Can AI make a game fun? It can participate in a process that produces an enjoyable game, and in some cases it may contribute a genuinely useful idea. It would be unreasonable to rule that out in advance. It would be equally unreasonable to confuse a plausible prototype with evidence of enjoyment.

The more useful question for a developer is what the tool has made possible that would otherwise have been difficult to try. If the answer is another dozen systems, the project may simply have acquired another dozen obligations. If the answer is the ability to test several versions of one important encounter, discover why it fails and throw away the wrong version, the tool has helped with something valuable.

The proof still arrives when somebody plays.

[^1]: Fourth Frame, [Technically Sound, But Not Fun](../../stories/technically-sound-but-not-fun/), and its linked development records.
[^2]: GDC Festival of Gaming, [State of the Game Industry: November 2026](https://gdconf.com/state-of-the-game-industry-november-2026/), survey preview.
[^3]: Robin Hunicke, Marc LeBlanc and Robert Zubek (2004), [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).
[^4]: Richard M. Ryan, C. Scott Rigby and Andrew Przybylski (2006), [The Motivational Pull of Video Games: A Self-Determination Theory Approach](https://doi.org/10.1007/s11031-006-9051-8), Motivation and Emotion.
