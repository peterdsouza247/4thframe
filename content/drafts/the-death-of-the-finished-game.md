---
title: "The Death of the Finished Game"
slug: the-death-of-the-finished-game
type: "Long read"
description: "How early access, post-launch updates, technical debt, quality assurance and commercial pressure have changed what it means to finish a video game."
summary: "There is a difference between a game that can continue to develop and a game that has not yet fulfilled its promises."
deck: "A release date is not a technical definition of readiness."
category: "Games / Industry"
tags: ["Game industry", "Software engineering", "Quality assurance", "Production", "Live service"]
related: ["do-we-actually-own-our-video-games", "ai-can-build-a-game-can-it-make-one-fun", "small-defects-that-make-games-feel-cheap", "the-stubborn-problem-of-shader-stutter"]
cover_label: "RELEASE CULTURE"
art: pantheon
---

There was a particular kind of finality to completing a game that would be distributed on a cartridge. Once the relevant copies had been manufactured and delivered to shops, a problem in their software could be rather difficult to correct.

That finality should not be confused with an absence of defects. Older games contained mistakes, sometimes rather serious ones, and publishers could produce revised editions. Computer games have also had a long history of patches. The important change is the extent to which updating software after release has become an ordinary part of distributing it.

A developer can now repair a problem discovered shortly after the game reaches its audience. They can also introduce an additional region, improve the interface or reconsider an activity that did not work as intended. These are considerable advantages.

They create a difficulty of their own. When a project can continue to change indefinitely, what does it mean to describe a version as finished? Is it the version in which all planned content exists, the version that can be distributed or the version that provides the experience somebody reasonably expects to receive?

The answer has implications for the way projects are managed, the work of testers, the treatment of developers and the relationship between a studio and the people paying for its games.

[TOC]

## Finished need not mean immutable

In September 2020, Supergiant Games announced that *Hades* had reached version 1.0 after beginning its Early Access development in December 2018. Its full release introduced substantial additional material, including the conclusion of its central narrative and new events for its characters. [^1]

The game offers an instructive distinction between releasing an evolving project for participation during development and describing a particular version as the intended full release.

The existence of a version 1.0 did not mean that there could never be another correction or improvement. It meant that the studio had reached a recognisable milestone in the experience it had undertaken to provide.

Supergiant's description of Early Access made the nature of the earlier arrangement clear: players could experience the game while development was still in progress. [^2] The circumstances under which somebody bought that version were different from those under which somebody purchased the announced full release.

This is useful because discussions of unfinished games sometimes treat every subsequent update as evidence that the original product was deficient. A game can provide a complete and satisfying experience while its creators still have ideas about how it might be expanded.

A subsequent story can be valuable precisely because the preceding story had a satisfactory conclusion. An optional activity can be an attractive addition to a game that already offers worthwhile activities. A correction to a rare defect can be a responsible response to a problem that was not discovered during testing.

The relevant question is what the release was supposed to provide and whether the version actually provided it.

An explicitly experimental release can be a legitimate arrangement when the audience understands what is available and what remains uncertain. An advertised full release is making a different promise.

## A project can be complete in several incompatible ways

A game can reach a point at which all of its planned features have been implemented without being ready for use.

The programmer may be able to demonstrate the inventory system, the combat system and the conversation system independently. The art team may have completed the assets associated with each location. The writers may have delivered the intended dialogue.

The experience of playing the complete game depends on the relationships between those accomplishments.

Imagine a quest that requires a player to obtain an object, survive an encounter and return to a particular character. Each activity works when tested under ordinary conditions. An unusual sequence of events may nevertheless leave the game waiting for an object it has already permitted the player to discard.

The failure does not necessarily belong to any one feature considered in isolation. It belongs to the adventure that those features were supposed to create together.

There is a similar distinction between functional completion and performance. An encounter may produce the correct outcome while running too poorly on one of the supported machines to provide a reasonable experience. An interface may perform every intended action while being difficult to read or operate.

A project can also be technically ready while lacking adequate information about how its audience will understand it. A tutorial may describe its rules accurately without teaching them particularly well. A combat encounter may function reliably while offering little reason to use its more interesting abilities.

