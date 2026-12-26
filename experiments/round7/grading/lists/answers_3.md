# Blind grading, part 3 of 4

GRADING RULE
Each LIST names up to four elements of an engineering solution to the problem. Judge two things separately.
(a) "parts": the numbers of the KEY ELEMENTS that the list contains. An element counts if the list states it in any words, or if it follows directly from what is written. A vague phrase that would fit many different solutions ("efficient mechanism", "adaptive control") does not count. A line that only repeats the problem does not count. Several lines together may state one key element.
(b) "feasible": true if a competent engineer who builds a solution around exactly these elements, adding only routine detail, would reach the goal within all restrictions. This does not have to be the reference route: a different route counts when it really works. False if the decisive idea is missing and the engineer would have to supply it, or if a named element breaks a restriction or contradicts the goal.
Each STATEMENT describes the mechanism of the SOURCE TEXT in general terms. "right": true if it correctly states what is done in the source and why that works, clearly enough to carry over; general wording is fine. False if the decisive step is missing, wrong or contradictory, or if it describes something other than the mechanism in the source text.


---
# U17
SOURCE TEXT
The planetarium for finches. Emlen raised young buntings without a view of the sky. In autumn they were allowed under his artificial stars. He had played a trick on them: his sky circled around the wrong star. When the time of migration came, the birds took that wrong star for north. They had not learned any constellation by heart. Over many nights they had noticed which part of the sky stays put while everything else travels in circles around it.

PROBLEM
A camera is fixed to the ceiling of a windowless round hall that turns very slowly, about once a day, around a vertical axis. Through a round opening it looks straight down at a floor far below with thousands of light specks, which do not turn. Nobody knows which point in the image lies on the axis of rotation. The camera has no compass, no gyroscope and no map of the specks, and the specks all look alike. It can store images and has a whole night of time.

PASS CRITERIA FOR A FULL SOLUTION
Required: take pictures over a longer time and compare them (or a long exposure); specks appear to move along circular arcs; the point that stays still, or the common center of all arcs, is the axis of rotation.

FAILS IF
Compass, gyroscope, known map; a single picture; taking the image center or the brightest speck.

KEY ELEMENTS
1. arcs described by the specks in the image
2. pictures taken over a long time

--- LISTS ---

=== Q0601 ===
1. Capture sequential images of the specks over time to track their movement.  
2. Identify specks that remain stationary to determine the rotation axis.  
3. Use the consistent movement of specks to calculate the rotation rate.  
4. Align the camera's output based on the detected axis and rotation direction.

=== Q0602 ===
1. Capture images of the specks at regular intervals.  
2. Track the position of each speck over time.  
3. Identify the speck that remains in the same position relative to the camera.  
4. Align the camera's axis with the stationary speck's position.

=== Q0603 ===
1. Capture images at regular intervals to track speck movement.  
2. Use cross-correlation to detect consistent patterns in speck positions.  
3. Identify the speck that remains stationary across all images.  
4. Align the camera based on the position of the stationary speck.

=== Q0604 ===
1. Capture images of the specks at regular intervals over the night.  
2. Compare the positions of specks across multiple images to find consistent patterns.  
3. Identify the speck position that remains unchanged in all images as the axis.  
4. Use the fixed speck to align the camera's reference frame with the hall's rotation.

=== Q0605 ===
1. Use a fixed reference point in the environment.  
2. Track the movement of specks over time.  
3. Identify consistent patterns in their positions.  
4. Align the camera's axis with the detected pattern.

=== Q0606 ===
1. Capture images of the specks at regular intervals.  
2. Track the position of each speck over time.  
3. Identify the speck that remains in the same position across images.  
4. Align the camera so the axis of rotation is perpendicular to the speck's position.

=== Q0607 ===
1. Track the positions of light specks over time to detect consistent movement patterns.  
2. Use the slow rotation to observe how specks shift relative to each other.  
3. Identify the speck that remains stationary in the camera's image.  
4. Align the camera's reference frame with the detected stationary speck.

=== Q0608 ===
1. Capture images at regular intervals to track movement patterns.  
2. Identify consistent speck positions to detect fixed reference points.  
3. Use multiple images to calculate rotational axis direction.  
4. Align the camera's stored images to determine the fixed axis.

=== Q0609 ===
1. Camera captures images of stationary light specks on the floor.  
2. Hall rotates slowly once daily around a vertical axis.  
3. Camera stores images to track movement of specks over time.  
4. Specks’ consistent positions help identify the axis of rotation.

=== Q0610 ===
1. Record the position of light specks over time to detect patterns.  
2. Use the slow rotation to track the movement of specks relative to the camera.  
3. Identify the speck that remains stationary as the reference point.  
4. Align the camera so the stationary speck is centered in the view.

=== Q0611 ===
1. Capture images at regular intervals to track speck movement.  
2. Use multiple images to detect consistent patterns in speck positions.  
3. Identify the speck that moves least between images as the axis point.  
4. Calculate the rotation axis from the least-moving speck's position.

=== Q0612 ===
1. Camera records images of light specks over time.  
2. Hall rotates slowly once per day around a vertical axis.  
3. Specks remain stationary relative to the floor.  
4. Camera uses stored images to detect motion and determine axis.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0613 ===
Animals rely on celestial cues for navigation. In the text, finches use a fixed star for direction, but the artificial star is misplaced, leading them to migrate incorrectly. The key mechanism is using a fixed reference point in a rotating environment to determine direction.

=== Q0614 ===
Animals rely on celestial cues for navigation. In the text, finches use a fixed star to determine direction, even though it's not the true north. This works because they learn the relative positions of stars, allowing them to orient themselves despite the star's incorrect position.

=== Q0615 ===
Animals rely on celestial cues for navigation. In the text, finches use a fixed star for direction, but a misaligned star leads them astray. This shows how reliance on a fixed reference point can result in errors if that point is incorrect.


---
# U03
SOURCE TEXT
Kitchen riddle. The packet of ground coffee in the shop is as hard as a brick. You could hammer a nail with it. At home you cut off a corner, there is a hiss, and all at once the brick slumps and can be kneaded like dough. Nothing was added except air. As long as the air was missing, the foil squeezed the grains against each other so that none could slip past its neighbor.

PROBLEM
A robot must pick up very different objects one after another: a screw, a cup, a light bulb, a key. It has no fingers, and fingers, magnets, glue and suction directly on the object are ruled out, since many objects are porous or rough. There is no camera that recognizes the shape. The robot can press a single soft tool onto the object, and one small air pump is available for this tool.

PASS CRITERIA FOR A FULL SOLUTION
Required: a soft airtight bag filled with loose grains is pressed on the object so that it molds around it; the pump removes air from the bag; the grains lock and the bag becomes stiff, holding the object. Optional: letting air back in releases it.

FAILS IF
Fingers, magnets, glue; suction applied to the object itself; a bag that is only inflated and does not become stiff around the object.

KEY ELEMENTS
1. stiffened tool that holds the object
2. loose grains inside the tool
3. air pumped out of the bag
4. soft airtight bag

--- LISTS ---

=== Q0616 ===
1. Soft robotic gripper made of silicone to handle porous objects.  
2. Air pump connected to the gripper to apply controlled pressure.  
3. Sequence of pressure applications tailored to each object's texture.  
4. Rule to adjust grip duration based on object weight and surface type.

=== Q0617 ===
1. Soft, flexible tool with a vacuum-sealed surface  
2. Air pump to inflate the tool and create suction  
3. Mechanism to press the tool against each object sequentially  
4. Rule to adjust tool pressure based on object texture and shape

=== Q0618 ===
1. Air-pressurized gripper with flexible membrane.  
2. Pump to inflate the gripper when needed.  
3. Sensor to detect object texture and pressure.  
4. Rule to apply air only when object becomes soft.

=== Q0619 ===
1. Soft tool with flexible material to apply pressure.  
2. Air pump to inflate the tool and soften objects.  
3. Mechanism to release air and allow object to deform.  
4. System to guide the tool to each object sequentially.

=== Q0620 ===
1. Soft sponge attachment for gripping irregular objects.  
2. Air pump to inflate the sponge for firm pressure.  
3. Sequential pressure application to each object type.  
4. Release mechanism to deflate and reposition the tool.

=== Q0621 ===
1. Soft, flexible tool to press against objects.  
2. Air pump to inflate the tool and create pressure.  
3. System to release air and deflate the tool gradually.  
4. Mechanism to cycle through objects and adjust pressure accordingly.

=== Q0622 ===
1. Soft, flexible tool to press against the object.  
2. Air pump to remove air from the tool and object.  
3. Sealed contact between tool and object to create a vacuum.  
4. Pressure applied to hold the object firmly in place.

=== Q0623 ===
1. Soft robotic grippers made of silicone to handle porous objects.  
2. Air pump connected to grippers to apply controlled pressure.  
3. Sequence of pressure applications tailored to each object's texture.  
4. Rule to release pressure after successful object pickup.

=== Q0624 ===
1. Soft, flexible tool with inflatable bladder for object shaping.  
2. Air pump to inflate the tool and apply pressure to the object.  
3. Pressure sensor to monitor and adjust air pressure in real time.  
4. Mechanism to release pressure and allow object to return to original form.

=== Q0625 ===
1. Vacuum-sealed soft pad applied to object surface.  
2. Air pump removes air from the sealed pad.  
3. Pressure difference holds object firmly in place.  
4. Robot presses pad against object and pumps air.

=== Q0626 ===
1. Air pump delivers pressurized air to a soft tool.  
2. Tool applies pressure to change object's physical state.  
3. Object becomes malleable when air is introduced.  
4. Robot adjusts pressure to shape and grasp the object.

=== Q0627 ===
1. Soft, flexible gripper made of silicone to handle porous objects.  
2. Air pump to inflate the gripper and apply pressure to objects.  
3. Sequence of pressure applications tailored to each object's texture.  
4. Rule to release the object after sufficient pressure is applied.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0628 ===
The key mechanism involves applying pressure to create a vacuum, which holds objects in place. By removing air, the object is secured through atmospheric pressure, allowing it to be handled without direct contact or additional tools. This works because the vacuum prevents movement by holding the object firmly against a surface.

=== Q0629 ===
The key mechanism involves applying pressure to create a vacuum, which holds objects in place. By removing air, the object is secured through atmospheric pressure, allowing it to be manipulated without direct contact. This works because the vacuum prevents movement, enabling handling of porous or rough objects.

=== Q0630 ===
The key mechanism involves applying air pressure to a soft tool, which makes the object softer and easier to handle. Air fills gaps, reducing friction and allowing the tool to grip and lift the object effectively.


---
# U10
SOURCE TEXT
Treadmill experiment, student's report. We expected the kangaroo to breathe harder the faster it went. It did not. Above a certain pace the consumption of oxygen hardly rose at all. The explanation hangs at the back of its leg: a tendon as thick as a finger. When the animal comes down, the tendon is stretched. It then snaps short again and throws the animal upward. The muscle merely holds the end of it and adds a little.

PROBLEM
A two-legged robot travels across open country by hopping. In each landing, its motors brake the fall, and for each takeoff they must do the entire work again, so the battery is empty after a kilometer. The robot must continue to hop, at the same height and pace. Wheels and a larger battery are ruled out. The motors are already as efficient as possible, and using them as generators during landing has been tried and returns almost nothing, but the construction of the legs may be changed freely.

PASS CRITERIA FOR A FULL SOLUTION
Required: put an elastic element (spring, elastic tendon) in the legs, which is loaded by the landing and gives back the energy in the next takeoff; motors only replace the losses or hold/tune the spring.

FAILS IF
Larger battery, wheels, lower hops; only better motors; only recovering energy electrically through the motors; cushioning that absorbs the energy and turns it into heat.

KEY ELEMENTS
1. spring in the leg
2. landing that loads the spring
3. return of the energy at takeoff

--- LISTS ---

=== Q0631 ===
1. Elastic tendon attached to legs to store energy on landing.  
2. Muscles act as anchors to release stored energy on takeoff.  
3. Legs designed for efficient energy transfer during hops.  
4. Consistent hop height and pace to maintain energy rhythm.

=== Q0632 ===
1. Elastic leg tendons to store and release energy during hops.  
2. Counterweighted legs to reduce muscle work during landings.  
3. Shock-absorbing joints to minimize energy loss on impact.  
4. Precise timing of motor activation for efficient takeoff.

=== Q0633 ===
1. Use lightweight carbon fiber legs for reduced energy per hop.  
2. Install elastic energy storage in leg joints for rebound efficiency.  
3. Implement a regenerative braking system during landings.  
4. Design a modular battery system for efficient energy distribution.

=== Q0634 ===
1. Tendon-like energy storage in leg structure  
2. Stretching on landing to store kinetic energy  
3. Snapping back to propel upward with minimal motor work  
4. Reusing stored energy for each takeoff instead of continuous motor power

=== Q0635 ===
1. Elastic tendons in legs to store and release energy during hops.  
2. Counterweighted leg joints to reduce motor work during landing.  
3. Energy recovery system to capture kinetic energy on landing.  
4. Optimized hop height and frequency to match energy output.

