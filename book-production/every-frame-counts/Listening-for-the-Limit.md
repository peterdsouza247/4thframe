# Every Frame Counts: The Illusion of Speed

## Chapter 8 — Listening for the Limit

Peter Brendan

*Working manuscript draft, second batch, 7 December 2026. The opening lap, signal mappings and numerical examples are illustrative. Developer accounts are attributed; no listening test, device comparison or performance improvement is invented.*

The tyres begin to complain before the car looks particularly sideways.

In the corner we are imagining, a change in their sound gives the player a reason to ease the steering. The picture still seems recoverable. By the time a large slide would be obvious, part of the opportunity to make a small correction might already have passed.

The game has told the player something about a calculation they cannot see.

This is a considerable part of a racing game's work. A simulated car may contain changing loads, wheel speeds, contact conditions and forces at several points. A player on a sofa has a screen, some speakers and whatever the controller can communicate. Most of the vehicle has to introduce itself through those few channels.

*Gran Turismo 7* makes the informational purpose explicit in its online manual: its tyre-squeal volume setting is described as helping the player judge grip.[1] An adjustable sound effect is doing more than contributing to the atmosphere. It helps decide which part of the car's behaviour reaches the driver.

### A sound needs something to mean

An engineer building our imaginary racer could attach a looping squeal to any sufficiently sharp turn. The result might sound busy. It would tell the player little about whether the tyres were coping.

A more informative design could use the state of the tyre model: slip, load, road contact and surface type, for example. Changes in those inputs would shape which sound plays and how it changes. The mapping needs to be chosen and tuned; there is no rule that says a simulation variable is already a sound.

Consider two versions of the same prototype. Both produce an equally loud squeal during a large slide. In one, the sound grows in a consistent way as the selected tyre state approaches that slide. In the other, it begins only after the car is already far outside the intended line.

The first offers a cue during the approach. The second announces an outcome. Either may have a place, but they provide different information. A player who can recognise the approach has an earlier opportunity to make a decision.

Now give the prototype four tyres and several sounds. A single loudest-wheel rule might conceal what the others are doing. Simply adding every sound at full level could make the whole car an undifferentiated protest. The designer must decide which distinctions matter and how to preserve them in a mix.

This is an engineering problem with an audible result. The car can have a detailed internal state and still explain it badly.

### Recording is the beginning

Real tyres are not generated from a convenient volume slider. They produce sound through contact with the road, and the recording environment contains far more than the one thing a game needs at that instant.

Polyphony Digital's 2024 sound presentation documents tyre recording in cooperation with manufacturers.[2] That gives us a concrete production task: obtain usable material from a real process. It does not, on its own, establish every rule by which the game later selects and blends those recordings.

Our prototype would still need a path from a changing state to the right part of its sound library. At one speed and surface condition, it might blend between quieter rolling sound and a more stressed tyre layer. At another, it might need different source material. A sudden change in the controlling parameter could require smoothing to avoid an obvious jump between recordings.

These are possible implementation choices, rather than a reconstruction of Polyphony's system. They show why recording a convincing sound and making it behave convincingly are separate achievements.

The same distinction appears in Turn 10's public framing of *Forza Motorsport 3* audio. Mike Caviezel and Greg Shaw's 2010 presentation description connects capture, physics control, tools and implementation.[3] A car recording has to become material that responds to a car being driven.

For the player, that responsiveness helps turn a sound from decoration into something learnable. It has a relationship to an action and to what happens next.

### The engine can drown out the explanation

A race is an unhelpfully crowded place for a quiet warning.

The engine, transmission, surrounding cars, surface impacts and music compete for the same listener. A cue can be present in the audio engine and effectively absent from the player's understanding because another sound conceals it.

Nick Wiswell and Chase Combs describe this problem in the published outline of their *Forza Motorsport 6* mixing talk: a dense race-day soundscape must still leave critical tyre feedback audible.[4] Their stated challenge is more useful than a general demand for better sound. It identifies two desirable results that can interfere with each other.

In our prototype, solving that conflict might involve changing relative levels, separating the useful cue by frequency, reducing another layer at the relevant moment or offering clearer user controls. Each choice has consequences for the overall character of the race.

