# Blind grading, part 1 of 4

GRADING RULE
Each LIST names up to four elements of an engineering solution to the problem. Judge two things separately.
(a) "parts": the numbers of the KEY ELEMENTS that the list contains. An element counts if the list states it in any words, or if it follows directly from what is written. A vague phrase that would fit many different solutions ("efficient mechanism", "adaptive control") does not count. A line that only repeats the problem does not count. Several lines together may state one key element.
(b) "feasible": true if a competent engineer who builds a solution around exactly these elements, adding only routine detail, would reach the goal within all restrictions. This does not have to be the reference route: a different route counts when it really works. False if the decisive idea is missing and the engineer would have to supply it, or if a named element breaks a restriction or contradicts the goal.
Each STATEMENT describes the mechanism of the SOURCE TEXT in general terms. "right": true if it correctly states what is done in the source and why that works, clearly enough to carry over; general wording is fine. False if the decisive step is missing, wrong or contradictory, or if it describes something other than the mechanism in the source text.


---
# U64
SOURCE TEXT
Hold a page in front of you and shake it quickly from side to side: it blurs. Now hold the page still and shake your head just as quickly. You can read! How can that be? Your eyes are the same. But behind the ear there are three tiny rings filled with liquid, which notice every turn of the head. Their wire to the eye muscles is the shortest one in the body, just three cells long. The eye turns back before you have seen anything.

PROBLEM
A camera on a jolting off-road vehicle is mounted on a fast motorized joint and should keep pointing steadily at a distant target. At present, a program detects in the picture that the target has slipped and then turns the camera back. This takes a tenth of a second, but the jolts last only a twentieth. So the correction always comes too late. A faster computer and mechanical damping are ruled out. Small, cheap additional sensors may be mounted on the vehicle or camera.

PASS CRITERIA FOR A FULL SOLUTION
Required: a sensor for rotation/movement (gyroscope or similar) measures the jolt directly; its signal goes straight to the joint, which turns the camera in the opposite direction by the same amount, without waiting for the image; the picture may be used for slow fine correction (optional).

FAILS IF
Faster image processing, damping; correction from the image alone; digital image stabilization afterward only.

KEY ELEMENTS
1. without waiting for the image evaluation
2. direct connection from the sensor to the motor
3. rotation sensor on the camera or vehicle
4. joint turning opposite to the jolt

--- LISTS ---

=== Q0001 ===
1. Sensors to detect motion and orientation changes on the vehicle.  
2. Microprocessor to process sensor data and adjust camera angle.  
3. Damping mechanism to slow down camera movement during jolts.  
4. Feedback loop to continuously adjust camera direction in real time.

=== Q0002 ===
1. Sensors to detect motion and orientation changes on the vehicle.  
2. Real-time processing to adjust camera direction before blur occurs.  
3. Mechanical dampers to reduce the impact of jolts on the camera.  
4. Mounting sensors close to the camera for rapid response and accuracy.

=== Q0003 ===
1. Sensors to detect motion and orientation changes on the vehicle.  
2. Microprocessors to process sensor data and calculate corrections.  
3. Actuators to adjust the camera's position in real time.  
4. Damping mechanisms to reduce the vehicle's jolts and vibrations.

=== Q0004 ===
1. Real-time motion tracking system using inertial measurement units  
2. Predictive algorithm to anticipate vehicle jolts before they occur  
3. Feedback loop to adjust camera orientation preemptively  
4. Damping mechanism to reduce camera oscillation during jolts

=== Q0005 ===
1. Sensors on the vehicle to detect motion and orientation.  
2. Real-time processing unit to analyze sensor data.  
3. Actuators to adjust the camera's position rapidly.  
4. Mechanical dampers to reduce vibration impact.

=== Q0006 ===
1. Sensors detect head movement in real time.  
2. Liquid-filled chambers respond to motion quickly.  
3. Short wires transmit signals to eye muscles rapidly.  
4. Eyes adjust before motion is fully felt.

=== Q0007 ===
1. Gyroscopic stabilizers attached to the camera mount.  
2. Real-time motion sensors on the vehicle frame.  
3. Feedback loop linking sensors to camera adjustments.  
4. Preemptive compensation algorithm based on sensor data.

=== Q0008 ===
1. Sensors detect vehicle motion and jolts in real time.  
2. Feedback system adjusts camera angle instantly.  
3. Damping mechanism reduces shaking before it affects the image.  
4. Microprocessors process data and send correction signals quickly.

=== Q0009 ===
1. Sensors detect head movement before it is felt.  
2. Feedback system adjusts camera direction instantly.  
3. Mechanical dampers reduce vibration impact.  
4. Camera mount allows rapid realignment.

=== Q0010 ===
1. Real-time motion tracking system using inertial measurement units  
2. Predictive algorithm forecasting vehicle jolts before they occur  
3. Preemptive camera adjustment mechanism triggered by predictions  
4. Feedback loop integrating sensor data and correction actions

=== Q0011 ===
1. Real-time motion sensors to track vehicle jolts and target movement.  
2. Predictive algorithms to anticipate target displacement before it occurs.  
3. Adjustable camera mounts with rapid response to sensor inputs.  
4. Feedback loops to continuously refine camera alignment adjustments.

=== Q0012 ===
1. Gyroscopic stabilizers attached to the camera mount.  
2. Real-time motion sensors on the vehicle frame.  
3. Feedback loop linking sensors to camera adjustments.  
4. Preemptive adjustment algorithm based on sensor data.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0013 ===
The key mechanism involves using a fast-responding system that anticipates movement before it is perceived. By detecting motion early and adjusting before the blur occurs, the system can correct the camera's orientation in time, preventing the target from appearing out of place.

=== Q0014 ===
The key mechanism involves using a quick, natural response to movement to counteract jolts before they cause instability. By detecting motion early and adjusting before the disturbance is felt, the system can stabilize the camera more effectively.

=== Q0015 ===
The key mechanism involves using a quick, natural response to movement to correct orientation before the movement is noticed. This works because the body's inner ear detects motion early, allowing a faster, more effective correction than conscious reaction.


---
# U28
SOURCE TEXT
Harvest superstition. Never put an ear of wild wheat in your sleeve, my aunt warned us, for it will crawl. She was right. Each grain carries two long bristles. In the damp night they stand close together, in the dry day they spread apart, and at night again together, like legs that swim. And if you stroke them, they are smooth in one direction and rough as a cat's tongue in the other. So a grain on the field can only go one way: into the ground.

PROBLEM
Thin measuring sticks are dropped on dry, loose soil and lie on it or stand in small cracks. In the course of weeks, each should work its way a few centimeters down into the ground. It may contain no motor, battery, or electronics, and nobody can press it in. The only thing that changes at the site is the air: the nights are damp, the days are dry. The sticks can be made of any material with any surface.

PASS CRITERIA FOR A FULL SOLUTION
Required: parts that change shape (bend, spread, lengthen) as humidity changes, driven by day and night; barbs or slanted hairs which let the stick slide downward but not back; so each daily cycle pushes it a little deeper.

FAILS IF
Motor, battery, pressing from outside, weight alone; movement to and fro with no one-way grip; barbs with no source of movement.

KEY ELEMENTS
1. barbs that allow sliding only downward
2. parts that bend when humidity changes

--- LISTS ---

=== Q0016 ===
1. Moisture-sensitive material for the sticks' base.  
2. Embedded bristles to mimic wild wheat's movement.  
3. Daily drying and nightly wetting cycle setup.  
4. Rule to avoid touching the sticks' surfaces.

=== Q0017 ===
1. Sticks made of moisture-sensitive material  
2. Material expands in dry conditions, contracts at night  
3. Sticks are placed in soil with consistent moisture cycles  
4. Natural humidity changes drive gradual downward movement

=== Q0018 ===
1. Sticks made of moisture-sensitive material  
2. Soil with consistent dry and damp cycles  
3. Sticks placed in small cracks in the soil  
4. Natural temperature changes drive downward movement

=== Q0019 ===
1. Use hydrophilic material that absorbs moisture at night.  
2. Design sticks with a tapered shape to facilitate sinking.  
3. Place sticks in areas with consistent damp and dry cycles.  
4. Ensure sticks are lightweight and flexible for easy insertion.

=== Q0020 ===
1. Use hydrophilic material that absorbs moisture at night.  
2. Embed sticks in shallow trenches to start sinking.  
3. Apply a dry layer during day to trigger bristle movement.  
4. Repeat moisture and dryness cycles over weeks.

=== Q0021 ===
1. Sticks with bristle-like surface patterns  
2. Material that absorbs moisture at night  
3. Design to release moisture during the day  
4. Rule to avoid disturbing the sticks during dry periods

=== Q0022 ===
1. Bristled surface on measuring sticks to enable movement through soil.  
2. Moisture-absorbing material to create damp nights for movement.  
3. Dry periods to allow bristles to spread and push sticks downward.  
4. Placement in loose soil to ensure sticks can move freely into cracks.

=== Q0023 ===
1. Sticks with bristle-like surface patterns  
2. Material that absorbs moisture at night  
3. Mechanism to release stored energy during dry days  
4. Rule to avoid disturbing the sticks during wet periods

=== Q0024 ===
1. Measuring sticks embedded in soil with pointed bases to anchor them deeply.  
2. Daily watering to maintain soil moisture for stick penetration.  
3. Soil loosening before insertion to facilitate stick movement.  
4. Regular monitoring to track depth progression over time.

=== Q0025 ===
1. Use hydrophilic material that absorbs moisture at night.  
2. Design surface texture to enhance water retention in damp nights.  
3. Create dry surface to allow bristles to spread apart during day.  
4. Ensure consistent moisture cycle through natural temperature changes.

=== Q0026 ===
1. Sticks made of lightweight, durable material with porous surface  
2. Arrangement in straight lines spaced evenly across the soil area  
3. Daily exposure to dry air during day and damp air at night  
4. Natural soil expansion and contraction driven by moisture cycles

=== Q0027 ===
1. Measuring sticks with grooves to grip loose soil.  
2. Daily watering to keep soil moist and loose.  
3. Sticks planted at regular intervals along a path.  
4. Monitoring soil moisture to adjust watering schedule.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0028 ===
The key mechanism involves a material that moves in response to moisture and dryness. When damp, it contracts; when dry, it expands. This cycle causes the material to shift downward over time, driven by environmental changes.

=== Q0029 ===
The key mechanism involves a material that moves in response to moisture and dryness. When damp, it contracts; when dry, it expands. This cycle causes the material to shift downward over time, driven by environmental changes in humidity.

=== Q0030 ===
The key mechanism involves a natural movement driven by environmental changes. Objects with bristly surfaces move downward in response to moisture and dryness cycles, using their own structure to navigate through soil over time.


---
# U50
SOURCE TEXT
The ghost in the pipes. Each time Father shut the tap in the washhouse with a jerk, it banged in the wall so that the plaster fell. The plumber laughed. "The water in the long pipe is in full run, like a heavy train. You slam the door in front of its nose, and where should it go? For a blink of an eye it pushes ten times as hard as before." Once it even squirted out of a crack up at the ceiling, although the tank stood no higher than the table.

PROBLEM
A stream with plenty of water falls two meters on its way past a farm. The farm lies twenty meters above the stream and needs a small part of that water. Electricity, fuel, animals, water wheels and people at work are ruled out. Pipes, simple valves which open or close by the flow of water, and a sturdy closed vessel are available. A pipe laid directly from the stream to the farm naturally stays empty.

PASS CRITERIA FOR A FULL SOLUTION
Required: let water run fast down a sloping pipe; a valve closes suddenly (by the flow itself), the moving water produces a short pressure surge; the surge pushes a small part through a one-way valve into the vessel/riser pipe up to the farm; then the first valve opens again and the cycle repeats; the greater part of the water flows away.

FAILS IF
Pump with motor, water wheel, people; siphon or pipe claimed to lift water above the source without a surge; one-time surge with no one-way valve or repetition.

