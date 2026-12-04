# Part III — The Invisible Machinery

A person presses a button. The game acknowledges the command and something changes. This is an unremarkable description of an interaction, but the word changes conceals a good deal of work.

Several systems may have to agree about what happened. The input belongs to a particular moment in the simulation. The relevant objects must exist in a state that permits the action. Other characters may need to reconsider their intentions. The image on the screen and the sound in the speakers have to provide a recognisable account of the result. If the player saves the game, some consequences may need to remain true for years.

These are not merely implementation concerns to be considered after design has concluded. The cost of providing a particular kind of interaction may affect the decision to offer it. An enemy that can behave in several different ways needs an environment in which those behaviours make sense. A world that remembers everything may require resources the intended devices cannot provide.

![Layers of a game from presentation to simulation and persistent state](illustrations/ff-book-machinery.svg "Original conceptual illustration")

The chapters that follow examine the machinery according to the promises it supports. We will meet decision systems, clocks, generators, world simulations, streaming systems, rendering pipelines and storage. None of them needs to be the most sophisticated solution available. A comprehensible architecture that satisfies the needs of a particular game may be worth considerably more than a complicated architecture that has yet to find a purpose.

The aim is to be able to recognise some of the work that becomes invisible when a game operates well, without losing sight of the experience that made the work worth undertaking.
