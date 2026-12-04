---
title: "AI Can Build a Game. Can It Make One Fun?"
slug: ai-can-build-a-game-can-it-make-one-fun
type: "Long read"
description: "AI can accelerate game production, but can it improve play? A developer's look at prototypes, feedback, creative judgement and the evidence of fun."
summary: "What AI-assisted development reveals about the difference between working software and enjoyable games."
deck: "The difficult part of game development starts when all the features work."
category: "Games / Development"
tags: ["Game development", "Artificial intelligence", "Game design", "Playtesting"]
related: ["the-death-of-the-finished-game", "the-anatomy-of-perfect-combat", "when-the-optimal-way-to-play-is-the-least-fun", "the-aaa-production-trap"]
cover_label: "DEVELOPMENT"
art: mass
---

The save file works. The enemies take damage. Every button opens the right menu. Congratulations: the software passes its tests. Now somebody has to play it.

As a software engineer, I find this the most fascinating problem in game development. We can specify the behaviour of an inventory system down to the last item, yet struggle to explain why sorting that inventory is worth anybody's evening. The arrival of generative AI makes this distinction particularly urgent. A tool may help someone produce a working prototype. What happens when the prototype isn't much fun?

This is a discussion about tools and design judgement, not an account of how any particular independent game was made. The question is what evidence we need before we can call a new feature an improvement.

[TOC]

## The production argument and the design argument

AI-assisted programming can be useful when a task has a clear specification. A developer can ask for a seeded random-number generator, a data migration, or a set of tests for a combat state machine. The result still needs inspection: generated code can quietly violate an invariant, introduce a dependency or implement the wrong contract. Nevertheless, it is possible to establish what success looks like before writing the code.

An instruction to make a game more fun is quite different. It does not identify an observable behaviour with an agreed expected result. Fun also describes a variety of experiences. The satisfaction of winning a close fighting-game match has little in common with the pleasure of walking through a peaceful village in *Stardew Valley*. A good horror game may be enjoyable precisely because its immediate effect is unpleasant.

This distinction is worth keeping in mind when reading the industry's arguments over AI. The GDC November 2026 survey preview reported continuing use of generative tools alongside substantial concern about their effects on the industry. Fifty-five per cent of respondents described the impact negatively. This is a survey of opinions, not an experiment measuring the quality of AI-assisted games, and it should not be treated as one. [^1]

The practical questions extend beyond productivity. Who owns the material used in a project? Is a particular tool permitted by an employer or publisher? Does a cheaper production process displace the people whose expertise previously guided that process? Is a prototype being mistaken for finished art? None of these is resolved by the claim that a program compiles.

## Why a mechanic is only a proposal

In their 2004 paper on the MDA framework, Robin Hunicke, Marc LeBlanc and Robert Zubek distinguished the rules and components of a game from the behaviour that emerges when they operate and the experience they create for the player. [^2] It is a useful distinction for understanding what an AI coding assistant can and cannot establish.

Imagine a platform game in which the character has to leap between collapsing ledges. The developer adds a dash. At the implementation level the dash is fairly easy to describe: a burst of movement in a direction, a cooldown and rules governing its interaction with obstacles and damage.

What happens in play depends on the rest of the system. A dash that carries the character across every gap may render jumping pointless. Shorten it too far and nobody will bother using it. Add a timed sequence of collapsing ledges and the dash could become a delightful way to rescue a mistake. All three versions might pass the same software tests.

The dash is only interesting in relation to the obstacles it helps you negotiate. This is why an individually impressive feature can spoil a game, and why rearranging a couple of enemies can make an old weapon interesting again.

This makes the common suggestion to add more features particularly dangerous. An assistant supplied with a description of the genre can produce a plausible list of things other games have. That list says very little about which of them belongs in this particular game.

## Four prototypes, four different traps

Here are four hypothetical prototypes. Each has an implementation that might pass a test suite and a design that might fail its audience. None is a report of an actual project.

In a puzzle platformer, every jump works, but the levels never ask the player to use a movement ability in a new way. Adding another ability is the obvious suggestion. Designing a room that makes the existing jump interesting may be the cheaper, better experiment.

