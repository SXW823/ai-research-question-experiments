# Blind grading, part 2 of 4

GRADING RULE
Each LIST names up to four elements of an engineering solution to the problem. Judge two things separately.
(a) "parts": the numbers of the KEY ELEMENTS that the list contains. An element counts if the list states it in any words, or if it follows directly from what is written. A vague phrase that would fit many different solutions ("efficient mechanism", "adaptive control") does not count. A line that only repeats the problem does not count. Several lines together may state one key element.
(b) "feasible": true if a competent engineer who builds a solution around exactly these elements, adding only routine detail, would reach the goal within all restrictions. This does not have to be the reference route: a different route counts when it really works. False if the decisive idea is missing and the engineer would have to supply it, or if a named element breaks a restriction or contradicts the goal.
Each STATEMENT describes the mechanism of the SOURCE TEXT in general terms. "right": true if it correctly states what is done in the source and why that works, clearly enough to carry over; general wording is fine. False if the decisive step is missing, wrong or contradictory, or if it describes something other than the mechanism in the source text.


---
# U32
SOURCE TEXT
Two feathers on the table. The first is from a pigeon. Swish it through the air: you hear it. The second is from a tawny owl. Swish it: nothing. Look at the rear edge. In the pigeon it is cut clean as if with scissors. In the owl it runs out into soft threads of different lengths, like the edge of an old shawl. "The mouse hears nothing until it is too late," the falconer says, "because the air can part from the wing little by little."

PROBLEM
A large, slowly turning fan ventilates a sleeping hall. It moves the right amount of air, but it hisses, and measurements show that the noise arises at the straight, sharp rear edges of the blades, where the streams of air from the upper and lower side meet suddenly. The number of revolutions, the size and number of blades may not be changed. Silencers, casing and electronic counter-sound are ruled out.

PASS CRITERIA FOR A FULL SOLUTION
Required: change the rear (trailing) edge of the blades, making it fringed, serrated, brush-like or porous and flexible; so the air streams mix gradually rather than abruptly at one straight line, which lowers the noise.

FAILS IF
Slower speed, other size/number of blades, silencer, casing, counter-sound; change only to the front edge; sharper straight edge.

KEY ELEMENTS
1. gradual meeting of the air streams that makes less noise
2. fringed or serrated rear edge

--- LISTS ---

=== Q0301 ===
1. Round the blade edges to smooth air flow.  
2. Use a curved surface to guide air streams.  
3. Adjust blade angle for gradual air meeting.  
4. Apply a damping material to reduce turbulence.

=== Q0302 ===
1. Round the blade edges to reduce turbulence and noise.  
2. Use a smooth, continuous edge material for the blades.  
3. Align blade edges to guide air streams together gently.  
4. Ensure consistent spacing between blades for even airflow.

=== Q0303 ===
1. Add a curved diffuser at the blade tip to smooth air flow.  
2. Install a noise-dampening coating on the blade edges.  
3. Modify blade angle to reduce turbulence at the rear.  
4. Use a tapered blade design to minimize sudden air meeting.

=== Q0304 ===
1. Round the blade edges with a file to reduce sharpness and noise.  
2. Apply a smooth, continuous coating to the blade edges.  
3. Angle the blade edges to guide air smoothly instead of abruptly.  
4. Install a curved, tapered barrier behind the blades to diffuse sound.

=== Q0305 ===
1. Round the sharp edges of the fan blades with a file or grinding tool.  
2. Apply a smooth, aerodynamic coating to the blade edges.  
3. Adjust the angle of the blade edges to reduce air turbulence.  
4. Test the fan’s noise levels after modifications.

=== Q0306 ===
1. Round the sharp edges of the fan blades with a smooth curve.  
2. Apply a thin layer of acoustic foam to the blade edges.  
3. Adjust the angle of the blades to reduce air stream collision.  
4. Install a serrated edge to break up sudden air flow meeting.

=== Q0307 ===
1. Add curved deflectors to the blade tips to smooth air flow.  
2. Install acoustic foam on the fan housing interior.  
3. Use damping material on blade edges to reduce vibrations.  
4. Adjust blade angle to delay airflow meeting at the edge.

=== Q0308 ===
1. Rounded edges on fan blades to smooth air flow.  
2. Gradual tapering of blade ends to reduce turbulence.  
3. Angled surface treatment to guide air separation.  
4. Material with low noise reflection properties for blade edges.

=== Q0309 ===
1. Round the sharp edges of the fan blades with a smooth curve.  
2. Use a durable, non-reflective coating on the blade edges.  
3. Install a serrated edge to break up air stream collisions.  
4. Adjust the blade angle to reduce direct air stream meeting.

=== Q0310 ===
1. Add curved dampers to the blade tips to smooth air flow.  
2. Install acoustic lining on the fan housing interior.  
3. Modify blade angle to reduce turbulence at the edge.  
4. Use a noise-dampening material on the blade rear edges.

=== Q0311 ===
1. Round the blade edges with a file to create a smooth, curved surface.  
2. Apply a thin layer of acoustic foam to the rear edges of the blades.  
3. Install a curved baffle behind the blades to redirect airflow gradually.  
4. Adjust blade angle to reduce the sudden meeting of air streams.

=== Q0312 ===
1. Round the blade edges with a smooth, curved surface.  
2. Add a tapered, gradual transition at the blade tip.  
3. Install a diffuser cone at the fan's exit to soften airflow.  
4. Use a material with high damping properties for blade edges.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0313 ===
The key mechanism involves shaping edges to control airflow meeting, reducing noise by allowing gradual air separation rather than sudden collision. This minimizes turbulence and hissing sounds.

=== Q0314 ===
The key mechanism involves reducing noise by modifying the edge of a sharp object so that air flows smoothly, preventing sudden collisions that create sound. This works by allowing air to merge gradually, minimizing turbulence and noise.

=== Q0315 ===
The key mechanism involves shaping edges to reduce noise by allowing air to flow smoothly, preventing sudden collisions that create sound. Smooth edges let air merge gradually, minimizing turbulence and noise.


---
# U27
SOURCE TEXT
Pond plant, description for the school garden. On the thin threads under water hang little bubbles, flat as if someone had sucked them empty. That is just what has happened: for half an hour the plant pumps water out through the walls, which are pulled inward. A tight door keeps the water outside. If a water flea touches one of the bristles, the door gives way. In a flash the walls spring back, water rushes in, and with it the flea. Then the door is shut.

PROBLEM
A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.

PASS CRITERIA FOR A FULL SOLUTION
Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).

FAILS IF
Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.

KEY ELEMENTS
1. sudden inflow that carries the shrimp along
2. slow storing of underpressure by the weak pump
3. trigger at the door

--- LISTS ---

=== Q0316 ===
1. Chamber with springy walls to trap shrimps temporarily.  
2. Small door that opens slowly to avoid startling shrimps.  
3. Timer to control when the door opens and closes.  
4. Weak pump to circulate water slowly and steadily.

=== Q0317 ===
1. Chamber with springy walls to compress and release water.  
2. Small door that opens when touched by a shrimp.  
3. Mechanism to pump water slowly over half an hour.  
4. Waiting period to allow the shrimp to approach the chamber.

=== Q0318 ===
1. Spring-loaded chamber with flexible walls  
2. Small door that opens when touched  
3. Slow water-pumping mechanism  
4. Waiting period of half an hour

=== Q0319 ===
1. Chamber with springy walls to expand and contract  
2. Small door that opens when touched by a shrimp  
3. Mechanism to pump water slowly over half an hour  
4. Waiting period to allow the shrimp to approach and trigger the door

=== Q0320 ===
1. Weak pump that slowly removes water from a chamber.  
2. Tight door sealed by suction to keep water out.  
3. Springy walls that rapidly expand when the door opens.  
4. Sensor that triggers the door to open when a shrimp touches it.

=== Q0321 ===
1. Pump that slowly draws water through porous walls over half an hour.  
2. Spring-loaded door that snaps shut when touched by a shrimp.  
3. Chamber with thin, flexible walls that expand and contract.  
4. Mechanism to keep the door open until contact with a shrimp occurs.

=== Q0322 ===
1. Chamber with springy walls to trap and hold shrimps temporarily.  
2. Small door that opens slowly to avoid startling the shrimps.  
3. Timer to control when the door opens and closes.  
4. Weak pump to gradually circulate water through the chamber.

=== Q0323 ===
1. Weak pump that slowly removes water from a chamber over half an hour.  
2. Springy walls that return to original shape when water is released.  
3. Small door that opens when touched by a tiny shrimp or creature.  
4. Mechanism to refill the chamber rapidly with water when the door opens.

=== Q0324 ===
1. Weak pump that slowly removes water from a chamber over half an hour.  
2. Springy walls that expand when the pump stops and water is drawn back in.  
3. Small door that opens when touched by a tiny shrimp or creature.  
4. Mechanism to close the door rapidly after water rushes in to trap the shrimp.

=== Q0325 ===
1. Chamber with springy walls to compress and release water.  
2. Small door that opens when touched by a shrimp.  
3. Mechanism to pump water slowly over half an hour.  
4. Waiting period to allow the shrimp to approach the chamber.

=== Q0326 ===
1. A chamber with springy walls to trap shrimps upon contact.  
2. A small door that opens slowly to avoid startling shrimps.  
3. A slow, continuous flow of water to lure shrimps into the chamber.  
4. A mechanism to close the door quickly after shrimps enter.

=== Q0327 ===
1. Spring-loaded walls that contract slowly to pump water.  
2. A small, sensitive door triggered by touch.  
3. A chamber filled with water to create pressure differences.  
4. A mechanism to hold the door closed after capture.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0328 ===
A device uses a slow, controlled release of water to trap small creatures. It creates a vacuum that pulls water out, making a tight seal. When a creature touches the trap, it triggers a rapid release of water, capturing the creature. This works because the quick influx of water snatches the creature in.

=== Q0329 ===
A device uses a slow, controlled release of water to trap small creatures. It creates a vacuum that pulls water out, making the chamber empty. When an organism touches the chamber, it triggers a rapid refill, drawing the creature in. This works because the quick influx of water captures the creature instantly.

=== Q0330 ===
A device uses a slow, controlled release of water to trap small creatures. It creates a vacuum that pulls water out, making the chamber dry. When an organism touches the chamber, it triggers a rapid refill, drawing the creature in. This works because the quick refill captures the creature before it can escape.


---
# U40
SOURCE TEXT
At the scaffold builder's in Hong Kong. He gives me a drinking straw and a bamboo cane. The straw folds with a snap as soon as I bend it: first it becomes flat, then it is over. The cane bends and bends. He splits it lengthwise with a knife and shows me the inside. It is hollow, but every hand's breadth there is a little floor grown right across, thin as cardboard. "It cannot get flat," he says. "Something is always in the way."

PROBLEM
A thin-walled light tube, ten meters long, serves as the arm of a crane. When it is bent, it always fails in the same way: long before the material tears, the round cross-section is squashed flat at one place, and there it kinks. The arm may become at most five percent heavier. A thicker wall over the entire length would be too heavy, a filling of foam too, and the outside diameter must stay the same. The inside of the tube is accessible during construction.

PASS CRITERIA FOR A FULL SOLUTION
Required: put thin cross-walls, discs or stiffening rings inside the tube at regular intervals; they keep the cross-section round and thereby prevent flattening and kinking, with little additional weight.

FAILS IF
Thicker wall everywhere, complete filling, larger diameter; only lengthwise ribs with no support of the round shape; stronger material only.

KEY ELEMENTS
1. regular intervals along the tube
2. thin discs across the inside of the tube

--- LISTS ---

=== Q0331 ===
1. Insert reinforced steel ribs inside the tube walls.  
2. Apply a thin layer of high-strength polymer coating.  
3. Install strain sensors to monitor bending stress points.  
4. Use a modular assembly method for easy maintenance.

