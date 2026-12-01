---
title: "The Small Defects That Make Games Feel Cheap"
slug: "small-defects-that-make-games-feel-cheap"
type: "Design note"
description: "How small interface failures undermine otherwise functioning games."
summary: "How small interface failures undermine otherwise functioning games."
category: "Design Notes / Across the games"
tags: ["Across the games", "Quality assurance", "UI and UX", "Game development"]
related: ["technically-sound-but-not-fun"]
cover_label: "ACROSS THE GAMES / DESIGN NOTES"
deck: "How small interface failures undermine otherwise functioning games."
---

A game can run reliably and retain a valid save while still feeling unfinished. A popup that hides its last line, a card that appears playable when it is not and a redundant confirmation all impose small costs on a player. Those costs accumulate across a session.

## Small failures, familiar consequences

Harrowick's QA work improved popup reachability and roadside choice feedback. EPOC addressed clipped overlays. Stancebreaker made card-detail sheets scrollable and surfaced rejected actions. Socialite removed the redundant end-day confirmation when no actions remained and explained failed choices.

## Consistency is a feature

A disabled action should have a visible reason, especially in a game with limited stamina or daily decisions. A popup should fit the display or permit scrolling. Returning from a screen should preserve useful context. These changes reduce the effort spent operating the interface instead of playing.

A regression suite can confirm that the popup opens and an invalid action is rejected. The remaining question is whether the person knows what to do afterwards. Testing awkward sequences of actions, small displays and long text is a useful counterpart to testing ideal routes.

## Development records

[last-lantern PR #74](https://github.com/peterdsouza247/last-lantern/pull/74) · [epoc PR #62](https://github.com/peterdsouza247/epoc/pull/62) · [stancebreaker PR #64](https://github.com/peterdsouza247/stancebreaker/pull/64) · [socialite PR #29](https://github.com/peterdsouza247/socialite/pull/29)
