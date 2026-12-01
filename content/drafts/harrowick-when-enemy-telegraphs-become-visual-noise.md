---
title: "When Enemy Telegraphs Become Visual Noise"
slug: "harrowick-when-enemy-telegraphs-become-visual-noise"
type: "Design note"
description: "Making danger readable without overwhelming the screen."
summary: "Making danger readable without overwhelming the screen."
category: "Design Notes / Harrowick"
tags: ["Harrowick", "Accessibility", "Sound design", "Game development"]
related: ["harrowick-when-more-gameplay-makes-a-game-worse", "harrowick-three-heroes-one-thumb", "harrowick-making-darkness-a-game-mechanic"]
cover_label: "HARROWICK / DESIGN NOTES"
deck: "Making danger readable without overwhelming the screen."
---

An enemy telegraph tells the player an attack is about to happen. On a phone, several warnings can overlap with the hero, the wagon and the ground the player is trying to reach. Each one might be technically clear on its own; together they can make it harder to see the actual fight.

## Quieter warnings

Harrowick's early work made attacks more readable. Subsequent feedback called for less prominent visual markers. The response reduced the overlays, strengthened enemy audio and retained an option for detailed warnings. The creature's preparation and movement can communicate the attack alongside its sound, rather than requiring a large marker to do all the work.

## Readability is contextual

Reducing a warning does not justify concealing danger. A player who needs stronger visual assistance, or plays without sound, still needs a dependable cue. The appropriate test is a crowded encounter rather than a screenshot of a single enemy. Can the player recognise the preparation, respond and understand the result?

Atmosphere and accessibility should be treated as design requirements that have to work together.

## Development records

[last-lantern PR #20](https://github.com/peterdsouza247/last-lantern/pull/20) · [last-lantern PR #60](https://github.com/peterdsouza247/last-lantern/pull/60) · [last-lantern PR #76](https://github.com/peterdsouza247/last-lantern/pull/76)
