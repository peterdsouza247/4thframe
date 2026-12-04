---
title: "AI Can Build a Game. Can It Make One Fun?"
slug: "ai-can-build-a-game-can-it-make-one-fun"
type: "Long read"
description: "AI can accelerate game production, but can it improve play? A developer's look at prototypes, feedback, creative judgement and the evidence of fun."
summary: "What AI-assisted development reveals about the difference between working software and enjoyable games."
deck: "The difficult part of game development starts when all the features work."
category: "Games / Development"
tags: ["Game development", "Artificial intelligence", "Game design", "Playtesting"]
related: ["why-making-a-video-game-is-so-difficult", "when-the-optimal-way-to-play-is-the-least-fun", "the-death-of-the-finished-game", "what-independent-developers-can-learn-from-aaa-studios"]
cover_label: "DEVELOPMENT"
art: "mass"
---

A game can pass every automated test and still be a bore. The enemies move, the menus open, the character gains experience and the save survives a restart. On paper, the development team has made excellent progress. Put that build in somebody else's hands, though, and the most important defect may not even be on the bug tracker: they don't want another go.

Generative AI can shorten the route to a working prototype. The harder question is whether it can help the people making a game discover what's worth keeping.

As a software engineer, I recognise the attraction of a green test suite. It tells us something important about the software. Enjoyment is a separate claim, and it needs a different kind of evidence.

[TOC]

## The production argument and the design argument

AI-assisted programming can be useful when a task has a clear specification. A developer can ask for a seeded random-number generator, a data migration, or a set of tests for a combat state machine. The result still needs inspection: generated code can quietly violate an invariant, introduce a dependency or implement the wrong contract. Nevertheless, it is possible to establish what success looks like before writing the code.

An instruction to make a game more fun is quite different. It does not identify an observable behaviour with an agreed expected result. Fun also describes a variety of experiences. The satisfaction of winning a close fighting-game match has little in common with the pleasure of walking through a peaceful village in *Stardew Valley*. A good horror game may be enjoyable precisely because its immediate effect is unpleasant.

This distinction is worth keeping in mind when reading the industry's arguments over AI. The GDC November 2026 survey preview reported continuing use of generative tools alongside substantial concern about their effects on the industry. Fifty-five per cent of respondents described the impact negatively. This is a survey of opinions, not an experiment measuring the quality of AI-assisted games, and it should not be treated as one. [^1]

Speed is only one consideration. Who owns the material used in a project? Is a particular tool permitted by an employer or publisher? Does a cheaper production process displace the people whose expertise previously guided that process? Is a prototype being mistaken for finished art? None of these is resolved by the claim that a program compiles.

## Why a mechanic is only a proposal

In their 2004 paper on the MDA framework, Robin Hunicke, Marc LeBlanc and Robert Zubek distinguished the rules and components of a game from the behaviour that emerges when they operate and the experience they create for the player. [^2] It is a useful distinction for understanding what an AI coding assistant can and cannot establish.

Imagine a platform game in which a runner crosses a hazardous factory. The developer adds a dash. At the implementation level the dash is fairly easy to describe: a burst of movement in a direction, a cooldown and rules governing its interaction with obstacles and damage.

What happens in play depends on the rest of the system. A dash that bypasses every obstacle may make the factory's routes irrelevant. A dash that is too short may be ignored. If the enemies advertise their attacks for long enough, the dash may become a satisfying counterattack tool. If the screen is buried under warning icons, the player may spend more time watching the interface than the creatures.

The design question is therefore about a relationship between systems. A seemingly good feature can have a bad effect when it joins an existing game. The reverse is possible too: a modest change to enemy positioning can make an existing weapon interesting without requiring any new weapon at all.

This makes the common suggestion to add more features particularly dangerous. An assistant supplied with a description of the genre can produce a plausible list of things other games have. That list says very little about which of them belongs in this particular game.

## Four prototypes, four different design problems

Consider four hypothetical prototypes. Each is technically functional; each still has a design problem. None of the examples is a report of an actual production or playtest.

A platformer has a double jump, but its levels rarely give the player a reason to use it. The obvious response might be to add a third jump or a grappling hook. I'd start by moving a few platforms. Can the original double jump make a route interesting when the distances and hazards actually demand it?

