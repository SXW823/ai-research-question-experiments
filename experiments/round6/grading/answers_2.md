# Blind grading, part 2 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U64
PROBLEM
A camera on a jolting off-road vehicle is mounted on a fast motorized joint and should keep pointing steadily at a distant target. At present, a program detects in the picture that the target has slipped and then turns the camera back. This takes a tenth of a second, but the jolts last only a twentieth. So the correction always comes too late. A faster computer and mechanical damping are ruled out. Small, cheap additional sensors may be mounted on the vehicle or camera.

PASS CRITERIA
Required: a sensor for rotation/movement (gyroscope or similar) measures the jolt directly; its signal goes straight to the joint, which turns the camera in the opposite direction by the same amount, without waiting for the image; the picture may be used for slow fine correction (optional).

FAILS IF
Faster image processing, damping; correction from the image alone; digital image stabilization afterward only.

=== Q241 ===
How it works: A rotation sensor on the camera or vehicle detects jolts in real time, and a direct connection sends signals to the motor to adjust instantly.  
Why it works: The sensor detects movement before the image is processed, allowing immediate correction without waiting for image evaluation.  
How it meets the restrictions: It uses small, cheap sensors and direct mechanical linkage, avoiding complex computations and delays.

=== Q242 ===
How it works: Use gyroscopes and accelerometers to detect motion in real time.  
Why it works: These sensors react faster than the computer can process images, providing immediate feedback to adjust the camera.  
How it meets the restrictions: They are small, cheap, and can be mounted on the vehicle or camera without major modifications.

=== Q243 ===
How it works: Use gyroscopes and accelerometers mounted on the camera to detect motion in real time.  
Why it works: These sensors quickly sense head (and vehicle) movement, allowing immediate adjustment before the image blurs.  
How it meets the restrictions: They are small, cheap, and can be mounted without major changes to the vehicle or camera.

=== Q244 ===
How it works: A rotation sensor on the camera or vehicle detects jolts in real time, and a direct connection sends signals to the motor to adjust immediately.  
Why it works: The system acts without waiting for image evaluation, using mechanical damping and sensor feedback to counteract jolts instantly.  
How it meets the restrictions: It uses small, cheap sensors and avoids complex computations, ensuring fast response within the 20-millisecond jolt duration.

=== Q245 ===
How it works: A rotation sensor on the camera or vehicle detects jolts in real time, and a direct connection sends signals to the motor to adjust instantly.  
Why it works: Immediate response to jolts prevents the camera from missing the target, as it acts without waiting for image processing.  
How it meets the restrictions: Uses small, cheap sensors and direct mechanical linkage, avoiding complex computations or delays.

=== Q246 ===
How it works: Use inertial measurement units (IMUs) on the camera to detect vehicle jolts in real-time. The IMUs measure acceleration and orientation, allowing the camera to predict and adjust before the jolt occurs.  
Why it works: IMUs provide fast, accurate data on motion, enabling proactive adjustments that counteract jolts before they cause the target to slip.  
How it meets the restrictions: IMUs are small, cheap, and easy to install, fitting within the vehicle and camera constraints without requiring major modifications.

=== Q247 ===
How it works: Use inertial measurement units (IMUs) on the camera to track orientation in real-time.  
Why it works: IMUs provide continuous feedback on acceleration and rotation, allowing the camera to adjust before the jolt occurs.  
How it meets the restrictions: IMUs are small, cheap, and can be mounted without altering the vehicle's structure.

=== Q248 ===
How it works: Use inertial measurement units (IMUs) on the camera to detect rapid movements and predict the target's position before it shifts.  
Why it works: IMUs track acceleration and rotation, allowing the camera to adjust in anticipation of jolts, not just after they occur.  
How it meets the restrictions: IMUs are small, cheap, and add minimal weight, fitting the constraints of the problem.

=== Q249 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement. Direct connection from the sensor to the motor allows immediate adjustment.  
Why it works: The sensor detects jolts instantly, and the direct connection ensures the motor responds without delay, counteracting the movement before the image is affected.  
How it meets the restrictions: It uses small, cheap sensors and avoids complex systems, fitting within the constraints of cost, size, and speed.

=== Q250 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement. Direct connection from the sensor to the motor allows immediate adjustment.  
Why it works: The sensor detects jolts instantly, triggering the motor to turn the camera before the image is processed, matching the speed of the jolt.  
How it meets the restrictions: It uses small, cheap sensors and direct wiring, avoiding complex systems and meeting the need for speed.

=== Q251 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement. Direct connection from the sensor to the motor allows immediate adjustment.  
Why it works: The sensor detects jolts instantly, triggering the motor to turn the camera before the image is blurred. The short response time matches the jolt duration.  
How it meets the restrictions: Uses small, cheap sensors; no waiting for image evaluation; avoids complex systems.

=== Q252 ===
How it works: Use gyroscopes and accelerometers to detect motion in real time.  
Why it works: These sensors react faster than the computer, detecting jolts before the image blurs.  
How it meets the restrictions: They are small, cheap, and can be mounted on the vehicle or camera.


---
# U21
PROBLEM
Three hundred robots work in a harbor among robots of other firms and should let only members of their own group into the depot. A fixed password was stolen within days. There is no central computer, no internet, and no fixed secret can be kept for long. The robots of the group meet each other in pairs dozens of times a day and can then exchange a few numbers at close range. Strangers meet them only rarely.

PASS CRITERIA
Required: each robot carries a code/set of numbers; at meetings, members exchange and mix or average them, so that all have nearly the same code; the code changes gradually (drift/small random changes) and stays common through constant mixing; at the depot, it is compared, and only a sufficiently similar code is admitted. Handing on a regularly renewed code from robot to robot at meetings, only to robots that show the current or a recent code, also counts as exchange and mixing. Excluding robots with an outdated code is a consequence, optional.

FAILS IF
Fixed password; central server; individual lists of all members only; code that changes separately in each robot without mixing or handing on; a new code that has to come from a central place.

=== Q253 ===
How it works: Robots use quantum key distribution (QKD) to securely exchange passwords. Each pair of robots generates a unique quantum key during their meetings, which is used to encrypt their shared password.  
Why it works: QKD ensures that any eavesdropping attempt would disturb the quantum state, alerting the robots to potential breaches.  
How it meets the restrictions: No central computer or internet is needed. Keys are generated locally and discarded after use, ensuring no fixed secret is kept.

=== Q254 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared code that drifts slowly.  
Why it works: The shared code evolves gradually, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet is needed; numbers are exchanged in person, ensuring security through frequent, small interactions.

=== Q255 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared code that drifts slowly.  
Why it works: The shared code evolves gradually, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet is needed; numbers are exchanged in pairs, and the code changes slowly, adapting to the group's interactions.

=== Q256 ===
How it works: Robots use temporary, one-time password tokens generated by a secure, decentralized chip that changes every time they interact.  
Why it works: The tokens are unique to each interaction and cannot be reused, making them resistant to theft or replication.  
How it meets the restrictions: No central computer or internet is needed; tokens are exchanged physically and expire after use, ensuring no fixed secret is retained.

=== Q257 ===
How it works: Robots use a common code that changes slowly, shared through meetings where they exchange and mix numbers. When a robot's code differs too much from the group's, it is refused entry.  
Why it works: The slowly changing code ensures long-term recognition of group members, while frequent meetings allow gradual synchronization. Strangers' codes would diverge over time, leading to rejection.  
How it meets the restrictions: No central computer or internet is needed. Passwords are not fixed, as codes evolve. Meetings allow secure, close-range number exchange, avoiding long-term secret storage.

=== Q258 ===
How it works: Robots use a common code that changes slowly, shared through meetings where they exchange and mix numbers. When a robot's code differs too much from the group's, it is refused.  
Why it works: The slow-changing code ensures consistency without a central authority, while regular meetings allow secure, close-range number exchange.  
How it meets the restrictions: No internet or central computer is needed. Passwords are not fixed, and meetings limit exposure to strangers, ensuring security and compliance with the environment.

=== Q259 ===
How it works: Robots use a dynamic, pairwise exchange of unique, time-varying numerical codes during meetings. Each robot generates a new code daily, which is shared with paired robots.  
Why it works: The changing codes prevent memorization or theft, as the password is never fixed. Pairwise exchanges ensure only known robots can access the depot.  
How it meets the restrictions: No central system or internet required. Codes are short-lived, avoiding long-term secrets. Rare stranger meetings minimize unauthorized access.

=== Q260 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared, evolving code.  
Why it works: The common code drifts slowly, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet required; code changes gradually, resisting theft.

=== Q261 ===
How it works: Robots use temporary, one-time-use cryptographic keys generated during each pair meeting, exchanged via close-range communication.  
Why it works: Each key is valid only for one interaction, ensuring only known pairs can access the depot, preventing unauthorized access.  
How it meets the restrictions: No central computer or internet required. Keys are ephemeral, resistant to theft, and rely on physical proximity for secure exchange.

=== Q262 ===
How it works: Robots use a dynamic, ever-changing numerical code generated by a decentralized algorithm, updated frequently based on pairwise interactions.  
Why it works: The code changes regularly, making it hard for outsiders to guess or track. Pairwise exchanges ensure only known members can share the code.  
How it meets the restrictions: No central computer or internet required. Code updates via direct robot-to-robot communication, ensuring security without fixed secrets.

=== Q263 ===
How it works: Robots use a dynamic, ever-changing hash based on time and location, exchanged in pairs.  
Why it works: The hash changes frequently, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet needed; pairwise exchanges ensure security without fixed passwords.

=== Q264 ===
How it works: Robots use a common code that changes slowly, shared through meetings where they exchange and mix numbers. When a robot's code differs too much from the group's, it is refused access.  
Why it works: The slow-changing code ensures consistency among group members, while regular meetings allow secure, close-range number exchange. Strangers rarely meet, reducing the risk of code theft.  
How it meets the restrictions: No central computer or internet is needed. Passwords are not fixed, avoiding long-term secrecy. Meetings enable secure, low-risk communication.


---
# U36
PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

=== Q265 ===
How it works: Sensors transmit messages in batches, spaced 3 seconds apart.  
Why it works: The faulty device can only destroy one message every 3 seconds, so batched transmission ensures at least some messages survive.  
How it meets the restrictions: Batching respects the 3-second delay, uses no external devices, and aligns with exact clocks.

=== Q266 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The receiver can process multiple messages simultaneously, and the 3-second gap ensures the faulty device cannot destroy all messages in the batch.  
How it meets the restrictions: Batch transmission avoids random timing issues, and the 3-second delay aligns with the faulty device’s reset time, preventing message loss.

=== Q267 ===
How it works: Sensors transmit messages in batches, spaced 3 seconds apart.  
Why it works: The faulty device can only destroy one message every 3 seconds, so batched transmission ensures at least some messages survive.  
How it meets the restrictions: Batching respects the 3-second delay, avoids modifying the device, and uses exact clocks for synchronization.

=== Q268 ===
How it works: Sensors agree on a single moment to send their message. All messages are sent simultaneously, ensuring the faulty device is overwhelmed and cannot process them all.  
Why it works: By sending all messages at once, the device is flooded with messages, making it impossible to destroy all of them due to its three-second cooldown.  
How it meets the restrictions: Messages are sent as a single batch, adhering to the one agreed moment. The device cannot be removed or fooled, and all sensors use exact clocks to synchronize.

=== Q269 ===
How it works: Sensors agree on a single moment to send their message. All messages are sent simultaneously, ensuring the faulty device is overwhelmed and cannot process them all.  
Why it works: Sending messages at the same time reduces the rate at which the device can destroy them, as it only has three seconds between each destruction.  
How it meets the restrictions: All sensors use exact clocks to synchronize, ensuring messages are sent at the agreed moment. The device cannot be removed or fooled, so the solution relies on timing and coordination.

=== Q270 ===
How it works: Sensors transmit messages in batches, spaced 3 seconds apart.  
Why it works: The faulty device can only destroy one message every 3 seconds, so batched transmission ensures at least some messages survive.  
How it meets the restrictions: Batching respects the 3-second delay, avoids modifying the device, and uses exact clocks for timing.

=== Q271 ===
How it works: Sensors agree on a single moment to send their message. At that moment, all send simultaneously. The device, needing three seconds between destructions, cannot blot out all messages.  
Why it works: Simultaneous sending overwhelms the device’s destruction cycle, leaving some messages intact. The receiver can handle multiple messages at once.  
How it meets the restrictions: No device removal, no outshouting, no dummies. All sensors use exact clocks to synchronize.

=== Q272 ===
How it works: Sensors agree on a single moment to send their message, ensuring all messages are transmitted simultaneously. The device, which takes three seconds between messages, is overwhelmed by the burst of messages, preventing it from destroying all.  
Why it works: Sending all messages at once overwhelms the faulty device, which can only process one message every three seconds. With a thousand messages sent simultaneously, the device cannot destroy all, reducing losses.  
How it meets the restrictions: All sensors use exact clocks to synchronize, adhering to the requirement. The solution does not remove, outshout, or fool the device, staying within constraints.

=== Q273 ===
How it works: Sensors agree on a single moment to send their message. At that moment, all send simultaneously. The device, needing three seconds between destructions, cannot blot out all messages.  
Why it works: Mass transmission overwhelms the device’s destruction rate. It can only destroy one message every three seconds, so most messages survive.  
How it meets the restrictions: All sensors use exact clocks to synchronize. No device is removed or fooled. Messages are sent in one agreed moment, meeting the single message and three-second constraints.

=== Q274 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batched transmission avoids overlap.  
How it meets the restrictions: Batching ensures no message is sent within 3 seconds of another, preventing destruction. All sensors use exact clocks for precise timing.

=== Q275 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batches avoid overlap.  
How it meets the restrictions: Batch timing ensures no overlap, no external interference, and maintains exact clock synchronization.

