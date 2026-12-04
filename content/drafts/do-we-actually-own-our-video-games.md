---
title: "Do We Actually Own Our Video Games?"
slug: do-we-actually-own-our-video-games
type: "Long read"
description: "Digital game ownership, server shutdowns and DRM examined through The Crew, offline installers and the engineering of an end-of-life plan."
summary: "Why the right to use a game and the ability to keep playing it are two different things."
deck: "The most important question about a game in your library may be what happens when its publisher no longer wants to operate it."
category: "Games / Industry"
tags: ["Digital ownership", "Game preservation", "Software architecture", "Consumer rights", "DRM"]
related: ["j2me-mobile-gaming-history", "retro-game-collections-worth-playing", "the-games-we-never-got-to-play", "consoles-deserved-better"]
cover_label: "PRESERVATION"
art: mass
---

On 31 March 2024, the original *The Crew* reached the end of its official playable life. Ubisoft had announced its withdrawal from sale and explained that server infrastructure and licensing constraints were behind the decision to shut down the service. Owners were told that they would be able to play until that date. [^1]

This is a peculiar fate for a racing game. An old console may break and a disc may be scratched. Both are familiar risks when keeping a collection of games. In this case, even a functioning machine with a copy of the software could no longer provide the official experience after the publisher stopped operating the necessary service.

Less than two years later, on 16 October 2025, Ubisoft introduced Hybrid Mode for *The Crew 2*, offering an offline alternative alongside the existing online game. [^2] That did not restore the first game, but it demonstrated a different possible outcome for a closely related product.

The contrast raises two questions. What does a customer actually acquire when paying for a digital game? And what could a developer do to give that purchase a useful life beyond the publisher's commercial interest in the game?

[TOC]

## What is being bought?

The word ownership is doing a great deal of work in this argument. There are several different rights and capabilities that people often mean when they say they own a game.

There is ownership of copyright and other intellectual property. Purchasing an ordinary copy of a game does not give the player a right to manufacture and sell copies of it or to use its characters commercially. A physical disc never provided that right either.

There is possession of a copy. Someone might have a cartridge on a shelf, a disc in a case or an installer stored on a drive. Digital media can be possessed in this practical sense, although the terms governing its use may be different from those associated with a physical copy.

There is an entitlement to access and use the product under a licence. Steam's Subscriber Agreement, for example, distinguishes licensed software and services from an ordinary sale of goods. [^3] The precise terms vary across storefronts and games, and applicable consumer law may limit what a contract can validly do.

Finally, there is the actual ability to run the game. This is a technical question. A player may have a valid entitlement, a working computer and all the data they were offered for download, yet be unable to get beyond an authentication screen because the system that answers it is gone.

The reverse is also possible: someone may have the technical ability to run a program without having the relevant legal permission to do so. The two matters should not be confused.

For the ordinary customer, the last distinction can be particularly important. A consumer who says they own a game often means something modest: they expect to be able to return to the thing they paid for. They are not asking to acquire the rights to publish a sequel.

## A physical copy is not a complete answer

It is tempting to treat physical media as the solution to all of these problems. A cartridge containing an entire self-contained game is indeed a useful means of keeping it. It can be played without asking a remote computer for permission, provided the necessary hardware remains functional.

More recent physical games do not always have that property. A disc might contain only part of the required data, rely on a download for a playable version or require the same authentication service as the digital edition. A box with a disc in it does not guarantee an offline game.

Conversely, a complete digital installer for a DRM-free game can provide a considerable degree of independence from the storefront. The player can make a legitimate backup and reinstall it without relying on the continued availability of a download service, subject to the game's licence and technical requirements.

GOG's Preservation Program is interesting in this respect because the company explicitly offers offline installers and describes ongoing compatibility work for selected older games. [^4] The installers address one part of preservation; the compatibility work addresses another. An executable that survives a company's closure may still fail to run on a future operating system.

The useful comparison is therefore not simply between a disc and a download. It is between a game that retains enough of its dependencies to function independently and one whose crucial dependencies remain outside the customer's control.

## The server is sometimes part of the game

To understand why this is difficult, consider three hypothetical architectures. These are examples of common design possibilities rather than claims about the private implementation of any particular commercial title.

The first is a self-contained single-player game. Its executable contains the rules, its files contain the environments and other assets, and its save data resides on the player's computer. The developer may offer optional cloud storage, achievement synchronisation or updates. Provided those integrations are optional in practice, the game can remain playable when they are unavailable.

The second is a mostly local game with compulsory services. It may run its simulation on the player's machine but require online authentication, a server-provided profile or a remotely managed catalogue of available content. The game might be perfectly capable of drawing the world and calculating the player's actions while still being unable to start without a response from one of those services.

