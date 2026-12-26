# 评分规则
SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.

"other": set to true only if the answer passes with a mechanism that is really different from the one in the pass criteria; otherwise false.


---
# U01
PROBLEM
Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.

PASS CRITERIA
Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.

FAILS IF
Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.

=== Q0472 (answer) ===
How it works: Drones use visual recognition to detect animals and other drones. Upon finding an animal, drones circle the target, sharing location via visual signals. New drones adjust their path to join the circling group, ensuring coverage.  
Why it works: Visual signaling allows drones to share location and target info without radio. Circling ensures all drones approach the target, enabling coordinated coverage.  
How it meets the restrictions: No radio or maps are needed. Drones rely on visual cues and pre-set rules to follow nearest drone, ensuring efficient coverage and coordination.


---
# U05
PROBLEM
A thin trickle of water, about one liter a minute, flows steadily into a tank beside an animal stable. The gutter in the stable gets clean only when 100 liters rush through it at once. This should happen again and again, by itself, day and night. Electricity, motors, valves, floats, tipping parts and people are ruled out. Only the shape of the tank and rigid pipes may be chosen.

PASS CRITERIA
Required: a siphon, that is, an outlet pipe starting near the bottom of the tank, rising to a bend at the desired full level and then descending to below the tank's bottom or outlet; when the water passes the bend the siphon starts and empties the tank in a rush; when air enters it stops, and slow filling begins again.

FAILS IF
Valves, floats, tipping buckets, electricity; a simple overflow, which passes only a trickle; a hole in the bottom that drains continuously.

=== Q0893 (answer) ===
How it works: The tank is shaped like a mountain hollow, with an outlet pipe bent at the full level. Water accumulates slowly, rising to the elbow of the bend. Once it reaches that point, the water flows rapidly, creating a surge of 100 liters. The bend forces the water to surge forward once it passes the elbow, mimicking the miner's explanation.

Why it works: The bend creates a hydraulic jump, where water transitions from a slow, shallow flow to a fast, deep flow. This surge matches the required 100 liters, repeating as water levels rise and fall.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves, ensuring compliance with the problem constraints.

=== Q0900 (answer) ===
How it works: The tank is shaped like a mountain hollow, with an outlet pipe bent at the full level. Water flows in steadily, rising until it reaches the bend. At that point, the water flows rapidly through the bend, creating a surge of 100 liters.  
Why it works: The bend acts as a natural check valve, releasing water once it reaches the full level, mimicking the miner's explanation of the mountain hollow.  
How it meets the restrictions: Only the tank shape and rigid pipes are used, avoiding electricity, motors, and other mechanisms.


---
# U07
PROBLEM
A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.

PASS CRITERIA
Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.

FAILS IF
Storing the finished mixture; batteries, flames; slow reaction without separation of the components.

=== Q0468 (answer) ===
How it works: A heat-resistant container holds the reactive chemicals. A mechanical button triggers a timer, which delays mixing until activation. Insulation retains heat, and a storage sac holds the chemicals separately until the button is pressed.  
Why it works: The timer ensures chemicals mix only when needed, preventing premature reaction. Insulation manages heat, and the storage sac prevents immediate reaction.  
How it meets the restrictions: The capsule heats quickly, once, and safely. No batteries or flames are used. The mechanical button is the only action required.


---
# U09
PROBLEM
A delicate enzyme for a medical test loses its shape within hours when it is warm and moves freely in water. The test must be kept in tropical villages for a year without refrigerators, ice or electricity. If the enzyme is simply dried, it collapses and clumps together and is useless after wetting. Harmless substances may be added to the solution before the test is packed, and it may be dissolved in clean water before use.

PASS CRITERIA
Required: add a protective sugar or similar glass-forming substance (such as trehalose) to the enzyme and dry it gently, so that the substance forms a solid glass around the molecules, which holds their shape and prevents movement and clumping; before use, water dissolves the glass and the enzyme works again. Naming a suitable protective substance added before gentle drying is enough; the word glass is not needed. Freeze-drying or other drying with machines at the factory, before the test is packed, is allowed.

