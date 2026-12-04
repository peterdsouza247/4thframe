---
title: "The Engineering of a Living World"
slug: "the-engineering-of-a-living-world"
type: "Long read"
description: "How games simulate towns, characters and events through schedules, persistent state, AI level of detail and interconnected world systems."
summary: "What happens in a game world when the player is somewhere else?"
deck: "The impression that a world has a life of its own depends on what its inhabitants remember, what they do and what the game can afford to simulate."
category: "Games / Technology"
tags: ["Game design", "Simulation", "Software engineering", "Open worlds", "NPCs"]
related: ["when-the-world-stopped-being-the-point", "mmos-that-transported-us", "socialite-the-importance-of-meaningless-content", "epoc-designing-a-spacecraft-players-care-about"]
cover_label: "SIMULATION"
art: "azeroth"
---

The shopkeeper's gone home. This is a minor irritation if you wanted to buy a sword, but a rather good sign that the village has a life of its own. A shopkeeper permanently bolted to the counter is an efficient merchant; a shopkeeper who has somewhere else to be can become a convincing inhabitant.

Arriving at closing time can tell us quite a lot about the place. Perhaps the inn is beginning to fill, the people who worked in the fields are returning and the person the player wanted to speak to has already retired for the evening. A familiar place has changed without waiting for the protagonist to give it permission.

Games such as *Oblivion*, *Kingdom Come: Deliverance* and *RimWorld* approach this idea from different directions. Some emphasise the ordinary routines of individual inhabitants. Others allow a collection of rules and relationships to produce circumstances that the player did not expect.

The interesting engineering challenge is not simply making a character move at a particular hour. It is deciding which facts about the world need to remain true when nobody is looking, how changes are communicated between systems and how much of that world can be afforded on the hardware.

[TOC]

## The difference between a schedule and a life

A simple NPC schedule can be represented as a series of activities associated with times and locations. At eight in the morning the character intends to go to work. At midday they intend to eat. At a later hour they intend to return home.

This can be enough to make a location feel less static. The player encounters familiar inhabitants in different circumstances and can sometimes infer where somebody is likely to be.

Then something ruins the timetable. A character cannot return to work if the relevant building has been destroyed. They may need to abandon a journey if the road is blocked. A sick character may have a reason to remain at home, and somebody with an urgent quest might need to alter their plans.

Treat the schedule as a character's intentions rather than a command to stand at a particular coordinate. A character can have an ordinary routine while retaining the ability to respond to circumstances.

An illustrative activity record might contain a destination, a preferred start and end time, conditions that must remain true and a description of what to do when the activity cannot proceed. A different system can establish whether the character has an urgent reason to depart from the routine.

This separation becomes important in development. A designer can change the opening hours of a shop without having to alter the code responsible for escaping danger. Conversely, the danger system can interrupt an ordinary activity without having to understand every possible schedule.

The preceding essay on individual game AI discusses ways to select and execute actions. A living world adds a different problem: the consequences of those actions may be relevant to other characters and may remain relevant after the actor has left the player's immediate surroundings.

## The world needs a memory

Consider a hypothetical village in which the player borrows a horse from a stable. The horse leaves with them and does not return for several days.

If the village is loaded again, the stable should not necessarily contain another copy of the same horse simply because its original scene described one. The game needs an account of what happened that is independent of whether the relevant building is currently visible.

There are several ways to represent this. The stable could hold a reference to a particular horse with a persistent identifier. The horse could have a record of its current owner and location. The borrowing transaction could be represented as a change to the ownership or custody relationship.

The precise representation is less important than establishing which system is responsible for the facts. If the stable, horse, player inventory and quest all retain separate, authoritative accounts of where the horse is, a later change can leave those accounts inconsistent.

A developer might instead define one authoritative record for the horse's custody and let the other systems read it. A quest can record that a particular event occurred without independently inventing another horse.

Shared facts are a recurring headache in large simulations. A merchant's inventory, the ownership of a building and the membership of a group may all be relevant to several features. Clear ownership of the underlying state makes those features easier to combine.

It is also important to distinguish persistent information from information that can be reconstructed. The current position of a character within an unloaded room might be less important than their current activity and destination. A temporary animation can often be discarded when an area is unloaded; the fact that the character has died probably cannot.

Save systems need to preserve these distinctions. Saving every object in memory without deciding which parts are meaningful can make the result enormous, difficult to migrate and dependent on the accidental details of the implementation.

## How events connect separate systems

One way to organise a collection of interacting systems is to let important changes produce events.

Suppose a fire damages a village building. The world state changes to reflect the damage. A building-damaged event can then inform systems with a legitimate interest in what happened. A schedule system may reconsider activities that depended on the building. A quest may check whether the damage affected its objective. A navigation system may need to reconsider a blocked entrance.

The advantage is that the fire system does not have to contain code explaining the internal workings of every possible recipient. The different systems can respond to a common description of something that occurred.