=== Q276 ===
How it works: Sensors synchronize to send messages at one agreed moment, ensuring all transmit simultaneously.  
Why it works: The device needs three seconds between messages, so simultaneous sending avoids overlap.  
How it meets the restrictions: All sensors have exact clocks, ensuring synchronized transmission. The device cannot be fooled, and messages are sent as single messages, avoiding interference.


---
# U40
PROBLEM
A thin-walled light tube, ten meters long, serves as the arm of a crane. When it is bent, it always fails in the same way: long before the material tears, the round cross-section is squashed flat at one place, and there it kinks. The arm may become at most five percent heavier. A thicker wall over the entire length would be too heavy, a filling of foam too, and the outside diameter must stay the same. The inside of the tube is accessible during construction.

PASS CRITERIA
Required: put thin cross-walls, discs or stiffening rings inside the tube at regular intervals; they keep the cross-section round and thereby prevent flattening and kinking, with little additional weight.

FAILS IF
Thicker wall everywhere, complete filling, larger diameter; only lengthwise ribs with no support of the round shape; stronger material only.

=== Q277 ===
How it works: Insert rigid, lightweight inserts along the tube's length to prevent localized buckling.  
Why it works: The inserts reinforce critical areas, distributing stress evenly and preventing the cross-section from squashing.  
How it meets the restrictions: Inserts add minimal weight, maintain the outside diameter, and allow internal access for installation.

=== Q278 ===
How it works: Thin discs are placed at regular intervals inside the tube to prevent it from flattening.  
Why it works: The discs maintain the round cross-section by providing structural support, preventing kinking.  
How it meets the restrictions: The discs are lightweight, fit within the tube’s diameter, and do not add significant weight, adhering to the five percent weight limit.

=== Q279 ===
How it works: Thin discs are placed regularly along the tube to prevent kinking by distributing stress.  
Why it works: The discs maintain the round cross-section by resisting deformation and prevent localized squashing.  
How it meets the restrictions: The discs are thin and placed at regular intervals, keeping the outside diameter the same and avoiding excessive weight.

=== Q280 ===
How it works: Add a lightweight foam core to the tube's interior.  
Why it works: The foam core maintains the outer diameter while increasing stiffness without significant weight gain.  
How it meets the restrictions: Foam is lightweight, doesn't add much weight, keeps the outside diameter the same, and allows access to the inside for filling.

=== Q281 ===
How it works: Thin discs are placed regularly along the tube to reinforce weak points, preventing kinking by distributing stress.  
Why it works: The discs maintain the round cross-section under bending, preventing deformation and kinking by supporting the tube's structure.  
How it meets the restrictions: The discs are thin and placed regularly, keeping weight low and diameter unchanged, with access to the inside for installation.

=== Q282 ===
How it works: Thin discs are placed at regular intervals inside the tube to prevent it from squashing flat.  
Why it works: The discs maintain the round cross-section by providing structural support, preventing kinking.  
How it meets the restrictions: Discs are lightweight, fit within the tube’s diameter, and allow access for installation.

=== Q283 ===
How it works: Insert thin discs at regular intervals inside the tube to prevent flattening.  
Why it works: The discs maintain the round cross-section by resisting deformation, preventing kinking.  
How it meets the restrictions: Discs are lightweight, do not increase outer diameter, and can be installed during construction.

=== Q284 ===
How it works: Insert a flexible, high-strength fiber-reinforced polymer sleeve inside the tube, positioned over the area prone to kinking. The sleeve reinforces the tube's wall in that region.  
Why it works: The sleeve provides additional structural integrity, preventing the tube from squashing flat by distributing stress more evenly.  
How it meets the restrictions: The sleeve adds minimal weight, keeping the total weight under five percent. It does not alter the outside diameter and allows access to the inside for construction.

=== Q285 ===
How it works: Add a lightweight foam core to the tube's interior.  
Why it works: The foam core maintains the outer diameter while increasing stiffness without significant weight gain.  
How it meets the restrictions: The foam is lightweight, doesn't add excessive weight, and allows access to the inside for filling.

=== Q286 ===
How it works: Thin discs are placed regularly along the tube to prevent kinking by distributing stress.  
Why it works: The discs maintain the round cross-section by resisting deformation, preventing squashing and kinking.  
How it meets the restrictions: Discs are lightweight, do not increase overall weight, and allow access to the inside for installation.

=== Q287 ===
How it works: Insert a flexible, high-strength fiber mesh inside the tube, wrapped tightly along the length.  
Why it works: The mesh provides structural support, preventing localized buckling by distributing stress evenly.  
How it meets the restrictions: The mesh adds minimal weight, maintains the outside diameter, and allows access to the inside for installation.

=== Q288 ===
How it works: Add a lightweight foam core to the tube's interior.  
Why it works: The foam core maintains the outer diameter while increasing stiffness and distributing stress, preventing buckling.  
How it meets the restrictions: Foam is lightweight, doesn't add significant weight, keeps outer diameter the same, and allows access to the inside for filling.


---
# U46
PROBLEM
A thin metal plate in a machine hums loudly at one fixed frequency. Heavy bolts for holding it are to be put only at places which do not move during the humming, so that they neither rattle loose nor change the vibration. Where these places are cannot be calculated, since the plate has an irregular shape. Measuring instruments, cameras, lasers and touching with the hand are not available. The plate can be laid level and made to hum at will. Ordinary household materials are at hand.

PASS CRITERIA
Required: strew fine loose grains (sand, salt, sugar) on the level plate; let it hum at its frequency; grains bounce away from moving places and collect at places that do not move (nodal lines); put the bolts there.

FAILS IF
Calculation, measuring instruments, touching; placing the bolts where the grains have disappeared; bolts at the center or edge by guess.

=== Q289 ===
How it works: Attach strings to the plate at various points and tie the other ends to a fixed point. Hum the plate and observe where the strings remain taut.  
Why it works: When the plate vibrates, the strings at nodes (points of no movement) will stay taut, while those at antinodes (points of maximum movement) will loosen.  
How it meets the restrictions: Uses only household materials, no measuring instruments, and allows identifying stable points for bolt placement.

=== Q290 ===
How it works: Place the plate on a flat surface and hum it. Spread loose grains like sand or salt on the plate. The grains will settle in motionless lines where the bolts should go.  
Why it works: The humming causes the plate to vibrate. Grains settle in areas of minimal movement, indicating stable points.  
How it meets the restrictions: Uses only household materials, no measuring instruments, and identifies stable points without touching or cameras.

=== Q291 ===
How it works: Use a string and a small weight to create a pendulum. Attach the string to the plate and let the pendulum swing. The points where the pendulum swings smoothly and consistently are the stable areas.  
Why it works: The pendulum's motion is affected by the plate's shape and rigidity. Stable points do not disrupt the pendulum's swing, indicating they are fixed and do not move.  
How it meets the restrictions: No instruments or cameras are needed. Only household materials are used, and the plate can be laid level and made to hum.

=== Q292 ===
How it works: Attach strings to the plate at various points and tie the other ends to a fixed point. Hum the plate and observe where the strings remain taut.  
Why it works: The plate's vibration will cause strings over nodes (points of no movement) to stay taut, while those over antinodes (points of maximum movement) will loosen.  
How it meets the restrictions: Uses only household materials, no measuring instruments, and allows determining stable points for bolts.

=== Q293 ===
How it works: Use a piece of string and a small weight to create a pendulum. Attach the string to the plate and let the pendulum swing. The points where the pendulum swings smoothly and consistently are the stable, non-moving areas.  
Why it works: The pendulum's motion is influenced by the plate's rigidity. Stable areas allow the pendulum to swing without disturbance, indicating non-moving regions.  
How it meets the restrictions: No electronic tools or measurements are needed. It uses simple materials and relies on physical interaction with the plate.

=== Q294 ===
How it works: Place the plate on a flat surface and hum it. Use sand or salt to mark the plate where it vibrates most. The static lines where the bolts should go will appear.  
Why it works: The vibration causes the loose grains to settle in motionless areas, revealing the stable points.  
How it meets the restrictions: No instruments or touch are needed. Sand/salt are household materials. The plate is laid level and hummed as required.

=== Q295 ===
How it works: Place the plate on a flat surface and hum it. Use sand or salt to mark where the grains settle. The settled grains indicate motionless areas. Use the humming plate and settled grains to identify bolt positions.  
Why it works: Grains settle in areas with minimal vibration, indicating stable regions. The humming frequency remains constant, so settled grains show non-moving spots.  
How it meets the restrictions: No instruments or touch are needed. Grains are used, and the plate is laid level and hummed as required.

=== Q296 ===
How it works: Attach strings to the plate at various points and stretch them to form a grid. Hum the plate and observe where the strings remain taut. These points are stable and do not vibrate.

Why it works: Stable points on the plate do not vibrate, so the strings stay taut there. Vibrating areas cause the strings to loosen or break.

How it meets the restrictions: Uses household materials, no instruments, and allows identification of non-vibrating areas for bolt placement.

=== Q297 ===
How it works: Place the plate on a flat surface and hum it. Spread loose grains like sand on the plate. The grains will settle in motionless areas where the plate doesn’t vibrate.  
Why it works: Grains settle in regions of minimal vibration, indicating stable points. These areas correspond to the fixed, non-moving parts of the plate.  
How it meets the restrictions: Uses only household materials, no measuring tools, and identifies stable points without disturbing the plate.

=== Q298 ===
How it works: Attach strings to the plate at various points and tie the other ends to a fixed point. Hum the plate and observe where the strings remain taut.  
Why it works: When the plate vibrates, the strings will go slack at nodes (points of no movement). Taut strings indicate antinodes (points of maximum movement).  
How it meets the restrictions: Uses only household materials, no measuring instruments, and allows identifying stationary points for bolt placement.

=== Q299 ===
How it works: Place the plate on a flat surface and hum it. Spread loose grains like sand on the plate. The grains will settle in motionless areas where the plate doesn’t vibrate.  
Why it works: Grains settle in regions of minimal vibration, indicating stable points. These areas correspond to the fixed, non-moving places where bolts should be placed.  
How it meets the restrictions: Uses only household materials, no measuring instruments, and allows the plate to be hummed and observed.

=== Q300 ===
How it works: Place the plate on a flat surface and hum it. Use sand or salt to mark the plate where it vibrates most. The stationary points will form motionless lines where the bolts should be placed.  
Why it works: Vibrations cause loose grains to move, while motionless areas keep the grains in place. These stationary lines indicate stable points unaffected by vibration.  
How it meets the restrictions: Uses only household materials, no instruments, and allows manual placement of bolts after identifying stable areas.


---
# U50
PROBLEM
A stream with plenty of water falls two meters on its way past a farm. The farm lies twenty meters above the stream and needs a small part of that water. Electricity, fuel, animals, water wheels and people at work are ruled out. Pipes, simple valves which open or close by the flow of water, and a sturdy closed vessel are available. A pipe laid directly from the stream to the farm naturally stays empty.

PASS CRITERIA
Required: let water run fast down a sloping pipe; a valve closes suddenly (by the flow itself), the moving water produces a short pressure surge; the surge pushes a small part through a one-way valve into the vessel/riser pipe up to the farm; then the first valve opens again and the cycle repeats; the greater part of the water flows away.

FAILS IF
Pump with motor, water wheel, people; siphon or pipe claimed to lift water above the source without a surge; one-time surge with no one-way valve or repetition.

=== Q301 ===
How it works: A siphon is built from the stream to the farm, using the elevation difference. Water is drawn into the siphon at the higher elevation, flows through a closed vessel, and exits at the lower elevation.

Why it works: The siphon uses the potential energy of the water at 20 meters to create a continuous flow, pushing water through the vessel and into the farm.

How it meets the restrictions: It uses only pipes, a closed vessel, and simple valves. No electricity or external power is needed, and it operates naturally with the water's motion.

=== Q302 ===
How it works: A closed vessel is filled with water from the stream, then sealed and transported to the farm. Water is released through a pipe to the farm, using the height difference to generate pressure.  
Why it works: The potential energy from the 20-meter elevation difference is converted to pressure, driving water through the pipe.  
How it meets the restrictions: No electricity or fuel is used. Pipes and valves are used, and the vessel is closed and sturdy, keeping the pipe empty when not in use.

=== Q303 ===
How it works: A sloping drive pipe channels water from the stream to a closed vessel. A one-way valve allows water to flow into the vessel. A valve closes suddenly when flow stops, creating a pressure surge that forces a small part of the water through a second one-way valve to the farm.  

Why it works: The pressure surge from the sudden closure of the valve uses the potential energy of the two-meter drop to push water through the system.  

How it meets the restrictions: Uses pipes, valves, and a closed vessel. No electricity or external fuel. Water is directed through a one-way valve, ensuring only the needed small part reaches the farm.

=== Q304 ===
How it works: A closed vessel is filled with water from the stream, then sealed and transported to the farm. Water is released through a valve into a pipe that leads to the farm.  
Why it works: The vessel stores potential energy from the height difference, allowing water to be delivered when needed without continuous flow.  
How it meets the restrictions: No electricity or fuel is used. Pipes and valves are used as specified. The vessel is closed and sturdy, and the pipe remains empty when not in use.

=== Q305 ===
How it works: A closed vessel is filled with water from the stream, then sealed and transported to the farm. The vessel is connected to a pipe that leads to the farm, where the water is released under pressure.  
Why it works: The vessel stores potential energy from the water's height, converting it to kinetic energy as the water flows through the pipe.  
How it meets the restrictions: No electricity or fuel is used. Pipes and valves are used to control flow. The vessel is closed and sturdy, and the pipe remains empty when not in use.

=== Q306 ===
How it works: A pipe is sloped from the stream to the farm, with a one-way valve at the farm. When water flows down, it pushes the valve open, allowing a small part to reach the farm. The valve closes when the flow stops, preventing backflow.