Making everything louder is a poor solution to a problem caused by everything being loud. The player needs a distinction they can hear.

The manual's separate tyre-squeal control is therefore an interesting design choice. It gives the player some influence over which information is prominent. The resulting mix may depart from the literal level a microphone would capture inside a particular car. That does not automatically make the cue less useful; literal reproduction and usable feedback are related ambitions with different tests.

### The sophisticated path can be the wrong one

There is a revealing sequence in Polyphony's 2024 presentation. After a first attempt at routing sounds through an Ambisonics system, a slide attributes a complaint about the player engine's blurred sound to sound designer Masao Kimura. A later routing diagram separates the player's engine from that Ambisonics path.[2]

Ambisonics is a way of representing a spatial sound field. We do not need its mathematics to follow the production decision: a broader audio-system ambition had to accommodate a sound whose clarity mattered in its own right.

The slides document a particular problem and a revised arrangement. They do not let us reconstruct a private meeting or claim that every listener experienced the same issue. The engineering lesson is the visible trade-off. Routing different sounds differently can preserve a distinction that a more uniform system loses.

That matters for a book about racing games because a player is constantly extracting meaning from a crowd of effects. The number of audio channels is less revealing than whether an approaching rival, a gear change or a developing loss of grip remains intelligible when the race becomes busy.

### A wheel can be strong and say less

Force feedback adds another route from simulation to player. Instead of only hearing or seeing a response, the player feels torque at the steering wheel. That torque can change as the simulated steering system and tyre interaction change.

It still has to pass through a device with finite capabilities and settings. A large range of calculated forces can be scaled into the smaller range the wheel is asked to produce. Choose the scaling poorly and different large requests all reach the same maximum output.

iRacing's calibration documentation calls this clipping and explains that it loses force-feedback resolution when the wheel cannot represent an additional demand.[5]

Imagine a simple output channel with a maximum of ten arbitrary units. Three moments in our invented corner request twelve, fifteen and eighteen after gain has been applied. A hard limit delivers ten for all three. The signal feels strong but no longer distinguishes those moments.

Reduce the gain so the same underlying changes map to four, five and six, and the channel can preserve their differences. This teaching example is not a recommended wheel setting, a torque measurement or a claim that lower gain always gives a better experience. It illustrates why strength and information can come apart.

A different mapping might improve small cues on one device while compressing larger changes. Filtering might remove unwanted chatter while also softening an event the player wanted to feel. The whole path matters, including the game, the wheel's own settings and the hardware response.

This gives us a better question than which wheel feels heaviest: which changes can the player distinguish, and which of those changes help them drive the car the game actually simulates?

### Vibration needs a vocabulary

A vibrating gamepad cannot reproduce a steering wheel's sustained directional torque in the same way. It can still communicate events or changes through patterns the player learns.

For our prototype, we might use a short pulse for a kerb contact and a different, sustained pattern for a selected slipping condition. The success of the design would depend on whether those patterns remain distinguishable during play. Two meaningful events mapped to the same indiscriminate buzz may feel energetic while explaining little.

The mapping also needs to remain honest about what it represents. A rumble derived from a rear-wheel slip estimate is an engineered cue to that estimate. It is not the driver's body experiencing the actual sideways acceleration of a car.

This leaves room for different ambitions. One game might emphasise readily recognised events. Another might preserve subtler variation in a continuous signal. A more elaborate mapping is only useful if its distinctions survive the hardware and the circumstances in which the player receives them.

Nor should an important cue become available only through one sensory channel. A player may use a controller without the relevant effect, turn vibration down or be unable to hear a quiet tyre layer. The design can offer related visual or audible information without pretending that each channel delivers exactly the same sensation.

### The camera chooses a witness

The camera decides which relationship the eye can follow.

A view fixed tightly to the car body makes the road move around that body. A view stabilised differently can make the body's motion more obvious. A chase camera may reveal the angle between the car and its path while changing the apparent scale and timing of that movement. None gives an unmediated view of the underlying numbers.

Suppose our prototype follows the vehicle's heading with a small delay. The car can begin rotating before the camera fully catches up. That may help communicate the movement. Too much delay could make the same correction difficult to judge. A body roll that helps one player read the tyres might distract another from a braking marker.