Events are not a replacement for the state of the world. If a quest loads after the fire, it may have missed the original notification. It should still be able to establish that the building is damaged by consulting the relevant persistent record.

This distinction is particularly useful when an event is delivered more than once, or when a saved game resumes during a complicated sequence of actions. A system that blindly subtracts a quantity each time it receives a repeated event can produce a different result from one that establishes whether the corresponding change has already occurred.

Ordering also matters. If two characters try to obtain the same object, the game needs a consistent way to settle the requests. A reservation or a transaction processed by the responsible system can prevent both characters believing they have acquired it.

These considerations are not peculiar to video games. They will be familiar to software engineers who have worked with systems that share information, maintain persistent state and respond to asynchronous events. A game adds the requirement that many of the resulting changes should appear to have happened in a coherent physical and narrative environment.

![World state, events and simulation systems connected to nearby and distant presentation layers](../../assets/images/ff-living-world.svg "Fourth Frame / original explanatory diagram")

## The cost of a thousand inhabitants

An ambitious simulation may contain a large number of characters who are nowhere near the player. Giving each character a full set of perception queries, navigation updates, physics and animation every frame can be prohibitively expensive.

A world in which nobody does anything until the player arrives has a different limitation. A character might remain in exactly the place they occupied several days earlier, or a quest that depends on an activity occurring elsewhere may never progress.

The solution can involve several representations of the same character. Nearby inhabitants need detailed movement, collision, animation and timely reactions. More distant inhabitants may need only a less frequent update of their intentions, approximate position or progress towards a destination. Very distant characters might be represented by compact records describing scheduled changes.

Warhorse Studios has discussed this problem publicly. Petr Smrček's 2026 GDC presentation on *Kingdom Come: Deliverance* and its sequel describes techniques for managing AI simulation at different levels of detail while keeping the scripting interface reasonably independent of those levels. [^1]

The engineering becomes especially interesting at the boundary between systems. If quest authors need to know which simulation representation a character presently occupies before they can refer to that character, the optimisation has spread into unrelated parts of the game. A shared interface can allow scripts to request meaningful information while the implementation chooses an appropriate level of detail.

Unreal Engine's Mass framework likewise distinguishes simulation, representation and other forms of level-of-detail management. [^2] A character can require one level of visual fidelity and a different level of simulation fidelity. The two decisions need not be identical.

A player observing an inhabitant from a distant hillside might need a recognisable figure moving in an appropriate direction without requiring every detail of that person's conversation or equipment animation to be computed.

The central question is which changes can safely be approximated and which are important enough to retain.

## Moving between levels of detail

Suppose an NPC leaves a village to visit another settlement. While the character is near the player, the game simulates their movement along a route. When the character travels sufficiently far away, the engine switches to a cheaper representation.

The cheaper simulation might record the chosen route, the departure time and the expected arrival time. It may update the character's progress occasionally rather than performing detailed locomotion.

If the player later catches up with the character, the engine needs to reconstruct a plausible position from that information. The transition should not visibly move the character several hundred metres or give them an opportunity to pass through a closed gate.

There are several complications. The route may have changed while the character was away from the detailed simulation. Another event might have interrupted the journey. A quest might require the character to arrive at a specific place under particular conditions.

A lower-detail simulation should preserve the consequences that matter to the design. If a bridge becomes unusable, distant journeys dependent on the bridge may need to be reconsidered. If a character is scheduled to deliver an object, the transfer of ownership should happen only when the appropriate condition is satisfied.

An approximate position does not have to be exact to the centimetre. It does have to be consistent with the rules the player is expected to understand.

It is also useful to prevent characters from repeatedly switching representation when they are near a boundary. A modest difference between the conditions for entering and leaving a level of detail, or a period of stability before switching again, can reduce unnecessary work.

A developer can test these transitions by repeatedly moving across the boundary while a character performs an important activity. The world should preserve the character's identity, possessions, relevant history and progress regardless of how often the representation changes.

## Emergence requires consequences

A game can contain thousands of individually animated people while offering very little opportunity for unexpected events. A much smaller simulation can produce interesting circumstances when its rules allow characters and objects to affect one another.

*RimWorld* offers a useful illustration. The game's official description emphasises a colony simulation in which the circumstances, needs and relationships of inhabitants contribute to an unfolding story. [^3] The interesting events are often combinations of ordinary difficulties rather than entirely new features.

A shortage of food can affect the activities available to a group. An injured colonist can alter the amount of work others need to perform. A breakdown in a relationship can complicate an already difficult period. The importance of any particular event depends on the circumstances surrounding it.

*Dwarf Fortress* takes this interest in interacting systems in another direction, with generated worlds and extensive histories contributing to the circumstances of play. Its official description gives a useful indication of the scope of those simulations. [^4]

Emergence does not mean the absence of design. Developers determine which properties characters have, which actions are available and how one change can influence another. Their choices determine whether the resulting combinations are likely to be interesting, manageable or simply confusing.