FAILS IF
Cooling or electricity during transport, storage or use in the villages; drying with no protective substance; keeping it in liquid solution only.

=== Q0745 (answer) ===
How it works: Add stabilizing substances before drying the enzyme, then package it in a sealed, moisture-proof container.  
Why it works: Stabilizing substances prevent collapse when wet, and drying preserves the enzyme's structure.  
How it meets the restrictions: The dried enzyme remains stable for a year in tropical conditions, and dissolves properly in clean water at use.

=== Q0748 (answer) ===
How it works: Add stabilizing substances before packing the test to prevent clumping. Store the test in a sealed container to protect it. Rehydrate the test in clean water before use.  
Why it works: Stabilizing substances maintain the enzyme's structure when dry, preventing clumping. The sealed container protects it from moisture and heat. Rehydration in clean water restores function without damaging the enzyme.  
How it meets the restrictions: It works without refrigeration, ice, or electricity. The enzyme remains stable for a year in the sealed container and becomes functional again when rehydrated.

=== Q0751 (answer) ===
How it works: Dry the enzyme with stabilizing substances, then package in a sealed container. Dissolve in clean water before use.  
Why it works: Stabilizing substances prevent clumping and maintain structure when dry. Drying preserves the enzyme's shape.  
How it meets the restrictions: Sealed container prevents moisture, ensuring stability for a year. Enzyme is dissolved only when needed, avoiding degradation.


---
# U13
PROBLEM
A thin anchor, as long as an arm, is to dig itself upright into firm, water-covered sand on the sea floor. Its motor is weak: pushing the anchor in with steady force gets it only a hand's breadth deep, since the sand packs tightly around it and grips it. Drilling heads, water jets, pumps and hammering from above are ruled out. The anchor's housing may consist of two halves that the motor can move slightly apart and together.

PASS CRITERIA
Required: contract the housing quickly, so that the surrounding sand no longer grips it (because the sand loosens to a fluid-like mixture with inflowing water, or because a short-lived gap or loose zone arises beside the housing); move downward during or directly after the contraction, before the sand packs tightly again; then expand and repeat the cycle. Mentioning water or fluid sand is not required.

FAILS IF
Steady stronger pushing; drill, jets, pump, hammer; opening and closing slowly so that the sand packs again before the anchor moves; only expanding for hold, with no reduction of the grip of the sand while moving down.

=== Q0850 (answer) ===
How it works: The anchor's housing is moved apart rapidly, creating a low-resistance gap. The clam-like soft foot of the anchor expands into this gap, reducing sand resistance. As the housing contracts, the anchor moves deeper, using the soft foot to push sand aside.

Why it works: Rapid housing contraction creates a temporary low-resistance environment, allowing the anchor to move deeper. The soft foot adapts to the gap, minimizing sand packing and grip.

How it meets the restrictions: It uses no drilling, jets, or hammering. The housing movement is mechanical and controlled, fitting the weak motor and water-covered sand conditions.


---
# U14
PROBLEM
A lander weighing only as much as a cat stands on a tiny asteroid with almost no gravity. It is to drive a sampling needle one meter deep into firm but crumbly ground. If it presses the needle down, the lander lifts off instead. A rotating drill would make it spin. Anchors, harpoons, and rocket thrust are not possible. The needle may consist of several long parts lying next to each other.

PASS CRITERIA
Required: divide the needle lengthwise into two or more parts with backward-pointing teeth or barbs that slide against each other; one part is pulled and grips the ground, which gives the reaction force to push the other one deeper; alternate. So hardly any net push on the lander is needed.

FAILS IF
Pressing the lander down, weight, anchors, thrusters, rotating single drill; hammering without explaining the recoil; halves moving without grip.

=== Q0515 (answer) ===
How it works: A flexible needle with sliding, gripping segments alternately pushes and pulls into the ground, using rotational movement to stabilize.  
Why it works: The sliding segments grip and release in sequence, preventing lift by balancing forces. Rotation ensures stability and deep penetration.  
How it meets the restrictions: No anchors or thrusters are needed. The needle’s design avoids lift, works in low gravity, and can penetrate crumbly ground.


