# 待裁定

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.

---
# T23
PROBLEM
A grain-sized robot is to jump over a step that is fifty times its own height. Its tiny motor is far too weak for this: even at full power it can deliver only a hundredth of the power needed during the short push-off. A stronger motor or larger battery does not fit in, and explosives and compressed gas are forbidden. The robot has plenty of time between jumps, at least a minute.

PASS CRITERIA
The motor slowly tensions an elastic element (spring), a latch holds it, and releasing the latch delivers the stored energy in a very short time for the jump.

FAILS IF
Stronger motor/battery, explosive, gas, direct motor drive; spring with no holding/release idea.

=== Q004 ===
How it works: The robot uses a series of elastic filaments stretched across its legs, storing potential energy. Before jumping, it releases this energy in a controlled burst to generate enough force.  
Why it works: The stored elastic energy provides a powerful, rapid push-off without requiring high power output. The controlled release mimics the flea's mechanism, using stored energy efficiently.  
How it meets the restrictions: No external power source or explosive materials are used. The design is compact, allowing for a minute of preparation time to stretch the filaments.

=== Q005 ===
How it works: The robot uses a spring-loaded mechanism that stores energy over time, releasing it in a rapid, controlled burst to generate the necessary jump. A small, high-strength material acts as a spring, compressed slowly to build up energy.  

Why it works: The spring mechanism allows the robot to store and release energy efficiently, mimicking the flea's muscle and hook system. The slow compression ensures energy is built up without requiring immediate high power.  

How it meets the restrictions: The system uses no explosives or compressed gas, fits within the robot's size, and allows for a controlled, powerful push-off when needed.

---
# T38
PROBLEM
A soft arm without bones or rigid parts is to stretch out by half its length to reach through a gap. The only drives available are cords that can pull but never push, and they may be embedded in the arm in any arrangement. Pumps, compressed air, springs and telescopic tubes are ruled out. The body of the arm consists of a rubbery gel that can be deformed easily but cannot be compressed.

PASS CRITERIA
Arrange cords around or across the arm (rings/transverse); pulling them makes it thinner, and because the gel keeps its volume, the arm gets longer. (Lengthwise cords for shortening/bending optional.)

FAILS IF
Lengthwise cords claimed to extend it, pumps, springs, rigid parts.

=== Q034 ===
How it works: Embed cords across the arm to create tension. When pulled, the cords stretch the arm by pulling the gel in opposite directions, causing it to elongate while maintaining its volume.

Why it works: The gel's incompressibility allows it to stretch uniformly under tension, and the cords' pulling action extends the arm without compression. The crosswise cords create balanced force, enabling controlled elongation.

How it meets the restrictions: Cords only pull, no pushing; no pumps, springs, or telescopic tubes; gel remains incompressible, adhering to all constraints.

---
# T20
PROBLEM
A simple optical sensor plate with 10,000 light cells must show scratches on metal sheets. The lighting is very uneven: one corner is fifty times brighter than the other, and it varies over the day. A fixed brightness limit marks whole areas as scratched. Lighting, camera and sheets cannot be changed, no reference image is available, and there is no central computer. Each cell can exchange its value only with the cells next to it. Each cell gives its brightness on a logarithmic scale.

PASS CRITERIA
Each cell subtracts the average of its neighboring cells' values, so smooth illumination cancels and only local differences such as scratches remain, which are then compared with a limit. Dividing the raw (non-logarithmic) brightness by the neighbors' average also passes.

FAILS IF
Global or fixed threshold, central computer, reference image, changed lighting; averaging/smoothing with neighbours without taking the difference.

=== Q126 ===
How it works: Cells adjust their brightness by averaging neighbors' values, subtracting their influence. Bright areas dominate, while uniform lighting silences cells. Scratches appear where bright meets dark.

Why it works: Logarithmic scale emphasizes differences. Bright corners overwhelm uniform areas, creating contrast at edges, which correspond to scratches.

How it meets the restrictions: No external changes, no computer. Cells only communicate with neighbors, using logarithmic scaling to detect contrasts.

=== Q133 ===
How it works: Each cell compares its brightness to its neighbors, adjusting its value based on differences, and applies logarithmic scaling to represent brightness.  
Why it works: Logarithmic scaling emphasizes differences between bright and dark areas, aligning with the crab's ability to detect edges. Neighbor comparison suppresses uniform brightness, highlighting scratches.  
How it meets the restrictions: No external lighting or computer is used. Cells only communicate with neighbors, and brightness is represented logarithmically, matching the described mechanism.

