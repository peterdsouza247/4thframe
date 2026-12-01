---
title: "Adding a Third Dimension to a 2D Shooter"
slug: "epoc-adding-a-third-dimension-to-a-2d-shooter"
type: "Design note"
description: "Three flight planes make depth a tactical decision."
summary: "Three flight planes make depth a tactical decision."
category: "Design Notes / EPOC"
tags: ["EPOC", "Shooters", "Spatial design", "Game development"]
related: ["epoc-a-space-shooter-where-the-characters-grow-old", "epoc-designing-a-spacecraft-players-care-about", "epoc-why-spacecraft-should-have-physical-presence"]
cover_label: "EPOC / DESIGN NOTES"
deck: "Three flight planes make depth a tactical decision."
---

A vertical shooter already has two useful directions of movement. Adding another spatial dimension could require an extra controller or an awkward camera. EPOC uses three discrete flight planes instead. The player can change depth while retaining the portrait battlefield.

## A different way to manoeuvre

Changing planes offers an alternative to moving across the screen. Enemies can pursue the player between planes, and later fleet encounters introduced plane-dependent attacks. Changing altitude is not necessarily a safe escape; it can alter the targets and threats that matter to the current fight.

## Making depth visible

Ships in different planes can look as though they occupy the same space. Banking, stronger transitions, world tints and compact altitude information help distinguish a plane change from an ordinary movement. The later alpha work refined these cues.

The system is useful only if a player understands what changing planes will accomplish. The extra dimension should create meaningful movement choices, not another gesture the player is obliged to repeat. The presentation has to answer which plane matters and where the ship is going.

## Development records

[epoc PR #49](https://github.com/peterdsouza247/epoc/pull/49) · [epoc PR #54](https://github.com/peterdsouza247/epoc/pull/54) · [epoc PR #65](https://github.com/peterdsouza247/epoc/pull/65)