---
# U25
PROBLEM
A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.

PASS CRITERIA
Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.

FAILS IF
Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.

=== Q0326 (answer) ===
How it works: Small objects are embedded in the housing to mark gravity direction. Pressure-sensitive pads detect their movement as the housing tilts, recording position to determine tilt direction and angle.  
Why it works: The embedded objects settle toward gravity, and pressure pads track their movement, indicating tilt. Microscopic cell behavior is analogized to the object's response to gravity.  
How it meets the restrictions: Uses no gyroscopes, liquids, or cameras. Relies on simple pressure pads and embedded objects, fitting the walnut-sized housing and long-term durability.

=== Q0331 (answer) ===
How it works: Small objects are embedded in the housing and aligned with cardinal directions. When gravity acts, the objects roll to the side indicating lean direction and angle. Pressure-sensitive pads detect this movement and record positions.  
Why it works: The objects respond to gravity, and their movement is detected by pads, allowing direction and angle determination without complex components.  
How it meets the restrictions: Uses only simple contacts, small objects, and no gyroscopes, liquids, or cameras, fitting the walnut-sized housing and long-term durability.

=== Q0332 (answer) ===
How it works: Embed small objects in the housing to mark the direction of gravity. Record the positions of the objects to determine the tilt direction. Use pressure-sensitive pads to detect movement of the objects.  
Why it works: The objects align with gravity, and their movement indicates tilt. Pressure-sensitive pads track changes in position, revealing direction and angle.  
How it meets the restrictions: No gyroscopes, liquids, or cameras. Small objects and pads fit in a walnut-sized housing and endure long-term use.


---
# U26
PROBLEM
A long flexible robot arm hangs from a balloon and is to fasten itself to a lamp post somewhere within its reach. There is no camera and no distance sensor, and the position of the post is unknown. The only sensors are contact pads along the arm. The arm can bend toward any side at every point. Hooks, magnets and glue are ruled out, and the arm must hold on to the smooth post even in wind.

PASS CRITERIA
Required: the arm sweeps through space in circles or other systematic search movement until a pad touches the post; contact triggers bending toward the touched side; further contacts continue the bending, so that the arm winds around the post and holds. Winding or wrapping around the post is enough; the number of turns need not be stated.

FAILS IF
Camera, distance sensor, hooks, magnets, glue; grasping with no search movement; only pressing against the post.

=== Q0526 (answer) ===
How it works: The flexible arm uses touch-sensitive nodes to detect contact with the lamp post. It bends toward the post, looping motion to wrap around it multiple times. Contact feedback adjusts direction, ensuring secure grip through tension and repeated contact.  
Why it works: The looping motion and touch-sensitive nodes allow the arm to navigate toward the post without sensors. Repeated contact and tension create a secure grip, adapting to the post's position.  
How it meets the restrictions: No cameras or sensors beyond touch pads. The flexible arm bends freely, and the grip remains secure even in wind.


---
# U27
PROBLEM
A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.

PASS CRITERIA
Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).

FAILS IF
Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.

=== Q0532 (answer) ===
How it works: The device has a chamber with springy walls and a small door. A weak pump slowly removes water over half an hour, creating a vacuum. When a shrimp touches the door, it opens, allowing water and the shrimp to rush back in. The walls spring back, trapping the shrimp.

Why it works: The springy walls return to their original shape, creating a rapid water rush when the door opens. The weak pump ensures slow water removal, giving the device time to wait.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump and slow water removal comply with the half-hour requirement. The small door ensures only tiny shrimps can trigger it.


---
# U35
PROBLEM
A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.

PASS CRITERIA
Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.

FAILS IF
Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.

=== Q0709 (answer) ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the reflective surface of the sea, making the platform appear lighter and less threatening to the birds.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.

=== Q0718 (answer) ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the reflective surface of water, making the platform appear lighter and less threatening to the birds.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.


---
# U36
PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

