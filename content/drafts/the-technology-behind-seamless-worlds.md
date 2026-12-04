---
title: "The Technology Behind Seamless Worlds"
slug: the-technology-behind-seamless-worlds
type: "Long read"
description: "How games load enormous worlds through streaming, memory budgets, asynchronous work, levels of detail and the careful design of traversal."
summary: "The elaborate series of preparations that makes travelling through a game feel like one uninterrupted journey."
deck: "The world can appear continuous even when the computer can only afford to keep a small part of it ready."
category: "Games / Technology"
tags: ["Software engineering", "Open worlds", "Streaming", "Graphics", "Performance"]
related: ["the-engineering-of-a-living-world", "the-stubborn-problem-of-shader-stutter", "the-beauty-of-being-lost", "jedi-survivor-review"]
cover_label: "STREAMING"
art: azeroth
---

A player leaves a town and rides towards a mountain. There is no obvious point at which the town ends and the journey begins. Buildings become distant silhouettes, the shape of the landscape changes and eventually the player encounters a settlement they have never visited.

The experience suggests that all of these places belong to one continuous environment. There is no reason for the player to consider which parts of that environment exist in memory at any particular moment.

The computer has rather different concerns. It needs to retain enough information about the immediate surroundings to present them convincingly. It also needs to prepare things the player is likely to encounter before those things become important. When the player leaves a place, the computer must decide what it can safely discard.

A seamless world is therefore not necessarily a world that has been loaded in its entirety. It is a world whose preparation and replacement can occur without interfering unnecessarily with the experience of inhabiting it.

[TOC]

## The difference between storage and memory

A large game can contain considerably more material than the machine running it can keep in memory at once. The collection may include detailed models, textures, audio recordings, animation data, collision geometry and information describing the activities that occur in particular regions.

Storage is where the game can retain this material over a longer period. Memory is where the relevant data becomes available for use by the CPU and graphics hardware. The relationship is more complicated on machines with shared memory than on a PC with separate graphics memory, but the distinction between stored and actively usable resources remains important.

Reading a resource from storage is also not necessarily the end of its preparation. The data may be compressed. It may need to be interpreted, copied or transformed into a representation suitable for the graphics hardware. A collection of objects may need to be created before the corresponding area becomes playable.

An enormous file containing an environment is therefore not a particularly useful representation if the game needs to obtain small portions of it independently. A streaming system benefits from arrangements that permit relevant resources to be identified and loaded without undertaking unnecessary work.

The game's asset build process can play an important role here. Resources that are frequently used together may benefit from being packaged appropriately. Data that is needed very early in a loading operation can be organised so that the loader can discover further requirements without searching through the entire installation.

There is no single packaging arrangement that will suit every project. The useful objective is to make the work required to prepare a place reasonably predictable.

## Dividing a continuous place

A game can divide its world into regions that are relatively convenient to load and unload. These divisions need not correspond to any boundary the player recognises.

Unreal Engine's level streaming documentation describes loading and unloading portions of a level while a game is operating. Its World Partition system provides an approach in which a large world is organised into cells and streamed in relation to designated sources. [^1] [^2]

Imagine a countryside divided into square cells. The cell containing the player and a collection of neighbouring cells are prepared in sufficient detail for ordinary gameplay. Cells further away can remain unavailable or be represented more cheaply.

As the player moves, the useful collection of cells changes. The loader begins preparing the cells ahead and considers which of the cells behind the player can be discarded.

![Illustrative streaming regions around a player, with nearby loaded cells, cells being prepared ahead and distant unloaded cells](../../assets/images/ff-world-streaming.svg "Fourth Frame / original explanatory diagram")

The boundaries present some interesting problems. A building may extend across several cells. An object in one cell may depend on a resource belonging to another. A quest might need to refer to a character who is currently outside the prepared region.

A convenient division for loading purposes is not necessarily a convenient division for representing the relationships within the world. The development team needs a policy for ownership, dependencies and references across those boundaries.

Some things will be valuable throughout the world. A common collection of animations or a frequently used material might remain resident rather than being repeatedly loaded when a cell changes. Other resources may be associated with a very specific place and can be discarded when the player is sufficiently far away.

