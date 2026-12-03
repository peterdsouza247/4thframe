---
title: "The Stubborn Problem of Shader Stutter"
slug: the-stubborn-problem-of-shader-stutter
type: "Long read"
description: "Why games can stutter on fast PCs, how shaders and pipeline states are compiled, and what caching, precaching and Advanced Shader Delivery can change."
summary: "A technical explanation of why an expensive graphics card is not always the answer to an unpleasantly timed frame."
deck: "A game can be rendering sixty frames a second and still interrupt an otherwise excellent encounter with one particularly bad frame."
category: "Games / Technology"
tags: ["Graphics", "Software engineering", "Performance", "PC gaming", "Shaders"]
related: ["jedi-survivor-review", "small-defects-that-make-games-feel-cheap", "the-anatomy-of-perfect-combat", "technically-sound-but-not-fun"]
cover_label: "GRAPHICS"
art: pantheon
---

A player rounds a corner in a beautifully rendered environment and encounters an enemy whose armour, weapon and attack effects have not appeared before. The image stops for a fraction of a second. The game then proceeds as though nothing happened. The interruption was brief enough to make no obvious difference to the average frame rate reported over an entire evening, but it arrived at precisely the moment the player wanted to make a decision.

One possible explanation is shader or pipeline compilation. There are several other possibilities, and diagnosing an interruption from the finished image alone is unreliable. A resource may have been loaded from storage, a CPU task may have taken too long or the rendering workload may simply have become more expensive.

Shader compilation deserves particular attention because it can surprise a player whose hardware is quite capable of rendering the scene once the necessary work has been prepared. The delay may occur only the first time a particular combination of rendering operations is encountered. This makes it relatively easy for a developer, reviewer or returning player to miss.

It also raises an interesting engineering question. Why is a game undertaking expensive preparation at a point when the player is expecting the result to appear immediately?

[TOC]

## What a single bad frame can do

At a perfectly consistent sixty frames per second, a new image is presented approximately every 16.67 milliseconds. At thirty, the corresponding interval is approximately 33.33 milliseconds. A sequence of frame intervals that are substantially different from one another may feel less smooth than a sequence of consistently slower frames.

Consider a deliberately simplified example in which most frames arrive sixteen milliseconds apart and one takes eighty milliseconds. A game that normally presents images at roughly sixty frames per second will briefly behave as though it has stalled. It may then return to its previous rate without difficulty.

The example does not represent a measurement from a commercial title. Its purpose is to explain why average frame rate is an incomplete account of the experience. A statistic calculated across a long period can conceal an occasional interruption that is quite apparent to the player.

![Illustrative timeline contrasting evenly paced frames with a single long interval and its effect on the next presentation](../../assets/images/ff-frame-hitch.svg "Fourth Frame / original explanatory diagram; illustrative values, not benchmark data")

A frame-time trace is useful because it retains information about when individual interruptions occur. A developer can compare that trace with events recorded by the engine, such as the creation of a graphics pipeline, the loading of an asset or a long-running simulation task.

Even frame times require interpretation. An application can record how long it spent preparing a frame without necessarily measuring the interval at which the display presented it. Queued work, synchronisation and the configuration of the display can affect that relationship. CPU timing, GPU timing and presentation timing answer related but distinct questions.

If the aim is to determine why an encounter felt unpleasant, it is useful to identify which of those stages actually stopped making progress.

## What a shader does

A modern graphics processor performs large quantities of relatively similar mathematical operations in parallel. Shaders are programs that describe some of the work it performs.

A vertex shader might transform the vertices of a model into an appropriate coordinate system. A pixel shader might calculate properties of the pixels produced by rendering a surface. A compute shader might perform work that does not directly resemble drawing a conventional triangle. The complete rendering process may contain numerous passes in which different programs operate on intermediate results.

Game developers do not normally have to write a distinct low-level program for every model. A material can specify properties such as colour, texture, roughness and the way it should respond to lighting. The engine can arrange the required shader operations according to those properties and the rendering features available.