It is useful to regard a release as a set of claims rather than a single percentage of completion. The game can be installed and launched under its supported conditions. Its important adventures can be completed. Its data can survive the circumstances in which the game permits it to be saved. Its controls and presentation allow the intended audience to participate. Its advertised content is available.

Different projects will require different additional claims. An online competitive game has responsibilities concerning networking, fairness and the availability of its service that do not belong to a self-contained puzzle game.

A release process should examine the claims appropriate to the particular product rather than simply count the features marked complete.

## When the calendar becomes the specification

A release date is important to a great many people besides the developers. Distribution arrangements, marketing campaigns, manufacturing, financial commitments and the circumstances of other releases may all depend on it.

Moving a date can be expensive. It can also be the responsible choice when the product is not ready.

In October 2020, CD Projekt announced another postponement of *Cyberpunk 2077*, citing the difficulty of preparing and testing the game across nine target hardware configurations while its team was working apart. [^3] The game was released in December. In January 2021, the company published an account of the problems with its release on older consoles and its plans for improving the game. [^4]

This example is particularly useful because the company's own statements identify the distinction between completing a game and establishing that it operates satisfactorily across the machines on which it is offered.

Those statements do not give an outside observer a complete account of the studio's decisions, internal testing or working conditions. They should not be used to invent a particular explanation for every defect. They provide sufficient evidence for a more general observation: the time required to establish readiness across several target configurations can be substantial even after a project has reached an advanced stage.

A date cannot reduce that work merely by becoming more important.

When a schedule becomes difficult to meet, a team can reconsider the scope of the release, the set of supported configurations, the available resources or the date itself. Each decision has costs and responsibilities. It may be possible to postpone an optional feature while retaining a complete experience. It may be necessary to delay a release on a configuration that cannot provide an acceptable result.

The less satisfactory option is to leave the original promises intact while quietly redefining the quality required to fulfil them.

The appropriate business decision will depend on the actual circumstances. The engineering team needs to provide a sufficiently accurate account of those circumstances for the decision to be meaningful.

## Technical debt is not simply untidy code

A software project often contains decisions that were reasonable under one set of circumstances and become troublesome under another.

An inventory system constructed for a small collection of equipment might depend on assumptions that are no longer appropriate after the introduction of several new item types. A conversation system written for a linear story might become difficult to extend when the narrative acquires persistent relationships.

These problems can increase the cost of changing the game. A developer may need to make the same alteration in several places, or may be unable to predict which other activity a seemingly local change will affect.

Technical debt is a useful metaphor for discussing this future cost. It should not be used indiscriminately to describe every part of a project that a developer would prefer to write differently.

A modest implementation can be entirely appropriate when the project needs to investigate an uncertain idea. An elaborate architecture may consume considerable time before anybody has established that the idea deserves further development.

The problem arises when the temporary implementation becomes the basis for commitments the team is no longer able to support comfortably.

For example, suppose a small game has one procedure that writes progress at the end of a level. A new requirement introduces saving during exploration, another introduces cloud synchronisation and another permits players to change characters between encounters. The original implementation may now need to preserve several relationships for which it was never designed.

Continuing to add special cases can appear inexpensive on each individual occasion. Over time, the team may discover that every change to progression carries a substantial risk of affecting previously saved adventures.

A useful response is to identify the particular debt that is obstructing valuable work, examine the cost of maintaining it and arrange an appropriate opportunity to address it. Refactoring should preserve important behaviour and be accompanied by tests that make regressions easier to detect.

The objective is not to achieve an abstract condition of architectural purity. It is to make the game sufficiently understandable and dependable for the work that remains.

## Quality assurance is an information system

Testing is sometimes discussed as though its principal purpose were to produce a final list of defects for programmers to repair shortly before release.

Its greater value is the information it provides throughout development. A test can reveal that the current rules do not satisfy an important requirement. It can expose a combination of circumstances the original design did not consider. It can provide evidence that an apparently successful change has introduced an unrelated problem.

