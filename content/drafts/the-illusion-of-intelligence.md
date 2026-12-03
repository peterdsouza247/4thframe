---
title: "The Illusion of Intelligence"
slug: the-illusion-of-intelligence
type: "Long read"
description: "How game AI creates believable opponents through perception, state machines, behaviour trees, planning, navigation and the design of readable encounters."
summary: "Why enemies that appear clever are often the product of carefully chosen rules and surprisingly modest algorithms."
deck: "An opponent does not need to think like a person to make us think about our next move."
category: "Games / Technology"
tags: ["Artificial intelligence", "Game design", "Software engineering", "Enemy design"]
related: ["halo-starting-over", "harrowick-when-enemy-telegraphs-become-visual-noise", "the-anatomy-of-perfect-combat", "ai-can-build-a-game-can-it-make-one-fun"]
cover_label: "GAME AI"
art: halo
---

An enemy in *Halo: Combat Evolved* is surprisingly capable of changing the character of a fight simply by reacting to what has happened around it. A group of Grunts accompanied by an Elite presents a different problem from the same group once its leader is gone. The player has an immediate reason to pay attention to relationships between opponents rather than simply to the quantity of health remaining on the screen.

In a different sort of game, an opponent might investigate a sound, search the wrong room and eventually abandon the search. The fact that it has failed to find the player may be a particularly convincing demonstration of its intelligence. It appears to have formed a reasonable belief about something it does not know.

Neither example requires an opponent with a human understanding of its circumstances. The developer has to provide enough machinery for characters to receive information, decide what to do and perform an action. The level and encounter designers have to give those actions an interesting purpose. The presentation then has to allow the player to recognise enough of the process to respond.

This is what makes traditional game AI such an interesting branch of software engineering. Its success is partly a property of the algorithm, partly a property of the world in which the algorithm operates and partly a property of the person watching the result.

[TOC]

## What does the enemy actually know?

A useful place to begin is the distinction between the state of the game and the information available to an individual character.

The game engine usually knows the position of every relevant object. A guard need not be given access to that information when deciding whether to search for a player. The perception system can provide a more limited account of the environment based on the guard's location, the direction it faces, obstructions and events such as a nearby sound.

A simple visual perception test might first check whether an object is within range and within the character's field of view. A collision query can then establish whether an obstacle prevents a line of sight. The details matter: a test towards a single point may not be sufficient when an object is partly obscured, and performing expensive queries against every object on every update is unlikely to be practical.

The result need not immediately become a command to attack. It can become an observation in the character's memory. The observation could include a target identifier, an approximate location, the time of the observation and a confidence value. Later observations can update that record.

This lets the character behave differently when it has direct evidence and when it is acting on old information. A guard may move towards the last known location of the player, inspect nearby places and eventually conclude that the search is no longer worthwhile.

Epic's AI Perception documentation describes a system that collects sensory events and exposes them to other parts of the AI framework. [^1] The principle is useful regardless of engine. Perception is a source of evidence; the decision about what that evidence means belongs elsewhere.

If a guard is allowed to read the actual position of a hidden player, it can find them with impressive efficiency. The resulting encounter may be considerably less interesting. The ability to form an inaccurate belief is often essential to the experience of outwitting an opponent.

## A state machine is a good beginning

For an enemy with a modest set of behaviours, a finite-state machine can be an effective design. At any particular moment it is patrolling, investigating, pursuing, attacking or recovering. Conditions determine when it changes from one state to another.

Imagine a guard whose patrol is interrupted when a sound is heard. The guard investigates the reported position. If it sees the player, it pursues. Once within attack range it attacks, subject to the rules of the combat system. If it loses sight of the player it can search the last known location before returning to patrol.