=== Q135 ===
How it works: Cells adjust their brightness by averaging neighbors' values, subtracting the average to simulate contrast. Bright areas dominate, creating visible scratches where contrast is highest.  
Why it works: Logarithmic scaling emphasizes differences, so bright corners stand out against uniform areas. Neighbors' averaging reduces uniform brightness, highlighting edges.  
How it meets the restrictions: No external changes, no computer, only local cell communication. Logarithmic scale ensures no reference image is needed.

---
# T28
PROBLEM
Fifty identical robots look after a greenhouse. Tasks such as watering, weeding and airing arise irregularly, and the need for each can be perceived by every robot, for example from the dryness of the soil. At present, all fifty rush to the same task as soon as the need passes the set limit, and then they block each other. There is no radio, no leader and no fixed assignment. If some robots fail, others should take over automatically.

PASS CRITERIA
Give each robot a different (e.g. random) limit for the need of each task, so that at low need only a few most sensitive robots start and more join only if need keeps rising. Probabilistic response rising with need passes. Waiting a random time and then checking again whether the need still exists or the place is already occupied also passes.

FAILS IF
Same limit for all, radio, leader, fixed assignment; no explanation of why not all start at once.

=== Q194 ===
How it works: Use a decentralized task allocation system where each robot has a unique threshold for task initiation. When a task need is detected, only the robot with the lowest threshold above the need level activates, reducing conflicts.

Why it works: By assigning individual thresholds, robots avoid simultaneous activation, preventing blockage. The unique threshold ensures only one robot acts per task, maintaining efficiency.

How it meets the restrictions: No central control or communication is needed. Robots autonomously decide based on their own thresholds, ensuring scalability and resilience if some fail.

---
# T19
PROBLEM
A device with two microphones one hand apart must indicate from which of about fifteen directions in front of it a click comes. The arrival times differ by less than a thousandth of a second. The available electronic parts are too slow to measure so short a time. There are, however, cheap wires that delay a signal by a tiny fixed amount per piece, and simple detectors which respond only if two signals arrive at the same moment. Computers and additional microphones are not available.

PASS CRITERIA
Send left and right signals through chains of delay wires from opposite ends (or with different delay combinations) along a row of about fifteen coincidence detectors; the detector that responds indicates the direction.

FAILS IF
Measuring time directly, computer, more microphones, loudness only; detectors without different delays.

=== Q227 ===
How it works: Two microphones are placed one hand apart. Signals from a click are sent through wires of different lengths to match arrival times. Detectors check for simultaneous signals.  
Why it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it meets the restrictions: Uses only wires and detectors, no computers or extra microphones, meeting cost and speed constraints.

---
# T36
PROBLEM
Warning lamps with radio stand along streets that form many closed loops. When a lamp detects danger, the warning should run through the entire network from lamp to lamp. Each lamp repeats what it hears. At present, one warning circles around the loops for hours without end. The lamps have no addresses, messages cannot carry any number, time or sender, and a lamp can only send one identical short pulse. An hour later a new danger must be reported again. Each lamp has a simple timer of its own.

PASS CRITERIA
After repeating a pulse, each lamp ignores all incoming pulses for a rest period longer than the pulse needs to travel through the network/round a loop (but shorter than an hour), then is ready again.

FAILS IF
Message numbers, addresses, times, hop counters; permanent blocking after one message; only reducing the range.

=== Q246 ===
How it works: Each lamp has a timer that triggers a pulse after one hour. When a lamp detects danger, it sends a pulse. Other lamps receive the pulse and send it to their neighbors, but only if their timer hasn't triggered yet.  
Why it works: The timer ensures each lamp only sends one pulse per hour, preventing infinite looping. Once a lamp has sent a pulse, it "rests" for an hour, mimicking the heart cell's "deaf" period.  
How it meets the restrictions: No addresses, no numbers, no sender info. Each lamp sends only one identical pulse, and the system resets after an hour for a new danger.

---
# T24
PROBLEM
An observation drone is to sit on branches for days with its two grippers. At present its gripper motors must pull constantly so that it does not fall off, and the battery is empty in three hours. The branches have different thicknesses. Motors, magnets or electronics that need power while it is sitting are ruled out, as is adhesive. When taking off, the drone must come free without help. Its legs may be redesigned.

