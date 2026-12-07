# Every Frame Counts

## Chapter briefs and writing batches

Peter Brendan, working editorial dossier, 6 December 2026

These briefs precede the sample drafts. Every chapter has an opening situation, central question, evidence plan, technical explanation, possible figure and intended reader takeaway. Evidence marked as a lead still needs investigation. A proposed experiment is not a report that it has been performed.

The reading order remains the sixteen-chapter order in each book. The writing order below groups connected arguments so that explanations can be developed once and reused through short references. Chapter numbers are stable editorial identifiers.

## Writing order

| Batch | Chapters to develop together | Shared work and boundary | Result |
|---|---|---|---|
| 1. Two primary samples | Fighting F5; racing R12 | Complete these briefs first. Test practical instruction in F5 and the connection between engineering and personal enjoyment in R12. | Just Out of Reach and Permission to Crash, the two sample drafts accompanying this dossier. |
| 2. Distance, punishment and pressure | F5, F6, F7, with F8 as the bridge | Use one example fighter pair and a common timeline vocabulary. F5 owns missed attacks and distance; F6 owns punishment after blocking; F7 owns continued pressure. F8 introduces the opponent's adaptation. | A connected account of creating, recognising and using an opening. |
| 3. Grip, weight and feedback | R5, R6, R8, supported by R4 and R7 | Use one hypothetical corner, one unit convention and a shared vehicle model. R5 owns tyre behaviour; R6 owns load transfer and dynamic response; R8 owns the evidence available to the driver. | A physical explanation that remains connected to control and sensation. |
| 4. Commands, contact and character | F3, F4, F1, F2 | Establish input and collision vocabulary before finalising character studies. F1 owns attraction; F2 owns game plan; F3 owns commands and states; F4 owns contact and presentation. | Character studies supported by a dependable technical foundation. |
| 5. Speed, viewpoint and road | R1, R2, R3, R4, R7 | R1 owns speed cues, R2 rendering and viewpoint constraints, R3 overhead/shared-screen control, R4 devices and car familiarity, R7 route design and changing surfaces. | The perceptual and spatial foundations of the driving experience. |
| 6. Converting the advantage | F9, F10, F11, F12 | Reuse the exchange from batch 2. F9 owns conversions; F10 the next knockdown; F11 spending decisions; F12 spatial alternatives in 3D. | An opening grows into a round without another introduction to frame data. |
| 7. Rivals, pursuit and contact | R9, R10, R11, R12 | R9 owns AI decisions; R10 pursuit/world preparation; R11 stakes and progression; R12 collision consequences. Do not explain all of Most Wanted's handling or all of Burnout's camera again. | A race becomes an experience with a purpose beyond following a line. |
| 8. Shared events, trustworthy records | F13; R13, R14 | Share internal research notes about time, prediction and reproducibility. Write separate explanations suited to fighting exchanges and racing contact. R14 owns lap validity and replay representation. | Two distinct accounts of trust; neither book requires the other. |
| 9. Learning, fairness and competition | F14, F15, F16 | F14 owns diagnosis and practice; F15 rules and evidence for balance; F16 preparation and adaptation in competition. | A practical route into competition, with professional play treated realistically. |
| 10. Production and real-world transfer | R15, R16 | R15 owns the work and arrangements behind a car collection; R16 owns evidence about learning transfer. | A conclusion connecting software, people and opportunities. |
| 11. Openings, endings and continuity | Both books' introductions and endings; all chapters | Write final book openings after the chapters exist. Remove repeated explanations and unsupported transitions. | Two complete books with distinct arcs and a consistent authorial voice. |

Batch membership identifies related work rather than a requirement to draft every chapter in that batch simultaneously. Where a chapter appears again, revisit the same draft; do not create a duplicate.

## Evidence and voice rules

Use five evidence categories in the working notes: documented developer account; published rule or versioned patch note; directly observed and recorded behaviour; explanatory model; Peter's supplied recollection. Keep observations and implementation inferences separate. Record platform and revision where a claim depends on them.

The sample chapters use linked chapter notes. Their numerical and architectural examples are explicitly illustrative. They do not claim a hands-on test session or access to commercial source code. Before publication, add versioned demonstrations where specified below, complete the historical checks, and test the practical exercises.

The voice combines Peter's software-engineering curiosity with the reasons he enjoys playing. Keep personal scenes within the details he supplies. There is no invented arcade visit date, dialogue with his brother, score, favourite MK11 main, or claim that he played a particular Burnout mode.

# Not Pulling Punches

## Part I: Choosing a Fighter

### F1. The Fighter You Pick Before You Know Why