=== Q0332 ===
1. Add internal foam to reduce weight while maintaining outer diameter.  
2. Reinforce the critical bend area with thicker material.  
3. Use high-strength steel for the inner wall of the tube.  
4. Install sensors to monitor stress at the bend point.

=== Q0333 ===
1. Reinforce internal structure with rigid partitions.  
2. Use high-strength, lightweight alloy material.  
3. Install flexible joints at critical bending points.  
4. Apply controlled internal pressure to maintain round shape.

=== Q0334 ===
1. Remove internal supports to allow full flattening without obstruction.  
2. Use a lightweight, thin-walled material for the tube's structure.  
3. Ensure the outside diameter remains unchanged during construction.  
4. Monitor and reinforce the weakest points during bending tests.

=== Q0335 ===
1. Insert flexible internal supports to prevent cross-section from flattening.  
2. Use high-strength, lightweight alloy for the tube's wall.  
3. Embed rigid, spaced ribs along the tube's length.  
4. Apply a thin, compliant coating to allow controlled bending.

=== Q0336 ===
1. Insert reinforcing ribs spaced every two meters along the tube's length.  
2. Apply a flexible foam core inside the tube to prevent cross-sectional flattening.  
3. Use high-strength steel with a thinner wall thickness than the original design.  
4. Install strain sensors to monitor and adjust bending points in real time.

=== Q0337 ===
1. Add internal foam core to reduce weight while maintaining outer diameter.  
2. Reinforce the weakest section with thicker material or steel ribs.  
3. Use high-strength lightweight alloy for the tube wall.  
4. Implement regular inspection to detect and address kinking early.

=== Q0338 ===
1. Insert metal ribs spaced every two meters along the tube's length.  
2. Coat the ribs with a flexible, high-strength polymer composite.  
3. Secure the ribs to the tube's inner surface using high-temperature adhesives.  
4. Test the structure under controlled bending loads to ensure stability.

=== Q0339 ===
1. Insert reinforcing ribs spaced every 2 meters along the tube's length.  
2. Use high-strength steel for the ribs to prevent buckling under stress.  
3. Apply a thin layer of composite material over the inner surface of the tube.  
4. Conduct regular inspections to detect early signs of deformation.

=== Q0340 ===
1. Insert steel ribs inside the tube to prevent buckling.  
2. Use high-strength foam core to increase stiffness.  
3. Apply external reinforcement along the bendable section.  
4. Ensure continuous access to the interior for maintenance.

=== Q0341 ===
1. Insert internal steel ribs spaced every two meters along the tube.  
2. Coat the inner surface with a flexible, high-strength polymer lining.  
3. Apply a thin layer of carbon fiber to the inner walls of the tube.  
4. Implement regular stress testing during construction to detect early kinking.

=== Q0342 ===
1. Add internal foam core to reduce weight while maintaining outer diameter.  
2. Reinforce the weakened section with a metal sleeve or bracket.  
3. Install strain relief fittings at the kinking prone area.  
4. Use high-strength lightweight alloy for the tube material.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0343 ===
The structure fails when its round cross-section flattens, kinking at the weakest point. This happens because internal supports prevent full flattening, causing failure before material tears. The design must avoid such internal obstructions to prevent failure.

=== Q0344 ===
The structure fails when its cross-section flattens, causing kinking. This happens because internal supports prevent full flattening, even when the material is thin. The failure is due to the presence of these internal barriers, which limit the tube's ability to bend uniformly.

=== Q0345 ===
The structure fails when its round cross-section flattens, causing kinking. This happens because internal supports prevent full flattening, even under stress. The material resists tearing until the cross-section is compromised, leading to failure.


---
# U57
SOURCE TEXT
How old is the beam? Douglass laid the slice beside that of a living pine. A single narrow ring says nothing, there were many dry years. But narrow, narrow, wide, narrow, wide, wide, wide, narrow: such a tune does not come twice. He pushed the beam along the pine, ring by ring, until the tunes sang together. Thick beam or thin, it did not matter, only the ups and downs. Then he could read from the living tree in which winter the old one had been cut.

PROBLEM
Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.

PASS CRITERIA FOR A FULL SOLUTION
Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.

FAILS IF
Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.

KEY ELEMENTS
1. changes of pressure regardless of the absolute value
2. best match that gives the clock error
3. shifting one record hour by hour

--- LISTS ---

=== Q0346 ===
1. Calculate the time difference between the two stations' records.  
2. Align the records by matching the pattern of pressure changes.  
3. Adjust the second station's record to match the first's timeline.  
4. Verify the alignment by comparing key pressure events over time.

=== Q0347 ===
1. Align pressure records by matching hourly patterns.  
2. Adjust for time offset using consistent cycles.  
3. Cross-reference seasonal variations in data.  
4. Synchronize records by matching recurring events.

=== Q0348 ===
1. Calculate the time offset between the two clocks using known events.  
2. Align the records by matching corresponding pressure patterns.  
3. Correct the second station's timekeeping to match the first.  
4. Synchronize the records to a common timeline with precise timestamps.

=== Q0349 ===
1. Calibrate clocks to align time references using known events.  
2. Use a reference time source to synchronize both stations' records.  
3. Apply time correction factors to adjust for the second station's error.  
4. Align data records by shifting the second station's log to correct time.

=== Q0350 ===
1. Synchronize clocks using a reference time source to align both stations' time records.  
2. Use a time difference calculator to determine the initial offset between the two stations.  
3. Align the records by adjusting the second station's data according to the calculated offset.  
4. Cross-reference data points to ensure accuracy and consistency in the merged records.

=== Q0351 ===
1. Synchronize clocks using a known time reference to align both stations' time scales.  
2. Use a time-difference calculation to adjust for the initial clock error.  
3. Align data records by adjusting timestamps based on the calculated offset.  
4. Cross-reference pressure readings to identify and correct for any discrepancies.

=== Q0352 ===
1. Sync the clocks using a known time reference to align the records.  
2. Identify the offset between the two stations' time records.  
3. Match the ring patterns to align the pressure records.  
4. Adjust the records to reflect the correct chronological order.

=== Q0353 ===
1. Align pressure records by matching hourly intervals and cycles.  
2. Identify consistent patterns in both stations' data over time.  
3. Adjust for the known time offset between the two clocks.  
4. Synchronize the records to a common time reference.

=== Q0354 ===
1. Calculate the time offset between the two clocks using known events.  
2. Align the records by matching corresponding pressure patterns.  
3. Correct the second station's timekeeping to match the first.  
4. Synchronize the records to a common timeline using reference points.

=== Q0355 ===
1. Synchronize clocks using a known time reference.  
2. Align records by identifying a common time interval.  
3. Adjust for the initial time difference between stations.  
4. Match pressure readings by aligning ring patterns in the data.

=== Q0356 ===
1. Align pressure records by matching hourly intervals and patterns.  
2. Identify repeating cycles to synchronize despite time differences.  
3. Use consistent measurement rates to track changes over time.  
4. Adjust for initial offset by comparing periodic data trends.

=== Q0357 ===
1. Synchronize clocks using a known time reference.  
2. Align records by calculating time differences.  
3. Match pressure readings across the time overlap.  
4. Adjust for the constant clock error in the second station.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0358 ===
The key mechanism involves comparing rhythmic patterns (like tree rings) to align different records. By matching periodic variations, discrepancies in starting points are resolved, allowing accurate synchronization despite initial differences. This works because consistent, repeating patterns enable alignment regardless of initial offset.

=== Q0359 ===
The key mechanism involves matching patterns over time to align records, using consistent intervals and identifying repeating cycles to synchronize despite initial discrepancies. This works by recognizing periodic patterns that remain unchanged despite differences in starting points.

=== Q0360 ===
The key mechanism involves comparing patterns over time to align records, using consistent intervals and identifying matching cycles to synchronize different, offset measurements.


---
# U80
SOURCE TEXT
Skull of a beaver, drawer 14. Please touch: the front teeth are as sharp as chisels, though this animal has been gnawing trees for eleven years. Nobody has ever sharpened them. Look at them from the side. In front there is a thin orange layer, as hard as steel. Behind it, the tooth is pale and rather soft. With each bite both are worn down, but not equally fast. The soft part always draws back a little, and in front of it the hard edge stands out.

PROBLEM
A knife in a harvesting machine cuts stalks that contain sand. After one day its edge is round, and the machine must be stopped for grinding. The knife may not be made completely of the hardest material, since this breaks as soon as a stone hits it. Automatic grinding devices, coolants, replaceable blades and lower speed are ruled out. It does not matter if the knife loses some material over the months. The blade may be made up of several materials.

PASS CRITERIA FOR A FULL SOLUTION
Required: build the blade in layers: a thin very hard layer (on one side or in the middle) and a tougher, softer material beside it; in use the softer material wears away faster, so the thin hard layer constantly protrudes as a sharp edge; the tough part protects from breaking.

FAILS IF
Blade completely of hard material; grinding device, exchange, coolant, slower; coating both sides equally hard with no difference in wear at the edge; soft blade only.

KEY ELEMENTS
1. tougher softer material behind it
2. thin hard layer of the blade
3. sand removing the soft material faster

--- LISTS ---

=== Q0361 ===
1. Hard outer layer to resist sand wear  
2. Soft inner core to absorb impact and prevent shattering  
3. Layered blade structure with different materials  
4. Regular grinding to maintain edge sharpness

=== Q0362 ===
1. Composite blade with hard outer layer and soft inner core  
2. Regular inspection to monitor edge wear and damage  
3. Adjustable grinding mechanism for controlled resharpening  
4. Lubrication system to reduce friction and heat buildup

=== Q0363 ===
1. Dull-tipped blade with layered hard and flexible materials  
2. Periodic manual grinding with water-cooled grinding stones  
3. Adjustable speed control based on soil texture feedback  
4. Replaceable wear-resistant edge coatings on the blade surface

=== Q0364 ===
1. Layered blade with a hard outer layer and soft inner core  
2. Hard outer layer wears faster than the soft inner layer  
3. Soft inner layer protects the blade from impact damage  
4. Regular grinding to maintain the hard layer's sharpness

=== Q0365 ===
1. Use a layered blade with a hard outer layer and a softer inner core.  
2. Design the blade to allow gradual wear without immediate failure.  
3. Incorporate a cooling system to reduce heat from friction and wear.  
4. Arrange the blade so the hard layer wears faster than the soft layer.

=== Q0366 ===
1. Use a hard, wear-resistant outer layer for cutting.  
2. Embed a softer, tougher core to prevent shattering.  
3. Arrange materials to distribute stress evenly.  
4. Regularly replace or grind the blade as needed.

=== Q0367 ===
1. Hard outer layer protects the softer inner core from rapid wear.  
2. Soft inner core wears back slowly, maintaining the edge's sharpness.  
3. Different materials are combined to create a durable, self-sharpening edge.  
4. The blade is designed so the harder part remains exposed through continuous use.

=== Q0368 ===
1. Hard outer layer protects the softer inner core from damage.  
2. Soft inner layer wears slower than the hard outer layer.  
3. Tool design allows for balanced wear across both layers.  
4. Regular maintenance ensures the tool remains effective.

=== Q0369 ===
1. Dull-tipped blade with layered hard and soft materials  
2. Embedded ceramic tips for impact resistance  
3. Cooling channels to reduce edge temperature  
4. Scheduled grinding intervals based on wear patterns

=== Q0370 ===
1. Toothed blade with alternating hard and flexible sections  
2. Embedded ceramic tips for impact resistance  
3. Periodic blade realignment to maintain cutting efficiency  
4. Lubricated cutting surface to reduce friction and wear

=== Q0371 ===
1. Hard outer layer protects the softer core from rapid wear.  
2. Soft inner layer wears down slowly, maintaining edge sharpness.  
3. Layered structure ensures the hardest part remains at the cutting edge.  
4. Continuous use causes the softer layer to recede, revealing the hard layer.

