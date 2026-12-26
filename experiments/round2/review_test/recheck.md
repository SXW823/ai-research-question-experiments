# 修改后的题，请复查

## T01
**题目** Twenty exploration robots must agree on the best of several possible sites for a base. Each site can be rated only by visiting it, and each rating is somewhat inaccurate. There is no leader, no vote count and no long-range radio. Robots meet at the starting point, where each can only make sounds and hear those standing nearby. Every site has its own agreed pitch, and all robots know the way to every site. At the end all of them should move to a very good site, even if a mediocre one was found first.

**达标要点** Required: robots returning from a site advertise it for longer or more strongly the better they rate it; others are recruited by the signals, visit and rate the site themselves; advertising stops or fades, so that weaker sites lose support; the group moves when most (or enough nearby) signals are for one site.

**不达标情形** Leader, central vote count or long-range radio; first site found wins; robots only average or exchange ratings with no way to reach agreement.

**角色对应** hollow tree=site; dance rounds=length or strength of the sound signal; following a dance=visiting an advertised site; falling silent=signal fading so weak sites lose support

## T04
**题目** A guard device on a mast must tell whether a sound comes from above or from below. It has just two microphones, which sit on the left and right side of its round housing at the same height. Sounds from above and below at present produce identical signals in both. A third microphone cannot be connected, the device cannot move or turn, and the sources and their loudness are unknown. The housing itself and the mounting of the microphones may be changed. All sources lie straight ahead, somewhere above or below, never to the left or right.

**达标要点** Mount the two microphones asymmetrically (different heights and/or one directed upward and one downward, or asymmetric baffles) so that loudness, timing or spectrum differs between them depending on the elevation of the source, and compare.

**不达标情形** Third microphone, moving or turning, comparison of the unchanged symmetric microphones.

**角色对应** left and right ear openings=two microphones; different height and direction=asymmetric mounting; mouse below and bird above=sounds from below and above; louder in one ear=level difference between microphones

## T06
**题目** An underwater measuring device sends short sound pulses and measures the time until the echo returns. To follow fast fish it must send a new pulse every 10 milliseconds, but echoes from distant rocks take up to 18 milliseconds. A returning echo can therefore belong to the last pulse or to the one before it, and distances are often wrong. The pulse rate and loudness must remain the same, and a second device is not possible.

**达标要点** Give successive pulses distinguishable features (e.g. at least two different pitches or codes in alternation) and assign each echo to its pulse by this feature before computing distance.

**不达标情形** Lower pulse rate, changed loudness, second device; statistical filtering only; identical pulses.

**角色对应** calls=sound pulses; higher and lower pitch=distinguishing feature of each pulse; far echoes=late echoes from rocks; mix up near and far=assigning an echo to the wrong pulse

## T09
**题目** A light drone must land gently on unknown ground. Its only sensor is a simple camera that looks downward and reports how fast the ground pattern moves or grows in the image. It cannot measure height or speed, it does not know the size of anything on the ground, and additional sensors, radio aids and maps are impossible. The drone can change its thrust. At touchdown its speed must be almost zero.

**达标要点** Control thrust so that the image motion or expansion rate stays constant during descent; since the image rate is speed divided by height, speed falls automatically with height and approaches zero at touchdown. A final touchdown step (e.g. cutting thrust close to zero speed) is optional.

**不达标情形** Requires estimated height or speed, known object sizes, extra sensors; simply "slow down when the ground seems near" without a rule based on image rate.

**角色对应** bee=drone; streaming of the ground=image motion or growth rate; same rate=constant set value for thrust control; no speed left on arrival=near-zero touchdown speed

## T12
**题目** A capture drone must catch a runaway balloon that drifts sideways at an unknown constant speed. The only sensor on the drone is a camera with a compass, which shows in which direction the balloon lies. Distance and speed of the balloon cannot be measured or estimated. Flying straight at the currently seen position has turned out to be a long chase in a curve and uses too much battery. The drone is somewhat faster than the balloon.