- **Opening situation:** Peter is drawn to Scorpion and Johnny Cage in Mortal Kombat, and to Dhalsim and Sagat in Street Fighter II, before analysing a move list. Use his stated impressions without staging an undocumented arcade scene.
- **Central question:** How does a fighter invite us to choose them before we know how they work?
- **Evidence:** Peter's recollections; original character art, animation references and attributable developer accounts to locate. Check claims about digitisation, drawn animation and production methods by title and edition.
- **Technical explanation:** Silhouette, motion readability, sound, visual priority and the connection between an animation's identity and its gameplay role. Explain production choices only where documented.
- **Possible figure:** One original silhouette-and-motion study showing what can be understood before labels or effects are added.
- **Reader takeaway:** Describe what attracts you to a character and what information their presentation communicates. Leave their winning strategy to F2.

### F2. A Character Is a Plan

- **Opening situation:** A character demonstration moves from an exciting signature attack to the situations in which the presenter wants to use it.
- **Central question:** How does a set of moves become a coherent way to win?
- **Evidence:** Official MK11 and MK1 Kombat Kast episodes; the official Scorpion breakdown is an initial source. Select further episodes and timestamps, then distinguish preview intention from released behaviour.
- **Technical explanation:** Range coverage, mobility, pressure, resource requirements, counters and deliberate weaknesses. Connect moves through their effects on future positions rather than catalogue damage values.
- **Possible figure:** A character's plan mapped across far, middle and close range, with a weakness at each transition.
- **Reader takeaway:** Build a simple plan for a character and recognise its limitations. F1 owns visual appeal; F11 owns detailed resource valuation.

### F3. I Pressed the Button

- **Opening situation:** In an original exchange, the input history records a punch during recovery, but the fighter cannot yet execute it. A numbered buffer example later changes the outcome.
- **Central question:** What must happen between a physical press, a recognised command and an action becoming legal?
- **Evidence:** Unity Input System 1.11.2 event documentation; Capcom command and cancel lessons; the CE202203 Dan command-priority change; the official SF6 control manual. Indexed primary text is identified where direct retrieval failed. Named-game captures remain outstanding.
- **Technical explanation:** Press versus hold, event/update timing, ordered command recognition, ambiguous-command priority, recognition history versus execution buffer, expiry and state permissions, selective cancellation and presentation delay. Reserve combination strategy for F9 and network handling for F13.
- **Possible figure:** A native three-column table compares requests at ticks 8, 10 and 12 under a deliberately specified three-check buffer. It is an original policy, not retail frame data.
- **Reader takeaway:** Distinguish a missing press, unrecognised motion, expired request, denied transition and delayed picture. Drafted in batch four; narrated teaching without an assigned exercise.

### F4. The Punch Has Two Shapes

- **Opening situation:** In an original example, an apparent brush against a jaw misses while contact with a vulnerable arm extension registers. The closing returns with the action state made explicit.
- **Central question:** Which representations decide contact, and how should the picture explain their verdict?
- **Evidence:** Capcom SF Seminar lessons on boxes, attack composition and hitstop; the dated CE202203 Dan hitbox, hurtbox and impact-pause changes. Indexed primary text checked; no debug capture or extracted commercial geometry is claimed.
- **Technical explanation:** Visible pose versus hit, hurt and body regions; active intervals; eligibility, guarding and protection rules; original duplicate-hit and simultaneous-resolution designs; impact events, hitstop and readable feedback. Keep spacing tactics in F5 and combo permissions in F9.
- **Possible figure:** Original greyscale three-instant punch schematic, separating pale vulnerable coverage, hatched active strike and a dashed body region. It is authored for explanation, not captured game data.
- **Reader takeaway:** An apparently odd contact needs the geometry, action time and eligibility rule; a screenshot alone cannot reveal all three. Drafted in batch four, with no universal collision architecture asserted.

## Part II: Taking the Advantage

### F5. Just Out of Reach

- **Opening situation:** In an explicitly illustrative exchange, a fighter retreats a fraction, an attack misses, and a response lands before the attacker can defend.
- **Central question:** How can you create an opening without attacking first?
- **Evidence:** Maj's original Footsies Handbook chapter 1; Capcom's attack lessons and balance notes; the 26 May 2020 MK11 note about Noob Saibot's Dark Push. The sample uses a toy timing example, not invented move data. Add a versioned MK11 demonstration before publication.
- **Technical explanation:** Relative distance, moving vulnerable regions, remaining commitment and the time required to recognise, move and connect. Distinguish reacting, anticipating and catching a later voluntary action.
- **Possible figure:** A hypothetical timing budget alongside the interval during which a target can actually be reached.
- **Reader takeaway:** Identify one realistic whiff-punish opportunity and practise recognising both its presence and its absence. Block punishment and sustained pressure belong to F6–F7.

