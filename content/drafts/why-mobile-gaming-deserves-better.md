---
title: "Why Mobile Gaming Deserves Better"
slug: "why-mobile-gaming-deserves-better"
type: "Long read"
description: "The creative potential of touchscreens, interruptible sessions and accessible design, and why mobile games need not be defined by intrusive monetisation or compromised ports."
summary: "Making games for phones means designing for a different relationship between the player, the device and everyday life."
deck: "A telephone is an extraordinary game machine. It deserves games that understand what makes it extraordinary."
category: "Games / Industry"
tags: ["Mobile gaming", "Game design", "Accessibility", "Monetisation", "Independent games"]
related: ["j2me-mobile-gaming-history", "harrowick-three-heroes-one-thumb", "socialite-a-game-inside-a-social-network", "the-psychology-of-loot"]
cover_label: "MOBILE DESIGN"
art: "campaigns"
---

You touch an impossible building in *Monument Valley*, turn part of it and discover a route that wasn't there before. There is no need to imagine where a shoulder button might be on a sheet of glass. The screen itself is the toy. I find that a far more exciting starting point for mobile games than the prospect of shrinking a console controller.

A phone has a natural advantage in this sort of interaction. The player can see a thing, place a finger on it and attempt to change it. The device fits into circumstances in which many other forms of gaming would be inconvenient.

It is peculiar, then, that discussions of mobile gaming can become almost entirely concerned with advertisements, in-app purchases and the ways commercial products persuade their audiences to return. These are important subjects. They are not a complete description of what it means to make a game for a touchscreen.

The medium has a great deal to offer. It also has some difficult engineering and design constraints that deserve more attention than they ordinarily receive.

[TOC]

## The size of the market is not the quality of the medium

Sensor Tower's State of Gaming 2026 release estimated mobile game in-app purchase revenue at 82 billion US dollars in 2025, roughly one per cent higher than the preceding year despite slower download performance. [^1]

The figure concerns a particular measurement of spending. It is not a total of every possible source of mobile game revenue, nor does it describe the revenue earned by a typical individual game. Advertising, different distribution channels and the concentration of spending complicate comparisons.

The size of the figure is nevertheless useful because it illustrates the commercial significance of games on devices carried by a great many people.

It also helps explain some of the incentives that shape the products offered on those devices. When acquiring new players is difficult or expensive, a business may devote considerable attention to the revenue obtained from people who are already playing. A design decision can be assessed according to its effect on purchases, return visits or the duration of a session.

There is nothing inherently objectionable about a business attempting to understand whether its product can support its development. A studio needs revenue to employ people, maintain software and make further games.

Trouble starts when a business measures its success at keeping the player occupied and forgets to ask whether they enjoyed it. A person may spend considerable time with an interface because it is difficult to complete a necessary task. They may return frequently because the game creates a substantial cost for being absent. Neither observation establishes that they are receiving an experience they particularly value.

A successful commercial model and a worthwhile game are compatible ambitions. They are distinct ambitions, and a designer needs to understand the relationship between them.

## The touchscreen is not an inferior controller

A common approach to moving a console game onto a telephone is to reproduce the original controller through a collection of virtual buttons. This can be entirely appropriate for some games, particularly when the audience wants the familiar mechanics to remain available.

There are limitations. A physical button can often be located and distinguished by touch. A virtual button is part of the image the player is attempting to observe. The fingers used to operate it can obscure the information needed to decide what to do next.

The physical circumstances of play also differ. A person holding a phone in one hand has a different range of comfortable movements from someone holding a controller in both hands. Reach depends on device dimensions, grip and individual mobility.

Apple's game-control guidance describes several ways of providing touch interactions, including virtual controls and direct interaction with game elements. Its wider game-design guidance also addresses adapting the experience to devices and accessibility settings. [^2]

A developer can begin with a question about the intended activity rather than with a list of controller buttons. What is the player trying to express? Do they need to select an object, indicate a direction, choose an action or control several continuous variables at once?

