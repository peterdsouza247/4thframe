---
title: "How Do You Keep the World's Most Anticipated Game a Secret?"
slug: "how-do-you-keep-the-worlds-most-anticipated-game-a-secret"
type: "Long read"
description: "The security and organisational trade-offs of protecting an enormously anticipated game while allowing thousands of people to work together."
summary: "The security and organisational trade-offs of protecting an enormously anticipated game while allowing thousands of people to work together."
deck: "A studio needs its secrets to be difficult to steal and its tools to be easy to use."
category: "Games / Industry"
tags: ["GTA VI","Cybersecurity","Rockstar Games","Information security","Game production"]
related: ["when-the-unfinished-game-becomes-public","how-do-thousands-of-developers-build-one-game","the-development-lifecycle-of-a-blockbuster-video-game"]
cover_label: "THE ANATOMY OF GTA VI"
art: "campaigns"
---

Secrecy is easy to recommend from outside a studio. Inside it, an artist needs assets, a translator needs dialogue, a tester needs a build and a distribution partner needs details of the product. The difficulty is making sensitive information useful to the right people without making it indiscriminately available.

Rockstar did not keep GTA VI entirely secret until launch. Its first trailer appeared in December 2023 and a succession of carefully timed announcements followed. There were also two prominent occasions on which the timing was not of its choosing: the September 2022 intrusion and the premature appearance of the first trailer in December 2023. [^1] [^2]

The distinction between an authorised announcement and an unauthorised disclosure is essential. A publisher is not trying to prevent the world from knowing about its product forever. It is trying to retain a meaningful choice about when and how information becomes public.

[TOC]

## The people who need to know

A localisation specialist needs dialogue. A platform partner needs a build to assess. An animator needs information about the characters' movements. A marketing team needs approved footage. None necessarily needs access to every internal document and source repository.

The principle of least privilege is an attempt to reconcile access with responsibility. NIST's zero-trust architecture guidance emphasises that access decisions should be based on appropriate verification rather than automatic trust in a network location. [^3] Applied to a hypothetical studio, the objective would be to provide the necessary access to a resource for the appropriate period and to revoke it when it is no longer necessary.

That requires organisational understanding. If permissions are so cumbersome that staff cannot perform ordinary work, the security arrangements are imposing a real production cost. If access is granted indiscriminately to avoid such delays, the company is increasing the possible consequences of a compromised account. Usable identity management, appropriate access reviews and support for legitimate collaboration matter as much as the existence of a policy.

## A trailer is a product of its own

The public sees a finished video. Behind it are creative decisions, revisions, approvals, music arrangements, translations and publication schedules. The more organisations involved in an announcement, the more important it is that responsibilities and release timing are clear.

The first GTA VI trailer was officially published on 4 December 2023, earlier than intended after a leak. [^2] The public still received the announcement, but an important aspect of the launch plan had been taken out of the company's hands.

A sensible organisation can prepare for this possibility without assuming every disclosure is inevitable. It can identify who authorises the response, how the accuracy of public statements is checked and whether an embargoed announcement should be brought forward. Staff should not have to improvise the reporting chain while an incident is in progress.

## Security is also a working-conditions question

In 2024, reporting on a Rockstar staff communication identified security and productivity as reasons for a return to five days a week in the office. [^4] The Independent Workers of Great Britain's game workers union objected, raising concerns involving health, care responsibilities and working arrangements. [^5]

Both the security problem and the human consequences deserve serious attention. Physical proximity is not a complete security architecture, and remote work is not proof of inadequate protection. Different arrangements have different costs, and a company ought to evaluate whether the measures it adopts address the actual risks. The published accounts do not provide enough evidence for an outsider to determine Rockstar's complete threat model or the effectiveness of its controls.

There is another reason to care about the relationship between a company and its employees. People need to feel comfortable reporting a mistaken disclosure or a suspicious event promptly. A culture in which every mistake is treated as a moral failing can make an incident more difficult to discover and contain.

For a small developer, the lessons are modest: protect accounts, grant appropriate access, know where sensitive material resides and establish a sensible policy for external collaboration. Do not confuse secrecy with distrust of everyone making the game.

Security is part of the production environment, and should be judged accordingly: by the information it protects, the work it enables and the burdens it imposes on the people doing that work.

[^1]: TechCrunch, [Rockstar Games confirms GTA 6 footage leak](https://techcrunch.com/2022/09/19/rockstar-games-confirms-gta-6-footage-leak/), 19 September 2022.
[^2]: The Washington Post, [Grand Theft Auto 6 trailer releases early after leak](https://www.washingtonpost.com/entertainment/video-games/2023/12/04/grand-theft-auto-6-trailer/), 4 December 2023.
[^3]: NIST, [Zero Trust Architecture](https://www.nist.gov/publications/zero-trust-architecture), SP 800-207, 2020.
[^4]: Bloomberg reporting via Fortune, [Rockstar Games calls off remote work](https://fortune.com/2024/02/28/rockstar-games-remote-work-grand-theft-auto/), 28 February 2024.
[^5]: IWGB, [Game workers forced back to office oppose decision from Rockstar](https://www.iwgb.org.uk/rockstar-games-mandatory-office), 2024; union statement.