KEY ELEMENTS
1. small part of the water driven through a one-way valve to the farm
2. pressure surge
3. fast flow in the sloping drive pipe
4. valve that closes suddenly through the flow

--- LISTS ---

=== Q0031 ===
1. A vessel filled with water to create pressure.  
2. A pipe leading from the vessel to the farm.  
3. A valve to release water when pressure builds.  
4. A sloped path to allow water to flow naturally.

=== Q0032 ===
1. Build a water tank at the stream's elevation to store the falling water.  
2. Install a valve to control the flow of water from the tank to the farm.  
3. Construct a pipe to transport water from the tank to the farm's needs.  
4. Use a pressure system to maintain water flow through the pipe to the farm.

=== Q0033 ===
1. Build a water tank at the stream's height to store the falling water.  
2. Install a valve to control the flow of water from the tank to the farm.  
3. Construct a pipe to transport water from the tank to the farm.  
4. Use a pressure system to deliver water efficiently to the farm.

=== Q0034 ===
1. A siphon tube to draw water from the stream to the farm.  
2. A reservoir to hold water above the farm level.  
3. Valves to control the siphon’s start and stop.  
4. A closed container to maintain pressure and flow.

=== Q0035 ===
1. A pipe runs from the stream to the farm, staying empty until water flows.  
2. A valve closes suddenly to build pressure in the pipe.  
3. The pressure pushes water upward against gravity through the pipe.  
4. Water exits the pipe at the farm, providing the needed supply.

=== Q0036 ===
1. Build a water tank at the stream's height to store the falling water.  
2. Install a valve to control the flow of water from the tank to the farm.  
3. Construct a pipe to transport water from the tank to the farm's need.  
4. Use a pressure system to deliver water efficiently through the pipe.

=== Q0037 ===
1. A large, sturdy vessel to collect and hold water.  
2. A pipe to channel water from the stream to the vessel.  
3. Valves to control the flow of water into and out of the vessel.  
4. A slope or incline to allow water to flow naturally into the vessel.

=== Q0038 ===
1. A siphon tube to channel water from the stream to the farm.  
2. A reservoir to store water when the siphon is active.  
3. Valves to control the siphon's start and stop.  
4. A check valve to prevent backflow when the siphon stops.

=== Q0039 ===
1. Valve closes abruptly to stop water flow.  
2. Sudden stop creates pressure surge in pipe.  
3. Pressurized water forces itself upward.  
4. Closed vessel captures and directs the water.

=== Q0040 ===
1. Valve closes suddenly to stop water flow.  
2. Pressurized water pushes against the wall.  
3. Pressure forces water through a crack into a vessel.  
4. Vessel collects water for the farm's use.

=== Q0041 ===
1. A pipe runs from the stream to the farm's height.  
2. A valve opens when water pressure builds up.  
3. The valve closes when water flow decreases.  
4. Water flows upward through the pipe to the farm.

=== Q0042 ===
1. A pipe from the stream to the farm's elevation.  
2. A valve to control water flow into the farm.  
3. A closed vessel to store water at the farm.  
4. A mechanism to release stored water when needed.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0043 ===
The key mechanism involves using the motion of a flowing liquid to create pressure changes. When a valve is closed, the moving water stops abruptly, creating a sudden pressure increase that forces water upward. This works because the kinetic energy of the flowing water is converted into pressure, allowing water to be pushed against gravity into a higher location.

=== Q0044 ===
The key mechanism involves using water flow to create pressure. When water is stopped suddenly, it builds pressure, pushing water through a pipe. This pressure forces water to move against gravity, allowing water to be lifted and directed to the farm.

=== Q0045 ===
The key mechanism involves using the motion of a flowing fluid to create pressure changes. When a valve is closed, the fluid's momentum pushes against the wall, creating a sudden surge of pressure that can force water through a crack or into a vessel. This works because the fluid's kinetic energy is converted into pressure, allowing water to be directed against resistance.


---
# U68
SOURCE TEXT
What the cook found. While drawing the goose she cut open a muscle as big as a fist, and something grated on the knife. Pebbles, a whole handful, polished like the ones from a brook. "Poor thing, it ate stones." "Not poor at all," said the farmer. "It has no teeth. It looks for them on the path. If I keep geese on boards with nothing but corn, they get thin, and the corn comes out whole."

PROBLEM
Hard dried grains must be ground to fine flour in a closed, soft rubber container, which can only be squeezed and kneaded from outside by two weak motors. Blades, rollers, millstones and any firmly installed hard parts would damage the rubber or need bearings and are not permitted. The kneading alone only pushes the grains around. Loose things may be put in, provided they can be separated from the flour easily afterward.

PASS CRITERIA FOR A FULL SOLUTION
Required: put loose hard bodies (pebbles, steel or ceramic balls) together with the grains in the container; the kneading makes them rub and press against each other, crushing the grains between them; then separate them from the flour by sieving (separation may be mentioned briefly).

FAILS IF
Blades, rollers, millstones, fixed hard parts; stronger kneading only; soaking the grains so there is no flour.

KEY ELEMENTS
1. loose hard balls among the grains

--- LISTS ---

=== Q0046 ===
1. Use a soft rubber container with a sealed lid.  
2. Install two weak motors for external squeezing and kneading.  
3. Place grains in a mesh sieve to separate flour from loose particles.  
4. Ensure all grinding components are soft to prevent damage to the rubber.

=== Q0047 ===
1. Soft rubber container to hold grains without damage.  
2. Two weak motors to squeeze and knead the container.  
3. Loose grains that can be separated from flour easily.  
4. Closed system to prevent flour from escaping during processing.

=== Q0048 ===
1. Rubber container with sealed lid for containment  
2. Two weak motors for external squeezing and kneading  
3. Sieve or separator to remove loose particles  
4. Soft, non-abrasive grinding surface inside container

=== Q0049 ===
1. Rubber container with tight seal for enclosed grinding  
2. Two weak motors for external squeezing and kneading  
3. Sieve to separate loose particles from fine flour  
4. Soft, non-abrasive surface for grain contact during processing

=== Q0050 ===
1. Rubber container with soft, flexible walls  
2. Two weak motors for external squeezing and kneading  
3. Sieve to separate loose materials from flour  
4. Adjustable grinding chamber with movable parts

=== Q0051 ===
1. Soft rubber container to protect against damage.  
2. Two weak motors to apply external squeezing force.  
3. Loose grains that can be separated from flour.  
4. No hard parts to prevent container damage.

=== Q0052 ===
1. Soft rubber container to hold and protect the grains.  
2. Two weak motors to squeeze and knead the container.  
3. Loose grains that can be separated from flour afterward.  
4. No hard parts to prevent damage to the rubber container.

=== Q0053 ===
1. Rubber container with soft, non-abrasive walls  
2. Two weak motors for external squeezing and kneading  
3. Sieve or separator to remove loose materials  
4. Adjustable grinding surface to prevent damage

=== Q0054 ===
1. Soft rubber container with no hard parts  
2. Two weak motors for external squeezing  
3. Grains separated from flour after processing  
4. Mechanism to prevent damage from hard objects

=== Q0055 ===
1. Soft rubber container for holding grains and flour  
2. Two weak motors for external squeezing and kneading  
3. Sieve to separate loose materials from fine flour  
4. Adjustable partition to control grain flow and mixing

=== Q0056 ===
1. Use a rubber container with soft, flexible walls.  
2. Insert grains into the container with a narrow opening.  
3. Squeeze and knead the container manually or with weak motors.  
4. Separate loose particles from flour after processing.

=== Q0057 ===
1. Rubber container with tight seal for closed grinding process  
2. Two weak motors for external squeezing and kneading  
3. Soft, flexible interior surface to prevent damage  
4. Sieve or separator to remove loose particles after grinding

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0058 ===
The process involves gently moving ingredients in a flexible container to separate and soften them without damaging it. This works because soft, flexible materials can be manipulated without requiring hard parts, ensuring the container remains intact and functional.

=== Q0059 ===
The mechanism involves using gentle, external force to move materials without damaging the container. This works because soft, flexible containers can withstand mild pressure, allowing for effective processing without requiring hard parts that could harm the container.

=== Q0060 ===
The mechanism involves using gentle, external force to move materials without damaging the container. This works because soft, flexible containers can withstand mild pressure, allowing for safe, non-destructive processing of loose materials.


---
# U36
SOURCE TEXT
Summer of the seventeenth year. Nothing for sixteen years, and then, within a few evenings, they come out of the ground by the million. Birds, squirrels, dogs, everything eats cicadas. After two days the birds sit on the branches and do not even turn their heads. A cicada that comes too early or late is caught for certain. But in the great mass, each hardly has anything to fear, for a stomach can only take so much.

PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA FOR A FULL SOLUTION
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

KEY ELEMENTS
1. one agreed moment of sending

--- LISTS ---

=== Q0061 ===
1. Use synchronized clocks to align sensor transmission times.  
2. Implement redundant transmission channels for parallel sending.  
3. Introduce delay buffers to store messages temporarily.  
4. Schedule transmissions to avoid the faulty device's active window.

=== Q0062 ===
1. Sensors transmit messages at fixed intervals to avoid overlap.  
2. Receiver uses multiple channels to process messages simultaneously.  
3. Faulty device is isolated in a separate channel to limit damage.  
4. Delayed destruction sequence is tracked to skip affected messages.

=== Q0063 ===
1. Use a buffer system to store incoming messages temporarily.  
2. Implement time-synchronized transmission intervals for sensors.  
3. Deploy redundant receivers to increase message capture reliability.  
4. Schedule sensor transmissions to avoid overlapping with the faulty device's active period.

=== Q0064 ===
1. Use time-synchronized sensors to transmit messages in fixed intervals.  
2. Implement a redundant receiver array to handle overlapping signals.  
3. Schedule transmissions to avoid overlap with the faulty device's active period.  
4. Apply error-correcting codes to reconstruct lost messages at the receiver.

=== Q0065 ===
1. Sensor nodes transmit messages at fixed intervals.  
2. Receiver uses multiple parallel channels to process messages.  
3. Faulty device is isolated and disabled after three seconds.  
4. Messages are repeated periodically to ensure delivery.

=== Q0066 ===
1. Use synchronized clocks to align sensor transmission times.  
2. Implement redundant transmission channels for message delivery.  
3. Schedule sensor transmissions to avoid the faulty device's active window.  
4. Deploy multiple receivers to distribute message handling across devices.

=== Q0067 ===
1. Use a redundant receiver array to capture multiple messages simultaneously.  
2. Implement time-synchronized transmission intervals for sensors.  
3. Deploy error-correcting codes to reconstruct lost messages.  
4. Schedule sensor transmissions to avoid overlapping with the faulty device.

=== Q0068 ===
1. Use a buffer system to store incoming messages temporarily.  
2. Implement time-synchronized transmission intervals for sensors.  
3. Deploy redundant receivers to increase message capture chances.  
4. Schedule messages to avoid overlapping with the faulty device's active period.

=== Q0069 ===
1. Synchronize all sensor clocks to a central time source.  
2. Schedule transmissions in fixed intervals avoiding the 3-second window.  
3. Use multiple receivers to distribute message handling across channels.  
4. Implement a backup transmission system for critical messages.

=== Q0070 ===
1. Use synchronized timers to coordinate sensor transmission times.  
2. Implement redundant receivers to increase message capture reliability.  
3. Assign unique frequency channels to each sensor for parallel transmission.  
4. Introduce a delay mechanism to prevent consecutive message collisions.

=== Q0071 ===
1. Use a buffer system to store incoming messages temporarily.  
2. Implement time-synchronized transmission intervals for sensors.  
3. Deploy redundant receivers to increase message capture chances.  
4. Schedule messages to avoid overlapping with the faulty device's active window.