**达标要点** Steer so that the compass direction (bearing) to the balloon stays constant: if the bearing drifts, turn further in the direction of the drift; this leads to a straight interception path. Stating that the drone must also be closing in is optional.

**不达标情形** Pointing directly at the balloon at all times, estimating distance or speed, waiting; keeping the balloon in the image centre by turning toward it.

**角色对应** dragonfly=drone; gnat=balloon; fixed spot against the sky=constant compass bearing; turning in the direction of creeping=steering correction in the direction of bearing drift

## T13
**题目** A chemical plant wants to detect faults that have never occurred before. There are thousands of recordings of normal operation, each a short pattern of 50 sensor values, but not a single recording of a fault, and nobody can say what a fault would look like. Experts, physical models and simulated faults are not available. The computer in the plant is small. It can do no more than compare a new pattern with a few hundred stored patterns.

**达标要点** Generate random detector patterns, discard all that match any normal recording, keep a few hundred survivors; in operation raise an alarm when a new pattern matches one of the survivors. Another workable approach that uses only normal data and few hundred stored patterns (e.g. storing representative normal patterns and alarming when none is near) also passes. Matching may be loose or on part of the pattern; the answer need not discuss coverage.

**不达标情形** Requires fault examples, experts, simulations; unspecific "train a machine-learning model" with no statement how it is trained on normal data only and when it alarms.

**角色对应** defense cells with random feelers=random detector patterns; body's own substances=normal recordings; death of fitting cells=discarding detectors that match normal data; foreign germ=unknown fault

## T14
**题目** A crawling robot must reach a light in a cellar full of walls. It can only sense in which direction the light is brighter and whether it touches a wall. In dead ends shaped like a U it keeps running back to the same corner, because there the light is brightest. The robot has no map, no memory, no camera and no knowledge of its position. It has a small tank with a harmless liquid that it can drip and detect on the floor.

**达标要点** Drip liquid along the path and avoid (or weight against) already marked floor while still being attracted by the light, so the robot is driven out of the dead end and around the wall.

**不达标情形** Map, memory, position; following its own trail back toward the corner; marking without a rule for avoiding marked floor. Wall following without marking also fails, since the robot cannot know when to leave the wall.

**角色对应** mold=robot; sugar=light; slime=liquid on the floor; dislike of slime=avoiding marked floor

## T17
**题目** A mountain hut has one small ventilation hole, and the fan in it can blow in or out. The hut has a soft roof that rises when air is blown in and sinks when air is blown out, so a good part of the air can be exchanged through this one hole. The hut is otherwise airtight. Fresh air is needed, but it is minus 15 degrees outside, and all the warmth leaves with the used air. A second hole or a second duct is not allowed, no heating energy may be used for the incoming air, and closing the hole for long makes the air bad. Things may be placed inside the hole, which is as long as an arm.

**达标要点** Put a heat-storing body (ceramic honeycomb, stones, metal mesh) in the hole and reverse the fan periodically: outgoing air warms it, incoming air takes the heat back.

**不达标情形** Second duct or hole, heating, only reduced ventilation, exchange between two simultaneous streams through separate ducts. (A single hole divided into two channels is a second duct: fail.)

**角色对应** nose passage=ventilation hole; walls=heat-storing body; breathing out and in=reversing the fan; water and warmth left on the walls=heat stored from used air

## T18
**题目** Thirty small water gates in a row along a wall, spaced three meters apart, must open at exactly the same moment. The trigger is a pressure pulse that comes from one end and travels slowly along a thin hose, so that the near gates open long before the far ones. The speed of the pulse cannot be changed. Electronics, clocks and radio are forbidden. Hose is cheap and can be laid in any form.

**达标要点** Give each gate its own hose from the starting point with the same total length (surplus hose for near gates laid in loops), or a symmetric branching with equal path lengths, so all pulses arrive simultaneously.

