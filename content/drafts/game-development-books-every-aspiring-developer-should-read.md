---
title: "Game Development Books Every Aspiring Developer Should Read"
slug: "game-development-books-every-aspiring-developer-should-read"
type: "Long read"
description: "A practical reading path for aspiring game developers, covering game design, playtesting, game feel, programming patterns, engine architecture and production."
summary: "Which game development books to read first, what each teaches and how to put the ideas into practice."
deck: "A useful book about making games ought to change the next game you make."
category: "Games / Industry"
tags: ["Game development books","Game design","Game programming","Learning","Independent games"]
related: ["the-anatomy-of-perfect-combat","how-video-games-manipulate-time","ai-can-build-a-game-can-it-make-one-fun"]
cover_label: "BEHIND THE GAMES"
art: "campaigns"
---

Books are one of the pleasant hazards of learning to make games. You can build up a formidable collection without having to confront the rather less pleasant question of whether the game you're making is any good.

I like learning something and being able to try it out immediately. My advice for an aspiring developer is to choose a book that addresses a question in a small project you can actually play. Read a few chapters, change something and see what happens.

These eight recommendations cover design, the feel of an interaction, software architecture and the difficult business of finishing a game. The selections are based on their documented coverage, and I've included original exercises to make the reading useful in practice. There's no requirement to read all eight before you begin.

[TOC]

## Begin with game design

### The Art of Game Design: A Book of Lenses — Jesse Schell

Schell's book approaches the design of games through a collection of perspectives and questions. Its coverage extends beyond the arrangement of mechanics to the experience, presentation and circumstances of play. [^1]

This is useful for somebody whose game has become a collection of features without a particularly clear identity. Looking at the same problem through different perspectives can reveal that the proposed solution addresses only one part of it.

Try this: make a small game in which the player has to cross a dangerous room. Describe the experience you want, then examine the room from the perspective of the player's decisions, the information available to them and the activity they will repeat. Change one thing and see whether the experience becomes closer to the one you intended.

The book is a broad reference. You need not work through every perspective before making a decision.

### Game Design Workshop — Tracy Fullerton

Fullerton's book takes a playcentric approach, with exercises that develop the ability to prototype, examine game systems and investigate the experience through playtesting. [^2]

This is a particularly appropriate starting point for someone who can describe an ambitious game but has little experience of testing one. You can begin with cards, counters or an extremely simple digital prototype.

Try this: design a two-player game involving a limited resource and three possible actions. Ask somebody to play without receiving strategic advice. Observe whether the decisions they make correspond to the ones you expected. Change a rule and repeat the experiment.

If you are beginning with only one design book and prefer learning by doing, this is the one I would put first.

### A Theory of Fun for Game Design — Raph Koster

Koster examines the nature of enjoyment in games, with particular attention to learning and recognising patterns. [^3] It offers a useful perspective on why an activity can remain attractive while a player is acquiring a skill and become less interesting once its possibilities are exhausted.

It is a theory of an important part of fun, not an exhaustive account of every reason people play. A familiar place, a story or a social occasion can remain worthwhile without continually teaching a new pattern.

Try this: take a mechanic you enjoy and write down what a newcomer learns in the first minute, after five minutes and after half an hour. If the later answers are identical, consider how the circumstances might change without merely increasing the amount of work involved.

## Learn why an interaction feels good

### Game Feel: A Game Designer's Guide to Virtual Sensation — Steve Swink

Swink examines the qualities of interacting with a virtual object, including control, response, perception and the contribution of presentation. [^4]

This is an especially useful book for an action-game developer who has implemented movement and combat but finds the resulting experience oddly lifeless.

Try this: create a small movement test with two versions of the same character. Alter acceleration, stopping behaviour or visual feedback while retaining the same objective. Ask players which version they prefer and why. Resist the temptation to change every variable simultaneously.

The experiment isn't a competition to add the most spectacular effects. Find out which version communicates the character's movement better.

## Learn to structure the software

### Game Programming Patterns — Robert Nystrom

Nystrom's book describes recurring problems in game software and arrangements for addressing them. The online edition includes subjects such as state, game loops, components and event queues. [^5]

A developer with some programming experience can use it to reconsider the responsibilities of different parts of a game. It is not necessary to implement every pattern in a new project. Choose one in response to an actual problem.