Why it works: The slope creates a fast flow, generating pressure that opens the valve. The one-way valve ensures only the needed water reaches the farm, and the closed vessel maintains pressure without leaks.

How it meets the restrictions: Uses pipes and valves, no electricity or fuel. The system relies on natural water flow, and the closed vessel prevents water from escaping. The pipe stays empty when not in use, as required.

=== Q307 ===
How it works: A pipe is sloped to allow fast flow from the stream to the farm. A one-way valve directs a small part of the water to a closed vessel above the stream. When the vessel fills, it creates pressure that pushes water through a valve to the farm.  
Why it works: The fast flow in the sloping pipe creates pressure, which forces water into the vessel. The vessel's pressure then drives water through the valve to the farm.  
How it meets the restrictions: Uses pipes, valves, and a closed vessel. No electricity or external power, and the pipe stays empty when not in use.

=== Q308 ===
How it works: A sloping drive pipe channels water from the stream to a closed vessel. A one-way valve allows water to flow into the vessel. A valve closes suddenly when water flows, creating a pressure surge that forces a small part of the water through a second one-way valve to the farm.  
Why it works: The pressure surge from the suddenly closed valve drives water through the second valve, utilizing the potential energy of the two-meter drop.  
How it meets the restrictions: Uses pipes, valves, and a closed vessel; no electricity or fuel; water is directed through a one-way valve, ensuring only a small part reaches the farm.

=== Q309 ===
How it works: A closed vessel is filled with water from the stream and sealed. The vessel is placed at the farm level, and as the stream flows past, it fills the vessel. When the vessel is full, water is released through a valve into a pipe leading to the farm.

Why it works: The vessel acts as a reservoir, storing water from the stream. As the stream flows, it fills the vessel, and once full, the stored water is released to the farm, utilizing the natural flow without external power.

How it meets the restrictions: Uses only a closed vessel and simple valves, no electricity or external fuel. The pipe from the stream to the farm remains empty, as required.

=== Q310 ===
How it works: A pipe is sloped from the stream to the farm, with a one-way valve at the farm. When water flows down, it pushes the valve open, allowing a small part to reach the farm. The remaining water continues down the pipe.

Why it works: The slope creates a fast flow, and the one-way valve ensures only a small part is directed to the farm. The valve opens as water flows, allowing controlled delivery.

How it meets the restrictions: Uses pipes and valves, no electricity or fuel. The vessel is not needed as the pipe stays empty when not in use. The solution is simple and relies on gravity and water flow.

=== Q311 ===
How it works: A sloping drive pipe channels water from the stream to a closed vessel. A one-way valve allows water to flow into the vessel. A valve closes suddenly, creating a pressure surge that forces a small part of the water through a second one-way valve to the farm.  
Why it works: The pressure surge from the sudden closure pushes water through the second valve, overcoming the elevation difference.  
How it meets the restrictions: Uses pipes, valves, and a closed vessel. No electricity or external power, and the pipe stays empty when not in use.

=== Q312 ===
How it works: A closed vessel is filled with water from the stream and sealed. The vessel is placed at the farm level, and a pipe is connected to it. As the stream flows, it fills the vessel, which is then sealed. When the vessel is full, water is released through a valve into the farm.

Why it works: The vessel stores water from the stream, allowing it to be released when needed. The sealed vessel prevents water from escaping, and the pipe ensures water is directed to the farm.

How it meets the restrictions: It uses a closed vessel and pipes, no electricity or fuel, and works with the natural flow of the stream.


---
# U58
PROBLEM
Two robots of rival firms have to divide a field for harvesting between them. The parts of the field differ in value, and each robot has its own estimates, which it does not want to reveal and about which it may lie. There is no referee, no common measure and no money for compensation. Afterwards, neither of them should be able to say that by its own estimate it received less than half. There is to be only one short exchange.

PASS CRITERIA
Required: one robot divides the field into two parts that are of equal value by its own estimate; the other one chooses the part that it prefers; the first gets the rest. So each gets at least half by its own estimate without revealing values.

FAILS IF
Referee, common measure, revealing estimates; the same robot divides and chooses; random allotment or equal area only.

=== Q313 ===
How it works: One robot cuts the field into two parts, estimating their values. The other robot chooses first, ensuring it gets the more valuable part according to the first robot's estimate.  
Why it works: The cutting robot cannot know the other's valuation, so it divides the field to make both parts equally valuable in its own estimate. The choosing robot then selects the part it values more, preventing either from claiming unfairness.  
How it meets the restrictions: No referee or money is needed. Each robot acts in its own interest, and the process ensures neither can later claim they received less than half based on their own estimate.

=== Q314 ===
How it works: One robot cuts the field into two parts. The other robot chooses first, then the first robot takes the remaining part.  
Why it works: This ensures neither robot can claim to have received less than half, as the second robot chooses after seeing the division.  
How it meets the restrictions: No external referee or money is needed. The method prevents lying, as the choice ensures fairness based on the cut.

=== Q315 ===
How it works: One robot cuts the field into two parts. The other robot chooses first, then the first robot takes the remaining part.  
Why it works: This ensures neither robot can claim to have received less than half, as the second robot chooses after seeing the division.  
How it meets the restrictions: No referee, no money, and no lying required. The method guarantees fairness through choice after division, satisfying all constraints.

=== Q316 ===
How it works: One robot cuts the field into two parts, estimating their values. The other robot chooses first, ensuring it gets the part it values more.  
Why it works: The cutting robot cannot know the other's valuation, so it must estimate to balance values. The choosing robot avoids getting the lower-valued part.  
How it meets the restrictions: No referee or money is needed. Each robot keeps its valuation private, and neither can claim to have received less than half.

=== Q317 ===
How it works: Each robot selects a random point in the field and draws a line from that point to another random point, dividing the field. They then choose the part they believe is more valuable based on their own estimates.  
Why it works: The random selection ensures neither can predict the other's choice, preventing manipulation. The division is fair by their own estimates, avoiding bias.  
How it meets the restrictions: No referee, no money, no common measure. Each robot acts based on own estimate, ensuring neither can claim unfairness. Only one exchange occurs, satisfying the problem constraints.

=== Q318 ===
How it works: One robot acts as the divider, using its own estimate to cut the field into two parts. The other robot then chooses first, ensuring it gets the more valuable part according to the divider's estimate.  
Why it works: The divider has incentive to split the field as evenly as possible to avoid getting the less valuable part. The chooser benefits from selecting the better part, preventing disputes.  
How it meets the restrictions: No external referee or compensation is needed. Each robot’s estimate is private, and neither can claim to have received less than half. The single exchange ensures fairness based on the divider’s assessment.

=== Q319 ===
How it works: Each robot randomly selects a portion of the field and swaps it with the other. They then divide the remaining field equally.  
Why it works: Random selection ensures fairness, and swapping prevents bias. The final division is unbiased and avoids revealing true values.  
How it meets the restrictions: No communication beyond the swap, no money, and no referee. Each robot ends up with at least half, preventing claims of unfairness.

=== Q320 ===
How it works: Each robot selects a random point in the field and uses it to divide the field into two parts. The first robot divides the field based on its own estimate, ensuring both parts are equally valuable in its view. The second robot then chooses which part to take.  
Why it works: The random selection prevents manipulation of the division process. The first robot’s division is based on its own estimate, and the second robot’s choice ensures neither can claim to have received less than half.  
How it meets the restrictions: No referee, no common measure, no money. Each robot’s estimate is private, and the single exchange ensures fairness without revealing true values.

=== Q321 ===
How it works: Each robot selects a random point in the field and uses it to divide the field into two parts. The first robot divides the field based on its own estimate, ensuring both parts are equally valuable in its view. The second robot then chooses which part to take.  
Why it works: The random selection prevents manipulation of the division, and the second robot's choice ensures neither can claim to have received less than half based on their own estimate.  
How it meets the restrictions: No referee, no money, and no common measure are needed. The process is done in one exchange, and both robots cannot prove they received less than half based on their own estimates.

=== Q322 ===
How it works: Each robot marks a point on the field based on its own estimate of value. They then swap marks and adjust their areas to include the other's mark. The final division is the average of their initial marks.  
Why it works: The average ensures neither robot ends up with less than half of the field according to their own estimate.  
How it meets the restrictions: No external measures or money are used. The process relies only on their own estimates and a single exchange, ensuring fairness and privacy.

=== Q323 ===
How it works: Each robot randomly selects a portion of the field and swaps it with the other. They then divide the remaining field equally.  
Why it works: Random selection ensures no robot can predict the other's choice, and swapping prevents bias. Equal division after swapping ensures both get at least half.  
How it meets the restrictions: No communication beyond the swap, no money, and no referee. Each robot ends up with at least half according to their own estimate.

=== Q324 ===
How it works: One robot cuts the field into two parts. The other robot selects first, ensuring it gets at least half.  
Why it works: The selection ensures the second robot cannot get less than half, as it chooses after seeing the division.  
How it meets the restrictions: No lying, no referee, no compensation. The first robot cannot claim less than half because the second robot chose after the cut.


---
# U07
PROBLEM
A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.

PASS CRITERIA
Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.

FAILS IF
Storing the finished mixture; batteries, flames; slow reaction without separation of the components.

=== Q325 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. When the button is pressed, the barrier is broken, allowing the substances to mix and release heat instantly.  
Why it works: The immediate reaction produces the required heat in two seconds, ensuring rapid heating without external power.  
How it meets the restrictions: No batteries are used, no flames are produced, and the reaction occurs only when needed, adhering to the ten-year timeframe.

=== Q326 ===
How it works: A pre-mixed, solid-state chemical compound is embedded in a heat-resistant casing. When the button is pressed, it triggers a controlled exothermic reaction, generating intense heat within two seconds.  
Why it works: The compound is designed to release heat rapidly and completely in a controlled manner, ensuring sufficient energy for rescue purposes.  
How it meets the restrictions: The reaction occurs instantly upon activation, avoiding battery drain and flame risks. The compound is non-flammable and cannot be stored, adhering to all constraints.

=== Q327 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the reaction remains dormant until needed, and the one-time mixing releases a controlled burst of heat.  
How it meets the restrictions: The button is pressed only once, using no batteries or flames, and the heat is generated instantly within two seconds.

=== Q328 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the substances don’t react until needed, and the one-time mixing releases heat quickly.  
How it meets the restrictions: The button is pressed only once, using no batteries or flames, and the heat is generated instantly within two seconds.

=== Q329 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. When the button is pressed, the barrier is broken, allowing the substances to mix and release heat instantly.  
Why it works: The mixture releases heat quickly, providing the required heating in two seconds. The one-time reaction ensures the heat is delivered once.  
How it meets the restrictions: No batteries are used, avoiding charge loss. No flames are produced, complying with safety rules. The mechanism is triggered only by the button press, limiting occupant action.

=== Q330 ===
How it works: A pre-mixed chemical compound is stored in a sealed container with a temperature-sensitive valve. When the button is pressed, the valve opens, allowing the chemicals to mix and react, generating heat.  
Why it works: The reaction is exothermic and produces a rapid, controlled burst of heat within two seconds.  
How it meets the restrictions: The chemicals are pre-mixed but remain inactive until triggered, avoiding immediate reaction. The heat is generated on demand, using no batteries or flames.

=== Q331 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. When the button is pressed, the barrier is broken, allowing the substances to mix and release heat instantly.  
Why it works: The immediate reaction produces the required heat in two seconds, meeting the heating requirement.  
How it meets the restrictions: The mixture is only activated by pressing the button, avoiding battery use and flames. The reaction is contained and occurs once, as needed.

=== Q332 ===
How it works: A pre-measured, time-release chemical mixture is stored in a sealed chamber. When the occupant presses the button, a mechanism releases the chemicals, which react instantly to generate heat.  
Why it works: The reaction is exothermic and produces sufficient heat within two seconds. The time-release mechanism ensures the reaction occurs only once.  
How it meets the restrictions: The mixture is used immediately, avoiding battery drain and fire risks. The one-time activation ensures compliance with the ten-year timeline and safety constraints.

=== Q333 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the reaction is delayed until needed, and the one-time mixing releases heat quickly.  
How it meets the restrictions: The button is pressed once, triggering a single reaction. No batteries are used, and no flames are produced. Heat is generated rapidly and only when needed.

=== Q334 ===
How it works: A pre-mixed chemical compound is stored in a sealed container with a temperature-sensitive valve. When the button is pressed, the valve opens, allowing the chemicals to react and generate heat.  
Why it works: The reaction is rapid and produces a controlled burst of heat, sufficient to warm the capsule in two seconds.  
How it meets the restrictions: The chemicals are stored separately until needed, avoiding immediate reaction. The heat is generated only when the button is pressed, complying with the no-flames and battery constraints.

=== Q335 ===
How it works: A pre-mixed, solid-state chemical compound is encapsulated in a heat-resistant, time-sensitive container. When the occupant presses the button, the compound is released and reacts instantly, generating intense heat.  
Why it works: The reaction is exothermic and rapid, providing sufficient heat in two seconds. The solid-state design ensures no external power or fuel is needed.  
How it works: The container is designed to dissolve only when the button is pressed, preventing premature reaction. It meets all restrictions by not requiring batteries, avoiding flames, and ensuring the reaction occurs only once within the specified time.

=== Q336 ===
How it works: A pre-mixed chemical compound is stored in a sealed, insulated container. When the button is pressed, a mechanical trigger releases a catalyst, initiating a rapid exothermic reaction that generates heat.  
Why it works: The catalyst initiates the reaction only when needed, allowing controlled heat generation without prior mixing.  
How it meets the restrictions: The reaction is contained and occurs instantly, avoiding battery drain and fire risks. The capsule can be reset by re-sealing the container, ensuring it works once every ten years.