A direct gesture can be particularly useful when the action concerns something the player can see. A tap may select a character. A drag may establish a route or move an object. A suitably designed swipe can express a direction without requiring the player to locate another small button.

These gestures need appropriate feedback. The game should make it clear when a gesture has been recognised and what it will do. Similar gestures with very different consequences deserve careful consideration, especially when an accidental action would be difficult to reverse.

Not every game can be expressed effectively through a small collection of gestures. That is a useful constraint to recognise at the beginning of development rather than after an elaborate control scheme has been built for another platform.

## A small screen can contain a substantial game

A touchscreen needn't make the game simpler. It might make the act of expressing a complicated decision simpler.

*Slice & Dice* is an instructive example. Its decisions concern a party of characters, dice, resources and the relationships between the actions available to them. The game can present a substantial tactical problem without requiring the player to perform a large number of rapid physical inputs. [^3]

The screen does not need to contain an elaborate collection of movement controls. Much of the attention can remain on the information needed to make the current decision.

*Vampire Survivors* approaches the opportunity from another direction. Its central activity involves movement, positioning and the development of a character's offensive capabilities over the course of a run. The basic act of moving can remain comparatively simple while the circumstances in which the player moves become considerably more demanding. [^4]

The simplicity of these interactions does not establish that their games are easy or that every player will find them accessible. It demonstrates that complexity of decision and complexity of input need not be identical.

This distinction is particularly useful when designing original mobile games. A card-driven martial arts duel might ask the player to recognise an opportunity to respond, choose an appropriate technique and understand the relationship between the two fighters. It need not reproduce every physical command associated with a conventional fighting game.

An escort game can ask the player to consider the distance from a protected companion, the threats in the surrounding environment and the resources available for an expedition. A relatively small collection of movement commands can support a much more substantial set of tactical decisions.

The design needs to give those decisions sufficient significance. Removing controls without reconsidering the activities they supported can produce a game with very little left to do. Choosing simpler means of expressing interesting decisions is a different undertaking.

## Designing for the hand holding the device

A portrait-oriented game can be especially appropriate when the intended activity benefits from one-handed use. It is not a guarantee of comfort. A button at the top of a tall display may be difficult to reach without changing one's grip. A button placed too close to another may produce frequent mistakes.

![Illustrative portrait interface separating the primary view, status information and a reachable control region](../../assets/images/ff-mobile-interface.svg "Fourth Frame / original explanatory diagram; conceptual interface, not a device-specific reach measurement")

There isn't a universally comfortable place for every button. Important visual information may belong in an area that is unlikely to be covered by a finger. Frequently used controls may benefit from a position that can be reached comfortably. Less urgent interactions can occupy a different part of the interface.

A design can also offer several appropriate arrangements. A left-handed player may prefer a different placement. Someone with limited reach may benefit from adjustable controls. A tablet may provide enough room for an interface that would be quite impractical on a smaller phone.

Apple's guidance recommends appropriately sized touch targets and consideration of safe areas and accessibility. [^2] The dimensions of a particular interface still need to be examined in the situations in which it will actually be used.

Put the game on a phone before declaring the interface finished. Text that appears perfectly legible on a development monitor may become difficult to read on the intended screen. A tooltip may extend beyond the visible area, and a collection of individually reasonable buttons may leave very little room for the game itself.

The designer can also examine how the interface behaves when the player performs the ordinary actions associated with the device. System gestures, notifications, changes in orientation and the appearance of a software keyboard can affect the space available to the game.

A small screen encourages an interesting form of editorial discipline. It asks the developer to decide which information deserves the player's attention at this particular moment.

## A game that can be put down

The circumstances of mobile play can change very quickly. A person may begin a game while waiting for an appointment and need to stop when they are called. An incoming conversation may be considerably more important than the encounter occurring on the screen.

A game can accommodate these circumstances without necessarily restricting itself to brief experiences.

An appropriate suspension or save system can preserve the state required to continue a longer activity. A concise account of the current objective can help a player recover their intentions after an interruption. A well-designed menu can allow them to return without examining a collection of notifications and promotional offers first.