### F6. You Blocked It. Now What?

- **Opening situation:** The same blocked attack is punished at close range and escapes at greater distance.
- **Central question:** Why does an apparently unsafe move sometimes get away with it?
- **Evidence:** Official advantage/disadvantage explanations and versioned move properties; a measured training example showing spacing and pushback.
- **Technical explanation:** Blockstun, recovery, startup conventions, pushback and reach. Specify whether a response connects before guard becomes available; avoid a universal inequality that ignores frame-counting conventions.
- **Possible figure:** Two timelines with the same frame disadvantage but different distances after blocking.
- **Reader takeaway:** Choose a dependable block punish for a specific situation. Refer to F5's timing vocabulary rather than reintroduce attack phases.

### F7. Whose Turn Is It?

- **Opening situation:** In an explicitly illustrative exchange, a defender's attack begins during a gap and is struck before it can connect.
- **Central question:** Which actions are prevented, which are permitted but lose, and which work only against a selected continuation?
- **Evidence:** Capcom's Hour 12 lesson (indexed primary text), Infil's original terminology definitions and the SFV Champion Edition manual's V-Reversal permission. Retail sequence captures remain outstanding; no footage is represented as tested.
- **Technical explanation:** Continuous blockstun, an ordinary challenge caught on startup, a larger interruptible gap, range, resource defences and stopped or delayed pressure. F6 owns recovery punishment; F8 owns deeper conditioning and prediction.
- **Possible figure:** Figure 7.1 now compares follow-ups scheduled at -1, 3 and 8 with an ordinary challenge reaching at 5. Zero is the end of the initial blockstun; only that initial restriction is shaded. All values are invented and same-tick resolution is excluded.
- **Reader takeaway:** Diagnose an absent action separately from an accepted action that lost. Advantage constrains a decision without assigning an unconditional turn. Drafted in batch two; teach through narrated examples rather than assigned exercises.

### F8. They Knew You Would Jump

- **Opening situation:** Two illustrative fireballs encourage a jump; the next projectile never comes and an uppercut answers the approach.
- **Central question:** How do credible threats make particular responses attractive without determining another player's decision?
- **Evidence:** Maj's original handbook chapters 1 and 5; Capcom's dated SF6 introduction and official control manual. The handbook's linked match footage remains unreviewed and is not described as observed. Versioned named-game captures are still required.
- **Technical explanation:** Zoning, anti-air coverage, conditional commitments, preparation, reads versus reactions, conditioning and aerial variation. A short Modern-controls passage separates command cost from choosing the right action. Keep the earlier frame timelines in F5-F7; reserve detailed input recognition for F3 and character plans for F2.
- **Possible figure:** A native three-column coverage table now compares projectile commitment, waiting for a jump and intercepting ground movement with possible answers and their failure conditions. It is an illustrative matchup, not a universal payoff matrix.
- **Reader takeaway:** Earlier choices help create a later opportunity, but the opponent can refuse the expected response. A successful counter alone does not prove a read or reaction. Drafted in batch three, with narrated teaching and no assigned exercise.

## Part III: Changing the Rules

### F9. One Hit Was Only the Beginning

- **Opening situation:** A player lands the opening they wanted but fails to turn it into dependable damage.
- **Central question:** How did individual attacks become systems of connected actions?
- **Evidence:** Capcom's original cancel lessons; sourced development history; versioned demonstrations of a link, cancel and string. Research origin claims before including them.
- **Technical explanation:** Hitstun, permitted interruptions, buffered sequences, juggle rules, scaling and hit confirmation. Reuse the opening from F5 without retelling its spacing lesson.
- **Possible figure:** Two attacks linked through recovery versus an attack interrupted by a legal cancel.
- **Reader takeaway:** Understand why a conversion works and choose reliability appropriate to the situation. Resource choices belong to F11.

### F10. The Trouble with Getting Up

- **Opening situation:** A knockdown ends the combo but leaves the defender facing another decision.
- **Central question:** How do games make recovery from disadvantage interactive?
- **Evidence:** Official wake-up tutorials and two contrasting, versioned rulesets. Identify whether defensive options vary with resources, direction or knockdown type.
- **Technical explanation:** Wake-up timing, meaty attacks, throws, invulnerability, defensive reversals and recovery choices. Explain okizeme after the situation is understandable.
- **Possible figure:** A wake-up timeline with two attacker choices and the defensive responses each threatens.
- **Reader takeaway:** Build a small defensive plan instead of treating every knockdown as the same event. F7 already owns ordinary pressure gaps.