The aim is not simply to load fewer cells. It is to manage the resources that the player's current and foreseeable activities actually require.

## The horizon is a deadline

A streaming system has to make decisions before the player reaches the place for which the corresponding resources are required.

Consider a deliberately simplified example. A character is travelling at twenty metres per second, and the necessary preparation of a region takes two seconds under a particular set of test conditions. The character will cover forty metres during that interval. Starting preparation only when they are ten metres from the region would not provide much opportunity to finish.

The calculation is not a specification for a production engine. It ignores changes of direction, differences in storage performance, competing work and the fact that preparation times vary. It illustrates why distance alone is not always a sufficient basis for deciding when to load something.

The movement speed of a vehicle, the likely direction of the player's next journey and the time needed to prepare a particular region can all be relevant. A game may need more preparation around a fast-moving character than around one travelling on foot.

A loader also needs to account for uncertainty. The player might turn suddenly towards another region. An optional route might become attractive because of something they have seen. Preparing resources for every possible direction may require more memory and processing time than the machine can afford.

The developer can use a combination of proximity, direction, known routes and the current demands of the game to determine priority. There should be a sensible response when a prediction is incorrect.

A carefully arranged level can help. A winding road can limit how quickly a new region becomes visible. A ridge can obscure distant objects until the player has reached an appropriate position. Such arrangements can serve a genuine artistic purpose while giving the software an opportunity to prepare the next part of the world.

This does not mean that every corridor or turn in a game exists to hide loading. The technique is one of several means of coordinating the design of a space with the work required to present it.

## Loading has several stages

An asynchronous loader allows some preparation to occur while the game continues with other work. It is an important technique, but the word asynchronous can conceal a fairly complicated arrangement of responsibilities.

A request begins with some account of what is needed and when. The loader identifies dependencies and obtains the relevant data. The data may need decompression or interpretation. Resources then need to be made available to the systems that use them.

Some operations can be performed on worker threads. Others require access to particular engine systems or must occur on a thread responsible for changing the active world. A worker that has finished reading a file has not necessarily produced an object that can be used immediately.

Godot's background-loading documentation illustrates this distinction particularly clearly. Its threaded resource-loading facilities allow work to proceed in the background, but requesting the completed resource too early can still block the calling thread. [^3]

A game can therefore implement asynchronous loading and continue to stutter. It may request too much work at once, wait for an unfinished operation or introduce a large number of objects into the active scene during the same frame.

A useful architecture separates requesting, preparing and activating a resource. It makes the readiness of each stage visible and gives the game a means of prioritising the work that remains.

Activation can also be distributed across several frames where the relevant rules allow it. A collection of decorative objects may be prepared progressively. A collision boundary that protects the player from leaving the playable world cannot necessarily be introduced with the same degree of flexibility.

The important question is which parts of the new region must be ready before the player is allowed to interact with it.

## A place needs more than its appearance

A region that can be displayed is not necessarily a region that can be played.

It may contain collision geometry, navigation information, scripted activities and references to the state of the adventure. If the terrain appears before its collision is available, the player may be able to enter circumstances the game cannot handle. If characters become visible before their essential state is established, the world may behave inconsistently.

A useful distinction can be made between different stages of readiness. A distant region might be ready for approximate visual representation. A closer region might be ready for full rendering. A playable region needs the additional information required by its gameplay.

These categories are an illustrative design, rather than a description of a particular commercial engine's internal state machine. Their value is that they encourage the developer to define what readiness means.

The transition between categories can itself be an important operation. When a previously distant region becomes playable, the software should reconstruct the relevant state of its inhabitants and objects. A character who travelled elsewhere while the region was absent should not necessarily be returned to their original location.

The earlier Fourth Frame essay on living worlds examines this relationship between persistent state and different simulation representations. Streaming adds the physical question of when the resources needed by each representation become available.

It is useful to avoid making the existence of a fact depend on the existence of a rendered object. The fact that a bridge was damaged should survive the removal of its graphical representation. When the appropriate region is loaded, the game can use that fact to determine which representation is needed.

A continuous world becomes difficult to maintain when loading a region also silently resets the history of its contents.

## The things we can see in the distance

A convincing horizon need not consist of the same detailed objects the player would encounter while standing beside them.