The third is a genuinely server-dependent game. Its important rules may run remotely. A shared economy, a persistent world or the authoritative state of a competitive match may exist on servers that the customer has never received. The client handles input and presentation, but it is only one component of the overall application.

Turning the first game into an offline product may be straightforward. The second may need changes to several integrations, along with migration of data the player was previously obtaining from the server. The third may require a substantial redesign or distribution of some form of server software. None of those tasks is accomplished merely by removing a login screen.

This is why demands to make every online game work offline deserve careful interpretation. A local version of a massively multiplayer world without other players would not reproduce its social experience. A small self-hosted server might preserve an important part of the experience without reproducing the original scale or economy.

Preservation can have degrees. The goal may be continued access to a reasonable version of the product rather than a guarantee that its original population and every commercial service will remain forever.

## Why not simply release the server?

There are good reasons to consider a dedicated server that customers or communities can operate. It makes multiplayer less dependent on a single company and allows people to maintain the communities that make older games valuable.

However, commercial server systems are not always packaged as a single program that somebody can download and start. An online game might depend on managed databases, internal account services, external licences, proprietary middleware and moderation tools. Some components may contain confidential information or be shared with other products that remain in operation.

A responsible release would require removing secrets, documenting configuration, establishing lawful redistribution rights and determining which external dependencies can be replaced. There may also be personal data in the original service that must not be distributed along with the software.

An older game whose architecture grew around internal company services can therefore be difficult to preserve late in its life. That is a genuine engineering constraint. It is also an argument for thinking about preservation earlier.

A developer who knows a particular multiplayer mode will ultimately need to operate independently can define a narrow server interface and avoid unnecessary dependencies on internal systems. A publisher can negotiate the rights required for a future distribution of the relevant components. These decisions are considerably easier to make when the system is being designed than when its team is being reassigned.

There is no need to publish private production credentials, customer information or every component of a commercial backend to give an older multiplayer game a future. The useful objective is to distribute a supported, lawful subset that allows meaningful play.

## An end-of-life plan belongs in the design document

Software engineers routinely consider what happens when an external service fails. A payment system should not charge somebody twice because a response timed out. A local application should not corrupt its files because its cloud synchronisation service is unavailable. A game ought to consider a longer-lived version of the same problem: what happens when the external service never returns?

A useful end-of-life plan begins by identifying which features are required for the ordinary use of the game. Authentication, save data, progression, matchmaking, content delivery, purchases and remote configuration deserve particular attention.

An offline-capable single-player game could keep its core simulation separate from its account services, provide a local save format and make online integrations optional. The important work is ensuring that those boundaries remain real as new features are added.

For a hybrid game, the developer could define how an offline profile is created and what progress can safely be transferred. If online and offline progression can diverge, the game must communicate that. There may be good reasons not to allow an arbitrary local save into a competitive online economy.

A multiplayer-only title could examine dedicated server distribution, local-network support or a small self-hosted mode. Where some features cannot be retained, the limitations should be described honestly rather than hidden behind a claim of complete preservation.

The final build needs testing under the conditions it was intended to survive. That means blocking access to the company's production services, trying a fresh installation on a machine without cached account data and checking that relevant local content and progress can actually be used. Testing with an internet connection temporarily disconnected is useful, but it may miss a dependency on a token obtained during an earlier launch.

The plan also needs to account for rights, privacy, security and the customer communication that accompanies the transition. A last-minute engineering patch cannot solve all of these matters by itself.

## What The Crew 2 shows and what it doesn't

Ubisoft's October 2025 Hybrid Mode announcement is useful because it describes an offline option that actually became available, rather than an indefinite promise to investigate one. Its accompanying patch notes explain the choice between online and offline operation and the handling of offline save data. [^5]

This does not tell us precisely what the original development team would have had to change in *The Crew*, and the two games should not be assumed to share every technical dependency. It also does not establish that every feature of the online experience can be preserved independently of its service.

What it demonstrates is that an online-oriented racing game can, in suitable circumstances, be adapted into a product with an official offline mode. That is a useful distinction in a debate where the technical difficulty of preservation is sometimes treated as proof of its impossibility.

It also shows why the design of progression matters. A game that previously expected a remote system to provide its authoritative profile needs a considered alternative for local play. An offline mode is not simply a new menu option. It changes which component is responsible for the player's experience.

## What the law can and cannot fix

Consumer protection has begun to address the gap between the language of a purchase and the limitations of a digital licence.

California's AB 2426, effective from 1 January 2025, regulates the use of purchase-like language for certain digital goods by requiring specified disclosures or acknowledgements, with exceptions including qualifying non-revocable access arrangements. [^6] The important distinction is that disclosure is not the same as a general guarantee of perpetual play.