### F11. Spend It Now or Save the Round

- **Opening situation:** Two conversions offer different damage, position and resource costs.
- **Central question:** What makes a reward valuable in the context of the whole round or set?
- **Evidence:** MK11 resource rules and another deliberately chosen economy; recorded situations with health, time and meter visible. Obtain authoritative version details.
- **Technical explanation:** Finite resources, regeneration where applicable, guaranteed versus uncertain damage, corner position and future options. Hypothetical payoffs are labelled assumptions.
- **Possible figure:** A comparison of two choices that trades immediate damage against position and remaining resources.
- **Reader takeaway:** Explain why the largest combo can be a poor choice without confusing one illustrative calculation with optimal play.

### F12. When the Fight Stepped Sideways

- **Opening situation:** An attack that covers forward space fails against a lateral movement.
- **Central question:** How does another direction of movement change the contest over space?
- **Evidence:** Official Tekken and Virtua Fighter movement and tracking explanations; developer accounts and controlled demonstrations to select.
- **Technical explanation:** Facing, tracking, alignment, lateral avoidance and the cost of committing to movement. Use other formats only for brief comparisons with the same question.
- **Possible figure:** Top-down paths showing an attack's forward coverage, a sidestep and a tracking response.
- **Reader takeaway:** Recognise why a 2D ground-game rule may require revision in a 3D fighter. F5 remains the owner of the basic spacing explanation.

## Part IV: Learning to Win

### F13. The Opponent Across the World

- **Opening situation:** The remote player's input arrives after the local game has already displayed a result.
- **Central question:** How can an online match remain responsive when the players cannot know each other's present actions?
- **Evidence:** Michael Stallone's GDC 2018 NetherRealm rollback presentation, followed by implementation-specific documentation where available.
- **Technical explanation:** Delay, prediction, state restoration, re-simulation and presentation reconciliation. Separate simulation ticks from presented images and avoid claiming rollback removes latency.
- **Possible figure:** A late input crossing a prediction timeline, followed by restored and recomputed states.
- **Reader takeaway:** Explain what rollback improves and which network conditions it cannot abolish. Keep ranked behaviour and balance debates elsewhere.

### F14. The Match You Thought You Played

- **Opening situation:** A remembered loss to an unstoppable tactic becomes several different errors when the replay is examined.
- **Central question:** How do you turn frustration into a question that practice can answer?
- **Evidence:** A licensed or otherwise usable recorded match and permitted replay/training features; player coaching accounts to locate. The sample F5 drill provides an initial exercise to refine.
- **Technical explanation:** Observable events, action histories, repeatable setups, randomisation and separating recognition, choice and execution failures.
- **Possible figure:** One replay exchange annotated with what was visible, what was chosen and what could be practised.
- **Reader takeaway:** Leave a review session with one testable improvement. Do not repeat the full neutral lesson or imply practising a script proves match readiness.

### F15. Everybody Wants a Fair Fight

- **Opening situation:** A patch changes a familiar move and two groups of players disagree about whether the game improved.
- **Central question:** What evidence should inform balance when characters and players differ?
- **Evidence:** Official patch notes with developer explanations; carefully scoped data with population, rank and time interval identified; accessibility/control-design accounts.
- **Technical explanation:** Confounding, matchup coverage, aggregate versus conditional results and the demands preserved or altered by execution changes.
- **Possible figure:** An explicitly hypothetical aggregate win rate masking different outcomes in two groups.
- **Reader takeaway:** Assess a balance claim without treating one number or one player's anger as the verdict. F11 already owns resource valuation.

### F16. One More Set

- **Opening situation:** A player who has improved online prepares for their first organised event.
- **Central question:** What changes when learning and competing extend beyond the ranked ladder?
- **Evidence:** Rules of a named current event, organiser guidance and firsthand player accounts. Costs and professional arrangements need current, attributed examples rather than estimates invented for the chapter.
- **Technical explanation:** Format, adaptation across games, preparation, equipment/settings familiarity and preserving a useful practice-feedback loop under pressure.
- **Possible figure:** Preparation, competition and review as a short cycle, with different observations gathered at each stage.
- **Reader takeaway:** Set useful competition goals and understand the distinction between entering an event and sustaining professional play.

# The Illusion of Speed

## Part I: Making Speed Visible

### R1. The Road Was Enough