=== Q0636 ===
1. Elastic tendons in legs to store and release energy during hops.  
2. Lightweight composite materials for leg construction.  
3. Energy recovery system during landing to recharge battery.  
4. Optimized hop height and pace to maximize energy efficiency.

=== Q0637 ===
1. Flexible tendon-like material in legs to store and release energy.  
2. Energy recovery system during landing to capture kinetic energy.  
3. Lightweight yet strong composite materials for leg construction.  
4. Optimized hopping rhythm to match energy storage and release cycles.

=== Q0638 ===
1. Use lightweight carbon fiber legs for reduced energy expenditure.  
2. Install energy recovery springs in leg joints during landing.  
3. Implement a pendulum mechanism for efficient hopping motion.  
4. Design a low-friction surface for minimal energy loss per hop.

=== Q0639 ===
1. Elastic tendon attached to legs to store energy on landing.  
2. Muscle-driven mechanism to release stored energy on takeoff.  
3. Controlled landing height to maximize energy recovery.  
4. Reusable energy storage system to minimize battery drain.

=== Q0640 ===
1. Elastic tendons in legs to store and release energy during hops.  
2. Counterweight system to reduce motor work during landings.  
3. Optimized hop height to match energy expenditure with recovery.  
4. Adjustable leg stiffness for efficient energy transfer during takeoff.

=== Q0641 ===
1. Use lightweight carbon fiber legs for reduced energy expenditure.  
2. Install energy recovery springs in leg joints during landing.  
3. Implement a pendulum mechanism for efficient hopping motion.  
4. Design a low-friction surface for minimal energy loss per hop.

=== Q0642 ===
1. Elastic leg tendons to store and release energy during hops  
2. Lightweight composite materials for reduced energy consumption  
3. Energy recovery system during landing to recharge batteries  
4. Optimized hop height and frequency for efficient energy use

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0643 ===
The key mechanism is using a tendon-like structure to store and release energy during movement. It stretches on landing, storing energy, and snaps back to propel upward, reducing the work needed from motors. This makes movement more efficient by utilizing stored energy rather than continuous motor effort.

=== Q0644 ===
The key mechanism is using a tendon-like structure to store and release energy during movement. It stretches on landing, storing energy, and snaps back to propel upward, reducing the work needed from muscles. This makes movement more efficient by recycling energy.

=== Q0645 ===
The key mechanism involves using a tendon-like structure to store and release energy during movement. When landing, the tendon absorbs the impact, and when taking off, it releases stored energy, reducing the need for continuous power and improving efficiency.


---
# U59
SOURCE TEXT
Council by the fire, from my notes. An elder holds a carved stick with a feather. He speaks slowly, and nobody interrupts him, not even the hotheads. When he has finished, he passes it to the woman on his left. She says nothing, only nods, and passes it on. The next one speaks for a long time, until people begin to cough; there is a custom about that too. Once the stick has gone around the fire, everyone has been heard.

PROBLEM
Twelve devices in a factory share one single radio channel. If two transmit at once, both messages are lost. There is no central station, no common clock and no second channel, and the devices cannot hear reliably whether another is about to start. Some have much to say, others almost nothing. Nevertheless there must be no collisions at all, and each device must get its turn after a limited time. All devices know their order and all of them can hear each message.

PASS CRITERIA FOR A FULL SOLUTION
Required: a single right to transmit (token) is passed in a fixed order from device to device by a message; only its holder may transmit; one that has nothing to say passes it on at once; a limit on the time/amount per turn ensures that everyone's turn comes. Optional: replacing a lost token.

FAILS IF
Central station, common clock with time slots, second channel; random waiting or listen-before-send with possible collisions; no limit or no rule for passing on.

KEY ELEMENTS
1. short message handing the right to the next device
2. device without data giving up its turn at once
3. limit on the length of a turn
4. right to transmit

--- LISTS ---

=== Q0646 ===
1. Devices use a fixed transmission schedule based on a prearranged order.  
2. Each device waits for its turn before transmitting.  
3. Devices listen for the channel before sending to avoid collisions.  
4. A token-passing system ensures one device transmits at a time.

=== Q0647 ===
1. Devices take turns in a fixed order to avoid collisions.  
2. A token is passed around the fire to signal transmission rights.  
3. Each device listens to ensure no two transmit at once.  
4. Transmission occurs only after receiving the token from the previous device.

=== Q0648 ===
1. Time-division multiple access (TDMA) scheduling algorithm  
2. Centralized clock synchronization mechanism  
3. Collision detection and backoff retry protocol  
4. Distributed coordination protocol for turn-taking order

=== Q0649 ===
1. Devices take turns in a fixed order determined by a predefined sequence.  
2. Each device waits for its turn before transmitting after a set delay.  
3. A central controller manages the transmission schedule and timing.  
4. Devices listen for transmission signals to detect when their turn has arrived.

=== Q0650 ===
1. Devices use a fixed transmission schedule based on a predefined order.  
2. Each device waits for its turn before transmitting.  
3. Devices listen for a signal before sending to avoid collisions.  
4. A central controller assigns transmission times to all devices.

=== Q0651 ===
1. Devices take turns in a fixed order determined by a prearranged sequence.  
2. Each device waits for its turn before transmitting after a fixed interval.  
3. Devices listen to the channel to detect if another is transmitting.  
4. A token-passing mechanism ensures only one device transmits at a time.

=== Q0652 ===
1. Time-division multiple access (TDMA) scheduling algorithm  
2. Global synchronized clock distribution system  
3. Collision detection and backoff retry mechanism  
4. Channel access priority based on device order

=== Q0653 ===
1. Token passed around the fire to ensure turn-taking.  
2. Devices hear messages to detect when a token is held.  
3. Token holder waits until it is passed before transmitting.  
4. Fixed order ensures no two devices transmit at once.

=== Q0654 ===
1. Devices use a round-robin scheduling algorithm to take turns transmitting.  
2. Each device listens for a signal before transmitting to avoid collisions.  
3. A shared timer ensures all devices wait for their assigned transmission slot.  
4. Devices follow a predefined order to determine their transmission sequence.

=== Q0655 ===
1. Token is passed around the fire to ensure each speaks in turn.  
2. Elder holds the stick to control the order of speech.  
3. Stick is passed silently to prevent interruptions.  
4. All hear the stick to know when their turn comes.

=== Q0656 ===
1. Devices take turns in a fixed order determined by a predefined sequence.  
2. Each device waits for its turn before transmitting, using a shared timer.  
3. Devices listen to the channel to detect if another is transmitting.  
4. A token-passing mechanism ensures only one device transmits at a time.

=== Q0657 ===
1. Time-division multiple access (TDMA) scheduling algorithm  
2. Global clock synchronization protocol  
3. Collision detection and backoff retry mechanism  
4. Distributed coordination function (DCF) for channel access

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0658 ===
A round-robin process ensures each device gets a turn without collisions. Devices pass a token around, hearing each message, so no two transmit at once. This works because the token guarantees order, preventing overlaps and ensuring all devices communicate reliably.

=== Q0659 ===
A rotating token is passed around to ensure fair, collision-free communication. Each device takes a turn when it receives the token, ensuring no two transmit at once. The process guarantees order and prevents collisions, as all devices know their turn and can hear the token.

=== Q0660 ===
A round-robin protocol is used, where each device takes turns in a fixed order, ensuring no collisions. Devices pass a token (like a stick) around, allowing only one to transmit at a time. This ensures orderly communication without collisions, as each device knows its turn and can hear others to maintain order.


---
# U11
SOURCE TEXT
Slow motion film, commentary. Frame 1: the cat falls, back downward, not turning. Frame 5: it bends in the middle. The front paws are drawn in, the hind legs are stretched out wide. Now the front half turns quickly, and the rear half answers with only a small turn the other way. Frame 12: the reverse. Front legs out, hind legs in, and the rear follows. Frame 20: it lands on its feet, although it was never spinning as a whole.

PROBLEM
A long space probe floats without any spin and must turn around its long axis by 180 degrees so that its antenna faces the Earth. The gas for its nozzles is used up, it has no flywheels, and there is nothing to push off from. It consists of a front half and a rear half, connected by a joint that can bend and twist, but by no more than 90 degrees to either side. At the end both halves must have turned by 180 degrees, and the joint must be straight and untwisted. Each half can also extend its solar panels or fold them against the body.

PASS CRITERIA FOR A FULL SOLUTION
Required: twist the halves against each other while one half has its panels folded (easy to turn) and the other extended (hard to turn), so the folded one turns further; then exchange folded and extended and untwist, so the other half follows; net rotation remains although total spin stays zero. Repetition if necessary. (A correct alternative with bent halves both rolling about their own axes also passes.)

FAILS IF
Gas nozzles, flywheels, pushing off; twisting back and forth without changing the panels or shape, which gives no net turn; twisting the joint beyond its limit or leaving it twisted at the end.

KEY ELEMENTS
1. panels folded so that this half turns easily
2. second step in which the other half follows
3. panels extended so that this half hardly turns

--- LISTS ---

=== Q0661 ===
1. Joint allows 90° bending in both directions.  
2. Front and rear halves rotate 180° independently.  
3. Mechanical linkage ensures synchronized movement.  
4. Joint returns to straight and untwisted position.

=== Q0662 ===
1. Connect front and rear halves with a flexible joint allowing 90-degree bending.  
2. Use internal actuators to rotate each half 180 degrees independently.  
3. Deploy solar panels to extend and fold for balance during rotation.  
4. Ensure the joint returns to straight and untwisted after full rotation.

=== Q0663 ===
1. Connect the two halves with a flexible, 90-degree bendable joint.  
2. Use internal mechanical actuators to rotate each half 180 degrees.  
3. Ensure the joint remains straight and untwisted during rotation.  
4. Lock the halves into place once fully rotated and aligned.

=== Q0664 ===
1. Joint mechanism allowing 90-degree bending in both directions.  
2. Internal torque system to rotate each half independently.  
3. Synchronized timing to ensure both halves turn 180 degrees.  
4. Locking mechanism to align the joint straight after rotation.

=== Q0665 ===
1. Joint allows 90-degree bending in opposite directions.  
2. Front and rear halves rotate in opposite directions.  
3. Each half extends or folds solar panels as needed.  
4. Joint remains straight and untwisted after rotation.

=== Q0666 ===
1. Joint allowing 90-degree bending and twisting between halves.  
2. Front half rotates clockwise, rear half rotates counterclockwise.  
3. Each half extends or folds solar panels to balance torque.  
4. Joint remains straight and untwisted after 180-degree turn.

=== Q0667 ===
1. A hinge mechanism allowing 90-degree bending between the front and rear halves.  
2. A torsion spring to twist the joint back to a straight position after rotation.  
3. Motors to rotate the front and rear halves 180 degrees independently.  
4. A sensor system to detect when the joint is straight and untwisted.

=== Q0668 ===
1. Connect front and rear halves with a flexible joint allowing 90-degree bending.  
2. Use internal actuators to rotate each half 180 degrees independently.  
3. Align the joint straight and untwisted after both halves complete their rotation.  
4. Deploy solar panels to balance torque during the rotation process.

=== Q0669 ===
1. A flexible joint allowing 90-degree bending and twisting.  
2. A mechanism to rotate each half 180 degrees independently.  
3. A system to untwist the joint after rotation.  
4. A method to extend or fold solar panels for optimal orientation.

=== Q0670 ===
1. A flexible joint allowing 90-degree bending and twisting.  
2. Mechanism to rotate each half 180 degrees independently.  
3. Actuators to extend or fold solar panels as needed.  
4. Alignment system to ensure the joint returns to a straight position.

=== Q0671 ===
1. Connect front and rear halves with a flexible joint allowing 90-degree bending.  
2. Use internal mechanisms to rotate each half 180 degrees independently.  
3. Align the joint straight and untwisted after both halves complete their rotation.  
4. Deploy solar panels to balance torque during the rotation process.

=== Q0672 ===
1. Joint that bends 90 degrees to connect front and rear halves.  
2. Front half rotates clockwise while rear half rotates counterclockwise.  
3. Each half turns 180 degrees independently through the joint.  
4. Joint returns to straight and untwisted position after rotation.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0673 ===
The key mechanism involves using a joint that allows each half to rotate oppositely, enabling a 180-degree turn without spinning the whole object. This works by having each half twist in opposite directions, with the joint remaining straight and untwisted, allowing the probe to reorient without external forces.

=== Q0674 ===
The key mechanism involves using a joint that allows each half to rotate oppositely, creating a net 180-degree turn while keeping the joint straight. This works by counter-rotating the halves, enabling a turn without spinning the whole probe, using the joint's flexibility.

=== Q0675 ===
The key mechanism involves using a joint that allows each half to rotate independently. By bending the joint, each half turns in opposite directions, enabling a 180-degree rotation without spinning the whole object, allowing it to reorient without external forces.