Try this: construct an enemy that can patrol, investigate and attack. Write a clear account of when it changes between those behaviours. Then consider whether an explicit representation of its state makes the implementation easier to understand and test.

The free online edition makes this a particularly accessible starting point for programmers who already know the fundamentals of a language. A person learning programming for the first time will still benefit from a beginner course and practical exercises.

### Game Engine Architecture — Jason Gregory

Gregory's work examines the technologies and responsibilities of substantial game engines. Its fourth-edition first volume concerns foundations and core technologies. [^6]

It is a more demanding technical reference than the preceding recommendation. It is particularly useful for a programmer who wants to understand what an engine is doing rather than merely call its facilities.

Try this: investigate the lifecycle of one resource in your chosen engine. Find out when it is loaded, how it is referenced, which systems use it and when it can be discarded. Compare what you learn with the architectural concepts in the book.

Please don't feel obliged to write your own engine before you make your first game. Understanding the engine you have chosen can help you make much better decisions about what it can afford.

## Learn about production before committing several years

### Blood, Sweat, and Pixels — Jason Schreier

Schreier's reporting on ten game projects offers a different kind of education. [^7] It is concerned with the circumstances of development rather than teaching a particular programming or design technique.

Read it with questions about your own project in mind. Which assumptions remain unsettled? Which commitments would become difficult to change after substantial content production? What is the team going to do if it discovers that the intended game requires much more time or money than anticipated?

Try this: write down three things your project cannot yet demonstrate. Decide which of them can be tested cheaply and which could invalidate a large amount of planned work. Investigate the latter before committing the resources needed for that work.

### The Making of Prince of Persia — Jordan Mechner

Mechner's development journals provide another valuable perspective: the ordinary decisions involved in pursuing a creative project before its eventual significance is known. [^8]

A developer can learn from the form of the book as well as its subject.

Try this: maintain a brief journal of your own project. Record the problem you were trying to solve, what you changed and what happened. Distinguish the observation from your explanation of it. When the project changes direction, the journal can help you understand why.

Don't turn the journal into a second project that keeps you from the first. Its value lies in preserving useful information about the decisions you are making.

## A reading order for your first game

If design is your main interest, I'd begin with *Game Design Workshop*, then keep *The Art of Game Design* nearby when you have a problem to reconsider. When your action game has a move somebody can test, bring in *Game Feel*.

For a programmer, begin with a small playable project and *Game Programming Patterns*. Turn to *Game Engine Architecture* when you have a reason to investigate the underlying technology. Consult current engine documentation for implementation details, because APIs and supported platforms can change.

Read a production history in between those exercises. Schreier is an excellent reminder that a project needs rather more than technical competence. You should also be learning how to evaluate scope, take feedback and bring a small experience to a satisfactory conclusion.

Start with a room, a rule and somebody willing to play it. Choose the book that helps you ask a better question about that little game. You'll have a much more interesting reading experience than you would with eight unopened prototypes and a perfectly organised bookshelf.

[^1]: Jesse Schell, [The Art of Game Design, third edition](https://www.routledge.com/The-Art-of-Game-Design/Schell/p/book/9781138632059), publisher record identified by ISBN.
[^2]: Tracy Fullerton, [Game Design Workshop](https://www.gamedesignworkshop.com/), author site.
[^3]: Raph Koster, [A Theory of Fun for Game Design](https://theoryoffun.com/), official book site.
[^4]: Steve Swink, [Game Feel](https://www.routledge.com/Game-Feel/Swink/p/book/9780123743282), publisher description.
[^5]: Robert Nystrom, [Game Programming Patterns](https://gameprogrammingpatterns.com/), author-hosted online edition.
[^6]: Jason Gregory, [Game Engine Architecture](https://gameenginebook.com/), book site and edition information.
[^7]: Smithsonian Libraries, [Blood, Sweat, and Pixels catalogue and contents](https://www.si.edu/object/blood-sweat-and-pixels-triumphant-turbulent-stories-behind-how-video-games-are-made-jason-schreier%3Asiris_sil_1083850).
[^8]: Jordan Mechner, [The Making of Prince of Persia](https://www.jordanmechner.com/en/books/journals/).