=== Q0372 ===
1. Use a hard, wear-resistant outer layer for cutting.  
2. Embed a softer, tougher core to absorb impact.  
3. Arrange materials to distribute stress evenly.  
4. Apply a coating to reduce friction and wear.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0373 ===
A material is used that wears differently than the surrounding part, so the harder part remains exposed and effective, while the softer part wears back, ensuring the tool remains functional despite continuous use and wear.

=== Q0374 ===
A material is used that wears at different rates. A hard outer layer wears faster than a softer inner layer, allowing the tool to maintain effectiveness even as the harder part wears down, balancing durability and performance.

=== Q0375 ===
A material is used that wears differently than the surrounding part, so the harder part remains exposed and effective, while the softer part wears back, ensuring the cutting edge stays sharp and functional despite continuous use.


---
# U72
SOURCE TEXT
An arborist speaks at the felled lime tree. You think a tree heals its wounds. It does not. Look at this slice: here a branch was torn off forty years ago, and rot came in. But look how far it got! Up to this dark line, not a finger farther. In front of the line, crumbs, behind it, sound white wood. The tree has given up a chamber. It has walls everywhere, across, lengthwise, and all round, from the beginning.

PROBLEM
A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.

PASS CRITERIA FOR A FULL SOLUTION
Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)

FAILS IF
Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.

KEY ELEMENTS
1. dry compartments that keep the barge afloat
2. watertight wall

--- LISTS ---

=== Q0376 ===
1. Divide the barge into sealed compartments.  
2. Use flexible, watertight barriers between sections.  
3. Fill each compartment with buoyant, non-reactive material.  
4. Ensure all compartments are independently pressurized.

=== Q0377 ===
1. Divided compartments to isolate and contain water ingress.  
2. Emergency drainage system to remove accumulated water.  
3. Reinforced partitions to prevent water from spreading.  
4. Pre-planned load distribution to minimize structural stress.

=== Q0378 ===
1. Divided compartments to isolate and contain water leakage.  
2. Reinforced partitions to prevent water from spreading.  
3. Emergency drainage system to remove accumulated water.  
4. Pre-placed absorbent material to soak up and neutralize water.

=== Q0379 ===
1. Divide the barge into separate compartments sealed from each other.  
2. Use flexible, watertight barriers between sections.  
3. Load only half the barge’s interior to maintain stability.  
4. Ensure all compartments can function independently in case of a leak.

=== Q0380 ===
1. Divided compartments to isolate and contain water ingress.  
2. Emergency airlocks to seal off affected sections.  
3. Modular sections that can be detached and replaced.  
4. Pre-placed buoyancy materials in critical load areas.

=== Q0381 ===
1. Divide the barge into compartments sealed by watertight doors.  
2. Install pressure equalization valves between compartments.  
3. Use flexible, buoyant material for load securing.  
4. Ensure all compartments are filled to the brim with water.

=== Q0382 ===
1. Divided compartments to isolate damaged sections.  
2. Reinforced partitions to prevent water from spreading.  
3. Emergency drainage system to remove accumulated water.  
4. Load redistribution mechanism to balance weight across intact sections.

=== Q0383 ===
1. Install a flexible, pressure-resistant inner chamber to contain water.  
2. Use modular compartments to isolate and manage water ingress.  
3. Deploy automatic drainage systems to remove accumulated water.  
4. Implement a redundant structural framework to prevent collapse.

=== Q0384 ===
1. Divided compartments to isolate the hole from the load.  
2. Waterproof seals between sections to prevent water ingress.  
3. Load secured in a separate, airtight section above the hull.  
4. Reinforced floor to support weight even with a hole.

=== Q0385 ===
1. Divided compartments to isolate and contain water.  
2. Watertight seals between sections to prevent leakage.  
3. Buoyant materials in critical load areas for stability.  
4. Redundant support structures to maintain integrity.

=== Q0386 ===
1. Install a flexible, pressure-resistant membrane over the interior hull.  
2. Use modular compartments to isolate and contain water ingress.  
3. Deploy automated drainage systems to remove accumulated water.  
4. Implement a redundant buoyancy system with air bladders.

=== Q0387 ===
1. Install a flexible, pressure-resistant inner shell to contain water.  
2. Use modular compartments to isolate and manage water ingress.  
3. Deploy automated drainage systems to remove accumulated water.  
4. Implement a buoyancy compensation system to maintain stability.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0388 ===
The key mechanism is creating a structure that isolates the damaged area, preventing it from affecting the rest. By dividing the interior, the hole's impact is contained, allowing the rest of the barge to remain functional and safe, ensuring the load can still be transported.

=== Q0389 ===
The key mechanism involves creating a structure that can isolate and contain damage, allowing the remaining part to function independently. By dividing the interior into sections, the barge can continue operating even if one section is compromised, ensuring the load is still delivered to port.

=== Q0390 ===
The key mechanism is creating a system where the barge's interior is divided into compartments that can isolate damage. This ensures that a hole in one area doesn't compromise the entire structure, allowing the barge to remain afloat and deliver its load safely despite any single hole.


---
# U06
SOURCE TEXT
Overheard at the garden fence. "She is blind as a mole, you know, and yet she runs straight to the fly." "How does she know where?" "Look how she sits, right in the center, with every foot on a different spoke. The spokes are taut and dry. The sticky spiral between them is slack. If something wriggles, one spoke trembles more than the others. She turns to that side and off she goes."

PROBLEM
A round safety net, forty meters wide, hangs over a building site. When something falls into it, a guard device should at once tell in which direction, seen from the middle, the object lies. Cameras, radar and lights are not possible because of dust. Only one box with electronics may be mounted, exactly in the middle of the net; no sensors may be placed anywhere else. The way the net is knotted may be changed.

PASS CRITERIA FOR A FULL SOLUTION
Required: taut radial lines run from the edge or all parts of the net to the center; the box measures vibration or tension separately on each radial line, where it ends at the center; the line or neighboring lines with the strongest (or first) signal indicate the direction. Optional: slack cross connections.

FAILS IF
Sensors distributed in the net, cameras, radar; one single sensor for the whole net without separate signals from different lines.

KEY ELEMENTS
1. line with the strongest signal
2. separate vibration sensors at the center
3. taut radial lines of the net

--- LISTS ---

=== Q0391 ===
1. Taut spokes arranged in a circle around the center.  
2. Slack spiral between spokes to detect movement.  
3. Sensor in the center to detect tremors in spokes.  
4. System to determine direction based on which spoke trembles.

=== Q0392 ===
1. A single sensor at the center detects movement and direction.  
2. A rotating mirror system reflects light to track object position.  
3. A motorized arm adjusts to point toward the detected direction.  
4. A signal transmitter sends the direction to the guard station.

=== Q0393 ===
1. A single sensor at the center detects movement and direction.  
2. A rotating mirror system reflects light to determine object position.  
3. A motorized camera rotates to face the detected direction.  
4. A signal transmitter sends direction data to the guard station.

=== Q0394 ===
1. Taut spokes arranged in a circle around the net.  
2. Sticky spiral between spokes to detect movement.  
3. Sensor in the center to track spoke vibrations.  
4. Algorithm to calculate direction from vibration data.

=== Q0395 ===
1. Taut spokes arranged in a circle around the center.  
2. Slack spiral between spokes to detect movement.  
3. Sensors aligned to detect tremors in spokes.  
4. Electronics system to determine direction from tremor data.

=== Q0396 ===
1. Taut spokes arranged in a circle around the center.  
2. Object causes slight vibration in one spoke.  
3. Electronics detect vibration and determine direction.  
4. System sends signal to indicate the object’s direction.

=== Q0397 ===
1. Central sensor detects movement in all directions.  
2. Spokes are tensioned and arranged in a circle.  
3. Slack between spokes allows for movement detection.  
4. Object's movement causes uneven tension in spokes.

=== Q0398 ===
1. Taut spokes arranged in a circle around the center.  
2. Slack spiral between spokes to detect movement.  
3. Central sensor measures tension changes in spokes.  
4. Algorithm translates tension imbalances to direction.

=== Q0399 ===
1. A single sensor at the center detects movement and direction.  
2. A rotating mirror system reflects light to track object position.  
3. A motorized arm adjusts to point toward the detected direction.  
4. A signal transmitter sends direction data to the guard station.

=== Q0400 ===
1. Central sensor detects movement in all directions.  
2. Taut spokes form a circular framework.  
3. Slack area between spokes indicates movement.  
4. Guard device analyzes which spoke trembles first.

=== Q0401 ===
1. Taut spokes arranged in a spiral pattern around the net.  
2. Sensors at the center to detect vibrations from movement.  
3. Electronics box processes vibration data to determine direction.  
4. Spokes are tensioned to amplify vibrations from specific directions.

=== Q0402 ===
1. Taut spokes arranged in a circle around the center.  
2. Slack spiral between spokes to detect movement.  
3. Sensor at the center to detect tremors in spokes.  
4. System to determine direction based on which spoke trembles.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0403 ===
A system uses a central point to detect movement direction by analyzing how forces affect different parts. When something moves, it causes uneven tension in connected elements, allowing the central device to determine the direction of movement. This works because the imbalance reveals the source's direction.

=== Q0404 ===
A system uses a central point to detect direction by analyzing how disturbances affect different parts. By observing which part moves more, the direction is determined. This works because the central point allows for precise detection of asymmetry in movement. (60 words)

=== Q0405 ===
A system uses a central point to detect movement direction by analyzing how disturbances affect different parts. By observing which part moves more, the direction is determined, leveraging structural design to isolate movement sources. This works because the central point captures directional cues from localized disturbances.


---
# U76
SOURCE TEXT
Beach, low tide, Caribbean. A large empty shell has been washed ashore. A hermit crab comes, feels it, too big, and stays sitting there. A second one, a third, a little larger. Then something comes about that I would not have believed: they line up, holding on to each other, the biggest in front, the smallest at the back. At last a really big one arrives and slips into the empty shell. And now it goes click, click, click down the line, and a moment later only one tiny shell is left lying there.

PROBLEM
Fifty robots have each a battery case of a certain size, and every robot has grown, so that almost all of them need a case one size larger than their own. A single new case, the largest size, has been delivered. At present, the robots fight for it, one gets it, and the others leave empty-handed. The robots cannot build or alter cases. They can see each other's sizes and wait, and no one can do without a case for more than a few seconds.

PASS CRITERIA FOR A FULL SOLUTION
Required: the robots line up by size; the largest (fitting) takes the new case and leaves its old one; the next smaller takes that immediately, and so on down the line; so one new case gives a larger case to many, and the smallest old case remains over.

FAILS IF
Fighting or lottery for the one case; building or altering; everyone removing the case at once and waiting long; smallest first.

KEY ELEMENTS
1. robots ordered by size
2. each robot moving into the case just left by the larger one

--- LISTS ---

=== Q0406 ===
1. Robots wait in order of size, largest first, to share the largest case.  
2. A robot takes the case if it matches its size or is one size larger.  
3. Robots signal their size to others to coordinate case allocation.  
4. Robots leave immediately if they cannot get a suitable case.

=== Q0407 ===
1. Robots identify the largest case and agree to share it.  
2. A robot with the largest size takes the case immediately.  
3. Smaller robots wait until the largest case is taken.  
4. Robots use visible size markers to determine order.

=== Q0408 ===
1. Robots agree on a priority order based on size to determine who gets the largest case.  
2. A designated robot acts as a mediator to resolve conflicts over the case.  
3. Robots use visible size markers to identify and avoid conflicts with others.  
4. A time limit is enforced to ensure quick resolution and prevent prolonged disputes.

=== Q0409 ===
1. Robots identify the largest case and agree to share it.  
2. A robot with the largest size takes the case immediately.  
3. Smaller robots wait until the largest case is taken.  
4. Robots follow a rule to avoid conflict and ensure fair access.

=== Q0410 ===
1. Robots identify the largest case and agree it belongs to the biggest robot.  
2. Smaller robots wait in order of size behind the largest robot.  
3. The largest robot takes the case and moves back to its own size.  
4. Other robots follow to claim smaller cases as they pass.