=== Q0025 (answer) ===
How it works: Sensors transmit at one agreed moment each day.  
Why it works: This reduces collisions and ensures messages are received before the faulty device can destroy them.  
How it meets the restrictions: All sensors have exact clocks, so synchronized transmission is possible. The solution does not require removing or outshouting the device, adhering to constraints.

=== Q0026 (answer) ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batches avoid overlap.  
How it meets the restrictions: Batches respect the 3-second delay, no external interference, and use exact clocks for timing.

=== Q0030 (answer) ===
How it works: Sensors transmit at a synchronized, agreed moment each day.  
Why it works: This ensures messages are sent during a window when the faulty device is inactive, reducing collisions.  
How it meets the restrictions: All sensors have exact clocks, so synchronization is possible. The solution doesn’t require removing or fooling the device, adhering to constraints.

=== Q0033 (answer) ===
How it works: Sensors synchronize to send messages at one agreed moment each day.  
Why it works: This avoids overlap, reducing the chance the faulty device can blot out messages.  
How it meets the restrictions: All sensors have exact clocks, so synchronization is possible. The solution doesn’t require removing or outshouting the device, adhering to constraints.

=== Q0034 (answer) ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batched transmissions avoid overlap.  
How it meets the restrictions: Batch spacing ensures no overlap, no external interference, and maintains exact clock timing.


---
# U41
PROBLEM
A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.

PASS CRITERIA
Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.

FAILS IF
Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.

=== Q0581 (answer) ===
How it works: Heat a metal band until it expands, apply it around the glass's edge, then cool the glass while the metal contracts.  
Why it works: The metal band counteracts tensile stress by pressing against the glass, preventing cracks from forming. The glass is compressed where the metal is, reducing the likelihood of cracks under tension.  
How it meets the restrictions: No thickness increase, no film, and no chemical change. The metal band is applied to the edge, using available furnaces.


---
# U44
PROBLEM
Seed trays in a remote mountain hut must be kept at 33 degrees for seven weeks, with a deviation of at most one or two degrees, although the weather changes. There is no electricity, no fuel, no fire, and no hot spring. Huge amounts of damp leaves and grass lie around the hut, as well as sand. A gardener is there all day, has a thermometer and a shovel, and nothing else to do.

PASS CRITERIA
Required: make a large heap of damp rotting leaves/grass, whose decay gives off heat, with the trays in or on it; check the temperature regularly; when too warm, open/remove cover or let air/heat out; when too cold, add cover (sand) or fresh material.

FAILS IF
Fire, electricity, fuel; heap without control of temperature; insulation only without source of heat.

=== Q0160 (answer) ===
How it works: The gardener builds a large sand heap using damp leaves and grass, insulating the seed trays. Daily, he scrapes and piles sand to regulate temperature, monitoring with a thermometer.  
Why it works: The sand heap acts as an insulator, retaining warmth from the leaves and grass. Scraping and piling sand adjusts temperature, while the thermometer ensures stability.  
How it meets the restrictions: No electricity or fuel is used. Sand, leaves, and grass are available. The gardener has tools and can monitor temperature without external resources.

=== Q0164 (answer) ===
How it works: The gardener builds a sand and leaf heap using available materials, insulating the seed trays with organic matter. He regularly adjusts the heap to maintain temperature, using a thermometer to monitor stability.  
Why it works: The heap retains heat from decomposing organic matter, providing a stable environment. Regular adjustments and monitoring ensure temperature stays within the required range.  
How it meets the restrictions: No electricity or fuel is used. The solution relies on natural materials and manual labor, fitting the remote setting with limited resources.

=== Q0165 (answer) ===
How it works: The gardener builds a large sand heap using available sand and damp leaves, insulating the seed trays. Daily, he scrapes and piles sand to regulate temperature, and checks with a thermometer to ensure it stays around 33°C.  
Why it works: The sand heap acts as an insulator, retaining heat from the damp leaves and grass. Scraping and piling sand adjusts the temperature, while the thermometer ensures stability.  
How it meets the restrictions: No electricity or fuel is used. Sand and leaves are available. The gardener’s tools and thermometer comply with the constraints.


---
# U55
PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

