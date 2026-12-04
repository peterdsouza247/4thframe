---
title: "What Independent Developers Can Learn From AAA Studios"
slug: "what-independent-developers-can-learn-from-aaa-studios"
type: "Long read"
description: "Practical lessons for independent game developers from large-studio production: prototyping, asset pipelines, testing, performance budgets and release management."
summary: "Borrow the disciplines that make complex projects manageable without importing the overhead of a much larger organisation."
deck: "A small studio can adopt professional production habits without pretending to be a large one."
category: "Games / Industry"
tags: ["Independent games", "AAA games", "Game production", "Software engineering", "Quality assurance"]
related: ["the-aaa-production-trap", "the-death-of-the-finished-game", "the-architecture-of-a-roguelike"]
cover_label: "BEHIND THE GAMES"
art: "campaigns"
---

A solo developer can change the rules of a fight before breakfast, without asking five departments for permission. By lunchtime, they might still be trying to understand why a new animation has broken the enemy's attack. Independence gives you unusual freedom to make a change. It doesn't excuse you from understanding its consequences.

In a large studio, changes like this can affect several departments at once. Artists, programmers, designers, testers and producers need to make changes without repeatedly invalidating one another's work. Over the years, teams have developed tools and practices for understanding and managing those dependencies.

Borrow the production habits that solve your problems. Don't borrow the entire organisation that invented them.

[TOC]

## Prototype the dangerous assumptions first

The most expensive uncertainty in a project is not necessarily its most technically difficult feature. A developer may know exactly how to implement an inventory while remaining unsure whether collecting objects is an enjoyable part of the intended experience.

An instructive account comes from Naughty Dog's 2008 postmortem of *Uncharted: Drake's Fortune*. The authors describe the challenges of simultaneously creating new technology and finding time to prototype gameplay, as well as the consequences of moving levels into final art production before sufficient iteration. [^1]

A small studio doesn't need a year of formal preproduction to benefit from the lesson. It suggests that expensive content should depend on assumptions the team has had an opportunity to examine.

Build one representative encounter. Use provisional art where it allows the experiment to proceed. Ask whether the core activity is satisfying and whether the team understands how to produce more of it. A small vertical slice should demonstrate the experience and its production feasibility, rather than just the most attractive screenshot the project can produce.

A prototype answers one question; a vertical slice shows whether the answers work together. Either can be small. Neither has to promise every feature in the eventual product.

## Give assets an understandable route into the game

Naughty Dog's public *Uncharted 2* art-direction presentation describes the process of turning visual concepts into interactive environments. [^2] The work involves a relationship between artistic intention, level design, tools and the requirements of the engine.

An independent project may consist of a few dozen sprite sheets rather than thousands of environmental assets. It can still benefit from a dependable process.

Imagine an action game whose characters all use the same coordinate convention for their feet, collision origins and animation frames. A new animation can be tested against that convention without somebody having to rediscover the appropriate values each time it is imported.

A project can maintain a small asset manifest containing filenames, dimensions, animation descriptions and source or licence information. A script can detect a missing file, an invalid frame rectangle or an unexpected size before the game is packaged. A reference image can help a new contributor understand the visual standard.

A clear asset contract can be a great relief to an artist working with you from outside the team. A clearly described integration contract gives the contributor a practical account of what the game needs. It also gives the programmer a means of distinguishing an invalid asset from an error in the software.

Do not construct an elaborate asset-management application merely because a larger studio uses one. Begin with the repeated mistakes that consume time and automate the checks that would have caught them.

## Build something that somebody else can run

A game that operates only on the developer's machine is a difficult product to test. A reliable build process can make it considerably easier to establish what is being distributed.

Keep the source, dependency versions and build instructions under version control. A clean checkout should have a reasonably dependable route to producing an installable package. Where possible, automate that route and associate the resulting build with a specific commit.

A tester's report that an enemy occasionally becomes stuck has greater value when the development team knows which version of the enemy was being tested.