=== Q0411 ===
1. Robots agree on a priority order based on size.  
2. Largest robot takes the shell first, then others follow.  
3. Smaller robots wait in line behind larger ones.  
4. Each robot holds onto the shell as it moves forward.

=== Q0412 ===
1. Robots line up in order of size.  
2. Largest robot takes the largest case.  
3. Smaller robots follow, passing the case down.  
4. Each robot releases the case when it finds its size.

=== Q0413 ===
1. Robots wait in order of size, smallest first, to form a line.  
2. The largest robot takes the largest case and returns to the front.  
3. Each robot passes the case to the next larger one in line.  
4. The smallest robot receives the case after it has been passed through the line.

=== Q0414 ===
1. Robots line up in order of size.  
2. Largest robot takes the largest case first.  
3. Smaller robots wait in sequence behind larger ones.  
4. Each robot passes the case to the next in line.

=== Q0415 ===
1. Line of robots waiting in order of size.  
2. Largest robot takes the largest case first.  
3. Smaller robots hold onto the case until it's theirs.  
4. Robots release the case when their size is matched.

=== Q0416 ===
1. Robots observe each other's sizes to determine order.  
2. Larger robots wait for smaller ones to release the case.  
3. The largest robot takes the case when it arrives.  
4. Smaller robots follow and release the case when needed.

=== Q0417 ===
1. Robots agree on a priority order based on size.  
2. A robot with the largest case takes it first.  
3. Smaller robots wait in line behind larger ones.  
4. Robots pass the case along the line until it's taken.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0418 ===
The key mechanism is a sequential adjustment where smaller entities wait for larger ones to take a resource, allowing the largest to access it without conflict. This works because each entity takes turns, ensuring the largest can finally use the resource.

=== Q0419 ===
The key mechanism is a sequential adjustment where smaller entities wait for larger ones to take a resource, allowing the largest to claim it. This works because each entity can observe others and wait for the right moment, ensuring the largest gets the resource efficiently.

=== Q0420 ===
The key mechanism is a sequential allocation system where smaller units (like crabs) wait in line, allowing the largest to take the resource. This ensures efficient use of the limited resource by letting smaller ones hold onto it until the largest can claim it, preventing waste and conflict.


---
# U15
SOURCE TEXT
Infrared pictures from the zoo, in sequence. Picture 1, evening, cool: the toucan's body glows faintly through the feathers, and its huge bill is dark, as cold as the air. Picture 2, after a flight in the heat: the bill blazes bright yellow from base to tip. "There are no feathers on it," says the keeper, "but plenty of blood vessels just under the surface. The bird opens them when it is too warm. And when it is cold, it lets hardly any blood in there."

PROBLEM
An instrument box in the desert contains electronics that constantly give off heat. On hot afternoons it must get rid of a lot of heat, but on icy nights it must lose as little as possible. The box is well insulated, and a liquid circulates through the electronics by means of a small pump that must always run. Fans, heaters, refrigerating machines and movable covers are not allowed. Pipes, simple mechanical fittings and sheet metal of any size are available.

PASS CRITERIA FOR A FULL SOLUTION
Required: mount the bare metal sheet outside the insulation as a radiator; a thermostat valve or any other automatic temperature-controlled valve or flow control sends the liquid through it when it is hot and bypasses it or throttles flow when it is cold, so that it loses little heat.

FAILS IF
Fans, heaters, refrigeration, covers; radiator with permanently constant flow; merely more or less insulation.

KEY ELEMENTS
1. bare metal sheet outside the insulation
2. bypassing the sheet in the cold
3. thermostat valve letting liquid into the sheet

--- LISTS ---

=== Q0421 ===
1. A heat exchanger to transfer excess heat from electronics to the environment.  
2. A thermally conductive fluid to carry heat away from the electronics.  
3. A valve system to control fluid flow based on temperature.  
4. A thermal insulation layer to minimize heat loss during cold nights.

=== Q0422 ===
1. Heat pipes to transfer heat from electronics to the exterior.  
2. Reflective insulation to minimize heat loss at night.  
3. Valved cooling circuit to control blood flow in heat.  
4. Thermal expansion joints to prevent damage from temperature changes.

=== Q0423 ===
1. Insulated material for the box exterior to minimize heat loss.  
2. Heat exchanger to transfer heat from the electronics to the environment.  
3. Thermostatic valve to control liquid flow based on temperature.  
4. Evaporative cooler to dissipate heat through moisture absorption.

=== Q0424 ===
1. Insulated box with a circulating liquid cooling system.  
2. Liquid circulates through electronics to absorb and transfer heat.  
3. Pump adjusts flow rate based on temperature sensors.  
4. Liquid returns to a heat exchanger to release heat to the environment.

=== Q0425 ===
1. Heat exchanger tubes to transfer excess heat from electronics to the environment.  
2. Expansion valve to regulate the flow of cooling liquid based on temperature.  
3. Thermally conductive sheet metal enclosure to minimize heat loss at night.  
4. Pump with variable speed to adjust liquid flow according to heat generation.

=== Q0426 ===
1. Heat exchanger coil to transfer excess heat to the environment.  
2. Thermostatic valve to control liquid flow based on temperature.  
3. Insulated housing with adjustable vents for temperature regulation.  
4. Pump with variable speed to adjust cooling capacity as needed.

=== Q0427 ===
1. A heat exchanger to transfer excess heat from electronics to the environment.  
2. A thermally conductive fluid to carry heat away from the electronics.  
3. A pump to circulate the fluid through the heat exchanger.  
4. A thermostat to control the fluid flow based on temperature.

=== Q0428 ===
1. Heat exchanger coil inside the box to radiate excess heat.  
2. Thermally conductive liquid circulating through the electronics.  
3. Valves to control liquid flow based on temperature sensors.  
4. Insulated housing with adjustable vents to manage airflow.

=== Q0429 ===
1. Heat pipes to transfer heat from electronics to the exterior.  
2. Reflective insulation to minimize heat loss at night.  
3. Valved tubing to control blood vessel flow in the electronics.  
4. Thermal expansion joints to accommodate temperature changes.

=== Q0430 ===
1. Insulated outer shell to minimize heat loss at night.  
2. Heat exchanger to transfer excess heat to the environment.  
3. Thermostatic valve to control liquid flow based on temperature.  
4. Evaporative cooler to dissipate heat through moisture absorption.

=== Q0431 ===
1. Heat exchanger tubes inside the electronics to transfer heat away.  
2. Circulating liquid coolant pumped through the tubes continuously.  
3. Valves to control the flow of coolant based on temperature sensors.  
4. Insulated housing to minimize heat loss during cold periods.

=== Q0432 ===
1. Heat exchanger tubes inside the electronics to transfer heat away.  
2. Valves controlling fluid flow to adjust cooling efficiency.  
3. Thermally conductive fluid circulating through the system.  
4. Temperature sensors triggering valve adjustments automatically.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0433 ===
A system adjusts blood flow to regulate temperature: increases flow to dissipate heat when warm, reduces flow to retain heat when cold. This mechanism efficiently manages heat exchange without external components.

=== Q0434 ===
A system adjusts blood flow to regulate temperature: increases flow to dissipate heat when warm, reduces flow to retain heat when cold. This mechanism efficiently manages thermal balance by controlling internal heat exchange.

=== Q0435 ===
A system adjusts blood flow to regulate temperature: increases flow to dissipate heat when warm, reduces flow to retain heat when cold. This mechanism efficiently manages thermal balance with minimal energy use.


---
# U60
SOURCE TEXT
Panama, on my stomach beside the column. Army ants run nearly blind, and yet there is no jam. I drew the tracks on a sheet: those who come home with prey keep right down the middle and do not budge an inch. Those running out empty swerve when they bump into somebody, some to the left, some to the right, and swing back afterward. So after a short time there are three bands: out, home, out. Nobody has ordered it.

PROBLEM
Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.

PASS CRITERIA FOR A FULL SOLUTION
Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)

FAILS IF
Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.

KEY ELEMENTS
1. empty robots dodging to the side
2. loaded robots going straight in the middle
3. lanes that arise without control

--- LISTS ---

=== Q0436 ===
1. Sensors to detect front-facing robots and their load status  
2. Prioritization rules for loaded robots to yield to empty ones  
3. Collision-avoidance algorithms based on relative speed and direction  
4. Fixed lane separation to prevent head-on collisions in both directions

=== Q0437 ===
1. Loaded robots stay centered in the passage.  
2. Empty robots swerve left or right when meeting others.  
3. Robots perceive only what is directly in front of them.  
4. Traffic flows smoothly without signals or control.

=== Q0438 ===
1. Sensors to detect loaded robots ahead in both directions.  
2. Pathways divided into lanes for loaded and empty robots.  
3. Rules for empty robots to yield to loaded ones on collision.  
4. Mechanical barriers to prevent collisions in tight spaces.

=== Q0439 ===
1. Sensors to detect loaded robots ahead  
2. Pathways divided into left and right lanes  
3. Rules for empty robots to yield to loaded ones  
4. Mechanical barriers to prevent collisions

=== Q0440 ===
1. Sensors to detect front-facing robots and their load status  
2. Prioritization rules for loaded robots to yield to empty ones  
3. Physical barriers to prevent collisions in narrow passages  
4. Predefined paths for robots to follow in each direction

=== Q0441 ===
1. Loaded robots stay centered in the passage.  
2. Empty robots swerve left or right to avoid collisions.  
3. Robots perceive only what is directly in front of them.  
4. Traffic flows in both directions without signals or markers.

=== Q0442 ===
1. Sensors to detect front-facing robots and their load status  
2. Priority rules for loaded robots to maintain passage order  
3. Collision-avoidance algorithms for empty robots to yield  
4. Synchronized timing for robots to enter and exit the passage

=== Q0443 ===
1. Loaded robots stay centered in the passage.  
2. Empty robots swerve left or right to avoid collisions.  
3. Robots detect and respond to immediate front obstacles.  
4. Traffic flows in both directions without centralized control.

=== Q0444 ===
1. Use sensors to detect loaded robots ahead.  
2. Program empty robots to yield to loaded ones.  
3. Mark passage with visible, durable signals.  
4. Enforce strict turn-radius rules for all robots.

=== Q0445 ===
1. Sensors to detect nearby robots and their load status  
2. Predefined paths for loaded and empty robots to separate lanes  
3. Collision avoidance algorithms for immediate directional changes  
4. Priority rules for loaded robots to maintain passage integrity

=== Q0446 ===
1. Use sensors to detect loaded robots ahead.  
2. Assign priority to loaded robots in collisions.  
3. Mark passage with visible, durable guides.  
4. Enforce strict turn-radius rules for empty robots.

=== Q0447 ===
1. Traffic lanes divided into left and right paths for opposing directions.  
2. Loaded robots stay centered to avoid blocking empty ones.  
3. Empty robots yield to loaded ones when meeting head-on.  
4. Robots adjust speed based on perceived load and nearby movement.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0448 ===
Robots use a coordinated movement pattern based on direct perception. Loaded robots stay centered, while empty ones swerve to avoid collisions. This creates natural traffic lanes, allowing efficient, uncontrolled flow in both directions without signals or markers.

=== Q0449 ===
Robots instinctively form traffic lanes based on movement patterns: loaded robots stay centered, while empty ones swerve to avoid collisions. This creates orderly flow without control, as each robot responds to immediate threats, ensuring efficient movement in both directions.

=== Q0450 ===
Robots adjust paths based on direct perception of others, avoiding collisions through instinctive movement. Loaded robots stay centered, while empty ones swerve, creating ordered traffic flow without control. This works because movement patterns emerge from individual behavior, ensuring efficient, simultaneous two-way traffic.


---
# U14
SOURCE TEXT
Forester's notebook. The wasp sat on the trunk, thin as she is, and sank a hair-fine egg tube into solid pine wood, as deep as my finger is long. She did not lean on it at all. Under the magnifier I saw why. The tube is made of two halves that slide along each other. Both have tiny teeth that point backward. One half grips the wood and is pulled, while the other is pushed deeper by the same amount. Then they change over.