---
# U73
PROBLEM
Every winter snow collects on a steep slope above a road. After weeks without an event, a huge avalanche comes down at an unpredictable moment and buries everything. Barriers, tunnels and moving the road are too expensive, and snow cannot be carried away. The road can be closed for an hour at any time. The slope is within sight of a safe place from which small explosive charges can be used.

PASS CRITERIA
Required: regularly/early trigger small avalanches on purpose, after each notable snowfall and before much snow has collected, with charges from the safe place; the road is closed beforehand and then opened again; thus a large amount never builds up.

FAILS IF
Barriers, tunnel, moving the road; only warning or waiting; a single blast after a huge amount has already collected as the regular procedure.

=== Q337 ===
How it works: Small explosive charges are placed at the top of the snow slope. They are detonated at predetermined intervals to release small avalanches, preventing the buildup of snow. When a large avalanche is imminent, a chosen time with closed road and small charge is used to trigger a controlled release.

Why it works: Small avalanches reduce snow accumulation, making large avalanches less likely. The controlled release at a safe time minimizes risk and damage.

How it meets the restrictions: It uses available resources, avoids costly infrastructure, and adheres to the one-hour road closure limit. Explosives are used safely from a visible location.

=== Q338 ===
How it works: Small explosive charges are placed on the slope. They are detonated at chosen times with closed roads and small charges, releasing controlled avalanches.  
Why it works: Controlled explosions break up the snowpack, reducing the risk of a massive, unpredictable avalanche.  
How it meets the restrictions: It uses small charges, closes the road for an hour, and avoids expensive infrastructure changes.

=== Q339 ===
How it works: Small explosive charges are placed at the top of the snow slope. They are detonated at chosen times when the road is closed and the slope is visible. This releases small avalanches that prevent a huge one from forming.  
Why it works: Small avalanches break up the snowpack, reducing the likelihood of a massive, unpredictable avalanche. The controlled releases prevent buildup and stress on the snow structure.  
How it meets the restrictions: It uses available resources, avoids costly infrastructure, and operates within the one-hour road closure window. Explosives are used safely from a visible location.

=== Q340 ===
How it works: Small explosive charges are placed on the slope. They are detonated at predetermined times, releasing controlled avalanches that prevent a large one.  
Why it works: Regular small avalanches reduce snow accumulation and weaken the slope, making it less likely for a massive avalanche to form unexpectedly.  
How it meets the restrictions: Explosions are timed to close the road for an hour, using small charges that are safe and cost-effective.

=== Q341 ===
How it works: Explosive charges are placed at strategic points on the slope. When an avalanche is detected, charges are detonated to create a controlled explosion that disrupts the snowpack and prevents a full-scale avalanche.  
Why it works: The controlled explosion weakens the snow structure, reducing the likelihood of a massive avalanche. It is precise and minimizes damage.  
How it meets the restrictions: It uses only small explosives, is done from a safe distance, and lasts no more than an hour, fitting within the allowed closure time.

=== Q342 ===
How it works: Install seismic sensors and weather stations along the slope to detect snow accumulation and potential avalanches. Use real-time data to trigger controlled explosions at predetermined intervals to break up snowpack and prevent large avalanches.  
Why it works: Explosions weaken the snowpack, reducing the risk of massive avalanches. Real-time monitoring ensures timely intervention without unnecessary detonations.  
How it meets the restrictions: No permanent structures or heavy infrastructure. Explosions are controlled and limited to safe distances. Road closure is avoided by preventing avalanches before they occur.

=== Q343 ===
How it works: Explosive charges are placed at strategic points on the slope. When an avalanche is detected, charges are detonated to create controlled, smaller explosions that break the snow into manageable pieces.  
Why it works: The explosions weaken the snow structure, reducing the size and speed of the avalanche. This prevents it from reaching the road and minimizes damage.  
How it meets the restrictions: Explosions are controlled and occur within an hour, as allowed. The solution is cost-effective and uses existing safe locations for detonation.

=== Q344 ===
How it works: Install a network of seismic and weather sensors along the slope to detect early signs of an avalanche. When detected, a remote-controlled system triggers pre-placed explosive charges to weaken the slope and create a controlled collapse, redirecting the avalanche to a safe area.  
Why it works: The system uses real-time data to predict and mitigate avalanches before they reach the road, reducing damage and ensuring safety.  
How it meets the restrictions: It avoids costly barriers and snow removal, uses existing infrastructure, and allows a short road closure for maintenance.

=== Q345 ===
How it works: Small explosive charges are placed near the snow slope. They are detonated at chosen times when the road is closed and the slope is visible. This releases small avalanches that prevent a huge one from forming.  
Why it works: Small avalanches break up the snowpack, reducing the risk of a massive, unpredictable avalanche. Detonations are timed to avoid danger and use available road closures.  
How it meets the restrictions: It uses available road closures, avoids expensive infrastructure, and relies on small charges instead of removing snow.

=== Q346 ===
How it works: Install seismic sensors and weather monitors along the slope to predict snow accumulation and avalanche risk. Use automated systems to trigger controlled explosions at optimal times to weaken the slope and prevent large avalanches.  
Why it works: The system detects early signs of instability, allowing precise timing for controlled explosions that reduce slope strength without causing major damage.  
How it meets the restrictions: No permanent structures, no moving the road, and no costly removal methods. Explosions are controlled and timed to minimize impact, with road closure limited to one hour during each event.

=== Q347 ===
How it works: Explosive charges are placed at strategic points on the slope. When an avalanche is detected, charges are detonated to create controlled, small explosions that break up the snow and redirect it away from the road.  
Why it works: The explosions fragment the snow into smaller, manageable pieces that can be safely redirected. The controlled nature of the explosions prevents large, destructive avalanches.  
How it meets the restrictions: It uses only small explosions, stays within the one-hour closure limit, and avoids costly infrastructure changes.

=== Q348 ===
How it works: Small explosive charges are placed on the slope. They are detonated at predetermined times, releasing controlled avalanches that prevent a large one from forming.  
Why it works: Regular small explosions break up the snowpack, reducing its stability and preventing a massive, unpredictable avalanche.  
How it meets the restrictions: Explosions are done at chosen times with closed roads and small charges, fitting the budget and time constraints.


---
# U17
PROBLEM
A camera is fixed to the ceiling of a windowless round hall that turns very slowly, about once a day, around a vertical axis. Through a round opening it looks straight down at a floor far below with thousands of light specks, which do not turn. Nobody knows which point in the image lies on the axis of rotation. The camera has no compass, no gyroscope and no map of the specks, and the specks all look alike. It can store images and has a whole night of time.

PASS CRITERIA
Required: take pictures over a longer time and compare them (or a long exposure); specks appear to move along circular arcs; the point that stays still, or the common center of all arcs, is the axis of rotation.

FAILS IF
Compass, gyroscope, known map; a single picture; taking the image center or the brightest speck.

=== Q349 ===
How it works: The camera takes sequential images of the specks and calculates the relative motion between them. Since the hall rotates slowly, the specks that appear to move in a circular pattern are identified as the ones that stay still relative to the floor. The center of this circular motion is the axis of rotation.

Why it works: The specks are fixed relative to the floor, so their apparent motion in the images reveals the rotation direction and axis. The camera can detect the consistent circular movement of the specks, which indicates the axis.

How it meets the restrictions: It uses only the specks' motion, no external references, and stores images to analyze motion over time, satisfying all constraints.

=== Q350 ===
How it works: The camera takes continuous images, tracking the movement of light specks over time. It identifies specks that return to the same position in consecutive images, indicating they are on the rotation axis.  
Why it works: Specks not on the axis move in circular paths, while those on the axis remain stationary. By analyzing speck movement, the camera determines the axis.  
How it meets the restrictions: No external devices or maps are needed. It uses only the specks' natural motion and stores data over time to calculate the axis.

=== Q351 ===
How it works: The camera takes pictures over a long time, capturing arcs described by the specks due to the hall's slow rotation. A point on the axis of rotation remains stationary.  
Why it works: The specks' arcs form concentric circles, and the stationary point is the axis. By analyzing the arcs, the camera identifies the central point.  
How it meets the restrictions: It uses only stored images, no external devices, and identifies the axis through pattern analysis of specks' movement.

=== Q352 ===
How it works: The camera takes continuous images, tracking the movement of light specks over time. It calculates the speck that returns to the same position in consecutive images, identifying the rotation axis.  
Why it works: The speck that remains stationary relative to the camera indicates the axis of rotation due to the slow, uniform motion of the hall.  
How it meets the restrictions: No compass or map is needed; the solution relies on relative motion of specks, which are indistinguishable but trackable over time.

=== Q353 ===
How it works: The camera captures images over time, tracking the movement of light specks. As the hall rotates, the specks appear to shift in a circular pattern. By analyzing the arcs formed by the specks in consecutive images, the camera identifies the axis of rotation as the line equidistant from all arcs.

Why it works: The consistent rotation causes specks to trace arcs around the axis. The axis is where arcs are symmetrically distributed, allowing the camera to determine it without external references.

How it meets the restrictions: It uses only stored images, no external sensors, and identifies the axis through pattern analysis of specks, complying with all constraints.

=== Q354 ===
How it works: The camera takes sequential images over time, tracking the movement of light specks. As the hall rotates, the specks appear to shift in a consistent pattern. The camera identifies the speck that remains stationary relative to the images, which must be on the axis of rotation.

Why it works: The axis of rotation is the only point that does not move relative to the rotating hall. By analyzing the motion of specks across images, the camera can determine the stationary speck, identifying the axis.

How it meets the restrictions: It uses only the camera's ability to store images and analyze speck motion, without needing compasses, gyroscopes, or external maps.

=== Q355 ===
How it works: The camera takes pictures over a long time, capturing arcs described by the specks. It identifies the point on the axis of rotation by finding the speck that remains stationary in all images.  
Why it works: The axis of rotation is the only point that doesn’t move as the hall turns. Specks not on the axis form arcs, while the true axis point stays fixed.  
How it meets the restrictions: It uses only stored images, no external tools, and identifies the axis by analyzing speck movement, matching the problem’s constraints.

=== Q356 ===
How it works: The camera takes pictures over a long time, capturing arcs described by the specks. It identifies the point on the axis of rotation by finding the speck that remains stationary in all images.  
Why it works: The axis of rotation is the only point that doesn’t move as the hall turns. Specks not on the axis form arcs, while the correct point stays still.  
How it meets the restrictions: It uses only stored images, no external devices, and identifies the axis by analyzing speck movement, not appearance.

=== Q357 ===
How it works: The camera captures images over time, tracking the movement of light specks. As the hall rotates, the specks appear to shift in a circular pattern. By analyzing the arcs formed by the specks in successive images, the camera identifies the axis of rotation as the center of these arcs.

Why it works: The rotation causes specks to trace arcs around the axis. The center of each arc corresponds to the axis. By finding the common center of all arcs, the camera determines the axis.

How it meets the restrictions: It uses only stored images, no external devices, and relies on speck movement, which is observable without needing to identify specific points.

=== Q358 ===
How it works: The camera takes sequential images of the specks, tracking their positions over time. It identifies specks that remain in the same relative position across images, which must be on the axis of rotation.  
Why it works: The hall rotates once a day, so specks on the axis stay still relative to the camera. Others move in circular paths. By detecting stationary specks, the camera determines the axis.  
How it meets the restrictions: It uses only the specks, no external tools, and stores images over a night to track movement.

=== Q359 ===
How it works: The camera takes sequential images of the specks, tracking their positions over time. It identifies specks that remain in the same relative position across images, indicating they are on the axis of rotation.  
Why it works: The hall rotates once a day, so specks on the axis stay still relative to the camera. Others move in circular paths. By analyzing motion, the camera locates the axis.  
How it meets the restrictions: It uses only the specks' motion, no external tools, and doesn't require knowing which speck is where.

=== Q360 ===
How it works: The camera takes pictures over a long time, capturing arcs described by the specks. It identifies the point on the axis of rotation by finding the speck that remains stationary in all images.  
Why it works: The axis of rotation is the only point that doesn’t move as the hall turns. The speck that stays still is the axis.  
How it meets the restrictions: It uses only stored images, no compass, no map, and no external references, relying on the natural motion of the specks.


---
# U57
PROBLEM
Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.

PASS CRITERIA
Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.

FAILS IF
Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.

=== Q361 ===
How it works: Sync the two records by aligning their time scales using a known reference date when both stations were synchronized. Adjust the second station's clock to match the first's by calculating the offset based on the difference in recorded dates.  
Why it works: Aligning the time scales ensures both records are in the same time frame, allowing accurate comparison and merging.  
How it meets the restrictions: It uses only existing data and does not alter the original records, preserving the integrity of the measurements.

=== Q362 ===
How it works: Sync the two records by aligning their time scales using a known reference point, such as a shared astronomical event or a reliable external time source. Adjust the second station's recorded time to match the correct clock time.  
Why it works: Aligning the time scales ensures both records are synchronized to the same real-time basis, allowing accurate comparison and merging.  
How it meets the restrictions: Uses external references to correct the offset without altering the original data, preserving the integrity of the recordings and meeting the requirement of exact hourly alignment.

=== Q363 ===
How it works: Align the pressure records by shifting one record hour by hour until the best match is found, considering changes in pressure regardless of absolute value.  
Why it works: The consistent clock error allows identifying the shift that aligns the pressure patterns, compensating for the unknown time offset.  
How it meets the restrictions: It uses only pressure data, avoids noted events, and matches records to the hour without altering absolute values.

=== Q364 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values. Use the consistent relative changes to synchronize the two records.  
Why it works: The relative pressure patterns are the same, so aligning them based on these patterns ensures accuracy despite the time difference.  
How it meets the restrictions: It uses only relative data, avoiding absolute values. It doesn’t require knowing the exact time offset, and it works with the given data without additional events.