- **Opening situation:** OutRun offers the attraction of moving through a place before a reader needs an explanation of vehicle dynamics.
- **Central question:** How does a screen communicate the pleasure and urgency of travel?
- **Evidence:** Peter's recollection, original OutRun material and attributable developer accounts to locate. Later Criterion material can provide a clearly separated comparison.
- **Technical explanation:** Perspective, relative motion, near and distant reference points, scenery rhythm and audiovisual cues. Do not presume one technique explains every version.
- **Possible figure:** The same hypothetical speed with sparse distant scenery and dense nearby reference points.
- **Reader takeaway:** Notice how presentation shapes speed. R2 owns hardware budgets and R8 owns detailed feedback about vehicle state.

### R2. The Car You Couldn't See

- **Opening situation:** A racing game commits to a viewpoint that changes what the driver can judge.
- **Central question:** Which technical and design constraints determine the view the player receives?
- **Evidence:** Locate Peter's Ridge Racer documentary and timestamp; verify the game version and the claimed cause through primary accounts. The claim remains open.
- **Technical explanation:** Visibility, camera placement, clipping, rendering cost, performance targets and the effect of viewing choices on control.
- **Possible figure:** Hypothetical first-person and chase views showing what each exposes and conceals, without assigning unverified costs to Ridge Racer.
- **Reader takeaway:** Separate the fact that a viewpoint was used from evidence explaining why it was chosen. Leave general speed cues to R1.

### R3. Four Cars, One Screen

- **Opening situation:** Several steering wheels control tiny cars on a shared overhead circuit.
- **Central question:** How does a small, visible arena create immediate competition and distinctive control problems?
- **Evidence:** Peter's memory remains unidentified. Atari's Super Sprint operator's manual supports that game's independent case study: three human controls and four cars do not prove it was his game.
- **Technical explanation:** Car-relative steering, shared versus scrolling views, track occupancy and input interpretation. Research the chosen game's actual steering mapping.
- **Possible figure:** A car at four headings with the same steering input and its car-relative effect.
- **Reader takeaway:** Understand why viewpoint changes control demands as well as appearance. Do not resolve a personal memory by assertion.

### R4. The Car in the Living Room

- **Opening situation:** Gran Turismo 3's documented analogue controls and pressure-sensitive DualShock 2 buttons establish the problem of expressing a car through much smaller controls. No private visit or play session is reconstructed.
- **Central question:** How does a familiar machine become convincing through an unfamiliar input device?
- **Evidence:** Official GT3 product features; PhysX 5.6.1 commands; Microsoft XInput dead-zone documentation; GT7 update 1.31 and official controller/assistance manual text. Distinguish directly read bodies from indexed official text. Hardware comparisons remain untested.
- **Technical explanation:** Normalised requests, centre variation, continuous dead-zone remapping, static response curves versus time-based smoothing, possible speed-dependent steering, input mapping versus assistance, device range and the return path for feedback. R5-R6 own tyre forces and loading; R8 owns sensory feedback; R16 owns transfer claims.
- **Possible figure:** Original linear-versus-squared response graph after dead-zone treatment. Half usable travel maps to 0.50 or 0.25 of the chosen range; neither curve is attributed to Gran Turismo.
- **Reader takeaway:** Distinguish vehicle behaviour from the interface and assistance through which the player experiences it. Drafted in batch four; no recommended hardware purchase, calibration value or real-race readiness claim.

## Part II: Finding the Limit

### R5. Everything Happens at the Tyres

- **Opening situation:** A car stops following the intended line even though the player continues steering.
- **Central question:** What does grip mean in a model that must be computed repeatedly and tuned for play?
- **Evidence:** Public tyre/vehicle documentation and developer presentations to review; no undisclosed model is assigned to a commercial title.
- **Technical explanation:** Slip, longitudinal and lateral response, changing contact conditions and the limits of simplified models. Use stated units and assumptions.
- **Possible figure:** An illustrative tyre-force relationship with clearly labelled qualitative regions, not an invented empirical curve.
- **Reader takeaway:** Understand the modelling question behind a loss of grip. R6 owns dynamic load changes; R8 owns communicating the result.

### R6. The Weight of a Corner

