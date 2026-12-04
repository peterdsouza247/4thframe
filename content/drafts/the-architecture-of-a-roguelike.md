---
title: "The Architecture of a Roguelike"
slug: the-architecture-of-a-roguelike
type: "Long read"
description: "How roguelikes and roguelites use seeded randomness, level generation, constraints, progression and reproducible tests to create playable variation."
summary: "The engineering behind dungeons that can surprise the player without surprising their developer in quite the wrong way."
deck: "A random dungeon is easy to produce. A dungeon worth exploring is a rather different proposition."
category: "Games / Technology"
tags: ["Roguelikes", "Procedural generation", "Software engineering", "Randomness", "Game design"]
related: ["harrowick-making-darkness-a-game-mechanic", "harrowick-when-more-gameplay-makes-a-game-worse", "technically-sound-but-not-fun", "the-psychology-of-loot"]
cover_label: "GENERATION"
art: elden
---

A game that generates a new dungeon every time a player begins an adventure has a substantial advantage over a game that sends the player through the same arrangement of rooms. It can ask them to make decisions about a place they do not already know.

That is a rather different achievement from creating a large number of possible maps. An algorithm that places objects without regard for their relationships can produce extraordinary variety while creating remarkably few worthwhile adventures.

The early *Rogue* tradition, the platforming of *Spelunky* and the repeated combat encounters of *Hades* do not all use randomness for the same purpose. Their players encounter different kinds of uncertainty and retain different things from one attempt to another. The term roguelike has historically referred to a narrower set of conventions than the term is sometimes used for today. This essay considers the broader engineering problems shared by games with procedurally varied runs, including those more commonly called roguelites.

A useful design begins by considering which parts of an adventure should be familiar and which should remain uncertain. The architecture then has to produce that uncertainty within rules the player can learn.

[TOC]

## What does a seed actually preserve?

Most game systems that require randomness use a pseudorandom number generator. The generator maintains an internal state and produces a sequence of numbers according to an algorithm. Its initial state can be established from a value commonly called a seed.

If the same algorithm starts in the same state and receives the same sequence of requests, it can reproduce the corresponding sequence of results. Godot's RandomNumberGenerator documentation describes this property and distinguishes the initial seed from the generator's current state. [^1]

For a developer, this provides a useful means of reproducing a particular adventure. A bug report can identify a seed that produced an inaccessible staircase or an unfortunate arrangement of obstacles. The developer can start a test from the same circumstances instead of waiting for the problem to appear again.

There are important qualifications. The seed does not, on its own, preserve the map. If the algorithm changes, if the collection of room templates changes or if an extra random number is consumed before the map is constructed, the same seed may produce a different result.

The version of the generator and its relevant content are consequently part of the description of a reproducible adventure. A run record can include the build, generator version, difficulty configuration and initial seed, alongside the state and inputs needed to reproduce later events.

For a saved game, there may be good reasons to store the generated layout itself rather than rely entirely on reconstructing it from a seed after an update. The developer can then decide how old layouts should remain compatible with newer rules.

The important distinction is between a seed as a convenient description of an initial condition and a complete record of everything that occurred during a run.

## Different kinds of randomness should not interfere

Consider a small dungeon generator that chooses room shapes, places enemies, assigns rewards and selects decorative variations using a single random number generator.

A developer decides to add an extra variation to the colour of a decorative object. The additional request for a random number can shift every subsequent result. A seed that previously reproduced an interesting arrangement of enemies may now produce something entirely different.

There may be no problem with this if the game makes no promise about reproducibility across versions. It can nevertheless make testing and balancing more difficult than necessary.

An alternative is to derive several independent streams from the initial run seed. A layout stream can govern the arrangement of rooms. An encounter stream can govern enemy selection. A reward stream can govern items, and a presentation stream can govern details that do not affect gameplay.

The derivation must be specified and stable. A platform-dependent hash function or an iteration order that changes between executions may undermine the reproducibility the separation was intended to provide.

