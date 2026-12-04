---
title: "Knowing When a Game Is Finished"
slug: "knowing-when-a-game-is-finished"
type: "Long read"
description: "How release gates, risk assessment, scope control and technical evidence help developers decide when a game is ready to ship."
summary: "How release gates, risk assessment, scope control and technical evidence help developers decide when a game is ready to ship."
deck: "There is always something else to improve. There is not always a good reason to improve it today."
category: "Games / Industry"
tags: ["GTA VI","Release management","Quality assurance","Game production","Scope"]
related: ["the-development-lifecycle-of-a-blockbuster-video-game","the-death-of-the-finished-game","how-do-you-test-a-game-like-gta-vi"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A team nearing release can still find improvements in almost every corner of a game. A cupboard could open more convincingly, a conversation could be shorter and an encounter could be more elaborate. None of those discoveries establishes that the release should be postponed.

Now give the same team a defect that prevents the adventure from continuing. The cupboard has become a question about priorities. Both problems may require an afternoon, but only one threatens a fundamental promise made to the player.

GTA VI moved from a planned 2025 release to May 2026 and eventually to 19 November 2026. Rockstar's public announcements explained the need for additional development and refinement. [^1] They do not reveal which particular defects prompted the decisions. They do offer a useful occasion to consider what a studio is trying to establish when it delays a finished-looking game.

[TOC]

## Readiness is a claim about the experience

A completion percentage is comforting because it makes very different activities appear comparable. The interface is finished, the missions are ninety per cent finished and the traffic system is eighty per cent finished. Averaging those figures produces a number with an impressive degree of precision and very little meaning for the person who cannot complete the third mission.

A more useful readiness assessment consists of claims that can be tested. A new player can install the game, understand its essential controls and progress through the intended adventures. Important state survives saving and loading. The supported devices provide an acceptable experience. Players have an appropriate means of recovering from ordinary interruptions.

There should also be evidence that the game fulfils its creative promises. A combat system that behaves correctly but is tiresome is not automatically ready. Playtesting is evidence of a different kind from automated regression testing, and both have a place in release decisions.

Microsoft's Xbox Accessibility Guidelines illustrate the breadth of the circumstances in which a game must be usable. [^2] A release criterion that specifies only successful completion of a mission says little about whether an intended audience can read the information necessary to complete it.

## Severity is not the same as frequency

Imagine a defect that occurs once in a thousand attempts to save. Imagine another that makes a decorative character's hat disappear every time it rains. The second is more reproducible. The first may deserve much greater attention.

Risk depends on how often the circumstances occur, how serious the outcome is, whether a player can recover and how reliably the team understands the problem. For a product with millions of users, even uncommon conditions can affect substantial numbers of people. If progress may be lost, an explanation that the error seldom occurs provides limited consolation.

This also matters when selecting fixes. A small cosmetic adjustment can be relatively safe. A change to the system responsible for saving every adventure can introduce severe regressions. The relevant decision concerns the risk of shipping the known defect compared with the risk of shipping the proposed correction. A good release process preserves time to test the latter.

## A delay has costs of its own

A delay can protect the experience and the reputation of the studio. It also extends salaries, changes distribution arrangements and postpones revenue. Reuters' May 2025 reporting described the effect GTA VI's postponement had on Take-Two's expectations and on the scheduling decisions of competing publishers. [^3] Release decisions have consequences well beyond the development team.

It would be equally mistaken to treat additional time as an inexhaustible resource. A team needs to understand what that time will accomplish. An extra month to resolve known performance problems is a different proposal from an extra month to see whether somebody can think of additional activities.

Once a release candidate exists, the temptation to continually amend it needs to be weighed against the value of knowing exactly what has been tested. A sensible freeze permits justified corrections while discouraging unnecessary change. Its purpose is to protect the evidence that has already been acquired.

A release is a promise about what somebody can reasonably expect to receive. Readiness means having evidence that the promise can be kept, not being unable to think of anything else worth improving.

[^1]: Rockstar Games, [May 26 release announcement](https://www.rockstargames.com/newswire/article/258aa538o412ok/grand-theft-auto-vi-is-now-coming-may-26-2026) and [November 19 release announcement](https://www.rockstargames.com/newswire/article/ak3ak31a49a221/grand-theft-auto-vi-is-now-set-to-launch-november-19-2026).
[^2]: Microsoft, [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines).
[^3]: Reuters, [Take-Two sees annual bookings below revised estimates as GTA VI delay weighs](https://www.reuters.com/business/take-two-interactive-forecasts-annual-bookings-below-revised-estimates-2025-05-15/), 15 May 2025.