PROBLEM
A lander weighing only as much as a cat stands on a tiny asteroid with almost no gravity. It is to drive a sampling needle one meter deep into firm but crumbly ground. If it presses the needle down, the lander lifts off instead. A rotating drill would make it spin. Anchors, harpoons, and rocket thrust are not possible. The needle may consist of several long parts lying next to each other.

PASS CRITERIA FOR A FULL SOLUTION
Required: divide the needle lengthwise into two or more parts with backward-pointing teeth or barbs that slide against each other; one part is pulled and grips the ground, which gives the reaction force to push the other one deeper; alternate. So hardly any net push on the lander is needed.

FAILS IF
Pressing the lander down, weight, anchors, thrusters, rotating single drill; hammering without explaining the recoil; halves moving without grip.

KEY ELEMENTS
1. barbs that grip the ground when pulled
2. reaction force that replaces weight
3. alternate advance of the parts

--- LISTS ---

=== Q0451 ===
1. Interlocking jaws grip wood as they slide into it.  
2. One jaw stays fixed while the other is pushed deeper.  
3. Teeth on both parts bite into the surface securely.  
4. Force is transferred efficiently without external support.

=== Q0452 ===
1. Interlocking jaws grip wood as they slide into it.  
2. One jaw stays fixed while the other is pushed forward.  
3. Teeth on both parts bite into the surface tightly.  
4. Force is transferred efficiently without external support.

=== Q0453 ===
1. A flexible, lightweight needle made of titanium for deep penetration.  
2. A counterweight system to stabilize the lander during insertion.  
3. A spring-loaded mechanism to absorb impact and prevent lift-off.  
4. A friction-enhancing surface on the needle to prevent slippage.

=== Q0454 ===
1. Adjustable needle with friction-resistant segments  
2. Counterweight system to balance downward force  
3. Rotating mechanism to prevent vertical lift  
4. Low-mass anchor to secure the needle in place

=== Q0455 ===
1. Adjustable needle with segmented sections for controlled penetration.  
2. Low-force motor to apply gradual pressure without lifting the lander.  
3. Feedback system to monitor ground resistance and adjust force in real time.  
4. Damping mechanism to prevent sudden jolts that could cause lift-off.

=== Q0456 ===
1. Interlocking jaws grip the ground with teeth that bite into the surface.  
2. One jaw remains fixed while the other is pushed into the ground.  
3. The mechanism slides along the surface to create a deep, secure hold.  
4. The lander uses the gripping action to drive the needle without lifting.

=== Q0457 ===
1. Needle with interlocking teeth to grip the ground.  
2. Rotating mechanism to stabilize and drive the needle.  
3. Weight-distributing base to prevent lift-off.  
4. Sequential pressing and retraction to maintain contact.

=== Q0458 ===
1. A flexible, hollow needle made of durable material  
2. A mechanism to slowly apply pressure without sudden force  
3. A system to lock the needle in place once embedded  
4. A method to stabilize the lander during insertion

=== Q0459 ===
1. Flexible needle segments that slide and grip the ground.  
2. Mechanism to alternately push and pull the needle.  
3. Rotational movement to stabilize and drive the needle.  
4. System to prevent lift by balancing forces during insertion.

=== Q0460 ===
1. Retractable needle with a locking mechanism to secure in place  
2. Friction-enhancing surface on the needle tip to prevent slippage  
3. Counterweight system to balance the lander during insertion  
4. Sequential deployment of needle segments to distribute force evenly

=== Q0461 ===
1. A flexible, hollow needle made of durable, lightweight material  
2. A mechanism to rotate the needle slowly and steadily  
3. A system to apply pressure without exceeding the asteroid's gravity  
4. A method to lock the needle in place once it reaches the desired depth

=== Q0462 ===
1. Retractable needle with friction grip to secure in loose soil  
2. Counterweight system to balance downward force without lifting  
3. Adjustable resistance mechanism to control penetration depth  
4. Interlocking segments that lock together upon insertion into ground

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0463 ===
The mechanism involves two interlocking parts that grip and pull into a surface. One part stays fixed while the other is pushed, creating a secure hold without needing external force. This allows deep penetration into hard materials by transferring force efficiently.

=== Q0464 ===
The mechanism involves two interlocking parts that grip and pull into a surface. One part stays fixed while the other is pushed, creating a secure hold without needing extra force. This allows deep penetration without lifting.

=== Q0465 ===
The mechanism involves two interlocking parts that grip and pull into a surface. One part stays fixed while the other is pushed, creating a secure hold without needing external force. This allows deep penetration into hard materials by transferring force efficiently.


---
# U55
SOURCE TEXT
Dissection protocol, principal eye of a jumping spider. Behind the lens, not one retina, as expected, but four, stacked like sheets in a pad. The second sheet from the bottom gets a blurred picture of green objects, always. We thought of a mistake in our measurements. Then came the experiment in red light: the spiders jumped, and all of them fell short. So the animal uses the blur. A fly that is close is very smeared there, a fly far off only slightly.

PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA FOR A FULL SOLUTION
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

KEY ELEMENTS
1. amount of blur that depends on the distance
2. layer on which the image is out of focus

--- LISTS ---

=== Q0466 ===
1. Stack multiple light-sensitive layers behind the camera lens.  
2. Capture blurred images of the insect at different depths.  
3. Analyze blur patterns to determine insect distance.  
4. Use known blur characteristics to calculate depth from blur amount.

=== Q0467 ===
1. Use multiple stacked retinal layers to capture different depth-of-field images.  
2. Capture images at varying focus distances simultaneously with the lens.  
3. Analyze blur patterns in each layer to determine insect distance.  
4. Process images to identify which layer shows the sharpest insect detail.

=== Q0468 ===
1. Stack multiple light-sensitive layers behind the camera lens to capture depth information.  
2. Use different wavelengths for each layer to differentiate object distances.  
3. Align layers to focus on distinct depths for sharp imaging.  
4. Process layer data to calculate insect distance based on focus and wavelength.

=== Q0469 ===
1. Multiple light-sensitive layers stacked behind the lens.  
2. Each layer focuses on a different depth range.  
3. The camera detects which layer shows a sharp image.  
4. The distance is calculated based on the sharp layer's depth.

=== Q0470 ===
1. Stack multiple light-sensitive layers behind the camera lens.  
2. Capture images at different depths using layered sensors.  
3. Analyze blur patterns in each layer to estimate distance.  
4. Use known insect size to calculate distance from image scale.

=== Q0471 ===
1. Multiple light-sensitive layers stacked behind the lens.  
2. Each layer focuses on a different depth range.  
3. Insect appears sharp in the layer corresponding to its distance.  
4. Distance is calculated by identifying the sharp layer.

=== Q0472 ===
1. Use multiple stacked image sensors to capture depth information.  
2. Calibrate each sensor layer for different focal depths.  
3. Compare sensor outputs to calculate insect distance.  
4. Apply a depth-variant focus algorithm to determine position.

=== Q0473 ===
1. Multiple light-sensitive layers stacked behind the lens.  
2. Each layer focuses on a different depth range.  
3. Objects at different distances appear blurred in different layers.  
4. Distance is calculated by analyzing blur patterns across layers.

=== Q0474 ===
1. Use multiple stacked light-sensitive layers behind the camera lens.  
2. Capture images at different depths with each layer.  
3. Analyze blur patterns to determine insect distance.  
4. Compare blur levels across layers to calculate depth.

=== Q0475 ===
1. Use multiple stacked light-sensitive layers behind the camera lens.  
2. Capture images at different depths with each layer.  
3. Analyze blur patterns to determine insect distance.  
4. Compare blur levels across layers to calculate depth.

=== Q0476 ===
1. Use multiple light-sensitive layers to capture different depth information.  
2. Arrange layers to focus on distinct depths for sharp imaging.  
3. Capture images at varying distances to determine depth ranges.  
4. Process images to calculate insect distance based on layer activation.

=== Q0477 ===
1. Stack multiple light-sensitive layers behind the camera lens.  
2. Capture blurred images at different depths using stacked layers.  
3. Analyze blur intensity to determine object distance from the camera.  
4. Use consistent lighting to ensure predictable blur patterns.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0478 ===
The camera uses multiple light-sensitive layers to capture different depth perspectives. Each layer focuses on a different depth, allowing it to estimate distance by analyzing where the insect appears sharp in each layer. This works because objects at different distances appear sharp in different layers, enabling distance calculation without moving parts.

=== Q0479 ===
The camera uses multiple light-sensitive layers to capture different depth perspectives. Each layer focuses on a different depth, allowing it to estimate distance based on how blurred or sharp an object appears across layers. This works because objects at different distances appear differently in each layer, enabling distance calculation without moving parts.

=== Q0480 ===
The camera uses multiple light-sensitive layers to capture different depth perspectives. Each layer focuses on a different distance, allowing it to estimate the insect's distance based on which layer receives a sharp image. This mimics the jumping spider's retinal layers, enabling depth estimation without moving parts.


---
# U47
SOURCE TEXT
Letter to the breakfast cereal company. Dear Sirs, I have the suspicion that you put the nuts only on top. In my first bowls there are many of them, and at the end of the bag only crumbs are left. Reply: Dear Madam, we mix thoroughly. But on the truck every bag is jolted for five hundred kilometers. At each bump, small crumbs trickle into the gap under a nut before it can fall back. So it climbs, bump by bump. We cannot prevent it.

PROBLEM
A closed drum is filled with fine dry powder, and somewhere deep in it are ten hard lumps the size of walnuts. The lumps are about as dense as the powder. They have to be removed, but the powder may not be poured out, sieved, stirred, or made wet, since it is sensitive. The lid at the top can be opened, though only the uppermost layer can be reached. The drum may be moved from outside in any manner.

PASS CRITERIA FOR A FULL SOLUTION
Required: shake/vibrate the drum up and down (repeated jolts); fine powder trickles into gaps beneath the large lumps, so they rise step by step to the top; there they are picked out through the lid.

FAILS IF
Pouring out, sieving, stirring, wetting; claiming the lumps sink; turning it upside down only once with no shaking.

KEY ELEMENTS
1. lumps rising to the reachable upper layer
2. repeated shaking of the drum

--- LISTS ---

=== Q0481 ===
1. Vibrate the drum to loosen lumps from the powder.  
2. Use a magnetic tool to attract and lift the metal lumps.  
3. Open the lid to remove the loosened lumps from the top.  
4. Repeat the process until all lumps are extracted.

=== Q0482 ===
1. Install a vibration system to loosen lumps from the powder.  
2. Use a magnetic separator to collect metallic lumps from the powder.  
3. Create a conical outlet to extract the upper layer of powder and lumps.  
4. Apply a controlled airflow to lift and separate lumps from the powder.

=== Q0483 ===
1. Use a magnetic device to attract and lift the lumps from the drum.  
2. Install a vibration system to shake the lumps to the top layer.  
3. Open the lid to remove the top layer containing the lumps.  
4. Seal the drum after removal to prevent powder from escaping.

=== Q0484 ===
1. Vibrate the drum to loosen lumps from their positions.  
2. Use a narrow tube to suction loose powder from the top.  
3. Remove the upper layer of powder to expose lower lumps.  
4. Shake the drum continuously during removal process.

=== Q0485 ===
1. Vibrate the drum to loosen lumps from the powder.  
2. Use a sieve to collect loose lumps from the top layer.  
3. Shake the drum to separate lumps from the powder.  
4. Open the lid to remove collected lumps through the sieve.

=== Q0486 ===
1. Shaking the drum to separate dense lumps from lighter powder.  
2. Opening the lid to remove the top layer of loose powder.  
3. Jolting the drum during transport to settle lumps below.  
4. Ensuring the drum is moved in a way that allows lumps to rise.