=== Q365 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends. Use the consistent, even rate of the faulty clock to synchronize the data.  
Why it works: The relative patterns of pressure changes are consistent over time, allowing alignment regardless of the initial offset. The even rate of the faulty clock ensures accurate synchronization.  
How it meets the restrictions: It avoids relying on absolute values, uses only relative trends, and accounts for the faulty clock's even rate, ensuring accurate merging of records.

=== Q366 ===
How it works: Align the records by shifting the second station's data hour by hour until the pressure patterns match.  
Why it works: The pressure changes follow a consistent pattern over time, so shifting the second record aligns the relative trends, compensating for the clock error.  
How it meets the restrictions: It uses only the relative changes, not absolute values, and matches the pressure tunes as in the passage, ensuring no events are lost.

=== Q367 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends.  
Why it works: Pressure changes follow consistent patterns over time, allowing synchronization through relative differences rather than absolute measurements.  
How it meets the restrictions: It avoids needing exact time alignment, uses relative data to bypass the clock error, and ensures no events are double-counted.

=== Q368 ===
How it works: Align the records by shifting the second station's data hour by hour until the pressure patterns match.  
Why it works: Pressure changes follow a consistent rhythm, so shifting aligns the periodic patterns despite clock errors.  
How it meets the restrictions: It uses only relative changes, not absolute values, and matches the recorded tunes (pressure trends) without relying on noted events.

=== Q369 ===
How it works: Sync the clocks using a known time reference, like a GPS signal, to adjust the second station's clock to the correct time.  
Why it works: GPS provides an accurate time reference, correcting the offset and ensuring both stations record events at the same hour.  
How it meets the restrictions: No events were noted, so aligning clocks doesn't affect data. Devices show different pressures, but synchronized time ensures records are aligned correctly.

=== Q370 ===
How it works: Align the pressure records by shifting one record hour by hour until the best match is found, considering changes in pressure regardless of absolute value.  
Why it works: This method identifies the consistent pressure pattern, compensating for the clock error by matching relative changes, not absolute values.  
How it meets the restrictions: It uses only pressure data, avoids noting events, and aligns records without altering the original measurements.

=== Q371 ===
How it works: Align the pressure records by shifting one record hour by hour until the best match is found, considering changes in pressure regardless of absolute value.  
Why it works: The consistent clock error allows identification through periodic pressure patterns, while ignoring absolute values focuses on relative changes, compensating for different initial settings.  
How it meets the restrictions: Shifting hourly ensures exact hourly alignment, and ignoring absolute values avoids needing precise initial conditions, meeting the no-event-note requirement.

=== Q372 ===
How it works: Align the records by shifting the second station's data hour by hour until the pressure patterns match.  
Why it works: Pressure changes follow a consistent rhythm, so shifting aligns the periodic patterns despite clock errors.  
How it meets the restrictions: It uses only relative changes, not absolute values, and matches the recorded tunes (pressure trends) without relying on event notes.


---
# U26
PROBLEM
A long flexible robot arm hangs from a balloon and is to fasten itself to a lamp post somewhere within its reach. There is no camera and no distance sensor, and the position of the post is unknown. The only sensors are contact pads along the arm. The arm can bend toward any side at every point. Hooks, magnets and glue are ruled out, and the arm must hold on to the smooth post even in wind.

PASS CRITERIA
Required: the arm sweeps through space in circles or other systematic search movement until a pad touches the post; contact triggers bending toward the touched side; further contacts continue the bending, so that the arm winds around the post and holds. Winding or wrapping around the post is enough; the number of turns need not be stated.

FAILS IF
Camera, distance sensor, hooks, magnets, glue; grasping with no search movement; only pressing against the post.

=== Q373 ===
How it works: The arm uses a sweeping search movement to locate the post, curving around it with a firm hold in the wind. Contact pads detect touch, signaling the arm to adjust.  
Why it works: The sweeping movement ensures the arm finds the post, while the firm hold and curvature provide stability against wind. Contact pads allow tactile feedback without sensors.  
How it meets the restrictions: No cameras or sensors beyond contact pads. The arm bends freely, uses no hooks, magnets, or glue, and maintains a grip on the smooth post.

=== Q374 ===
How it works: The arm performs a sweeping search movement, using contact pads to detect the post. When a pad touches the post, the arm curves around it, creating a firm hold.  
Why it works: The search movement ensures the arm finds the post, and the curvature provides a secure grip. The contact pads signal the touch, triggering the bend.  
How it meets the restrictions: No cameras or sensors beyond contact pads. The arm bends naturally, avoiding hooks or adhesives, and the curvature ensures a firm hold in wind.

=== Q375 ===
How it works: The arm is equipped with adjustable tension springs at intervals. As the arm moves, the springs adjust to maintain contact with the post. When the arm reaches the post, the springs lock into place, securing the arm.

Why it works: The springs provide the necessary force to hold the arm against the smooth post, even with wind. The adjustable tension allows the arm to adapt to the post's position and surface.

How it meets the restrictions: No external sensors or cameras are needed. The springs allow bending and adjust to the post's location. The mechanical grip holds securely without using hooks, magnets, or glue.

=== Q376 ===
How it works: The robot arm uses tactile sensors to detect contact with the lamp post. Once contact is made, it adjusts its bending to wrap around the post, using the flexibility of the arm to secure itself.  
Why it works: The arm's ability to bend and adjust allows it to find and grip the post through touch, ensuring a firm hold even in wind.  
How it meets the restrictions: No external sensors or tools are used, and the arm's flexibility allows it to reach and secure the post without hooks, magnets, or glue.

=== Q377 ===
How it works: The arm uses tactile sensors to detect the lamp post. It moves randomly, adjusting its shape to find the post. Once contact is made, it curls around the post using its flexibility.

Why it works: The arm's ability to bend and adjust allows it to navigate toward the post. Tactile feedback helps it identify the post's location, and curling around it provides a secure grip.

How it meets the restrictions: No cameras or sensors beyond tactile pads. It uses natural flexibility to wrap around the post, avoiding hooks, magnets, or glue. The grip is strong enough to hold in wind.

=== Q378 ===
How it works: The arm performs a sweeping search movement, using contact pads to detect the post. Once contact is made, the arm curves around the post, using the contact signal to guide the bend.  
Why it works: The search movement ensures the arm finds the post through tactile feedback. The curvature creates a firm hold, and the contact pad signal stops the search, directing the arm to wrap securely.  
How it meets the restrictions: No cameras or sensors beyond contact pads. The arm bends naturally, avoiding hooks or glue. The wrap provides a firm hold in wind.

=== Q379 ===
How it works: The arm uses a series of weighted, spring-loaded clamps along its length. When the arm reaches the lamp post, the clamps engage by spring force, gripping the post securely.  
Why it works: The clamps provide a firm, adjustable grip that adapts to the post's shape, ensuring stability even in wind. The spring mechanism allows for automatic engagement without external power.  
How it meets the restrictions: No cameras or sensors are needed. Clamps are contact-based, compliant with no glue or hooks. The design is flexible and self-adjusting, allowing the arm to reach the post autonomously.

=== Q380 ===
How it works: The arm uses a sweeping search movement to locate the post, curving around it with a firm hold in the wind. Contact pads detect touch, signaling the arm to adjust its position.  
Why it works: The sweeping movement ensures the arm finds the post, while the firm hold maintains grip despite wind. Contact pads provide feedback without needing cameras or sensors.  
How it meets the restrictions: No hooks, magnets, or glue are used. The arm bends freely and uses only contact pads for sensing, adhering to all constraints.

=== Q381 ===
How it works: The arm uses a series of tensioned elastic segments that adjust to the post's position. As the arm moves, the elastic segments stretch and contract to maintain contact with the post.  
Why it works: The elasticity allows the arm to conform to the post's shape and maintain grip despite wind and movement. The segments distribute force evenly, ensuring a secure hold.  
How it meets the restrictions: No external sensors or attachments are needed. The elastic material allows for flexibility and adaptability, and the design avoids the use of hooks, magnets, or glue.

=== Q382 ===
How it works: The arm uses a sweeping search movement to locate the post, curving around it with a firm hold in the wind. Contact pads detect touch, signaling the arm to adjust.  
Why it works: The sweeping movement ensures the arm finds the post, while the firm hold and curvature provide stability against wind. Contact pads allow tactile feedback without sensors.  
How it meets the restrictions: No cameras or sensors beyond contact pads. The arm bends freely, uses no hooks or adhesives, and maintains a secure grip on the smooth post.

=== Q383 ===
How it works: The robot arm uses a series of contact sensors to detect when it touches the lamp post. Once contact is made, it adjusts its shape to wrap around the post using a series of controlled bends, similar to a vine finding a support.  
Why it works: The sensors allow the arm to locate the post, and the flexibility enables it to wrap around it. The wrapping provides a secure grip, holding fast even in wind.  
How it meets the restrictions: No cameras or sensors beyond the contact pads, no external attachments, and the wrapping mechanism ensures a firm hold on the smooth post.

=== Q384 ===
How it works: The arm performs a sweeping search movement, using contact pads to detect the post. Once contact is made, the arm curves around the post, using the contact signal to guide the bend.  
Why it works: The sweeping movement ensures the arm finds the post through tactile feedback. Once contact is detected, the curvature creates a firm hold, leveraging the post's smooth surface for friction.  
How it meets the restrictions: No cameras or sensors beyond contact pads. The arm bends naturally, avoiding hooks or adhesives, and the curvature provides a secure grip even in wind.


---
# U56
PROBLEM
Falling rocks strike a long straight steel rail somewhere. A guard device sits at one end of the rail and must tell how far away the impact was. Devices at other places, cameras, and radio signals are not possible, and nobody knows when a rock will fall. How loud an impact is says nothing, since rocks have different weights. The device may contain a contact sensor on the rail and a microphone in the air. Sound travels fifteen times as fast in steel as in air.

PASS CRITERIA
Required: record the arrival of the impact through steel (first) and through the air (later); measure the time difference; it grows in proportion to distance; compute the distance from it with the known speeds.

FAILS IF
Second station; loudness; needing to know the moment of impact; only one of the two sound paths.

=== Q385 ===
How it works: The guard device uses a contact sensor to detect vibration through the steel rail and a microphone to measure sound through the air. It records the time difference between the two signals.  
Why it works: Sound in steel travels 15 times faster than in air. By measuring the time delay, the device calculates the distance using the known speed ratio.  
How it meets the restrictions: It uses only available components (sensor, microphone) and does not rely on external devices or timing predictions.

=== Q386 ===
How it works: A contact sensor on the rail detects the seismic waves from the impact, while a microphone captures the sound. The time difference between the seismic wave and sound arrival is measured.  
Why it works: Seismic waves travel 15 times faster in steel than sound in air, so the contact sensor detects the impact earlier. The time difference allows calculating the distance using the known speed ratio.  
How it meets the restrictions: No external devices or cameras are needed. The system works regardless of impact loudness or timing, relying on physical wave propagation for accurate distance determination.

=== Q387 ===
How it works: The device uses a contact sensor to detect the rock impact on the rail and a microphone to capture the sound. It records the time difference between the contact sensor detecting the impact and the microphone hearing the sound.  
Why it works: Sound travels 15 times faster in steel than in air. The time difference allows calculating the distance using the speed of sound in air.  
How it meets the restrictions: No external devices or signals are needed. It relies only on the rail and air sound, working regardless of rock weight or unknown impact time.

=== Q388 ===
How it works: A contact sensor on the rail detects the seismic wave from the impact, while a microphone captures the sound. The time difference between the seismic wave and sound arrival is measured.  
Why it works: Sound in steel travels 15 times faster than in air, so the seismic wave arrives much earlier. The time difference allows calculating the distance using the known speed ratio.  
How it meets the restrictions: No external devices or cameras are needed. The system relies on the rail and air for detection, and works regardless of rock weight or loudness.

=== Q389 ===
How it works: A contact sensor on the rail detects the seismic waves from the impact, while a microphone captures the sound. The time difference between the seismic wave and sound arrival is measured.  
Why it works: Seismic waves in steel travel 15 times faster than sound in air, so the time difference allows calculating the distance using the known speed ratio.  
How it meets the restrictions: No external devices or signals are needed. The system relies on the rail and air for detection, and works regardless of rock weight or loudness.

=== Q390 ===
How it works: The guard device uses a contact sensor to detect vibration through the steel rail and a microphone to detect sound through the air. It measures the time difference between the two signals.  
Why it works: Sound travels 15 times faster in steel than in air. The time difference allows calculating the distance using the speed of sound in each medium.  
How it meets the restrictions: It relies only on the rail and air, no external devices. It doesn’t depend on rock weight or loudness, and works without knowing when the impact occurs.

=== Q391 ===
How it works: The guard device uses a contact sensor to detect vibration through the steel rail and a microphone to measure sound through the air. It records the time difference between the two signals.  
Why it works: Sound in steel travels 15 times faster than in air. The time difference allows calculating the distance using the speed of sound in both media.  
How it meets the restrictions: It uses only the rail and air, no external devices or cameras. It doesn’t rely on rock weight or loudness, and works without knowing impact time.

=== Q392 ===
How it works: The guard device uses a contact sensor to detect vibration through the steel rail and a microphone to measure sound through the air. It records the time difference between the two signals.  
Why it works: Sound in steel travels 15 times faster than in air. The time difference allows calculating the distance using the speed ratio.  
How it meets the restrictions: No external devices or cameras are needed. It works without knowing the impact loudness or timing, relying on physical signals.

=== Q393 ===
How it works: The guard device uses a contact sensor to detect vibration in the steel rail and a microphone to detect the sound of the impact in the air. It measures the time difference between the vibration and the sound.  
Why it works: Sound travels 15 times faster in steel than in air, so the vibration arrives first. The time difference allows calculating the distance using the known speeds.  
How it meets the restrictions: It uses only the rail and air, no external devices. It doesn’t rely on loudness, and works regardless of when the impact occurs.