=== Q0072 ===
1. Synchronize all sensors to transmit at fixed intervals.  
2. Use a buffer to store incoming messages temporarily.  
3. Implement a delay mechanism between message destructions.  
4. Distribute messages across multiple channels for parallel processing.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0073 ===
A system where a single device destroys messages sequentially, with a delay between each destruction. This works because the device's limited processing speed ensures messages are not all destroyed at once, allowing some to reach the receiver despite the high loss rate.

=== Q0074 ===
A system where a single device destroys messages sequentially, with a delay between each destruction. This works because the device cannot process multiple messages at once, leading to message loss when transmissions occur frequently.

=== Q0075 ===
A system where a single device destroys messages sequentially, with a delay between each destruction. This works because the device's limited processing speed and fixed delay create a pattern that allows some messages to survive, even if many are lost.


---
# U38
SOURCE TEXT
X-rays from the sports doctor. Left arm, right arm, same person, a tennis player for twenty years: the bone of the playing arm is a third thicker. Next picture, an astronaut after six months: the heel bone has become thin like lace. Nobody gives orders. In the bone there are little builders and little eaters, always at work. Where it is bent often, the builders win. Where nothing happens, the eaters clear away. So the bone looks as its life was.

PROBLEM
A light bridge of metal bars stands in a remote valley. How it will be used is unknown, and traffic changes over the years. It should have as little material as possible, yet be strong where it is needed. A small robot lives permanently on the bridge. It can rework the bars in any way, but only a few grams of metal a day, and it may carry simple measuring instruments for the bar on which it stands. It has no plan of the bridge, no computer model and no contact with engineers.

PASS CRITERIA FOR A FULL SOLUTION
Required: the robot goes around and measures strain at each bar under real use; where strain is high, it adds material; where strain stays low, it removes material; it keeps doing this permanently, so the structure adapts to changing traffic, by local rule only. Optional: minimum thickness.

FAILS IF
Central plan, model or engineer; one-time reinforcement; the same thickness everywhere; only adding without removing.

KEY ELEMENTS
1. filing off metal where strain stays low
2. high measured strain
3. applying metal

--- LISTS ---

=== Q0076 ===
1. Robot continuously monitors bar thickness and stress points.  
2. Bars are designed with varying thickness at different sections.  
3. Robot adjusts bar thickness by adding or removing metal as needed.  
4. Bridge structure allows for easy access to all bars for maintenance.

=== Q0077 ===
1. Robot uses sensors to detect stress on each bar.  
2. Bars are made of lightweight, high-strength alloy.  
3. Robot reinforces stressed areas with small metal additions.  
4. Bridge structure allows for easy reshaping of individual bars.

=== Q0078 ===
1. Metal bars arranged to reinforce high-traffic areas.  
2. Robot that reshapes bars using minimal metal daily.  
3. Sensors to detect stress and wear on the bridge.  
4. Rules guiding the robot to add material where needed.

=== Q0079 ===
1. Robot adjusts bars daily to maintain strength where needed.  
2. Bars are made of lightweight, high-strength metal alloy.  
3. Robot uses simple tools to measure and modify bar thickness.  
4. Bridge design allows for easy reconfiguration of bar sections.

=== Q0080 ===
1. Sensors to measure stress and vibration in the bars.  
2. Replacement of worn bars with lighter, stronger alloys.  
3. Regular inspection of critical joints for corrosion.  
4. Adjustment of bar spacing based on load measurements.

=== Q0081 ===
1. Metal bars with varying thickness based on usage.  
2. Robot that adjusts bar thickness daily.  
3. Sensors to measure stress on each bar.  
4. Rule to reinforce high-stress areas only.

=== Q0082 ===
1. Robot continuously monitors bar thickness and stress points.  
2. Bars adjust thickness locally based on real-time measurements.  
3. Metal is recycled from less stressed areas to reinforce needed spots.  
4. Bridge structure adapts over time to changing traffic patterns.

=== Q0083 ===
1. Sensors to measure stress and strain on each bar daily.  
2. Replacement of weakened bars with lighter, stronger alloys.  
3. Regular inspection of critical joints for wear and corrosion.  
4. Rotation of bars to distribute stress evenly over time.

=== Q0084 ===
1. Metal bars with variable thickness in high-stress areas  
2. Robot that reshapes bars using minimal metal daily  
3. Sensors to detect stress and wear on bridge bars  
4. System that redistributes material based on real-time data

=== Q0085 ===
1. Robot reshapes bars daily to adjust thickness where stress is highest.  
2. Bars are made of lightweight, high-strength alloy for minimal material.  
3. Bridge structure allows for modular, removable sections for rework.  
4. Robot uses embedded sensors to measure stress and guide reshaping.

=== Q0086 ===
1. Sensors to measure stress and vibration in the bars.  
2. Replacement bars made from lightweight, high-strength alloy.  
3. Routine inspection schedule based on sensor data.  
4. Rule to replace damaged sections immediately after detection.

=== Q0087 ===
1. Robot adjusts metal bars daily to reinforce high-use areas.  
2. Bars are arranged to distribute weight evenly and minimize stress.  
3. Thin, lightweight metal used for all structural components.  
4. Robot uses simple tools to measure and modify bar thickness on-site.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0088 ===
The key mechanism is that structures adapt over time based on use: frequently used parts strengthen, while unused parts weaken. This natural adaptation ensures strength where needed and minimizes material use.

=== Q0089 ===
The key mechanism is that structures adapt by reinforcing areas of high use and reducing material where there is little stress, allowing them to be strong where needed with minimal material. This works because active areas grow stronger, while inactive areas degrade, mirroring natural bone remodeling.

=== Q0090 ===
The key mechanism is that structures adapt by reinforcing areas of stress and reducing material where there is little use, ensuring strength where needed and minimal material overall. This natural adaptation ensures efficiency and resilience.


---
# U79
SOURCE TEXT
The lizard that drinks with its feet. It stands in a puddle, does not lower its head, and after a while it begins to chew. We dripped blue dye beside its toes. A fine blue net crept up the legs, over the back, against gravity, to the corners of the mouth. Between the scales there are narrow grooves, open only by a slit, all joined together. No muscle takes part in it. Even the shed skin, dead and dry, does the same thing.

PROBLEM
In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.

PASS CRITERIA FOR A FULL SOLUTION
Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.

FAILS IF
Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.

KEY ELEMENTS
1. connected network from everywhere on the panel
2. fine wettable channels that draw in liquid

--- LISTS ---

=== Q0091 ===
1. Narrow, connected channels along the panel surface  
2. Water-repellent material with hydrophilic grooves  
3. Capillary action draws fluid through the channels  
4. Gravity-assisted movement along the panel's slope

=== Q0092 ===
1. Hydrophobic grooves patterned to guide water flow.  
2. Capillary action channels beneath the panel surface.  
3. Microstructured texture to control drop movement.  
4. Gravity-assisted alignment via controlled surface tension.

=== Q0093 ===
1. Gravity-induced capillary channels etched into the panel to guide water drops.  
2. Hydrophobic coatings to prevent water from adhering to the panel surface.  
3. Microchannels with controlled inlet and outlet to direct fluid movement.  
4. Surface texture patterns to enhance capillary action and fluid flow.

=== Q0094 ===
1. Microchannel grooves patterned into the panel surface  
2. Hydrophobic coating to direct fluid movement  
3. Capillary action enhanced by structured channels  
4. Gravity-independent fluid flow through wicking pathways

=== Q0095 ===
1. Microchannels etched into the panel to guide fluid flow.  
2. Hydrophobic coating to repel water and direct movement.  
3. Capillary action through narrow grooves to pull fluid.  
4. Gravity-aligned pathways to ensure fluid moves toward the outlet.

=== Q0096 ===
1. Hydrophilic coating on the panel surface to attract water drops.  
2. Microchannels leading to the center outlet for fluid flow.  
3. Gravity-assisted slope to guide drops toward the outlet.  
4. Vibration mechanism to dislodge and direct drops along the channels.

=== Q0097 ===
1. Microchannels etched into the panel to guide water flow.  
2. Hydrophobic material with gradient texture to direct droplet movement.  
3. Capillary action enhanced by structured surface patterns.  
4. Controlled temperature to influence vapor pressure and droplet behavior.

=== Q0098 ===
1. Cones of ice around each drop to create localized temperature gradients.  
2. Microchannels etched into the panel to guide water movement.  
3. Hydrophobic coatings to repel water and direct flow.  
4. Controlled air flow to induce capillary action and movement.

=== Q0099 ===
1. Microchannels etched into the panel to guide fluid flow.  
2. Hydrophobic coatings to direct water along the channels.  
3. Patterned surface with varying wetting properties.  
4. Capillary action driven by channel geometry and material.

=== Q0100 ===
1. Microchannel grooves etched into the panel surface  
2. Hydrophobic coating to direct fluid movement  
3. Gravity-independent capillary action channels  
4. Patterned texture to guide droplet migration

=== Q0101 ===
1. Microchannels etched into the panel to guide fluid flow.  
2. Hydrophobic coating to repel water and direct movement.  
3. Patterned surface with capillary action channels.  
4. Gravity-independent design using fluid dynamics principles.

=== Q0102 ===
1. Narrow, slit-like grooves along the panel surface  
2. Water-repellent coating to direct fluid movement  
3. Capillary action channels to draw fluid toward the outlet  
4. Gravity-assisted pathway design for fluid flow

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0103 ===
The key mechanism involves a structure that allows fluid to move against gravity through interconnected pathways. The fluid is drawn along these channels without external force, using the natural flow and alignment of the pathways to guide the movement.

=== Q0104 ===
The key mechanism involves a structure that allows fluid to move against gravity through narrow, connected channels. The fluid is drawn along the path due to capillary action, which works because of the interaction between the fluid and the surface, enabling movement without external forces.

=== Q0105 ===
The key mechanism involves a structure that allows fluid to move against gravity through interconnected pathways. The fluid is drawn along these paths due to capillary action, facilitated by narrow, open channels that enable self-propelled movement without external forces.


---
# U61
SOURCE TEXT
Film log, scene 7, rainforest floor. The first ant stops at the gap, stretches, and hangs on to the edge. The next climbs over it and hooks itself on farther out. Soon a chain of bodies spans the gap, and the traffic streams across. Those underneath do not move. Scene 9: we divert the stream. Only now and then does someone still run across. One of the hanging ants stirs, lets go, and runs after the others. A minute later the bridge is gone.

PROBLEM
A swarm of two hundred small robots runs along a path over ground full of cracks. Each crack is wider than one robot, but narrower than ten. The robots can hook onto each other and carry several others. They have no radio, no camera and no leader. They can only feel the ground under their own feet, and whether another robot is walking over them, and how often. The bridges should be made where they are needed, and no robot should remain in a bridge that is no longer used.

PASS CRITERIA FOR A FULL SOLUTION
Required: a robot stopping at a gap holds on at the edge, and others climb over and hook on until the gap is spanned; a robot stays in place as long as others frequently walk over it; when nobody walks over it for a certain time, it lets go and moves on.

FAILS IF
Leader, radio, central plan; bridge parts brought along; no rule for dissolving or dissolving while traffic is still high.

KEY ELEMENTS
1. frequent steps felt by a robot in the bridge
2. robots hooked together as a bridge
3. time without anyone walking over

--- LISTS ---

=== Q0106 ===
1. Robots hook onto each other across cracks to form bridges.  
2. Robots sense ground and other robots to adjust movement.  
3. Bridges are removed when no longer needed by letting go.  
4. Robots carry multiple others to span wide gaps efficiently.

=== Q0107 ===
1. Robots detect cracks and decide to form a bridge.  
2. Robots link together to span gaps wider than themselves.  
3. Robots release themselves when the bridge is no longer needed.  
4. Robots follow a rule to avoid remaining in unused bridges.

=== Q0108 ===
1. Robots link together across cracks to form bridges.  
2. Robots sense ground and other robots’ positions.  
3. Robots remove themselves from unused bridges.  
4. Robots carry multiple others to span wide gaps.