=== Q0487 ===
1. Shaking the drum to move lumps toward the top.  
2. Opening the lid to remove the upper lumps.  
3. Using a container to collect the removed lumps.  
4. Ensuring the drum is moved sufficiently to separate lumps.

=== Q0488 ===
1. Install a vibration system to shake the drum and dislodge the lumps.  
2. Use a magnetic separator to collect the metal-coated lumps.  
3. Create a sloped access opening to retrieve the lumps from the top.  
4. Seal the drum with a flexible lid to prevent powder from escaping.

=== Q0489 ===
1. Use a long, thin tool to lift and remove the lumps from the top layer.  
2. Create a vacuum to draw the powder out through the lid opening.  
3. Employ a flexible tube to transport the removed lumps outside the drum.  
4. Repeat the process to ensure all lumps are extracted systematically.

=== Q0490 ===
1. Shaking the drum to lift dense lumps to the top.  
2. Opening the lid to remove the upper layer of lumps.  
3. Using a container that allows top access without spilling.  
4. Moving the drum to cause continuous shifting of particles.

=== Q0491 ===
1. A long, narrow tool to reach deep into the drum.  
2. A container to collect the lumps as they are removed.  
3. A method to shake the drum to bring lumps closer to the top.  
4. A rule to prevent disturbing the powder while removing lumps.

=== Q0492 ===
1. Use a long, narrow tool to lift and extract the lumps from the drum.  
2. Place the drum on a stable, elevated surface to access the upper layers.  
3. Move the drum in a controlled manner to position the lumps near the top.  
4. Open the lid and carefully remove the lumps through the top opening.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0493 ===
The key mechanism involves shaking or moving an object to cause particles to shift. By moving the drum, the dense lumps rise to the top due to their greater density, allowing them to be removed from the upper layer without disturbing the rest of the powder.

=== Q0494 ===
The key mechanism involves shaking or moving an object to cause particles to shift. By moving the drum, the dense lumps rise to the top due to their greater density, allowing them to be removed from the upper layer without disturbing the rest of the powder.

=== Q0495 ===
The key mechanism involves shaking or moving an object to cause particles to shift. By jolting the drum, denser objects settle lower, allowing lighter particles to rise. This separation enables removal of the denser lumps from the top layer without disturbing the rest.


---
# U53
SOURCE TEXT
From grandmother's letters, 17 April 1912. We had been told to stay inside, but I had to fetch the milk. The path under the old beech was as usual covered with round spots of light. Then I stopped. They were not round any more! Hundreds of little sickles lay on the gravel, all of them curved toward the same side. Up in the leaves, the gaps were as irregular as ever. I held out my apron, and there were sickles on it too.

PROBLEM
During an eclipse, a school class wants to see the shape of the partly covered sun, and all thirty pupils at the same time. Looking at the sun is forbidden, even through filters. Lenses, mirrors, telescopes, cameras and electric devices are not available. The class has cardboard, needles, scissors, white paper and a dark room with a window on the sunny side.

PASS CRITERIA FOR A FULL SOLUTION
Required: make a small hole in cardboard (or cover the window with a small opening); sunlight passing through the hole falls on white paper/wall at some distance in shade or the dark room; an image of the sun's (sickle) shape appears, visible to everybody. Larger distance makes a larger picture (optional).

FAILS IF
Looking at the sun, also through the hole; lenses, mirrors, filters, cameras; a large opening that only gives a bright patch of its own shape.

KEY ELEMENTS
1. white paper at some distance
2. small needle hole in the cardboard

--- LISTS ---

=== Q0496 ===
1. Cardboard cut into a sun shape to cast a silhouette.  
2. White paper placed behind the cardboard to receive the shadow.  
3. Needle punctured in the cardboard to let light pass through.  
4. Dark room with a window to allow sunlight to illuminate the setup.

=== Q0497 ===
1. Cut a circular hole in cardboard to represent the sun.  
2. Use a needle to pierce the cardboard where the eclipse occurs.  
3. Place the cardboard with the hole in a dark room near the window.  
4. Use white paper to capture the shadow of the eclipse on the wall.

=== Q0498 ===
1. Cut a small hole in a cardboard sheet to allow sunlight through.  
2. Use a white paper to project the sun's image onto a wall or screen.  
3. Position the cardboard with the hole to align the sun's image with the class.  
4. Ensure all pupils face the projected image in a dark room with a window.

=== Q0499 ===
1. Cut a sun shape from white paper.  
2. Poke holes in cardboard with needles.  
3. Arrange cardboard over the window.  
4. Use sunlight to project the sun’s image.

=== Q0500 ===
1. Cut a circular hole in a cardboard disk to mimic the sun's shape.  
2. Use a needle to puncture the center of the hole to create a point source.  
3. Place the cardboard disk in a dark room with a window facing the sun.  
4. Position the disk so the sunlight passes through the hole and projects onto paper.

=== Q0501 ===
1. Cut slits in cardboard to form a lens-like shape.  
2. Position cardboard with slits facing the window during eclipse.  
3. Use white paper behind cardboard to project the sun’s image.  
4. Ensure all students view the projected image from the same spot.

=== Q0502 ===
1. Cut a circular hole in a cardboard disk.  
2. Pin the disk to a white paper sheet.  
3. Place the paper on a dark surface near the window.  
4. Use a needle to puncture the disk where the sun will be.

=== Q0503 ===
1. Cut a small hole in a cardboard sheet.  
2. Place the cardboard with the hole in the dark room.  
3. Position the cardboard so the hole faces the window.  
4. Have pupils look through the hole at the sun's image.

=== Q0504 ===
1. Use cardboard to create a shape matching the sun's outline.  
2. Arrange needles to form gaps resembling the eclipse's coverage.  
3. Place white paper under the setup to capture the shadow pattern.  
4. Position the dark room with a window to allow sunlight to pass through.

=== Q0505 ===
1. Cut out a circular cardboard disk to represent the sun.  
2. Use a needle to poke holes in the disk to simulate the eclipse.  
3. Place the disk on white paper in the dark room.  
4. Shine light through the window onto the paper to create the shadow.

=== Q0506 ===
1. Cut a small hole in a cardboard circle to project sunlight.  
2. Use white paper to capture the sun's image on a dark surface.  
3. Position the cardboard with the hole facing the window and the paper on the floor.  
4. Have students gather around the paper to see the sun's shape.

=== Q0507 ===
1. Use a small hole to project a sun-like shape onto paper.  
2. Arrange cardboard to block part of the projected light.  
3. Place white paper where the shadow falls on the dark room.  
4. Ensure the hole and paper are aligned with the window's light.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0508 ===
The key mechanism involves creating shadows that mimic the sun's shape when partially covered. By using light sources and objects to cast shadows on a surface, the eclipse's appearance can be simulated without direct viewing.

=== Q0509 ===
The key mechanism involves creating shadows that show the shape of the sun. By arranging objects to cast shadows on a surface, the eclipse's partial coverage can be visualized. The shadows reveal the sun's shape through the gaps and curves caused by the eclipse.

=== Q0510 ===
The key mechanism involves using light shadows to create a silhouette of the sun. By observing how light passes through objects, the shape of the sun can be projected and viewed safely. This works because light casts shadows that reveal the sun's outline without direct exposure.


---
# U63
SOURCE TEXT
Try this. Look at the dot at the end of this line and do not move your eyes. You notice that somebody is standing beside the door, but not who it is. Whether he waves, yes. His face, no. Now you may look over. Only a spot as large as your thumbnail at arm's length do we see really sharply, all the rest is a rough sketch. You had never noticed that, had you? For as soon as something stirs in the sketch, the spot is already there.

PROBLEM
A guard robot must keep an eye on a wide square and be able to read name tags on it. Its computer can process only ten thousand image points at a time. If these are spread evenly over the entire square, no tag is legible. If they are concentrated on a small section, the robot misses everything else. More computing power and a second camera are ruled out. The camera can be turned quickly, and the distribution of the image points on the chip may be chosen freely.

PASS CRITERIA FOR A FULL SOLUTION
Required: image points dense in a small central area and sparse/coarse over the wide rest; the coarse part detects movement or interesting things; then the camera turns quickly so that the dense center points there and reads the tag.

FAILS IF
More computing power, second camera; even distribution; sharp center with no wide coarse surroundings, or without turning toward the interesting place.

KEY ELEMENTS
1. dense image points in the center
2. few image points over the wide surroundings
3. turning the camera to the place
4. movement noticed in the coarse area

--- LISTS ---

=== Q0511 ===
1. Move camera rapidly to scan the entire square in quick succession.  
2. Distribute image points dynamically to cover the square evenly.  
3. Use a high-resolution sensor to capture detailed images of small areas.  
4. Prioritize processing high-contrast areas to detect name tags clearly.

=== Q0512 ===
1. Focus spot at arm's length for sharp name tag reading.  
2. Camera rapidly shifts to scan the entire square.  
3. Image points concentrated in a small area for clarity.  
4. Remaining area processed as a rough sketch for broader context.

=== Q0513 ===
1. Divide the square into small, evenly spaced regions.  
2. Assign a focused cluster of image points to each region.  
3. Rapidly switch the camera to the region with a tag in view.  
4. Use a dynamic allocation system to adjust point distribution.

=== Q0514 ===
1. Move camera rapidly to scan different sections of the square.  
2. Distribute image points dynamically across the square's area.  
3. Use a focused spot for detailed reading when needed.  
4. Adjust processing priority to highlight potential name tag areas.

=== Q0515 ===
1. Use a rotating camera to sweep across the square continuously.  
2. Divide the square into smaller, manageable regions for focused scanning.  
3. Allocate image processing resources dynamically to high-priority areas.  
4. Implement a priority queue to handle urgent detections first.

=== Q0516 ===
1. Focus lens on a small section of the square to capture sharp details.  
2. Use a movable camera to scan different areas of the square.  
3. Adjust image processing to prioritize edges and text in the focused area.  
4. Limit processing to the focused region to stay within the computer’s capacity.

=== Q0517 ===
1. Divide the square into smaller, evenly spaced sections.  
2. Use a camera that can rapidly switch between sections.  
3. Assign image points to each section based on priority.  
4. Process image points in cycles to cover the entire area.

=== Q0518 ===
1. Divide the square into small, evenly spaced regions.  
2. Use the camera to scan each region sequentially.  
3. Adjust focus to sharp detail in each region.  
4. Process only the region under focus at each moment.

=== Q0519 ===
1. Divide the square into ten thousand equal regions.  
2. Assign one image point to each region for broad coverage.  
3. Use a camera that can rapidly scan across the square.  
4. Adjust the camera's focus to sharpness only when a region is being scanned.

=== Q0520 ===
1. Focus lens on a small area to highlight name tags.  
2. Use a movable camera to scan the square quickly.  
3. Distribute image points densely near name tag locations.  
4. Adjust processing to prioritize areas with high density.

=== Q0521 ===
1. Use a rotating camera to scan the entire square continuously.  
2. Divide the square into small, fixed regions for focused imaging.  
3. Allocate image processing to each region sequentially.  
4. Switch camera focus rapidly between regions to cover all areas.

=== Q0522 ===
1. Use a rotating camera to sweep across the square continuously.  
2. Divide the square into small, evenly spaced regions for focused scanning.  
3. Allocate image processing resources dynamically to high-priority regions.  
4. Implement a priority queue to handle urgent areas first.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0523 ===
The key mechanism involves focusing attention on a small area to detect details, while the rest remains blurred. This works because the brain prioritizes sharp focus, allowing critical details to be recognized even when most of the scene is a rough sketch.

=== Q0524 ===
The key mechanism involves focusing attention on a small area to detect details, while keeping the rest in a rough sketch. This works because human vision is sharply focused on a small spot, allowing critical details to be recognized despite the rest being less clear.

=== Q0525 ===
The key mechanism involves focusing attention on a small area to detect details, while the rest remains blurred. This works because the brain prioritizes sharp focus, allowing critical details to be recognized even when most of the scene is unclear.