- **Opening situation:** In an illustrative bend, releasing the brake changes the line despite unchanged steering.
- **Central question:** How do changing demands, wheel loads and suspension motion carry consequences between phases of a corner?
- **Evidence:** IIT Delhi's braking-load teaching, the dated iRacing setup guide, pinned PhysX 5.6.1 vehicle documentation and a published load-sensitive friction model. No commercial engine or retail telemetry is inferred.
- **Technical explanation:** Separate load transfer from literal movement of mass, and load response from combined braking/cornering demand. Explain spring and damper state, contact changes and numerical steps. Optional arithmetic uses a 1,000 kg car, 0.5 m centre-of-mass height, 2.5 m wheelbase and 5 m/s² deceleration under stated equilibrium assumptions.
- **Possible figure:** Figure 6.1 now shows front/rear support changing from 4,905/4,905 N to 5,905/3,905 N, retaining 9,810 N total. It compares equilibria, not transient suspension states.
- **Reader takeaway:** A corner has a history; a steering angle alone does not describe the car's operating condition. R5 owns tyre vocabulary and R8 owns sensing the result. Drafted in batch two; named-game examples still require versioned validation.

### R7. A Road Worth Learning

- **Opening situation:** A fictional right-hand bend opens into an immediate left; using all the first exit leaves repositioning work before the second turn.
- **Central question:** How do geometry, available information and changing conditions make a familiar route worth learning again?
- **Evidence:** Polyphony's dated GT5 notes on Trial Mountain and Laguna Seca visibility; official GT7 weather information; Codemasters' product description and Ross Gowing's 2018 interview about DR2 running-order degradation; pinned PhysX 5.6.1 road queries. None establishes a measured optimal lap or private track implementation.
- **Technical explanation:** Connected exits and carried vehicle state, sightlines, co-driver cue timing, splines versus contact surfaces, surface normals, joins, local conditions and route boundaries. R5-R6 own tyre forces and load transfer; R8 owns detailed sensory feedback. City streaming stays in R10 and collision solving in R12.
- **Possible figure:** Figure 7.1 now draws two explicitly schematic paths through the same linked bends. The independently stipulated 3.00+5.00 versus 3.15+4.70 second comparison illustrates a trade-off; its times are not calculated from the paths.
- **Reader takeaway:** A useful line depends on what comes next and on the conditions under the car. Familiarity supports adaptation rather than requiring the last attempt to be repeated unchanged. Drafted in batch three.

### R8. Listening for the Limit

- **Opening situation:** A hypothetical tyre cue offers a chance to correct before a large slide becomes visible.
- **Central question:** What makes a calculated vehicle state useful information at the player's eyes, ears and hands?
- **Evidence:** GT7's indexed official tyre-volume guidance; Polyphony's GDC 2024 slides on recordings and revised audio routing; the published descriptions of Turn 10's FM3 and FM6 talks; iRacing's calibration documentation. Full Forza talks were not reviewed and no listening/device test is claimed.
- **Technical explanation:** Mapping, masking, spatial clarity, force-feedback clipping, vibration vocabulary, camera motion and cue delay. Keep the fictional ten-unit output channel distinct from hardware torque or a recommended setting. R5–R6 own the origin of the vehicle state.
- **Possible figure:** Figure 8.1 now maps selected vehicle state through three cue paths into the next input. It is an original proposed design with no measured timing or equivalence between devices.
- **Reader takeaway:** Distinguishable, timely information can matter more than sheer intensity. Device comparisons and learning claims need stated conditions and evidence. Drafted in batch two.

## Part III: Giving the Race a Reason

### R9. The Driver Who Never Blinks

- **Opening situation:** A rival is quick alone but struggles when a car blocks its preferred line.
- **Central question:** What makes a racing opponent adaptable, readable and satisfying?
- **Evidence:** Primary AI presentations and documented difficulty systems to locate. Hidden assistance in a named game remains a research question until supported.
- **Technical explanation:** Route planning, local avoidance, overtaking, risk and pacing. Separate physical capability from decision quality and deliberate design assistance.
- **Possible figure:** A rival choosing between staying behind, passing and abandoning an unsafe move.
- **Reader takeaway:** Recognise the difference between a fast lap generator and a convincing competitor. R10 owns the broader pursuit system.

### R10. A City in the Rear-View Mirror

- **Opening situation:** A pursuit in Most Wanted forces an unexpected route change.
- **Central question:** How does the game support a moving chase through a world the player can redirect?
- **Evidence:** Most Wanted (2005) developer material and a versioned observation to obtain. Specify platform before making world or performance claims.
- **Technical explanation:** Traffic/police coordination, escalation, navigation and preparation of approaching world content. A hypothetical architecture must remain separate from a production account.
- **Possible figure:** The resources a hypothetical pursuit needs before and after an unplanned turn.
- **Reader takeaway:** See how chase design and world engineering depend on one another. Leave isolated rival behaviour to R9.

### R11. One Last Corner