=== Q0109 ===
1. Robots detect cracks and decide to bridge them by sensing ground and nearby robots.  
2. Robots hook onto each other to form temporary bridges across cracks.  
3. Robots release themselves from bridges when they detect the bridge is no longer needed.  
4. Robots carry multiple others to span wide cracks efficiently and safely.

=== Q0110 ===
1. Robots link together across cracks to form temporary bridges.  
2. Robots sense ground texture and neighboring robots' positions.  
3. Robots release connections when no longer needed to remove bridges.  
4. Robots follow dynamic rules to adjust bridge structure in real time.

=== Q0111 ===
1. Robots detect cracks and decide to form a bridge.  
2. Robots link together to span gaps wider than one robot.  
3. Robots release themselves when the bridge is no longer needed.  
4. Robots carry multiple others to form stable temporary structures.

=== Q0112 ===
1. Robots detect cracks and initiate bridge formation by linking over gaps.  
2. Robots share load by hooking onto each other to span wider cracks.  
3. Robots release themselves when a crack is crossed to allow new bridges.  
4. Robots sense ground stability to dismantle bridges when no longer needed.

=== Q0113 ===
1. Robots detect cracks and decide to bridge them by sensing ground and nearby robots.  
2. Robots link together to form temporary bridges across cracks.  
3. Robots release themselves from bridges when the path is no longer needed.  
4. Robots carry multiple others to span wide cracks efficiently.

=== Q0114 ===
1. Robots form chains to span gaps by linking together over cracks.  
2. Robots detect nearby robots to coordinate bridge-building efforts.  
3. Robots release themselves from bridges when the path is clear.  
4. Robots adjust their spacing to distribute weight across cracks.

=== Q0115 ===
1. Robots form temporary bridges by linking over cracks.  
2. Robots detect crack width and adjust connections accordingly.  
3. Robots release connections when moving to new paths.  
4. Robots share load distribution across linked structures.

=== Q0116 ===
1. Robots form chains to span gaps by linking together over cracks.  
2. Robots detect nearby robots to coordinate bridge-building efforts.  
3. Robots release themselves from bridges when the path is clear.  
4. Robots adjust their grip strength based on the crack width and load.

=== Q0117 ===
1. Robots detect cracks and decide to form bridges over them.  
2. Robots hook onto each other to span gaps wider than their size.  
3. Robots release themselves when they detect less traffic on a bridge.  
4. Robots carry multiple others to build and maintain dynamic bridges.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0118 ===
Robots form temporary bridges by linking together across cracks. They sense their environment and adjust connections dynamically, removing unused bridges to avoid waste. This behavior ensures efficient, self-organizing movement without centralized control.

=== Q0119 ===
Robots form temporary bridges by hooking onto each other across cracks. They adjust dynamically, removing bridges when unused. This works because robots sense their environment and adjust behavior based on local interactions, ensuring efficient, self-organizing movement without centralized control. (60 words)

=== Q0120 ===
Robots form temporary bridges by linking together across cracks. They sense their environment and adjust connections dynamically, removing unused bridges to avoid waste. This self-organizing behavior ensures efficient, adaptive movement without centralized control.


---
# U21
SOURCE TEXT
Stolen pupae and other tales. An ant smells its sister not because it knows her. It knows only the smell of the house. When two sisters meet, they lick each other and pass on wax from their coats, and so each carries a bit of all the others. The mixture drifts, in spring it is not what it was in winter, but it drifts for all of them together. An ant that I kept apart for three weeks was bitten at the door.

PROBLEM
Three hundred robots work in a harbor among robots of other firms and should let only members of their own group into the depot. A fixed password was stolen within days. There is no central computer, no internet, and no fixed secret can be kept for long. The robots of the group meet each other in pairs dozens of times a day and can then exchange a few numbers at close range. Strangers meet them only rarely.

PASS CRITERIA FOR A FULL SOLUTION
Required: each robot carries a code/set of numbers; at meetings, members exchange and mix or average them, so that all have nearly the same code; the code changes gradually (drift/small random changes) and stays common through constant mixing; at the depot, it is compared, and only a sufficiently similar code is admitted. Handing on a regularly renewed code from robot to robot at meetings, only to robots that show the current or a recent code, also counts as exchange and mixing. Excluding robots with an outdated code is a consequence, optional.

FAILS IF
Fixed password; central server; individual lists of all members only; code that changes separately in each robot without mixing or handing on; a new code that has to come from a central place.

KEY ELEMENTS
1. code that changes slowly for all members
2. common code of the group
3. exchange and mixing of numbers at meetings
4. refusing robots whose code differs too much

--- LISTS ---

=== Q0121 ===
1. Use a rotating password schedule for the robots.  
2. Implement a decentralized authentication network.  
3. Require mutual recognition between robots before entry.  
4. Establish a shared signal pattern for group identification.

=== Q0122 ===
1. Robots exchange unique numerical codes during pairwise interactions.  
2. Codes are updated regularly through repeated meetings.  
3. Access to the depot is granted only based on verified code matches.  
4. A decentralized system ensures no single point of failure for the password.

=== Q0123 ===
1. Use unique, time-sensitive codes for each robot.  
2. Implement random password generation on each robot.  
3. Require pair-based password verification between robots.  
4. Limit depot access to robots with verified communication logs.

=== Q0124 ===
1. Robots exchange unique numerical codes during daily meetings.  
2. Codes are updated frequently to prevent memorization or theft.  
3. Access is granted only after verifying matching codes between robots.  
4. A decentralized system tracks and validates code exchanges.

=== Q0125 ===
1. Dynamic password generation based on pairwise interactions  
2. Secure, short-range communication between robots  
3. Regular rotation of shared cryptographic keys  
4. Distributed verification of identity through repeated encounters

=== Q0126 ===
1. Robots exchange unique numeric codes during pair meetings.  
2. Codes are updated regularly through repeated interactions.  
3. Access to the depot is granted only based on recognized codes.  
4. Strangers cannot obtain or match the evolving code patterns.

=== Q0127 ===
1. Robots exchange unique numerical codes during pairwise interactions.  
2. Codes are updated regularly through repeated meetings.  
3. Codes are stored in a shared, decentralized memory network.  
4. Robots use codes to verify identity before granting access.

=== Q0128 ===
1. Dynamic password generators for each robot  
2. Encrypted number exchanges between paired robots  
3. Regular rotation of shared secret keys among groups  
4. Biometric identification based on unique robot signatures

=== Q0129 ===
1. Radio frequency identification tags for secure access  
2. Biometric verification at depot entry points  
3. Encrypted communication between paired robots  
4. Rotating shift schedules for password updates

=== Q0130 ===
1. Use of temporary, one-time-use password generators for each robot.  
2. Secure, short-range communication channels for password exchange.  
3. Regular rotation of passwords among paired robot groups.  
4. Verification of robot identity through physical key fobs or tags.

=== Q0131 ===
1. Dynamic password generation based on pairwise interactions between robots.  
2. Secure, short-range communication channels for exchanging numbers.  
3. Regular rotation of passwords to prevent long-term fixed secrets.  
4. Verification of robot identity through repeated pairwise exchanges.

=== Q0132 ===
1. Secure password tokens distributed to robots for one-time use.  
2. Pair-based password verification between robots during meetings.  
3. Encrypted communication channels for password exchange.  
4. Regular rotation of passwords to prevent long-term compromise.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0133 ===
The key mechanism involves sharing a unique identifier through repeated interaction, allowing group members to recognize each other. This works because the shared identifier evolves with each encounter, ensuring only group members can access restricted areas.

=== Q0134 ===
A group identifies members by shared, evolving traits passed between individuals. These traits change over time but remain consistent within the group, allowing recognition through repeated interaction. This mechanism works because continuous exchange ensures shared characteristics, enabling group members to recognize each other despite external interference.

=== Q0135 ===
The key mechanism involves sharing a unique identifier through repeated interaction, allowing group members to recognize each other. This works because the shared identifier evolves with each interaction, ensuring only group members can access restricted areas.


---
# U07
SOURCE TEXT
Page from a boy's insect book. If a toad snaps at this beetle, there is a bang, and a boiling hot spray hits its tongue. How can a beetle carry something like that in its body and not cook itself? It has a storage sac with a liquid that lies quiet for weeks, and next to it a small thick-walled chamber with another substance. Between them sits a muscle, always shut. Only in danger does it open, and the two meet.

PROBLEM
A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.

PASS CRITERIA FOR A FULL SOLUTION
Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.

FAILS IF
Storing the finished mixture; batteries, flames; slow reaction without separation of the components.

KEY ELEMENTS
1. barrier between the containers
2. two separate containers with stable substances

--- LISTS ---

=== Q0136 ===
1. Heat-generating chemical mixture in sealed containers  
2. Mechanical button to trigger chemical mixing and reaction  
3. Insulated chamber to contain and direct the heat  
4. Timer to activate the button exactly two seconds after launch

=== Q0137 ===
1. A heat-resistant container to hold the reactive chemicals safely.  
2. A timer to delay mixing until the capsule is activated.  
3. A mechanical button to trigger the chemical reaction precisely.  
4. Insulation to retain heat and prevent overheating during the reaction.

=== Q0138 ===
1. Heat-generating chemical mixture in sealed container  
2. Timer to trigger reaction after two seconds delay  
3. Insulated housing to retain heat for ten years  
4. Mechanical button to initiate chemical mixing and reaction

=== Q0139 ===
1. A heat-resistant container to hold the reactive chemicals safely.  
2. A timer to delay mixing until the capsule is activated.  
3. A mechanical button to trigger the chemical reaction precisely.  
4. Insulation to retain heat and prevent overheating during the reaction.

=== Q0140 ===
1. A heat-resistant container to hold the reactive chemicals safely.  
2. A timer to delay mixing until the capsule is activated.  
3. A mechanical button to trigger the chemical reaction precisely.  
4. Insulation to retain heat and prevent overheating during the reaction.

=== Q0141 ===
1. Storage chamber for heat-generating liquid.  
2. Storage chamber for catalyst or reactant.  
3. Muscle-like mechanism to mix the two substances.  
4. Seal to keep contents separate until activation.

=== Q0142 ===
1. A sealed container holds a heat-generating chemical mixture.  
2. A trigger mechanism releases the chemicals when pressed.  
3. Insulation retains heat after the reaction starts.  
4. A timer ensures the reaction occurs only once.

=== Q0143 ===
1. A sealed container holds a non-reactive storage chamber for the chemical mixture.  
2. A pressure-sensitive mechanism triggers the mixing of the two chemicals on demand.  
3. Insulation surrounds the reaction chamber to contain the heat and prevent premature activation.  
4. A mechanical button initiates the sequence with a precise, irreversible motion.

=== Q0144 ===
1. Storage chamber for heat-generating chemical  
2. Sealed container for reactive substance  
3. Muscle-activated valve to mix chemicals  
4. Insulated housing to contain and direct heat

=== Q0145 ===
1. Timer that triggers the chemical mixture after two seconds.  
2. Insulated container to contain the reaction and heat.  
3. Mechanical button to initiate the chemical mixture.  
4. Quick-release mechanism to safely discharge the heat.

=== Q0146 ===
1. Storage chamber for heat-generating liquid.  
2. Thick-walled chamber for reactive substance.  
3. Muscle-activated separator to mix the substances.  
4. Mechanically triggered release mechanism.

=== Q0147 ===
1. Insulated chamber to hold reactive chemicals safely.  
2. Mechanical button to trigger chemical mixture.  
3. Heat exchanger to direct and control the heat output.  
4. Timer to ensure reaction occurs within two seconds.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0148 ===
A mechanism stores two substances separately, with a muscle that releases them only when needed, causing a rapid reaction that generates heat. This allows controlled, on-demand heating without immediate reaction, enabling safe, one-time use.

