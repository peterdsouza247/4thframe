---
title: "The Xbox Series S Problem"
slug: "the-xbox-series-s-problem"
type: "Long read"
description: "GTA VI on Xbox Series S provides a case study in GPU scaling, memory pressure, shared game logic and the cost of supporting multiple console configurations."
summary: "GTA VI on Xbox Series S provides a case study in GPU scaling, memory pressure, shared game logic and the cost of supporting multiple console configurations."
deck: "A less powerful console is not merely a more powerful console connected to a smaller television."
category: "Games / Technology"
tags: ["GTA VI","Rockstar Games","Xbox Series S","Hardware","Memory management","Scalability"]
related: ["why-30-frames-per-second-can-be-a-deliberate-design-decision","the-world-that-loads-before-you-see-it","how-gta-vi-fits-an-entire-world-into-a-console"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

The Xbox Series S is a particularly useful test of a studio’s priorities. It belongs to the same console generation as the Series X, but offers less memory and graphics throughput. The customer has bought a different machine, not necessarily agreed to a substantially different adventure.

Rockstar's pre-release technology account describes a 720p internal image reconstructed to approximately 1080p on Series S, with ray-traced indirect lighting retained. [^1] That is an intriguing choice. The developers did not simply remove every costly feature that distinguished the new world from an older one.

[TOC]

## Two machines with different budgets

Microsoft's specifications give the Series X sixteen gigabytes of GDDR6 memory, compared with ten on the Series S. The more expensive machine also has a considerably more capable GPU and greater memory bandwidth. Both list the same nominal raw SSD throughput of 2.4 GB/s. [^2] These are hardware specifications, not the amount of memory that an individual game is free to allocate; operating-system reservations and platform requirements matter as well.

The differences have practical consequences. A texture occupies memory before the graphics processor can sample it. Animation data, geometry, collision information and simulation state also require storage. An engine may have to maintain several versions of data simultaneously while a region is being prepared for use. A smaller memory budget can therefore affect the loading and residency of resources, not merely their quality on screen.

A common misconception is that the smaller console should be able to run any game at the same speed as the larger one if the image is sufficiently small. This assumes the only important cost scales with pixel count. A simulation that updates hundreds of nearby entities has no obligation to become four times cheaper because the image has a quarter as many pixels.

## The useful arithmetic of resolution

A 2560 by 1440 image contains 3,686,400 pixels. A 1280 by 720 image contains 921,600. That is a quarter of the pixel count. In an idealised operation that performs identical work independently for every pixel, the reduction could be enormous. Real rendering pipelines also contain costs related to geometry, lights, acceleration structures, shadow preparation and fixed overheads. Reconstruction itself takes resources.

The numbers nonetheless explain why internal resolution is such a useful adjustment. Reducing it can make room for visual features whose removal would have altered the look of an entire city. Reconstruction methods then estimate a higher-resolution output using information from the lower-resolution image and, in temporal techniques, previous frames and motion information. They cannot perfectly recover every detail that was never sampled.

The interesting question is which visual imperfections a player is least likely to mind. A soft distant building may be preferable to lighting that behaves quite differently between consoles. Conversely, shimmering thin objects or unreliable image detail in motion can be distracting. The artists and engineers need to examine actual scenes rather than rely on the nominal output resolution.

## What must remain the same?

When supporting multiple configurations, I would distinguish presentation settings from the rules that make an adventure recognisable. A different shadow resolution need not change the result of a mission. Changing the number of meaningful participants in an encounter might.

Consider a hypothetical pursuit in which nearby traffic is important to the player's decisions. If the lower-specification version drastically reduces the density of interactive traffic, the designer may have inadvertently created a different challenge. The change could be entirely legitimate, but it would need to be considered and tested as a design decision. Likewise, a lower-resolution visual representation of a pedestrian ought not inadvertently remove collision or alter the way an objective recognises that pedestrian.

A common core of game logic with carefully defined platform policies is one possible architecture. This does not require every platform to execute identical code in identical circumstances. It does require clarity about what is allowed to vary. Asset tools can produce platform-specific representations from shared source material; runtime policies can enforce different resource budgets. Separate versions of missions should be introduced only when the benefit justifies the future maintenance burden.

This is an illustrative architecture, not a description of Rockstar's source tree. IO Interactive's public GDC account of scaling crowd simulation, audio and destruction in *Hitman 2* offers a useful example of developers treating scalability as a broader problem than pixel count. [^3]

## The cost of a small cupboard

A memory budget needs room for temporary work. A streaming system may require an old region and its replacement to coexist for a short while. An exceptionally elaborate interior may contain more assets than a typical location. A team that assesses each scene independently can miss the moment when several individually acceptable allocations occur together.

A useful performance investigation would track peaks, allocation failures, eviction frequency and the time spent waiting for resources. Measuring the ordinary case is important, but the difficult transition between ordinary cases is often where the problem lies. In a small game, moving between two rooms may be enough to expose it. In a world like Leonida, crossing a boundary at speed can involve far more simultaneous preparation.

Digital Foundry found the Series S launch build less consistent than its more expensive counterparts, including considerable frame-rate drops. [^4] Preserving an impressive visual identity on the machine is an accomplishment; it does not make those performance problems irrelevant. A customer with the smaller console does not experience a studio's effort. They experience the resulting game.

The practical lesson for developers is to make scalability part of the design instead of treating it as a late conversion. Pick representative expensive scenes, keep a resource budget for each platform and include the weakest target in regular integration tests. Where a feature cannot scale without compromising the design, acknowledge that early enough to reconsider the scope.

The smaller hardware budget forces decisions about what is essential. For a game like GTA VI, the achievement is preserving the substance of the world while spending less on the means by which the player sees it.

[^1]: Tom's Hardware, [Rockstar's console rendering and reconstruction details](https://www.tomshardware.com/video-games/console-gaming/gta-vi-runs-at-1440p-on-ps5-and-xbox-series-x-but-just-720p-with-upscaling-on-series-s-rockstar-details-upscaling-technologies-for-launch), 18 November 2026.
[^2]: Microsoft, official [Xbox Series S specifications](https://www.xbox.com/en-IN/consoles/xbox-series-s/) and [Xbox Series X specifications](https://www.xbox.com/en-us/consoles/xbox-series-x/).
[^3]: IO Interactive, [Creating a Scalable and Destructible World in Hitman 2](https://gdcvault.com/play/1030453/Creating-a-Scalable-and-Destructible), GDC session description.
[^4]: Digital Foundry, [Grand Theft Auto 6 — The Big Console Comparison](https://www.youtube.com/watch?v=lhx-NZmGAdQ), 24 November 2026.