=== Q0282 (answer) ===
How it works: The camera uses multiple light-sensitive layers behind the lens, each capturing a slightly blurred image. The blur intensity varies with distance, with closer objects more blurred.  
Why it works: Closer insects produce more blur in the layers, allowing the camera to determine distance based on blur level.  
How it meets the restrictions: No movement of the camera or insect, no external sensors, and multiple layers replace a single lens.


---
# U60
PROBLEM
Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.

PASS CRITERIA
Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)

FAILS IF
Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.

=== Q0498 (answer) ===
How it works: Divide the passage into left and right lanes using mechanical barriers. Loaded robots stay in the middle lane, while empty robots use the left and right lanes.  
Why it works: Loaded robots, being heavy and slow, stay in the center where they can avoid collisions. Empty robots, being nimble, navigate the side lanes without blocking.  
How it meets the restrictions: No control center, signals, or markings. Robots only perceive directly in front of them, and barriers enforce lane separation.


---
# U67
PROBLEM
An air duct leads to a clean room. Dust of all sizes should stick to its walls and not come loose again. A sticky coating works well, but after two weeks it is covered with dust, and nothing more sticks. The duct may not be opened, and filter mats, which would hinder the air, water sprays and electric fields are ruled out. A thick, sticky, harmless liquid and small quiet drives inside the wall are available.

PASS CRITERIA
Required: the sticky layer on the walls is kept moving slowly (by belt, small brushes, gravity/drives) and carries the caught dust away to a collecting point outside the airflow; fresh sticky liquid is constantly supplied at the other end, so the surface always stays sticky.

FAILS IF
Fixed coating, replaced by hand; filter mat; water spray; electric field; moving without removal of the dust or without fresh sticky surface.

=== Q0760 (answer) ===
How it works: A sticky liquid is continuously supplied to the duct walls, coating them and trapping dust. Small drives inside the wall move the liquid layer, ensuring it remains fresh and sticky. Dust is carried to a collecting point by airflow and stays adhered to the sticky surface.

Why it works: The sticky liquid adheres dust effectively, and continuous renewal prevents dust from settling. The movement of the liquid layer keeps it active, maintaining its stickiness and trapping dust.

How it meets the restrictions: No duct opening is needed, no filters or sprays are used, and the solution uses available resources without hindering airflow.


---
# U69
PROBLEM
A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.

PASS CRITERIA
Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.

FAILS IF
Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.

=== Q0275 (answer) ===
How it works: Apply a thin layer of slime under the foot to create a flexible adhesive. Move the foot in a rippling motion to distribute the slime evenly. Use gentle pressure to keep the slime in place while advancing.  
Why it works: The slime transitions between a jelly-like state for traction and an oil-like state for movement, allowing the foot to grip and slide as needed.  
How it meets the restrictions: It uses a harmless substance, avoids lifting the foot, and doesn’t use suction, magnets, or claws.


---
# U73
PROBLEM
Every winter snow collects on a steep slope above a road. After weeks without an event, a huge avalanche comes down at an unpredictable moment and buries everything. Barriers, tunnels and moving the road are too expensive, and snow cannot be carried away. The road can be closed for an hour at any time. The slope is within sight of a safe place from which small explosive charges can be used.

PASS CRITERIA
Required: regularly/early trigger small avalanches on purpose, after each notable snowfall and before much snow has collected, with charges from the safe place; the road is closed beforehand and then opened again; thus a large amount never builds up.

FAILS IF
Barriers, tunnel, moving the road; only warning or waiting; a single blast after a huge amount has already collected as the regular procedure.

=== Q0611 (answer) ===
How it works: Explosive charges are placed on the slope to trigger controlled avalanches. A safe observation point allows detonation when snow accumulation reaches a critical level. Detonations occur based on snow patterns, with the road closed for one hour afterward.  
Why it works: Controlled avalanches prevent unexpected, destructive ones by managing snow release predictably. The road closure ensures safety during detonation.  
How it meets the restrictions: Explosives are used sparingly, road closure is brief, and the solution is cost-effective compared to barriers or removal.