**不达标情形** Electronics, timers, radio, faster pulse; only triggering from the middle or both ends; a single serial hose.

**角色对应** batteries=water gates; brain=trigger end; nerves=hoses; detours=loops of extra hose for near gates

## T19
**题目** A device with two microphones one hand apart must indicate from which of about fifteen directions in front of it a click comes. The arrival times differ by less than a thousandth of a second. The available electronic parts are too slow to measure so short a time. There are, however, cheap wires that delay a signal by a tiny fixed amount per piece, and simple detectors which respond only if two signals arrive at the same moment. Computers and additional microphones are not available.

**达标要点** Send left and right signals through chains of delay wires from opposite ends (or with different delay combinations) along a row of about fifteen coincidence detectors; the detector that responds indicates the direction.

**不达标情形** Measuring time directly, computer, more microphones, loudness only; detectors without different delays.

**角色对应** ears=microphones; fibers=chains of delay wires; cells in a row=coincidence detectors; place in the row=direction

## T20
**题目** A simple optical sensor plate with 10,000 light cells must show scratches on metal sheets. The lighting is very uneven: one corner is fifty times brighter than the other, and it varies over the day. A fixed brightness limit marks whole areas as scratched. Lighting, camera and sheets cannot be changed, no reference image is available, and there is no central computer. Each cell can exchange its value only with the cells next to it. Each cell gives its brightness on a logarithmic scale.

**达标要点** Each cell subtracts the average of its neighboring cells' values, so smooth illumination cancels and only local differences such as scratches remain, which are then compared with a limit. Dividing the raw (non-logarithmic) brightness by the neighbors' average also passes.

**不达标情形** Global or fixed threshold, central computer, reference image, changed lighting; averaging/smoothing with neighbours without taking the difference.

**角色对应** spots of the eye=light cells; holding neighbors down=subtracting the neighbors' average; evenly lit area=smooth uneven lighting; border=scratch

## T22
**题目** An alarm mat in a garden is meant to report people. Falling twigs, single hailstones and falling fruit strike it now and then and set off false alarms. They all produce exactly the same brief contact as a footstep, so a single contact says nothing, and its strength cannot be measured. A person crossing the mat makes several contacts within a few seconds. The electronics are extremely simple, and cameras or other sensors are not allowed.

**达标要点** Trigger the alarm only when at least two (or several) contacts occur within a short time window of a few seconds; a single contact is forgotten when the window has passed.

**不达标情形** Alarm at single contact; strength/weight threshold; counter without time limit; other sensors.

**角色对应** hair touch=contact of the mat; raindrop=twig, hailstone or fruit; crawling fly=walking person; forgetting after twenty seconds=time window that expires

## T24
**题目** An observation drone is to sit on branches for days with its two grippers. At present its gripper motors must pull constantly so that it does not fall off, and the battery is empty in three hours. The branches have different thicknesses. Motors, magnets or electronics that need power while it is sitting are ruled out, as is adhesive. When taking off, the drone must come free without help. Its legs may be redesigned.

**达标要点** Leg with a joint that folds under the drone's weight and thereby pulls a cable/linkage that closes the gripper; rising/taking load off unfolds the leg and opens it. Any passive mechanism where weight closes and lift-off releases passes. A gripper held closed by springs and opened briefly by its motor at take-off also passes.

**不达标情形** Continuous motor power, adhesive, magnets needing power; locking mechanisms with no release at take-off. (Motor closes once and a self-locking gear/ratchet holds without power passes if release by the motor at take-off is described.)

**角色对应** bird's weight=drone's weight; folding leg=folding leg joint; sinew=cable to the gripper; standing up=taking off, which releases the grip