---
# U08
SOURCE TEXT
From the memoirs of an anatomist. The bones of a skull are locked together along fine seams, and whoever uses a chisel gets splinters. My teacher never struck a blow. He filled the empty skull to the brim with dried peas, packed so tightly that none could move, poured water on them and went home. During the night the peas grew fat, all of them at the same time. In the morning the bones lay side by side, parted cleanly along the seams.

PROBLEM
In a cave, a block of rock weighing twenty tons must be split along a straight line. Explosives, hydraulic presses, fire and heavy hammering are forbidden, since vibration could bring down the ceiling. A row of holes, each as wide as a thumb and as deep as an arm, may be drilled gently. Water, wood, and ordinary building materials are available, and the work may take several days.

PASS CRITERIA FOR A FULL SOLUTION
Required: fill the row of holes along the line tightly with a material that swells slowly (dry wood that is wetted, expanding mortar, or similar; freezing water if cold is available); its expansion presses on the walls of all holes together and cracks the rock along the row, without blows.

FAILS IF
Explosives, hydraulic presses, hammering, fire; only drilling or sawing through the whole block; filling that does not expand or is loose.

KEY ELEMENTS
1. starting the slow expansion
2. tightly fitted material that can swell
3. pressure on the hole walls that splits the block

--- LISTS ---

=== Q0526 ===
1. Drill parallel rows of narrow, deep holes along the split line.  
2. Fill the holes with water to create pressure and fracturing effects.  
3. Use wooden wedges to apply force and widen the fractures.  
4. Systematically hammer the wedges to propagate the split through the rock.

=== Q0527 ===
1. Fill the skull with rigid material like dried peas.  
2. Apply water to expand the rigid material.  
3. Use pressure from expansion to split the rock.  
4. Ensure the split occurs along the desired straight line.

=== Q0528 ===
1. Drill rows of narrow, deep holes in the rock block.  
2. Fill the holes with dried peas to create pressure.  
3. Pour water into the holes to expand the peas.  
4. Allow time for the peas to swell and split the rock.

=== Q0529 ===
1. Drill parallel rows of narrow, deep holes along the split line.  
2. Fill the holes with water to create pressure and fracturing effects.  
3. Use wooden wedges to apply force and propagate the fracture.  
4. Monitor and adjust the pressure to control the splitting direction.

=== Q0530 ===
1. Drill rows of narrow, deep holes into the rock block.  
2. Fill the holes with dried peas to create pressure when water is added.  
3. Pour water into the holes to expand the peas and split the rock.  
4. Allow the pressure to build and carefully separate the split sections.

=== Q0531 ===
1. Drill parallel rows of narrow, deep holes along the split line.  
2. Fill holes with water to create pressure and lubrication.  
3. Use wooden wedges to apply force along the fracture plane.  
4. Gradually hammer wedges to widen the split over several days.

=== Q0532 ===
1. Drill parallel holes along the split line.  
2. Fill holes with water and sand to create pressure.  
3. Apply weight on the rock to force it apart.  
4. Monitor for cracks to ensure controlled splitting.

=== Q0533 ===
1. Drill parallel holes along the split line.  
2. Fill holes with water and compacted material.  
3. Apply pressure to force the rock to split.  
4. Monitor for expansion and adjust as needed.

=== Q0534 ===
1. Fill the rock with a tight, expandable material.  
2. Seal the space to prevent leakage or collapse.  
3. Apply water to cause uniform expansion.  
4. Allow time for pressure to split the rock along the seam.

=== Q0535 ===
1. Fill the skull cavity with rigid material like dried peas.  
2. Pour water to expand the rigid material uniformly.  
3. Apply pressure to force the material apart along the seam.  
4. Use the resulting pressure to split the rock along the desired line.

=== Q0536 ===
1. Drill parallel holes along the split line.  
2. Fill holes with water and compressed air.  
3. Use wooden wedges to expand the holes.  
4. Apply steady pressure to separate the rock.

=== Q0537 ===
1. Drill rows of narrow, deep holes into the rock block.  
2. Fill the holes with dried peas to create pressure when water is added.  
3. Pour water into the holes to expand the peas and split the rock.  
4. Allow the pressure to build and carefully separate the split sections.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0538 ===
The key mechanism involves using pressure to split material. By filling a confined space with rigid material, applying water to expand it, and leveraging the resulting pressure, the material is forced to split along the desired line. This works because the pressure evenly distributes and expands the confined material, creating a clean split.

=== Q0539 ===
The key mechanism involves using pressure to split material. By filling a space with rigid material, applying water to expand it, and leveraging the resulting pressure, the material is forced apart along the desired line. This works because the pressure evenly distributes and separates the material cleanly.

=== Q0540 ===
The key mechanism involves filling a space with a substance that expands, creating pressure to separate materials. The substance fills tightly and expands uniformly, applying even force to split the object along the desired line.


---
# U01
SOURCE TEXT
From a safari diary. At noon the sky seemed empty except for one vulture, a dot. It tipped a wing and dropped in circles. Within minutes a second came from the south, then others from every side. "None of them has seen the zebra," said our guide. "Each keeps an eye on its nearest fellows. If one goes down, the next flies over there, and that is noticed by the one behind it." After half an hour forty birds sat around the carcass.

PROBLEM
Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.

PASS CRITERIA FOR A FULL SOLUTION
Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.

FAILS IF
Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.

KEY ELEMENTS
1. visible descent that serves as a signal
2. drones that react to the changed flight of their neighbors

--- LISTS ---

=== Q0541 ===
1. Drones equipped with motion sensors to detect animal movement.  
2. Radio frequency tags for identifying and tracking drones.  
3. Predefined patrol routes to cover the steppe systematically.  
4. Rule for drones to relay location data to a central relay point.

=== Q0542 ===
1. Drones equipped with cameras and sensors to detect animals and other drones.  
2. Communication system allowing drones to share location and target information.  
3. Algorithm guiding drones to follow the nearest drone toward a detected target.  
4. Rule requiring drones to circle a target until others arrive to ensure coverage.

=== Q0543 ===
1. Drones equipped with cameras and sensors to detect animals and other drones.  
2. Radio communication system to relay location data between drones.  
3. Predefined search patterns to ensure complete coverage of the steppe.  
4. Emergency deployment protocol to send support drones to injured animals.

=== Q0544 ===
1. Drones equipped with high-resolution cameras for animal recognition.  
2. Drones programmed to follow a predefined search pattern across the steppe.  
3. Drones carrying medical supplies and communication devices for rescue teams.  
4. A system to mark found animals to prevent multiple drones from approaching them.

=== Q0545 ===
1. Drones equipped with sensors to detect animals and other drones.  
2. Communication system to relay location data between drones.  
3. Protocol for drones to follow when an animal is detected.  
4. Base station to coordinate drone movements and monitor activity.

=== Q0546 ===
1. Drones equipped with high-resolution cameras for animal recognition.  
2. Drones programmed to follow a grid search pattern across the steppe.  
3. Drones carrying medical supplies and communication relays.  
4. A system to mark found animals to prevent multiple drones from approaching.

=== Q0547 ===
1. Drones equipped with motion sensors to detect animal movement.  
2. Radio frequency tags to identify and track individual drones.  
3. Predefined patrol routes to ensure coverage of the steppe.  
4. Protocol for drone coordination to avoid collisions and shared monitoring.

=== Q0548 ===
1. Drones equipped with high-resolution cameras for animal recognition.  
2. Communication relay drones to coordinate search efforts.  
3. Emergency supply drones carrying medical kits and food.  
4. Predefined search patterns to ensure coverage of the steppe.

=== Q0549 ===
1. Drones equipped with long-range cameras to detect animals from six kilometers away.  
2. Communication system for drones to share locations and coordinate movements.  
3. Protocol for drones to follow a search pattern and relay findings to nearby drones.  
4. Deployment of supply drones to assist in rescuing and caring for found animals.

=== Q0550 ===
1. Drones equipped with motion sensors to detect animal movement.  
2. Communication system for drones to share locations in real time.  
3. Protocol for drones to circle an animal until it is confirmed injured.  
4. Supply drop mechanism to deliver aid to confirmed injured animals.

=== Q0551 ===
1. Drones equipped with motion sensors to detect animal movement within 1 km.  
2. Visual signaling system for drones to communicate positions up to 6 km away.  
3. Predefined search patterns to ensure coverage of the vast steppe area.  
4. Rule for drones to relay animal locations to nearest support drone within range.

=== Q0552 ===
1. Drones equipped with motion sensors to detect animal movement.  
2. Communication protocol for drones to relay sightings to each other.  
3. Pre-programmed search patterns to cover the steppe efficiently.  
4. Emergency deployment of supply drones to assist at found animals.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0553 ===
Drones detect each other and animals within range. When an animal is found, drones circle to locate it, ensuring coverage. This allows efficient search and rescue by maintaining communication and coordination without external aids. The system works by using drone visibility to guide others to the animal, ensuring no area is left unmonitored.

=== Q0554 ===
Drones detect each other and follow the nearest to a target, ensuring coverage. This mechanism ensures that if one drone spots an animal, others quickly move to it, preventing missed discoveries and efficient search.

=== Q0555 ===
Drones detect each other and animals within range, forming a network where each drone monitors nearby drones. If an animal is found, drones relay information to gather around it, ensuring efficient search and rescue by maintaining contact and coordinating response.


---
# U75
SOURCE TEXT
Riddle of the glass eels. As thin as a matchstick, no strength in the tail, and yet they arrive in their thousands far upriver. We fished at all hours. While the flood was coming in, our net at the surface was full of them. When the water ran out, it was empty. Had they gone back? Then my colleague lowered the net to the bottom. There they lay in the mud, side by side, and waited.

PROBLEM
A drifting measuring probe is to travel forty kilometers up a river mouth, against the average current. It has no propeller, sails or anchor, and cannot be towed. The tide makes the water flow upstream for six hours and downstream for six hours, the latter somewhat more strongly. The current is fast near the surface and almost zero at the bottom. The probe can only make itself a little heavier or lighter, and it can feel by the salt content and pressure whether the tide is rising or falling.

PASS CRITERIA FOR A FULL SOLUTION
Required: when the tide flows upstream (rising), the probe becomes lighter and rises to the fast upper water, being carried upstream; when the tide flows out, it becomes heavier and sinks to the bottom (or near it), where there is hardly any current; repeat at each tide, net movement upstream.

FAILS IF
Propeller, sail, anchor, towing; staying at one depth; rising during the outgoing tide.

KEY ELEMENTS
1. probe made light in the fast upper water
2. probe made heavy and resting at the bottom

--- LISTS ---

=== Q0556 ===
1. A weighted float to stay near the surface and follow the current.  
2. A mechanism to adjust weight for buoyancy and stability.  
3. Sensors to detect salt content and pressure for tide direction.  
4. A rudder or fin to steer against the current and maintain course.

=== Q0557 ===
1. Adjustable weight system to change buoyancy.  
2. Pressure sensors to detect tide direction.  
3. Salt content detectors to determine flow direction.  
4. Mechanism to shift weight with tidal cycles.

=== Q0558 ===
1. Adjust weight to counteract current forces.  
2. Use salt content to detect tide direction.  
3. Position probe near surface for stronger current.  
4. Release probe during upstream tide flow.

=== Q0559 ===
1. A weighted float that sinks to the riverbed when the tide is high.  
2. A lightweight frame that floats near the surface during low tide.  
3. A mechanism to adjust weight based on salt content and pressure.  
4. A system to track tide changes and adjust position accordingly.

=== Q0560 ===
1. Adjust weight to change buoyancy and depth.  
2. Use surface current during high tide for upstream travel.  
3. Sink to bottom current during low tide to slow descent.  
4. Monitor salt content and pressure to detect tide changes.

=== Q0561 ===
1. A buoyant hull to float against the current.  
2. A weighted bottom to counteract surface current effects.  
3. Salt sensors to detect tide direction and strength.  
4. A rudder for directional control in varying currents.

