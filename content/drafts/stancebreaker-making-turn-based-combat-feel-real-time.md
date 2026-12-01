---
title: "Making a Turn-Based Fighting Game Feel Real-Time"
slug: "stancebreaker-making-turn-based-combat-feel-real-time"
type: "Design note"
description: "Rebuilding a card fighter around reactive exchanges."
summary: "Rebuilding a card fighter around reactive exchanges."
category: "Design Notes / Stancebreaker"
tags: ["Stancebreaker", "Card games", "Fighting games", "Game development"]
related: ["stancebreaker-combat-as-a-conversation", "stancebreaker-indian-martial-arts-in-games"]
cover_label: "STANCEBREAKER / DESIGN NOTES"
deck: "Rebuilding a card fighter around reactive exchanges."
---

The appeal of a fighting game is the exchange: one fighter commits to a technique and the other recognises an opportunity to respond. A card game can represent a punch as damage and a block as defence while leaving those actions feeling strangely disconnected.

## A new combat grammar

The Reactive Combat redesign introduced universal techniques, an exchange engine, reversals and Perfect Links. A technique could now create a suitable response or follow-up. The Boxing versus Karate playable slice allowed those relationships to be explored within a limited matchup before expanding the system across the roster.

## Replacing the original

Reactive Combat eventually replaced Classic as the default. A scripted Guided Dojo teaches its individual interactions without requiring a new player to discover the rules during a tournament.

The game remains turn-based. The ambition is to express the rhythm of fighting without asking for twitch inputs. Range, stance, stamina and the previous technique should influence a decision, and the resulting animation should express what took place. The player is choosing how to fight, not merely which card to discard next.

## Development records

[stancebreaker PR #22](https://github.com/peterdsouza247/stancebreaker/pull/22) · [stancebreaker PR #24](https://github.com/peterdsouza247/stancebreaker/pull/24) · [stancebreaker PR #25](https://github.com/peterdsouza247/stancebreaker/pull/25) · [stancebreaker PR #33](https://github.com/peterdsouza247/stancebreaker/pull/33)