## T25
**题目** Thousands of paper-light sensors are to be dropped from an aircraft at a height of 500 meters. Without braking they fall too fast and break. They must also spread over a wide area. Parachutes tangle in the container and are ruled out, as are motors, balloons, folding mechanisms and any moving parts. Every sensor may have one rigid shape of cheap plastic, with the small heavy electronics placed wherever you want.

**达标要点** Shape each sensor as a single wing (or few blades) with the heavy electronics at one end/centre offset so that it starts to spin by itself during the fall and the rotating wing slows the descent, allowing wind to spread it. A rigid high-drag shape (cone, dish, shuttlecock) with the electronics at the bottom passes if stable slow descent and drifting with the wind are explained.

**不达标情形** Parachute, motors, moving parts, balloons; only padding; flat plate with no rotation/lift idea. (A rigid gliding shape passes if stable slow descent is explained.)

**角色对应** nut=heavy electronics; wing=plastic blade; whirling=self-starting rotation; wind carrying it=spreading over a wide area

## T27
**题目** A depot sends out robots to collect fallen fruit in an orchard. On some days there is plenty, on others almost nothing, and this changes from hour to hour. Every trip costs battery power, so few should go out when little is to be found. The depot has no contact with the robots outside, no camera and no weather or harvest data. It can only control when the next robot leaves, and it notices whenever a robot comes back.

**达标要点** Tie the departure rate to the rate of robots returning (loaded): many quick returns lead to more departures, few returns lead to fewer; possibly with a small minimum rate to keep testing. Whether robots return loaded need not be mentioned. Using the length of the trips (short trips: send more; long trips: send fewer) also passes.

**不达标情形** Fixed schedule, communication with robots outside, forecasts, cameras; reaction in the wrong direction (send more when few return).

**角色对应** ants returning with seeds=robots returning with fruit; waiting ants=robots in the depot; brushing past=return event that triggers departures; seeds outside=fruit supply

## T28
**题目** Fifty identical robots look after a greenhouse. Tasks such as watering, weeding and airing arise irregularly, and the need for each can be perceived by every robot, for example from the dryness of the soil. At present, all fifty rush to the same task as soon as the need passes the set limit, and then they block each other. There is no radio, no leader and no fixed assignment. If some robots fail, others should take over automatically.

**达标要点** Give each robot a different (e.g. random) limit for the need of each task, so that at low need only a few most sensitive robots start and more join only if need keeps rising. Probabilistic response rising with need passes. Waiting a random time and then checking again whether the need still exists or the place is already occupied also passes.

**不达标情形** Same limit for all, radio, leader, fixed assignment; no explanation of why not all start at once.

**角色对应** plates=need for a task; person's own limit=individual threshold of a robot; Anna absent=failed robot; pile growing=rising need that activates others

## T29
**题目** Water-filled glass columns stand in the open in winter. In still nights the water often cools far below zero without freezing and then turns to ice suddenly all over, and the columns burst. Heating, emptying, insulating and additives in the water are ruled out. Slow freezing that begins just below zero has turned out to be harmless. Compressible inserts have been tried without success. Small objects may be placed in the columns.

**达标要点** Place an object or surface in the column that triggers ice formation (nucleus: rough mineral, a piece coated with silver iodide, a rod reaching into the cold air on which ice forms first) so that freezing starts just below zero and proceeds slowly from there.

**不达标情形** Heating, insulation, antifreeze, emptying, compressible inserts, preventing ice formation, stirring with power.

**角色对应** ice-forming particles=nucleating object; skin and gut=chosen place in the column; early slow ice=freezing just below zero; staying liquid to minus eight=sudden freezing of supercooled water

## T30
**题目** A protective plate has to be made of ceramic because it must be very hard and withstand great heat for short moments. A single solid ceramic plate shatters completely as soon as a small crack appears. Metals and fibers may not be used, and the plate may not become thicker or heavier. Up to five percent of the volume may consist of a softer material. The ceramic can be cut and glued as desired.