It is also necessary to distinguish emergent behaviour from noise. If a town undergoes a dozen changes that have no discernible effect on the player and no intelligible explanation, the simulation may be active without becoming meaningful.

The player needs enough information to understand some of the relationships between events. A character can mention why a shop has closed. A damaged building can remain visible. A journal can record that a particular delivery failed and explain the circumstances.

The world becomes more convincing when an unexpected event has consequences that can be understood later.

## Protecting the authored story

A flexible world can make life difficult for the people writing its quests.

Imagine a quest that expects the player to meet a merchant in the evening. The simulation may have allowed that merchant to leave town, become injured or lose an object important to the quest. A writer who assumed the merchant would remain available has created an obligation the rest of the system may be unable to satisfy.

One response is to protect certain characters and circumstances from simulation changes. That can be an entirely reasonable choice when a particular narrative depends on them. It is less convincing if the world repeatedly disregards its own rules without communicating why.

Another approach is to describe the quest's requirements in terms of circumstances that can change. Perhaps the player needs information held by the merchant rather than a conversation at a particular counter. Another character, a document or a later meeting might provide an appropriate alternative.

Not every quest needs to survive every possible world state. Some failures can be interesting when they are anticipated and communicated. The important distinction is between a meaningful consequence and a broken promise made by the software.

A quest system can help by making prerequisites explicit and allowing the writer to define what happens when those prerequisites cease to be true. Automated tests can construct unusual combinations of world state and check that the quest reaches a valid outcome rather than waiting forever.

The cost of explaining events is another reason to limit the simulation. A game that has relatively few ways to express the consequences of an unexpected event may be better served by a smaller collection of carefully supported interactions.

## Keeping the simulation comprehensible

A debugging view needs to explain more than a character's coordinates. It could display their active intention, their scheduled activity, the relevant persistent facts, the level of detail under which they are being simulated and the reason for a recent change.

An event trace might make it possible to reconstruct a sequence of causes. A character stopped working because their destination was unavailable. The destination was unavailable because a building changed state. The building changed state because another system processed an event. The developer can then investigate the earliest incorrect assumption.

Tests can examine some basic invariants. A unique item should not exist in two places at once. A character should not be considered dead by one system and employed by another unless those representations deliberately describe different historical moments. An activity requiring an unavailable resource should have a defined response.

A repeatable scenario with a fixed seed can help reproduce a problematic sequence. A developer can advance the simulation under controlled conditions, compare important state at different times and establish whether a change has corrected the issue.

Document which changes should happen regardless of where the player is. A simulation that deliberately simplifies distant events may produce slightly different details when the player observes them. The important facts should remain consistent with the design's promises.

Performance tests should include busy locations, mass transitions between simulation levels and unusually large numbers of simultaneous events. A village that works beautifully during an ordinary morning may behave differently when many characters change activities at once.

The objective is not to ensure that every possible event is pleasant. A game can produce an inconvenient or unfortunate circumstance without containing a defect. It needs to do so for reasons that belong to the simulation rather than reasons that arise from inconsistent software state.

## How much world is enough?

A sprawling simulation sounds wonderful on paper. That doesn't make every proposed system worthwhile. In practice, the relationship between technical complexity and experiential value is rather less straightforward.

A town with a dozen inhabitants may benefit from a well-designed daily routine and a small number of meaningful relationships. Adding an elaborate economy may be worthwhile if the player can participate in it and understand its consequences. It may be an unnecessary expense if the game has little interest in economic activity.

Begin with the world the player is meant to experience. Should the player be able to learn the routines of a few people? Should they be able to change the prosperity of a settlement? Should distant events produce new opportunities when they return? Each ambition suggests different persistent information and different simulation costs.

A beautiful city whose inhabitants never change their behaviour can be sufficient for a game concerned with something other than city life. A more detailed simulation is valuable when it gives the player reasons to pay attention to the world.

Some of the most convincing moments in such games are small. A character is absent because they have something else to do. A person remembers a recent event. An object remains where the player left it, and another character has a believable reason to move it.

The details that stay with me in a convincing world are often wonderfully small. The shopkeeper had an evening to get on with. Somebody remembered what happened yesterday. Somewhere behind the scenes, the simulation kept its promises, and I was free to think about the village instead of the software.

[^1]: Petr Smrček, Warhorse Studios (2026), [Supporting Thousands of NPCs in Kingdom Come: Deliverance & Kingdom Come: Deliverance II](https://gdcvault.com/play/1035718/), GDC Vault. The session abstract describes AI simulation level-of-detail trade-offs.

[^2]: Epic Games, [Overview of Mass Gameplay in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/overview-of-mass-gameplay-in-unreal-engine).

[^3]: Ludeon Studios, [RimWorld](https://rimworldgame.com/), official overview of colony simulation and story generation.

[^4]: Bay 12 Games, [Dwarf Fortress](https://www.bay12games.com/dwarves/), official project website.