A level-of-detail system can choose a less expensive representation of an object when the differences between that representation and the original are unlikely to matter. A distant building might be drawn using less geometry and lower-resolution textures.

Hierarchical level of detail can combine groups of distant objects into simpler proxy representations. Unreal's HLOD documentation describes a system for producing proxy meshes and materials from collections of actors. [^4]

These techniques can reduce several different costs. Simpler geometry can reduce rendering work. Grouping objects can reduce the overhead associated with submitting many individual objects. Using lower-resolution texture data can reduce memory requirements.

The transitions need attention because the player may recognise the moment at which an object changes representation. A change in silhouette or material can become conspicuous when it occurs abruptly.

Some systems use transitions or overlap between representations to make the change less apparent. The appropriate technique depends on the renderer and the kind of object. Even a technically smooth transition may be undesirable if it changes the visibility of information that is important to the player.

The correct detail level is not always determined by distance alone. A small but important landmark may deserve a recognisable silhouette from further away. A relatively large collection of insignificant detail may be safely simplified much earlier.

This creates an interesting relationship between art direction and engineering. The artist can identify which characteristics make an object recognisable, and the engineer can help preserve those characteristics within the available budget.

A beautiful world is not necessarily one in which every distant object is expensive to draw. It may be one in which the things that matter remain recognisable at the distances where the player needs them.

## Why memory budgets are uncomfortable

It is easy to decide that the game should prepare more of the world in advance. Doing so can make the appearance of new areas more dependable, but it can also require resources that are needed elsewhere.

A streaming system often needs to accommodate the overlap between outgoing and incoming regions. The resources belonging to the old place may still be needed while the resources for the new place are being prepared.

A test that examines the memory usage of each region independently can consequently miss the most expensive point in a journey. The transition may require both collections of resources, temporary decompression buffers and additional work associated with creating objects.

Developers can allocate budgets to important categories of resources and observe how they behave during representative journeys. A memory budget should leave room for legitimate fluctuations and for the other systems operating alongside streaming.

Eviction policies also need care. If a resource is discarded the moment it ceases to be essential, a player travelling repeatedly across a boundary might force it to be loaded and discarded many times. A modest retention period or another form of hysteresis can reduce the resulting work.

Retaining everything indefinitely has an obvious cost. The useful policy depends on the likelihood that a resource will be needed again, the cost of obtaining it and the other claims on the available memory.

These are familiar considerations in cache design, but a game has the additional difficulty that the consequence of a poor decision may be visible immediately. The player notices the interruption without seeing the calculations responsible for it.

## A fast drive helps, but does not solve everything

A faster storage device can reduce the amount of time spent obtaining data. This is especially valuable in a game that regularly requests new resources during movement.

The improvement does not remove the other stages of preparation. The CPU may still need to decompress data and construct objects. The graphics system may still need to prepare pipelines and upload resources. The main thread may still have to perform work that cannot be delegated safely.

A game that runs well on a fast development computer might conceal a problem in the amount of work it performs when activating a region. Reducing the time spent reading the data may leave the activation stage as the principal source of interruption.

Insomniac's games provide useful examples of how these considerations can change the design of a journey. Its technical postmortems on *Sunset Overdrive* and *Marvel's Spider-Man* identify streaming as an important part of moving from level-based productions to large continuous environments and managing the assets required for a recognisable city. [^5] The sessions are evidence of the importance of the problem, not a basis for assuming that either title uses the illustrative grid described above.

*Ratchet & Clank: Rift Apart* makes a rather different use of rapid preparation. Its dimensional transitions can change the environment as part of an authored sequence. Insomniac's GDC presentation describes rendering and input/output technology associated with those transitions. For the PC port, Nixxes also reported using DirectStorage 1.2 with GPU decompression, while recommending solid-state storage for the intended experience. [^6]

These examples illustrate two distinct demands. A game about moving through a city needs to prepare for a comparatively continuous journey whose exact route may change. A dramatic transition between dimensions can present an abrupt change of destination, with an opportunity to anticipate the circumstances of a particular sequence. Both benefit from appropriate resource preparation; they need not use precisely the same prediction and activation policies.

