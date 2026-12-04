---
title: "The Most Expensive Bugs Are the Ones Nobody Can Reproduce"
slug: "the-most-expensive-bugs-are-the-ones-nobody-can-reproduce"
type: "Long read"
description: "A software engineer’s examination of intermittent GTA VI defects, concurrency, state capture, deterministic replay and practical debugging strategies."
summary: "A software engineer’s examination of intermittent GTA VI defects, concurrency, state capture, deterministic replay and practical debugging strategies."
deck: "The most valuable thing a bug report can provide is the history that produced the bug."
category: "Games / Development"
tags: ["GTA VI","Rockstar Games","Debugging","Software engineering","Quality assurance","Telemetry"]
related: ["the-combinatorial-nightmare-of-open-world-quality-assurance","how-do-you-test-a-game-like-gta-vi","the-death-of-the-finished-game"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

There are few phrases in software development quite as reassuring to the person saying them and quite as irritating to everybody else as: it works on my machine.

The programmer may be telling the truth. The tester may also be telling the truth. Both may have used the same version of the software and followed what appears to be the same procedure. The interesting part of the investigation is finding out what the word *same* is concealing.

In an open-world game, a bug report may begin with something as simple as a character being unable to put their phone away. The problem is immediately comprehensible to the player. To the engineer, it could be a small mystery involving input, animation, character state and an event that arrived at a particularly inconvenient instant.

Rockstar's GTA VI title update of 30 November 2026 includes an assortment of corrections to player controls, phone interactions, character switching and the game's behaviour after resuming on Xbox. [^1] A patch note tells us what the studio says it corrected. It very seldom tells us which engineer found the cause or how much work the investigation required.

[TOC]

## A bug can be an argument about the order of events

Imagine a hypothetical game in which a character takes out a phone. An animation starts. Before it completes, the player initiates another action that is permitted to interrupt it. The phone interaction releases its claim on the controls. A moment later, a delayed notification from the original animation arrives and reacquires that claim.

The result is a character who may look perfectly ordinary while the game believes they are still doing something else.

This scenario is not a proposed diagnosis of a GTA VI defect. It is an illustration of a recurring software problem. The operation that was valid when it began may no longer be valid when it finishes. Even a single-threaded engine can experience similar difficulties when asynchronous events arrive in an unexpected order across frames.

A programmer could give each interaction an identity and require a delayed completion event to match the interaction that remains active. They could centralise the ownership of the controls or define explicit cancellation rules. The appropriate design depends on the engine. What matters is that the software has an intelligible answer to the question of whether an old operation is still entitled to change current state.

If the defect only occurs during a narrow interval, repeating the visible actions may not recreate it. Instrumentation that exposes the actual event sequence becomes considerably more useful than asking the tester to try putting the phone away fifty more times.

## A saved game is not necessarily a recording

A save file generally preserves information required to reconstruct a valid experience. It need not contain every pending event, temporary object, thread state or intermediate calculation that existed when it was produced. That is sensible for a commercial product: the user is trying to continue an adventure, not perform an archaeological investigation of the program.

A debugging snapshot has a different purpose. It might record the active interaction, simulation tick, recent inputs, relevant entity identifiers, current objectives, asynchronous operations and the version of the data being used. The appropriate information depends on the defect being investigated.

A short rolling buffer of important events can help explain what happened immediately before a problem. When an invariant fails, the engine can preserve the buffer together with diagnostic state. The investigator now has more than a screenshot of a character standing in the wrong place.

There are costs. Recording everything may affect performance, exhaust storage or change the timing of the very issue under investigation. Diagnostic tools need a budget and a policy for what they collect. Production reporting must also avoid unnecessary personal information and respect applicable consent and retention requirements. An efficient internal test recording is not a reason to collect every player's activity indefinitely.

## The attraction of going backwards

Ordinary debugging tools can stop a program at a useful moment. They are less helpful when the important moment occurred three seconds earlier and the software has already destroyed the evidence.

At GDC 2013, 2K Marin's Mark Wesley presented an approach based on rewindable in-game replay, including the storage and compression of recorded information for debugging. [^2] Microsoft's WinDbg time travel debugging documentation provides an analogous example from general software engineering: recording an execution makes it possible to revisit the sequence rather than depend entirely on another successful reproduction. [^3]

A game may also employ deterministic replay, in which a known initial state and a record of inputs are used to reconstruct events. Replaying player input alone is not sufficient if the result also depends on uncontrolled random values, external events, platform differences or nondeterministic ordering. A team must establish which aspects can be reconstructed reliably, and capture additional information where necessary.

Replaying a recording and re-executing the simulation are different operations. One may reproduce what was observed, while the other attempts to generate it again. Each can be valuable. Neither is a magic button that makes every defect intelligible.

## Make the report useful to the next person

A good report establishes the version, platform, relevant configuration, observed result and expected result. It includes reproduction steps when known, a description of how often the problem occurs and appropriate supporting evidence. An issue that occurs once in twenty attempts is not made more respectable by pretending it occurs every time.

Separate an observation from an explanation. A character becoming stuck after a switch is evidence of a symptom. Claiming that the switch manager contains a race condition requires another kind of evidence. This distinction helps the report reach the correct team without prematurely narrowing the investigation.

Once the engineer has found a cause, the fix needs a test that reproduces the important circumstance. For the hypothetical phone example, that could mean deliberately interrupting the interaction and delivering its old completion event afterwards. Merely testing that the phone opens and closes is unlikely to prevent the same regression.

Where the problem cannot yet be reproduced, an engineering team can introduce targeted logging, investigate related reports and establish a reasonable risk decision rather than declare it imaginary. Some intermittent symptoms may be relatively harmless. Others could threaten a person's entire saved adventure. Severity should reflect the consequences, not merely the ease of reproducing them.

## Invest in knowing what happened

A small team does not need a full industrial replay system on its first day. It can begin with meaningful event logs, stable identifiers, a build identifier in diagnostic output, controlled random seeds where suitable and a way to preserve a relevant state when an important rule fails. Each addition should earn its place by making an investigation easier.

The cost of an intermittent defect is not just the time spent changing a line of code. It is the time spent determining which line deserves changing, the interruption to other work and the risk that a superficially plausible correction conceals the actual problem. Sometimes a defect is expensive because the developer knows very little about it.

A team that records enough useful information to reconstruct a failure has acquired something more valuable than a quick fix. It has reduced the cost of understanding its own software.

[^1]: Rockstar Games Support, [Title Update 930.087.001](https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s), 30 November 2026.
[^2]: Mark Wesley, 2K Marin, [Implementing a Rewindable Instant Replay System for Temporal Debugging](https://www.gdcvault.com/play/1018138/Implementing-a-Rewindable-Instant-Replay), GDC 2013 session description.
[^3]: Microsoft, [Time Travel Debugging: Record a trace](https://learn.microsoft.com/en-gb/windows-hardware/drivers/debuggercmds/time-travel-debugging-record) and [Replay a trace](https://learn.microsoft.com/en-gb/windows-hardware/drivers/debuggercmds/time-travel-debugging-replay), WinDbg documentation.