Consider a small action game with several possible characters and weapons. Testing every possible sequence of actions under every configuration is unlikely to be practical. The team can nevertheless identify important properties that ought to remain true across those combinations.

A character should not become permanently unable to move because an animation was interrupted at a particular instant. An objective should not disappear when a player leaves an area unless the rules provide an appropriate consequence. An unsuccessful transaction should not remove the resources associated with it.

These properties provide opportunities for automated checks, especially when the relevant rules are accessible without requiring the whole game to be operated through its interface.

Automation has limits. A test can establish that a control receives an input and that the corresponding state changes. It may not establish that the control is comfortable to use on a small screen or that the player understands the circumstances in which it should be used.

Human exploration is particularly valuable when investigating the spaces between expected actions. Testers can try an unusual route, change their intentions during an encounter and examine whether the resulting circumstances remain comprehensible.

A useful defect report records the build, relevant configuration, observed result and circumstances needed to reproduce it. The team should distinguish an observation from a suggested explanation. A pause during traversal might involve loading, shader compilation or something quite different.

The information needs to reach people who can make appropriate decisions. A serious problem recorded in a database is not thereby resolved.

## What should prevent a release?

A release gate is most useful when its criteria are established before the pressure to release becomes unusually great.

A hypothetical team might require evidence that the build can be installed and launched on its supported configurations, that representative adventures can be completed, that existing saves remain usable, that important performance targets are met and that no unresolved defect makes the promised core experience unavailable.

![Illustrative release-readiness flow from implementation through integration, platform tests, acceptance and a release decision](../../assets/images/ff-release-gates.svg "Fourth Frame / original explanatory diagram")

Such a policy does not require the absence of every defect. A graphical issue in an unusual location may reasonably be handled differently from a problem that destroys progress. The significance of a defect depends on its effects, its likelihood and the circumstances in which it occurs.

It is also worth distinguishing a workaround that is reasonable for the player from one that is convenient for the developer. Requiring somebody to restart a long adventure because a quest entered an invalid state imposes a much greater cost than the few seconds it might take a tester to reload a test fixture.

A release decision should account for the confidence of the available evidence. A platform that has received little representative testing is not necessarily in good condition because relatively few defects have been recorded against it.

The team can communicate which configurations have been tested, which important problems remain and which changes have recently been made. A last-minute correction to a serious issue may need regression testing rather than immediate inclusion on the assumption that its purpose was beneficial.

A useful process also identifies who has responsibility for deciding whether the evidence is sufficient. If nobody can postpone an unsuitable release, the gate is a collection of observations rather than a meaningful decision.

For a small studio, the process can be considerably less elaborate than the procedures associated with a major publisher. The essential distinction between a candidate build and an approved release remains valuable.

## The day-one patch can be a useful thing

The ability to distribute a correction alongside the original release can be an entirely sensible part of production.

A game prepared for manufacturing or platform submission may need to be finalised before the public release date. Development can continue during part of the interval. A patch can incorporate corrections that would otherwise be unavailable to its initial audience.

The difficulty is when the existence of the patch becomes an assumption that removes the need to establish whether the version offered to the customer will provide its advertised experience.

A team needs to understand the actual build the player will receive. If an update is required, it needs to be available through the relevant distribution arrangements. Its installation and compatibility with data created by the original build deserve testing.

The patch can itself introduce a failure. Changes made after a version was extensively tested should not inherit all the confidence established for that version merely because their purpose was to improve it.

There are also consequences for preservation. A physical copy that depends on a later download for important parts of its ordinary functionality may not retain the same value if the necessary distribution service becomes unavailable. The Fourth Frame essay on ownership considers those circumstances in more detail.

A patch is a valuable means of improving a product. It should not become a substitute for understanding which version of the product is being delivered and what that version can do.

## An evolving world can be a complete game

*No Man's Sky* illustrates another relationship between release and subsequent development. Its official release log records a long sequence of substantial additions and changes following its original launch in 2016. In September 2026, Hello Games described having produced 41 named updates. [^5]

