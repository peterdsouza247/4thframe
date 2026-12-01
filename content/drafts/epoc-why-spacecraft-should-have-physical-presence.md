---
title: "Why Every Spacecraft Should Have Physical Presence"
slug: "epoc-why-spacecraft-should-have-physical-presence"
type: "Design note"
description: "Banking, collision and exhaust turn a sprite into a machine."
summary: "Banking, collision and exhaust turn a sprite into a machine."
category: "Design Notes / EPOC"
tags: ["EPOC", "Animation", "Combat design", "Game development"]
related: ["epoc-adding-a-third-dimension-to-a-2d-shooter", "epoc-a-space-shooter-where-the-characters-grow-old", "epoc-designing-a-spacecraft-players-care-about"]
cover_label: "EPOC / DESIGN NOTES"
deck: "Banking, collision and exhaust turn a sprite into a machine."
---

A ship in a shooter can function as a cursor that fires weapons. EPOC aims for spacecraft that appear to occupy the battlefield, particularly when the ship banks, changes altitude or encounters another hull.

## When ships collide

The three-plane combat changes introduced mutual ship collisions. A collision can therefore involve damage to both craft. That fits the move towards busier fleet encounters, where moving through the enemy formation becomes part of the challenge alongside navigating its fire.

## Feedback without delay

Fitted ship banking, collision feedback and cinematic plane transitions give movement a visible physical consequence. The later work on exhaust and scenery reinforces the sense of motion. A ship can appear substantial without being sluggish: the presentation should follow the simulation rather than make the player wait for an animation to finish.

Spectacle must remain useful. If an explosion hides the next threat or a dramatic banking effect misrepresents the ship's position, it works against the player. The best visual cues explain what just happened while leaving the next decision clear.

## Development records

[epoc PR #49](https://github.com/peterdsouza247/epoc/pull/49) · [epoc PR #50](https://github.com/peterdsouza247/epoc/pull/50) · [epoc PR #64](https://github.com/peterdsouza247/epoc/pull/64)
