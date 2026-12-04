---
title: "The Hidden Complexity of a Save Game"
slug: the-hidden-complexity-of-a-save-game
type: "Long read"
description: "Why saving a game involves persistent identity, consistent snapshots, versioned data, crash recovery, cloud conflicts and compatibility across years of updates."
summary: "The engineering behind a button that promises to preserve hours of somebody's life."
deck: "A save is not simply a file containing the world. It is a promise that the world can be reconstructed."
category: "Games / Technology"
tags: ["Software engineering", "Save games", "Persistence", "Game development", "Testing"]
related: ["the-engineering-of-a-living-world", "the-architecture-of-a-roguelike", "do-we-actually-own-our-video-games", "why-we-keep-starting-games-we-never-finish"]
cover_label: "PERSISTENCE"
art: mass
---

A player has spent an evening completing an expedition. They have acquired a piece of equipment, lost another, spoken to several characters and made a decision about the next part of the adventure. Before switching off the machine, they choose to save.

It is a reassuringly ordinary action. A small message appears, the player puts down the controller and the game becomes something they can return to another day. There is very little reason for them to consider what the software has undertaken to make that possible.

Several months later, the circumstances may be rather different. The game has been updated, an old item has been redesigned and the machine on which the adventure began has been replaced. The player still expects to find the same character in the same circumstances, with an intelligible account of everything that happened.

The expectation is reasonable. Fulfilling it is one of the more interesting problems in game development, because it involves preserving the meaning of data rather than merely preserving the data itself.

[TOC]

## What belongs in the save?

Consider a hypothetical role-playing game. Its current state includes a character's position, equipment, health, the people they have met, the quests they have accepted and the places they have changed.

The computer may also contain thousands of other values associated with presenting those circumstances. A renderer maintains graphics resources. An animation system records the current position of a character's limbs. A navigation system retains information about a route. Several systems may have temporary references to the same objects.

A save game need not retain every one of these values. Some are meaningful facts about the adventure; others are temporary means of producing its current presentation.

The distinction matters. A sword that has been given to another character must not return to the player's inventory simply because a scene has been reloaded. The particular memory address occupied by that sword on the previous machine is unlikely to be worth preserving.

The developer can define a persistent representation that describes the things the game promises to remember. An item record might contain an identifier, its type, its owner and any attributes that were deliberately altered during the adventure. Other systems can reconstruct the appropriate model, animation and interface when the item becomes relevant again.

Godot's documentation presents an introductory approach in which objects designated for persistence supply the data necessary to restore themselves. [^1] Unreal Engine similarly exposes facilities for defining save-game data and loading it into a game. [^2] These facilities provide a mechanism, not a complete policy for deciding which facts matter.

A project needs to establish that policy before its world becomes too complicated to reason about. An object that never needed to survive a transition during development can become extremely important once the player is permitted to save in circumstances where it exists.

## Identity survives the object

An RPG might represent a merchant as an object in a loaded town. When the player leaves the town, the object can be removed from memory. When they return, the engine creates a new object to represent the merchant.

To the player these are encounters with the same person. To the program they may involve entirely different objects.

Persistent identifiers help maintain that relationship. The merchant's record can be associated with an identifier that remains stable across scene loads. An item borrowed from the merchant, a promise made to them and an outstanding conversation can refer to that identifier rather than to a temporary object in memory.

This is familiar territory for developers who have worked with databases. A persistent identity gives different records a way of referring to the same thing without requiring it to be present in memory at the time.

There are pitfalls when identifiers are derived from circumstances that can change. A reference based on the position of a character in a list might point to a different person after the list is rearranged. A reference based on an editable file name may cease to work after an innocent change to the organisation of the project.

Stable identifiers also help with missing content. Suppose an update removes an old equipment definition. The game should have a deliberate policy for what happens when it encounters a save containing an instance of that equipment. It might substitute a compatible item, retain a legacy definition or explain that the save requires content no longer installed.

Silently creating an unrelated object because its identifier happens to match an old number is a considerably less attractive outcome.

The earlier essay on living worlds examines the responsibilities of authoritative state. Save games extend those responsibilities across time. A fact that belongs to one part of the game at present should still have a recognisable owner when the adventure is restored.

## A world captured at the right instant

An autosave might be initiated while several activities are taking place. The player picks up an item, an enemy is defeated and a quest receives information about the encounter.

If the save records the inventory before the item is removed from the ground but records the ground afterwards, the item may disappear from the restored adventure. If the order is reversed, it may be duplicated.

Neither subsystem necessarily contains a defect when examined independently. The problem lies in the relationship between the moments at which their states were captured.

A useful snapshot represents a consistent logical point in the simulation. The game can arrange for important changes to be completed before collecting the relevant state. It can then pass an immutable representation to a background task for serialisation and storage.

For a small game, taking a snapshot at an appropriate boundary in the game loop may be sufficient. A more complicated simulation could require a versioned state representation or a more explicit arrangement for coordinating transactions.

