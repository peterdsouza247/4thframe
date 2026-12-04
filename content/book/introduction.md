# Introduction: The Distance Between Working and Wonderful

The lantern had to reach the fort.

In Harrowick, a small game I have been developing, the player controls a rogue accompanying a company of adventurers through a hostile landscape. A wagon carries a lantern that offers some protection from the darkness. There are resources to manage, enemies to fight and reasons to venture away from the company. The arrangement sounds like the beginning of an adventure. It also sounds like a list of things a software engineer can implement.

That distinction became important during development. It was possible to make the wagon move, make the enemies react, replenish supplies and record a successful expedition. The systems could be inspected, and some of their behaviour could be tested automatically. Yet the important question remained: was the adventure interesting enough to undertake again?

The same difficulty appeared in my other projects. Stancebreaker was conceived as a martial arts game in which cards express the choices made in a duel. EPOC involved a spacecraft confronting threats in an increasingly hostile universe. Socialite placed a mystery inside the interface of a fictional social network. I had chosen four very different ways of asking somebody to interact with a computer. I discovered that getting the computer to accept those interactions was only the beginning of the work.

I come to games from software engineering. Much of my professional experience has involved systems with obligations that are fairly easy to describe, even when they are difficult to fulfil. Information must arrive in the correct place. A calculation must produce the appropriate result. A change must not break a relationship that another part of the system depends upon. Games have those responsibilities too. They have an additional one that is considerably more difficult to express in a specification: the person operating the software ought to have a reason to care about the result.

This book is an attempt to understand that responsibility.

## What makes a game worth making?

It is useful to consider the various people involved in an ordinary moment of play. A programmer implements the rules that determine whether an attack has connected. An animator gives the movement a recognisable shape. A sound designer establishes the character of the impact. A level designer determines the circumstances in which the attack will be useful. Somebody has to arrange the work so that these pieces meet in a version of the game that can be tested.

The player has an entirely different set of concerns. They want to know whether they have chosen the right moment to attack. They may have spent an earlier encounter learning something that turns out to be useful now. They may be trying to protect a fictional companion, or simply trying to perform a difficult action elegantly. The success of the software becomes interesting because of what it permits the player to accomplish.

There is no particularly useful way of separating the engineering from the experience at this point. Nor can either be separated from the circumstances under which the people making the game are able to work. A beautiful idea can remain unrealised because it requires resources a studio does not possess. A dependable implementation can become an obstacle when the design changes. A useful test can be postponed because a release date has become more important than the information the test would provide.

The difficulties behind game development are not necessarily visible in the finished product. One of the pleasures of examining games closely is discovering how many decisions are involved in something that feels entirely natural when we encounter it.

I have enjoyed books about the people behind these decisions, especially those that make the uncertainty of development intelligible to someone who has never worked in a game studio. Jason Schreier's work is an important example of that approach. His reporting draws on firsthand interviews and investigation. This book makes a different claim. It is an analytical exploration informed by public technical material, research, published accounts of development, and the documented process of working on my own small games. It does not purport to reveal the private deliberations of commercial studios.

I want to make the work behind play comprehensible without making it seem inevitable.

## Four ways of looking at the same game

We will begin with the player. A game can become a familiar place or an opportunity to meet people who cannot exist outside it. It can offer a means of recovering from an ordinary day, or present us with a difficult question we have good reasons to remember. Those experiences give us a useful starting point for deciding what the software is supposed to accomplish.

Next comes design. The rules of a game are a collection of invitations. An enemy asks us to understand its movements. A reward gives us a reason to undertake an activity. A landmark invites us to investigate. Some of the most interesting design problems arise when a game provides incentives to avoid the very activities that were intended to make it interesting.

We then turn to the machinery that supports these invitations. A believable guard has to acquire information and act upon it. A world that appears continuous has to be prepared in pieces. A saved adventure has to retain the meaning of earlier events after the machine has been switched off. These problems have an appeal of their own, but their significance becomes clearer when we can see what would be lost if the underlying arrangements failed.

Finally, we examine the people who have to bring the work to an audience. Scope, funding, organisation, quality assurance and the promises associated with release all influence what the player eventually receives. A technically ambitious project is not necessarily a sensible business, and a sensible business does not have to deprive a game of its creative identity.

![Four connected perspectives: the player, design, software and production](illustrations/ff-book-four-perspectives.svg "Original conceptual illustration")

These are not four independent subjects. A seemingly minor change in the way a reward is obtained can alter the way a player spends an evening, the amount of content the studio needs to produce and the complexity of the data that needs to be saved. A more approachable interface might require a difficult technical change while allowing somebody to experience a game that was previously inaccessible to them.

Throughout the book I will return to the relationship between intention, action, response and consequence. We can ask what the player wants to do, what the game allows, what actually happens, and what the player learns about it. We can then examine the cost of making that relationship dependable.

The technical examples are intended to be understandable without experience of programming. Where an algorithm or numerical example appears, its purpose is to explain a relationship, not to offer a complete implementation. Hypothetical examples and explanatory figures are identified as such. References to public accounts and research are collected in the endnotes. The book discusses some narrative details; a spoiler warning precedes more substantial revelations.

There is no universal procedure for making a wonderful game. That is one of the reasons the subject remains interesting. We can nevertheless become considerably better at recognising the questions a project needs to answer, at choosing ways to investigate them, and at distinguishing progress from the comforting appearance of progress.

Consider the lantern again. Reaching the fort is a reasonable objective for a character in a hostile landscape. Giving the player a reason to want to reach it is a more ambitious proposition.

That is the distance this book explores.
