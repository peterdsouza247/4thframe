---
title: "The Combinatorial Nightmare of Open-World Quality Assurance"
slug: "the-combinatorial-nightmare-of-open-world-quality-assurance"
type: "Long read"
description: "How covering arrays, model-based testing, risk analysis and automated validation could help QA teams test a sandbox of GTA VI’s complexity."
summary: "How covering arrays, model-based testing, risk analysis and automated validation could help QA teams test a sandbox of GTA VI’s complexity."
deck: "You cannot test every possible afternoon in Vice City. You can be rather clever about choosing which afternoons to test."
category: "Games / Development"
tags: ["GTA VI","Rockstar Games","Quality assurance","Combinatorial testing","Automation","Software testing"]
related: ["how-do-you-test-a-game-like-gta-vi","the-most-expensive-bugs-are-the-ones-nobody-can-reproduce","designing-for-the-player-who-refuses-to-follow-the-rules"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

The garage works. It works by day, and it works at night. Saving works. Character switching works. The interesting question is whether the garage still works when a customer saves halfway through a repair and resumes as a different character. Feature-level confidence is not evidence of interaction-level coverage.

The problem here is test selection. When the number of circumstances is too large to enumerate, a team needs to know what a chosen sample establishes and, just as importantly, what it leaves unexamined.

[TOC]

## Count the circumstances

Construct a deliberately modest model of an open-world interaction. Give it four possible times of day, five weather states, two protagonists, eight vehicle states, four companion states, six mission stages and three save or resume conditions.

If all combinations are valid and the parameters are independent, this produces 4 × 5 × 2 × 8 × 4 × 6 × 3, or 23,040 combinations. At five minutes per test, the collection would take 1,920 hours to execute sequentially, without accounting for preparation, defect investigation or repetition on a different build.

This model is entirely hypothetical. Real parameters can depend on one another, and a particular interaction may be impossible under certain conditions. Conversely, each value in the model conceals a potentially enormous number of underlying states. A mission stage tells us nothing about the exact position of a character when the stage was entered.

The calculation is nevertheless useful. It establishes that the problem cannot be solved merely by writing down a very long list and asking the testers to work faster.

## Pairwise coverage is a promise of a different kind

Research published by the US National Institute of Standards and Technology discusses faults that arise from interactions between relatively small numbers of input parameters. Its work on combinatorial testing includes practical methods for generating sets of tests that cover combinations of a chosen strength. [^1]

Consider three binary settings: day or night, dry or wet, and companion present or absent. There are eight possible triples. The following four tests cover every pair of values across any two settings:

| Time | Weather | Companion |
|---|---|---|
| Day | Dry | Present |
| Day | Wet | Absent |
| Night | Dry | Absent |
| Night | Wet | Present |

We have not tested the combination of night, rain and an absent companion. We have tested night with rain, night with an absent companion and rain with an absent companion. If a defect requires all three circumstances together, it can escape this collection. The distinction is essential to interpreting the results honestly.

For the larger hypothetical model, covering-array tools can construct a test suite with pairwise or higher-strength coverage while respecting constraints. NIST’s ACTS tool offers generation options for constraints and differing interaction strengths. [^2] A team could demand stronger coverage around saving, character switching and mission transitions while using less expensive coverage elsewhere. There is no reason to give every possible interaction an identical share of the budget.

## A state is not a history

Combinatorial testing has a limitation that becomes particularly important in games. A character who is inside a vehicle may have entered it normally, been transferred into it by a mission, or resumed a saved game in it. The visible outcome might be identical, while the state of the underlying software is quite different.

A useful test model therefore includes transitions as well as settings. It might examine whether switching characters is permitted at different points during an interaction, whether cancelling an activity restores the relevant controls, and whether loading a saved game reconstructs a valid mission state.

The 30 November 2026 GTA VI patch notes document a problem involving character switching after a mission, and another in which an activity could appear twice and prevent completion. [^3] These examples demonstrate the importance of progression and transitions. They do not reveal how Rockstar implemented its mission manager or how it originally tested the affected sequences.

In a hypothetical state model, a mission can be available, active, suspended, completed or failed. The actual states should reflect the design. The engineer can then define legal transitions, generate sequences and check important properties. For example, a completed mission should not become an unresolved duplicate unless the game deliberately supports replay in that way. The invariant matters more than the name of the internal state.

## Give a test a way to recognise failure

Running an automated character through a city for a thousand hours is not necessarily equivalent to testing it for a thousand hours. What is the automation observing? Can it distinguish an intentionally difficult challenge from a broken one? Can it tell that a door opened but the character can no longer leave?

Some properties lend themselves to automatic checks. Important objects should not disappear while the game promises their continued existence. An interrupted interaction should eventually relinquish control or provide an appropriate alternative. Progression should not enter a state in which neither advancement nor recovery is possible.

Other failures require interpretation. An animation may be technically valid and still look ridiculous. A warning may be displayed correctly but fail to communicate the intended information. Human testers remain necessary to examine those experiences.

Ubisoft's GDC account of daily automated validation of world-design data for *Assassin's Creed Origins* illustrates a valuable complementary practice: identify errors in the content before a human has to stumble upon them while playing. [^4] Its presentation on client bots for *The Division* describes another means of collecting information through automated gameplay. [^5] Neither presentation establishes that Rockstar uses the same tools.

## The useful test is the one that changes a decision

For a smaller game, begin with the combinations that threaten the most important promises: saving, progression, control, purchases where applicable and the ability to finish an encounter. Add boundary values, representative hardware conditions and transitions. Preserve a reliable reproduction whenever a new defect is discovered. Periodically examine whether the test suite is still testing the game that exists rather than the game that existed six months ago.

The objective is not a comforting percentage of a poorly defined universe. It is a defensible account of the circumstances examined, the risks remaining and the reasons the team believes the build is ready.

Coverage is meaningful when the team understands what was examined, what was omitted and which failures would invalidate a release decision. The numbers alone cannot tell us that.

[^1]: D. Richard Kuhn, Raghu N. Kacker and Yu Lei, NIST, [Practical Combinatorial Testing](https://www.nist.gov/publications/practical-combinatorial-testing), Special Publication 800-142, 2010.
[^2]: NIST, [Combinatorial Methods for Trust and Assurance: downloadable tools](https://csrc.nist.gov/Projects/automated-combinatorial-testing-for-software/downloadable-tools), ACTS feature overview.
[^3]: Rockstar Games Support, [Title Update 930.087.001](https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s), 30 November 2026.
[^4]: Ubisoft, [Assassin's Creed Origins: Monitoring and Validation of World Design Data](https://www.gdcvault.com/play/1025452/Test-Automation-in-Game-Development), GDC 2018 session description.
[^5]: Ubisoft Reflections, [Automated Testing: Using AI Controlled Players to Test The Division](https://www.gdcvault.com/play/1026382/Automated-Testing-Using-AI-Controlled), GDC session description.