In Europe, the Stop Destroying Videogames citizens' initiative requested measures to prevent games from being rendered unplayable when commercial support ends. It gathered 1,294,188 verified statements of support according to the European Commission. On 16 June 2026 the Commission adopted its response, declining to propose the requested legislative obligation and instead committing to initiate exchanges with industry and consumer representatives by the end of 2026, with the possibility of an industry code of conduct concerning end-of-life management. [^7]

This is a significant official response, but it is not a law requiring all games to provide an offline patch. The proposal, the existing consumer-law framework and any eventual industry standards are distinct. The position described here concerns the Commission's June 2026 communication; readers should consult the relevant authorities for subsequent developments.

The examples also illustrate two different policy questions. One concerns whether the purchaser was given adequate information about what they were acquiring. The other concerns what should happen to the product when the services needed to use it cease.

Better disclosure helps people compare products. It does not preserve software that is technically incapable of surviving the shutdown. A requirement for continued functionality, on the other hand, would need careful definitions of ordinary use, reasonable alternatives and exceptions for different kinds of products. Those questions cannot be answered solely by changing the wording of a storefront button.

Consumer rights depend on jurisdiction, the contract and the circumstances of a transaction. This essay is an examination of the design problem, not advice about remedies available to a particular customer.

## Why preserve something that nobody is buying?

There is a reasonable commercial argument against operating every old game indefinitely. Servers cost money, dependencies become insecure and developers move to other work. A small community might not justify maintaining a large commercial infrastructure.

Preservation does not necessarily require an indefinite commitment to that infrastructure. It asks whether there is a way to retain a meaningful experience without it.

There is also a cultural cost to losing games. A racing game may preserve a particular approach to world design, a multiplayer title may document an important community and a small experimental game may contain a mechanic that is worth examining long after it stopped being commercially viable.

Games are difficult cultural artefacts to preserve because so much of their significance lies in what happens when people interact with them. Keeping a trailer and a collection of screenshots can preserve some history. They do not reproduce the experience of driving across a country, working out a route or sharing a world with somebody else.

A company cannot reasonably promise that every game will remain compatible with every future machine. It can make a more limited and useful commitment about the avoidable dependencies that are within its control. It can also tell customers which portions of the game depend on continued commercial operation before they spend their money.

## What the customer should be able to ask

A storefront could make a game easier to understand by answering a few straightforward questions. Can the core game be played without an account or internet connection? Can an installer or complete copy be retained? Where is progress stored? Which advertised features require external services? Has the publisher disclosed an end-of-life policy?

The answers will differ between games, and a customer may happily pay for a clearly described online-only experience. A person who wants to revisit a game in fifteen years might make a different choice. Both should have enough information to make that decision.

There is a similar opportunity for developers. A preservation-conscious architecture can be a useful part of a game's identity, rather than a regrettable obligation considered only when revenue has disappeared.

The question of whether we own a video game is complicated by contracts, copyright and technical design. The question of whether a game will still start when we return to it is often much simpler to test.

Perhaps that is where a better relationship between publishers and players can begin. If someone pays to explore a world, it should be clear whether they are receiving a world they can keep visiting or a ticket to a place whose doors may eventually close.

[^1]: Ubisoft, [An Update on The Crew](https://www.ubisoft.com/en-gb/game/the-crew/the-crew-2/news-updates/3u0la29yUBGBzYlwKp5QMZ), announcing the planned closure on 31 March 2024.
[^2]: Ubisoft, [The Crew 2 Hybrid Mode is now available](https://www.ubisoft.com/en-gb/game/the-crew/the-crew-2/news-updates/zs6ZFyLEQvKbFskEJZolR), 16 October 2025.
[^3]: Valve, [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/), section 2.
[^4]: GOG, [The GOG Preservation Program Makes Games Live Forever](https://www.gog.com/blog/the-gog-preservation-program/), and its [October 2026 description of preservation work](https://www.gog.com/pressroom/gog-preservation-program-wins-at-the-digital-preservation-awards-2026/).
[^5]: Ubisoft, [The Crew 2 Offline Mode Patchnote](https://www.ubisoft.com/en-gb/game/the-crew/the-crew-2/news-updates/4kuseh7DXQ6fuf4tFoHix0/the-crew-2-offline-mode-patchnote), 20 October 2025.
[^6]: California Business and Professions Code, [section 17500.6](https://law.justia.com/codes/california/code-bpc/division-7/part-3/chapter-1/article-1/section-17500-6/); Assemblymember Jacqui Irwin, [announcement of AB 2426 being signed](https://irwin.asmdc.org/press-releases/20240925-governor-newsom-signs-ab-2426-law-increases-transparency-surrounding).
[^7]: European Commission, [Stop Destroying Videogames: Commission's reply](https://citizens-initiative.europa.eu/stop-destroying-videogames-commissions-reply-european-citizens-initiative_en), 16 June 2026; [official communication](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52026XC03601).