The Android documentation on activity and process lifetimes is useful here because an application that is no longer active may be removed from memory by the operating system. [^5] A game cannot assume that every interruption will end with the same process continuing to execute.

The technical implication is that progress should be made durable at appropriate moments. Relying entirely on the user to select a conventional exit command may be unsuitable. Relying on one final lifecycle callback may also leave important circumstances unprotected.

The designer has to decide what progress means. A turn-based game might preserve the state after each completed action. An action game might need a suitable checkpoint or a consistent representation of an interrupted encounter. The distinction between a temporary interface state and the persistent history of the adventure matters.

There are legitimate reasons for some activities to require an uninterrupted commitment. A shared multiplayer encounter cannot always be suspended whenever one participant receives a message. The game can still provide useful information about the likely duration of the activity and appropriate ways of dealing with an unexpected departure.

Respecting interruption is not a concession to a lack of commitment on the player's part. It is an acknowledgment of the device's place in ordinary life.

## The device can be part of the fiction

A particularly interesting opportunity in mobile games is the possibility of making the familiar characteristics of the device part of the experience.

*Florence*, developed by Mountains and published by Annapurna Interactive, presents its story through a series of small interactive episodes associated with the developing relationship between its characters. [^6] The interactions are useful partly because their immediate physical qualities can express something about the circumstances being depicted.

*Monument Valley* uses the direct manipulation of a visual environment to invite a different kind of attention. The screen can become an object the player examines and transforms rather than a window behind a collection of conventional controls. Ustwo's account of the project describes the role of its distinctive visual and puzzle design. [^7]

Fourth Frame's development notes for Socialite examine another possibility. A fictional social network can serve as the setting and principal interface of an investigative game. Reading messages, interpreting posts and establishing relationships are activities that fit naturally into a familiar device.

Such an approach needs more than an imitation of the appearance of an ordinary application. The underlying interactions have to be worth performing. An abundance of plausible messages will not create an interesting mystery if the player has no meaningful questions to investigate.

The advantage is that the interface and the fiction can support one another. A familiar form of interaction can provide a means of participating in unfamiliar circumstances.

There are opportunities in other genres too. A strategy game could use the direct arrangement of pieces to establish its principal activity. An adventure could present a map that invites observation and annotation. A puzzle could depend on the physical relationship between objects the player moves with a finger.

These possibilities are worth investigating because they belong to the medium rather than representing compromises imposed on an experience designed entirely for another one.

## Performance needs to be sustainable

A phone is a battery-powered computer whose temperature can affect its performance. A game that behaves beautifully during the first few minutes of a session may behave differently when the device has been performing demanding work for a longer period.

Android's game-development guidance discusses power efficiency, frame pacing and thermal throttling. Its Dynamic Performance Framework provides facilities for observing certain aspects of the device's performance and thermal circumstances. [^8]

Measure the frame rate the device can sustain, not just the impressive figure it reaches in the opening minutes.

A game might offer several rendering settings, adjust some nonessential effects or choose a frame-rate target that can be maintained more consistently on a particular device. These decisions should account for the demands of the game. A change to the presentation rate must not accidentally alter the rules governing movement and combat.

The preceding technical essays on shader stutter, fixed simulation ticks and streaming discuss several problems that also matter on mobile. They can become especially significant when a relatively small device has limited resources available for the work.

The development team should examine a representative longer session as well as the opening minutes. The tests can include repeated transitions, returning from an interruption, lower-powered supported devices and circumstances in which memory or storage is constrained.

Battery consumption, thermal comfort and loading behaviour belong to the quality of the experience. They are not merely concerns to be considered after the game has been made attractive on the developer's preferred machine.

There is room for visually ambitious games on phones. There is also considerable value in art direction that produces a recognisable and expressive world without demanding more resources than its intended devices can reasonably provide.

## The difficulty of asking for money

