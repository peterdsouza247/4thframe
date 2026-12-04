# Interlude — The Moment the Illusion Breaks

An opponent has raised their weapon. The player recognises the movement and chooses an appropriate response. The game pauses for a fraction of a second, then resumes with the attack already in progress.

There are several possible explanations for the pause. A renderer may have been preparing a resource, a simulation task may have taken too long or something may have been introduced into the scene at an unfortunate moment. The player does not need to identify the cause to know that their opportunity to respond has changed.

It is worth considering the incident as an engineering problem without forgetting what made it matter. A graph showing an unusually long frame provides useful evidence about the symptom. A trace showing what the software was doing can identify a possible cause. The design supplies the account of why that particular interruption is important: it occurred when the player was attempting to exercise a skill the game had taught them.

An apparently technical correction can therefore preserve an artistic achievement. The ability to read a movement and respond at a useful moment is part of the relationship the game has established with the player. Keeping that relationship dependable is one of the responsibilities of the software.

The inverse applies as well. Perfectly consistent frame intervals are not a guarantee of an enjoyable encounter. The player may have been offered a thoroughly uninteresting decision at exactly the right time.

![Intention, rules, presentation and evidence of a failure](illustrations/ff-book-diagnosis.svg "Original conceptual illustration")

This is why the engineering chapters distinguish the intended behaviour of a system from evidence about the implementation. It is useful to be able to reproduce a failure, locate its cause and establish that a correction preserves the other properties the game depends upon. It is equally useful to know whether those properties belong to an experience worth preserving.
