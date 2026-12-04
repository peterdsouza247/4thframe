---
title: "How Do You Make Chaos Feel Fair?"
slug: "how-do-you-make-chaos-feel-fair"
type: "Long read"
description: "An analysis of GTA VI’s wanted system, difficulty tuning, readable consequences, accessibility and fairness in systemic open-world game design."
summary: "An analysis of GTA VI’s wanted system, difficulty tuning, readable consequences, accessibility and fairness in systemic open-world game design."
deck: "An unpredictable world needs dependable rules."
category: "Games / Design"
tags: ["GTA VI","Rockstar Games","Game design","Wanted system","Difficulty","Player feedback"]
related: ["designing-for-the-player-who-refuses-to-follow-the-rules","when-artificial-intelligence-physics-and-game-design-collide","the-illusion-of-freedom-in-open-world-games"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A player takes a corner too quickly, loses control of the car and ends up in a predicament of their own making. A few minutes later the same player loses control because the camera has suddenly decided to examine a nearby wall. The two incidents may produce the same result. Only one is likely to become an amusing story about their driving.

The distinction is fundamental to making a sandbox enjoyable. A player should be able to create trouble, discover that they have underestimated the trouble and attempt to deal with it. They should also be able to understand why they are having trouble in the first place.

In an interview published by TechRadar on 19 November 2026, Rockstar vice president of technology David Hynd described repeated changes to the difficulty of the law-enforcement system in *Grand Theft Auto VI*. The team encountered periods in which opponents were too capable and periods in which they were insufficiently challenging. [^1] The problem was not simply making the police clever. It was making their competence appropriate to the adventure.

[TOC]

## A competent opponent can be a dreadful opponent

An enemy in a game has access to a computer capable of calculating things considerably more accurately than most people. If the designers give it unrestricted information, perfect aim and immediate reactions, they may construct something impressively difficult and thoroughly uninteresting.

A satisfying opponent ought to be capable within the limits implied by its identity and the information it appears to possess. A fictional guard who cannot see through a wall should not behave as though the wall were transparent. A character whose attention has been diverted ought to require a believable opportunity to notice that circumstances have changed.

This becomes harder when many opponents share a world. Each might behave reasonably when examined alone, but their collective behaviour can leave the player with very few meaningful decisions. If they all choose the same response at once, a system can accidentally become both more predictable and more punishing.

A designer might address this through limits on how many agents can undertake a particular action simultaneously, variation in response delays and explicit rules about information sharing. These are possible techniques for a fictional game, not an account of the internals of GTA VI. The objective is to preserve the character of the encounter rather than to construct the most efficient opponent mathematically possible.

## Consequences need a recognisable vocabulary

The wanted level has long been part of the vocabulary of Grand Theft Auto. It provides an abstraction through which the player can interpret changes in the world's hostility. The useful part of such an abstraction is not the number of symbols on screen, but the player's ability to understand the relationship between their behaviour and the world's response.

A consequence is easier to accept when it follows a discernible rule. A change in danger should be communicated in a way appropriate to the circumstances. A small offence need not produce the same response as a disastrous incident. If a game introduces an opportunity to surrender, the interface and animations need to communicate when that opportunity exists and whether the player has successfully selected it.

Rockstar's account describes a distinction between lower-level encounters and more serious ones, including arrest and surrender options. [^1] The presence of those options is interesting because it expands the possible endings of an encounter. Not every confrontation has to continue until one participant is defeated.

A designer can introduce uncertainty without withholding essential information. A player need not know precisely what every character will decide next. They do need a sufficient indication of the circumstances to choose an action. There is little satisfaction in discovering an elaborate rule only after it has made the preceding ten minutes pointless.

## Readability is not the enemy of immersion

A busy screen can contain an enormous amount of information and communicate very little. Consider a scene with environmental noise, dialogue, a moving camera, vehicles, several characters and warnings from the interface. Adding another animated symbol might solve an isolated usability problem while making the whole experience harder to interpret.

The challenge is to prioritise information according to what the player needs to do. Audio can communicate something outside the camera's view. Animation can establish an opponent's intention. A visual indicator can make a subtle change more apparent to somebody who cannot reliably interpret the sound. These methods can support one another without all competing for attention.

Microsoft's Xbox Accessibility Guidelines include considerations for presenting information through alternative sensory channels and supporting different difficulty needs. [^2] The principles are relevant even to games that make no particular claim to realism. A rule understood by the developer is not necessarily understood by the person holding the controller.

## Test how people explain their defeat

One useful playtest question is to ask a participant what they think went wrong. Do not begin by explaining the system. The answer can reveal whether the player understood its rules, whether the feedback was intelligible and whether they believed a better decision was available.

The player who says they were too ambitious has supplied different information from the player who says the game cheated. Neither response proves that the underlying implementation is correct or incorrect. A developer can inspect the relevant state, observe additional sessions and determine whether the difficulty is intentional, poorly communicated or accidental.

I would measure more than success rates. How frequently does a participant abandon an encounter? Do they attempt a different approach after failure? Do different types of players understand the same warnings? Is the early experience teaching the rules that later challenges expect them to know? Those questions expose weaknesses that a graph of wins and losses cannot.

There is also a place for consistency testing. A player's action should have an appropriate effect even when the game is busy, the camera is changing or an unrelated system is preparing the next region. A technically unreliable consequence can resemble an unfair design decision from the other side of the television.

## Give the player something worth recovering from

The peculiar pleasure of a sandbox is that an unsuccessful plan can lead to a better adventure than the original plan. It follows that the designer should take some care over what happens after failure. An encounter that offers another meaningful decision can turn a mistake into part of the story. An encounter that abruptly invalidates a large amount of progress needs a particularly good justification.

The ideal is not a world in which the player always wins. It is a world in which losing can make sense. That requires competent opponents, legible rules, responsive controls and enough variation to make the next decision interesting.

I enjoy the consequences of a spectacularly ill-judged decision. I am considerably less enthusiastic about consequences I cannot understand. A good sandbox can be surprising without being capricious.

[^1]: Rob Dwiar, TechRadar, [Rockstar on the design and iteration of GTA VI's wanted system](https://www.techradar.com/gaming/gta-6-dev-says-rockstar-designed-the-wanted-system-so-players-feel-the-seriousness-of-your-actions-complete-with-competent-pursuit-behaviours-at-times-we-use-unfit-cop-types-that-are-easy-to-get-away-from-who-might-give-up-when-chasing-you), 19 November 2026.
[^2]: Microsoft, [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines), design and evaluation guidance.