- **Opening situation:** A race in Carbon makes a late mistake expensive because of the surrounding stakes.
- **Central question:** How do risk and progression give a driving action meaning beyond its immediate execution?
- **Evidence:** Original Carbon documentation, developer interviews and one version-specific mode example to select. Confirm Peter's recollections before constructing a personal scene.
- **Technical explanation:** Event rules, progression state, recovery opportunities, readable stakes and persistent consequences. Avoid treating narrative excitement as evidence of a particular handling algorithm.
- **Possible figure:** A short event sequence showing how a choice changes the next opportunity and its cost.
- **Reader takeaway:** Distinguish the mechanics of driving from the rules that make a particular race matter. R12 owns collision as a deliberate objective.

### R12. Permission to Crash

- **Opening situation:** Begin with Peter's stated enjoyment of Burnout 3 with his brother, then consider an explicitly illustrative moment when contact is a useful choice.
- **Central question:** What must change when a racing game invites players to cause the event they normally avoid?
- **Evidence:** Alex Ward's February 2004 interview; the official PS2 manual; Criterion's later Alpine account and vehicle-feel presentation. Sample sources support mechanics and documented aims; they do not expose the complete internal collision system.
- **Technical explanation:** Detecting contact, resolving physical motion, interpreting a gameplay event, presenting damage and returning control. Use a labelled conceptual model; distinguish Race, Road Rage and Crash events.
- **Possible figure:** Parallel consequences of one hypothetical impact: physical response, rule evaluation and presentation, converging on a readable result.
- **Reader takeaway:** Understand why an enjoyable crash requires coherent rules and feedback as well as spectacle. R13 owns online disagreement; R1/R8 own detailed camera and speed explanations.

## Part IV: Beyond the Screen

### R13. Two Versions of the Same Crash

- **Opening situation:** Two drivers' recordings disagree about who occupied the same patch of road first.
- **Central question:** How can an online race decide and explain contact when information arrives late?
- **Evidence:** Primary racing-network talks and named implementation accounts to locate; an illustrative model can precede a verified commercial case.
- **Technical explanation:** State ownership, interpolation, prediction, reconciliation, contact sensitivity and communication of an authoritative result.
- **Possible figure:** Two local views and an agreed simulation history of one hypothetical collision.
- **Reader takeaway:** Explain why a plausible local picture can differ from the race's decision. Do not assume fighting-game rollback is the default racing solution.

### R14. The Last Thousandth

- **Opening situation:** A tiny apparent improvement raises the question of whether two laps were measured under comparable conditions.
- **Central question:** What makes a recorded performance reproducible and trustworthy?
- **Evidence:** Public timing, replay and validation material; a documented game's lap rules to select. Claims about anti-cheat effectiveness require evidence.
- **Technical explanation:** Simulation and presentation clocks, sample precision, replay representations, state/version dependencies and validation. Explain precision without implying that more decimal places guarantee accuracy.
- **Possible figure:** One input/history record producing a timed result, with the conditions that must remain consistent for comparison.
- **Reader takeaway:** Ask what a lap record actually measures. R13 already owns network disagreement; R15 owns the wider production pipeline.

### R15. The Cars We Get to Keep

- **Opening situation:** A player selects a familiar car without seeing the chain of work that made it available.
- **Central question:** What obligations sit behind a collection of desirable virtual cars?
- **Evidence:** Primary production talks, modelling and tuning accounts, and specific licensing or preservation cases to research. Avoid generalising one contract's restrictions to every racing game.
- **Technical explanation:** Reference acquisition, art and physics representations, calibration, validation, content dependencies and maintenance.
- **Possible figure:** Parallel visual and handling pipelines meeting at an integrated car test.
- **Reader takeaway:** Understand why a selectable car is an ongoing production responsibility as well as an asset. Keep the business discussion tied to player experience.

### R16. When the Screen Becomes a Windscreen

- **Opening situation:** A strong simulator driver enters a real car and encounters both familiarity and unfamiliar bodily information.
- **Central question:** Which skills transfer, under which conditions, and what further learning remains?
- **Evidence:** Original GT Academy records; Mardenborough's firsthand accounts; controlled transfer research with sample/method limitations recorded. Verify film scenes independently of the historical record.
- **Technical explanation:** Task similarity, visual habits, control mappings, feedback, practice, selection effects and real-car adaptation. Distinguish home games, consumer simulation and professional tools.
- **Possible figure:** A transfer matrix matching a learned task to supporting cues and remaining real-car demands.
- **Reader takeaway:** Explain a documented pathway into racing without treating selected success stories as the expected result of playing at home.

## Opening and ending briefs