Separate streams do not make the entire run immutable. Changing a room template may still alter which encounter is suitable for that room. They reduce accidental coupling between decisions that have no legitimate reason to affect one another.

This is a particularly useful distinction when generating content in advance. A developer might want to add a new visual variation without changing an established collection of daily challenges. Keeping the two kinds of random choice separate makes that ambition considerably easier to achieve.

A test can generate a map with a fixed seed, consume several additional values from the presentation stream and verify that the resulting gameplay layout remains identical. It is a small test of an architectural boundary that will become increasingly valuable as the project grows.

## Start with what the player needs to do

A dungeon can be represented as a collection of connected areas. Before choosing the exact geometry of those areas, a generator can establish which relationships are important.

There must ordinarily be a starting location and an attainable exit or objective. Some challenges may need to appear in a recognisable sequence. Other locations may be optional, offering rewards in exchange for exploration or risk.

A graph is a useful representation of these relationships. Its nodes can describe rooms or regions, and its edges can describe the connections between them. The developer can construct a required route, add optional branches and identify places where particular challenges are appropriate.

A later stage can choose actual room shapes and connect them in the physical environment. This is where a good collection of authored templates can be particularly useful. The generator does not need to invent every interesting arrangement of platforms or obstacles from first principles.

The textbook *Procedural Content Generation in Games* describes a range of constructive approaches to dungeon and level generation, including methods based on room subdivision and templates. [^2] Its discussion of the original *Spelunky* illustrates a useful combination of a planned route and variation within rooms. [^3]

The general principle is worth adopting without assuming every procedural game should use the same layout algorithm. Establish the relationships that make an adventure possible before introducing variation that might undermine them.

A game built around exploring an irregular natural cave could choose a different representation from a game in which a sequence of distinct combat arenas is important. The representation should reflect the questions the player will need to answer while navigating it.

![An illustrative dungeon graph with a guaranteed start-to-exit route and optional branches for rewards and risk](../../assets/images/ff-dungeon-graph.svg "Fourth Frame / original explanatory diagram; hypothetical layout")

## The geometry has to support the route

A graph with a valid connection between two rooms does not establish that the player can actually travel between them. Their shapes might place the corresponding entrances on incompatible walls. A passage may be too narrow for the character, or a platform may be beyond the distance a character can jump.

A room template can include explicit information about its entrances, exits and other important properties. The generator can choose a template whose connections satisfy the requirements of the graph and whose internal geometry is appropriate for the intended character.

If rooms are assembled by searching for a valid combination of templates, the search needs a sensible limit. It is not useful to wait indefinitely for a combination that cannot exist. The generator can reject an impossible placement, reconsider an earlier choice or use a known valid arrangement when its permitted number of attempts has been exhausted.

There is a distinction between choosing from valid possibilities and generating arbitrary possibilities before checking them. Both approaches can be useful.

Constructing a valid result by design can reduce the number of failures that need to be considered. Generating candidates and evaluating them can be attractive when the requirements are more complex or when a developer wants to compare several interesting possibilities.

The evaluation must be sufficiently close to the actual game. A movement constraint based on the distance between two points may not account for obstacles, the direction from which a jump begins or the space needed to perform it.

Testing the layout with a simplified model of the player can help. The model should incorporate the movement capabilities and restrictions relevant to the task. If a character can change the terrain, use a particular object or move in an unusual way, the model may need to account for that too.

The more a generated level depends on sophisticated movement, the more important it becomes to establish the relationship between generation and gameplay rather than treating them as separate activities.

## A reachable exit is only the beginning

There are several kinds of validation a dungeon may require.

At the simplest level, a search such as breadth-first search can establish whether the exit is connected to the entrance in a graph whose edges are all traversable. That is a useful test of the structure, but it may be insufficient for a dungeon with locks, keys, irreversible drops or consumable resources.

Imagine a room containing a key that can only be reached by opening the door the key is meant to unlock. A graph that ignores the lock might still report that the dungeon is connected.