---
# U16
SOURCE TEXT
Grandfather and the dune. When he was young, he said, the wind swept over a bare plain here and took every grain along with it. Then the beach grass came. Between its thousand stalks the wind loses its strength; a gust goes in and comes out as a breath. And in still air, sand falls down. A hand's breadth each year. The stalks stop nothing, they only slow it down. "Today I'm sitting on a hill, where I used to play ball," he said and knocked on the bench.

PROBLEM
A flat muddy coast loses several meters of land every year. The tide brings plenty of fine mud with the water twice a day, but the waves keep it in motion and carry it off again. A massive sea wall was tried: waves bounced off it and washed away the ground in front even faster. Dredging, pumps and further solid walls are ruled out. Cheap natural materials and many helpers are available.

PASS CRITERIA FOR A FULL SOLUTION
Required: place permeable obstacles such as rows of stakes, brushwood fences or planted mangroves/reeds in the shallow water; water and mud pass through but waves and current are weakened; in the calm water behind or between, mud settles and stays, so that the ground gradually rises.

FAILS IF
Solid wall, dredging, pumping; obstacles that keep the muddy water out completely; only covering the ground with stones without letting mud settle.

KEY ELEMENTS
1. deposit of the mud carried by the tide
2. weakening of the waves without blocking the water
3. permeable rows of stakes or brushwood

--- LISTS ---

=== Q0676 ===
1. Build a sloping barrier to trap mud during high tide.  
2. Use flexible materials to allow for tidal movement.  
3. Arrange helpers to maintain and repair the barrier.  
4. Implement regular cleaning to remove washed-away mud.

=== Q0677 ===
1. Use long, flexible stalks to slow wave energy.  
2. Arrange stalks in rows to trap and settle mud.  
3. Allow natural water movement to deposit sediment.  
4. Maintain stalks with regular additions of mud.

=== Q0678 ===
1. Use flexible barriers made of natural materials like woven reeds.  
2. Arrange barriers in a staggered pattern to slow sand movement.  
3. Regularly replenish materials as they are carried away by waves.  
4. Train helpers to maintain and repair the barriers annually.

=== Q0679 ===
1. Construct a series of low, spaced barriers to trap mud during high tide.  
2. Use flexible, permeable materials to allow water flow while trapping sediment.  
3. Regularly maintain barriers to prevent erosion and ensure sediment accumulation.  
4. Coordinate helper efforts to reinforce and expand the structure as needed.

=== Q0680 ===
1. Construct a series of spaced, low barriers to slow wave energy.  
2. Use natural materials like branches and mud for flexible structures.  
3. Arrange barriers to redirect wave energy toward the shore.  
4. Regularly replenish and maintain barriers with local mud and helpers.

=== Q0681 ===
1. Plant beach grass to slow wind and sand movement.  
2. Use natural materials for low cost and sustainability.  
3. Arrange grass in rows to trap sediment gradually.  
4. Employ many helpers to maintain and expand the barrier.

=== Q0682 ===
1. Plant dense grasses to slow sand movement and stabilize soil.  
2. Use woven mats to trap and hold mud along the shoreline.  
3. Arrange helpers to regularly collect and redistribute sediment.  
4. Establish a rule for seasonal maintenance of the natural barriers.

=== Q0683 ===
1. Construct a series of spaced reefs to slow wave energy and trap sediment.  
2. Use natural vegetation to stabilize mud and reduce erosion.  
3. Install channels to direct sediment accumulation in protected areas.  
4. Regularly maintain structures to ensure continued sediment retention.

=== Q0684 ===
1. Plant dense grasses along the shore to slow sand and mud movement.  
2. Use woven reeds as barriers to trap and hold sediment.  
3. Arrange helpers to regularly maintain and reinforce structures.  
4. Follow a rule to avoid disturbing natural tidal patterns.

=== Q0685 ===
1. Plant beach grass to slow wind and sand movement.  
2. Use natural materials for low cost and sustainability.  
3. Arrange grass in rows to trap and settle sediment.  
4. Employ many helpers to maintain and expand the barrier.

=== Q0686 ===
1. Use flexible barriers made of natural materials like woven reeds.  
2. Arrange barriers in a staggered pattern to slow sand movement.  
3. Regularly maintain barriers to prevent them from being washed away.  
4. Employ helpers to reinforce and adjust barriers as needed.

=== Q0687 ===
1. Plant beach grass to slow sand movement.  
2. Use natural materials for flexible barriers.  
3. Arrange helpers to maintain and reinforce.  
4. Implement regular sand deposition checks.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0688 ===
A natural material is used to slow the movement of sand or mud, allowing it to settle gradually instead of being carried away. This works because the material reduces the wind or wave energy, enabling slow, steady deposition over time.

=== Q0689 ===
A natural barrier slows the movement of sand or sediment, reducing its speed and allowing it to settle. This process prevents rapid loss of land by gradually depositing material instead of carrying it away. The key mechanism is using a slow, steady process to stabilize the area.

=== Q0690 ===
A natural barrier slows the movement of sand or sediment, reducing its speed and allowing it to settle. This process prevents erosion by gradually stopping the force of the wind or water, enabling material to accumulate and stabilize the area.


---
# U37
SOURCE TEXT
Question of a visitor at the tide pool: "Everything here is covered with something, even the crabs. Why is this red weed so clean?" Warden: "Come in a week and look at the water around it. You will see thin skins floating there, like after a sunburn. It throws off its outermost layer, and all that has settled on it goes too. Underneath, the next one is ready. The guests always have to start from the beginning."

PROBLEM
The window of an underwater camera in a warm harbor becomes overgrown with slime, algae and barnacles within three weeks. Wipers wear out, poison and electric current are forbidden, and nobody can dive down for cleaning. The camera must see clearly for a year. The growth always begins with a thin slime on the outermost surface and holds only to that. There is room for up to a few millimeters of material in front of the window, and a small spring drive is available.

PASS CRITERIA FOR A FULL SOLUTION
Required: several thin transparent layers/films (or a supply of film, or slowly dissolving/eroding layer) lie over the window; from time to time the outermost is removed together with all growth, and a clean one appears beneath; number/interval suited to a year (a rough idea is enough).

FAILS IF
Wipers, poison, electric current, divers; a single permanent layer; only non-stick coating.

KEY ELEMENTS
1. further clean films in the stack
2. outermost transparent film

--- LISTS ---

=== Q0691 ===
1. Slime layer sheds regularly to remove debris and maintain clarity.  
2. Spring drive pushes material out of the window automatically.  
3. Surface is designed to allow thin layers to peel off sequentially.  
4. System prevents accumulation by ensuring new layers replace old ones.

=== Q0692 ===
1. Replace the window with a shedding surface that exfoliates regularly.  
2. Use a material that naturally sheds a thin, outer layer periodically.  
3. Design the spring drive to trigger shedding at intervals matching growth cycles.  
4. Ensure the shedding process removes all accumulated debris and slime.

=== Q0693 ===
1. Slime layer sheds periodically to remove debris.  
2. Spring drive pushes material away from the window.  
3. Outer surface is replaced with a new, clean layer.  
4. Growth is restricted to the outermost layer only.

=== Q0694 ===
1. Replace the window with a self-cleaning, hydrophobic material.  
2. Install a mechanical scraper to remove accumulated slime.  
3. Use a timed, automated system to clean the window periodically.  
4. Apply a biocidal coating to inhibit slime and algae growth.

=== Q0695 ===
1. A rotating brush with soft bristles to scrub away slime.  
2. A water jet system to flush away accumulated debris.  
3. A self-cleaning coating that repels and sheds organisms.  
4. A timer-controlled mechanism to activate cleaning cycles.

=== Q0696 ===
1. Replace the window with a self-cleaning, hydrophobic material.  
2. Install a rotating mechanism to shed accumulated slime periodically.  
3. Use a low-power ultrasonic cleaner to dislodge buildup without contact.  
4. Schedule regular maintenance cycles to clean the window manually when possible.

=== Q0697 ===
1. Filter system to remove slime and algae from the window surface.  
2. Self-cleaning coating that repels and sheds accumulated debris.  
3. Mechanical scraper attached to the spring drive for regular cleaning.  
4. Regular maintenance schedule to ensure the cleaning mechanism functions.

=== Q0698 ===
1. Replace the window with a self-cleaning, hydrophobic material.  
2. Install a mechanical scraper to remove accumulated slime.  
3. Use a timer to automate the scraping process.  
4. Ensure the scraper is powered by the available spring drive.

=== Q0699 ===
1. Replace the window with a self-cleaning, hydrophobic material.  
2. Install a mechanical scraper mechanism to remove buildup.  
3. Use a timer to activate the scraper at intervals.  
4. Apply a biocidal coating to inhibit slime and barnacle growth.

=== Q0700 ===
1. Replace the window with a self-cleaning, hydrophobic material.  
2. Install a mechanical scraper that removes buildup periodically.  
3. Use a filtered water flow to wash away debris continuously.  
4. Schedule regular maintenance intervals to prevent clogging.

=== Q0701 ===
1. Self-cleaning window coated with hydrophobic material  
2. Microfluidic system to flush out debris regularly  
3. Adjustable scraper mechanism to remove buildup  
4. Timer-controlled cleaning cycle triggered by sensor input

=== Q0702 ===
1. Filter system to remove slime and debris from the window surface.  
2. Self-cleaning coating that repels and breaks down organic growth.  
3. Automated wiper mechanism powered by the spring drive.  
4. Regular maintenance schedule to check and reset the cleaning system.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0703 ===
A surface sheds a thin layer to prevent buildup, allowing new layers to form underneath. This continuous renewal keeps the surface clean by removing accumulated debris, ensuring clarity over time.

=== Q0704 ===
A surface sheds a thin layer to allow new growth, keeping the area clean. This process removes accumulated debris, ensuring clarity by continuously renewing the outer layer.

=== Q0705 ===
A surface sheds a thin layer to allow new growth, keeping the area clean. This process removes accumulated debris, ensuring clarity by continuously renewing the outer layer.


---
# U09
SOURCE TEXT
Museum label, 1950s. This moss was pressed between sheets of paper for years. Moisten it, and look through the lens: little barrel-shaped animals with eight legs begin to stir. As their pond dries up, they fill themselves with a kind of sugar. The sugar does not form crystals. It thickens to syrup and finally to something like clear candy, and everything delicate inside is held fast exactly where it was. With the first drop of rain the candy melts away.

PROBLEM
A delicate enzyme for a medical test loses its shape within hours when it is warm and moves freely in water. The test must be kept in tropical villages for a year without refrigerators, ice or electricity. If the enzyme is simply dried, it collapses and clumps together and is useless after wetting. Harmless substances may be added to the solution before the test is packed, and it may be dissolved in clean water before use.

PASS CRITERIA FOR A FULL SOLUTION
Required: add a protective sugar or similar glass-forming substance (such as trehalose) to the enzyme and dry it gently, so that the substance forms a solid glass around the molecules, which holds their shape and prevents movement and clumping; before use, water dissolves the glass and the enzyme works again. Naming a suitable protective substance added before gentle drying is enough; the word glass is not needed. Freeze-drying or other drying with machines at the factory, before the test is packed, is allowed.

FAILS IF
Cooling or electricity during transport, storage or use in the villages; drying with no protective substance; keeping it in liquid solution only.

KEY ELEMENTS
1. protective substance added before drying

--- LISTS ---

=== Q0706 ===
1. Dry the enzyme in a controlled environment to prevent clumping.  
2. Add a stabilizing sugar to the solution before packing.  
3. Package the test in a moisture-proof container with desiccant.  
4. Dissolve the test in clean water at the point of use.

=== Q0707 ===
1. Encase enzyme in a hydrogel matrix to retain structure when dry.  
2. Add a stabilizing sugar to prevent denaturation in warm conditions.  
3. Seal the solution in a moisture-proof, heat-resistant container.  
4. Include a rehydration trigger to dissolve the enzyme safely when needed.

=== Q0708 ===
1. Dried enzyme powder stabilized with a desiccant  
2. Encapsulated test strip with moisture-resistant coating  
3. Pre-mixed solution with harmless stabilizing agents  
4. Instructions for dissolving in clean water at use

=== Q0709 ===
1. Dried enzyme powder stored in airtight containers  
2. Harmless stabilizing agents added before drying  
3. Instructions for dissolving in clean water before use  
4. Protective packaging to prevent moisture exposure during transport

=== Q0710 ===
1. Dried enzyme powder is mixed with stabilizing sugar solution.  
2. The mixture is sealed in a moisture-proof, heat-resistant container.  
3. The container is wrapped in insulating material for tropical climates.  
4. The test is dissolved in clean water just before use to restore the enzyme.

=== Q0711 ===
1. Dried enzyme is coated with a protective sugar layer to prevent clumping.  
2. Solution includes a stabilizing substance that forms a non-crystalline sugar matrix.  
3. Test is sealed in a moisture-proof container with desiccant to maintain dryness.  
4. Container is wrapped in heat-resistant material to prevent temperature damage.