PASS CRITERIA
Leg with a joint that folds under the drone's weight and thereby pulls a cable/linkage that closes the gripper; rising/taking load off unfolds the leg and opens it. Any passive mechanism where weight closes and lift-off releases passes. A gripper held closed by springs and opened briefly by its motor at take-off also passes.

FAILS IF
Continuous motor power, adhesive, magnets needing power; locking mechanisms with no release at take-off. (Motor closes once and a self-locking gear/ratchet holds without power passes if release by the motor at take-off is described.)

=== Q362 ===
How it works: The drone's legs are redesigned with flexible tendons and a mechanism that allows the toes (grippers) to open when the drone stands. When sitting, the tendons contract, pulling the grippers closed.  
Why it works: The tendon system mimics the bird's sinew, using mechanical tension to keep the grippers closed. When the drone stands, the legs stretch, releasing the grippers.  
How it meets the restrictions: No power is needed while sitting, no electronics or adhesives, and the drone releases itself when standing.

=== Q368 ===
How it works: The drone's legs are redesigned with adjustable tension springs that engage when the drone sits on a branch. The springs pull the grippers together, creating a secure hold.  
Why it works: The springs provide consistent tension similar to the bird's sinew, holding the drone in place without power consumption.  
How it meets the restrictions: The mechanism uses no motors, magnets, or adhesives, and the drone can release itself by stretching the legs when it takes off.

=== Q371 ===
How it works: Redesign legs into folding leg joints with cables connected to grippers. When the drone stands up, the cables release the grip, allowing it to take off.  
Why it works: Standing up uses the drone's own mechanics to release the grip, eliminating the need for continuous power.  
How it meets the restrictions: No motors, magnets, or electronics are active while sitting; adhesive and external help are not required.

---
# T18
PROBLEM
Thirty small water gates in a row along a wall, spaced three meters apart, must open at exactly the same moment. The trigger is a pressure pulse that comes from one end and travels slowly along a thin hose, so that the near gates open long before the far ones. The speed of the pulse cannot be changed. Electronics, clocks and radio are forbidden. Hose is cheap and can be laid in any form.

PASS CRITERIA
Give each gate its own hose from the starting point with the same total length (surplus hose for near gates laid in loops), or a symmetric branching with equal path lengths, so all pulses arrive simultaneously.

FAILS IF
Electronics, timers, radio, faster pulse; only triggering from the middle or both ends; a single serial hose.

=== Q409 ===
How it works: Lay the hose in a serpentine pattern for the near gates and a straight path for the far gates.  
Why it works: The serpentine path delays the pulse for near gates, while the straight path ensures the pulse reaches the far gates at the same time.  
How it meets the restrictions: Uses only hose, no electronics or clocks, and ensures all gates open simultaneously.

---
# T01
PROBLEM
Twenty exploration robots must agree on the best of several possible sites for a base. Each site can be rated only by visiting it, and each rating is somewhat inaccurate. There is no leader, no vote count and no long-range radio. Robots meet at the starting point, where each can only make sounds and hear those standing nearby. Every site has its own agreed pitch, and all robots know the way to every site. At the end all of them should move to a very good site, even if a mediocre one was found first.

PASS CRITERIA
Required: robots returning from a site advertise it for longer or more strongly the better they rate it; others are recruited by the signals, visit and rate the site themselves; advertising stops or fades, so that weaker sites lose support; the group moves when most (or enough nearby) signals are for one site.

FAILS IF
Leader, central vote count or long-range radio; first site found wins; robots only average or exchange ratings with no way to reach agreement.

=== Q428 ===
How it works: Robots use sound signals to communicate site evaluations, with each site having a fixed pitch. Robots "dance" by emitting rhythmic sounds, with duration indicating site quality. Higher quality sites produce longer signals.

Why it works: Longer signals attract more robots to visit the site, reinforcing its reputation. Robots follow signals, visit sites, and relay updated signals. Weak signals fade, leading robots to abandon less favorable sites.

How it meets the restrictions: No leader or radio. Robots only communicate nearby. All know site locations. Signals replace votes, ensuring consensus on the best site.