This is why camera shake should not receive automatic credit for realism. It can make an impact conspicuous and can also interfere with seeing where to go. The right amount depends on what information the event needs to convey and how quickly control must continue afterwards.

The camera belongs in the feedback discussion because it can change the apparent meaning of an unchanged vehicle response. A comparison between driving models becomes unreliable if one game is viewed from a stable cockpit and another through an aggressively moving chase view, with no account of that difference.

### A short delay can change the conversation

The player is part of a loop: act, receive a cue, adjust. The cue's timing affects the next adjustment.

In an illustrative prototype, the vehicle state is updated several times while an audio control value is refreshed less often and then smoothed. The sound therefore follows a processed version of the state. Smoothing can prevent an ugly jump, but a heavily delayed cue may describe a condition that the driver has already changed.

The player might then add a correction in response to old information, hear a later change, and correct again. A feedback channel can contribute to a difficult control loop even when each individual effect sounds pleasant in isolation.

An engineer can inspect that timing by recording the simulated event and the output command on the same clock. A player-facing experiment would need to go further and measure what was actually heard, seen or felt. A software timestamp alone cannot establish the delay at someone's hands.

![Illustrative paths from vehicle state to player cues and the next input](figures/feedback-paths.png)

*Figure 8.1. A proposed feedback design, not a commercial engine diagram. Audio, wheel or gamepad output and camera response each transform selected parts of the vehicle state. Their combined information informs the next input. No measured latency or equivalence between devices is implied.*

### Hearing a reason to change

Return to the tyre sound at the start of the corner.

Its value depends on a chain of decisions. The simulated condition must produce a meaningful change in the cue. That change must survive the mix and the output device. It must arrive while there is still a useful decision to make. The player must be able to connect it to what the car does.

A recorded comparison could investigate those relationships, but it would need the car, track, game version, assists, camera, audio settings and device configuration to be stated. Without them, a claim that one setup teaches more than another may simply describe two different experiences.

The strongest feedback system is not necessarily the one that produces the largest sensation. It is the one whose distinctions remain useful when the player needs them.

The tyres complain. This time the sound is part of the driving, rather than an accompaniment to discovering where the wall is.

### Chapter notes

1. Polyphony Digital, [Gran Turismo 7 Online Manual, Options](https://www.gran-turismo.com/us/gt7/manual/option/01), Sound Volume, Tire Squeals; checked through the indexed official text on 7 December 2026. Establishes the manual's stated purpose of the control, not a measured learning benefit or the exact mapping used by every game version.
2. Polyphony Digital sound team, [Gran Turismo 7: Sound Design of the Real Driving Simulator](https://cdn.polyphony.co.jp/GDC_2024_GT7_SOUND.pdf), GDC 2024, slide 36 on tyre recording and slides 66–76 on spatial-audio trials and final routing. Slides 36, 67, 75 and 76 were visually inspected. The chapter paraphrases the documented clarity problem without reconstructing dialogue or an unobserved meeting.
3. Mike Caviezel and Greg Shaw, Turn 10 Studios, [Forza Motorsport 3 Audio: Design, Process and Pipeline](https://gdcvault.com/play/1013160/Forza-Motorsport-3-Audio-Design), GDC Canada 2010. Only the published session description is used for its stated capture, physics-control and tools questions; it is not presented as a reviewed transcript or proof of a particular algorithm.
4. Nick Wiswell and Chase Combs, Turn 10 Studios, [Simulating the Race Day Experience: Mixing Forza Motorsport 6](https://gdcvault.com/play/1023324/Simulating-the-Race-Day-Experience), GDC 2016. Published session description, identifying the balance between race-day density and useful tyre feedback. The prototype mix choices in this chapter are original examples.
5. iRacing, [Controller Setup and Calibration](https://support.iracing.com/support/solutions/articles/31000133335-controller-setup-and-calibration), Force Feedback, page marked modified 9 September 2025, accessed 7 December 2026. Used for the definition and informational cost of clipping. The ten-unit channel and gain example are original; no hardware purchasing recommendation or comparison test is implied.