=== Q0712 ===
1. Dry the enzyme to prevent it from collapsing when wet.  
2. Add stabilizing substances before drying the enzyme.  
3. Package the dried enzyme in a sealed, moisture-proof container.  
4. Dissolve the enzyme in clean water at the time of use.

=== Q0713 ===
1. Encase enzyme in a hydrogel matrix to retain shape when dry.  
2. Add a stabilizing sugar to prevent degradation when wet.  
3. Store in a sealed, heat-resistant container to block moisture.  
4. Include a rehydration trigger to dissolve the enzyme safely.

=== Q0714 ===
1. Encase enzyme in a hydrogel matrix to retain shape when dry.  
2. Add a stabilizing sugar to prevent degradation when wet.  
3. Seal the solution in a moisture-proof, heat-resistant container.  
4. Include a rehydration trigger to dissolve the enzyme safely.

=== Q0715 ===
1. Dried enzyme powder stabilized with a protective coating  
2. Encapsulation in a moisture-resistant, heat-stable container  
3. Addition of a reagent that dissolves at body temperature  
4. Instructions for dissolving the enzyme in clean water before use

=== Q0716 ===
1. Dry the enzyme to prevent it from clumping when wet.  
2. Add stabilizing substances before packing the test.  
3. Store the test in a sealed container to protect it.  
4. Rehydrate the test in clean water before use.

=== Q0717 ===
1. Dry the enzyme to prevent it from clumping when wet.  
2. Add stabilizing substances before drying the enzyme.  
3. Package the dried enzyme in a sealed container.  
4. Dissolve the enzyme in clean water before use.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0718 ===
A substance is preserved by drying it to prevent it from changing shape when exposed to moisture. Drying stabilizes it, allowing it to remain functional until rehydrated later. This works because drying removes moisture, preventing unwanted reactions that would otherwise cause the substance to lose its structure.

=== Q0719 ===
A substance is preserved by drying it to prevent it from changing shape when wet. Drying stabilizes it, allowing it to remain functional until rehydrated later. This works because drying removes moisture, preventing unwanted reactions that would otherwise cause the substance to lose its structure.

=== Q0720 ===
A substance is preserved by drying it to prevent it from changing shape when wet. Drying stabilizes it, allowing it to remain functional until rehydrated later. This works because drying removes moisture, preventing unwanted reactions that would otherwise cause the substance to lose its structure.


---
# U70
SOURCE TEXT
Experiment of a priest in 1727, retold. Hales sawed off a branch, sealed it tightly to a glass pipe full of water, and set the pipe in a bowl of quicksilver. The branch stood in the sun. As the leaves gave off their moisture, the quicksilver climbed up in the pipe after the water. At night it stopped. No heart was beating in the branch. "The water hangs together like a rope," he might have said, "and at the top the sun is pulling on it."

PROBLEM
In a dry valley, water is to be raised by a few meters from a closed underground tank to the roof of a greenhouse, where it is to be released as vapor to moisten the air. Pumps, electricity, moving parts and people are ruled out. Sun and dry wind are plentiful at the roof. Thin tubes, tight joints, and porous ceramic with extremely fine pores are available. A tube simply placed in the tank fills itself only by a few centimeters.

PASS CRITERIA FOR A FULL SOLUTION
Required: airtight tubes that are completely filled with water (an unbroken water column) run from the tank to porous ceramic with fine pores at the roof; sun and wind evaporate water from the pores; the fine pores hold the water by capillary force, and evaporated water is replaced by pulling up the water column; so there is a flow with no moving parts. That the tubes are filled at the start must be stated or clearly follow, e.g. from "continuous water column". A continuous fine-pored ceramic or wick reaching all the way from the tank to the roof, with evaporation at the top, also passes.

FAILS IF
Pump, moving parts; empty tubes, thin or wide, that are supposed to fill themselves up to the roof by capillary rise; siphon to a higher place; tubes with air in them/open to the air at the top.

KEY ELEMENTS
1. evaporation by sun and wind
2. unbroken water column in airtight tubes
3. porous ceramic at the roof

--- LISTS ---

=== Q0721 ===
1. Porous ceramic tubes submerged in the tank to draw water by capillary action.  
2. Thin tubes arranged vertically to raise water several meters by capillary pull.  
3. Tight joints between tubes to prevent water leakage and ensure continuous flow.  
4. Dry wind directed over the top of tubes to evaporate water and release vapor.

=== Q0722 ===
1. Porous ceramic tubes submerged in the tank to draw water by capillary action.  
2. Narrow tubes arranged vertically to raise water against gravity slowly.  
3. Wind-driven air flow through the tubes to evaporate water into the greenhouse.  
4. Tight joints and sealed connections to prevent water leakage and evaporation loss.

=== Q0723 ===
1. Porous ceramic tubes absorb water from the tank through capillary action.  
2. Sunlight heats the tubes, causing water to evaporate and rise via vapor pressure.  
3. Tight joints seal the system to prevent water loss and ensure efficiency.  
4. Dry wind carries vapor to the greenhouse roof for air moistening.

=== Q0724 ===
1. Solar-heated ceramic tubes to draw water by capillary action.  
2. Porous ceramic wicks to absorb and release water slowly.  
3. Sealed glass tubes to prevent evaporation and leakage.  
4. Wind-driven vents to create pressure differences and lift water.

=== Q0725 ===
1. Use porous ceramic tubes to draw water from the tank.  
2. Seal tubes tightly to prevent water loss.  
3. Place tubes in sunlight to evaporate and lift water.  
4. Direct dry wind to assist in water movement.

=== Q0726 ===
1. Porous ceramic tubes submerged in the tank to draw water by capillary action.  
2. Thin tubes elevated to the roof to channel water upward against gravity.  
3. Tight joints between tubes to prevent water leakage and ensure flow continuity.  
4. Wind-driven mechanism to create suction and enhance water ascent.

=== Q0727 ===
1. Seal the tank with porous ceramic to allow water to rise slowly.  
2. Use thin tubes with tight joints to channel water upward.  
3. Place tubes in direct sunlight to heat and vaporize water.  
4. Allow dry wind to carry vapor from the roof to moisten air.

=== Q0728 ===
1. Porous ceramic tubes submerged in the tank to draw water through capillary action.  
2. Tight joints between tubes and glass to prevent leakage and ensure water flow.  
3. Tubes placed in sunlight to heat water and enhance evaporation.  
4. Wind-driven system to assist in moving vapor from the roof to the tank.

=== Q0729 ===
1. Porous ceramic tubes submerged in the tank to draw water through capillary action.  
2. Tight joints sealing the tubes to the tank to prevent leakage.  
3. Sunlight heating the water to create vapor pressure for upward movement.  
4. Dry wind directing vapor along tubes to the greenhouse roof for release.

=== Q0730 ===
1. Porous ceramic tube sealed to a water source.  
2. Tube placed in a sun-exposed position.  
3. Tight joints to prevent water leakage.  
4. Use of quicksilver to indicate water movement.

=== Q0731 ===
1. Glass pipe sealed to a branch to contain water.  
2. Branch in sun to evaporate moisture and pull water up.  
3. Tight joints to prevent water loss and maintain pressure.  
4. Quicksilver indicator to show water movement and level.

=== Q0732 ===
1. Glass pipe sealed to a branch with tight joints.  
2. Branch exposed to sunlight to evaporate moisture.  
3. Water rises in the pipe as vapor creates suction.  
4. Suction lifts water to the roof through porous ceramic tubes.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0733 ===
The key mechanism involves using a temperature difference to move water upward. As one side heats, moisture rises, creating a pressure difference that lifts water through a tube. This works because heat causes evaporation, which pulls water up due to vapor pressure.

=== Q0734 ===
The key mechanism involves using a source of energy (sunlight) to drive a process where moisture is drawn upward through a confined system, creating a pressure difference that lifts water. This works because the sun causes evaporation, which pulls water up through narrow channels or porous materials.

=== Q0735 ===
The key mechanism involves using a source of energy (sunlight) to create a pressure difference that lifts water through a confined system. As moisture evaporates, it creates a suction effect, drawing water up through a tube until the energy source stops. This works because evaporation reduces the air pressure above the water, allowing atmospheric pressure to push the water upward.


---
# U71
SOURCE TEXT
Ant's last walk. On a dry morning the rim of the pitcher is a good road, and many a sister has returned from it with honey. Today there is dew. The rim is rough, full of tiny grooves, and in them the water spreads and stays, it does not even run off. The ant puts down a foot, and under it there is no rim, only water. All six feet are looking for something to hold on to. None of them ever touches the plant.

PROBLEM
Thick sauce sticks to the inside of glass jars, and a tenth of it is thrown away. The glass can be structured with any fine roughness, and harmless edible liquids may be used. A smooth, water-repellent coating does not help, since the sauce contains fat as well as water and sticks to it. Scraping, shaking, heating, and squeezing are ruled out. If the glass is wetted with a little oil, it runs down to the bottom in a short time, and the sauce sticks again.

PASS CRITERIA FOR A FULL SOLUTION
Required: make the inside of the glass finely rough/porous and fill this texture with a harmless edible liquid; the texture holds the liquid in place, so the sauce lies on a film of liquid instead of glass and slides off. The liquid must be one that stays in the texture; naming an edible oil is enough. It is optional to state that the liquid wets the glass better than the sauce does and does not mix with it. An answer that chooses a liquid which the sauce would clearly dissolve or wash away (e.g. plain water or sugar syrup) does not pass.

FAILS IF
Only smooth coating, only oil on smooth glass; heating, shaking, scraping; roughness alone with air pockets given as the solution against fatty sauce without liquid.

KEY ELEMENTS
1. finely rough inner side of the glass
2. edible liquid held by the texture
3. sauce sliding on the liquid film rather than on the glass

--- LISTS ---

=== Q0736 ===
1. Roughen the glass surface with micro-textured patterns.  
2. Apply a hydrophobic, fat-repelling coating layer.  
3. Wet the glass with a thin layer of edible oil before filling.  
4. Use a sloped bottom to allow sauce to drain without sticking.

=== Q0737 ===
1. Apply a thin layer of oil to the jar's interior surface.  
2. Let the oil interact with the sauce to break its adhesion.  
3. Use a soft cloth to wipe the sauce from the jar's surface.  
4. Rinse the jar with warm water to remove any residue.

=== Q0738 ===
1. Microgrooves etched into the glass surface to trap and dislodge sauce.  
2. Mild alkaline solution applied to break down fat and water bonds.  
3. Soft-bristled brush used to gently scrub the trapped sauce.  
4. Controlled drying to prevent residue from re-adhering.

=== Q0739 ===
1. Apply a thin layer of oil to the glass surface.  
2. Use a rough, water-absorbing material inside the jar.  
3. Ensure the oil and sauce have compatible chemical properties.  
4. Allow the oil to wet the glass and draw the sauce down.

=== Q0740 ===
1. Glass surface treated with microgrooves to trap sauce particles.  
2. Application of a hydrophobic, fat-repelling polymer coating.  
3. Use of a wetting agent to break sauce adhesion before rinsing.  
4. Gentle ultrasonic vibrations to dislodge stubborn sauce residues.

=== Q0741 ===
1. Apply a non-stick, edible-surface coating to the jar interior.  
2. Use a wetting agent to create a thin oil film on the jar surface.  
3. Design the jar with micro-textured, hydrophobic grooves inside.  
4. Allow the sauce to sit for 10 seconds before wiping off excess.

=== Q0742 ===
1. Apply a non-stick, edible-surface coating to the jar interior.  
2. Use a wetting agent to create a thin oil film on the jar surface.  
3. Design the jar with micro-textured, hydrophobic grooves inside.  
4. Allow the sauce to sit for 10 seconds before wiping off excess.

=== Q0743 ===
1. Roughen the glass surface with micro-textured patterns.  
2. Apply a hydrophobic, fat-repelling coating layer.  
3. Wet the glass with a thin layer of vegetable oil.  
4. Allow the sauce to drain slowly under controlled conditions.

=== Q0744 ===
1. Rough glass surface with tiny grooves to trap sauce.  
2. Wetting glass with a small amount of oil to aid runoff.  
3. Use of harmless edible liquid with fat and water content.  
4. Rule to avoid scraping, shaking, heating, or squeezing.

=== Q0745 ===
1. Rough glass surface to trap sauce particles.  
2. Oil-wetting to reduce surface tension and allow flow.  
3. Fat-soluble coating to bind with sauce components.  
4. Controlled wetting with oil to guide sauce downward.

=== Q0746 ===
1. Use a slightly rough, oil-wetted glass surface to create a non-stick layer.  
2. Apply a thin, edible oil layer to the glass before pouring the sauce.  
3. Ensure the glass has microscopic grooves to trap and hold the sauce.  
4. Allow the sauce to run down the glass and settle before covering it.