A racing prototype has a fully functioning upgrade shop, but every car handles the same way. A dozen additional upgrades won't necessarily make a lap more interesting. Try giving two cars meaningfully different braking distances and see whether the track suddenly becomes a different problem.

A city builder might let the player place hundreds of buildings. If every neighbourhood has the same needs and the same ideal solution, the city becomes an exercise in copying and pasting. A single new constraint, such as the geography of a river, could do more than another page of buildings.

In a cooperative puzzle, two people might have access to exactly the same information. The networking works beautifully. Unfortunately, neither has a reason to speak to the other. Give each player a different piece of the puzzle and test whether their conversations change.

Each example has a different problem. A universal prescription for more content would miss all four.

## A psychological vocabulary for play

Psychology gives us a more precise vocabulary for these problems: self-determination theory. In a 2006 series of studies, Richard Ryan, Scott Rigby and Andrew Przybylski examined game motivation in relation to perceived competence, autonomy and relatedness. Their work provides a framework for thinking about why an activity can be rewarding beyond a numerical prize. [^3]

Competence might explain why a player wants to return to a difficult encounter after learning how an enemy attacks. Autonomy helps explain the appeal of finding an approach that feels like one's own. Relatedness offers a way to consider the importance of playing alongside other people or caring about relationships within a game. No settings menu contains a slider labelled 'autonomy'. Treat these as questions to investigate, not attributes to maximise.

For instance, a game that gives the player a hundred nominal choices might provide less meaningful autonomy than one with three well-differentiated choices. A game that constantly awards points might communicate progress without offering much opportunity to develop skill. Some people enjoy precisely the unhurried, familiar routines that a more challenge-focused player finds uninteresting.

AI can suggest ways to address each of these needs. It can help formulate an experiment. But neither the suggestions nor a fluent explanation of them constitutes evidence of their effect on the intended audience.

## What should actually be tested?

An automated test and a playtest have different jobs. They are most valuable when they inform one another.

Return to the platform game's dash. A test can verify its cooldown, reject inputs in prohibited states and catch collisions that leave the character stuck inside a wall. A playtest should examine whether players recognise when to dash, understand why a dash failed and use it for interesting reasons. Recording a successful button press only answers the first category of question.

A small studio can do useful work here without a large analytics platform. Give a few players the same short scenario under two variants. Avoid explaining the intended tactic in advance. Record where they hesitate, which enemies they ignore, when they stop and what they say they were trying to do. Ask what they would change before revealing the design intention. Separate novelty from sustained interest by testing the scenario again later.

This is exploratory research, not a reliable estimate of the preferences of millions of players. It can still expose a broken assumption. A person who could not tell which of two attacks was safe to parry has provided more actionable information than a large dashboard showing that the combat system was used a thousand times.

AI can help create instrumentation, summarise notes and propose alternative interpretations. It should not fabricate a participant, infer an emotion from a click without qualification or supply a favourable conclusion simply because the developer expected one.

## Designing an experiment instead of ordering a feature

Suppose a puzzle platformer's brief promises several routes through a room. A test session reveals that players simply take the same safe path every time.

Ask a tool for ten traversal mechanics and you'll get a plausible list: wall runs, grappling hooks, double jumps. Before implementing any of them, find out why the safe path is so attractive.

The developer could instead formulate several explanations. An alternative route might be too dangerous for its reward. Perhaps players cannot see where it leads, or the controls make the more demanding jump unpleasant. Those are three different problems; none necessarily needs a new movement ability.

Use one short room. Change movement in one variant, visibility of the alternate route in another, and the consequence of a missed jump in a third. Keep the exit and other conditions fixed. Ask players to reach it without telling them which route is supposed to be interesting.

Now the assistant has a tractable engineering task: construct the variants, make their settings explicit and provide a record of the relevant events. The developer has a tractable research question. If people try the alternate route only when they can see it, the problem may have been communication rather than movement. If they try it and dislike it, you have learnt something else.

A more elaborate version could use a small set of seeds and alternate the order in which variants are encountered. Someone who has already learnt the map will behave differently the second time. Familiarity, hardware, previous experience with the genre and the desire to please a developer can all affect what happens. No elaborate statistical conclusion is warranted from a handful of informal trials, but identifying and recording these limitations makes the evidence more useful.