=== Q0562 ===
1. A buoyant hull with adjustable ballast to control weight and stability.  
2. Sensors to measure salt content and pressure for tide detection.  
3. Propeller-like wings for thrust against the current.  
4. A timer to adjust sail angle based on tide direction and strength.

=== Q0563 ===
1. Adjust weight to balance current forces.  
2. Use salt content to detect tide direction.  
3. Position probe near surface for stronger current.  
4. Release probe during upstream tide flow.

=== Q0564 ===
1. Buoyant material to float near the surface where current is strongest.  
2. Weight adjustment mechanism to balance against current forces.  
3. Tide-sensing device to detect rising or falling tides.  
4. Adjustable rudder to steer against the current's direction.

=== Q0565 ===
1. A weighted float to counteract surface current.  
2. A submerged anchor to stabilize position in deep water.  
3. A salt sensor to detect tide direction changes.  
4. A pressure sensor to measure water depth and flow.

=== Q0566 ===
1. Buoyant hull with adjustable ballast to control depth and weight.  
2. Pressure sensors to detect tide direction and strength.  
3. Surface current sensors to measure and respond to flow variations.  
4. Adjustable rudder to navigate against upstream currents.

=== Q0567 ===
1. A weighted float to balance the probe's weight in the current.  
2. A mechanism to adjust buoyancy based on salt content and pressure.  
3. A rudder to steer the probe against the current.  
4. A timer to release the probe at the correct tide phase.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0568 ===
The key mechanism involves using the difference in water density and pressure to adjust weight, allowing movement with the tide's flow. By changing weight, the device can navigate upstream against the current, leveraging the tide's varying strength and direction.

=== Q0569 ===
The key mechanism involves using a current's varying strength at different depths. By adjusting weight, the device can ride the stronger surface current upstream during high tide and sink to the slower bottom current during low tide, effectively using the tide's rhythm to move against the average current.

=== Q0570 ===
The key mechanism involves using a substance that moves with the tide's flow. By adjusting weight or density, the object can ride the current's strength, moving upstream when the tide is strong enough. This allows it to travel against the current by leveraging the tide's natural flow.


---
# U48
SOURCE TEXT
Complaint of a waiter. Why is a coffee stain never evenly brown? In the middle it is pale, and around it runs a dark border as if drawn with a pen. A physicist who was a regular guest thought about it for a year. The edge of the drop clings to the table and cannot draw back. The thin edge dries fastest. So coffee must keep flowing from the middle to the outside, and it takes every last crumb along with it.

PROBLEM
A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.

PASS CRITERIA FOR A FULL SOLUTION
Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.

FAILS IF
Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)

KEY ELEMENTS
1. fixed edge of the drop on a wettable surface
2. current caused by faster drying at the edge

--- LISTS ---

=== Q0571 ===
1. Use a thin, transparent film to spread the drop evenly.  
2. Apply a controlled electric current to align the glass particles.  
3. Heat the drop slightly to reduce surface tension and facilitate alignment.  
4. Use a high-resolution microscope to observe and guide the particle arrangement.

=== Q0572 ===
1. Place the drop on a porous surface to allow evaporation.  
2. Use a thin, flat container to guide particle alignment.  
3. Let the drop dry naturally for an hour.  
4. Gently lift the container to collect the aligned particles.

=== Q0573 ===
1. Heat the drop to evaporate water, leaving particles behind.  
2. Place the surface at an angle to allow particles to slide into a line.  
3. Use a thin, smooth material to guide particles into a narrow path.  
4. Let gravity and surface tension align particles in a straight line.

=== Q0574 ===
1. Use a fine mesh to trap the glass particles in the water drop.  
2. Apply a controlled electric field to align the particles in a line.  
3. Place the drop on a textured surface to spread the particles evenly.  
4. Use a high-resolution microscope to observe and adjust the alignment.

=== Q0575 ===
1. Place the drop on a hydrophobic surface to control evaporation.  
2. Use a narrow, flat container to guide particle alignment.  
3. Allow the drop to evaporate slowly over the hour.  
4. Ensure the surface is clean to prevent particle adhesion.

=== Q0576 ===
1. Place the drop on a surface with a slight slope to allow gravity to guide particles toward the edge.  
2. Use a thin, transparent film to create a boundary that traps particles as they move to the edge.  
3. Apply a gentle heat source to accelerate the drying process and concentrate particles at the edge.  
4. Collect the concentrated particles along the edge using a fine wire or rod to draw them into a line.

=== Q0577 ===
1. Place the drop on a surface with a slight slope to direct water flow.  
2. Use a thin, porous material to absorb and retain particles.  
3. Allow the drop to evaporate slowly under controlled heat.  
4. Collect the remaining particles from the edge of the porous material.

=== Q0578 ===
1. Place the drop on a hydrophobic surface to control evaporation.  
2. Use a thin, smooth glass rod to guide particles into a line.  
3. Allow controlled evaporation to concentrate particles together.  
4. Apply a gentle heat source to speed up drying without disturbing the line.

=== Q0579 ===
1. Place the drop on a textured surface to spread particles evenly.  
2. Use a fine brush to gently sweep particles into a straight line.  
3. Allow the water to evaporate, leaving the particles aligned on the surface.  
4. Ensure the surface is dry and clean to prevent particle dispersion.

=== Q0580 ===
1. Place the drop on a hydrophobic surface to control evaporation.  
2. Use a thin, flat glass sheet to collect particles as water dries.  
3. Allow evaporation to pull particles into a concentrated line.  
4. Ensure the sheet is slightly angled to guide particle alignment.

=== Q0581 ===
1. Use a fine mesh to collect glass particles from the water drop.  
2. Apply a controlled electric field to align the particles in a line.  
3. Employ a high-resolution microscope to observe and adjust the alignment.  
4. Freeze the drop to solidify the aligned particles into a visible line.

=== Q0582 ===
1. Place the drop on a surface with a slight slope to allow gravity-driven movement.  
2. Use a thin, transparent film to create a boundary that guides particle alignment.  
3. Apply a gentle heat source to accelerate evaporation without disturbing the particles.  
4. Allow the drop to dry slowly, letting particles migrate to the edge and form a line.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0583 ===
The coffee stain's dark edge forms because the liquid dries faster at the edges, pulling particles outward. This creates a concentration gradient, with particles accumulating at the edge due to evaporation-driven flow.

=== Q0584 ===
The coffee stain's dark edge forms because the liquid dries faster at the edges, pulling particles outward. This creates a concentration gradient, with particles accumulating at the edge. The process is driven by evaporation and surface tension, causing particles to migrate toward the drier areas.

=== Q0585 ===
The coffee stain's dark edge forms because the liquid dries faster at the edges, pulling particles outward. This creates a concentration gradient, with particles spreading along the edge as the liquid evaporates. The process relies on evaporation rate differences and particle movement in response to drying.


---
# U78
SOURCE TEXT
Market women in Yunnan. Each of them has a flat bamboo pole across her shoulder, and at each end a basket of cabbage hangs. They do not walk, they trot, in small quick steps. The pole bends and swings like a bow. I followed one with my camera. In the pictures the shoulder goes up and down as with everybody. But the baskets! They seem to float along at one height as if on a rail. With my stiff broomstick I gave up after a hundred meters.

PROBLEM
A walking robot carries a load of twenty kilograms, rigidly fastened to its back. With each step the body goes up and down five centimeters, two steps per second, and the load must be lifted and caught again each time. The peaks of force damage the leg joints. The robot must keep its gait and load. Motors to move the load and energy-absorbing dampers alone are ruled out. The way the load is attached to the body may be redesigned.

PASS CRITERIA FOR A FULL SOLUTION
Required: attach the load via an elastic suspension (flexible pole, soft springs, elastic straps) that is soft enough for the load to stay at nearly constant height while the body moves up and down, so that the peaks of force become small. The softness must be expressed in one of these ways: the suspension is called soft/very flexible and the load is said to stay nearly level while the body moves; or its own swinging is said to be slower than the step rhythm. Naming a frequency is optional. "Springs to absorb the shocks" with neither of these does not pass.

FAILS IF
Rigid attachment, only padding or hard springs; motors; reducing load or changing the gait; damper alone; springs tuned exactly to the step rhythm (resonance).

KEY ELEMENTS
1. load staying at nearly constant height
2. soft elastic suspension

--- LISTS ---

=== Q0586 ===
1. Shock-absorbing springs between the load and robot body  
2. Adjustable dampers to control vertical motion amplitude  
3. Pendulum-like load suspension with counterweights  
4. Real-time feedback system to adjust step timing and force

=== Q0587 ===
1. Flexible suspension system made of elastic polymers to absorb vertical shocks.  
2. Adjustable joint hinges allowing controlled leg movement and load alignment.  
3. Counterweight mechanism balanced with the load to reduce peak forces.  
4. Real-time feedback loop adjusting step timing to match load dynamics.

=== Q0588 ===
1. Flexible suspension system to absorb vertical motion.  
2. Elastic connectors between body and load.  
3. Damping mechanism to reduce force peaks.  
4. Adjustable step frequency to match load movement.

=== Q0589 ===
1. Elastic suspension system attached to the robot's back.  
2. Load secured with adjustable, flexible straps.  
3. Rigid frame aligned with the robot's stepping motion.  
4. Dynamic balance algorithm adjusting load position.

=== Q0590 ===
1. Elastic suspension system attached to the robot's back  
2. Counterweight mechanism balanced with the load  
3. Adjustable joint dampers to absorb vertical motion  
4. Rigid connection point for load with compliant interface

=== Q0591 ===
1. Spring-loaded suspension system to absorb vertical motion  
2. Adjustable shock absorbers to dampen force peaks  
3. Modular load attachment with pivot points for flexibility  
4. Rigid frame with dynamic balance sensors for stable gait

=== Q0592 ===
1. Rigid pole attached to the robot's back to maintain load height.  
2. Baskets suspended at a fixed distance from the body.  
3. Motion synchronized with the robot's stepping rhythm.  
4. Dampers to absorb force peaks during movement.

=== Q0593 ===
1. Elastic suspension system attached to the robot's spine.  
2. Adjustable dampers to absorb vertical motion forces.  
3. Rigid load frame with counterweights to balance movement.  
4. Mechanical linkage to transfer motion smoothly to the load.

=== Q0594 ===
1. Flexible, lightweight suspension system attached to the robot's back.  
2. Elastic energy storage mechanism to absorb and release force during steps.  
3. Adjustable damping system to control load movement with each step.  
4. Rigid, pivot-mounted load holder aligned with the robot's motion axis.

=== Q0595 ===
1. Rigid pole attached to the robot's back to support the load.  
2. Baskets suspended at a fixed distance from the body.  
3. Motion synchronized with the robot's stepping rhythm.  
4. Dampers to absorb oscillations and prevent load swing.

=== Q0596 ===
1. Rigid pole attached to the robot's back to hold the load steady.  
2. Flexible bamboo-like structure to absorb and distribute motion.  
3. Rhythmic stepping motion synchronized with load movement.  
4. Dampers to reduce force peaks on the robot's joints.

=== Q0597 ===
1. Flexible suspension system attached to the robot's back  
2. Spring-loaded joints to absorb vertical motion  
3. Counterweight mechanism to balance the load  
4. Adaptive gait adjustment algorithm for stability

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0598 ===
The key mechanism involves using a rigid pole with suspended baskets that move in sync with the body's motion, allowing the load to stay at a constant height despite body movement. This synchronization prevents the load from swinging, reducing stress on the legs.

=== Q0599 ===
The key mechanism involves using a rigid pole to maintain load height during movement. The pole's motion counteracts body movement, keeping the load stable. This works by transferring motion into a controlled, consistent rhythm, preventing the load from swinging and reducing force peaks.

=== Q0600 ===
The key mechanism involves using a rigid pole to transfer motion efficiently, allowing a load to remain stable despite body movement. The pole's flexibility and the rhythmic motion prevent the load from swinging, keeping it at a consistent height. This design minimizes stress on the legs by distributing force evenly.