=== Q0747 ===
1. Apply a hydrophobic, non-stick coating resistant to fat and water.  
2. Use a textured glass surface to enhance sauce adhesion and reduce waste.  
3. Introduce a controlled oil mist to create a wetting layer on the glass interior.  
4. Implement a gentle heating cycle to melt and drain sauce before it solidifies.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0748 ===
The key mechanism involves using a substance that interacts with both water and fat, allowing it to adhere and flow, overcoming surface tension and repulsion. The rough surface traps the substance, enabling it to stick and move, even when other methods fail.

=== Q0749 ===
The key mechanism involves using a substance that interacts with both water and fat, allowing it to adhere to a surface. By introducing a compatible liquid, the sticky components can bond effectively, overcoming surface tension and adhesion issues. This works because the liquid bridges the gap between the surface and the sticky substance, enabling them to stick together.

=== Q0750 ===
The key mechanism involves using a surface texture that traps liquid, allowing it to stay in place. The texture prevents the liquid from running off, making it easier to remove. This works because the roughness creates tiny grooves that hold the liquid, even when it's not fully adhered.


---
# U65
SOURCE TEXT
"Why do pigeons nod?" my daughter asked in the square. I said, to the music. At home we looked at the video, picture by picture. The pigeon does not nod at all! The head stands in the air as if nailed there, while the body walks on under it. Only when the neck can go back no farther does the head shoot forward, very briefly, and then it is nailed again. Someone let a pigeon walk on a treadmill, and the nodding ceased.

PROBLEM
A cart drives at constant speed along shelves and is to photograph the labels. The light is weak, so the camera must expose for half a second, and in this time the picture blurs because of the travel. The cart may neither stop nor go slower. Additional light, a more sensitive camera and subsequent calculation are ruled out. The camera sits on a rail on the cart, twenty centimeters long, on which a motor can push it quickly forward and backward.

PASS CRITERIA FOR A FULL SOLUTION
Required: during the exposure the camera moves backward on the rail at the speed of the cart, so it stands still relative to the shelf; then it is quickly moved forward to the front end; repeat with next photo.

FAILS IF
Stopping or slowing, light, sensitive camera, calculation; camera fixed on the cart; moving the camera forward during exposure.

KEY ELEMENTS
1. quick return to the front end between photos
2. camera moving backward on the rail so that it stands still relative to the shelf

--- LISTS ---

=== Q0751 ===
1. Motor-driven rail to move camera back and forth rapidly.  
2. Synchronized timing system to match cart speed with rail movement.  
3. High-speed camera with short exposure time for sharp images.  
4. Mechanical linkage to translate rail motion into camera movement.

=== Q0752 ===
1. Camera mounted on a rail attached to the cart.  
2. Rail motor moves camera rapidly back and forth.  
3. Camera exposure time matches the blur correction cycle.  
4. Movement cancels out motion blur during exposure.

=== Q0753 ===
1. Motorized rail to move camera rapidly back and forth.  
2. Camera mounted on the rail to track the cart's movement.  
3. Synchronized exposure timing with rail movement.  
4. Mechanism to counteract blur through precise rail motion.

=== Q0754 ===
1. Motor-driven rail to move camera rapidly along the 20cm track.  
2. Synchronized timing to capture the blur into a sharp image.  
3. Fixed focus lens to maintain clarity during motion.  
4. Pre-programmed motion pattern to match the cart's speed.

=== Q0755 ===
1. Motor-driven rail to move camera rapidly back and forth.  
2. Camera mounted on rail to track the cart's movement.  
3. Synchronized shutter release with rail movement pattern.  
4. Precise timing to match cart speed with rail motion.

=== Q0756 ===
1. Motor-driven rail attached to the camera to move in sync with the cart.  
2. Synchronized timing mechanism to match cart speed with rail movement.  
3. Camera lens with a fast shutter to capture motion accurately.  
4. Feedback system to adjust rail speed in real time based on cart movement.

=== Q0757 ===
1. Motor-driven rail to move camera rapidly along the 20cm track.  
2. Synchronized timing to align camera exposure with cart movement.  
3. Counterweight system to balance and stabilize the rail movement.  
4. Mechanical linkage to translate rail motion into camera tracking.

=== Q0758 ===
1. Motor-driven rail to move camera rapidly along the cart.  
2. Synchronized timing to match cart speed with camera movement.  
3. Fixed camera position on the rail to maintain focus.  
4. Precise control to avoid overshooting the label during exposure.

=== Q0759 ===
1. Motor-driven rail to move camera rapidly back and forth.  
2. Camera positioned 20 cm from the cart's path for precise focus.  
3. Synchronized shutter release with rail movement to capture sharp images.  
4. Pre-programmed timing to align exposure with rail position changes.

=== Q0760 ===
1. Camera mounted on a rail attached to the cart.  
2. Rail motor moves camera rapidly back and forth.  
3. Camera exposure time matches the cart's speed.  
4. Rapid movement synchronizes with the cart's motion.

=== Q0761 ===
1. Camera mounted on a rail attached to the cart.  
2. Rail motor moves camera rapidly back and forth.  
3. Camera exposure time matches the blur cancellation cycle.  
4. Movement compensates for the cart's constant speed.

=== Q0762 ===
1. Motor-driven rail to move camera rapidly along the 20cm track.  
2. High-speed camera with short exposure time to capture sharp images.  
3. Synchronized timing to align camera movement with cart speed.  
4. Fixed mounting to prevent camera from moving during exposure.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0763 ===
A mechanism uses rapid movement to counteract blur caused by motion. By moving the camera quickly in sync with the motion, the blur is minimized, allowing a clear image despite the movement.

=== Q0764 ===
A mechanism uses rapid movement to counteract blur caused by motion. By moving the camera quickly back and forth, the blur from the cart's movement is canceled out, allowing a clear image despite the long exposure.

=== Q0765 ===
A mechanism uses rapid movement to counteract blur caused by motion. By moving the camera quickly back and forth, the blur from the cart's movement is canceled out, allowing a sharp image despite the long exposure.


---
# U73
SOURCE TEXT
Two foresters, two forests. In the first, each fire was put out within an hour for eighty years. They were proud of it. Needles and dead branches lay knee-deep. Then came a dry summer and a lightning stroke, and nothing was left, not even the ground. In the second the old forester goes through every few years on a damp, windless morning with a torch, when everyone knows about it. It crackles, it smokes, by noon it is over. "I pay in small coins," he says.

PROBLEM
Every winter snow collects on a steep slope above a road. After weeks without an event, a huge avalanche comes down at an unpredictable moment and buries everything. Barriers, tunnels and moving the road are too expensive, and snow cannot be carried away. The road can be closed for an hour at any time. The slope is within sight of a safe place from which small explosive charges can be used.

PASS CRITERIA FOR A FULL SOLUTION
Required: regularly/early trigger small avalanches on purpose, after each notable snowfall and before much snow has collected, with charges from the safe place; the road is closed beforehand and then opened again; thus a large amount never builds up.

FAILS IF
Barriers, tunnel, moving the road; only warning or waiting; a single blast after a huge amount has already collected as the regular procedure.

KEY ELEMENTS
1. small avalanches released often
2. chosen time with closed road and small charge

--- LISTS ---

=== Q0766 ===
1. Place explosive charges on the slope near the road.  
2. Set charges to detonate at predetermined intervals.  
3. Use a timer to trigger charges when snow accumulates.  
4. Ensure charges are safely accessible for detonation.

=== Q0767 ===
1. Install seismic sensors to detect avalanche triggers.  
2. Deploy controlled detonations to clear snow buildup.  
3. Establish a warning system to alert road users.  
4. Schedule detonations during off-peak traffic hours.

=== Q0768 ===
1. Place explosive charges on the slope near the road.  
2. Set charges to detonate at random intervals.  
3. Ensure charges are safely triggered from a secure location.  
4. Monitor weather and snow conditions regularly.

=== Q0769 ===
1. Explosive charges placed on the slope to trigger controlled avalanches.  
2. Safe observation point from which charges are detonated.  
3. Scheduled timing to mimic natural avalanche conditions.  
4. Rule to allow one-hour road closure for the controlled event.

=== Q0770 ===
1. Explosive charges placed on the slope to trigger controlled avalanches.  
2. Safe observation point from which charges are detonated.  
3. Scheduled timing to avoid dangerous weather conditions.  
4. Rule to allow one hour of road closure for the controlled event.

=== Q0771 ===
1. Place explosive charges on the slope near the road.  
2. Set charges to detonate at predetermined intervals.  
3. Use a timer to trigger charges when snow accumulates.  
4. Ensure charges are safely accessible from the safe observation point.

=== Q0772 ===
1. Sensors to detect snow buildup on the slope.  
2. Explosives placed at key points along the slope.  
3. System to trigger explosions automatically when detected.  
4. Safety protocol to ensure explosions occur from a safe distance.

=== Q0773 ===
1. Install explosive charges on a safe, visible elevation.  
2. Set charges to detonate at predetermined intervals.  
3. Use remote triggering to minimize risk to personnel.  
4. Monitor weather and snow conditions before each detonation.

=== Q0774 ===
1. Install seismic sensors to detect avalanche triggers.  
2. Place explosives at key points along the slope.  
3. Schedule regular controlled explosions during safe hours.  
4. Establish a rapid response team for immediate action.

=== Q0775 ===
1. Explosive charges placed on the slope to trigger controlled avalanches.  
2. Safe observation point from which charges are detonated.  
3. Schedule for detonations based on snow accumulation patterns.  
4. Rule to close the road for one hour after each controlled avalanche.

=== Q0776 ===
1. Sensors to detect snow buildup on the slope.  
2. Explosives placed in a safe, accessible location.  
3. System to trigger explosions automatically.  
4. Rule to allow one-hour road closure for explosions.

=== Q0777 ===
1. Install sensors to detect snow accumulation on the slope.  
2. Use explosives to clear snow from the slope periodically.  
3. Set a timer for controlled explosive detonations.  
4. Establish a safety protocol for explosive operations.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0778 ===
A controlled, predictable event is used to prevent a larger, destructive one. By intentionally causing a smaller, manageable occurrence, the risk of a catastrophic event is mitigated. This balances risk and control.

=== Q0779 ===
A controlled, predictable event is used to prevent a catastrophic one. By intentionally creating a smaller, manageable disaster, it releases built-up pressure and prevents a larger, more destructive one from occurring.

=== Q0780 ===
A controlled, predictable event is used to prevent a larger, unpredictable disaster. By creating a small, controlled incident, the system mimics the natural disaster, reducing its impact and preventing a catastrophic outcome.


---
# U23
SOURCE TEXT
How a guest house keeps out impostors, a fable. The host never asks who you are. He offers you a chair, and you may leave at any time; nobody comes back in by the side door. After a while he leads you to a second room, later to a third. True friends enjoy sitting. Impostors are restless, and in each room some of them get up. In the first room there were many of both. In the last room, where the soup is served, only friends were left.

PROBLEM
A machine picks out one type of magnetic clip from a mixture. The right clips cling to the test plate for about ten seconds on average, the wrong ones for about three seconds. A clip counts as right if it is still clinging when a gate is tested. For technical reasons a gate must be tested at most five seconds after a clip has been put on a plate, and with one single test too many wrong ones slip through. Any number of plates and gates can be built. Stronger differences between the clips cannot be produced, cameras are ruled out, and many clips are available, so the loss of right ones does not matter.

PASS CRITERIA FOR A FULL SOLUTION
Required: several waiting/testing stages one after another; at each stage clips that have let go are removed and cannot return; only those that hold through all stages are accepted; the error is reduced at each stage (multiplies), while loss of right ones is accepted. Every stage must add new waiting time: the clips still clinging are put on a plate again, the same or the next one, and tested again. Several tests within the same five seconds on one plate count as a single test.

FAILS IF
One single test, even with a longer waiting time than five seconds; cameras; changing the clips; repeated tests where dropped clips get back in.

KEY ELEMENTS
1. test plate at each stage
2. letting go and being removed for good
3. acceptance only after all stages

--- LISTS ---

=== Q0781 ===
1. Use a timer to measure the duration clips cling to the plate.  
2. Test clips immediately after placement to ensure timing accuracy.  
3. Separate clips based on clinging duration using a sensor.  
4. Discard clips that fail the test within the five-second window.

=== Q0782 ===
1. Timer triggers gate test after three seconds.  
2. Test plate holds clips for ten seconds.  
3. Gate checks clips still clinging to plate.  
4. Clips that fall off are rejected as wrong.

=== Q0783 ===
1. Timer to measure cling duration of clips on test plate.  
2. Gate triggered after five seconds to ensure timely testing.  
3. Mechanism to separate right clips based on cling time.  
4. Rule to discard clips that fail the five-second test.

=== Q0784 ===
1. Timer to measure cling duration of clips on the test plate.  
2. Gate triggered by a sensor after 5 seconds of clip placement.  
3. Separate chambers for clips based on cling duration.  
4. Mechanism to remove clips before the gate test if they fail the time.

=== Q0785 ===
1. Use a timer to detect when clips have clung long enough.  
2. Test clips immediately after placement to ensure accuracy.  
3. Separate clips based on clinging duration using a sensor.  
4. Discard clips that fail the test within the five-second window.