The distinction is important when testing apparent streaming problems. A hitch at the entrance to a new area could be caused by waiting for storage. It could be caused by a burst of object creation, memory allocation or graphics pipeline compilation. The previous essay on shader stutter describes another possible cause of the same visible symptom.

A useful performance trace can record the stages of loading, the time spent waiting for dependencies, the work performed on the main thread and the relevant presentation intervals. It should allow the developer to distinguish a resource that arrived late from a resource that arrived in time but was expensive to activate.

The practical goal is to arrange the work so that each stage has an appropriate opportunity to complete. Buying a faster component may improve one part of that arrangement. The architecture determines how much of the improvement will be apparent to the player.

## Designing for the journey that was not expected

A streaming system can appear exceptionally capable when the player follows the route used during its development.

The interesting cases often arise when the player behaves differently. They travel at the maximum possible speed, turn around several times near a boundary or move rapidly between places using an ability that was added late in production.

A teleport presents a particularly clear example. The ordinary system may have learnt to prepare places according to gradual changes in the player's position. A teleport deliberately abandons that assumption.

The game can request the new destination before allowing the transition to complete, and it can give the player an appropriate account of any preparation that remains. An explicit loading interval may be a much better solution than presenting an incomplete world in the name of maintaining an apparently seamless transition.

Testing should include repeated movement across boundaries, fast traversal, unusual routes and a variety of graphics configurations. Cold and warm runs can reveal differences associated with caching. Lower-performing supported devices can expose problems a development machine obscures.

It is worth examining what happens when a request becomes unnecessary before it finishes. A player who changes direction should not indefinitely force the system to complete expensive preparations for places they no longer intend to visit. Cancellation and prioritisation are important parts of managing uncertainty.

There should also be clear diagnostics for incomplete regions. A developer investigating a missing object needs to know whether it was never requested, is awaiting a dependency, failed to load or has been prepared but not activated.

An effective testing programme exercises the things the game permits, not merely the route that produces its most attractive demonstration.

## Seamlessness is a means, not an obligation

Some games benefit enormously from uninterrupted traversal. The ability to observe a destination, approach it and see the relationship between it and the surrounding landscape can be central to their identity.

Other games have good reasons to divide their worlds into distinct places. A deliberate transition can establish a change in atmosphere, provide a moment of rest or allow the software to prepare an ambitious encounter without trying to conceal the work.

There is little value in making every transition seamless if the resulting compromises undermine the things the player came to experience. A short and well-communicated loading screen may be preferable to recurrent interruptions during a difficult fight.

The achievement of streaming is that it gives designers more opportunities to choose how a place should be experienced. It allows a world to be presented as continuous without demanding that all its resources remain available at the same time.

When it works well, the player notices the mountain, the settlement beyond it and the route they have chosen. They do not need to consider the sequence of requests, allocations and state transitions that made the journey possible.

The technology has preserved the continuity that matters.

[^1]: Epic Games, [Level Streaming Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-streaming-overview-in-unreal-engine).
[^2]: Epic Games, [World Partition in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine), including streaming sources.
[^3]: Godot Engine, [Background loading](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html) and [Thread-safe APIs](https://docs.godotengine.org/en/stable/tutorials/performance/thread_safe_apis.html).
[^4]: Epic Games, [World Partition - Hierarchical Level of Detail](https://dev.epicgames.com/documentation/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine).
[^5]: Insomniac Games, [Streaming in Sunset Overdrive's Open World](https://www.gdcvault.com/play/1022268/Streaming-in-Sunset-Overdrive-s) (2015) and [Marvel's Spider-Man: A Technical Postmortem](https://www.gdcvault.com/play/1026496/-Marvel-s-Spider-Man) (2019), GDC session summaries.
[^6]: Insomniac Games, [Shifts and Rifts: Dimensional Tech in Ratchet and Clank: Rift Apart](https://www.gdcvault.com/play/1027872/Shifts-and-Rifts-Dimensional-Tech), GDC session summary; Nixxes Software (18 July 2023), [Ratchet & Clank: Rift Apart PC specs and new features revealed](https://blog.playstation.com/2023/07/18/ratchet-clank-rift-apart-pc-specs-and-new-features-revealed/).
