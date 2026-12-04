---
title: "How Do Thousands of Developers Build One Game?"
slug: "how-do-thousands-of-developers-build-one-game"
type: "Long read"
description: "How specialist teams, shared tools, integration and organisational design help a global studio build a single coherent game."
summary: "How specialist teams, shared tools, integration and organisational design help a global studio build a single coherent game."
deck: "The difficulty is not finding four thousand things to do. It is making them agree."
category: "Games / Industry"
tags: ["GTA VI","Rockstar Games","Game production","Engineering leadership","Team organisation"]
related: ["a-thousand-things-happening-at-once-gta-vi","why-making-a-video-game-is-so-difficult","the-development-lifecycle-of-a-blockbuster-video-game"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

The credits of a modern game resemble a map of a very complicated business. Many disciplines are represented, but the document does not show which people had to agree before an apparently minor change could reach the player. Those relationships are a central problem of production.

Rockstar’s published credits name specialists in population writing, Spanish-language writing and other areas that a simple count of programmers would overlook. [^1] In October 2026, Bloomberg reported on Rockstar's substantial expansion since Red Dead Redemption 2; its reported headcount had nearly doubled. [^2] This is a measure of the company, not a census of everyone who contributed to GTA VI.

[TOC]

## Dividing the work without dividing the game

In software development, giving a team responsibility for a recognisable part of a product can be a considerable improvement over giving everyone a list of unrelated tasks. The team acquires knowledge of its domain and can make some decisions without convening the rest of the company.

The difficulty is choosing where the responsibilities meet. A hypothetical vehicle team might own the rules governing how a car moves and becomes damaged. Character animators need to know how to get people into it. Mission designers need to know whether a particular car is available. Audio designers need useful information about its condition. The team responsible for saving the game needs to preserve the appropriate parts of its history.

Each should be able to do useful work without reading the entire implementation of every other system. They need agreements about what information can be relied on, who owns it and what happens when it changes. These agreements are as important for artists working with asset formats as they are for engineers working with interfaces.

Robert Nystrom's *Game Programming Patterns* describes several ways of arranging the relationships between software components. [^3] The organisational counterpart is deciding who is entitled to change those relationships and how the people affected will find out.

## The expensive business of putting things together

A project can appear to be progressing beautifully if every department reports its own achievements separately. The interesting demonstration is the one in which all those achievements occur at once.

Consider an imaginary mission in which two characters abandon a vehicle, move through a crowded building and continue a conversation outside. If the conversation works in the dialogue tool but is interrupted by an incorrect state transition, the player does not receive the dialogue team's accomplishment. If the environment consumes too much memory, the player's experience is not rescued by the fact that it passed an art review.

Frequent integration helps expose those problems while they are still small. Automated asset validation can catch a reference to a missing animation before a tester encounters the character standing motionless. A representative playable build can reveal expensive interactions that no departmental demonstration contains. Continuous integration is not a particular dashboard or a fashionable branching strategy; its value is making the state of the combined product intelligible.

There is also a case for giving teams shared vocabulary. If the word *finished* means approved concept art to one department and ready for console certification to another, the schedule can become a very handsome work of fiction.

## The work that survives the project

A company retains more than the source code from its previous games. It retains people who understand why unusual rules exist, which tools are dependable, and which seemingly modest changes have repeatedly caused trouble. That knowledge is difficult to reconstruct from a ticketing system.

A November 2026 report attributed to a Rockstar spokesperson an estimate that about a fifth of its employees had worked there for at least a decade. [^4] Tenure is not proof of good working conditions for everybody, but it illustrates the possibility of retaining considerable institutional knowledge across projects.

For a small studio, the useful lesson is not to reproduce Rockstar's departments. It is to make responsibilities clear, integrate the game often and ensure that knowledge does not live exclusively in the head of the person most likely to be interrupted. Large teams need coordination because they are large; small teams have the wonderful advantage of being able to arrange it around a single table.

What the customer eventually experiences as a single work is the product of many separate judgements. The production system succeeds when those judgements remain compatible without requiring every decision to travel through the same person.

[^1]: Rockstar Games, [Grand Theft Auto VI credits](https://www.rockstargames.com/VI/credits), accessed 4 December 2026.
[^2]: Jason Schreier, [Inside the Making of Grand Theft Auto 6](https://bloomberg.com/features/2026-grand-theft-auto-6-making-of/), Bloomberg, 14 October 2026.
[^3]: Robert Nystrom, [Game Programming Patterns](https://gameprogrammingpatterns.com/), online book.
[^4]: GamesRadar+, [Rockstar confirms about 1,000 employees have worked there for at least 10 years](https://www.gamesradar.com/games/grand-theft-auto/as-gta-6-soars-rockstar-confirms-about-1-000-of-its-employees-have-worked-there-for-at-least-10-years-suggesting-not-firing-everyone-may-be-a-good-idea/), November 2026.