=== Q0149 ===
A mechanism stores two substances in separate chambers, with a muscle that releases them only when needed. The reaction between the substances generates heat quickly and safely, allowing controlled, on-demand heating without continuous power or combustion.

=== Q0150 ===
A mechanism stores two substances in separate chambers, kept apart by a muscle. When triggered, the muscle releases the substances, causing a rapid reaction that generates heat. This allows controlled, on-demand heating without continuous energy input.


---
# U44
SOURCE TEXT
The bird that never broods. The male mallee fowl has built a heap as large as a car. In its center, under the sand, leaves rot, and there the eggs lie. Every morning he comes and sticks his open beak into the heap, as if he were tasting it. Then he goes to work. On some days he scrapes the sand off so that steam rises. On others he piles on a thick layer. For months he does nothing else, and the eggs stay as warm as under a hen.

PROBLEM
Seed trays in a remote mountain hut must be kept at 33 degrees for seven weeks, with a deviation of at most one or two degrees, although the weather changes. There is no electricity, no fuel, no fire, and no hot spring. Huge amounts of damp leaves and grass lie around the hut, as well as sand. A gardener is there all day, has a thermometer and a shovel, and nothing else to do.

PASS CRITERIA FOR A FULL SOLUTION
Required: make a large heap of damp rotting leaves/grass, whose decay gives off heat, with the trays in or on it; check the temperature regularly; when too warm, open/remove cover or let air/heat out; when too cold, add cover (sand) or fresh material.

FAILS IF
Fire, electricity, fuel; heap without control of temperature; insulation only without source of heat.

KEY ELEMENTS
1. source of heat
2. letting heat out when it is too warm
3. covering better when it is too cold

--- LISTS ---

=== Q0151 ===
1. Use damp leaves and grass to insulate the seed trays.  
2. Build a sand bed beneath the trays to retain heat.  
3. Cover trays with a thick layer of leaves at night to prevent cooling.  
4. Regularly shovel loose sand to maintain even heat distribution.

=== Q0152 ===
1. Heap sand and damp leaves to insulate the trays.  
2. Use the thermometer to monitor and adjust temperature.  
3. Scoop and replace sand daily to maintain warmth.  
4. Shade trays during sunny days to prevent overheating.

=== Q0153 ===
1. Use damp leaves and grass to insulate the seed trays.  
2. Build a sand bed under the trays to retain heat.  
3. Cover the trays with a thick layer of leaves at night.  
4. Shovel snow away from the trays daily to maintain temperature.

=== Q0154 ===
1. Heap damp leaves and sand to insulate and retain heat.  
2. Use organic matter to generate and maintain warmth.  
3. Regularly scrape and pile sand to regulate temperature.  
4. Monitor temperature with a thermometer to ensure stability.

=== Q0155 ===
1. Heap damp leaves and sand to insulate and retain heat.  
2. Use the heap as a natural heat source beneath the trays.  
3. Regularly stir the heap to maintain even temperature.  
4. Monitor temperature with the thermometer daily.

=== Q0156 ===
1. Build a sand heap to insulate the seed trays.  
2. Use damp leaves and grass to retain heat and moisture.  
3. Daily scrape and pile sand to maintain temperature.  
4. Monitor temperature with a thermometer and adjust as needed.

=== Q0157 ===
1. Build a sand and leaf heap to retain heat.  
2. Use organic matter to insulate and generate warmth.  
3. Regularly adjust the heap to maintain temperature.  
4. Monitor with a thermometer to ensure stability.

=== Q0158 ===
1. Heap of damp leaves and sand to insulate and retain heat.  
2. Daily scraping and piling to regulate temperature and humidity.  
3. Thermometer to monitor and maintain the required 33-degree range.  
4. Shovel to manipulate the heap and ensure even heat distribution.

=== Q0159 ===
1. Build a sand heap to insulate the seed trays.  
2. Use damp leaves and grass to retain moisture.  
3. Daily scrape and pile sand to regulate temperature.  
4. Monitor temperature with a thermometer regularly.

=== Q0160 ===
1. Insulate the trays with thick layers of damp leaves and grass.  
2. Use sand as a thermal mass to absorb and retain heat.  
3. Cover the trays with a cloth to reduce heat loss and moisture.  
4. Shovel snow away regularly to maintain the desired temperature.

=== Q0161 ===
1. Heap damp leaves and sand to insulate the trays.  
2. Use the shovel to scrape and pile sand for temperature control.  
3. Monitor thermometer daily to adjust the heap as needed.  
4. Keep the heap covered to retain heat and protect from weather.

=== Q0162 ===
1. Build a sand heap to insulate the seed trays.  
2. Use damp leaves and grass to retain moisture.  
3. Daily scrape and pile sand to regulate temperature.  
4. Monitor temperature with a thermometer regularly.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0163 ===
A male mallee fowl maintains a warm environment for its eggs by shaping a heap of leaves and sand, keeping the eggs warm through consistent manipulation of the heap. This method ensures a stable temperature despite external changes.

=== Q0164 ===
A male mallee fowl maintains a warm environment for its eggs by manipulating sand and organic matter, keeping them at a stable temperature. This method ensures consistent warmth without external heat sources.

=== Q0165 ===
A male mallee fowl builds a heated mound to keep eggs warm. He manipulates sand and organic matter to regulate temperature, maintaining warmth through physical adjustments. This method ensures consistent heat without external energy sources.


---
# U39
SOURCE TEXT
Under the atomic force microscope a team from Santa Barbara pulled at the glue of the abalone shell. They expected a smooth curve. It came out like a saw: the force rises, falls, rises, falls. The long molecule is laid in loops, and each loop is tied off with a weak little knot. Before the thread itself tears, a knot opens, and a piece of hidden length comes free. Then the next one. Each time work is used up, and the thread is still whole.

PROBLEM
A mooring line holds a small raft. The line must be short and stiff in daily use, so that the raft stays in place. A few times a year a violent jerk occurs which tears any stiff line, because it cannot give way. An elastic line would absorb the jerk but lets the raft drift every day, and it throws the raft back like a slingshot. A thicker line does not fit through the eye. Ropes and cords of any sort may be used and worked in any way.

PASS CRITERIA FOR A FULL SOLUTION
Required: lay part of the strong line in folds or loops, fastened together with weaker threads/stitches; these are strong enough for daily loads, so the line is short and stiff; in a jerk the weak ones break one after another before the main line, releasing length and using up energy; the main line stays whole.

FAILS IF
Thicker or simply elastic line; a single weak link that breaks and frees the raft; all extra length released with no resistance.

KEY ELEMENTS
1. energy used up step by step during a jerk
2. thin stitches that break before the main line
3. folds with extra length

--- LISTS ---

=== Q0166 ===
1. Flexible segments connected by weak knots  
2. Weak knots break under stress to absorb force  
3. Segments remain intact under normal tension  
4. Structure maintains stiffness while allowing controlled failure

=== Q0167 ===
1. Repeating weak knots along the line  
2. Looped molecular structure in the material  
3. Sequential failure of knots under stress  
4. Controlled release of energy during jerks

=== Q0168 ===
1. Use a core of high-strength fiber for daily stiffness.  
2. Wrap with elastic cord for sudden jerk absorption.  
3. Tie a secure knot at the eye for proper fit and strength.  
4. Regularly check and adjust the line for wear and tear.

=== Q0169 ===
1. Use a braided fiber core for stiffness and flexibility.  
2. Embed elastic polymer strands for shock absorption.  
3. Twist fibers in opposite directions for controlled elasticity.  
4. Apply a rigid outer sheath to maintain shape during use.

=== Q0170 ===
1. A braided fiber core for stiffness and strength  
2. Elastic coatings to absorb sudden jerks  
3. Adjustable eye splice for easy threading  
4. Regular tension checks to maintain line integrity

=== Q0171 ===
1. Repeating weak knots along the line  
2. Looped molecular structure in the material  
3. Sequential breaking of knots under stress  
4. Stiffness maintained until sudden force occurs

=== Q0172 ===
1. A braided fiber core for stiffness and strength  
2. Elastic coatings to absorb sudden jerks  
3. Adjustable eye ring for secure attachment  
4. Reinforced loops for controlled slippage

=== Q0173 ===
1. Stiff mooring line for daily stability  
2. Elastic section to absorb sudden jerks  
3. Thicker line with flexible eye loop  
4. System to adjust line tension regularly

=== Q0174 ===
1. Use a composite fiber core for stiffness and elasticity.  
2. Embed a sacrificial loop within the line for controlled breaking.  
3. Thread the line through a reinforced eye for secure attachment.  
4. Apply a tension-limiting coating to prevent premature fraying.

=== Q0175 ===
1. Stiff mooring line for daily stability  
2. Elastic recovery element for sudden jerks  
3. Thinner line that fits through the eye  
4. System to adjust line tension regularly

=== Q0176 ===
1. Stiff mooring line for daily stability  
2. Elastic section to absorb sudden jerks  
3. Thinner line for easy passage through the eye  
4. Reinforced connection to prevent slippage

=== Q0177 ===
1. A braided fiber core for stiffness and strength  
2. Elastic coating to absorb sudden jerks  
3. Adjustable eye splice for easy threading  
4. Regular tension checks to maintain performance

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0178 ===
A structure is designed with repeated, weak points that allow controlled failure. These points break sequentially, releasing energy gradually and preventing sudden rupture. This design balances stiffness for daily use and flexibility for sudden stress, ensuring safety and functionality.

=== Q0179 ===
A structure is designed with repeated, weak connections that break sequentially, allowing controlled release of stress. This prevents immediate failure under stress while maintaining stiffness until needed. The mechanism ensures safety and functionality under varying conditions.

=== Q0180 ===
A structure is designed with repeated, flexible segments connected by weak points. These weak points break under stress, allowing the structure to absorb force without breaking, while maintaining stiffness under normal use. This design balances strength and flexibility for different stress conditions.


---
# U02
SOURCE TEXT
Notes on a glass case with eggs. All these eggs were laid by the same species of small African bird. One clutch is sky blue with fine scribbles, the next is cream with rusty blotches, a third is olive and plain. Within a clutch the eggs match like buttons on a coat. A cuckoo finch lays its egg in a nest and flies off. Mostly it does not match, because every mother has her own pattern, and she throws out the stranger.

PROBLEM
Two hundred small cheese makers sell their wheels through one market. A forger copies the common quality stamp perfectly and slips false wheels among the genuine ones. Each cheese maker checks his own shelf every evening by eye, without instruments, databases or codes that must be looked up. The forger can study many wheels at the market, but he produces only one or a few stamps and does not know in advance on whose shelf his wheel will land.

PASS CRITERIA FOR A FULL SOLUTION
Required: every cheese maker uses his own distinct mark or pattern, clearly different from the other makers' marks; all his own wheels carry it consistently; he compares wheels with his own pattern and removes those that differ. The forger therefore cannot match all makers with one or a few stamps.

FAILS IF
A better common stamp for all; electronic codes or databases; a pattern that differs from wheel to wheel of the same maker with no way of knowing it.

KEY ELEMENTS
1. the maker's own personal mark
2. removing wheels that do not match the maker's own mark

--- LISTS ---

=== Q0181 ===
1. Unique identifier etched on each cheese wheel  
2. Regular rotation of wheels on each shelf  
3. Visual inspection by cheese makers each evening  
4. Forger limited to one or a few stamp copies

=== Q0182 ===
1. Each maker uses a unique, identifiable mark on their wheels.  
2. Forgers must replicate specific marks to pass as genuine.  
3. Makers check wheels for matching marks before selling.  
4. Forgers cannot predict which shelves will receive their wheels.

=== Q0183 ===
1. Cheese makers inspect their shelves daily by eye.  
2. Each maker recognizes unique patterns on their wheels.  
3. Forged wheels lack the specific pattern of the owner.  
4. Mothers reject foreign eggs that don’t match their clutch.