AI is particularly promising here because experiment construction is a form of production work. It is less helpful if it is asked to declare that a particular experiment was successful before anybody has tried it.

## The temptation to imitate a successful game

An assistant is also fairly capable of proposing familiar conventions from successful games. The danger is that those conventions are often described without the conditions that make them effective.

The repeated attempts in *Hades*, for example, have significance beyond their combat rewards. Returning to its central location allows conversations to progress and relationships to develop. A developer copying only the random upgrades and repeated runs would be omitting an important part of the experience. The appeal of fighting a difficult opponent in *Sifu* depends partly on learning how to defend and retaliate. Adding an interrupt command to a different game does not create that learning process by itself.

Useful comparison begins by asking what activity the reference game offers the player. What information is available before a decision? What is at stake? Why would the player prefer one approach over another? What makes them want another attempt? The answer might involve a collection of modest systems working together rather than the feature that is easiest to name.

An AI-generated summary is a reasonable starting point for this investigation, provided the examples are checked against the games or reliable accounts of their design. It is not an adequate substitute for playing, analysing and understanding the reference. A genre label is especially poor evidence. Two games described as roguelites might have completely different attitudes towards risk, progression and the value of repeating a run.

This is why a developer can benefit from asking an assistant for several conflicting explanations instead of a single recommendation. The purpose is to make assumptions visible, then look for evidence that distinguishes them.

## The work that survives the prototype

Even a useful prototype is not necessarily ready to ship. Production code has to be maintained, and the decisions behind it need to be understandable to the next person who changes it. An apparently inexpensive generated feature becomes expensive if nobody knows which state it depends on or how to reproduce its failures.

Art has its own version of the prototype problem. Concept material that helps establish a direction may be useful in early development even when it cannot appropriately be used in the shipped product. It is sensible to record where material came from, what rights are available and what replacement work remains. A prototype full of temporary assets can otherwise acquire an impressive appearance while concealing an unresolved production budget.

The same principle applies to narrative material. A fluent paragraph does not establish that it belongs in a character's voice. A useful editorial process maintains a record of character motives, prior events and decisions about tone. It gives a writer permission to discard material that is technically acceptable but inappropriate to the story.

These are reasons to evaluate AI-assisted work throughout the life of a project, rather than reporting only how quickly the first version was produced. The cost of making something includes the cost of understanding it, revising it and taking responsibility for it.

## What cheap experimentation changes

The opportunity is the freedom to throw something away. A developer who can build two inexpensive implementations needn't become so attached to the first. That is much better than spending months developing a feature and becoming unwilling to remove it. But the benefit is lost if the money or time saved merely finances a larger pile of untested features.

A useful workflow would begin with a specific experience: a duel should feel like both fighters are reading and responding to one another. It would identify a mechanism likely to produce that experience, build the smallest testable version and observe how people actually play it. It would keep technical regression checks and make room for revising or removing the mechanism. Asset provenance, licensing and platform disclosure requirements would be tracked throughout, rather than investigated after production.

The person making the design decision remains responsible for its consequences. That includes recognising when a generated suggestion is derivative, when a piece of writing does not suit a character and when a system is working beautifully towards an experience nobody wanted.

## A smaller, better question

A generative tool can contribute ideas or reduce the cost of trying them. Neither possibility establishes that the result is enjoyable. That's a question for the people who play it.

The more useful question for a developer is what the tool has made possible that would otherwise have been difficult to try. If the answer is another dozen systems, the project may simply have acquired another dozen obligations. If the answer is the ability to test several versions of one important encounter, discover why it fails and throw away the wrong version, the tool has helped with something valuable.

Put the prototype in somebody's hands. See whether they ask for another go. If they don't, you have a much more interesting problem than the inventory system.

[^1]: GDC Festival of Gaming, [State of the Game Industry: November 2026](https://gdconf.com/state-of-the-game-industry-november-2026/), survey preview.
[^2]: Robin Hunicke, Marc LeBlanc and Robert Zubek (2004), [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).
[^3]: Richard M. Ryan, C. Scott Rigby and Andrew Przybylski (2006), [The Motivational Pull of Video Games: A Self-Determination Theory Approach](https://doi.org/10.1007/s11031-006-9051-8), Motivation and Emotion.