Some differences can be handled using parameters supplied to an existing program. Others are more efficiently expressed by compiling a different variant of that program. For example, a renderer might choose different operations depending on whether a material uses certain expensive features.

This presents a familiar software engineering trade-off. A single program that handles every possible feature through conditional logic may perform unnecessary work or be difficult to optimise. Specialised versions can perform better during execution, but increase the number of programs the engine needs to prepare and maintain.

The distinction is important to the stutter problem. The work required to draw an object is not necessarily the same as the work required to prepare the program that will draw it.

## Why shipping compiled shaders is not always enough

A developer may have already compiled shader source code during a game's build. This does not guarantee that the customer's computer has every final representation required by its graphics hardware.

A build may contain an intermediate representation suitable for the graphics API. The graphics driver can then perform additional compilation or optimisation to obtain instructions appropriate to the particular GPU.

The driver also needs information about how the shaders will be used together. Modern graphics APIs expose much of that information through objects that represent a configured pipeline. Microsoft describes this approach in its Direct3D 12 pipeline state documentation. [^1]

A graphics pipeline state object, commonly called a PSO, includes more than shader bytecode. It can describe how vertex data is arranged, which rendering operations are enabled, how colour values are combined, how depth and stencil tests behave and what sorts of output targets will receive the result.

The precise combination depends on the rendering API and the type of pipeline. The useful point for a general reader is that preparing a vertex shader and a pixel shader independently does not necessarily prepare every combination in which a game will use them.

Older graphics APIs allowed applications to configure various aspects of this state separately and left more of the work of combining them to the driver. Modern explicit APIs provide greater control over preparation and submission, but the engine has to use that control effectively.

A game can consequently contain all the authored shader material it needs and still discover during execution that a particular pipeline has not been prepared.

## The problem of combinations

Suppose a renderer supports several material features, several kinds of lighting and more than one rendering pass. A material can be used on a static object or a moving character. A particular feature may require a different representation depending on the hardware or the selected quality settings.

These alternatives can multiply. Three independent switches have eight possible settings when every combination is permitted. A realistic renderer contains considerably more choices, although many potential combinations are invalid or irrelevant to a particular game.

Attempting to prepare everything indiscriminately is therefore not always a sensible solution. It can increase build times, downloads, memory usage and the amount of work undertaken when the player starts the game. Some prepared combinations might never be used.

The developer can reduce the problem by restricting unnecessary variations. A small visual difference may not justify creating a new compiled version. A feature intended for one particular kind of object need not be available to every material in the project. The engine can identify combinations that are impossible under the game's rendering configuration.

There is nevertheless a limit to how much variation can reasonably be removed. A game with extensive customisation, different graphics settings and a large number of distinct environments may have legitimate reasons for producing a considerable number of pipelines.

The engineering challenge is to identify the combinations that matter, arrange for their preparation before they are required and avoid undertaking so much preparation that the player encounters a different form of delay.

## Caching, precaching and their limitations

A pipeline cache can retain information that makes future pipeline creation less expensive. The Vulkan documentation includes an example in which cache data is preserved between application runs. [^2]

The practical benefit is that a later request may be able to use work already performed. A game that is restarted on the same machine can therefore behave differently from the first session.

This is not the same as guaranteeing that a player will never encounter a compilation delay. If the relevant pipeline has not previously been created, a cache obtained through previous play may contain no useful entry for it. A graphics driver update, game patch or incompatible device can also make previously cached data unsuitable for reuse.

A developer can collect information about the pipelines encountered during representative playthroughs. That information can be bundled into the game and used to prepare those pipelines earlier. The quality of the resulting collection depends on the activities covered by the playthroughs.

A rare weapon effect used against a particular opponent under one set of graphics settings might be missed by a collection obtained from the opening hours of a campaign. A user-generated object may introduce combinations the developer could not have captured in the same way.