A racing prototype has accurate lap timing and competent opponents, but every bend feels the same. Altering the road surface, the visibility of a corner or the consequences of braking late may do more for the race than doubling the number of competitors.

A tactics prototype offers twelve units, yet the safest answer to every encounter is to wait behind cover. Adding units won't necessarily change that habit. An objective that rewards movement, or an opponent that threatens a stationary formation, provides something worth investigating.

A puzzle game might contain a hundred valid arrangements of its pieces and still be tedious if the solution is always apparent at a glance. A few carefully chosen arrangements can teach the rules, challenge an assumption and invite a satisfying discovery. Volume alone won't do that work.

Each prototype needs a question answered, not a longer feature list.

## A psychological vocabulary for play

Start with self-determination theory. In a 2006 series of studies, Richard Ryan, Scott Rigby and Andrew Przybylski examined game motivation in relation to perceived competence, autonomy and relatedness. Their work provides a framework for thinking about why an activity can be rewarding beyond a numerical prize. [^3]

Competence might explain why a player wants to return to a difficult encounter after learning how an enemy attacks. Autonomy helps explain the appeal of finding an approach that feels like one's own. Relatedness offers a way to consider the importance of playing alongside other people or caring about relationships within a game. These are useful research questions rather than three sliders that can simply be turned up.

For instance, a game that gives the player a hundred nominal choices might provide less meaningful autonomy than one with three well-differentiated choices. A game that constantly awards points might communicate progress without offering much opportunity to develop skill. Some people enjoy precisely the unhurried, familiar routines that a more challenge-focused player finds uninteresting.

AI can suggest ways to address each of these needs. It can help formulate an experiment. But neither the suggestions nor a fluent explanation of them constitutes evidence of their effect on the intended audience.

## What should actually be tested?

An automated test and a playtest have different jobs. They are most valuable when they inform one another.

Take the proposed dash. Software tests should establish that the cooldown works, that inputs during a prohibited state are handled consistently and that collisions do not put the character inside a wall. A playtest should examine whether players recognise when to dash, understand why a dash failed and use it for interesting reasons. Recording a successful button press only answers the first category of question.

A small studio can do useful work here without a large analytics platform. Give a few players the same short scenario under two variants. Avoid explaining the intended tactic in advance. Record where they hesitate, which enemies they ignore, when they stop and what they say they were trying to do. Ask what they would change before revealing the design intention. Separate novelty from sustained interest by testing the scenario again later.

An experiment with a handful of people can reveal a broken assumption; it can't tell us what millions of players prefer. It can still expose a broken assumption. A person who could not tell which of two attacks was safe to parry has provided more actionable information than a large dashboard showing that the combat system was used a thousand times.

AI can help create instrumentation, summarise notes and propose alternative interpretations. It should not fabricate a participant, infer an emotion from a click without qualification or supply a favourable conclusion simply because the developer expected one.

## Designing an experiment instead of ordering a feature

Suppose a hypothetical platformer is meant to reward occasional detours along an elevated route. In an imagined first test, staying on the main path turns out to be the most sensible approach.

A request to an assistant for ten new exploration mechanics might yield hidden rooms, collectible relics, special encounters and a more elaborate progression system. Any of these could become interesting. None addresses the first question: why is the main path the more attractive choice?

The developer could instead formulate several explanations. A detour might be too dangerous for its reward. Its entrance might be difficult to spot. Movement might feel unpleasant. The alternative route might simply deposit the player somewhere they don't want to be. These are distinct possibilities that require different remedies.

The cheapest experiment might use one short level. Change movement in one variant, the visibility of the alternate route in another, and the risk of taking it in a third. Keep the objective and other rules constant where possible. Ask the player to reach the exit without suggesting a detour.

Now the assistant has a tractable engineering task: construct the variants, make their settings explicit and provide a record of the relevant events. The developer has a tractable research question. If players explore only after the information changes, producing a sophisticated new dash system might have been unnecessary. If they explore but describe their excursions as unsatisfying, the experiment has uncovered another question.

A more elaborate version could use a small set of seeds and alternate the order in which variants are encountered. Someone who has already learnt the map will behave differently the second time. Familiarity, hardware, previous experience with the genre and the desire to please a developer can all affect what happens. No elaborate statistical conclusion is warranted from a handful of informal trials, but identifying and recording these limitations makes the evidence more useful.