![A guard's perception, memory, decision, movement and feedback connected in a decision cycle](../../assets/images/ff-ai-decision-cycle.svg "Fourth Frame / original explanatory diagram")

The implementation is fairly easy to follow because the developer can examine the current state and the event that caused it to change. The design can also give an animator useful information about the character's intended behaviour.

Problems appear when the character needs to react to many circumstances. Suppose the guard can be injured, hear a sound during combat, encounter an ally in need of help, become frightened and run out of ammunition. Each new circumstance may require transitions from several existing states. It becomes increasingly difficult to establish which condition has priority.

One approach is to divide the state machine into smaller responsibilities. A high-level system chooses an intention such as combat or investigation. A lower-level system handles the phases of an attack, including preparation and recovery. Movement may have a separate representation of whether a route is being followed or has failed.

These systems still need clear boundaries. A high-level intention to run away should not silently bypass the recovery rules of an attack unless the game deliberately allows it. An intention is a request to another part of the game, not permission to ignore every other rule.

A small state machine is often preferable to a more fashionable architecture when the character's requirements are simple. The important question is whether the implementation remains comprehensible as those requirements change.

## Behaviour trees and priorities

A behaviour tree organises decisions as a hierarchy of tasks and conditions. A selector can examine alternatives in order of priority, while a sequence requires a series of steps to succeed. Individual tasks may complete immediately, fail or remain active over several updates.

A possible guard tree might first consider an urgent need to escape danger. If that does not apply, it can consider whether there is an appropriate target to fight. If there is no visible target, it can investigate recent evidence. Finally it can resume its ordinary routine.

The combat branch might check that a target is available, select a suitable position and request an attack. The investigation branch might move to a remembered location and inspect several possible hiding places. The patrol branch can continue when none of the more urgent alternatives applies.

The attractive property of this arrangement is that a developer can often change the priorities of a branch without adding transitions between every pair of actions. Reusable subtrees can also allow several types of character to share common actions while arranging them differently.

Epic's implementation of behaviour trees uses a blackboard to store relevant variables and makes use of events to avoid unnecessarily repeating decisions. [^2] A blackboard might contain a current target, a remembered position, a requested destination and the result of a recent environmental query.

The separation helps with debugging. A developer can inspect whether the character selected the wrong branch because its priorities were inappropriate or because the information in the blackboard was wrong.

Behaviour trees are not a guarantee of good structure. A large tree with numerous exceptions and conditions can become as difficult to understand as a poorly maintained state machine. A task that remains active must be able to respond appropriately when a higher-priority branch interrupts it. Reservations, movement requests and animations may need to be cancelled.

It is particularly important that a task should report failure when it cannot proceed. A character that waits indefinitely for a destination it can never reach is not demonstrating admirable determination. It is waiting for a software event that will not occur.

## Utility systems and competing intentions

A priority order can be too rigid when several reasonable actions compete with one another. A wounded opponent might prefer to retreat when far from an ally but decide to remain if it is already in an exceptionally strong position.

A utility system assigns scores to candidate actions according to the current circumstances. The scores describe how appropriate the actions are according to rules chosen by the designers. The highest eligible score, or a controlled choice among sufficiently promising scores, can determine what the character does.

Consider a deliberately simplified example. A retreat action might receive a score based on injury, the proximity of danger and the availability of a safe destination. An attack action might consider distance, ammunition, exposure and the opportunity to help an ally. An action that is physically impossible should be excluded rather than merely assigned a small positive score.

These are illustrative considerations, not a formula taken from a commercial game. The challenge is to choose useful relationships between the inputs and the resulting scores. The difference between one health point and two health points need not have the same significance as the difference between eighty and eighty-one.

Another issue is stability. If an enemy reassesses its intentions constantly, tiny changes in the circumstances may cause it to alternate between two actions. A commitment period, a cost for changing intention or a threshold for replacing the current action can prevent this. An urgent event may still need to override those protections.

Debugging tools should display both the chosen action and the scores of plausible alternatives. That makes it possible to discover why a character repeatedly chose an apparently foolish action. Perhaps a particular input was measured on an inappropriate scale. Perhaps an unavailable destination was treated as an attractive one.

Utility systems are useful when designers need to express preferences instead of a single absolute priority. They do not remove the need for designers to decide what the character values.

## Planning a sequence of actions

Some decisions require more than selecting an immediately available action. A character might need to reach a safe position, obtain a useful object or change the circumstances before its preferred action is possible.

Goal-oriented action planning represents actions in terms of their conditions, effects and costs. A planner attempts to construct a sequence that produces a desired state. It can compare different routes through the possible actions rather than requiring the developer to explicitly prescribe every sequence.

Imagine an opponent whose goal is to attack from a defensible position. It might know of two locations it could use. One is immediately accessible but provides little protection. The other requires moving around an obstacle. A planning system could consider the actions that lead to either location and their respective costs.

Jeff Orkin's 2006 GDC presentation on *F.E.A.R.* describes an architecture in which a small finite-state machine executes actions while a planner searches for appropriate sequences. The use of A* extended beyond navigation to the selection of actions. [^3]

The attraction of this approach is the possibility of combining a set of reusable actions in circumstances the designer did not enumerate individually. It also requires careful engineering. The planner's representation must contain enough information to distinguish useful states. Its actions must describe effects accurately, and a plan may need to be reconsidered when the world changes.

A plan that was reasonable at the moment it was constructed can become impossible when another character occupies the destination. The execution system needs to recognise that failure and report it. Replanning should not become an expensive operation undertaken by every character on every frame.

The visible impression of tactics in a game such as *F.E.A.R.* also owes much to the availability of useful actions and the arrangement of its environments. A planner cannot make an opponent use an interesting alternative if the level contains no appropriate place to perform it.

## Getting there is another problem

An AI that has chosen to investigate a location still needs to reach it. Navigation is closely related to decision-making but has a different responsibility.

A navigation mesh represents regions through which a character can move. A pathfinding system can search connections between regions to identify a route. A* uses accumulated cost and an estimate of the remaining cost to prioritise the search. With appropriate assumptions about the graph and heuristic, it can find a lowest-cost path.

The cheapest route according to a navigation graph is not necessarily the best tactical route. An enemy might prefer an area that provides protection, avoid a hazard or take a longer path that does not interfere with an ally. These preferences can be represented in costs or in the process that selects destinations.

Local movement then needs to deal with characters and obstacles that may not be represented by the original path. Two enemies approaching the same doorway should not spend the entire fight blocking one another. A companion trying to reach the player should have a reasonable response when there is no valid route.

Epic's AI framework treats navigation, perception and environment queries as distinct tools. [^4] That division is useful because a destination can be chosen for reasons that have little to do with the path to it.

A good debugging display can show the intended destination, the current route, the local steering direction and any obstruction that caused the route to fail. It is much easier to investigate an enemy's behaviour when the developer can distinguish an incorrect intention from an inability to carry it out.

## The appearance of teamwork

Several enemies do not necessarily need a sophisticated model of one another's intentions to create a convincing group encounter. Sometimes relatively simple shared rules can produce the desired effect.

A group system might limit how many characters are permitted to approach within striking distance simultaneously. Other characters can seek useful positions, threaten the player or protect their companions. A reservation system can prevent several enemies selecting the same destination.

The rules need to be appropriate to the intended game. In an action game designed around reading incoming attacks, coordinating the timing of several opponents can make the encounter comprehensible. In another game, the danger of being overwhelmed may be part of the intended challenge.

Communication is useful here for both the characters and the player. An enemy calling out that it has lost sight of the player communicates information about the state of the encounter. A companion responding to another character's warning can make the relationship between them apparent.

This also illustrates why an enemy can appear more intelligent after a change to its animation or sound design, even when the decision algorithm has not changed. The information about what it intends to do has become clearer.

Conversely, adding complicated decisions that have no discernible effect on the player's choices may consume substantial resources without improving the encounter. An excellent internal representation of tactical preferences is less valuable than one that produces interesting and recognisable behaviour.

## Performance and the problem of repetition

AI does not have an unlimited share of a game's processing time. Perception queries, navigation searches and planning can be expensive when many characters perform them together. A game that spends too long choosing enemy actions can make the entire encounter unpleasant by disrupting the timing of player input and rendering.

A developer can distribute work over several updates, respond to changes in relevant information and reserve the most expensive computations for circumstances in which they are useful. A character following a clear route need not request a new route every frame. A search may be cancelled if its original purpose has disappeared.

The interval between decisions is also a design parameter. An opponent that instantly changes direction in response to every movement of the player may appear unnatural. A short delay can communicate the time required to perceive and respond to a situation.

Random selection among plausible alternatives can make encounters less predictable, but randomness is not a substitute for coherent behaviour. A character should not abandon an advantageous position merely because an arbitrary number changed. Repeated encounters benefit from variation when the alternatives make sense in their circumstances.

A useful test is to provide a fixed set of circumstances and a reproducible random seed, record the character's observations and decisions, and compare the resulting behaviour when an AI rule is changed. Additional playtests can examine whether people understood the enemy's intentions and found the encounter enjoyable.

The traces establish how the software behaved. They do not establish that a person found it convincing.

## An interesting opponent is the objective

It is easy to make an opponent extremely effective by giving it information the player lacks, eliminating its response delays and allowing it to pursue the most advantageous action at every opportunity.

That may be appropriate for a narrow kind of simulation. Most entertainment games have a rather different objective. They need opponents whose actions provide opportunities to understand, anticipate and respond. The enemies must occasionally be allowed to make mistakes, and those mistakes should make sense within the rules of the game.

A guard that investigates a misleading sound, a frightened Grunt and a fighter that commits to the wrong attack all give the player something interesting to do. They create a relationship between the intelligence represented by the software and the intelligence exercised by the person playing.

The achievement of a well-designed opponent is not that it leaves us astonished by the complexity of the program behind it. It is that we spend the encounter thinking about the opponent instead of the program.

[^1]: Epic Games, [AI Perception in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/ai-perception-in-unreal-engine).
[^2]: Epic Games, [Behavior Tree Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/behavior-tree-in-unreal-engine---overview), including blackboards and event-driven execution.
[^3]: Jeff Orkin (2006), [Three States and a Plan: The AI of F.E.A.R.](https://gdcvault.com/play/1013459/Three-States-and-a-Plan), Game Developers Conference.
[^4]: Epic Games, [Artificial Intelligence in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/artificial-intelligence-in-unreal-engine?lang=en-US), overview of the perception, navigation and decision-making tools.