Saving asynchronously does not remove the requirement for consistency. A background thread reading live mutable objects while the simulation continues might produce an equally inconsistent result. Unreal's documentation recommends asynchronous saving for larger amounts of data or saving during active play, but the game's responsibility for the data being saved remains. [^2]

There is also an ordering problem when several autosaves are initiated close together. An older save operation might finish after a newer one. Without an appropriate policy, the older operation could replace more recent progress.

A single ordered writer, explicit revision identifiers or a suitable transaction mechanism can address this problem. The principle is that a successful operation must not quietly move the player's adventure backwards.

## Making a save survive an interruption

Writing a new save directly over the only existing copy is a rather dangerous way to preserve progress. The application could close while the write is in progress. The device could run out of storage, or the operating system might terminate the process.

A common design for file-based saves is to construct a candidate file separately from the current save. After writing and validating the candidate, the application commits it using a platform-appropriate replacement operation. It can retain a previously valid generation to provide a further recovery option.

![A conceptual save transaction from consistent snapshot to candidate write, validation and replacement of the active save](../../assets/images/ff-save-transaction.svg "Fourth Frame / original explanatory diagram")

The details depend on the storage system. Replacing a file atomically means that observers should not see a partially performed replacement under the guarantees of the relevant operation. It does not automatically mean that the replacement and every relevant piece of data will survive a sudden loss of power.

Durability requires attention to buffering, flush operations and the guarantees of the underlying file system and device. On some systems, a directory update also needs to be made durable. On others, an application works through an abstraction that provides different guarantees.

SQLite's explanation of atomic commit is an excellent illustration of the amount of work required to preserve consistency across failures. [^3] Its rollback-journal mechanism, ordering of writes and assumptions about storage make a useful case study even for a game that does not use SQLite. A transaction facility can provide substantial help, but its guarantees still depend on its configuration and environment.

A sensible save system should be explicit about when it considers progress successfully saved. A message appearing before the necessary operation completes is a promise the software may be unable to keep.

There should also be an understandable response to failure. A full disk should not result in a cheerful confirmation that the adventure has been saved. The game should preserve the existing valid data, communicate the problem and give the player an opportunity to respond.

## Valid data can still describe an impossible adventure

A file can be perfectly readable while its contents make little sense.

Imagine a save containing a character whose health is negative, an equipped item that does not exist and an active quest whose essential participant was removed during an earlier event. The format may be valid JSON, and the data may have been written without interruption. The adventure may still be impossible to restore correctly.

There are several layers of validation worth distinguishing. A format check can establish whether the file is structurally readable. A schema check can establish whether the expected fields have appropriate representations. Domain validation can examine relationships between those fields.

The latter is particularly important in a game because several pieces of state may describe consequences of the same action. A unique item should not be assigned to two owners. A defeated character should not be scheduled to take part in a mandatory encounter unless the narrative explicitly permits it.

Checksums can help detect certain unintended changes to stored bytes. They do not establish that the original data described a coherent adventure. Nor does an ordinary checksum provide reliable protection against deliberate modification.

The loader can examine the version, lengths and important relationships before replacing the currently active world. Files obtained from another machine or through a modding community should not be assumed to be trustworthy merely because they have a familiar extension. Parsing should impose sensible limits and avoid executing arbitrary content.

A good recovery policy distinguishes a damaged candidate from an older valid generation. It should give the player useful information about which progress can be recovered rather than automatically replacing everything with a new game.

This is one of the reasons to test recovery separately from ordinary saving. A perfectly functioning save operation tells us relatively little about what happens when the next one fails.

## Updates change what the numbers mean

Suppose the first version of a hypothetical RPG stores a character's health as a single number. In a later version, the developers introduce a distinction between permanent maximum health and temporary injuries.

The old field is no longer a complete description of the state the new game requires. The developer needs to decide how an earlier character should be interpreted under the new rules.

A save format can contain an explicit schema version. The loader recognises the version, reads the appropriate representation and transforms it into the current one according to documented rules.

A series of relatively small migration functions may be easier to test than a collection of special conditions spread throughout the game. Each transformation can have a recognisable input and output. Older examples can be retained as fixtures, providing evidence that the migration still works after subsequent changes.

It is useful to distinguish a migration that changes representation from one that changes gameplay. Renaming a field may preserve its meaning exactly. Altering the way equipment contributes to a character's abilities may require a more substantial decision about the experience promised to returning players.

The latter can be unavoidable. Balance changes and content updates are legitimate parts of development. Players should nevertheless be able to understand what has happened, particularly when an update affects an important part of a character they have spent considerable time developing.

Compatibility also has a direction. A new version may be able to read an old save without an older version being able to read one created by the new game. Attempting to load a future format with an older executable should produce an appropriate response rather than a misleading interpretation of its contents.

A backup made before migration is especially useful because a mistaken transformation may be difficult to reverse once the original representation has been discarded.

## A seed is not the entire adventure

Procedurally generated games have another interesting persistence problem. A seed may describe the starting condition of a run, but it does not necessarily describe what the player has done during it.

The architecture of a roguelike may use separate random streams for geography, encounters and rewards. A saved run needs to retain the relevant state of those streams or an equivalent means of reconstructing subsequent choices. It also needs the results of decisions that are not recoverable from the initial seed.