=== Q394 ===
How it works: The device uses a contact sensor to detect the rock impact on the rail and a microphone to record the sound. It measures the time difference between the contact sensor detecting the impact and the microphone hearing the sound.  
Why it works: Sound travels 15 times faster in steel than in air, so the time difference allows calculating the distance using the speed of sound in air.  
How it meets the restrictions: It relies only on the rail and air, no external devices or signals, and works regardless of rock weight or location.

=== Q395 ===
How it works: The guard device uses a contact sensor to detect vibration in the steel rail and a microphone to detect the sound of the impact in the air. It measures the time difference between the vibration and the sound.  
Why it works: Sound travels 15 times faster in steel than in air, so the vibration arrives first. The time difference allows calculating the distance using the known speed ratios.  
How it meets the restrictions: It uses only the rail and air, no external devices. It doesn’t rely on loudness, and works regardless of when the impact occurs.

=== Q396 ===
How it works: The guard device uses a contact sensor to detect the rock impact on the rail and a microphone to record the sound. It measures the time difference between the contact sensor detecting the impact and the microphone hearing the sound.  
Why it works: Sound travels 15 times faster in steel than in air, so the time difference allows calculating the distance using the speed of sound in air.  
How it meets the restrictions: No external devices or signals are needed. It relies only on the rail and air sound, working regardless of rock weight or unknown timing.


---
# U05
PROBLEM
A thin trickle of water, about one liter a minute, flows steadily into a tank beside an animal stable. The gutter in the stable gets clean only when 100 liters rush through it at once. This should happen again and again, by itself, day and night. Electricity, motors, valves, floats, tipping parts and people are ruled out. Only the shape of the tank and rigid pipes may be chosen.

PASS CRITERIA
Required: a siphon, that is, an outlet pipe starting near the bottom of the tank, rising to a bend at the desired full level and then descending to below the tank's bottom or outlet; when the water passes the bend the siphon starts and empties the tank in a rush; when air enters it stops, and slow filling begins again.

FAILS IF
Valves, floats, tipping buckets, electricity; a simple overflow, which passes only a trickle; a hole in the bottom that drains continuously.

=== Q397 ===
How it works: The tank is shaped like a mountain hollow, with a bend in the outlet pipe at the full level. Water flows steadily into the tank at one liter per minute. When the water level reaches the bend, it suddenly flushes the gutter, cleaning it.  
Why it works: The shape of the tank and the bend in the outlet pipe create a natural siph effect. Once the water level rises to the bend, it overflows, creating a sudden flush.  
How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves. The cycle repeats day and night naturally.

=== Q398 ===
How it works: A series of inverted U-shaped pipes are installed along the tank's side, connected to the water source. As water flows in, it fills the pipes, creating a pressure differential that forces water through the U-bends, creating a surge.

Why it works: The U-shaped pipes act as a surge tank, storing water until a certain volume is reached. The pressure builds until it overflows, creating the 100-liter surge, then resets as water continues to flow in.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves are required. The system is self-regulating and operates day and night.

=== Q399 ===
How it works: A tank is shaped like a cone, with the narrowest point at the top. Pipes feed water into the cone, and a small inlet at the bottom allows water to flow into the tank. As water fills the cone, it rises until it reaches the narrowest point, creating a sudden surge that flows through the gutter.

Why it works: The cone shape causes water to rise rapidly to the narrowest point, where the pressure is highest, creating a sudden, powerful flow that clears the gutter.

How it meets the restrictions: Only the tank shape and rigid pipes are used; no electricity, motors, or valves. The flow is self-regulating and repeats daily.

=== Q400 ===
How it works: A tank is placed beside the stable with a pipe leading to a gutter. The tank is shaped so that water accumulates until it reaches the top, then flows out through a bend in the outlet pipe, creating a sudden flush.  
Why it works: The tank's shape and the bend in the pipe cause water to collect and then release in a sudden rush when the level reaches the bend.  
How it meets the restrictions: Only the tank shape and rigid pipes are used; no electricity, motors, or valves.

=== Q401 ===
How it works: A tank is placed beside the stable with a pipe leading to a gutter. The tank is shaped so that water accumulates until it reaches a bend in the outlet pipe, causing a sudden rise in pressure that flushes the gutter.  
Why it works: The steady trickle fills the tank, and the bend in the pipe creates a pressure surge when the water level reaches the bend, triggering a sudden flush.  
How it meets the restrictions: Only the tank shape and rigid pipes are used; no electricity, motors, or valves.

=== Q402 ===
How it works: A conical tank is filled by the steady flow. As the water level rises, the surface area of the water surface decreases. When the volume reaches 100 liters, the water level rises enough to create a sudden, high-velocity flow through the narrow top of the cone, causing a surge.

Why it works: The conical shape causes the water level to rise rapidly when the volume nears 100 liters, creating a sudden flow due to the reduced cross-sectional area at the top.

How it meets the restrictions: No electrical components, motors, or valves are used. The tank and pipes are rigid, and the process is self-regulating based on the shape.

=== Q403 ===
How it works: A tank is placed beside the stable, connected to the gutter via a rigid pipe. The tank is filled slowly by the steady trickle. When the water level in the tank reaches the bend in the outlet pipe, it creates a siph effect, causing 100 liters to flow suddenly through the gutter.  
Why it works: The siphon is initiated by the bend in the pipe, which allows the water to flow over the edge when the tank is full, creating a self-sustaining flow.  
How it meets the restrictions: No electricity or mechanical parts are used; only the tank shape and rigid pipes are employed.

=== Q404 ===
How it works: A conical tank is used, with the narrowest point at the top. As water flows in, it rises until the surface area of the water reaches 100 liters. At this point, the water level rises rapidly, creating a surge that flows through the outlet.

Why it works: The conical shape causes the water level to rise slowly at first, but as the surface area increases, the rate of rise accelerates, leading to a sudden surge when the volume reaches 100 liters.

How it meets the restrictions: No electricity or mechanical parts are used; the tank and pipes are rigid, and the process is self-regulating.

=== Q405 ===
How it works: A conical tank is filled by the trickle of water. As the water level rises, the pressure at the bottom increases, causing the water to flow faster through a narrow pipe at the base, creating a surge when the volume reaches 100 liters.  
Why it works: The cone shape ensures the water level rises steadily, and the narrow pipe creates a pressure surge when the volume reaches the threshold.  
How it meets the restrictions: No electricity or mechanical parts; relies only on tank shape and rigid pipes.

=== Q406 ===
How it works: The tank is shaped like a mountain hollow, with a bend in the outlet pipe at the full level. Water flows steadily into the tank at one liter per minute. When the water level reaches the bend, it suddenly flushes the gutter with 100 liters.  
Why it works: The bend creates a sudden pressure change, causing the water to rush out when the level is high, mimicking the spring's behavior.  
How it meets the restrictions: Only the tank shape and rigid pipes are used, no electricity or mechanical parts.

=== Q407 ===
How it works: The tank is shaped like a mountain hollow, with a bend in the outlet pipe at the full level. Water flows steadily into the tank at one liter per minute. When the water level reaches the bend, it suddenly flushes the gutter with 100 liters.  
Why it works: The bend forces water to rise to the elbow level, then flows rapidly, mimicking the spring's behavior.  
How it meets the restrictions: Only the tank shape and rigid pipes are used, no electricity or mechanical parts.

=== Q408 ===
How it works: A tank is shaped like a cone, with a narrow base and wide top. Pipes feed water into the narrow base. As water accumulates, it rises until it reaches the narrow part, then flows rapidly out the wide top.  
Why it works: The cone shape creates a siph效应 (siphon effect) once the water level rises enough. The rapid flow cleans the gutter.  
How it meets the restrictions: No electricity or valves. Only tank shape and pipes are used.


---
# U74
PROBLEM
An unpowered glider is to remain in the air over the open sea for days. There are no rising air currents, the waves are flat, and motors, propellers, solar cells and balloons are ruled out. The wind blows steadily, but close to the water it is slow because of friction, and twenty meters higher it is fast. The glider can steer and bank precisely. If it only flies straight, it loses height and lands after two minutes.

PASS CRITERIA
Required: repeated loop: climb facing the wind through the boundary from slow to fast air, so airspeed rises/is maintained despite climbing; turn at the top; dive downwind back into slow air, again gaining airspeed relative to the air; turn close to the water and repeat; energy comes from the difference in wind speed between heights.

FAILS IF
Motor, rising air, balloon; straight flight; constantly remaining in the upper wind or gliding with the wind (no energy gain); climbing with the wind and diving against it.

=== Q409 ===
How it works: Use the slow lower air layer, ascend through increasing wind that keeps up the airspeed, turn in the fast air followed by the dive downwind.  
Why it works: The glider exploits the wind speed difference between lower and higher altitudes to maintain altitude by cycling through layers, using the faster wind at higher altitudes to sustain speed.  
How it meets the restrictions: No motors, propellers, or balloons; relies on natural wind layers, stays in the air by cycling through wind layers, and avoids rising air currents.

=== Q410 ===
How it works: The glider uses the slow lower air layer and climbs into the faster upper air. It turns into the fast air, dives downwind, then climbs back into the stronger wind.  
Why it works: This cycle allows the glider to maintain altitude by exploiting wind speed differences, using the faster upper wind to gain speed and the slower lower wind to conserve energy.  
How it meets the restrictions: It uses no motors, balloons, or solar cells, and relies on natural wind layers, staying within the given constraints.

=== Q411 ===
How it works: The glider uses the wind shear between 20 meters and the surface to gain altitude. It descends close to the water, then climbs into the stronger wind at 20 meters, using the difference in wind speed to gain height.  
Why it works: The glider exploits the vertical wind shear, allowing it to maintain altitude by cycling between slower surface winds and faster upper winds.  
How it meets the restrictions: It uses no motors, balloons, or solar cells, relies on natural wind patterns, and avoids rising air currents, staying within the given constraints.

=== Q412 ===
How it works: The glider uses the slow lower air layer and ascends through increasing wind. It turns into the fast air, dives downwind, and climbs back into the stronger wind.  
Why it works: The glider exploits the wind gradient, using the faster upper wind to gain altitude and the slower lower wind to conserve energy, creating a cycle that sustains flight.  
How it meets the restrictions: It uses no motors, balloons, or solar cells, relying only on wind differences and precise steering. It avoids rising air currents and operates in flat conditions.

=== Q413 ===
How it works: Use the slow lower air layer, ascend through increasing wind that keeps up the airspeed, turn in the fast air followed by the dive downwind.  
Why it works: The glider exploits the wind speed difference between lower and higher altitudes to maintain altitude by cycling through layers, using the faster wind at higher altitudes to sustain speed.  
How it meets the restrictions: No motors, props, or balloons; uses natural wind layers, stays over open sea, and avoids rising air currents.

=== Q414 ===
How it works: The glider uses a wingspan that generates lift based on the difference in wind speed between the surface and 20 meters up. It flies at an angle where the lift from the upper wind balances the weight, allowing it to stay aloft.  
Why it works: The glider exploits the wind shear between the surface and higher altitudes. By flying at the right angle, it gains enough lift to counteract gravity, maintaining altitude without needing power.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons. It flies straight, avoiding the need for complex steering, and operates in flat conditions with steady wind.

=== Q415 ===
How it works: The glider uses a wing design with a high aspect ratio and adjustable camber to optimize lift-to-drag ratio. It adjusts its angle of attack to maintain a balance between lift and drag, allowing it to hover efficiently.  
Why it works: The optimized wing design minimizes energy loss and allows the glider to stay aloft by maintaining a steady, efficient flight path with minimal altitude loss.  
How it meets the restrictions: The solution uses no motors, propellers, or external power sources, adhering to the constraints of being unpowered, relying on natural airflow, and operating over open sea.

=== Q416 ===
How it works: The glider uses a variable incidence wing to adjust its angle of attack, allowing it to generate lift with minimal drag.  
Why it works: By optimizing the wing's angle, the glider can maintain a balance between lift and drag, enabling it to stay aloft for extended periods.  
How it meets the restrictions: The solution uses no motors, solar cells, or balloons, and operates in still air with no rising currents, adhering to all given constraints.

=== Q417 ===
How it works: The glider uses the slow lower air layer and ascends through increasing wind. It turns into the fast air, dives downwind, and climbs back into the stronger wind.  
Why it works: The glider exploits the wind gradient, using the faster upper wind to gain altitude and the slower lower wind to conserve energy, creating a loop that sustains flight.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons. It flies straight when needed to avoid losing height, and uses precise steering to navigate the wind layers.

=== Q418 ===
How it works: The glider alternates between flying close to the water where the wind is slow and flying high where the wind is fast, using its ability to steer and bank precisely.  
Why it works: By exploiting the difference in wind speed at different altitudes, the glider can gain energy by moving to higher altitudes where the wind is stronger, compensating for the loss at lower altitudes.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons, and operates in a wind environment with no rising air currents.

=== Q419 ===
How it works: The glider uses a steady, controlled spiral flight pattern, ascending and descending in a tight spiral to utilize the wind speed difference between close to the water and twenty meters higher.  
Why it works: The spiral allows the glider to harness the faster wind at higher altitudes while maintaining a balance with the slower wind near the surface, enabling sustained flight without losing altitude.  
How it meets the restrictions: It avoids motors, balloons, and solar cells, uses no rising air currents, and follows the given wind conditions to stay aloft for days.

=== Q420 ===
How it works: Use the slow lower air layer, ascend through increasing wind that keeps up the airspeed, turn in the fast air followed by the dive downwind.  
Why it works: The glider exploits the wind gradient, using the faster upper wind to maintain speed while climbing, then turns into the fast wind to gain altitude, then dives downwind to conserve energy.  
How it meets the restrictions: No motors, propellers, solar cells, or balloons; uses natural wind layers, stays in the air by cycling through wind layers, and avoids rising air currents.