Several familiar arrangements can fund a mobile game. A customer can buy the game, purchase an expansion, subscribe to a service or receive a free experience supported by advertising or optional purchases.

Each arrangement has legitimate possibilities and potential difficulties. A paid game may be harder for an unfamiliar audience to discover or try. A subscription creates an ongoing obligation. An advertising-supported game needs to decide when and how advertisements appear.

The mobile version of *Vampire Survivors* illustrates one possible arrangement in which a game is available without an initial purchase and offers optional advertising-related choices; its mobile FAQ describes the approach used at launch. [^4] Other games may make a different choice and offer a demo followed by a payment for the full experience.

There is no single model that is appropriate for every project. The useful distinction is between a transaction whose terms the player can understand and an arrangement that repeatedly attempts to make refusal difficult.

An advertisement placed at a natural stopping point with appropriate disclosure is different from an unexpected interruption during a demanding encounter. A direct purchase of known content is different from paying for an uncertain result. An optional expansion is different from an essential feature that was not clearly identified as requiring another payment.

The earlier Fourth Frame essay on loot examines why paid random rewards deserve particular scrutiny. Mobile games are not the only products that use them, and not every free game depends on such an arrangement.

A developer should consider the audience, including the possibility that children will encounter the game. Prices, consent, purchase controls and the treatment of personal information deserve careful attention. The design should allow people to understand what they are being offered and decline it without unnecessary pressure.

A sustainable game does need a way to support its development. The experience it offers should remain something the player has good reasons to value.

## Making a game worth returning to

A mobile developer has the opportunity to establish a particularly comfortable relationship with the audience. A game can be available when a person has a few minutes to spare and provide a more substantial experience when they have longer.

That relationship depends on several fairly ordinary accomplishments. The game should respond reliably, communicate its intentions clearly, preserve meaningful progress and allow the player to stop when they need to. Its presentation should suit the device and its commercial arrangements should be understandable.

These are not necessarily expensive ambitions. They do require decisions about what the project is trying to provide. A developer who begins by reproducing the features of a large console game may discover that much of the resulting interface is occupied by attempts to express actions the phone was never particularly well suited to express.

A smaller game can concentrate its resources on interactions that belong naturally to the device. Those interactions can support considerable tactical, narrative or emotional depth.

Mobile games deserve better than being treated as a lesser version of another medium or as a collection of opportunities to extract revenue from ordinary moments of leisure.

The phone is already in our pockets. It doesn't need a game that invents a reason to demand our attention every hour. It needs one worth opening when we have some time of our own. There's a lot of creative territory left for the developer who takes that proposition seriously.

[^1]: Sensor Tower (26 February 2026), [State of Gaming 2026 press release](https://sensortower.com/press/press-release-sensor-tower-state-of-gaming-gaming-drove-52-billion-downloads-82b-iap-revenue-on-mobile-and-12b-premium-revenue-on-steam), reporting estimates for 2025.

[^2]: Apple Developer, [Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games) and [Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls), Human Interface Guidelines.

[^3]: Tann, [Slice & Dice](https://tann.itch.io/slice-dice), official developer distribution page.

[^4]: Poncle and Future Friends Games, [Vampire Survivors mobile FAQ](https://press.futurefriendsgames.com/Vampire-Survivors-mobile-FAQ-04f1edbd0e0542dcaba33a58a6dbeb34), launch approach; [official Google Play listing](https://play.google.com/store/apps/details?id=com.poncle.vampiresurvivors). Monetisation details may change.

[^5]: Android Developers, [The activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) and [Processes and app lifecycle](https://developer.android.com/guide/components/activities/process-lifecycle).

[^6]: Annapurna Interactive, [Florence](https://annapurnainteractive.com/games/florence), official game description.

[^7]: Ustwo, [Monument Valley](https://ustwo.com/work/monument-valley/), project overview.

[^8]: Android Developers, [Optimise power efficiency](https://developer.android.com/games/optimize/power) and [Android Dynamic Performance Framework](https://developer.android.com/games/optimize/adpf).