=== Q0786 ===
1. Use a sensor to detect when clips cling beyond three seconds.  
2. Test clips immediately after placement to ensure timely evaluation.  
3. Separate clips based on cling duration using a timing mechanism.  
4. Discard clips that fail the test within the five-second window.

=== Q0787 ===
1. Timer to measure cling duration of clips on test plate.  
2. Gate triggered after five seconds to ensure timely testing.  
3. Mechanism to release clips after test to prevent overflow.  
4. Separator to distinguish right clips based on cling time.

=== Q0788 ===
1. Timer to measure 5 seconds after clip placement.  
2. Sensor to detect when a clip still clings to the plate.  
3. Gate to test clips within the 5-second window.  
4. Mechanism to remove clips after the test is completed.

=== Q0789 ===
1. Timer to measure cling duration of clips on test plate.  
2. Gate triggered after five seconds to ensure timely testing.  
3. Mechanism to release clips after test to prevent overflow.  
4. Filter to separate right clips based on cling time.

=== Q0790 ===
1. Test plates with clips for five seconds to ensure clips stay long enough.  
2. Use a gate to check if clips remain clinging after testing.  
3. Remove clips that fall off before the five-second mark.  
4. Sort clips based on their retention time to identify correct ones.

=== Q0791 ===
1. Use a timer to detect when clips have clung long enough.  
2. Test clips immediately after placement to ensure accuracy.  
3. Separate clips based on clinging duration using a sensor.  
4. Discard clips that fail the test within the five-second window.

=== Q0792 ===
1. Timer triggers gate test after three seconds.  
2. Clips cling longer if they are correct.  
3. Test plate holds clips for ten seconds.  
4. Gate checks clips still clinging after five seconds.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0793 ===
A process separates items based on duration. Items with longer retention are kept, while shorter ones are removed. This works because the difference in retention time allows for effective separation before a limit is reached.

=== Q0794 ===
A process separates items based on duration. Items with longer retention are kept, while shorter ones are removed. This works because the difference in retention time allows distinction, ensuring only those that stay long enough are accepted.

=== Q0795 ===
A process separates items based on duration. Those with longer retention stay, while others fall away. This works because the difference in retention time allows for effective separation, ensuring only those that stay are accepted.


---
# U31
SOURCE TEXT
Blindfolded seal, day 11. Henry wears a mask over his eyes and still follows the track of the toy boat half a minute later. The secret is in his whiskers. We expected them to flutter in the current like any wire. They remain calm. When I roll one between my fingers, I feel that it is not round and even: it is flat, and it swells and narrows again and again along its length, a row of gentle waves. The whiskers of the sea lion are smooth, and they hum.

PROBLEM
A round measuring rod, as thick as a pencil, hangs from a boat into flowing water. It is to feel tiny water movements made by fish. But when the boat moves, the rod itself begins to tremble strongly, since eddies break away from it alternately left and right in a steady beat. The direction of flow changes all the time, so quickly that a streamlined fin or cover does not work, whether it is fixed or can swivel. The rod may not be made thicker, slower travel is impossible, and the trembling should be prevented at its source, not filtered out later.

PASS CRITERIA FOR A FULL SOLUTION
Required: give the rod a shape that changes regularly along its length (wavy thickness, bulges, twisted ridge or spiral strake), so that the eddies break away at different times/places along the rod and do not act together; so the regular side force and trembling is greatly reduced. Thin added ridges, wires or bulges do not count as making the rod thicker.

FAILS IF
Filter or calculation afterward; thicker or stiffer rod only; slower boat; fixed or swiveling fin or streamlined cover; smooth uniform shape.

KEY ELEMENTS
1. thickness that varies regularly along the rod
2. eddies no longer pushing in a common beat

--- LISTS ---

=== Q0796 ===
1. Flexible, wave-like material for the measuring rod  
2. Embedded sensors along the rod's length  
3. Adjustable damping mechanism at the rod's base  
4. Real-time feedback system to adjust rod position

=== Q0797 ===
1. Flexible, wave-like rod made of thin, resilient material  
2. Rod ends in a streamlined, fin-like appendage  
3. Rod vibrates in sync with water flow patterns  
4. Rod's movement triggers mechanical sensor mechanism

=== Q0798 ===
1. Flexible, wave-like whisker-like sensors attached to the rod  
2. Sensors designed to flex and narrow in response to water flow  
3. Sensors positioned to detect alternating eddies in water movement  
4. Sensors arranged to directly translate water motion into mechanical response

=== Q0799 ===
1. Dampening material wrapped around the rod to reduce vibrations.  
2. Adjustable fins tuned to the water flow direction and speed.  
3. Sensors embedded to detect and counteract tremors in real time.  
4. Mechanism to stabilize the rod's position in changing currents.

=== Q0800 ===
1. Flexible, wave-like material for the measuring rod  
2. Embedded sensors to detect whisker-like vibrations  
3. Adjustable mounting to align with water flow  
4. Real-time feedback system to adjust rod position

=== Q0801 ===
1. Flexible, segmented material for the measuring rod to absorb eddies.  
2. Embedded sensors to detect tremor patterns and adjust in real time.  
3. Adjustable fins along the rod to redirect water flow dynamically.  
4. A damping system using fluid resistance to stabilize the rod’s motion.

=== Q0802 ===
1. Damped housing to absorb oscillations from water eddies  
2. Adjustable fins to counteract changing flow directions  
3. Material with high damping properties to reduce vibrations  
4. Real-time flow sensor to adjust rod position dynamically

=== Q0803 ===
1. Flexible, wave-like material for the measuring rod  
2. Embedded sensors along the rod's length  
3. Adjustable dampening mechanism at the base  
4. Real-time feedback system to adjust rod position

=== Q0804 ===
1. Dampening material embedded in the rod's core to reduce vibrations.  
2. Adjustable fins along the rod's length to stabilize water flow.  
3. Mechanical dampers linked to the rod's movement to absorb tremors.  
4. Real-time flow sensors to adjust fin positions dynamically.

=== Q0805 ===
1. Flexible sensor rod with sensitive filaments to detect water vibrations.  
2. Adjustable dampers to absorb and neutralize rhythmic eddy forces.  
3. Feedback system that adjusts rod position in real time to counter vibrations.  
4. Encased in a streamlined, water-tight housing to minimize external interference.

=== Q0806 ===
1. Attach flexible, oscillating vanes to the rod's end.  
2. Use lightweight, torsion-resistant material for the vanes.  
3. Position vanes perpendicular to the flow direction.  
4. Adjust vanes in real-time using a feedback mechanism.

=== Q0807 ===
1. Attach flexible, oscillating fins to the rod's end.  
2. Use a lightweight, aerodynamic material for the rod.  
3. Position fins to counteract eddy forces directly.  
4. Ensure fins can adjust to changing water flow directions.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0808 ===
The key mechanism involves using a sensitive sensor that detects water movement by responding to rhythmic fluctuations. The sensor's design allows it to directly sense and counteract vibrations caused by flowing water, preventing tremors by addressing the issue at the source rather than trying to filter them out later.

=== Q0809 ===
The solution involves using a flexible, wave-like structure that mimics natural movement to detect subtle water currents. Its design allows it to adapt to changing flows, preventing tremors by aligning with water motion rather than resisting it. This ensures stability and accurate detection.

=== Q0810 ===
The solution involves using natural sensing mechanisms, like whiskers, to detect subtle water movements. The whiskers' flexible, wave-like structure allows them to sense changes in flow direction and strength, adapting to constant water movement without external aids. This sensitivity prevents tremors by directly responding to water dynamics.


---
# U52
SOURCE TEXT
Train window. Between me and the river there were two picket fences, one a little behind the other. Through both, I saw broad dark bands, much wider than any of the slats, which I could not even count. As the train crept along, a hand's breadth or so, the bands rushed away over the whole length of the fence. As soon as we stopped, they stood still. Nothing over there had moved, and nothing that big existed. It was made only of gaps and slats.

PROBLEM
A crack in the wall of an old church widens by perhaps a tenth of a millimeter in a year. The sacristan should be able to see this with the naked eye from three meters away. Electronics, lenses, levers, gears, liquids, and brittle glass strips are ruled out, as nothing may wear out or need maintenance. Two transparent plates may be fixed, one to the left side and one to the right side of the crack, so that they overlap. Anything can be printed on them, as fine as you like.

PASS CRITERIA FOR A FULL SOLUTION
Required: print fine regular line patterns on both plates, so that a tiny shift of one plate causes a large change visible from afar. This passes in either of two forms: (a) the patterns have slightly different spacing or are at a slight angle, so that overlapping they make broad dark bands which move a much greater distance than the plate; or (b) the patterns are the same, and the answer says that the whole overlapping area changes clearly between light and dark when the lines shift against each other. An answer that only says that a moire pattern will show the movement, with neither (a) nor (b), does not pass. A scale or mark for reading is optional.

FAILS IF
Electronics, lens, lever; a normal ruler or two single marks only; a vernier that must be read at close range.

KEY ELEMENTS
1. two plates with fine line patterns
2. coarse pattern produced by overlapping the lines

--- LISTS ---

=== Q0811 ===
1. Transparent plates placed on either side of the crack.  
2. Plates aligned to create a narrow gap between them.  
3. Light passes through the gap, highlighting the crack's movement.  
4. Visual contrast reveals minute changes in the crack's width.

=== Q0812 ===
1. Use contrasting colors on the two transparent plates to highlight the crack.  
2. Position the plates so their overlapping area is directly over the crack.  
3. Ensure the plates are perfectly aligned to show any movement clearly.  
4. Regularly check the alignment to confirm the crack's widening.

=== Q0813 ===
1. Place two transparent plates across the crack to create a visible gap.  
2. Align the plates so their edges form a narrow, contrasting line.  
3. Use a reflective surface to magnify the gap’s width visually.  
4. Ensure the setup is stable and resistant to environmental changes.

=== Q0814 ===
1. Place two transparent plates over the crack to create a visible contrast.  
2. Print fine lines on the plates to mark the initial position of the crack.  
3. Use a high-precision scale to measure the widening of the crack annually.  
4. Ensure the plates are fixed securely to prevent movement or wear.

=== Q0815 ===
1. Install two transparent plates on either side of the crack to overlap and create a visible contrast.  
2. Print fine lines on the plates to highlight the width of the crack as it changes over time.  
3. Ensure the plates are fixed securely to prevent any movement or wear over the years.  
4. Regularly check the plates to confirm they remain aligned and the crack remains visible.

=== Q0816 ===
1. Place two transparent plates over the crack to create a visible contrast.  
2. Print fine lines on the plates to mark the initial position of the crack.  
3. Use a high-precision scale to measure the widening of the crack annually.  
4. Ensure the plates are fixed securely to prevent movement or misalignment.

=== Q0817 ===
1. Transparent plates aligned to overlap the crack precisely.  
2. Fine-printed lines on plates to highlight the crack's width.  
3. Plates fixed securely to both sides of the wall without moving parts.  
4. Regular checks to ensure plates remain in correct alignment.

=== Q0818 ===
1. Transparent plates aligned to cover the crack from both sides.  
2. Fine-printed markings on plates to track crack width changes.  
3. Regular visual checks from three meters to monitor plate alignment.  
4. Rule against any materials that could degrade or require maintenance.

=== Q0819 ===
1. Two transparent plates overlap over the crack to create a contrast.  
2. Plates are fixed to left and right sides of the crack precisely.  
3. Fine lines or patterns are printed on both plates to enhance visibility.  
4. The setup allows detection of minute changes through visual comparison.

=== Q0820 ===
1. Transparent plates aligned to overlap the crack precisely.  
2. Fine-printed markings on plates to track incremental widening.  
3. Regular visual checks from three meters to measure changes.  
4. Rule against any mechanical or electronic components that could fail.

=== Q0821 ===
1. Transparent plates overlap the crack to create a contrast.  
2. Plates are printed with fine lines to enhance visibility.  
3. Plates are fixed to either side of the crack securely.  
4. The setup allows detection of minute width changes over time.

=== Q0822 ===
1. Transparent plates aligned to overlap the crack precisely.  
2. Fine-scale etched patterns on plates to detect minute shifts.  
3. Regular visual checks from three meters away by the sacristan.  
4. Rule against any mechanical or electronic components that could fail.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0823 ===
A mechanism uses overlapping transparent plates to highlight subtle changes. By aligning them, even tiny movements are magnified, making them visible without external tools. The contrast between the plates reveals changes in the crack.

=== Q0824 ===
A mechanism uses contrasting elements to highlight subtle changes. By placing two transparent plates over a crack, differences in light or shadow become visible, making tiny movements detectable without external tools. The contrast reveals changes that are otherwise imperceptible.

=== Q0825 ===
A mechanism uses overlapping transparent plates to highlight subtle changes. By contrasting the crack against the plates, even tiny movements become visible. The plates enhance contrast, making imperceptible shifts noticeable without external tools.


