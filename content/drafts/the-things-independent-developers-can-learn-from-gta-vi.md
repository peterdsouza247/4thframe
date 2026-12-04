---
title: "The Things Independent Developers Can Learn from GTA VI"
slug: "the-things-independent-developers-can-learn-from-gta-vi"
type: "Long read"
description: "Practical lessons from GTA VI for indie game developers: systemic depth, player agency, production discipline and playtesting without blockbuster budgets."
summary: "Practical lessons from GTA VI for indie game developers: systemic depth, player agency, production discipline and playtesting without blockbuster budgets."
deck: "An independent developer need not build Vice City. It might be worth learning how to build one interesting street."
category: "Games / Industry"
tags: ["GTA VI","Indie games","Game design","Software engineering","Production"]
related: ["why-bigger-worlds-are-not-necessarily-better-worlds","designing-for-the-player-who-refuses-to-follow-the-rules","how-do-you-test-a-game-like-gta-vi"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

There is a slightly depressing way to approach a game like Grand Theft Auto VI as an independent developer. Make a list of all the things it can do, estimate the number of years required to implement them and spend the remainder of the evening considering a career in something less ambitious.

There is a more useful approach. Identify what the game is trying to achieve and ask whether a much smaller production could achieve something similar by different means. An independent studio does not need the technology responsible for depicting a city of considerable complexity. It might, however, benefit from understanding why a player enjoys exploring a city at all.

The distinction matters because the resources available to a studio determine which approaches it can sustain. Rob Nelson's December 2026 discussion of GTA VI describes creative ambitions informed by experience making both GTA V and Red Dead Redemption 2. [^1] An independent developer has a different history, workforce and set of resources. The lessons worth borrowing are the ones that survive those differences.

[TOC]

## Build things that are useful together

Suppose a developer wants to make a game about a small company escorting a lantern through dangerous countryside. They could introduce a different mechanic for each of ten regions. Alternatively, they could give the lantern a handful of properties that interact meaningfully with the circumstances of each region.

A light source that attracts some creatures, protects against others and consumes a resource the player must replenish offers several reasons to make decisions. A narrow passage changes the value of its protection. An opportunity to explore away from it changes the value of time. Those relationships can produce variety without requiring ten unrelated implementations of the game.

That is one of the attractions of systemic design. It is not free content. Each new relationship requires balancing and testing, and the resulting combinations may be harder to control than a scripted encounter. But a well-chosen system can contribute to many activities. A developer can spend time making the relationships interesting rather than continually inventing new rules.

The practical exercise is to take a proposed feature and identify which existing features it improves. If the answer is none, ask whether it deserves a place in the project more than the improvements already waiting for attention.

## Give a small space a personality

A developer with limited resources can make a dozen interchangeable rooms or a handful of places that are worth remembering. The latter may be the better investment, especially if the mechanics allow those places to be used in different ways.

Rockstar's artists have discussed the importance of creating environments with substantial local detail. [^2] A small production cannot reproduce the asset density of Leonida, but it can establish a coherent identity for the locations it has.

Consider a martial arts game with several arenas. A distinctive training hall can communicate its history through the condition of its floor, the arrangement of equipment and the sounds outside. These details need not have the graphical complexity of a modern blockbuster to make the room feel different from another one. A single memorable sound can accomplish something that a great many expensive textures cannot.

The relevant production question is not how realistic the room can become. It is which details convey its identity most effectively, given the available time and the visual language of the game.

## Make an experiment before making a commitment

In software development it is easy to demonstrate progress by completing a feature. In game development it is possible to complete a great many features without discovering whether the activity they create is enjoyable.

The experience of making an action game is a useful illustration. A designer may introduce additional weapons, opponents and progression rewards because the existing combat is unsatisfying. The new content can make the project more expensive without addressing the underlying problem: perhaps moving, attacking and receiving feedback simply do not feel very good together.

Supergiant's account of Hades describes an Early Access development arrangement intended to gather feedback as the game evolved. [^3] That approach is not appropriate for every project, but it demonstrates the value of preserving opportunities to learn. A small team can arrange inexpensive private playtests long before it has anything it would be comfortable selling.

Give a player a short build without explaining everything the developer knows. Observe where they hesitate, which activities they repeat voluntarily and whether their decisions produce outcomes they understand. Resist the urge to explain why a frustrating feature is actually quite clever. If the player needs the designer sitting beside them to appreciate it, the design has some work to do.

## Keep the work within reach

The other lesson is organisational. Establish which parts of a game own important information, keep builds reproducible and test the rules that must survive future modifications. A small team will be particularly grateful for a reliable way to reproduce a saved-state defect when the person who wrote the relevant code is also designing the next level.

None of this requires an elaborate imitation of a large studio's production process. A handful of automatic checks, useful version control, a short record of important decisions and regular playable builds can accomplish a great deal. The objective is to make iteration affordable, not to make the project look like a large organisation.

A small team should take Rockstar’s ambition seriously without mistaking its expenditure for a design instruction. One memorable street, fight or conversation is a perfectly worthwhile accomplishment.

[^1]: GamesBeat, [Rockstar's Rob Nelson explains how GTAVI became a living world](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/), 3 December 2026.
[^2]: Restart, [Exclusive: Rockstar Games Developers Discuss GTA VI](https://www.restart.run/articles/exclusive-rockstar-games-developers-discuss-gta-vi), 4 December 2026.
[^3]: Supergiant Games, [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/), including its account of Early Access.