AI is particularly promising here because experiment construction is a form of production work. It is less helpful if it is asked to declare that a particular experiment was successful before anybody has tried it.

## The temptation to imitate a successful game

An assistant is also fairly capable of proposing familiar conventions from successful games. The danger is that those conventions are often described without the conditions that make them effective.

The repeated attempts in *Hades*, for example, have significance beyond their combat rewards. Returning to its central location allows conversations to progress and relationships to develop. A developer copying only the random upgrades and repeated runs would be omitting an important part of the experience. The appeal of fighting a difficult opponent in *Sifu* depends partly on learning how to defend and retaliate. Adding an interrupt command to a different game does not create that learning process by itself.

Useful comparison begins by asking what activity the reference game offers the player. What information is available before a decision? What is at stake? Why would the player prefer one approach over another? What makes them want another attempt? The answer might involve a collection of modest systems working together rather than the feature that is easiest to name.

An AI-generated summary is a reasonable starting point for this investigation, provided the examples are checked against the games or reliable accounts of their design. It is not an adequate substitute for playing, analysing and understanding the reference. A genre label is especially poor evidence. Two games described as roguelites might have completely different attitudes towards risk, progression and the value of repeating a run.

Ask for competing explanations before committing to a remedy. The purpose is to make assumptions visible, then look for evidence that distinguishes them.

## The work that survives the prototype

Even a useful prototype is not necessarily ready to ship. Production code has to be maintained, and the decisions behind it need to be understandable to the next person who changes it. An apparently inexpensive generated feature becomes expensive if nobody knows which state it depends on or how to reproduce its failures.

Art brings its own questions about authorship and judgement. Concept material that helps establish a direction may be useful in early development even when it cannot appropriately be used in the shipped product. It is sensible to record where material came from, what rights are available and what replacement work remains. A prototype full of temporary assets can otherwise acquire an impressive appearance while concealing an unresolved production budget.

The same principle applies to narrative material. A fluent paragraph does not establish that it belongs in a character's voice. A useful editorial process maintains a record of character motives, prior events and decisions about tone. It gives a writer permission to discard material that is technically acceptable but inappropriate to the story.

These are reasons to evaluate AI-assisted work throughout the life of a project, rather than reporting only how quickly the first version was produced. The cost of making something includes the cost of understanding it, revising it and taking responsibility for it.

## What cheap experimentation changes

Cheaper experiments can change a project's prospects. A developer who can quickly build two implementations can afford to discard the less successful one. That is much better than spending months developing a feature and becoming unwilling to remove it. But the benefit is lost if the money or time saved merely finances a larger pile of untested features.

Begin with an experience you can describe: a race should reward learning when to brake and when to accelerate. It would identify a mechanism likely to produce that experience, build the smallest testable version and observe how people actually play it. It would keep technical regression checks and make room for revising or removing the mechanism. Asset provenance, licensing and platform disclosure requirements would be tracked throughout, rather than investigated after production.

The person making the design decision remains responsible for its consequences. That includes recognising when a generated suggestion is derivative, when a piece of writing does not suit a character and when a system is working beautifully towards an experience nobody wanted.

## A smaller, better question

Can AI make a game fun? It can participate in a process that produces an enjoyable game, and in some cases it may contribute a genuinely useful idea. It would be unreasonable to rule that out in advance. It would be equally unreasonable to confuse a plausible prototype with evidence of enjoyment.

The more useful question for a developer is what the tool has made possible that would otherwise have been difficult to try. If the answer is another dozen systems, the project may simply have acquired another dozen obligations. If the answer is the ability to test several versions of one important encounter, discover why it fails and throw away the wrong version, the tool has helped with something valuable.

A faster tool earns its place when it lets a designer test a better idea, not when it merely adds another item to the feature list. The game is still going to have to earn that second round.

[^1]: GDC Festival of Gaming, [State of the Game Industry: November 2026](https://gdconf.com/state-of-the-game-industry-november-2026/), survey preview.

[^2]: Robin Hunicke, Marc LeBlanc and Robert Zubek (2004), [MDA: A Formal Approach to Game Design and Game Research](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).

[^3]: Richard M. Ryan, C. Scott Rigby and Andrew Przybylski (2006), [The Motivational Pull of Video Games: A Self-Determination Theory Approach](https://doi.org/10.1007/s11031-006-9051-8), Motivation and Emotion.
