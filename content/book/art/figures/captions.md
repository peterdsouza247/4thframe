# The Science of Play - figure captions

Author: Peter Brendan

## Figure 1: The same damage, a different impression

Chapter 8

Both attacks reduce an opponent from 100 health to 80. In A, only the health display changes. In B, contact sound, a visible reaction and clear impact framing reinforce the hit. The numerical outcome is identical; the presentation is the variable. This is a hypothetical comparison, not a measured player response.

**Alt text:** Two attacks each remove 20 health. Attack A has minimal feedback; attack B adds contact sound, visible reaction and impact framing.

## Figure 2: When efficiency discourages variety

Chapter 10

In this hypothetical reward system, a quick fight pays 6 tokens in 2 minutes: 3 tokens per minute. An elaborate fight pays 12 in 5 minutes (2.4 per minute), and an expedition pays 18 in 8 minutes (2.25 per minute). A player seeking tokens has an incentive to repeat the shortest activity, even when longer activities offer more variety.

**Alt text:** A horizontal bar chart starts at zero. Quick fight earns 3 tokens per minute, elaborate fight 2.4, and expedition 2.25. Each activity is directly labelled and has a distinct fill pattern.

## Figure 3: A shared scene can retain distinct histories

Chapter 13

Two routes solve the same problem: negotiate with a guard, or discover another entrance. Both reach the same interior scene, but the game retains which route was taken. Later dialogue or access can depend on that saved fact. Reusing a scene therefore need not erase the consequences of a decision; the example is illustrative.

**Alt text:** A branching diagram splits from enter the building into route A, negotiate, and route B, find another entrance. Both converge on the same interior while their route-specific facts are retained.

## Figure 4: An opponent's decision cycle

Chapter 15

Sight, sound or other permitted events provide observations. These update the opponent's memory; decision logic uses that evidence to choose an intention; movement and actions change the world. Those changes create new observations. The diagram shows one conceptual architecture, in which an opponent acts on available evidence rather than unrestricted knowledge of the player.

**Alt text:** Five numbered boxes form a loop: observe, remember, decide, act, and world changes. World changes feed back into observation.

## Figure 5: A fixed simulation, a smoother display

Chapter 16

The upper timeline shows simulation states 33.3 milliseconds apart; the lower one shows a display sampled every 16.7 milliseconds (rounded values). At wall time 83.3 ms, states S1 and S2 are known. Blending halfway between them displays the position for simulation time 50 ms. This simple previous/current interpolation runs one simulation step behind wall time; it does not predict a future state.

**Alt text:** Separate timelines show simulation states S0 to S3 at 0, 33.3, 66.7 and 100 ms, and display samples at 16.7 ms intervals. A worked example at wall time 83.3 ms blends S1 and S2 to present simulation time 50 ms.

## Figure 6: Build a route before adding variety

Chapter 17

The solid connections guarantee a route from the entrance through rooms A and B to the exit. Dashed connections add a detour through a loot room that rejoins the route, plus an optional risk room. These are connectivity relationships, not a floor plan: generated geometry, door placement and traversal still require validation.

**Alt text:** An undirected room graph has a solid route Entrance to A to B to Exit. A dashed detour goes from A through Loot to B; another dashed connection leads from B to Risk.

## Figure 7: One world, several levels of simulation

Chapter 18

A persistent record holds important facts such as identity, location and history. The game can represent an entity with detailed nearby simulation, a cheaper activity model at a distance, or a compact schedule farther away. As attention changes, representations must reconcile their results with the same record. These are alternative detail levels for an entity, not three independent copies of its history.

**Alt text:** One persistent record connects bidirectionally to three labelled, differently patterned representations: near detailed simulation, distant activity model, and far compact schedule. A note explains that an entity changes representation as attention changes.

## Figure 8: Prepare the world ahead of the player

Chapter 19

The player is travelling right through a conceptual grid. Dotted R cells hold resident resources; hatched P cells are being prepared ahead of travel; empty U cells are unloaded. Prediction provides time to load what may be needed next. Actual readiness also depends on dependencies, resource budgets and activation; this diagram does not specify a particular engine's streaming algorithm.

**Alt text:** A seven-column, five-row grid shows resident cells around the player, preparing cells to the right, and unloaded cells beyond. R cells have dots, P cells diagonal hatching, and U cells no pattern. A rightward arrow indicates travel.

## Figure 9: One long interval interrupts the flow

Chapter 20

Each marker is a presented frame on the same millisecond scale. The upper sequence presents every 16 ms. The lower sequence presents at 0, 16 and 32 ms, then waits until 112 ms: an 80 ms interval before the next frame. The previous image remains on screen during that gap. These are illustrative timings, not a benchmark or proof of shader compilation.

**Alt text:** Two aligned timelines run from 0 to 128 ms. The regular sequence has a marker every 16 ms; the interrupted sequence has markers at 0, 16, 32, 112 and 128 ms, leaving a hatched 80 ms interval.

## Figure 10: Preserve a valid save generation

Chapter 21

Capture a consistent snapshot, write a separate candidate and request the required flushes, then validate its format and state. Commit the validated candidate using a storage-appropriate replacement protocol. If validation fails, reject the candidate and retain the previous valid save. Keep a recoverable prior generation according to the platform's guarantees; atomic replacement alone does not guarantee survival of a power loss.

**Alt text:** A save pipeline captures a snapshot, writes a candidate and validates it. A pass branch commits it; a failed branch rejects it. The prior valid save remains available for recovery, and the caption distinguishes atomic replacement from durability.
