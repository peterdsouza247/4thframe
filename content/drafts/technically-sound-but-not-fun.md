---
title: "Technically Sound, But Not Fun"
slug: "technically-sound-but-not-fun"
type: "Design note"
description: "Why feature completeness did not settle the question of enjoyment."
summary: "Why feature completeness did not settle the question of enjoyment."
category: "Design Notes / Across the games"
tags: ["Across the games", "Playtesting", "Quality assurance", "Game development"]
related: ["small-defects-that-make-games-feel-cheap"]
cover_label: "ACROSS THE GAMES / DESIGN NOTES"
deck: "Why feature completeness did not settle the question of enjoyment."
---

The four games reached a point where substantial systems were working, but playtesting exposed a more difficult question: were the games enjoyable? A list of completed features and passing regression tests establishes something about the software. It cannot establish that the player has an interesting reason to take the next action.

## Four different problems

Harrowick needed more satisfying movement and companion interactions. EPOC needed greater fleet density and offensive momentum. Stancebreaker needed exchanges that expressed the rhythm of martial arts. Socialite needed more meaningful deductions. The subsequent Project Fun work targeted those different activities through offensive dashes, destruction chains, guard-break finishers and evidence corroboration.

## What the tests cannot answer

An automated check can confirm that an action is legal, a save survives loading or a mission can finish. It cannot establish that a person wanted another mission. Each new mechanic provides a hypothesis to test, rather than evidence that the enjoyment problem has been solved.

Technical checks are essential. Pairing them with specific playtest questions is what keeps development from becoming a process of adding features for their own sake.

## Development records

[last-lantern PR #62](https://github.com/peterdsouza247/last-lantern/pull/62) · [epoc PR #53](https://github.com/peterdsouza247/epoc/pull/53) · [stancebreaker PR #53](https://github.com/peterdsouza247/stancebreaker/pull/53) · [socialite PR #19](https://github.com/peterdsouza247/socialite/pull/19)