| Passage | Opening situation and central question | Evidence and explanation | Figure and intended takeaway |
|---|---|---|---|
| Fighting opening: Two Cabinets, Two Kinds of Magic | Peter's different attractions to Mortal Kombat and Street Fighter II. What made each compelling? | Supplied recollections; establish the book's curiosity without presenting preference as a technical finding. | No figure needed. The reader understands whose questions guide the book. |
| Fighting ending: Seeing the Fight | Return to an ordinary exchange and the affection for MK11. What can the reader now recognise? | Use discoveries already established, with no new historical claims. | Revisit an earlier figure only if it adds a changed reading. Knowledge deepens the experience. |
| Racing opening: Before I Knew How to Drive | The early attraction of OutRun and the overhead racer, followed by the later documentary question. How is virtual driving constructed? | Peter's supplied memories; uncertain game and documentary details remain uncertain. The title does not establish an unprovided age or driving history. | No figure needed. Pleasure gives the technical investigation its purpose. |
| Racing ending: One More Race | Return to the favourites and playing with a brother. What makes the experiences worth returning to? | Use established memories and arguments. No invented match result or conversation. | No figure needed. A game can be worthwhile through enjoyment, shared experience or serious mastery. |

## Repetition checks

| Repeated subject | Full explanation belongs in | Elsewhere |
|---|---|---|
| Basic attack timing and collision vocabulary | F3–F4 | F5–F7 use a short reminder and the shared diagram convention. |
| Missed attack versus blocked attack | F5 and F6 respectively | F7 assumes that distinction; it does not teach it again. |
| Recognition versus anticipation | F5, then developed in F8 | F14 applies the distinction to replay diagnosis. |
| Combo execution and confirmation | F9 | F5 uses a single-hit response; F11 assumes conversion choices are understood. |
| Tyre force and slip | R5 | R6 changes the load and state; R8 communicates it. |
| Camera as speed cue | R1 | R2 addresses viewpoint constraints; R8 state feedback; R12 crash readability. |
| Collision versus event meaning | R12 | R13 changes the information available online; it does not re-teach the crash pipeline. |
| Learning to drive through simulation | R16 | Earlier chapters raise questions about cues without deciding the transfer claim. |
| Personal material | Private background and confirmed tastes | Do not reconstruct autobiographical scenes; the governing editorial decisions supersede earlier opening proposals. |

## Sample evidence register

| Source | Used for | Boundary |
|---|---|---|
| Maj, Footsies Handbook chapter 1, 5 December 2009, sonichurricane.com/?p=691 | The established tactic of entering range briefly and retreating to provoke a miss. | Original instruction, not proof that every attack or game permits the same response. |
| Capcom, SF Seminar lessons 9, 11 and 12 | Attack phases, contact timing and relative recovery. | Primary teaching material; some pages were available through indexed text but resisted direct opening. Verify the source copy before final publication. |
| NetherRealm, MK11 release notes, 26 May 2020 | Noob Saibot's Dark Push changed recovery on miss; illustration of version dependence. | Historical documented change, not current move data or a demonstrated punish route. |
| Alex Ward interview, GameSpot, 11 February 2004 | Deliberately aggressive driving and the stated cinematic approach to crashes. | A pre-release account of intention, not proof of every final implementation detail. |
| Electronic Arts, Burnout 3 PS2 manual, archived scan and searchable manual transcription | Boost, takedowns, Impact Time and Aftertouch; separation of event types. | Relevant original-manual text was checked. Exact controls and numerical rewards are omitted; a versioned retail capture remains publication work. |
| PlayStation Blog, Alpine retrospective, 31 August 2017 | Ward and Walley's accounts of road scale, speed presentation and production. | Attributed retrospective recollections; no source-code access implied. |
| Erin Catto, Continuous Collision, GDC 2013 | Discrete steps, tunnelling and continuous collision as general engineering concepts. | Not evidence that Burnout 3 used Box2D, Domino or the described algorithm. |
| Matthew Harris, Vehicle Feel Masterclass, GDC 2018 | Criterion's later discussion of simulation, assistance and camera. | Later practice across several projects; not automatically Burnout 3's internal implementation. |

## Review the samples in this order

First assess whether each chapter is enjoyable without technical training. Then assess the correctness and usefulness of its explanations. Finally assess whether the personal voice feels like Peter. Record repetitions or explanations that need another diagram before extending the approach to the remaining chapters.

Outstanding publication work includes versioned gameplay captures, testing of the fighting exercise, the remaining source checks and any further personal details Peter chooses to supply. These tasks do not prevent review of the two complete sample drafts.