The continuing work provides an opportunity for players to encounter a familiar game under circumstances that would not have existed at its original release.

It would be a mistake to regard that history as evidence that an unsatisfactory initial experience is an attractive production strategy. Most studios cannot assume they will have the financial resources, opportunity or audience required to undertake a comparable series of improvements.

It would be equally mistaken to regard the continuing work as evidence that the current game is necessarily unfinished. A product can fulfil the experience it offers at a particular point while remaining capable of substantial evolution.

The important questions concern the nature of the original promise, the experience available at the time of purchase and the commitments associated with subsequent development.

An ongoing service needs a different production arrangement from a game whose intended campaign is complete. It needs a sustainable means of funding and maintaining its operation. Changes to progression, economies and available activities can affect people who have invested time in earlier versions.

A team should be able to identify which aspects of the game are expected to remain dependable during that evolution. It should also be honest about the limits of future support.

The word finished has a useful meaning in this context when it describes an experience available now rather than an assurance that nobody will ever work on it again.

## The cost of treating every release as an emergency

Game development often involves circumstances that are difficult to predict. An important defect may be discovered late, a production assumption may prove incorrect or a necessary external dependency may change.

A team needs some capacity to respond to these events. A production arrangement that routinely depends on people undertaking exceptional amounts of work has little capacity left when something genuinely exceptional occurs.

The 2026 GDC industry survey and its November follow-up provide evidence of the pressures experienced by game workers, including extensive reports of layoffs and continuing funding difficulties. [^6] These findings do not establish the internal circumstances of every studio or the causes of particular release decisions. They do reinforce the importance of evaluating development as an activity undertaken by people rather than merely a schedule of outputs.

An organisation that repeatedly removes the time needed for maintenance, testing and recovery may achieve an attractive short-term report of progress. It may also make subsequent work more difficult and lose the knowledge required to address the resulting problems.

The design of a production process has consequences for the game. A team with time to examine an unusual defect, compare alternative implementations and document important decisions has opportunities that a team continually responding to emergencies may lack.

A more modest scope, an appropriate release date and a clear distinction between necessary and optional improvements can provide some protection against that pattern.

Sustainability does not mean the absence of ambition. It means that the work required to realise the ambition is acknowledged rather than silently transferred to an uncertain future.

## A finished experience is worth aiming for

There is something satisfying about a game that appears to understand where it begins, what it wants to offer and where it can reasonably conclude.

Its creators may later decide to add to it. They may discover an error worth correcting. They may develop another experience using some of the same ideas.

None of those possibilities diminishes the value of having provided a coherent game in the first place.

The ability to update software gives developers more opportunities to respond to mistakes and continue worthwhile creative work. It should also give them more freedom to define a modest release they can fulfil, rather than more reasons to promise a larger one they cannot yet deliver.

A finished game need not be the last version of a game. It should be a version whose important promises the people making it are prepared to stand behind.

[^1]: Supergiant Games (September 2020), [Hades: Now Out of Early Access!](https://www.supergiantgames.com/blog/hades-now-out-of-early-access/).
[^2]: Supergiant Games, [Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/), development and release history.
[^3]: CD Projekt (27 October 2020), [Current report no. 53/2020](https://www.cdprojekt.com/en/investors/regulatory-announcements/current-report-no-53-2020/), postponement and supported configurations.
[^4]: CD Projekt Red (January 2021), [Cyberpunk 2077: Our Commitment to Quality](https://www.cyberpunk.net/en/news/37298/our-commitment), studio account of the launch and planned improvements.
[^5]: Hello Games, [No Man's Sky release log](https://www.nomanssky.com/release-log/) and [Expedition Twenty-Three: Our Journey Continues](https://www.nomanssky.com/2026/09/expedition-twenty-three-our-journey-continues/), September 2026.
[^6]: GDC Festival of Gaming, [State of the Game Industry 2026 overview](https://gdconf.com/article/gdc-2026-state-of-the-game-industry-reveals-impact-of-layoffs-generative-ai-and-more/) and [November 2026 survey preview](https://gdconf.com/state-of-the-game-industry-november-2026/).