A small studio can begin with one automated build for its primary platform and add other configurations only when it has a reason to support them. Distribution credentials need appropriate protection; the ability to create a test package should not require unrestricted access to every production account.

Treat the build itself as evidence, not proof of readiness. A successful compilation establishes that particular source can be packaged. It does not establish that a player can complete an adventure.

## Separate rule tests from experience tests

A good production process makes it relatively inexpensive to discover that yesterday's correction has broken something else.

For a card-driven combat game, a test might establish that a technique cannot spend more stamina than the fighter possesses. Another could verify that a cancelled action does not leave an opponent in an invalid state. For a procedurally generated map, tests might examine connectivity and the existence of required objectives.

These checks can run much more frequently than a person could play through all the relevant circumstances. They protect explicit rules, including cases a developer might overlook during ordinary play.

The more subjective experience still requires people. A perfectly functioning interrupt mechanic may be poorly explained or provide little opportunity for meaningful decisions. A test that confirms its effect is not a measure of whether it improves the fight.

Microsoft's Xbox Accessibility Guidelines provide a useful source of concrete questions for evaluating controls, readability and communication. [^3] Even a small team can examine selected relevant guidelines and test its interface on the devices it actually supports.

Write down the journeys the game has to support: starting, learning the rules, finishing a representative encounter, saving and returning. Repeat these on release candidates, including unusual circumstances and interrupted actions.

## Establish a budget for the experience

Large productions need to consider how much memory, rendering work and processing time different parts of a game can consume. Independent games have the same responsibility, particularly when they target a range of phones or older computers.

Choose a real target device and a scene that has a chance of making it struggle. Observe how the game behaves during a demanding encounter, not simply when the title screen is visible. Examine frame intervals, loading, memory and the behaviour of the game after a longer session.

When a new feature exceeds the available resources, the team has information with which to make a decision. It might simplify an effect, change the situations in which the feature appears or reduce an unrelated cost.

A small studio does not need a dashboard containing dozens of measurements. It needs a few meaningful targets and a dependable way of noticing when the project ceases to meet them.

## Let actual play change the plan

A studio can make effective use of formal milestones while remaining capable of learning. Supergiant's account of *Hades* describes its use of Early Access to develop the game alongside community feedback. [^4]

A developer without the audience or resources for a commercial Early Access campaign can still offer carefully selected test builds. Give testers specific questions without telling them which answers are desirable. Observe what they attempt before providing explanations. Keep track of what has changed between versions.

The most useful evidence may be that an intended feature is unnecessary. A small team has a particular advantage here: it can often reconsider a decision without negotiating the consequences across several departments.

Protect that advantage. Do not make an experimental feature into a public promise before there is good reason to retain it.

## Adopt the discipline, not the bureaucracy

A modest production process might consist of a short description of the intended experience, a handful of current experiments, automated builds and tests, a record of important risks and an explicit definition of release readiness.

The person responsible for the project should be able to determine which work matters and why. That information needs to remain useful as decisions change. A collection of documents that nobody consults is not a professional advantage.

There are practices worth borrowing from larger productions, and there are consequences of scale worth avoiding. Excessive dependencies, lengthy approvals and schedules that rely on extraordinary effort are not obligations of making games.

The small-team advantage is the ability to act on a good idea quickly. A sensible production process protects that advantage. Keep the builds reproducible, the rules understandable and the experiments cheap. Leave the impressive organisational chart to the studios that need it.

[^1]: Naughty Dog (2008), [Postmortem: Uncharted: Drake's Fortune](https://www.gamedeveloper.com/design/postmortem-naughty-dog-s-i-uncharted-drake-s-fortune-i-), Game Developer.

[^2]: Naughty Dog, [Uncharted 2 Art Direction](https://www.gdcvault.com/play/1012449/), GDC session description.

[^3]: Microsoft, [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).

[^4]: Supergiant Games, [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/).
