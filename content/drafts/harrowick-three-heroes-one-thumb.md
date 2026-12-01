---
title: "Three Heroes, One Thumb"
slug: "harrowick-three-heroes-one-thumb"
type: "Design note"
description: "Tactical party composition without three sets of controls."
summary: "Tactical party composition without three sets of controls."
category: "Design Notes / Harrowick"
tags: ["Harrowick", "Mobile games", "Companion AI", "Game development"]
related: ["harrowick-when-more-gameplay-makes-a-game-worse", "harrowick-making-darkness-a-game-mechanic", "harrowick-when-enemy-telegraphs-become-visual-noise"]
cover_label: "HARROWICK / DESIGN NOTES"
deck: "Tactical party composition without three sets of controls."
---

Harrowick puts a Rogue, Tank and Mage on the road, but the player moves only the Rogue. A thumb that is steering a character should not also be responsible for three separate action bars. The other two heroes have jobs of their own.

## Where the decisions belong

The Tank can draw attention away from a vulnerable ally; the Mage can change what happens to a group of enemies. The Rogue can exploit the opening. The party selection work made clear which hero the player controls, and later changes gave individual companions distinct automatic tactics and opportunities to combine their abilities.

## The trade-off

The choice of companions belongs before the expedition; movement and positioning belong on the road. That division reduces the immediate control burden without making the selection meaningless. Automation still needs to be intelligible, however. A player should be able to see which companion created an opening and act on it. A party that fights on its own can otherwise feel like three unrelated animations surrounding the player.

The aim is to give the player the satisfaction of fighting alongside others, rather than the job of operating all three of them.

## Development records

[last-lantern PR #28](https://github.com/peterdsouza247/last-lantern/pull/28) · [last-lantern PR #40](https://github.com/peterdsouza247/last-lantern/pull/40) · [last-lantern PR #64](https://github.com/peterdsouza247/last-lantern/pull/64)