=== Q0184 ===
1. Each maker uses a unique, identifiable mark on their wheels.  
2. Forgers must replicate each mark exactly to pass as genuine.  
3. Makers check wheels for matching marks before selling.  
4. Forgers cannot predict which shelf their wheels will end up on.

=== Q0185 ===
1. Unique pattern on each cheese wheel.  
2. Cheesemakers check their own shelves daily.  
3. Forger uses one common stamp for all fakes.  
4. Mothers reject eggs that don’t match their pattern.

=== Q0186 ===
1. Unique identifier etched on each wheel's surface  
2. Regular rotation of wheels among cheese makers  
3. Inspection of all wheels by a neutral third party  
4. Publicly posted list of verified stamps and owners

=== Q0187 ===
1. Unique serial numbers on each wheel's stamp  
2. Randomized placement of wheels on shelves  
3. Daily random inspection of a subset of shelves  
4. Reporting and tracking of suspicious stamps to authorities

=== Q0188 ===
1. Unique identifier etched on each cheese wheel  
2. Regular rotation of wheels on each shelf  
3. Forger’s stamps must be distinguishable from genuine ones  
4. Cheese makers report mismatches to a central authority

=== Q0189 ===
1. Use unique, randomly generated stamp patterns for each cheese maker.  
2. Require cheese makers to inspect all wheels on their shelf daily.  
3. Implement a system where stamps are linked to specific shelves via visible markers.  
4. Train cheese makers to detect subtle color or texture differences in stamps.

=== Q0190 ===
1. Unique identifier on each cheese wheel.  
2. Visual inspection by cheese makers daily.  
3. Forger uses common stamps to mimic real ones.  
4. Mothers reject eggs that don’t match their pattern.

=== Q0191 ===
1. Use unique, variable stamp patterns for each cheese maker.  
2. Implement random placement of wheels on shelves.  
3. Train inspectors to recognize subtle stamp variations.  
4. Limit forger’s access to stamp designs and production.

=== Q0192 ===
1. Use unique, randomly generated stamp patterns for each cheese maker.  
2. Require cheese makers to inspect wheels under consistent lighting conditions.  
3. Implement a rotation system for checking shelves each evening.  
4. Train cheese makers to recognize subtle variations in stamp details.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0193 ===
A system where individual entities identify their own items through unique markers, while impostors use common markers to blend in. The system works because each entity recognizes its own marker, rejecting mismatches.

=== Q0194 ===
A system where individuals recognize and reject foreign items based on familiar patterns, ensuring authenticity. The mechanism relies on individual inspection and pattern recognition to identify and exclude mismatches.

=== Q0195 ===
A system where individuals identify items based on unique patterns, rejecting mismatches. This works because each item has a distinct identifier, allowing individuals to recognize and reject foreign items effectively.


---
# U67
SOURCE TEXT
Guided tour through the throat, please keep your hands inside the car. On your left you see the carpet. It is wet and sticky, and whatever flies in with the air gets stuck on it: soot, pollen, a small fly. Now feel how the car moves by itself. Under the carpet, millions of tiny brushes beat in time and push it upward, about a centimeter a minute. New carpet is made below without a pause. At the top we all get swallowed. Exit through the stomach.

PROBLEM
An air duct leads to a clean room. Dust of all sizes should stick to its walls and not come loose again. A sticky coating works well, but after two weeks it is covered with dust, and nothing more sticks. The duct may not be opened, and filter mats, which would hinder the air, water sprays and electric fields are ruled out. A thick, sticky, harmless liquid and small quiet drives inside the wall are available.

PASS CRITERIA FOR A FULL SOLUTION
Required: the sticky layer on the walls is kept moving slowly (by belt, small brushes, gravity/drives) and carries the caught dust away to a collecting point outside the airflow; fresh sticky liquid is constantly supplied at the other end, so the surface always stays sticky.

FAILS IF
Fixed coating, replaced by hand; filter mat; water spray; electric field; moving without removal of the dust or without fresh sticky surface.

KEY ELEMENTS
1. continuous supply of fresh sticky liquid
2. dust carried to a collecting point
3. small drives in the wall moving the layer

--- LISTS ---

=== Q0196 ===
1. Install a sticky coating inside the duct walls to trap dust particles.  
2. Use a thick, harmless liquid to maintain the sticky surface over time.  
3. Employ small quiet drives to continuously clean the coated walls.  
4. Ensure the system operates without opening the duct or using filters or sprays.

=== Q0197 ===
1. Apply a thick, sticky coating inside the duct walls.  
2. Install small quiet drives to agitate the coating regularly.  
3. Use a harmless liquid to enhance the coating's adhesion.  
4. Schedule periodic agitation to prevent dust from accumulating.

=== Q0198 ===
1. Install a sticky coating inside the duct walls to trap dust particles.  
2. Use a thick, harmless liquid to maintain the sticky surface over time.  
3. Employ small quiet drives to continuously clean the coated walls.  
4. Ensure the system operates without opening the duct or using filters or sprays.

=== Q0199 ===
1. Apply a thick, sticky coating to the duct walls.  
2. Install small quiet drives to shake off accumulated dust.  
3. Use a sticky, harmless liquid to enhance dust adhesion.  
4. Schedule regular intervals for drive activation to maintain cleanliness.

=== Q0200 ===
1. Apply thick, sticky liquid to duct walls to create a durable adhesive layer.  
2. Use quiet drives to continuously spread the liquid evenly along the duct interior.  
3. Install sensors to monitor dust accumulation and trigger liquid replenishment.  
4. Ensure the liquid remains non-conductive to avoid electrical interference.

=== Q0201 ===
1. Sticky coating applied to duct walls to trap dust particles.  
2. Continuous renewal system to replace worn-out coating layers.  
3. Mechanism to push fresh coating material onto duct surfaces.  
4. Design to prevent dust from becoming airborne once trapped.

=== Q0202 ===
1. Apply sticky coating to duct walls to trap dust particles.  
2. Install small quiet drives to periodically clean the coating.  
3. Use thick, sticky liquid to reinforce dust-trapping ability.  
4. Ensure duct remains sealed to prevent dust from entering.

=== Q0203 ===
1. Apply a long-lasting, sticky, harmless liquid coating inside the duct.  
2. Install microbrushes to continuously sweep dust into the coating.  
3. Use a quiet, low-power motor to drive the microbrushes continuously.  
4. Ensure the coating remains intact by avoiding moisture and physical disturbance.

=== Q0204 ===
1. Install a sticky coating inside the duct walls to trap dust particles.  
2. Use a thick, harmless liquid to maintain the sticky surface over time.  
3. Employ small, quiet drives to continuously clean the coated walls.  
4. Ensure the duct remains sealed to prevent dust from escaping or entering.

=== Q0205 ===
1. Apply thick, sticky liquid to duct walls to trap dust.  
2. Use quiet drives to continuously spread the liquid along walls.  
3. Ensure liquid forms a continuous, sticky coating without gaps.  
4. Avoid any actions that would disrupt the sticky layer or allow dust to escape.

=== Q0206 ===
1. Apply a thick, sticky liquid to the duct walls.  
2. Use quiet mechanisms to reinforce the coating.  
3. Ensure the liquid forms a continuous, sticky layer.  
4. Prevent dust from becoming airborne by trapping it.

=== Q0207 ===
1. Sticky coating applied to duct walls to trap dust particles.  
2. Mechanism to replace coating periodically without opening duct.  
3. System that pushes new coating material into duct from inside.  
4. Design prevents dust from becoming loose once coated.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0208 ===
A system uses a sticky coating to trap dust, preventing it from escaping. The coating remains effective initially but becomes overwhelmed over time. To address this, a mechanism is introduced to continuously replace the coating, ensuring dust remains adhered and the system remains clean.

=== Q0209 ===
A system uses a sticky coating to trap dust, preventing it from becoming airborne. The coating remains effective initially but becomes overwhelmed over time. To address this, a mechanism is introduced to continuously renew the coating, ensuring dust sticks permanently. This works by maintaining a consistent, sticky surface that traps particles without requiring external intervention.

=== Q0210 ===
A system uses a sticky coating to trap dust, preventing it from becoming airborne. The coating remains effective initially but becomes overwhelmed over time. To address this, a thick, sticky liquid and quiet mechanisms are used to continuously reinforce the coating, ensuring dust sticks permanently.


---
# U35
SOURCE TEXT
Night trawl, 400 meters. In the bucket lay a little squid, its belly covered with rows of small lamps. Why would an animal that wants to hide make light? The biologist held her hand over her head. "Look up. My hand is black against the lamp. A hungry fish is waiting below and looking for just such spots." The squid's belly glows as brightly as the glimmer from above. If a cloud passes over the moon, it turns its lamps down.

PROBLEM
A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.

PASS CRITERIA FOR A FULL SOLUTION
Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.

FAILS IF
Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.

KEY ELEMENTS
1. control by a light sensor
2. luminous underside of the platform

--- LISTS ---

=== Q0211 ===
1. Install motion-sensitive lights on the platform to illuminate its underside.  
2. Use reflective material on the platform’s underside to enhance visibility.  
3. Adjust light intensity based on sky brightness and cloud cover.  
4. Implement a timer to turn lights on during dusk and dawn.

=== Q0212 ===
1. Install motion-sensitive lights on the platform to illuminate its underside.  
2. Use reflective materials to enhance the white color of the platform's underside.  
3. Adjust light intensity based on sky brightness and cloud coverage.  
4. Position sensors to trigger lights when seabirds detect the platform's outline.

=== Q0213 ===
1. Install motion-sensitive lights on the platform to illuminate its underside.  
2. Use reflective materials to enhance the white color of the platform's underside.  
3. Adjust light intensity based on cloud cover and time of day.  
4. Position the platform to minimize visual contrast with the surrounding sky.

=== Q0214 ===
1. Install LED lights on the platform's underside to match sky brightness.  
2. Use motion sensors to trigger lights when birds approach.  
3. Adjust light intensity based on cloud cover and time of day.  
4. Position lights to reflect off the water to create a visible glow.

=== Q0215 ===
1. Install reflective material on the platform's underside.  
2. Use solar-powered LED lights to illuminate the platform.  
3. Deploy motion sensors to trigger lights when birds approach.  
4. Adjust light intensity based on cloud cover and time of day.

=== Q0216 ===
1. Install adjustable LED lights on the platform's underside.  
2. Use sensors to detect sky brightness and cloud cover.  
3. Program lights to dim or brighten based on environmental data.  
4. Ensure lights match the natural glow of the surrounding ocean.

=== Q0217 ===
1. Install reflective material on the platform's underside.  
2. Use a surface that changes reflectivity with ambient light.  
3. Align the platform's color with the surrounding sky's brightness.  
4. Monitor and adjust the platform's reflectivity in real time.

=== Q0218 ===
1. Reflective coating on the platform's underside.  
2. Adjustment of coating based on ambient light levels.  
3. Use of materials that change reflectivity with light.  
4. Continuous monitoring and adjustment of light output.

=== Q0219 ===
1. Install adjustable LED lights on the platform to match sky brightness.  
2. Use reflective material on the platform’s underside to increase visibility.  
3. Deploy motion sensors to detect birds and adjust lighting accordingly.  
4. Monitor weather conditions to optimize light settings in real time.

=== Q0220 ===
1. Install a bright, white light on the platform's top.  
2. Use a light that mimics the natural sky brightness.  
3. Adjust the light to match changing sky conditions.  
4. Ensure the light reflects off the platform's surface.

=== Q0221 ===
1. Install reflective material on the platform's underside.  
2. Use motion sensors to trigger lights when birds are detected.  
3. Adjust light intensity based on ambient brightness levels.  
4. Implement a cloud-cover detection system for adaptive lighting.