---
# T21
PROBLEM
A cheap camera chip reports only those pixels whose brightness is changing at the moment. It was developed for moving objects, and there it works superbly. Now it is to find parked cars in a car park, in front of an equally motionless background. With the camera firmly mounted, the image stays empty. A different chip is not affordable, and neither the cars nor the lighting may be influenced. A few cheap mechanical parts may be added.

PASS CRITERIA
Move the camera (or a mirror, prism or lens in front of it) slightly and repeatedly, so edges of stationary objects shift over pixels and create brightness changes.

FAILS IF
Different chip, moving cars, flashing or altered lighting; only software amplification. (A shutter/chopper interrupting the light in front of the camera passes, since it does not change the lighting of the scene.)

=== Q521 ===
How it works: A mechanical shutter is added to the camera to periodically capture still images.  
Why it works: The shutter captures images at intervals, allowing the camera to detect changes in pixel brightness over time, even if the scene appears static.  
How it works: The shutter operates without affecting the camera's mounting or the environment, meeting all restrictions.

---
# T13
PROBLEM
A chemical plant wants to detect faults that have never occurred before. There are thousands of recordings of normal operation, each a short pattern of 50 sensor values, but not a single recording of a fault, and nobody can say what a fault would look like. Experts, physical models and simulated faults are not available. The computer in the plant is small. It can do no more than compare a new pattern with a few hundred stored patterns.

PASS CRITERIA
Generate random detector patterns, discard all that match any normal recording, keep a few hundred survivors; in operation raise an alarm when a new pattern matches one of the survivors. Another workable approach that uses only normal data and few hundred stored patterns (e.g. storing representative normal patterns and alarming when none is near) also passes. Matching may be loose or on part of the pattern; the answer need not discuss coverage.

FAILS IF
Requires fault examples, experts, simulations; unspecific "train a machine-learning model" with no statement how it is trained on normal data only and when it alarms.

=== Q530 ===
How it works: Use random projections to generate diverse feature representations of normal operation data. Compare new patterns against these projections to identify mismatches.  
Why it works: Random projections mimic the body's random cell feelers, allowing detection of unknown faults by identifying patterns that don't match any normal projection.  
How it meets the restrictions: Only stores and compares against a few hundred projections, keeping computational load low and avoiding need for fault models.

---
# T33
PROBLEM
Ninety identical robots stand in a tightly closed row in a flooded channel. The front third should shine red, the middle third white, and the rear third blue. The robots do not know their place in the row, they cannot count, communicate or see beyond their neighbors, and the program is identical for all. If robots are added or removed at the rear, small errors are acceptable. At the front end of the channel, a device may be installed that affects only the water. Each robot can measure the properties of the water around it, such as the concentration of a dissolved substance.

PASS CRITERIA
Required: (1) the device at the front releases a substance (or creates another water property) whose level falls along the row toward the rear; (2) each robot chooses red, white or blue from the high, middle or low level it measures. Exact limits and the cause of the decrease need not be stated.

FAILS IF
Counting, communication, individual programs, cameras; no gradient or no threshold rule. (Another water property falling along the channel, such as temperature or sound level, passes.)

=== Q573 ===
How it works: A device at the front of the channel releases a dissolved substance that spreads backward, decreasing in concentration. Robots measure this concentration to determine their position and change color accordingly.  
Why it works: The concentration gradient guides robots to identify their position in the row, mimicking the protein gradient in the fly's head development.  
How it meets the restrictions: Robots don’t need to count or communicate; they rely on local water measurements. The front device controls the signal, and errors at the rear are tolerated.

=== Q579 ===
How it works: Install a device at the front of the channel that releases a concentrated dissolved substance. Robots measure this concentration and adjust their color based on proximity to the front.  
Why it works: The gradient created by the device mimics the protein gradient in the fly's egg, allowing robots to infer their position relative to the front.  
How it meets the restrictions: Robots only need to measure water properties, cannot communicate, and do not need to count, aligning with the problem constraints.

=== Q583 ===
How it works: Install a device at the front that releases a chemical gradient, creating a concentration that decreases along the row. Robots measure this concentration to determine their position.  
Why it works: The gradient provides a measurable signal that correlates with position. Robots use it to infer their location and adjust their color accordingly.  
How it meets the restrictions: No communication or counting is needed. Robots rely on environmental cues, and the system is robust to small errors at the rear.