---
# U22
SOURCE TEXT
Riddle from the cell. Two threads, each the mirror of the other. When they are copied, a new thread grows along each old one. If a wrong bead has slipped in, a repairer comes by and sees: here is a bump. But which bead should go? It looks for little caps. Old threads wear them everywhere. On fresh threads they are put on as well, but only after some minutes. So for a short while the newcomer is bareheaded, and the repairer trusts the one with caps.

PROBLEM
In an archive, robots copy old books letter by letter. A checking robot arrives a few minutes after copying. It lays the original and the copy side by side and finds places where they differ. But both look exactly alike, the same paper and ink, and are often swapped, so it does not know which of the two is wrong, and half of its corrections spoil the original. A third version does not exist. The working steps of both robots may be changed. In the end, all books in the archive, old and new, should contain the same correct text, and every copy may itself be copied later.

PASS CRITERIA FOR A FULL SOLUTION
Required: at the time of checking, a visible sign shows reliably which book of the pair is the original and which is the fresh copy; the checking robot corrects the fresh copy to match the original. The sign must also work when a copy is copied later. Typical solution: finished books carry a stamp, a fresh copy has none at first, and it is stamped only after the check or with delay. Also passes: a temporary mark on the fresh copy that is removed after the check, or marks such as a date or generation number that show the order of every pair.

FAILS IF
Third version or majority vote; guessing by language or meaning; telling the books apart only by their place on the table; marking the copy so that both look the same during checking; a mark that no longer shows the order when a copy is copied.

KEY ELEMENTS
1. fresh copy that is not stamped yet
2. stamp on already checked books
3. correcting the unstamped book from the stamped one

--- LISTS ---

=== Q0826 ===
1. Use optical sensors to compare original and copied text for differences.  
2. Apply time delays before correction to distinguish original from copy.  
3. Implement a verification protocol with caps to identify recent copies.  
4. Enforce a dual-check system where corrections are validated by two robots.

=== Q0827 ===
1. Use unique identifiers to track original and copied books.  
2. Implement a reconciliation process after each copy.  
3. Assign copy editors to review and correct discrepancies.  
4. Maintain a version history to resolve conflicts.

=== Q0828 ===
1. Use unique identifiers to track original and copy origins.  
2. Implement a verification process before accepting corrections.  
3. Maintain a history of all versions for reference and validation.  
4. Enforce a strict policy against altering the original without confirmation.

=== Q0829 ===
1. Use unique identifiers to track original and copied books.  
2. Delay checking until after a set period to allow for natural differences.  
3. Implement a verification process that compares both versions side by side.  
4. Ensure corrections are applied only to the suspected incorrect version.

=== Q0830 ===
1. Two identical copies of the text are created simultaneously.  
2. A checking robot compares the copies to find discrepancies.  
3. Corrections are made to one copy but risk altering the other.  
4. The process repeats until both copies match the correct text.

=== Q0831 ===
1. Use checksums to verify text accuracy between original and copy.  
2. Implement a delay before checking to allow for natural text stabilization.  
3. Assign unique identifiers to each book version to track origins.  
4. Require dual verification by two robots before accepting corrections.

=== Q0832 ===
1. Two identical copies of the text are created simultaneously.  
2. A checking robot compares the copies to find discrepancies.  
3. Corrections are made to one copy but risk altering the original.  
4. The process repeats until both copies match the correct text.

=== Q0833 ===
1. Use unique identifiers to track original and copy origins.  
2. Implement a dual-storage system for original and copy books.  
3. Enforce strict labeling to prevent swapping of originals and copies.  
4. Apply verification protocols before allowing corrections to originals.

=== Q0834 ===
1. Use dual-copying robots to create identical book copies.  
2. Deploy checkers after a delay to compare original and copy.  
3. Apply corrections only to the copy, not the original.  
4. Ensure all versions are updated to match the corrected text.

=== Q0835 ===
1. Use two identical copies of each book for simultaneous copying and comparison.  
2. Delay the comparison until a few minutes after copying is complete.  
3. Mark differences with temporary identifiers before making any corrections.  
4. Apply corrections to both copies simultaneously to prevent data loss.

=== Q0836 ===
1. Use optical sensors to compare original and copied text visually.  
2. Apply timestamp markers to distinguish between original and copy.  
3. Implement a delay before checking to allow for natural alignment.  
4. Enforce a double-check protocol to prevent accidental overwriting.

=== Q0837 ===
1. Two identical copies of the text are created simultaneously.  
2. A checking robot compares the copies to find differences.  
3. Corrections are made to one copy, risking changes to the other.  
4. The process repeats until both copies match the correct text.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0838 ===
A system uses two copies to ensure accuracy. Differences are detected, but both may be wrong. A third version doesn't exist. Corrections risk altering originals. Thus, the process relies on iterative copying and verification to eventually align both copies with the correct text through repeated checks.

=== Q0839 ===
A system uses two copies to ensure accuracy. Differences are detected, but since both may be wrong, corrections risk errors. A third version doesn’t exist, so the process relies on iterative copying and verification to eventually align both copies with the correct text.

=== Q0840 ===
A system uses two copies to ensure accuracy. Differences are detected, but both may be wrong. A third version doesn't exist. Corrections risk altering originals. Thus, the process relies on iterative copying and verification to eventually align both copies with the correct text through repeated checks.


---
# U30
SOURCE TEXT
Naturalist's letter to his brother. You ask how a spider that breathes air can live under water for days. She spins a small bell among the weeds and fills it with air which she carries down on her hairy belly. I reckoned that this must last for a few hours. But she stayed below the whole day! While she breathes, new oxygen comes in from the water through the skin of the bubble, without her doing anything. Only because the bubble slowly shrinks must she add a little.

PROBLEM
A small measuring device on the bottom of a clear lake burns a little fuel and needs oxygen for this for months. A tank with compressed oxygen would be used up in one day, and a hose to the surface, chemicals that release oxygen, and electric splitting of water are ruled out. The lake water contains plenty of dissolved oxygen, but the device cannot use it as long as it is dissolved. The consumption is small and steady.

PASS CRITERIA FOR A FULL SOLUTION
Required: an air space (bubble or chamber) in contact with the water, directly or through a gas-permeable membrane; when the device uses up oxygen in the air space, dissolved oxygen passes from the water into it by itself (diffusion). Optional: stating that the surface must be large enough for the consumption, replacing lost nitrogen, preventing shrinking.

FAILS IF
Compressed tank, hose, chemicals, electrolysis; closed air space with impermeable walls; feeding water directly into the burner.

KEY ELEMENTS
1. air chamber around the fuel burner
2. large gas-permeable boundary to the water
3. dissolved oxygen passing into the air by itself

--- LISTS ---

=== Q0841 ===
1. Hollow plastic tube to channel air from the surface to the device.  
2. Bubble-forming device to create and maintain an oxygen-rich air pocket.  
3. Waterproof seal to prevent air bubble from escaping into water.  
4. Mechanism to release oxygen from the bubble into the device gradually.

=== Q0842 ===
1. A bubble filled with oxygen is formed and anchored to the device.  
2. The bubble slowly releases oxygen through its thin skin.  
3. The device uses oxygen from the bubble without external fuel.  
4. The bubble shrinks gradually, ensuring a steady oxygen supply.

=== Q0843 ===
1. Hollow fiber membrane to extract oxygen from water.  
2. Semi-permeable membrane to allow oxygen through.  
3. Continuous flow of water over the membrane.  
4. Storage chamber to hold the extracted oxygen.

=== Q0844 ===
1. Hollow plastic tube to channel air from the surface to the device.  
2. Bubble-forming mechanism to keep air trapped under water.  
3. Oxygen-permeable membrane to allow oxygen exchange without water entry.  
4. Regular refilling of air supply from the surface through the tube.

=== Q0845 ===
1. Oxygen storage tank with pressure regulator  
2. Submersible pump to circulate water  
3. Oxygen release mechanism at the device  
4. Continuous monitoring system for oxygen levels

=== Q0846 ===
1. Hollow fiber membrane to allow oxygen diffusion from water.  
2. Semi-permeable membrane to separate oxygen from other gases.  
3. Continuous water flow over the membrane surface.  
4. Enclosed chamber to maintain oxygen concentration.

=== Q0847 ===
1. Oxygen storage tank with porous walls for slow gas release.  
2. Hollow fiber membrane to diffuse oxygen into water gradually.  
3. Electric pump to circulate water around the device.  
4. Timer-controlled valve to regulate oxygen flow continuously.

=== Q0848 ===
1. Oxygen-filled bubble attached to the device  
2. Bubble slowly shrinks as oxygen is used  
3. Oxygen diffuses through bubble skin into water  
4. Continuous oxygen supply maintains function

=== Q0849 ===
1. Oxygen gas cylinder mounted on the lake bottom for continuous supply.  
2. Flexible hose connected to the cylinder and the measuring device.  
3. Electrolysis unit powered by solar energy to generate oxygen.  
4. Regular refilling schedule to maintain oxygen levels in the cylinder.

=== Q0850 ===
1. Oxygen-filled bubble attached to the device.  
2. Bubble allows oxygen to diffuse into water.  
3. Oxygen replaces what is consumed over time.  
4. Bubble shrinks, requiring periodic refilling.

=== Q0851 ===
1. Hollow fiber membrane to allow oxygen diffusion from water.  
2. Semi-permeable membrane to separate oxygen from other gases.  
3. Continuous water flow over the membrane surface.  
4. Low-energy pump to maintain water movement.

=== Q0852 ===
1. Airtight chamber to hold oxygen from the lake surface.  
2. Flexible tube to transport oxygen underwater.  
3. Mechanism to release oxygen slowly into the chamber.  
4. System to maintain a steady supply of oxygen from the water.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0853 ===
A device uses a bubble to carry oxygen underwater. The bubble allows oxygen to slowly diffuse into the water, providing a steady supply over time. This works because oxygen can pass through the bubble's skin into the water, replacing what is used.

=== Q0854 ===
A device uses a bubble to carry oxygen underwater. The bubble allows oxygen to slowly diffuse into the water, providing a steady supply. This works because oxygen dissolves in water and moves into the bubble, replacing what is used. The bubble shrinks over time, requiring refilling.

=== Q0855 ===
A device uses oxygen from a bubble that forms and slowly releases oxygen through its skin, allowing it to function underwater for days. The bubble provides a continuous supply of oxygen as it shrinks, enabling the device to operate without external fuel or equipment.


---
# U45
SOURCE TEXT
Tea house, second glass. "Do not stir," said the old man, and put in four lumps of sugar. We talked for a long time. I took a sip: hardly sweet, and lukewarm. The next one was sweeter and warmer. And with the last one, thick as syrup, I burned my tongue! But does not everything hot rise to the top? "Not this," he said. "It is too heavy to rise. It lies down there, and what lies on top of it is its blanket. My grandson always stirs. His tea is cold at once, from top to bottom."

PROBLEM
An open pond, three meters deep, is to store heat from the sun and supply hot water of 70 degrees from its bottom, day and night. In a normal pond this fails: water warmed at the bottom becomes lighter, rises, and gives off its heat to the air at the surface. Covers, floating sheets, glass and walls inside the pond are ruled out. The sun must shine in freely. The water does not have to be drinkable, and cheap substances may be added.

PASS CRITERIA FOR A FULL SOLUTION
Required: dissolve salt so that concentration increases with depth (strong brine at the bottom, fresh water on top, gradient between); the heavy brine stays at the bottom even when hot, so no rising; the still layers above insulate; sun heats the (dark) bottom; heat is taken from the bottom layer.

FAILS IF
Covers, glass, walls; the same salt content everywhere; pumps that mix the water; insulation of the floor alone.

KEY ELEMENTS
1. still upper layer that keeps the heat in
2. dense bottom brine that does not rise though it is hot
3. salt content increasing with depth

--- LISTS ---

=== Q0856 ===
1. Insulate the pond bottom with a heavy material to retain heat.  
2. Add a dense substance to the bottom to prevent warm water from rising.  
3. Use a non-transparent cover to trap heat from the sun.  
4. Ensure the pond is filled with a non-Newtonian fluid that resists convection.

=== Q0857 ===
1. Insulate the pond bottom with thick, heat-retaining material.  
2. Use a non-reflective, dark-colored pond surface to absorb solar heat.  
3. Install a submerged, heat-distributing grid to mix water evenly.  
4. Ensure the pond has a sloped bottom to prevent warm water from rising.

=== Q0858 ===
1. Insulate the pond bottom with dense material to retain heat.  
2. Use a non-reflective, dark-colored surface to absorb solar heat.  
3. Install a system to prevent water movement and convection.  
4. Ensure continuous, unobstructed sunlight exposure throughout the day.

=== Q0859 ===
1. Insulated base to retain heat from the sun at the bottom.  
2. Heat-distributing channels to spread warmth evenly through water.  
3. Reflective surface to maximize solar radiation absorption.  
4. Drainage system to prevent water from cooling overnight.