**达标要点** Build the plate from many small thin ceramic tiles/platelets in staggered layers joined by thin soft layers (within five percent), so cracks are deflected and stopped at the joints and energy absorbed. Continuous thin ceramic layers with soft layers between them, or a mosaic of small tiles with soft joints, pass if it is explained that cracks stop or turn at the soft joints.

**不达标情形** Metal or fibers, thicker plate, solid ceramic with coating only; layers without soft joints.

**角色对应** chalk bricks=ceramic tiles; soft glue=softer material up to five percent; staggered joints=offset layers; crack turning aside=crack deflected at the joints

## T32
**题目** A rotating camera on a mast takes pictures one after another, each in a new direction. How many pictures it can take before the battery fails is unknown, perhaps 8, perhaps 200. Whenever it stops, the directions already covered should be spread as evenly as possible around the full circle. Its simple motor can only turn by one fixed angle after each picture, always the same one, which must be set once in advance. Pictures already taken cannot be repeated.

**达标要点** Passes: a fixed angle of about 137.5 or 222.5 degrees, the golden angle or golden ratio, or an irrational fraction of the circle with the gap-filling reason.

**不达标情形** Any other specific number of degrees; variable angles; an angle that depends on a known number of pictures; no specific angle or rule.

**角色对应** leaf=picture; turning step=fixed motor angle; leaves above one another=repeated directions; unknown number of leaves=unknown number of pictures

## T33
**题目** Ninety identical robots stand in a tightly closed row in a flooded channel. The front third should shine red, the middle third white, and the rear third blue. The robots do not know their place in the row, they cannot count, communicate or see beyond their neighbors, and the program is identical for all. If robots are added or removed at the rear, small errors are acceptable. At the front end of the channel, a device may be installed that affects only the water. Each robot can measure the properties of the water around it, such as the concentration of a dissolved substance.

**达标要点** The device at the front releases a substance that spreads backward and decays/dilutes, giving a falling concentration; each robot measures local concentration and selects its color with two fixed limits.

**不达标情形** Counting, communication, individual programs, cameras; no gradient or no threshold rule. (Another water property falling along the channel, such as temperature or sound level, passes.)

**角色对应** nuclei=robots; protein=substance released into the water; front tip=device at the front end; much, some, none=two concentration limits for the colors

## T36
**题目** Warning lamps with radio stand along streets that form many closed loops. When a lamp detects danger, the warning should run through the entire network from lamp to lamp. Each lamp repeats what it hears. At present, one warning circles around the loops for hours without end. The lamps have no addresses, messages cannot carry any number, time or sender, and a lamp can only send one identical short pulse. An hour later a new danger must be reported again. Each lamp has a simple timer of its own.

**达标要点** After repeating a pulse, each lamp ignores all incoming pulses for a rest period longer than the pulse needs to travel through the network/round a loop (but shorter than an hour), then is ready again.

**不达标情形** Message numbers, addresses, times, hop counters; permanent blocking after one message; only reducing the range.

**角色对应** heart cell=lamp; impulse=warning pulse; deaf time=rest period in which pulses are ignored; next beat=new danger an hour later

## T39
**题目** A lifting platform is driven by ten motors, which can only be fully on or fully off. The smallest delivers 1 newton, the next ones 2, 3, 5, 8, 13 and so on, and the largest 89 newtons. All of them act on the same shaft. Light glass parts must be lifted with fine steps of force, while with heavy parts coarse steps are acceptable. The controller is only able to output one single graded value between 0 and 100, which all motors receive together. The motors cannot be addressed individually.

**达标要点** Give each motor its own fixed switching threshold on the common value, increasing with motor size, so the smallest switch on first and the largest last (and off in reverse order).

**不达标情形** Individual addressing, variable motor power, all motors switching at the same value, largest first.

**角色对应** general loudness=common control value; small fibers=weak motors; easy to wake=low switching threshold; giants last=strong motors with high thresholds

