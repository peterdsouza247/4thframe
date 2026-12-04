---
title: "The Invisible Engineering of Believable Human Movement"
slug: "the-invisible-engineering-of-believable-human-movement"
type: "Long read"
description: "How animation systems balance responsiveness, physical weight, transitions, retargeting and contact in open-world games such as GTA VI."
summary: "The quality of animation is often revealed in the moments between two perfectly good animations."
deck: "The player has changed their mind. The character is halfway through a step. Both have to be accommodated."
category: "Games / Technology"
tags: ["GTA VI","Rockstar Games","Animation","Game feel","Character movement","Motion matching"]
related: ["the-extraordinary-amount-of-work-behind-ordinary-things","the-art-of-making-a-city-feel-alive","why-making-a-video-game-is-so-difficult"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

A character who can survive a spectacular fight may still look hopelessly incompetent on a staircase. A floating foot or a sudden turn is enough to undo the illusion of physical presence.

Walking ought to be straightforward. People do it all the time. They accelerate, slow down, turn their bodies, accommodate different surfaces and change what they are doing without arranging a formal meeting between one movement and the next.

A game has to produce the appearance of that continuity while accepting instructions from a person holding a controller. That person may decide to reverse direction halfway through a step. They may issue another command before the character has finished the first. The animator and the player have different ideas about how the next fraction of a second should proceed.

GTA VI presents a particularly interesting change in this respect. Rockstar's gameplay animation director Mike Jones told TechRadar that the modern setting demanded faster interactions and movement than the deliberately measured rhythm of *Red Dead Redemption 2*, without abandoning the sense of physical weight. [^1] This is a creative specification with difficult technical consequences.

[TOC]

## The cost of a beautiful performance

Imagine two different implementations of a character turning around. In the first, the direction changes immediately. The control is responsive, but the body can appear to rotate around an invisible pole. In the second, the animator has supplied an elaborate turn in which the character adjusts their footing and transfers their weight. It looks much better until the player needs to avoid an obstacle and discovers that the character will not finish turning for another second.

Neither approach is automatically appropriate. A game about competitive sword fighting and a game about an exhausted traveller have different reasons for giving a movement a particular duration. The essential question is which parts of a movement are important to the experience.

A character controller may distinguish between the intended movement, the simulated movement and the pose displayed to the player. These can be coordinated without necessarily being identical at every instant. The animation can acknowledge acceleration while the gameplay responds sufficiently quickly to the input.

Where the movement changes an important physical relationship, such as crossing an obstacle or making contact with an opponent, the coordination needs to be particularly careful. An attractive pose cannot excuse a collision that occurs somewhere else.

## Between walking and running

One conventional way to organise animations is to define states and the conditions under which a character can move between them. A character can be idle, walking, running, falling or performing another action. The transitions may blend poses to avoid abrupt changes.

This arrangement is manageable when the number of states is modest. Add several speeds, directions, postures and circumstances, and the relationships multiply. A character may need to stop while moving diagonally, turn while carrying an object or begin climbing from an unusual angle.

Motion matching is another approach demonstrated publicly by Ubisoft for *For Honor*. Instead of specifying every possible transition individually, a system can search a collection of motion data for a pose and trajectory appropriate to the character's current state and intended movement. [^2] The method still requires decisions about suitable source data, selection criteria and the consequences of changing course.

The point of the comparison is not to assert that Rockstar uses Ubisoft's algorithm. A public description of fluid traversal is not enough to establish a proprietary animation architecture. It is to show why assembling plausible movement from authored material becomes a substantial engineering discipline.

## The foot is supposed to be on the ground

An animation captured or authored under particular conditions is rarely guaranteed to match every place in which a game needs to use it.

A staircase may have different dimensions from the one used during production. A character may have longer legs than the original performer. A surface may slope in an unexpected direction. Applying a recording without adjustment can cause a foot to penetrate the ground or slide while it is supposed to be supporting weight.

Inverse kinematics is a familiar approach to such problems. Given an intended contact point for a foot or a hand, a system can calculate an appropriate configuration for the relevant joints, subject to constraints. Unreal Engine's IK Rig documentation illustrates how these tools can also help adapt animations between differently proportioned characters. [^3]

The result is not necessarily credible merely because the foot touches the correct place. The rest of the body must accommodate it. A character standing on a slope needs some recognisable arrangement of balance. A hand reaching for a high shelf must not stretch the arm beyond plausible limits.

An animation system therefore has to negotiate between several intentions: the performance created by the animator, the shape of the character, the physical environment and the player's instructions.

## The body does not belong to one system

Imagine a character who is running while looking towards somebody calling their name. The legs have work to do. The torso may turn a little. The head needs to acknowledge the direction of the sound. If they encounter an obstacle, the whole arrangement may need to change.

Separating different contributions to a pose can help a team reuse animation material, but the contributions have to agree. Two independent systems trying to determine the position of the same arm are liable to produce an extraordinary piece of interpretive dance.

Ubisoft's published research on learned motion matching discusses the difficulty of combining actions not already represented together in motion data. [^4] It is an instructive limitation: an extensive library does not automatically contain every combination a game can ask of it. Layering, procedural adjustments and carefully selected transitions can make the library more useful, but their suitability depends on the circumstances.

Rockstar's animation interview describes efforts to improve ordinary interactions and responsiveness throughout Leonida. [^1] That ambition involves more than raising the number of animations. It requires deciding when a performance can be interrupted, how another action can begin and what constitutes an acceptable compromise.

## The animation that nobody congratulates

A small game can benefit enormously from concentrating on the transitions its player sees most. If the character spends most of the adventure moving and attacking, an additional cinematic finishing move may be less valuable than a better transition out of an interrupted attack.

Test animation from the controller, not only in an editor. Turn repeatedly. Release the input unexpectedly. Move along an irregular surface. Try another action halfway through the first. Consider which restrictions communicate physical commitment and which merely make the controls disagreeable.

There is no particular reward for making an ordinary step look ordinary. That is precisely why convincing movement deserves attention: the illusion depends on work that rarely calls attention to itself.

[^1]: TechRadar, [How Rockstar's gameplay animation makes GTA 6 a living world](https://www.techradar.com/gaming/there-are-close-to-a-thousand-animation-sets-for-ambient-activities-how-rockstars-gameplay-animation-makes-gta-6-a-fully-living-and-breathing-world-from-breathtaking-foot-chases-to-details-like-how-characters-open-a-door), 20 November 2026.
[^2]: Simon Clavet, [Motion Matching and The Road to Next-Gen Animation](https://www.gdcvault.com/play/1023280/), GDC 2016.
[^3]: Epic Games, [IK Rig in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-ik-rig), engine documentation; comparative technical reference.
[^4]: Ubisoft La Forge, [Introducing Learned Motion Matching](https://www.ubisoft.com/en-us/studio/laforge/news/6xXL85Q3bF2vEj76xmnmIu/introducing-learned-motion-matching), 2020.