=== Q0222 ===
1. Install reflective material on the camera platform's underside.  
2. Use solar-powered LED lights to illuminate the platform's bottom.  
3. Deploy motion sensors to trigger lights when birds are detected.  
4. Adjust light intensity based on cloud cover and time of day.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0223 ===
A surface is made reflective to make it visible against a bright background, helping animals detect it. The reflection changes with environmental conditions, ensuring visibility regardless of light sources. This works because the surface's appearance changes to match the background's brightness.

=== Q0224 ===
A surface is made reflective to blend with its background, making it less visible to prey. The reflection changes with environmental conditions, ensuring visibility is maintained regardless of lighting. This works because the surface's appearance matches the background, confusing predators.

=== Q0225 ===
A light source is used to create a contrasting visual cue that deters animals by making the platform visible and unattractive. The contrast between the light and the surrounding environment tricks the animals into avoiding the platform.


---
# U77
SOURCE TEXT
The sexton's boy. The bell was heavier than a cow, and I was nine. I hung on the rope with all my weight, and nothing happened. "You're not stronger than the bell," said the sexton. "Listen to what it wants." It had moved, by a hair. I had to let go when it came and pull when it went, only a little, each time only a little. After the twentieth time it began to hum. After the fortieth it lifted me off the floor.

PROBLEM
A gate weighing five tons hangs on a long chain and must be made to swing so far that it strikes a buffer three meters away. The only drive available is a small motor that can push only with the force of one hand, but can follow the gate as it moves. If it pushes steadily, the gate moves by a finger's breadth and remains there. Gears, pulley blocks, a stronger motor and additional weights are ruled out. There is plenty of time.

PASS CRITERIA FOR A FULL SOLUTION
Required: push gently again and again in the rhythm of the gate's own swinging (its natural frequency), each time in the direction in which it is just moving; the small pushes add up until the swing is large enough.

FAILS IF
Steady pushing; stronger motor, gears, weights; pushing at any rate or as fast as possible with no relation to the swing; pushing against the movement.

KEY ELEMENTS
1. small push in the direction of the movement at each swing
2. finding the natural rhythm of swinging

--- LISTS ---

=== Q0226 ===
1. Use a pulley system to redirect the motor's force to the gate.  
2. Attach a frictionless roller to the gate's bottom for smooth movement.  
3. Install a counterweight to reduce the effective weight of the gate.  
4. Program the motor to gradually increase force as the gate moves.

=== Q0227 ===
1. A motor connected to a long chain to pull the gate.  
2. A pulley system to redirect the motor's force.  
3. A mechanism to apply steady, small force repeatedly.  
4. A buffer stop to limit the gate's swing and ensure it strikes the buffer.

=== Q0228 ===
1. Attach a pulley system to redirect the motor's force.  
2. Use a counterweight to balance the gate's weight.  
3. Install a friction-driven belt to transfer motion.  
4. Apply a steady, controlled push via the motor's linkage.

=== Q0229 ===
1. Use a pulley system to redirect the motor's force.  
2. Attach the motor to a lightweight, flexible cable.  
3. Adjust the cable length to allow gradual movement.  
4. Apply continuous, gentle force in small increments.

=== Q0230 ===
1. A pulley system to redirect the motor's force.  
2. A chain linked to the gate for smooth movement.  
3. Repeated, controlled pushes to build momentum.  
4. A buffer stop to ensure the gate strikes properly.

=== Q0231 ===
1. A motor with a single hand force output  
2. A chain connected to the gate and buffer  
3. Continuous, micro-adjustments to the gate's position  
4. Synchronization of force with gate movement cycles

=== Q0232 ===
1. A pulley system to redirect the motor's force.  
2. A chain with adjustable tension to control movement.  
3. A counterweight to balance the gate's weight.  
4. A gradual, continuous push mechanism.

=== Q0233 ===
1. A pulley system to redirect the motor's force.  
2. A long chain to suspend the heavy gate.  
3. Continuous, small pushes from the motor.  
4. A mechanism to adjust the push as the gate moves.

=== Q0234 ===
1. Attach a pulley system to redirect the motor's force.  
2. Use a counterweight to balance the gate's weight.  
3. Install a friction brake to control gate movement.  
4. Apply a steady, controlled push via the motor chain.

=== Q0235 ===
1. A pulley system to redirect the motor's force.  
2. A chain connected to the gate's hinge.  
3. Continuous, incremental pushing by the motor.  
4. A buffer mechanism to absorb the gate's swing.

=== Q0236 ===
1. Use a pulley system to redirect the motor's force.  
2. Attach the motor to a lightweight, flexible rod.  
3. Adjust the rod's length to match the gate's swing arc.  
4. Apply the motor's force in small, continuous pulses.

=== Q0237 ===
1. Use a pulley system to redirect the motor's force.  
2. Attach the motor to a movable frame connected to the gate.  
3. Implement a friction-based mechanism to allow gradual movement.  
4. Adjust the motor's push to move the gate incrementally.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0238 ===
The key mechanism involves applying small, continuous force in sync with motion to overcome resistance. By making tiny, repeated adjustments, the system gradually overcomes inertia, allowing gradual movement over time. This works because consistent, incremental effort builds up to achieve the desired motion.

=== Q0239 ===
The key mechanism involves applying small, continuous force over time to move an object gradually. By persistently applying minimal effort, the object is slowly displaced, allowing it to overcome resistance and achieve movement through sustained, incremental action.

=== Q0240 ===
The key mechanism involves applying small, continuous force over time to move an object incrementally. By persistently applying force, the object gradually moves, overcoming resistance through sustained effort rather than initial strength. This works because consistent, gradual pressure allows the object to shift step by step.


---
# U62
SOURCE TEXT
The wasteful builder. While a chick is growing in the egg, twice as many nerve cells sprout in its back as it will ever need. All of them send threads out to the muscles. The muscle hands out a kind of food, just a little, a small muscle less, a large one more. Those that get enough stay. Those that get too little die off quietly in the second week. If you graft on an extra leg, more survive. So in the end it always fits, and nobody has counted.

PROBLEM
Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.

PASS CRITERIA FOR A FULL SOLUTION
Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.

FAILS IF
Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.

KEY ELEMENTS
1. robot switching off when it gets too little

--- LISTS ---

=== Q0241 ===
1. Robots equipped with motion sensors to detect charging stations.  
2. Stations with visible markers for robot identification and navigation.  
3. Robots programmed to move toward stronger energy signals.  
4. Mechanism for robots to detach and shut down when assigned to a station.

=== Q0242 ===
1. Robots follow energy signals to stations.  
2. Stations emit varying energy levels.  
3. Robots self-destruct if they receive too little energy.  
4. Surplus robots leave the station voluntarily.

=== Q0243 ===
1. Robots gather energy from nearby stations.  
2. Robots share energy with others when needed.  
3. Robots stop working when energy is insufficient.  
4. Stations provide varying amounts of energy to robots.

=== Q0244 ===
1. Robots gather energy from nearby stations.  
2. Robots self-destruct when energy supply is insufficient.  
3. Stations emit varying levels of energy signals.  
4. Robots move toward higher energy signals automatically.

=== Q0245 ===
1. Robots follow signals from stations to gather energy.  
2. Robots adjust their activity based on station energy output.  
3. Surplus robots self-destruct after completing their task.  
4. Stations attract robots proportionally to their size.

=== Q0246 ===
1. Robots respond to energy signals from stations to gather near them.  
2. Robots adjust their activity based on local energy output levels.  
3. Surplus robots self-destruct after completing their task.  
4. Stations attract robots through proportional energy emissions.

=== Q0247 ===
1. Robots follow magnetic fields from stations to gather.  
2. Stations emit varying strength signals to attract robots.  
3. Robots stop working when they reach a station.  
4. Surplus robots disengage from the system voluntarily.

=== Q0248 ===
1. Robots follow signals from stations to gather energy.  
2. Robots adjust their activity based on station energy output.  
3. Surplus robots self-destruct when not needed.  
4. Stations attract robots proportionally to their size.

=== Q0249 ===
1. Robots gather energy from nearby stations.  
2. Robots share energy to ensure survival.  
3. Robots leave stations when energy is insufficient.  
4. Surplus robots self-destruct to balance numbers.

=== Q0250 ===
1. Robots are equipped with sensors to detect station energy levels.  
2. Robots move toward stations based on detected energy signals.  
3. Robots cluster around stations to match supply and robot numbers.  
4. Surplus robots autonomously stop when station capacity is met.

=== Q0251 ===
1. Robots are equipped with sensors to detect station energy output.  
2. Robots move toward stations based on detected energy signals.  
3. Robots cluster around stations to match supply and robot numbers.  
4. Surplus robots autonomously navigate to a safe shutdown zone.

=== Q0252 ===
1. Robots follow signals from stations to gather energy.  
2. Stations emit varying energy levels to attract robots.  
3. Robots move toward stronger energy signals automatically.  
4. Surplus robots stop when they reach a station.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0253 ===
A system where excess resources (like nerve cells) are initially present, but only those that receive enough support (like muscle food) survive. This ensures a balanced outcome without planning or communication, as surplus resources are naturally reduced.

=== Q0254 ===
A system where excess elements naturally adjust to balance supply and demand. Unneeded parts die off, while sufficient ones remain. This ensures a balanced distribution without planning or communication, as surplus elements can self-terminate.

=== Q0255 ===
A system where excess elements naturally reduce to match a need. Extra elements grow or develop more, but only those that receive enough survive. Those that get too little die off, ensuring a balance. This self-regulating process ensures the right number of elements remain, fitting the need without planning or counting.


---
# U58
SOURCE TEXT
The last piece of cake, a family story. We were two sisters, and there were tears every Sunday. The big one cut, and the bigger half always happened to land on her plate. Then Aunt Resi came to visit. She did not weigh anything, nor did she scold. She said one sentence, and from then on my sister cut with her tongue between her teeth and with a ruler, if there was one. For after the cut, it was I who was allowed to reach out first.

PROBLEM
Two robots of rival firms have to divide a field for harvesting between them. The parts of the field differ in value, and each robot has its own estimates, which it does not want to reveal and about which it may lie. There is no referee, no common measure and no money for compensation. Afterwards, neither of them should be able to say that by its own estimate it received less than half. There is to be only one short exchange.

PASS CRITERIA FOR A FULL SOLUTION
Required: one robot divides the field into two parts that are of equal value by its own estimate; the other one chooses the part that it prefers; the first gets the rest. So each gets at least half by its own estimate without revealing values.

FAILS IF
Referee, common measure, revealing estimates; the same robot divides and chooses; random allotment or equal area only.

KEY ELEMENTS
1. other robot choosing its part
2. robot that divides the field
3. making both parts equally valuable by its own estimate

--- LISTS ---

=== Q0256 ===
1. Robots use a physical divider to split the field into two parts.  
2. Each robot selects a part after the division is made.  
3. The divider is chosen by a random or agreed-upon method.  
4. The selection ensures neither robot feels disadvantaged.

=== Q0257 ===
1. Use a sealed-bid auction mechanism where robots submit bids without revealing their true values.  
2. Implement a random selection process to assign the field portions based on the bids.  
3. Ensure all bids are anonymized and evaluated using a neutral third-party algorithm.  
4. Require both robots to agree on the division before finalizing the allocation to prevent disputes.

=== Q0258 ===
1. A neutral, measurable reference object like a ruler or stick.  
2. A single, unambiguous cutting action performed by one party.  
3. A rule that the cutter must not reveal their private valuation.  
4. A procedure ensuring both parties receive at least half according to their estimates.

=== Q0259 ===
1. Use a physical divider like a ruler or string to split the field visually.  
2. Each robot marks its claimed boundary on the field with a permanent marker.  
3. The robots simultaneously reveal their marked boundaries to each other.  
4. The overlapping area is divided equally between the two robots.

=== Q0260 ===
1. Use a sealed-bid auction mechanism where each robot submits a bid for the entire field.  
2. The field is divided into equal-area segments with distinct value markers for fair allocation.  
3. A third-party neutral observer randomly selects segments to assign to each robot.  
4. Both robots agree to publicly disclose their bids after the division is completed.