---
# U32
PROBLEM
A large, slowly turning fan ventilates a sleeping hall. It moves the right amount of air, but it hisses, and measurements show that the noise arises at the straight, sharp rear edges of the blades, where the streams of air from the upper and lower side meet suddenly. The number of revolutions, the size and number of blades may not be changed. Silencers, casing and electronic counter-sound are ruled out.

PASS CRITERIA
Required: change the rear (trailing) edge of the blades, making it fringed, serrated, brush-like or porous and flexible; so the air streams mix gradually rather than abruptly at one straight line, which lowers the noise.

FAILS IF
Slower speed, other size/number of blades, silencer, casing, counter-sound; change only to the front edge; sharper straight edge.

=== Q421 ===
How it works: Replace the straight, sharp rear edges of the fan blades with fringed or serrated edges.  
Why it works: The fringed edges allow the air streams from the upper and lower sides to meet gradually, reducing noise by minimizing sudden air turbulence.  
How it meets the restrictions: The change does not alter the number of revolutions, blade size, or number of blades, and avoids adding silencers or electronic counter-sound.

=== Q422 ===
How it works: Replace the straight, sharp rear edges of the fan blades with fringed or serrated edges.  
Why it works: The fringed edges gradually meet air streams, reducing sudden noise by allowing smoother air flow.  
How it meets the restrictions: No changes to the number of revolutions, blade size, or use of silencers.

=== Q423 ===
How it works: Add rounded edges to the rear of the blades.  
Why it works: Rounded edges reduce turbulence and noise by allowing air streams to merge smoothly, minimizing sudden pressure changes.  
How it meets the restrictions: The modification does not alter the number of revolutions, blade size, or number of blades, and avoids adding silencers, casings, or electronics.

=== Q424 ===
How it works: Modify the blade edges to be rounded and tapered, mimicking the owl feather's soft edge.  
Why it works: Rounded edges reduce sudden air disruption, minimizing hissing by allowing smooth airflow merging.  
How it meets the restrictions: No changes to revolutions, blade size, or number. No silencers, casing, or electronics used.

=== Q425 ===
How it works: Replace the straight, sharp rear edges of the fan blades with a fringed or serrated edge.  
Why it works: The fringed or serrated edge gradually breaks the airflow, reducing sudden meeting of air streams and minimizing noise.  
How it meets the restrictions: No changes to the number of revolutions, blade size, or number of blades. No silencers, casing, or electronic counter-sound are used.

=== Q426 ===
How it works: Add a series of small, angled vanes along the rear edge of the blades to smooth the air flow where the upper and lower streams meet.  
Why it works: The vanes break up the sudden airflow collision, reducing turbulence and noise caused by the sharp edges.  
How it meets the restrictions: The vanes do not alter the number of revolutions, blade size, or number of blades, and do not involve silencers, casings, or electronics.

=== Q427 ===
How it works: Add a series of small, angled baffles along the blade's rear edge to disrupt the sudden meeting of air streams.  
Why it works: The baffles break up the high-speed air jets, reducing turbulence and noise at the blade tips.  
How it meets the restrictions: Baffles do not alter the number of revolutions, blade size, or require external components.

=== Q428 ===
How it works: Replace the straight, sharp rear edge of the fan blades with a fringed or serrated edge.  
Why it works: The fringed or serrated edge breaks the sudden meeting of air streams, reducing noise through gradual meeting of air streams.  
How it meets the restrictions: No changes to the number of revolutions, blade size, or number of blades. No silencers, casing, or electronic counter-sound are used.

=== Q429 ===
How it works: Replace the straight, sharp rear edges of the fan blades with a fringed or serrated edge.  
Why it works: The fringed or serrated edge breaks the sudden meeting of air streams, reducing noise through gradual airflow mixing.  
How it meets the restrictions: No changes to the number of revolutions, blade size, or structure; silencers and electronics are not used.

=== Q430 ===
How it works: Add a rounded edge to the fan blades using a flexible material that softens the air stream transition.  
Why it works: The rounded edge reduces sudden air stream meeting, minimizing noise by allowing gradual air interaction.  
How it meets the restrictions: No changes to revolutions, size, or number of blades; uses existing structure without adding silencers or electronics.

=== Q431 ===
How it works: Add rounded edges to the fan blades.  
Why it works: Rounded edges reduce sudden air meeting, minimizing hissing noise.  
How it meets the restrictions: No changes to revolutions, size, or number of blades; no silencers or electronics.

=== Q432 ===
How it works: Replace the straight, sharp rear edges of the fan blades with fringed or serrated edges.  
Why it works: The fringed edges gradually meet air streams, reducing sudden noise by allowing air to part slowly, as described in the text.  
How it meets the restrictions: The change does not alter the number of revolutions, blade size, or number of blades, and avoids adding silencers or electronic counter-sound.


---
# U04
PROBLEM
A village on a dry coast has almost no rain, and the ground water is salty. On most mornings, however, thick fog drifts slowly over the hills behind the village with a light wind. The village needs several hundred liters of drinking water a day. Electricity, cooling machines and chemicals are not available, and there are no streams. Simple building material such as poles, cloth, netting and gutters can be bought.

PASS CRITERIA
Required: put up many fine obstacles such as nets or mesh in the drifting fog, across the wind; tiny fog droplets are caught on the threads, merge and run down by gravity; gutters or a basin collect the water.

FAILS IF
Cooling machines, desalination, chemicals, rain collection only; a closed wall or closed sheet as the only collecting surface with no fine structure the fog passes through or around.

=== Q433 ===
How it works: Fog is captured using nets with fine threads and gutters. As fog moves over the hills, it hits the nets, causing droplets to form and merge. The merged droplets flow down the gutters into a tank.  
Why it works: The fog contains moisture that condenses on the fine threads of the nets. Droplets merge and flow down the gutters, collecting in a tank to provide fresh water.  
How it meets the restrictions: Uses only poles, cloth, netting, and gutters. No electricity, chemicals, or cooling systems required. Efficiently collects water from fog, bypassing saltwater groundwater.

=== Q434 ===
How it works: A fog collector system uses poles to hold cloth or netting above the ground, capturing water from fog. Gutter channels direct the collected water to a storage tank.  
Why it works: Fog contains water vapor that condenses on the cool fabric, turning into liquid water. The system efficiently captures moisture in low-humidity, fog-prone conditions.  
How it meets the restrictions: No electricity or chemicals needed. Uses simple, available materials. Works with limited resources and no access to fresh water sources.

=== Q435 ===
How it works: Fog is caught in nets with fine threads, where droplets merge and flow down gutters into a tank.  
Why it works: Fog contains moisture that condenses on the fine threads, merges into droplets, and flows down gutters to collect in a tank.  
How it meets the restrictions: Uses only nets, gutters, and a tank; no electricity or chemicals needed; collects fresh water from fog.

=== Q436 ===
How it works: Collect rainwater from the roof using gutters and poles, channeling it into a storage tank. Use cloth or netting to filter out salt and debris.  
Why it works: Fog contains moisture that can be harvested by warming the cloth, causing condensation. The storage tank provides a fresh water source.  
How it works: ...  
Why it works: ...  
How it meets the restrictions: ...

=== Q437 ===
How it works: Fog is caught in a gutter system connected to a tank. Fine mesh nets trap water droplets from the fog, which then merge and flow into the tank.  
Why it works: The fine threads of the nets capture droplets efficiently, and the gentle wind ensures continuous fog movement. Droplets merge and flow down gravity-fed channels into the tank.  
How it meets the restrictions: Uses only poles, cloth, netting, and gutters. No electricity, chemicals, or cooling needed. Works with available materials and natural fog.

=== Q438 ===
How it works: A fog collector system uses poles to trap fog, cloth to collect water, and gutters to channel the collected water into storage.  
Why it works: Fog contains water vapor that condenses on the cool cloth, turning into liquid water. The gentle wind ensures consistent fog capture.  
How it meets the restrictions: No electricity or chemicals needed. Uses available materials and adapts to the dry, foggy environment.

=== Q439 ===
How it works: Collect rainwater from the roof using gutters and cloth filters, channel it into a cistern below. Use a simple siphon system to transfer water from the cistern to a storage tank.  
Why it works: The fog condenses on the cool surface of the cistern, creating water that can be collected and stored. The siphon ensures efficient water transfer without external power.  
How it meets the restrictions: Uses only poles, cloth, netting, and gutters. No electricity or chemicals needed. Works with available fog and limited space.

=== Q440 ===
How it works: Fog is captured using nets with fine threads and gutters. As fog moves over the hills, it hits the nets, causing droplets to merge and flow down the gutters into a tank.  
Why it works: The fog contains moisture that condenses on the fine threads of the nets. Droplets merge and flow down the gutters, collecting in a tank to provide fresh water.  
How it meets the restrictions: Uses only poles, cloth, netting, and gutters. No electricity, chemicals, or cooling machines are needed. The system works with natural fog and gravity.

=== Q441 ===
How it works: Fog is captured using nets with fine threads and gutters, which collect droplets. The droplets merge and flow down into a tank.  
Why it works: Fine threads trap fog droplets, which condense and merge, then flow into a tank for storage.  
How it meets the restrictions: Uses only simple materials, no electricity or chemicals, and captures water from fog, not rain or streams.

=== Q442 ===
How it works: Fog is caught in a gutter system connected to a tank. Fine mesh nets collect water from the fog, which condenses and flows into the tank.  
Why it works: The fine mesh captures water droplets from the fog, which merge and flow into the tank due to gravity. The light wind ensures consistent fog movement.  
How it meets the restrictions: Uses only poles, cloth, netting, and gutters. No electricity, chemicals, or cooling systems required. Efficiently collects water from available fog.

=== Q443 ===
How it works: A fog collector system uses poles to hold cloth or netting above the ground, capturing fog droplets which condense and drip into gutters.  
Why it works: The cool, moist fog condenses on the fabric, collecting water as it drips into containers.  
How it meets the restrictions: No electricity or chemicals needed; uses available materials and natural fog for sustainable water collection.

=== Q444 ===
How it works: Collect rainwater from the roof using gutters and cloth filters, channel it into a storage tank. Use the morning fog as a secondary water source by directing it through a network of poles and netting to collect moisture.  
Why it works: The fog condenses on the cool surfaces of the poles and netting, collecting water that can be gathered and filtered. The cloth filters remove salt and debris, making it safe for drinking.  
How it meets the restrictions: Uses only simple materials, no electricity or chemicals, and leverages natural fog and rain, suitable for the dry coastal environment.


---
# U53
PROBLEM
During an eclipse, a school class wants to see the shape of the partly covered sun, and all thirty pupils at the same time. Looking at the sun is forbidden, even through filters. Lenses, mirrors, telescopes, cameras and electric devices are not available. The class has cardboard, needles, scissors, white paper and a dark room with a window on the sunny side.

PASS CRITERIA
Required: make a small hole in cardboard (or cover the window with a small opening); sunlight passing through the hole falls on white paper/wall at some distance in shade or the dark room; an image of the sun's (sickle) shape appears, visible to everybody. Larger distance makes a larger picture (optional).

FAILS IF
Looking at the sun, also through the hole; lenses, mirrors, filters, cameras; a large opening that only gives a bright patch of its own shape.

=== Q445 ===
How it works: Cardboard is cut into a circular shape and a small hole is pierced in the center. The hole is covered with white paper, and the cardboard is placed in the dark room facing the window. The sun's light passes through the hole, creating a circular spot of light on the paper.  
Why it works: The hole acts as a pinhole camera, projecting the sun's image onto the paper. The circular shape of the hole creates a circular light spot, simulating the sun's outline during an eclipse.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. The solution uses only cardboard, scissors, and white paper, complying with the restrictions.

=== Q446 ===
How it works: Use the sun's rays through a needle-punched cardboard screen to project a shadow on white paper. Scissors shape the cardboard into a lens-like form, and the dark room ensures the projection is visible.  
Why it works: The needle holes create a pattern of light and shadow, mimicking the sun's shape. The dark room enhances visibility of the shadow.  
How it works: No lenses, mirrors, or electric devices are used. Cardboard, scissors, and paper meet all restrictions.

=== Q447 ===
How it works: A small needle hole is punched in cardboard, placed between the window and white paper. The covered sun is projected through the hole onto the paper.  
Why it works: The hole acts as a pinhole camera, projecting a sharp image of the sun onto the paper, revealing its shape without direct viewing.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. The hole is small and safe, allowing all pupils to view the image simultaneously from the dark room.

=== Q448 ===
How it works: Use a small needle to puncture a hole in cardboard, place it against a white paper, and position the paper so the sun's light passes through the hole. The hole's shape creates a circular image of the sun on the paper.  
Why it works: The hole acts as a pinhole camera, projecting the sun's image onto the paper. The shape of the hole doesn't matter as long as it's small, creating a clear, focused image.  
How it meets the restrictions: Cardboard, scissors, and white paper are available. The dark room with a window allows sunlight to pass through the hole without direct eye contact. No lenses or devices are needed.

=== Q449 ===
How it works: A small needle hole is made in the cardboard, placed between the white paper and the sun. The hole projects an inverted image of the sun onto the paper during an eclipse.  
Why it works: The needle hole acts as a pinhole camera, projecting a sharp, inverted image of the sun onto the paper. The small hole ensures a clear image, and the white paper captures the light.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. The hole is small and safe, allowing all pupils to view the image simultaneously in the dark room.

=== Q450 ===
How it works: Use a small needle hole in the cardboard to create a pinhole camera effect. Place the cardboard with the hole between the white paper and the window, allowing sunlight to pass through the hole and project an inverted image of the sun onto the paper.  
Why it works: The pinhole camera creates a sharp, inverted image of the sun using the hole's shape, which is small enough to focus light but not so small that it distorts the image.  
How it meets the restrictions: No lenses, mirrors, or electric devices are used. The white paper and cardboard are available materials, and the dark room with a window allows sunlight to be used safely through the pinhole.