The validation can instead consider a state that contains both the player's location and the relevant items or capabilities they have obtained. It can explore transitions that are actually available under those conditions.

This may produce a much larger search space. The developer has to decide which variables matter and whether the search can safely abstract some details. If keys are consumed, the validation cannot simply assume that possession of a key permanently unlocks every compatible door.

Other games have different requirements. An escort game may need to establish that its protected companion or wagon can follow the necessary route, not merely that the player character can move through it. A platform game may require a model of jumping. A survival game may need to consider resources.

Harrowick offers a useful example of the design question. Its lantern wagon, fuel constraints and exploration create reasons for a route to be evaluated in relation to more than the rogue's ability to walk from one side of the map to the other. A hypothetical generator for such a game could check the wagon's route independently and examine whether opportunities to obtain necessary supplies occur under reasonable circumstances. This is a proposed validation approach, not a claim that such checks already exist in Harrowick.

A structural test can establish that an objective is possible under its model of the game. It cannot establish that a human will find the route fair, comprehensible or enjoyable. Those require additional evaluation.

## Designing the uncertainty

A game with completely fixed encounters lets the player learn where everything is. A game with entirely unpredictable encounters may prevent the player from developing a useful understanding of what to expect.

The more interesting space lies between these possibilities. A player can learn the properties of enemies, the kinds of room likely to contain danger and the value of different resources while remaining uncertain about the precise combination they will encounter next.

*Spelunky* makes this particularly apparent through the interactions between traps, creatures, objects and the physical environment. Understanding the behaviour of a familiar element is valuable because the player can apply that knowledge to new arrangements.

An encounter generator can take advantage of this by choosing combinations according to the relationships between their parts. Several individually manageable enemies might produce a difficult encounter when their attacks interfere with the player's usual escape route. Another collection with a similar nominal difficulty might be much easier.

A useful encounter budget can provide a first approximation of the intended challenge. It might assign costs to enemies or environmental hazards and limit the total cost allowed in an area.

That should not be mistaken for a complete measure of difficulty. Position, timing, available resources and the player's current abilities can affect an encounter more substantially than the sum of its assigned costs.

A generator can incorporate constraints on those relationships. It may reserve appropriate space for movement, avoid certain combinations at the beginning of an adventure and provide some opportunities to recover after demanding encounters.

There should also be room for unusual arrangements that are still within the range of experiences the game intends to provide. A system that produces only encounters with identical pacing and difficulty may be technically consistent without providing much variety.

## Rewards and the shape of a run

Randomness can have a different role in a game's rewards from the role it has in its geography. A map might remain fixed while the equipment obtained within it changes. An encounter might present a familiar problem whose solution is affected by the abilities the player has acquired during this run.

*Hades* is a useful example of how the changing selection of boons can make familiar activities interesting in a new way. A player's decisions about available upgrades influence how they approach subsequent combat. Some of the appeal lies in adapting to the opportunities the run presents.

An equipment or upgrade generator can support this by ensuring that options are recognisably different and by providing enough information to evaluate them. A player who understands why an unfamiliar option may be useful has a reason to experiment.

There are also reasons to restrict certain possibilities. An item that requires a feature entirely absent from the player's current adventure may be a disappointing reward unless the game provides a reasonable opportunity to obtain the missing feature later.

The distribution of rewards should be considered over the course of the run. A collection of upgrades that all improve an already powerful ability can produce a different experience from one that encourages several approaches. The designer must decide whether either result belongs within the intended variety.

Deterministic sources of some rewards can coexist with uncertainty elsewhere. A reliable opportunity to recover or choose an essential upgrade may allow the game to be more adventurous in the combinations it produces at other points.

This balance matters because the player needs to distinguish the consequences of their decisions from the circumstances they happened to receive. An unpredictable adventure can still offer meaningful agency when players have useful ways to respond to its possibilities.

## What persists when a run ends?