=== Q0261 ===
1. A neutral third party cuts the cake into two pieces.  
2. Each party selects a piece without knowing the other's valuation.  
3. The cutter is incentivized to divide evenly to avoid unfairness.  
4. The selection process ensures both feel their share is at least half.

=== Q0262 ===
1. Robots use a divider-chooser method with hidden valuations.  
2. One robot cuts the field into two parts based on its own estimate.  
3. The other robot selects first to ensure fairness.  
4. A prearranged rule prevents either from claiming unfair division.

=== Q0263 ===
1. A trusted third party makes a single statement to enforce the division.  
2. The third party ensures each robot receives at least half of the field's value.  
3. The division is carried out based on the third party's impartial judgment.  
4. The robots agree to accept the division without further dispute.

=== Q0264 ===
1. Use a physical divider like a string or line to split the field visually.  
2. Each robot marks its claimed boundary on the field with permanent markers.  
3. The robots simultaneously reveal their marked boundaries without discussion.  
4. The actual division is determined by the overlap or intersection of their marked areas.

=== Q0265 ===
1. A physical divider that splits the field into two equal halves.  
2. A method for each robot to secretly submit their value estimates.  
3. A rule that allows one robot to choose which half to take first.  
4. A mechanism to ensure both robots believe their share is at least half.

=== Q0266 ===
1. Use a physical divider like a ruler or string to split the field.  
2. Each robot marks its claimed boundary on the field.  
3. The robots simultaneously reveal their marked boundaries.  
4. The overlapping area is divided equally between both robots.

=== Q0267 ===
1. Use a sealed-bid auction mechanism where each robot submits a bid for the entire field.  
2. Assign the field based on the bids, ensuring no robot can claim a portion they didn’t bid for.  
3. Use a third-party validator to check bids for consistency and prevent collusion.  
4. Implement a post-auction review to verify that neither robot feels they got less than half.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0268 ===
A method ensures fair division by using a single, trusted action to prevent bias. The key is a neutral step that forces both parties to accept the division as fair, preventing claims of receiving less than half. It relies on mutual agreement and a structured process to ensure equity without revealing private valuations.

=== Q0269 ===
A method ensures fair division by using a trusted third party to enforce a division that prevents either party from claiming unfairness. The third party's single statement enforces a rule that guarantees each receives at least half, based on the third party's impartial judgment.

=== Q0270 ===
A method ensures fair division by using a reference point (like a ruler) to enforce equal shares. The key is a single, unambiguous action that prevents bias, ensuring neither party can claim unfairness later. It relies on a neutral, measurable step to guarantee equality without revealing private estimates.


---
# U19
SOURCE TEXT
Kalahari, observation post 4. Twelve meerkats are digging with their heads in the sand. One stands on a bush. It is not looking at us; it peeps, softly, every few seconds, on and on. The diggers do not even raise their heads. At 9:40 the lookout climbs down, and the peeping ends. At once two heads come up, eyes to the sky. A little later another animal is on the bush, the soft sound is there again, and the digging goes on.

PROBLEM
Workers in a tunnel rely on a gas detector that sounds a siren when gas appears. Last month the detector was broken for a week, and nobody noticed, for a broken detector is just as silent as a working one in clean air. The workers can hear the device but not see it, and they have no time to check it. Radio and a second detector are not available. Loudspeaker and electronics of the device may be changed.

PASS CRITERIA FOR A FULL SOLUTION
Required: the device gives a soft regular sound as long as it is working (tied to actual working order) and the air is clean; if the sound stops, the workers know that there is no protection and react/leave. Stating that the sound is made only while the detector works, or that it stops when the detector fails, is enough; how the circuit does this is optional. The siren for gas stays clearly different or the stop itself is the alarm.

FAILS IF
Only a louder siren; a second detector; checks by people; a sign that is only visible; a sound only when a fault is detected by the broken device itself.

KEY ELEMENTS
1. quiet regular sound while the device works
2. workers noticing silence and becoming careful

--- LISTS ---

=== Q0271 ===
1. Install a visible alarm light that flashes when the gas detector sounds the siren.  
2. Place the gas detector in an accessible location near the tunnel entrance.  
3. Train workers to listen for the siren and check the detector every hour.  
4. Use a secondary detector with a visible warning signal in a different location.

=== Q0272 ===
1. Install a visible gas alarm indicator near the detector.  
2. Place the detector in a fixed, accessible location.  
3. Train workers to check the detector’s visual and auditory signals.  
4. Establish a routine inspection schedule for the detector.

=== Q0273 ===
1. Install a siren that emits a distinct sound when gas is detected.  
2. Place the siren in a location where it is audible but not visible.  
3. Ensure the siren is connected to the gas detection system.  
4. Train workers to listen for the siren and respond immediately.

=== Q0274 ===
1. Install a visible, audible alarm system near the gas detector.  
2. Train workers to check the detector's status daily despite the siren.  
3. Place the detector in a location where it can be seen and heard by all workers.  
4. Implement a routine schedule for manual gas checks using portable detectors.

=== Q0275 ===
1. Install a visible, audible alarm near the tunnel entrance.  
2. Train workers to check the detector's status daily.  
3. Place a backup detector in a visible location.  
4. Implement a routine inspection schedule for the device.

=== Q0276 ===
1. Install a visible, audible alarm near the tunnel entrance.  
2. Train workers to check the detector weekly manually.  
3. Place a secondary detector at the far end of the tunnel.  
4. Schedule daily maintenance checks for the detector system.

=== Q0277 ===
1. Silent siren alerts when gas is detected.  
2. Lookout positions to monitor for signs of trouble.  
3. Regular checks by workers despite detector failure.  
4. Emergency procedures for immediate response to alerts.

=== Q0278 ===
1. Install a vibration sensor near the detector to alert workers when it is active.  
2. Place a loudspeaker nearby to amplify the detector’s silent alerts.  
3. Train workers to check the detector’s vibration pattern regularly.  
4. Use a secondary device to monitor gas levels and trigger alarms.

=== Q0279 ===
1. Install a siren that sounds when gas is detected.  
2. Place the siren in an audible location away from the tunnel.  
3. Train workers to listen for the siren during shifts.  
4. Regularly test the siren to ensure it functions properly.

=== Q0280 ===
1. Install a visible alarm light that flashes when the detector sounds the siren.  
2. Place the detector in an accessible location near the tunnel entrance.  
3. Train workers to check the detector's visual and auditory signals regularly.  
4. Use a secondary, audible alarm system connected to the main detector.

=== Q0281 ===
1. Install a visible warning light on the detector.  
2. Train workers to listen for unusual silence in the tunnel.  
3. Place the detector in a fixed, accessible location.  
4. Establish a routine check schedule for the device.

=== Q0282 ===
1. Install a visible, audible alarm near the tunnel entrance.  
2. Train workers to check the detector weekly manually.  
3. Place a secondary detector in a separate location.  
4. Implement a rotation schedule for detector maintenance.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0283 ===
A system uses a sensor to detect a condition and triggers a warning signal. The signal is audible but not visible, ensuring detection even if the sensor is not visible. This works because the warning is heard, compensating for the lack of visual confirmation.

=== Q0284 ===
A system uses a silent alert to notify when a condition occurs, relying on the presence of a detectable signal that is not visible but audible. The alert works by triggering a sound when the condition is met, ensuring awareness even if the source is not visible.

=== Q0285 ===
A system uses a silent alert to signal danger. When the alert is triggered, it indicates a problem, and the system relies on the presence of the alert to detect issues, even if the system itself is not visible or audible otherwise.


---
# U25
SOURCE TEXT
The bean that always knew. We laid the pot on its side, and by the evening the root had bent downward. Then the teacher showed us the tip under the microscope. In some cells there were grains, dark and heavy like marbles in a box. We turned the slide, and they rolled slowly to the other wall and lay there. "The cell feels where they are lying," she said. "That side is down." Without the tip, the root grew on straight and stupid.

PROBLEM
A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.

PASS CRITERIA FOR A FULL SOLUTION
Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.

FAILS IF
Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.

KEY ELEMENTS
1. balls moving to the lowest side
2. pad that is pressed showing the direction of the lean
3. loose balls in the housing

--- LISTS ---

=== Q0286 ===
1. Pressure-sensitive pads track movement inside the housing.  
2. Solid objects align with the direction of lean for reference.  
3. Contacts record pressure changes over time for data storage.  
4. Regular calibration ensures accuracy as the pole shifts.

=== Q0287 ===
1. Heavy particles in a fluid medium settle under gravity.  
2. Container with openings to allow particle movement.  
3. Pressure-sensitive pads detect particle position.  
4. Housing protects system from environmental damage.

=== Q0288 ===
1. Pressure pads detect where objects settle under gravity.  
2. Objects are placed on the inside of the housing.  
3. Gravity causes objects to align with the direction of the tilt.  
4. Sensor reads pressure changes to determine lean direction.

=== Q0289 ===
1. Pressure pads detect weight distribution inside the housing.  
2. Solid objects settle toward gravity to indicate direction.  
3. Pads record where objects settle relative to the housing.  
4. Data is used to determine lean direction and angle.

=== Q0290 ===
1. Embed small weights in the housing to detect tilt direction.  
2. Use pressure pads to sense gravitational pull on the weights.  
3. Arrange weights so they shift when the housing tilts.  
4. Record weight movement to determine lean angle and direction.

=== Q0291 ===
1. Pressure-sensitive pads detect tilt changes inside the housing.  
2. Conductive gel transfers signals between pads and a central circuit.  
3. Encased microcontroller processes tilt data and stores it.  
4. Waterproof seal protects internal components from moisture.

=== Q0292 ===
1. Embed small objects in the housing to mark the direction of gravity.  
2. Use pressure-sensitive pads to detect movement of the objects.  
3. Align the housing so that objects settle toward the bottom when tilted.  
4. Record the position of the objects to determine the tilt direction and angle.

=== Q0293 ===
1. Embed pressure pads in the housing to detect weight distribution.  
2. Use small solid objects that roll toward the heavier side.  
3. Measure the distance traveled by the objects to calculate angle.  
4. Record direction based on where the objects settle.

=== Q0294 ===
1. Embed small objects in the housing to mark the direction of gravity.  
2. Use pressure-sensitive pads to detect movement of the objects.  
3. Arrange objects so they roll toward the bottom of the housing.  
4. Record the positions of the objects to determine the tilt direction.

=== Q0295 ===
1. Embed small weighted objects in the housing to detect tilt direction.  
2. Use pressure-sensitive pads to measure force distribution changes.  
3. Arrange contacts to trigger signals when pressure shifts.  
4. Fix sensors to a stable base inside the housing to maintain reference.

=== Q0296 ===
1. Embed small objects in the housing to mark the direction of gravity.  
2. Use pressure-sensitive pads to detect movement of the objects.  
3. Arrange objects so they align with cardinal directions when gravity acts.  
4. Record the positions of objects to determine the lean direction and angle.

=== Q0297 ===
1. Pressure-sensitive pads track movement inside the housing.  
2. Embedded balls roll with tilt to indicate direction.  
3. Fixed contacts record pressure changes over time.  
4. Encased components resist corrosion for long-term use.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0298 ===
The key mechanism uses a structure that detects direction through the movement of heavy particles in response to gravity, allowing the root to sense and adjust its growth direction. This works because the particles settle in response to gravitational force, indicating the direction of gravity.

=== Q0299 ===
The key mechanism involves using pressure-sensitive points to detect direction by observing where weight shifts, similar to how roots sense gravity through cell behavior. This works because objects settle in response to gravity, indicating direction.

=== Q0300 ===
The key mechanism involves using pressure-sensitive points to detect direction by observing where objects settle under gravity. This works because objects align with gravity, indicating direction through their position.