=== Q451 ===
How it works: A small needle hole is made in the cardboard, placed between the white paper and the sun. The hole projects an inverted image of the sun onto the paper during an eclipse.  
Why it works: The pinhole camera effect creates a sharp, inverted image of the sun through the tiny hole, allowing the class to see the sun's shape without direct exposure.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. The hole is small and safe, and the dark room with a window allows sunlight to enter without violating safety rules.

=== Q452 ===
How it works: Cut a small hole in a cardboard sheet and place it over a white paper in a dark room. The hole allows sunlight to pass through, creating an inverted image of the sun on the paper. During an eclipse, the partially covered sun appears as a smaller, darker circle on the paper.

Why it works: The pinhole camera effect creates an inverted image of the sun. When the sun is partially covered, the image on the paper shows the eclipse as a darker, smaller circle, revealing the shape of the eclipse.

How it meets the restrictions: Uses only cardboard, scissors, and white paper; no lenses, mirrors, or electronic devices. Works in a dark room with a window, avoiding direct eye contact with the sun.

=== Q453 ===
How it works: Use cardboard to create a pinhole camera. Poke small holes in the cardboard with needles, then place white paper behind the holes. When sunlight passes through the holes, it projects an inverted image of the sun onto the paper.  
Why it works: Pinhole cameras work by allowing light to pass through a tiny hole, creating a sharp, inverted image. The small hole ensures only a small part of the sun is visible at a time, mimicking the eclipse.  
How it meets the restrictions: No lenses, mirrors, or electric devices are used. Cardboard, needles, and scissors are available. The dark room with a window allows sunlight to enter, and the white paper captures the image safely.

=== Q454 ===
How it works: Use cardboard to create a pinhole camera. Punch small holes in the cardboard and place white paper behind them. When sunlight passes through the holes, it projects inverted images of the sun onto the paper.  
Why it works: Pinhole cameras work by allowing light to pass through a small hole, creating an inverted image. This method safely captures the sun's shape without direct viewing.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. Cardboard, paper, and scissors are allowed materials. The dark room with a window ensures controlled light entry.

=== Q455 ===
How it works: Use a small needle hole in the cardboard to create a pinhole camera effect. Place the cardboard with the hole between the white paper and the window, allowing sunlight to pass through the hole and project an image of the covered sun onto the paper.  
Why it works: The pinhole acts as a lens, projecting the sun's image onto the paper. The hole's shape doesn't matter, only its size, creating a sharp image of the sun's covered area.  
How it meets the restrictions: No lenses or electric devices are used. The pinhole and white paper comply with the materials allowed, and the dark room ensures safe viewing.

=== Q456 ===
How it works: Cardboard is cut into a circular shape and a small hole is pierced in the center. The hole is aligned with the sun through the window. White paper is placed behind the cardboard, and the class views the image of the sun through the hole.  
Why it works: The hole acts as a pinhole camera, projecting an inverted image of the sun onto the paper. The eclipse's shadow is captured as a circular dark spot on the paper.  
How it meets the restrictions: No electronic devices, lenses, or mirrors are used. The solution uses only cardboard, scissors, and paper, complying with the restrictions.


---
# U19
PROBLEM
Workers in a tunnel rely on a gas detector that sounds a siren when gas appears. Last month the detector was broken for a week, and nobody noticed, for a broken detector is just as silent as a working one in clean air. The workers can hear the device but not see it, and they have no time to check it. Radio and a second detector are not available. Loudspeaker and electronics of the device may be changed.

PASS CRITERIA
Required: the device gives a soft regular sound as long as it is working (tied to actual working order) and the air is clean; if the sound stops, the workers know that there is no protection and react/leave. Stating that the sound is made only while the detector works, or that it stops when the detector fails, is enough; how the circuit does this is optional. The siren for gas stays clearly different or the stop itself is the alarm.

FAILS IF
Only a louder siren; a second detector; checks by people; a sign that is only visible; a sound only when a fault is detected by the broken device itself.

=== Q457 ===
How it works: Workers use a quiet, regular sound from the gas detector when it is working, combined with a trained lookout who notices the sound and alerts others.  
Why it works: The sound is consistent and easily detectable, even when the detector is silent. The lookout can identify the sound and alert workers, ensuring safety.  
How it meets the restrictions: No radio or second detector is needed. The solution uses existing equipment and relies on human observation, adhering to the constraints.

=== Q458 ===
How it works: Install a quiet, regular sound generator that operates continuously when the gas detector is active. The sound is subtle but consistent, alerting workers to the device's presence and functionality.  
Why it works: The sound provides a reliable auditory cue, ensuring workers know the detector is working even if it doesn’t emit a siren. It mimics the normal operation sound, making it easy to recognize.  
How it meets the restrictions: No radio or second detector is needed. The solution uses existing infrastructure, avoids visual detection, and doesn’t require additional electronics or time for checks.

=== Q459 ===
How it works: Install a vibration sensor near the detector that triggers an alarm when the device is active.  
Why it works: The vibration sensor detects movement or activity from the gas detector, providing an audible alert even if the siren is broken.  
How it works: The sensor is placed in a location where it can detect the detector's vibrations without requiring visual or auditory checks. It meets the restrictions by not needing radio, a second detector, or changes to the loudspeaker or electronics.

=== Q460 ===
How it works: Install a quiet, regular sound generator that operates continuously when the gas detector is active. The sound is subtle but consistent, alerting workers to the device’s presence and function.  
Why it works: The sound provides a reliable auditory cue, ensuring workers know the detector is working even if it doesn’t emit a siren.  
How it meets the restrictions: The sound generator is unobtrusive, doesn’t require radio or electronics changes, and doesn’t interfere with the detector’s function.

=== Q461 ===
How it works: Install a vibration sensor near the detector that triggers an alarm when the device is not functioning.  
Why it works: The vibration sensor detects movement or lack thereof, indicating the detector is broken.  
How it meets the restrictions: No radio or electronics are needed; the solution is silent, invisible, and does not require time to check.

=== Q462 ===
How it works: Install a vibration sensor near the gas detector to detect movement when gas is present.  
Why it works: The vibration sensor triggers an alarm when the detector's internal mechanisms move due to gas detection, bypassing the silent failure.  
How it meets the restrictions: No visual or auditory changes are needed, no external devices are added, and it works with existing infrastructure.

=== Q463 ===
How it works: Install a vibration sensor near the gas detector to detect movement caused by the siren.  
Why it works: The siren's vibration is unique and can be detected by the sensor even when the detector is out of sight.  
How it works: The sensor triggers an alarm or alert to the workers, ensuring they know the detector is active.  
How it meets the restrictions: No visual or auditory checks are needed, and it doesn't require radio, electronics, or additional equipment.

=== Q464 ===
How it works: Workers use a quiet, regular sound from the gas detector when it is functioning, which they can hear but not see. When the detector is broken, they rely on a prearranged silent signal, like a peeping meerkat, to indicate danger.  
Why it works: The sound is consistent and detectable, allowing workers to notice when the detector is working. The meerkat-like signal serves as a silent, reliable alert when the detector is broken.  
How it meets the restrictions: It uses only audible signals, no radio or electronics changes, and avoids visible cues, fitting the constraints of the environment.

=== Q465 ===
How it works: Workers use a quiet, regular sound from the gas detector when it is working, which they can hear but not see. When the detector is broken, they notice the absence of this sound and become cautious, stopping work until they confirm the detector is functional.  
Why it works: The sound provides a reliable auditory cue that workers can detect even when they cannot see the device. Without this sound, they cannot know if the detector is working.  
How it meets the restrictions: The solution uses only the existing detector and relies on auditory detection, avoiding the need for radio, loudspeaker, or additional equipment. It does not require changing the device’s electronics or adding new systems.

=== Q466 ===
How it works: Install a vibration sensor near the detector that triggers an alarm when the device is not functioning.  
Why it works: The vibration sensor detects movement or lack thereof, indicating the detector is broken.  
How it meets the restrictions: No radio or electronics are needed; it uses physical movement detection, which is silent and unobtrusive.

=== Q467 ===
How it works: Install a vibration sensor near the detector that triggers an alarm when the device is not functioning.  
Why it works: The vibration sensor detects movement or lack thereof, indicating the detector is broken.  
How it meets the restrictions: No radio or electronics are needed; it uses physical movement detection, which is silent and unobtrusive.

=== Q468 ===
How it works: Install a quiet, regular sound generator that emits a consistent, low-level sound while the gas detector operates. Workers notice the sound instead of the siren, ensuring they are alerted to gas presence.  
Why it works: The sound generator provides a reliable, constant auditory cue that workers can detect even when the detector is silent. It mimics the siren but is less disruptive.  
How it meets the restrictions: No radio or second detector is needed. The solution uses existing equipment and does not require additional electronics or time for checks.


---
# U24
PROBLEM
An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.

PASS CRITERIA
Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.

FAILS IF
Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.

=== Q469 ===
How it works: Add 2 cm of dummy data at both ends of the tape before the first copy.  
Why it works: The dummy data compensates for the 2 cm lost at each end per copy, ensuring the original content remains intact.  
How it meets the restrictions: The dummy data is added before the first round, and the machine cannot be repaired, so the solution is applied once at the start.

=== Q470 ===
How it works: Attach a blank tape on both sides of the original tape.  
Why it works: The blank tape compensates for the two centimeters lost at each end in each round. With fifty rounds, 10 centimeters are lost per side, but the blank tape ensures the original content remains intact.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape attached on both sides) and avoids modifying the machine. It ensures recordings start right at the edge after fifty rounds.

=== Q471 ===
How it works: Use a blank tape attached on both sides, record the original tape onto it, then use the buffer longer than the total loss.  
Why it works: The buffer compensates for the two centimeters lost at each end per round, ensuring the recording starts at the correct position after fifty rounds.  
How it meets the restrictions: The solution uses only the available machine, avoids modifying the original, and adheres to the loss constraints.

=== Q472 ===
How it works: Attach a blank tape on both sides of the original tape.  
Why it works: The blank tape compensates for the two centimeters lost at each end in each round. With 50 rounds, 10 centimeters are lost per side, so the blank tape covers the missing meter.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape, no repairs, no other machines). The blank tape is attached on both sides, and the total loss is accounted for.

=== Q473 ===
How it works: Cut the tape to remove the last two centimeters from both ends before the first copy. This ensures that after each copy, the machine loses only the original two centimeters, but the tape is already shortened.  
Why it works: By pre-cutting the tape, the loss of two centimeters at each end is avoided in the first copy, and subsequent copies only lose the original two centimeters.  
How it meets the restrictions: The solution does not require repairing the machine or using other devices, and it adheres to the rule that the original tape is no longer used after the first copy.

=== Q474 ===
How it works: Attach a blank tape on both sides of the original, extending the total length by two centimeters.  
Why it works: The extra tape compensates for the two centimeters lost at each end per round. After fifty rounds, 10 cm is lost per side, but the extra tape ensures recordings start after the loss.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape, no repairs), and works within the machine's constraints.

=== Q475 ===
How it works: Add 2 cm of dummy data to each end of the tape before the first copy.  
Why it works: The dummy data compensates for the 2 cm lost at each end per copy. After 50 rounds, the original 2 cm is restored, preventing the tape from starting at the edge.  
How it meets the restrictions: The dummy data is added before the first round, adhering to the rule that anything may be done before the first copy. The machine cannot be repaired, so the solution relies on pre-processing, not modifying the machine.

=== Q476 ===
How it works: Cut the tape to remove the last two centimeters from both ends before the first copy. This ensures that after each copy, the lost two centimeters are already accounted for.  
Why it works: By pre-cutting the tape, the machine's inherent loss of two centimeters at each end is neutralized, preventing the cumulative loss over multiple copies.  
How it meets the restrictions: The solution adheres to the machine's limitations by not altering the copying process, only modifying the initial tape length to compensate for the loss.

=== Q477 ===
How it works: Use a tape of length L. Before the first copy, cut off 2 cm from each end, leaving a middle section. After 50 copies, the total loss is 2 cm per round × 50 rounds = 100 cm, so the original tape is reduced by 100 cm. The remaining middle section is 100 cm, which is a meter, ensuring recordings start right at the edge.

Why it works: Each copy loses 2 cm from each end, so after 50 rounds, 100 cm is lost. The middle section remains intact, providing the required 1 meter.

How it meets the restrictions: No repairs or other machines are needed. The solution uses only the copying machine and cutting the tape before the first copy.

=== Q478 ===
How it works: Use a blank tape attached on both sides, record the original tape onto it, and buffer the recording by 4 cm beyond the total loss.  
Why it works: The buffer compensates for the 2 cm loss per round, ensuring recordings start after the loss.  
How it meets the restrictions: The blank tape allows recording without original loss, and the buffer ensures no recording begins at the edge.

=== Q479 ===
How it works: Use a blank tape attached on both sides, then record the original tape onto it, ensuring the two centimeters are lost at each end. Repeat this process for fifty rounds, using the buffer longer than the total loss.  
Why it works: The buffer compensates for the two centimeters lost each round, preventing the final recording from starting at the edge.  
How it meets the restrictions: The solution uses only the available machine, no repairs, and adheres to the copying process without altering the machine’s function.

=== Q480 ===
How it works: Add 2 cm of padding at both ends of the tape before the first copy.  
Why it works: The padding compensates for the 2 cm lost at each end per copy. After 50 rounds, the original 2 cm is lost, but the padding ensures the recording starts 2 cm inside the tape.  
How it meets the restrictions: The padding is added before the first copy, adhering to the rule that anything may be done before the first round. The machine cannot be repaired, so the solution relies on pre-processing.
