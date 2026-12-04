---
title: "The World That Loads Before You See It"
slug: "the-world-that-loads-before-you-see-it"
type: "Long read"
description: "An explanation of open-world asset streaming, storage, memory residency, prediction and performance through the challenge posed by GTA VI."
summary: "The most impressive loading screen in an open world is often the one the player never sees."
deck: "A fast car can cover a surprising distance while a computer is preparing the next street."
category: "Games / Technology"
tags: ["GTA VI","Rockstar Games","Asset streaming","Game engines","SSD","Memory management"]
related: ["how-gta-vi-fits-an-entire-world-into-a-console","the-technology-behind-seamless-worlds","the-engineering-behind-gta-vis-visual-fidelity"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

The defining problem of streaming an open world is uncertainty. The next street may be needed in a few seconds, the building at the end of it a little later, and an unexpected change of direction may make both predictions useless. The machine has finite memory and cannot simply prepare everything.

Asset streaming is the practice of bringing resources into usable memory as they become necessary. Since the installed game can be far larger than available memory, both loading and eviction have to be planned.

GTA VI is an especially appealing case study because its world supports rapid changes in direction, different modes of travel and movement between environments with very different visual requirements. Rockstar has discussed its presentation targets and the memory pressure associated with lighting, but the precise streaming architecture, budgets and resource formats are not publicly established by the sources available for this essay. [^1] What follows is an explanation of the problem, informed by published techniques from the wider industry.

[TOC]

## The road ahead is a deadline

At a hypothetical speed of 120 kilometres per hour, a car covers about 33 metres every second. If preparing a particular section of road takes half a second, it needs to be requested at least 17 metres before the relevant boundary, ignoring the safety margin. If the player can see further ahead, the deadline moves earlier still.

Real workloads are less cooperative than the example. Some requests may take longer than expected. The player can turn. Several different resources can become necessary at once. The streaming system needs to account for these circumstances without filling memory with every asset that might conceivably be useful.

Dividing a world into spatial regions is a common starting point. The engine can prioritise regions around the player and extend that priority along the direction of travel. A region may have multiple representations, ranging from a lightweight silhouette to detailed geometry, textures, collision and interactive objects.

The size and arrangement of these regions are design decisions. Very large regions may cause unnecessary loading. Very small ones may increase coordination work and expose more transitions. A city with numerous interiors presents different resource patterns from a broad area of countryside.

Insomniac's 2015 GDC postmortem on *Sunset Overdrive* describes the transition from level-based development to an open world as a substantial streaming challenge that also shaped design. [^2] It is a useful reminder that seamless traversal is not merely a feature an engine programmer adds after the map is finished.

## Reading a file is the beginning of the job

Modern console storage is considerably faster than the mechanical drives found in earlier systems. The improvement is welcome, but a resource may still require several operations before a game can use it.

The relevant data has to be located and read. Compressed material needs to be decompressed. The engine may need to initialise structures, arrange for graphics resources to become available and establish the dependencies between objects. A request for a model is not very helpful if the textures or collision data it needs arrive too late.

Microsoft's DirectStorage documentation describes facilities such as batched requests, prioritisation, cancellation and hardware decompression on supported Xbox consoles. [^3] They illustrate the kinds of capabilities a contemporary streaming system can use. The existence of the facilities does not tell us precisely how Rockstar calls them, or whether its engine uses every one.

A developer also needs to decide how to package assets. Suppose a dozen neighbouring shops all use the same material. Duplicating it in every package may simplify some reads at the cost of storage and potentially memory. Sharing it can reduce duplication while introducing dependencies that must be managed.

The best arrangement depends on usage. This is why traces from representative journeys can be much more useful than theoretical peak drive bandwidth.

## The things you leave behind

Caching becomes interesting when there is not enough room to retain everything. Removing the least recently used item is an intelligible starting policy, but it may not be appropriate for a game in which the player has just started a three-point turn.

Imagine a system that eagerly removes every resource the moment the player leaves its region. A person exploring the border between two regions could cause the same expensive requests repeatedly. Retaining nearby resources for a little longer can reduce this churn, provided the system still makes room for resources that are genuinely more important.

There are many different costs to consider. A small asset used everywhere may deserve a more persistent place in memory than a huge object seen only occasionally. An asset essential to collision or an imminent mission may deserve greater protection than an optional decorative texture.

A good eviction policy is less about discovering which asset is objectively valuable than deciding which loss is acceptable in the current circumstances.

## What happens when the prediction is wrong?

A game can show a distant building using an economical representation, then substitute a more detailed one as it approaches. If detailed data is late, a temporary reduction in visual quality may be preferable to stopping the simulation entirely.

Not every resource offers that freedom. The absence of correct collision in an area the player can enter is a more serious problem. The ability to walk through a temporarily missing wall or fall through a road is not a satisfactory price for preserving a few milliseconds of presentation time.

An open-world architecture therefore benefits from separating the requirements for safe participation from the requirements for the best available picture. Different resource classes can have different deadlines and fallbacks. A degraded view should not necessarily imply a degraded set of physical rules.

Testing also needs to cover the less dignified journeys. Drive in circles. Reverse course. Enter and leave the same building. Approach a crowded place from an unusual direction. Load a saved game and move immediately. The player who travels sensibly along a familiar route may be the least demanding person the test team encounters.

## The view from a smaller game

These problems exist at smaller scales too. A mobile game can benefit from preparing the next scene before a transition, reusing frequently accessed assets and avoiding unnecessary allocations during a busy encounter. But it is worth measuring first: an elaborate streaming system is not an achievement if the entire game's useful working set already fits comfortably in memory.

The broader lesson is that performance depends on *when* work is done. A predictable request made early can be cheaper to accommodate than a small request made at an inconvenient instant. This is true of rendering, database queries and plenty of ordinary software too.

The most useful streaming work is never noticed. A player changes their mind about a journey and the world accommodates the change, without exposing the frantic rearrangement of resources beneath it.

[^1]: Wccftech, [Rockstar's technical responses on GTA VI console presentation](https://wccftech.com/grand-theft-auto-vi-amd-fsr-4-xbox-series-s-ray-tracing/), 18 November 2026.
[^2]: Elan Ruskin, [Streaming in Sunset Overdrive's Open World](https://www.gdcvault.com/play/1022268/), GDC 2015 session; an independently documented comparative case.
[^3]: Microsoft, [DirectStorage Overview](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/console/storage/directstorage/directstorage-overview?view=gdk-2604), Game Development Kit documentation.