If the algorithm or content changes between versions, generating the map again from the old seed might produce a different adventure. The player could return to a room that no longer contains an object they previously obtained, or find that the route they had intended to follow no longer exists.

One approach is to persist the generated layout, the version of its rules and the important changes made to it. Another is to keep compatible generation logic available for older runs where this is practical.

The developer needs to decide which promises are appropriate. A daily challenge may be tied to a particular build and a specified seed. A long-running single-player world may deserve stronger continuity across changes to generation.

Profile progression introduces a further distinction. The resources accumulated between runs and the state of the current run may have different lifetimes. Transferring a reward from one to the other is an operation that needs to survive interruption without losing or repeatedly granting the same reward.

A durable completed-run identifier and an idempotent update can be valuable here. If the same completion is processed again, the profile should recognise that it has already been recorded.

These issues are relatively modest when considered at the beginning of a project. Retrofitting them after several versions of incompatible saves have been distributed can be considerably more expensive.

## Cloud synchronisation is not the same as backup

A player starts an adventure on a desktop computer and continues it on a portable device. Both devices can hold valid save data. They can also hold different histories of the same adventure.

If the desktop is used offline while the portable device makes progress independently, there may be no single version that contains everything the player wants to preserve. Selecting the file with the newest modification time may discard the history they actually regard as important.

Steam's support documentation describes the conflict prompt that appears when local and cloud files differ and advises players to consider the circumstances of their recent play. [^4] The existence of the prompt reflects a genuine limitation of automatic synchronisation.

A simple save format may be appropriately treated as one indivisible snapshot. Allowing the player to inspect the date, location, character and approximate progress of each version can help them choose. Retaining both copies before resolving the conflict can provide an opportunity to recover from an unfortunate decision.

Automatically merging game histories is much more difficult. Adding the contents of two inventories might duplicate items obtained before the histories diverged. Combining mutually exclusive narrative outcomes could leave the game in circumstances that were never intended to coexist.

Some data is more amenable to merging than others. Independent cosmetic settings may be relatively straightforward. A collection of unique completed tasks may be mergeable under carefully defined rules. The authoritative state of an entire narrative adventure is a different proposition.

The design should also account for unavailable services. An optional cloud feature should not prevent a fundamentally local game from saving merely because the connection has failed. If online progression is authoritative, the software needs to communicate the limitations of offline operation rather than pretend that the two arrangements are equivalent.

Synchronisation provides convenience and sometimes redundancy. It should not be regarded as a complete substitute for a recovery strategy.

## Tests should deliberately break things

A good save system is worth testing under conditions that would be rather unpleasant to encounter as a player.

A round-trip test constructs a known world, saves it and restores it. The resulting state can be compared with the original according to the game's definition of equivalence. Some temporary presentation values may legitimately differ; the important facts should not.

Migration tests can retain representative files from previous releases. They should include unusual combinations of equipment, choices and progression rather than only a character created at the beginning of the game.

Failure-injection tests can interrupt a save at several stages. The system should recover an appropriate valid generation after each simulated interruption. The tests can also examine disk exhaustion, invalid data and the failure of an optional cloud operation.

The useful lesson of SQLite's crash-testing approach is that the behaviour under failure should be examined deliberately, rather than inferred from the behaviour under favourable conditions. [^3]

There is also value in testing the circumstances in which the player is allowed to save. A game that permits saving during a complicated encounter needs to restore enough information to resume that encounter coherently. A game that only saves at recognised checkpoints can reduce some complexity, but should make the boundary clear.

A mobile game deserves particular attention because the operating system can interrupt its activities without allowing the player to complete a conventional exit procedure. Persistent progress should not rely on an assumption that a particular final callback will always occur.

These tests may seem less exciting than constructing another enemy or writing another conversation. They protect the player's ability to experience the things the team has already built.

## The most important file in the game

There are files in a game that can be replaced by reinstalling it. A damaged texture, a missing sound or an outdated executable may be inconvenient, but the original material can often be obtained again.

A save can contain something that cannot be acquired from the developer. It contains the particular history the player has created through their use of the game.

That is why the appearance of a confirmation saying that progress has been saved carries such significance. The player is being told that the history they have just made will be available when they return.

The engineering may involve stable identifiers, carefully defined state, versioned schemas, transactions, backups and deliberately unpleasant tests. The player need not know about any of these arrangements.

They should simply be able to put the game down, attend to the rest of their life and return to an adventure that remembers them.

[^1]: Godot Engine, [Saving games](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html), introductory persistent-object serialisation example.
[^2]: Epic Games, [Saving and Loading Your Game in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/saving-and-loading-your-game-in-unreal-engine), save-game classes and asynchronous saving.
[^3]: SQLite, [Atomic Commit In SQLite](https://sqlite.org/atomiccommit.html), including durability assumptions and crash testing; and [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html).
[^4]: Valve, [Steam Cloud support](https://help.steampowered.com/en/faqs/view/68D2-35AB-09A9-7678), including local and remote file conflicts.