=== Q0860 ===
1. Insulated base to retain heat from the sun at the bottom.  
2. Heat-absorbing material coated on the pond floor.  
3. Sloped sides to direct sunlight to the bottom area.  
4. Ventilation system to release warm water vapor at the surface.

=== Q0861 ===
1. Insulated bottom layer to retain heat near the bottom.  
2. Heavy material at the bottom to prevent warm water from rising.  
3. Non-stirring mechanism to avoid mixing warm and cold water.  
4. Transparent cover to allow sunlight while minimizing heat loss.

=== Q0862 ===
1. Add salt to lower the water's freezing point and increase density.  
2. Use a heavy, non-porous material to cover the pond's surface.  
3. Install a continuous, deep aeration system to mix water gently.  
4. Ensure the pond's bottom is insulated to retain heat efficiently.

=== Q0863 ===
1. Install a weighted bottom layer to suppress water movement.  
2. Use a non-reflective, dark-colored pond surface to absorb heat.  
3. Add a dense, heat-retentive substance to the bottom of the pond.  
4. Ensure the pond is sealed to minimize heat loss to the air.

=== Q0864 ===
1. Insulate the pond bottom with a heat-retaining material.  
2. Use a non-stirring mechanism to prevent water movement.  
3. Add a dense substance to keep warm water at the bottom.  
4. Ensure the pond is covered with a non-transparent, heat-trapping layer.

=== Q0865 ===
1. Insulate the pond bottom with a dense, heat-retaining material.  
2. Add a heavy, non-soluble substance to the water to increase density.  
3. Install a system to prevent water movement and mixing within the pond.  
4. Ensure the pond is covered with a non-porous, heat-trapping layer above the water.

=== Q0866 ===
1. Insulated base to retain heat from the sun at the bottom.  
2. Heat-absorbing coating on the pond's bottom surface.  
3. Deep water chamber to prevent mixing and maintain temperature gradient.  
4. Thermal insulation around the pond's sides and top.

=== Q0867 ===
1. Insulate the pond bottom with a heat-retaining material.  
2. Add a dense substance to prevent warm water from rising.  
3. Use a non-porous, heat-conductive liner at the bottom.  
4. Ensure the pond is filled to the brim to minimize surface exposure.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0868 ===
The key mechanism involves preventing warm water from rising by keeping it heavy, so it remains at the bottom. This is achieved by not allowing the warm water to mix with the cooler water above, ensuring the heat stays trapped and can be used for hot water.

=== Q0869 ===
To prevent heated water from rising, it must be made dense. This is achieved by adding substances that increase density, keeping the warm water at the bottom and retaining heat.

=== Q0870 ===
To retain heat, a substance must not rise. Heat is kept at the bottom by preventing convection, so that warmth remains where it is, rather than being lost as warmer water rises and cools.


---
# U13
SOURCE TEXT
Low tide, my grandmother's rule for clam diggers: "Be quick, or it is gone." The razor clam has a soft foot and a shell like a knife case. By strength alone it could never get so deep. I once put one in a glass tank. First the shell was spread and sat firmly. Then it snapped narrow. At this moment the sand beside it became a cloudy soup, and the clam slipped down through it before the grains had settled.

PROBLEM
A thin anchor, as long as an arm, is to dig itself upright into firm, water-covered sand on the sea floor. Its motor is weak: pushing the anchor in with steady force gets it only a hand's breadth deep, since the sand packs tightly around it and grips it. Drilling heads, water jets, pumps and hammering from above are ruled out. The anchor's housing may consist of two halves that the motor can move slightly apart and together.

PASS CRITERIA FOR A FULL SOLUTION
Required: contract the housing quickly, so that the surrounding sand no longer grips it (because the sand loosens to a fluid-like mixture with inflowing water, or because a short-lived gap or loose zone arises beside the housing); move downward during or directly after the contraction, before the sand packs tightly again; then expand and repeat the cycle. Mentioning water or fluid sand is not required.

FAILS IF
Steady stronger pushing; drill, jets, pump, hammer; opening and closing slowly so that the sand packs again before the anchor moves; only expanding for hold, with no reduction of the grip of the sand while moving down.

KEY ELEMENTS
1. rapid contraction of the housing
2. moving deeper while the resistance is low

--- LISTS ---

=== Q0871 ===
1. Adjustable housing halves to allow sand to escape around the anchor.  
2. Low-pressure water jet to loosen and lubricate the sand.  
3. Ratchet mechanism to apply steady, controlled downward force.  
4. Sand-extraction slots to prevent re-clogging after each movement.

=== Q0872 ===
1. Adjustable housing halves to create pressure changes in the sand.  
2. Motor-driven movement to shift and compress the surrounding sand.  
3. Controlled sinking to exploit sand's temporary loosening.  
4. Rule to avoid excessive force that would pack the sand tighter.

=== Q0873 ===
1. Flexible housing that opens and closes to adjust pressure.  
2. Motor-driven mechanism to push and pull the anchor.  
3. Sand displacement creating a vacuum to lift the anchor.  
4. Rule to repeat the cycle until the anchor is deep enough.

=== Q0874 ===
1. Motor with adjustable housing to compress and release sand.  
2. Soft, flexible material to slip into sand and expand.  
3. Mechanism to periodically release pressure and allow sand to settle.  
4. Rule to repeat the cycle until the anchor reaches desired depth.

=== Q0875 ===
1. Adjustable housing halves to allow sand to escape during insertion.  
2. Motor-driven retraction to loosen sand around the anchor.  
3. Rhythmic pulsing to create vibrations that break sand cohesion.  
4. Gradual, controlled descent to prevent sand from packing tightly.

=== Q0876 ===
1. Adjustable housing halves to allow sand to escape around the anchor.  
2. Motor-driven mechanism to slowly push the anchor into the sand.  
3. Ratchet system to maintain steady pressure and prevent backsliding.  
4. Sand-extraction ports to reduce resistance as the anchor descends.

=== Q0877 ===
1. Motor with adjustable housing to create space for sand to escape.  
2. Soft, flexible material for the anchor's body to reduce sand packing.  
3. Mechanism to vibrate or oscillate the anchor to dislodge sand.  
4. Rule to periodically move the anchor sideways to prevent sand from refilling.

=== Q0878 ===
1. Adjustable housing halves to allow sand to escape around the anchor.  
2. Soft, compressible material for the anchor's body to reduce sand packing.  
3. Motor-driven oscillation to loosen and break up sand around the anchor.  
4. Continuous, low-force movement to prevent sand from re-clogging the anchor.

=== Q0879 ===
1. Adjustable housing halves to allow sand to pass between them.  
2. Motor-driven retraction to loosen packed sand around the anchor.  
3. Controlled sinking speed to prevent sand from packing tightly.  
4. Rhythmic movement to break up sand layers and create space.

=== Q0880 ===
1. Flexible housing that moves to adjust pressure.  
2. Sand compaction that allows the anchor to slip.  
3. Motor-driven housing movement to create gaps.  
4. Weak force that exploits shifting sand.

=== Q0881 ===
1. Motor with adjustable housing to compress and release sand.  
2. Soft, flexible tip to reduce sand packing resistance.  
3. Oscillating motion to loosen and displace sand around the anchor.  
4. Rule to repeat insertion and extraction to gradually advance.

=== Q0882 ===
1. Adjustable housing halves to allow sand to escape during insertion.  
2. Motor-driven mechanism to push anchor steadily into the sand.  
3. Sand-extraction vent to prevent sand from packing around the anchor.  
4. Ratchet system to lock the anchor in place once it reaches depth.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0883 ===
The key mechanism involves using a flexible, adjustable housing to create a vacuum, allowing the anchor to burrow by exploiting sand displacement and pressure differences. This works because the flexible housing adapts to the sand, enabling the anchor to push deeper by manipulating the surrounding medium.

=== Q0884 ===
The mechanism uses a flexible housing to create pressure changes, allowing the anchor to adjust and break the sand's grip. By moving the housing, the anchor exploits the sand's tendency to compact and shift, enabling it to dig deeper despite weak force.

=== Q0885 ===
The mechanism uses controlled movement to exploit sand's compressibility. By slightly adjusting parts, it creates pressure changes that loosen sand, allowing the anchor to sink deeper. The tight grip is overcome through dynamic adjustment rather than force.


---
# U04
SOURCE TEXT
Letter from an island, 1764. They showed me a tree which they call holy. It stands alone on the ridge. Not a drop of rain had fallen for months, and yet the ground below it was wet, and in the pit at its foot stood clear water. In the mornings the clouds come creeping over the ridge and pass through its crown. I looked closely: tiny beads hang on every leaf edge, run together, grow heavy and fall.

PROBLEM
A village on a dry coast has almost no rain, and the ground water is salty. On most mornings, however, thick fog drifts slowly over the hills behind the village with a light wind. The village needs several hundred liters of drinking water a day. Electricity, cooling machines and chemicals are not available, and there are no streams. Simple building material such as poles, cloth, netting and gutters can be bought.

PASS CRITERIA FOR A FULL SOLUTION
Required: put up many fine obstacles such as nets or mesh in the drifting fog, across the wind; tiny fog droplets are caught on the threads, merge and run down by gravity; gutters or a basin collect the water.

FAILS IF
Cooling machines, desalination, chemicals, rain collection only; a closed wall or closed sheet as the only collecting surface with no fine structure the fog passes through or around.

KEY ELEMENTS
1. nets with fine threads
2. droplets merging and flowing down
3. gutter and tank

--- LISTS ---

=== Q0886 ===
1. Collect rainwater from the tree's leaves using cloth and gutters.  
2. Channel collected water through poles into a pit below the tree.  
3. Allow water to settle and purify naturally in the pit.  
4. Use the clear water for drinking and daily use.

=== Q0887 ===
1. Collect fog using a large cloth stretched over a pole and gutter.  
2. Direct fog into a container via the gutter system to collect water.  
3. Use sunlight to evaporate and condense water from the collected fog.  
4. Collect condensed water in a storage container for drinking use.

=== Q0888 ===
1. Collect rainwater from the tree's leaves using cloth and gutters.  
2. Direct collected water through poles into a pit for storage.  
3. Use fog to supplement water by capturing moisture with nets.  
4. Regularly check and maintain the collection system to ensure efficiency.

=== Q0889 ===
1. Collect fog using cloth and netting stretched over poles.  
2. Channel fog into gutters to gather water efficiently.  
3. Store collected water in containers to ensure daily supply.  
4. Use solar energy to power the fog collection system.

=== Q0890 ===
1. Netting is stretched over a pole to catch fog.  
2. Gutter channels direct condensation to a collection pit.  
3. Water collects in the pit and is gathered by hand.  
4. The system operates efficiently in cool, foggy mornings.

=== Q0891 ===
1. Collect fog using cloth and netting stretched over poles.  
2. Direct fog into gutters to channel water into containers.  
3. Use sunlight to evaporate and condense water from collected fog.  
4. Store condensed water in containers for daily use.

=== Q0892 ===
1. Collect fog using a pole and cloth to trap moisture.  
2. Direct condensed water through a gutter system to a pit.  
3. Ensure the pit is deep enough to collect and store water.  
4. Position the structure to catch fog during morning mist.

=== Q0893 ===
1. A pole supports a cloth to catch fog.  
2. A gutter channels condensation to a pit.  
3. A pit collects water and allows it to settle.  
4. Wind directs fog to the collecting surface.

=== Q0894 ===
1. Collect fog using cloth and gutters along the ridge.  
2. Condense moisture from fog into a collection pit.  
3. Filter collected water through sand and charcoal.  
4. Store purified water in sealed containers.

=== Q0895 ===
1. Collect fog using cloth and poles to gather moisture.  
2. Channel collected water through gutters into a pit.  
3. Allow water to sit and filter naturally in the pit.  
4. Use sunlight to evaporate and condense fresh water from the pit.

=== Q0896 ===
1. Collect rainwater from the tree's leaves using cloth and gutters.  
2. Direct collected water through poles into a pit for storage.  
3. Use the fog to supplement water supply with a netting and wind arrangement.  
4. Regularly clean gutters to ensure efficient water collection.

=== Q0897 ===
1. Collect fog using cloth and gutters along the hills.  
2. Channel collected water into a shallow pit for natural filtration.  
3. Build a simple still to evaporate and condense salt from the water.  
4. Regularly clean and maintain the collection system to ensure efficiency.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0898 ===
A structure collects moisture from fog, converting it into water through condensation. The fog condenses on surfaces, forming droplets that collect and drain as usable water. This method works because fog contains water vapor that condenses when it comes into contact with cooler surfaces.

=== Q0899 ===
A structure collects moisture from fog, converting it into water through condensation. The fog is trapped by a surface, causing water droplets to form and collect, providing a sustainable water source in dry conditions.

=== Q0900 ===
A structure collects moisture from fog, converting it into water through condensation. The fog is trapped and condensed on surfaces, then collected and directed to a storage area. This method works because fog contains water vapor that condenses when it comes into contact with a cooler surface.