Unreal Engine provides automatic PSO precaching as another means of identifying relevant pipelines and preparing them asynchronously. Its documentation also describes the use of bundled caches and tools for detecting missed or late preparations. [^3]

The two approaches are complementary. A record of known pipelines can cover work observed during testing. A system that identifies possible pipelines from the components and materials available to it can help cover additional circumstances.

Neither approach can make an expensive operation free. The work has to be performed somewhere, and the engine needs to arrange for it to finish before the pipeline is needed.

## Moving the interruption somewhere less harmful

There are several possible responses when the engine discovers that a rendering pipeline is not yet ready. It could wait until the pipeline has been created, which risks an interruption. It could use an appropriate fallback, which may produce a temporary visual difference. It could postpone the appearance of the object, which may be unacceptable when that object is important to the player's decisions.

The suitability of each response depends on the circumstances. The late appearance of a decorative object might be tolerable in some games. The late appearance of an opponent is a much more serious problem.

A loading screen can give the renderer an opportunity to undertake work without interrupting an active encounter. That opportunity has a cost. A lengthy initial preparation process can make the game difficult to approach, particularly for a person who has relatively little time available.

Preparing work during an earlier part of play can be useful when the game knows what the player is likely to encounter next. Background compilation needs a sensible share of processing resources. If it occupies too much CPU time, it may interfere with the activities the game is already trying to perform.

A practical system would associate preparation tasks with some account of their urgency. A pipeline needed for the next room should normally receive attention before one associated with an optional area that the player is unlikely to visit for several hours.

The engine may not always know which route the player intends to take. It can still use information about nearby environments, scheduled events and resources that have begun loading to make better decisions than simply waiting for every request to arrive.

This is one of the reasons that shader stutter is an architectural issue rather than merely a question of compiler speed.

## Why the PC is a complicated target

A console usually offers a relatively well-defined hardware target, even when several versions of the machine exist. A PC release may need to accommodate a much broader collection of graphics architectures, driver versions, processor capabilities, memory configurations and rendering settings.

A compilation process that appears inexpensive on a powerful development machine may have a different effect on a slower processor. A cache created for a particular graphics device may not be appropriate for another device. Some features may be available only through certain hardware and drivers.

The game must also operate under circumstances that are difficult to reproduce in a development environment. Other applications can consume resources. A player may have a different display configuration, or may have changed settings that were rarely exercised during development.

The important implication is that successful testing on one machine does not establish that a first playthrough will be smooth on every supported configuration.

A sensible test programme should distinguish first launches from later launches. It should include representative lower-powered machines, more than one graphics vendor where the supported audience warrants it, and configurations that use different rendering features.

This does not require testing every possible combination of settings and hardware. It does require identifying which combinations change the preparation process and ensuring that the testing provides useful coverage of them.

## A development worth watching in 2026

Microsoft's Advanced Shader Delivery is an attempt to move some of the device-specific preparation away from the player's first experience of the game. Microsoft reported the technology's initial deployment on supported handheld hardware in 2025 and its subsequent expansion to additional AMD devices in 2026. [^4]

The approach depends on support from the relevant parts of the distribution and graphics ecosystem. It is not simply a new switch that makes every existing game immune to compilation problems.

In November 2026, Microsoft announced support for Advanced Shader Delivery in Unreal Engine 5.8.4, describing the preparation of a State Object Database from a cooked game build. Its announcement also explained that the technology complements existing PSO caches and precaching rather than replacing them. [^5]

Epic's documentation describes supported Windows Direct3D 12 configurations and notes that machines without the necessary support continue to use the ordinary compilation path. At the time of writing, Epic Games Store support is described as planned for early 2027. [^6]

The distinction between available and planned support matters. A development team still needs a useful strategy for the machines and distribution routes that do not benefit from the new technology. A shader delivery system cannot account for every cause of stutter either.