A traditional roguelike may ask the player to begin a new character after a failed attempt. Many roguelites retain some form of progress between runs. The player can acquire knowledge in either case, while the software may also preserve unlocked content, resources or improvements.

It is useful to separate the state of the run from the state of the player profile. The run contains the current adventure, its generated map, resources, characters and the state needed to resume it. The profile contains the information intended to survive its conclusion.

The system that transfers progress from one to the other needs particular care. If a player completes an adventure and the application closes during the transfer, the game should not accidentally discard the promised reward or grant it repeatedly when the saved state is reopened.

An implementation might record a unique completed-run identifier and ensure that its associated profile update is applied only once. The details depend on the persistence mechanism, but the underlying requirement is clear.

The distinction also affects balancing. A player with a large collection of permanent upgrades may experience a different game from a newcomer. The generator and encounter systems should be evaluated against both circumstances when the differences are important to the design.

There is a design choice here rather than an obligation to provide permanent statistical improvements. A game may prefer to unlock alternative approaches or rely on what the player learns. Permanent progress is one way of giving a failed run some continuing significance. It is not the only one.

## Test more adventures than anybody can play

Procedural generation offers a particularly attractive opportunity for automated testing. A developer can construct many adventures, evaluate their important properties and retain the seed and configuration of any result that violates the rules.

A test programme might examine whether the required route exists, whether unique objectives occur exactly once, whether entrances are usable and whether important resources appear under the intended conditions. It can also check that the number of attempts needed to generate a level remains within acceptable limits.

The results should distinguish structural failures from statistical observations. An unreachable exit is a defect under the usual rules of a dungeon game. A rare arrangement of rewards may be entirely intentional. A distribution of extremely long routes might suggest a problem with the design without proving that every long route is defective.

Testing a large collection of seeds does not prove the correctness of every possible seed. The developer can combine sampled tests with specific boundary cases and checks of the invariants the construction algorithm is intended to preserve.

Reproducibility is particularly valuable when a player reports an unfortunate adventure. A bug report can record the seed, generator version, difficulty and relevant progress. The developer can retain that combination as a regression test after correcting the cause.

There is also a useful performance measure. Record how long generation takes, how often a candidate is rejected and which constraints are responsible for repeated failures. A system that generally produces a map quickly but occasionally spends a very long time searching for a valid arrangement may cause problems at the beginning of a run.

The tests can provide considerable confidence about the structural quality of the generated content. The question of whether the resulting adventures offer interesting decisions still requires playtesting. A designer should examine the alternatives players encounter, the decisions they make and whether different runs feel meaningfully different.

## A useful dungeon is a designed possibility

Procedural generation does not remove the need to design a level. It changes the form in which much of that design is expressed.

Some of the design appears in templates, some in relationships between rooms, some in the restrictions on possible encounters and some in the information available to the player. The generator assembles those decisions into a particular adventure.

The most useful question is what that adventure asks of the player. Can they learn something about the world, recognise an opportunity, decide whether a risk is worthwhile and adapt when a familiar situation turns out differently from the previous run?

If the generated variety gives them reasons to do those things, the architecture has accomplished something considerably more interesting than producing a large collection of unique maps.

The dungeon is worth exploring because its possibilities are meaningful. The developer has simply chosen not to decide in advance which particular possibilities the player will encounter.

[^1]: Godot Engine, [RandomNumberGenerator documentation](https://docs.godotengine.org/en/stable/classes/class_randomnumbergenerator.html). The documentation cautions that implementation details can change.
[^2]: Noor Shaker, Julian Togelius and Mark J. Nelson, eds. (2016), [Procedural Content Generation in Games: A Textbook and an Overview of Current Research](https://link.springer.com/book/10.1007/978-3-319-42716-4).
[^3]: Noor Shaker, Antonios Liapis, Julian Togelius, Ricardo Lopes and Rafael Bidarra, [Constructive generation methods for dungeons and levels](https://antoniosliapis.com/articles/pcgbook_dungeons.php), chapter 3 of Procedural Content Generation in Games.