Nevertheless, it is encouraging to see this particular problem being addressed at a level that includes distribution. Preparing suitable work before a player launches the game can be a much more attractive proposition than expecting every installation to repeat it at a sensitive moment.

## How to find out what caused the hitch

The first step is to reproduce an interruption under circumstances that are sufficiently well described. Record the build, graphics settings, device and driver, location and the activity immediately preceding the hitch. A recording of a frame-time trace can help identify the relevant interval.

A repeat of the same activity on the same installation provides another useful piece of information. If the hitch disappears, a preparation or loading operation that benefited from a cache may be involved. That is a hypothesis, not a diagnosis. Storage and resource caches can also make repeated traversal behave differently.

An engine trace can then examine whether pipeline creation coincided with the interruption, whether asynchronous work was still in progress, whether the main thread waited for a result and how the rendering and simulation workloads behaved during the interval.

A developer might find that the shader preparation completed earlier than expected and that a different operation was responsible. Large asset uploads, memory allocation, garbage collection and unexpected synchronisation are among the many things that can interrupt a frame. Fixing the shader cache would not resolve such a problem.

Unreal's PSO precaching documentation includes facilities for inspecting precache behaviour and distinguishing pipeline misses from other performance problems. [^3] These are useful tools for establishing a relationship between an observed symptom and the work the engine was performing.

Cold and warm cache tests should be clearly labelled. A test build that silently retains preparation data from an earlier version can conceal problems the customer will experience after installation. Any destructive cache reset should be confined to an appropriate test environment rather than presented as routine advice for players.

It is also useful to record the difference between an isolated hitch and a sustained increase in rendering cost. A scene that consistently requires twenty-five milliseconds of GPU work is a different problem from a scene that generally requires ten but occasionally takes eighty. They deserve different investigations.

## The cost of getting this wrong

A game's graphics may be one of the things that attracts a player to it. An occasional interruption can undermine their enjoyment of those graphics without making the underlying images any less impressive.

The challenge has less to do with increasing the theoretical capabilities of the GPU than with arranging the necessary preparation at sensible moments. Better diagnostics, better coverage of rendering configurations, disciplined management of material variants and sensible cooperation between engines, drivers and distribution platforms all have a part to play.

There is no universal technique that guarantees the absence of stutter. It is worth being suspicious of an explanation that attributes every visible interruption to shaders, just as it is worth being suspicious of a performance report that presents average frame rate as the entire experience.

The eventual measure of success is fairly ordinary. The player encounters an opponent they have not seen before. The material, lighting and effects appear as intended. They have enough time to react to the opponent, and the game continues to respond.

The technical work has become invisible. That is exactly where it belongs.

[^1]: Microsoft, [Managing Graphics Pipeline State in Direct3D 12](https://learn.microsoft.com/windows/win32/direct3d12/managing-graphics-pipeline-state-in-direct3d-12).
[^2]: Khronos Group, [Pipeline Management sample](https://docs.vulkan.org/samples/latest/samples/performance/pipeline_cache/README.html), Vulkan Documentation Project.
[^3]: Epic Games, [PSO Precaching for Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/pso-precaching-for-unreal-engine) and [Game engines and shader stuttering](https://www.unrealengine.com/tech-blog/game-engines-and-shader-stuttering-unreal-engines-solution-to-the-problem).
[^4]: Microsoft, [Expanding Advanced Shader Delivery Support](https://developer.microsoft.com/en-us/games/articles/2026/06/expanding-advanced-shader-delivery-support/), June 2026.
[^5]: Microsoft, [Advanced Shader Delivery support is available in Unreal Engine 5.8.4](https://developer.microsoft.com/en-us/games/articles/2026/11/advanced-shader-delivery-support-is-available-in-unreal-engine-5-8-4/), November 2026.
[^6]: Epic Games, [Generating a State Object Database for Advanced Shader Delivery](https://dev.epicgames.com/documentation/unreal-engine/generating-a-state-object-database-for-advanced-shader-delivery), documentation consulted December 2026. Store and device support may change.
