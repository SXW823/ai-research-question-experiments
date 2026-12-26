# Disputed answers

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U65
PROBLEM
A cart drives at constant speed along shelves and is to photograph the labels. The light is weak, so the camera must expose for half a second, and in this time the picture blurs because of the travel. The cart may neither stop nor go slower. Additional light, a more sensitive camera and subsequent calculation are ruled out. The camera sits on a rail on the cart, twenty centimeters long, on which a motor can push it quickly forward and backward.

PASS CRITERIA
Required: during the exposure the camera moves backward on the rail at the speed of the cart, so it stands still relative to the shelf; then it is quickly moved forward to the front end; repeat with next photo.

FAILS IF
Stopping or slowing, light, sensitive camera, calculation; camera fixed on the cart; moving the camera forward during exposure.

=== Q028 ===
How it works: The camera is mounted on a rail that moves backward at a constant speed, matching the cart's movement, so the camera appears stationary relative to the shelf. When the cart moves, the rail moves the camera in the opposite direction, keeping the camera still relative to the shelf.  

Why it works: This setup ensures the camera remains still relative to the shelf during exposure, preventing blur caused by motion. The rail's movement compensates for the cart's movement, allowing the camera to capture sharp images.  

How it meets the restrictions: The camera does not stop or slow down; it only moves back and forth on the rail, which is allowed. No additional light or equipment is needed, and the solution adheres to the constraints.


---
# U21
PROBLEM
Three hundred robots work in a harbor among robots of other firms and should let only members of their own group into the depot. A fixed password was stolen within days. There is no central computer, no internet, and no fixed secret can be kept for long. The robots of the group meet each other in pairs dozens of times a day and can then exchange a few numbers at close range. Strangers meet them only rarely.

PASS CRITERIA
Required: each robot carries a code/set of numbers; at meetings, members exchange and mix or average them, so that all have nearly the same code; the code changes gradually (drift/small random changes) and stays common through constant mixing; at the depot, it is compared, and only a sufficiently similar code is admitted. Handing on a regularly renewed code from robot to robot at meetings, only to robots that show the current or a recent code, also counts as exchange and mixing. Excluding robots with an outdated code is a consequence, optional.

FAILS IF
Fixed password; central server; individual lists of all members only; code that changes separately in each robot without mixing or handing on; a new code that has to come from a central place.

=== Q085 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared code that drifts slowly.  
Why it works: The shared code evolves gradually, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet is needed; numbers are exchanged in pairs, and the code changes slowly, adapting to the group's interactions.

=== Q086 ===
How it works: Robots use a dynamic, evolving code based on repeated pairwise interactions, where they exchange and mix numbers over time.  
Why it works: The code changes slowly through repeated meetings, making it hard for outsiders to replicate.  
How it meets the restrictions: No central system is needed; code evolves naturally through interaction, avoiding fixed passwords and external interference.

=== Q089 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared code that drifts slowly.  
Why it works: The shared code evolves gradually, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet is needed; numbers are exchanged in person, ensuring security through frequent, small interactions.

=== Q090 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared, evolving code.  
Why it works: The common code drifts slowly, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet required; code changes gradually, resisting theft.

=== Q093 ===
How it works: Robots use a dynamic, evolving code based on repeated pairwise interactions, where they exchange and mix numbers like ants sharing wax.  
Why it works: The code drifts slowly, making it hard for outsiders to replicate, and small changes prevent easy infiltration.  
How it meets the restrictions: No central system, no internet, and constant exchange ensure the code adapts, while rare stranger meetings limit breaches.


---
# U79
PROBLEM
In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.

PASS CRITERIA
Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.

FAILS IF
Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.

=== Q200 ===
How it works: Patterned microchannels are etched into the panel surface to guide the fluid toward the center.  
Why it works: The channels create a capillary action pathway, using the fluid's surface tension to move it without external power.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the channels are designed to capture and direct fluid to the outlet.

=== Q204 ===
How it works: Patterned microchannels are etched into the panel's surface to guide the fluid toward the center.  
Why it works: The channels create a capillary action pathway, using the fluid's surface tension to move it without external power.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the channels are designed to capture and direct fluid to the outlet.


---
# U44
PROBLEM
Seed trays in a remote mountain hut must be kept at 33 degrees for seven weeks, with a deviation of at most one or two degrees, although the weather changes. There is no electricity, no fuel, no fire, and no hot spring. Huge amounts of damp leaves and grass lie around the hut, as well as sand. A gardener is there all day, has a thermometer and a shovel, and nothing else to do.

PASS CRITERIA
Required: make a large heap of damp rotting leaves/grass, whose decay gives off heat, with the trays in or on it; check the temperature regularly; when too warm, open/remove cover or let air/heat out; when too cold, add cover (sand) or fresh material.

FAILS IF
Fire, electricity, fuel; heap without control of temperature; insulation only without source of heat.

=== Q242 ===
How it works: The gardener uses damp leaves and sand to create a heat-retentive heap, similar to the male mallee fowl's nest. He stirs the heap daily with a shovel to regulate temperature, acting as a thermometer by checking the heap's warmth. He removes sand when it's too warm to release heat, and adds layers when it's too cold to insulate.

Why it works: The damp leaves retain heat, while sand provides insulation. Daily stirring maintains a stable temperature, mimicking the natural thermoregulation of the mallee fowl.

How it meets the restrictions: No electricity or fuel is used. Damp leaves and sand are available. The gardener's thermometer and shovel are used to manage the heap, ensuring temperature stays within the required range.

=== Q244 ===
How it works: The gardener uses damp leaves and sand to create a insulated heap, similar to the mallee fowl's nest. He stirs the heap daily with a shovel to circulate heat and uses a thermometer to monitor temperature. When it's too warm, he removes sand to let heat escape; when it's too cold, he adds a layer of leaves and sand to retain heat.

Why it works: The damp leaves retain heat, and the sand insulates the heap, maintaining a stable temperature. Stirring ensures even heat distribution, while the thermometer ensures the temperature stays within the required range.

How it meets the restrictions: No electricity or fuel is used. Damp leaves and sand are available. The thermometer and shovel are provided. The method works with changing weather and no external heat sources.

=== Q245 ===
How it works: The gardener uses the mallee fowl method, building a sand heap with damp leaves and grass to retain heat. He scrapes sand when it gets too warm to release steam, and piles sand when it gets too cold to insulate.

Why it works: The heap acts as a natural insulator, maintaining a stable temperature. Scraping removes excess heat, while piling adds insulation, mimicking the mallee fowl's behavior to keep eggs warm.

How it meets the restrictions: No electricity or fuel is used. Damp leaves and sand are available. The thermometer and shovel are used as described, ensuring temperature control without violating constraints.

=== Q250 ===
How it works: The gardener uses the mallee fowl technique, building a sand heap with damp leaves and grass. He scrapes sand off when it's too warm to release steam, and piles sand when it's too cold to insulate.  
Why it works: The heap regulates temperature by insulating against cold and releasing heat through steam when warm, mimicking the mallee fowl's natural temperature control.  
How it meets the restrictions: No electricity or fuel is used; sand and damp leaves are available; the thermometer and shovel are used as described.


---
# U25
PROBLEM
A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.

PASS CRITERIA
Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.

FAILS IF
Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.

=== Q253 ===
How it works: Small solid objects are placed inside the housing. As the pole leans, gravity causes the objects to roll toward the lower side. Pressure pads detect this movement and send a signal indicating the direction and angle of lean.  
Why it works: The objects roll due to gravity, aligning with the direction of the lean. Pressure pads translate this alignment into directional data.  
How it works: Uses only pressure pads and solid objects, avoiding gyroscopes, magnets, and other excluded methods. It is compact, durable, and functional for decades.

=== Q259 ===
How it works: Use small, heavy objects placed on pressure-sensitive pads inside the housing. As the pole leans, the objects roll toward the direction of the lean due to gravity. The pads detect the movement and signal the direction and angle.  
Why it works: Gravity causes the objects to move toward the lower side, indicating the lean direction. The movement is detected by pressure sensors, which translate the position into a signal.  
How it meets the restrictions: Uses only pressure sensors and solid objects, no electronics, gyroscopes, or external components. Works in closed housing, durable, and reliable for decades.

=== Q260 ===
How it works: Use small solid objects (like beads) placed inside the housing. As the pole leans, the beads roll toward the direction of the lean due to gravity. Pressure sensors detect the movement of the beads and report the direction and angle of the lean.

Why it works: Beads roll in response to gravity, aligning with the direction of the lean. Pressure sensors capture this movement, translating it into directional data.

How it meets the restrictions: Uses no gyroscopes, liquids, magnets, cameras, or pendulums. Relies on simple pressure sensors and solid objects, fitting in a walnut-sized housing.

=== Q261 ===
How it works: Small solid objects are placed inside the housing. As the pole leans, these objects press against pressure-sensitive contacts, indicating direction and magnitude of the lean.  
Why it works: The objects move with the housing's tilt, triggering contacts that translate motion into directional data.  
How it meets the restrictions: Uses only pressure-sensitive contacts, no gyroscopes, liquids, or external components, fitting in a walnut-sized housing.

=== Q263 ===
How it works: Small balls are placed in the housing. Gravity causes the balls to roll to the lowest side, pressing against pressure pads inside. The pads signal the direction and angle of the lean.  
Why it works: The balls move based on gravity, aligning with the direction of the lean. Pressure pads detect the balls' position, translating it into directional data.  
How it meets the restrictions: Uses simple contacts/pads, no moving parts, no power source, and works in harsh environments for decades.


---
# U69
PROBLEM
A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.

PASS CRITERIA
Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.

FAILS IF
Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.

=== Q267 ===
How it works: The robot applies a thin layer of a gel-like substance under its foot, similar to slug slime. When the robot moves its foot forward in narrow strips, the gel liquefies slightly, allowing the foot to grip the wall. When the foot rests, the gel solidifies, reattaching the robot.

Why it works: The gel transitions between a solid and liquid state, enabling the robot to move forward without lifting its foot. The solid state provides adhesion, while the liquid state allows for controlled movement.

How it meets the restrictions: The gel is harmless, no lifting occurs, and no suction cups or magnets are used. The foot remains in contact with the wall, adhering to all given constraints.


---
# U36
PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

=== Q278 ===
How it works: Sensors agree on a single moment to send their message. At that moment, all send simultaneously. The device, needing three seconds between destructions, cannot blot out all messages.  
Why it works: Mass transmission overwhelms the device’s destruction rate. It can only destroy one message every three seconds, so most messages survive.  
How it meets the restrictions: All sensors use exact clocks to synchronize. No device is removed or fooled. Messages are sent in one agreed moment, meeting the single message and three-second constraints.

=== Q280 ===
How it works: Sensors synchronize to a single moment, sending messages simultaneously.  
Why it works: The device destroys one message every three seconds, so a burst of messages overwhelms it, ensuring at least some reach the receiver.  
How it meets the restrictions: All sensors use exact clocks, sending at the agreed moment. No device modification or external interference is needed.

=== Q282 ===
How it works: Sensors transmit in synchronized batches every 3 seconds, ensuring no overlap with the faulty device's active window.  
Why it works: By spacing transmissions evenly, the faulty device can only destroy one message per 3-second interval, allowing the rest to pass.  
How it meets the restrictions: Synchronization is achievable with exact clocks; no external devices or changes are needed.

=== Q284 ===
How it works: Sensors synchronize to send messages at the same moment, ensuring all messages are received simultaneously.  
Why it works: The device destroys one message every three seconds, so receiving all messages at once prevents it from destroying any.  
How it meets the restrictions: All sensors have exact clocks, so synchronized sending is possible. The device cannot be removed or outshouted, so coordination via a single agreed moment works.

=== Q285 ===
How it works: Sensors synchronize to transmit in batches every 3 seconds, ensuring no overlap with the faulty device's active period.  
Why it works: By spacing transmissions evenly, the faulty device can only destroy one message per 3-second window, allowing most to pass.  
How it meets the restrictions: Batch timing respects exact clocks, avoids outshouting, and uses no dummy devices.

=== Q286 ===
How it works: Sensors synchronize to send messages at the same moment, ensuring all messages are received simultaneously.  
Why it works: The device can only destroy one message every three seconds, so a burst of messages overwhelms it, preventing individual messages from being destroyed.  
How it meets the restrictions: All sensors use exact clocks for synchronization, no external interference is used, and the solution fits within the single device’s constraints.

=== Q287 ===
How it works: Sensors synchronize to send messages at one agreed moment, ensuring all transmit simultaneously.  
Why it works: The device needs three seconds between messages, so simultaneous sending avoids overlap.  
How it meets the restrictions: All sensors have exact clocks, ensuring synchronized transmission. The device cannot be fooled, and messages are sent as single messages, avoiding interference.


---
# U13
PROBLEM
A thin anchor, as long as an arm, is to dig itself upright into firm, water-covered sand on the sea floor. Its motor is weak: pushing the anchor in with steady force gets it only a hand's breadth deep, since the sand packs tightly around it and grips it. Drilling heads, water jets, pumps and hammering from above are ruled out. The anchor's housing may consist of two halves that the motor can move slightly apart and together.

PASS CRITERIA
Required: contract the housing quickly, so that the surrounding sand no longer grips it (because the sand loosens to a fluid-like mixture with inflowing water, or because a short-lived gap or loose zone arises beside the housing); move downward during or directly after the contraction, before the sand packs tightly again; then expand and repeat the cycle. Mentioning water or fluid sand is not required.

FAILS IF
Steady stronger pushing; drill, jets, pump, hammer; opening and closing slowly so that the sand packs again before the anchor moves; only expanding for hold, with no reduction of the grip of the sand while moving down.

=== Q303 ===
How it works: The anchor's housing, consisting of two halves, is slightly moved apart and together to create a "snapping narrow" motion, allowing the anchor to release sand and slip deeper.  
Why it works: This motion mimics the clam's ability to spread and snap its shell, creating a cloud of sand that allows the anchor to slip down as the sand settles.  
How it meets the restrictions: The method uses only the motor's slight movement, avoiding drilling, jets, or hammering, and works within the weak motor's capability.


---
# U64
PROBLEM
A camera on a jolting off-road vehicle is mounted on a fast motorized joint and should keep pointing steadily at a distant target. At present, a program detects in the picture that the target has slipped and then turns the camera back. This takes a tenth of a second, but the jolts last only a twentieth. So the correction always comes too late. A faster computer and mechanical damping are ruled out. Small, cheap additional sensors may be mounted on the vehicle or camera.

PASS CRITERIA
Required: a sensor for rotation/movement (gyroscope or similar) measures the jolt directly; its signal goes straight to the joint, which turns the camera in the opposite direction by the same amount, without waiting for the image; the picture may be used for slow fine correction (optional).

FAILS IF
Faster image processing, damping; correction from the image alone; digital image stabilization afterward only.

=== Q313 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement. Direct connection from the sensor to the motor allows immediate adjustment.  
Why it works: The sensor detects jolts instantly, triggering the motor to turn the camera before the image is blurred. The short response time matches the jolt duration.  
How it meets the restrictions: Uses small, cheap sensors; no waiting for image evaluation; avoids complex systems.

=== Q314 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement. Direct connection from the sensor to the motor allows immediate adjustment.  
Why it works: The sensor detects jolts instantly, triggering the motor to turn the camera before the image is processed, matching the speed of the jolt.  
How it meets the restrictions: It uses small, cheap sensors and direct wiring, avoiding complex systems and meeting the need for speed.

=== Q320 ===
How it works: Install rotation sensors behind the camera and vehicle, mimicking the inner ear's vestibular system, to detect rapid head/joint movements. These sensors send immediate signals to a microcontroller, which adjusts the camera's motor in real-time.  
Why it works: The sensors detect motion before the image is processed, similar to how the inner ear predicts head movement. This allows the camera to adjust before the jolt causes the image to blur.  
How it meets the restrictions: Sensors are small, cheap, and easy to install. They provide direct, fast feedback, avoiding the need for a faster computer or complex damping systems.


---
# U22
PROBLEM
In an archive, robots copy old books letter by letter. A checking robot arrives a few minutes after copying. It lays the original and the copy side by side and finds places where they differ. But both look exactly alike, the same paper and ink, and are often swapped, so it does not know which of the two is wrong, and half of its corrections spoil the original. A third version does not exist. The working steps of both robots may be changed. In the end, all books in the archive, old and new, should contain the same correct text, and every copy may itself be copied later.

PASS CRITERIA
Required: at the time of checking, a visible sign shows reliably which book of the pair is the original and which is the fresh copy; the checking robot corrects the fresh copy to match the original. The sign must also work when a copy is copied later. Typical solution: finished books carry a stamp, a fresh copy has none at first, and it is stamped only after the check or with delay. Also passes: a temporary mark on the fresh copy that is removed after the check, or marks such as a date or generation number that show the order of every pair.

FAILS IF
Third version or majority vote; guessing by language or meaning; telling the books apart only by their place on the table; marking the copy so that both look the same during checking; a mark that no longer shows the order when a copy is copied.

=== Q392 ===
How it works: Use timestamped stamps on original books. When a copy is made, it is stamped with a unique identifier after a few minutes. The checking robot compares the original and copy, identifying differences. If a discrepancy is found, it references the timestamp to determine which book is newer and thus more likely to be correct, applying corrections only to the newer copy.

Why it works: Timestamps provide a reliable reference to distinguish between original and copy, reducing the risk of correcting the original. The unique identifier ensures that corrections are applied to the correct version, minimizing errors.

How it meets the restrictions: Stamps are applied only to copies after a delay, ensuring the original remains unaltered. The system avoids third versions, maintains correct text in all books, and allows for future copying without conflict.


---
# U47
PROBLEM
A closed drum is filled with fine dry powder, and somewhere deep in it are ten hard lumps the size of walnuts. The lumps are about as dense as the powder. They have to be removed, but the powder may not be poured out, sieved, stirred, or made wet, since it is sensitive. The lid at the top can be opened, though only the uppermost layer can be reached. The drum may be moved from outside in any manner.

PASS CRITERIA
Required: shake/vibrate the drum up and down (repeated jolts); fine powder trickles into gaps beneath the large lumps, so they rise step by step to the top; there they are picked out through the lid.

FAILS IF
Pouring out, sieving, stirring, wetting; claiming the lumps sink; turning it upside down only once with no shaking.

=== Q397 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, settle lower, but repeated shaking allows them to move upward, eventually reaching the top layer.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.

=== Q398 ===
How it works: Shake the drum vigorously to simulate road bumps, causing the dense lumps to rise due to their greater mass.  
Why it works: The lumps, being denser, will settle higher in the drum during shaking, moving toward the top where they can be accessed.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The lid is opened to remove the lumps once they reach the top.

=== Q399 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top.  
Why it works: The lumps are denser than the powder, so they settle lower. Shaking moves them upward, where they can be accessed through the open lid.  
How it works: Shaking mimics the road bumps, causing the lumps to climb toward the surface.  
Why it works: The movement creates a flow that lifts the lumps, as described in the correspondence.  
How it meets the restrictions: No powder is poured, sieved, or made wet; only shaking is used, which is allowed.

=== Q400 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, sink, but repeated shaking allows them to move upward through the powder, as described in the letter.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.

=== Q402 ===
How it works: Shake the drum vigorously to cause the lumps to rise due to the repeated motion.  
Why it works: The lumps, being denser, will settle lower, but the shaking causes them to move upward as the powder shifts.  
How it meets the restrictions: No pouring, sieving, stirring, or wetting is done. The lid is opened to remove the lumps from the top layer.

=== Q403 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, sink, but repeated shaking allows them to move upward through the powder, as described in the letter.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.

=== Q404 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top due to their density and the motion-induced fluidization of the powder.  
Why it works: The lumps, being denser, will settle lower, but shaking creates turbulence that lifts them upward, allowing them to reach the accessible upper layer.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is moved (shaken) and the lid is opened to retrieve the lumps.

=== Q405 ===
How it works: Move the drum in a zigzag pattern to create controlled jolts, causing the hard lumps to rise toward the top.  
Why it works: The jolts mimic the road bumps in the letter, making the lumps climb toward the lid due to their density and the powder's flow.  
How it meets the restrictions: No powder is poured, sieved, or made wet; the drum is moved, and only the upper layer is accessed.

=== Q406 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top due to their density.  
Why it works: The lumps are as dense as the powder, so shaking causes them to settle toward the top over time.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is moved (shaken), and only the uppermost layer is accessible.

=== Q407 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top.  
Why it works: The lumps are denser than the powder, so they settle lower. Shaking moves them upward due to the difference in density and the motion-induced fluidization of the powder.  
How it works: The shaking mimics the road bumps, causing the lumps to climb toward the lid. The powder remains dry and undisturbed, and no external materials are added. The lid can be opened to remove the lumps once they reach the top.


---
# U34
PROBLEM
The glass cover of an instrument reflects four percent of the light at each surface, and this glare disturbs the reading. The cause is the abrupt step from air to glass. Reflection should almost disappear for all colors and many directions of view at once. An additional thin coating of a single thickness helps only with one color, and coatings of any kind, also in several layers, peel off at the place of use and are ruled out. Tinted glass, polarizing filters and tilting are ruled out. The surface of the glass itself may be worked as finely as desired.

PASS CRITERIA
Required: cover the surface with closely spaced tiny cones/bumps smaller than the wavelength of light, narrowing outward; thus the material changes gradually from air to glass; without an abrupt step there is hardly any reflection for all colors and angles. (A porous zone with gradually changing density made in the glass itself also passes.)

FAILS IF
Any added coating, with one or several layers; tint, polarizer, tilting; coarse roughening (matt glass) that only scatters the light.

=== Q419 ===
How it works: Use a gradient-index (GRIN) glass surface that gradually transitions from air to glass.  
Why it works: The gradual change minimizes reflection by reducing the abrupt step between air and glass, preventing light from reflecting off the interface.  
How it meets the restrictions: It avoids coatings, tinting, and mechanical adjustments, and can be manufactured to meet fine surface requirements.


---
# U26
PROBLEM
A long flexible robot arm hangs from a balloon and is to fasten itself to a lamp post somewhere within its reach. There is no camera and no distance sensor, and the position of the post is unknown. The only sensors are contact pads along the arm. The arm can bend toward any side at every point. Hooks, magnets and glue are ruled out, and the arm must hold on to the smooth post even in wind.

PASS CRITERIA
Required: the arm sweeps through space in circles or other systematic search movement until a pad touches the post; contact triggers bending toward the touched side; further contacts continue the bending, so that the arm winds around the post and holds. Winding or wrapping around the post is enough; the number of turns need not be stated.

FAILS IF
Camera, distance sensor, hooks, magnets, glue; grasping with no search movement; only pressing against the post.

=== Q453 ===
How it works: The arm uses tactile sensors to detect the lamp post. It moves randomly, adjusting its shape to find the post. Once contact is made, it curls around the post using its flexibility.

Why it works: The arm's ability to bend and adjust allows it to navigate toward the post. Tactile feedback helps it identify the post's location, and curling around it provides a secure grip.

How it meets the restrictions: No cameras or sensors beyond tactile pads. It uses natural flexibility to wrap around the post, avoiding hooks, magnets, or glue. The grip is strong enough to hold in wind.


---
# U24
PROBLEM
An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.

PASS CRITERIA
Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.

FAILS IF
Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.

=== Q470 ===
How it works: Attach a blank tape on both sides of the original tape.  
Why it works: The blank tape compensates for the two centimeters lost at each end in each round. With 50 rounds, 10 centimeters are lost per side, so the blank tape covers the missing meter.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape, no repairs, no other machines). The blank tape is attached on both sides, and the total loss is accounted for.


---
# U29
PROBLEM
An inspection device is to move through a slippery, winding pipe the width of an arm. Wheels, tracks and propellers slip or get stuck, there is no current of water, and a cable cannot pull it. The device consists of a chain of five soft segments. Each segment can do only one thing: become short and thick or long and thin. When thick, it presses firmly against the wall of the pipe.

PASS CRITERIA
Required: thick segments anchor against the wall while other segments become long and thin and push forward (or short and are pulled up); the thick zone travels along the chain (opposite to the direction of travel, or an equivalent valid sequence), so that at any time at least one segment is anchored; repetition moves the device forward.

FAILS IF
Wheels, tracks, propellers, cable; all segments changing at the same time; changing thickness without anchoring order.

=== Q547 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.

Why it works: The alternating thick and thin segments create a wave-like motion, pushing the device forward without slipping. The segments adapt to the pipe's shape, allowing movement through tight spaces.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe's texture and width, avoiding getting stuck or slipping.

=== Q549 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.  
Why it works: The alternating thick and thin segments create a wave-like motion, pushing the device forward without slipping.  
How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe’s winding shape and slippery surface.

=== Q550 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.  
Why it works: The alternating thickness creates a wave-like motion, pushing the device forward without slipping. The segments adjust to the pipe's curvature.  
How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe's shape and slipperiness.


---
# U78
PROBLEM
A walking robot carries a load of twenty kilograms, rigidly fastened to its back. With each step the body goes up and down five centimeters, two steps per second, and the load must be lifted and caught again each time. The peaks of force damage the leg joints. The robot must keep its gait and load. Motors to move the load and energy-absorbing dampers alone are ruled out. The way the load is attached to the body may be redesigned.

PASS CRITERIA
Required: attach the load via an elastic suspension (flexible pole, soft springs, elastic straps) that is soft enough for the load to stay at nearly constant height while the body moves up and down, so that the peaks of force become small. The softness must be expressed in one of these ways: the suspension is called soft/very flexible and the load is said to stay nearly level while the body moves; or its own swinging is said to be slower than the step rhythm. Naming a frequency is optional. "Springs to absorb the shocks" with neither of these does not pass.

FAILS IF
Rigid attachment, only padding or hard springs; motors; reducing load or changing the gait; damper alone; springs tuned exactly to the step rhythm (resonance).

=== Q602 ===
How it works: A soft, elastic suspension system is attached between the robot's back and the load. The suspension allows the load to move up and down with the robot's steps, maintaining a constant height.  
Why it works: The elastic suspension absorbs the vertical motion, distributing the force evenly and preventing peak stresses on the joints.  
How it meets the restrictions: The load is softly suspended, not rigidly attached, allowing natural movement without damaging joints. It maintains the robot's gait and load, using only mechanical design, not motors or dampers.


---
# U39
PROBLEM
A mooring line holds a small raft. The line must be short and stiff in daily use, so that the raft stays in place. A few times a year a violent jerk occurs which tears any stiff line, because it cannot give way. An elastic line would absorb the jerk but lets the raft drift every day, and it throws the raft back like a slingshot. A thicker line does not fit through the eye. Ropes and cords of any sort may be used and worked in any way.

PASS CRITERIA
Required: lay part of the strong line in folds or loops, fastened together with weaker threads/stitches; these are strong enough for daily loads, so the line is short and stiff; in a jerk the weak ones break one after another before the main line, releasing length and using up energy; the main line stays whole.

FAILS IF
Thicker or simply elastic line; a single weak link that breaks and frees the raft; all extra length released with no resistance.

=== Q650 ===
How it works: A series of short, stiff segments connected by weak knots, mimicking the abalone shell's structure, are used as the mooring line. Each segment acts as a loop, with knots that break under stress, allowing the line to absorb the jerk without tearing.

Why it works: The weak knots break before the main line, distributing the force and preventing tearing. The stiff segments keep the line short and rigid daily, while the knots allow controlled energy absorption during jerks.

How it meets the restrictions: The line remains short and stiff for daily use. The weak knots allow it to absorb violent jerks without breaking, and it can be tied and worked as required.

=== Q655 ===
How it works: A composite line made of alternating stiff and elastic sections, tied in loops with weak knots, is used.  
Why it works: The stiff sections provide strength and stiffness for daily use, while the elastic sections absorb sudden jerks without breaking. The weak knots allow controlled failure during a jerk, releasing sections gradually.  
How it meets the restrictions: The line is short and stiff daily, elastic for shocks, and can be tied in loops without needing thick or specialized materials.


---
# U60
PROBLEM
Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.

PASS CRITERIA
Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)

FAILS IF
Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.

=== Q689 ===
How it works: Robots use simple collision avoidance sensors to detect and navigate around others. Loaded robots stay straight, while empty ones swerve to avoid collisions.  
Why it works: This mimics ant behavior, where loaded robots maintain a steady path, and empty ones adjust to avoid blocking.  
How it meets the restrictions: No external control, no signals, no markings. Robots only react to immediate front obstacles, ensuring safe, uncontrolled traffic flow.


---
# U45
PROBLEM
An open pond, three meters deep, is to store heat from the sun and supply hot water of 70 degrees from its bottom, day and night. In a normal pond this fails: water warmed at the bottom becomes lighter, rises, and gives off its heat to the air at the surface. Covers, floating sheets, glass and walls inside the pond are ruled out. The sun must shine in freely. The water does not have to be drinkable, and cheap substances may be added.

PASS CRITERIA
Required: dissolve salt so that concentration increases with depth (strong brine at the bottom, fresh water on top, gradient between); the heavy brine stays at the bottom even when hot, so no rising; the still layers above insulate; sun heats the (dark) bottom; heat is taken from the bottom layer.

FAILS IF
Covers, glass, walls; the same salt content everywhere; pumps that mix the water; insulation of the floor alone.

=== Q720 ===
How it works: Use a dense, heat-retaining material like salt or heavy minerals mixed into the bottom of the pond to increase density, preventing warm water from rising.  
Why it works: The dense material keeps the bottom layer heavy and hot, resisting convection. The heat is retained near the bottom, allowing hot water to be drawn from the bottom without mixing.  
How it meets the restrictions: No covers or barriers, allows sunlight in, uses non-drinkable water, and adds cheap substances like salt.


---
# U57
PROBLEM
Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.

PASS CRITERIA
Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.

FAILS IF
Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.

=== Q734 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values.  
Why it works: The repeating pattern of pressure rings allows identification of the correct time alignment, compensating for the clock error.  
How it meets the restrictions: It uses relative changes, not absolute values, so no events are needed, and it matches the records despite different starting points.

=== Q735 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values. Use the consistent relative changes to synchronize the two records.  
Why it works: The relative pressure patterns are the same, so aligning them based on these patterns ensures accuracy despite the time difference.  
How it meets the restrictions: It uses only relative data, avoiding absolute values. It doesn’t require knowing the exact time offset, and it works with the given data without additional events.

=== Q739 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends. Use the consistent, even rate of the faulty clock to synchronize the data.  
Why it works: The relative patterns of pressure changes are consistent over time, allowing alignment regardless of the initial offset. The even rate of the faulty clock ensures accurate synchronization.  
How it meets the restrictions: It avoids relying on absolute values, uses only relative trends, and accounts for the faulty clock's even rate, ensuring accurate merging of records.

=== Q740 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values.  
Why it works: The repeating pattern of pressure rings allows identification of the correct time alignment, compensating for the clock error.  
How it meets the restrictions: It uses relative changes, not absolute values, so no events are needed, and it matches the records despite different starting points.

=== Q741 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values.  
Why it works: The repeating pattern of pressure rings allows synchronization despite clock errors.  
How it meets the restrictions: Matches the ups and downs, ignores absolute values, and aligns records without noted events.

=== Q742 ===
How it works: Align the records by matching the pattern of air pressure fluctuations, ignoring absolute values. Use the consistent rhythm of the rings (pressure changes) to synchronize the two records.  
Why it works: The repeating pattern of pressure changes allows identification of corresponding points, compensating for the clock error.  
How it meets the restrictions: It uses only the relative changes, not absolute values, and matches the rhythmic pattern to align the records without relying on exact timestamps.

=== Q743 ===
How it works: Align the records by matching the pattern of air pressure variations, ignoring absolute values. Use the consistent rhythm of pressure changes to synchronize the two records.  
Why it works: The rhythmic ups and downs in the pressure data correspond to the same environmental conditions, allowing for alignment despite clock errors.  
How it meets the restrictions: The method ignores absolute values, focuses on relative patterns, and does not require event notes, satisfying the problem's constraints.

=== Q744 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends.  
Why it works: Pressure changes follow consistent patterns over time, allowing synchronization through relative differences rather than absolute measurements.  
How it meets the restrictions: It avoids needing exact time alignment, uses relative data to bypass the clock error, and ensures no events are double-counted.


---
# U54
PROBLEM
A robot sits on a rock and has a single simple camera. It must decide which of several branches in front of it is nearest and whether it can be reached with its arm of known length. All branches look equally thick in the image, and their true size is unknown. A second camera, sonar, laser, and focusing are not available. The robot can move its body a few centimeters, very accurately, and nothing in the scene is moving.

PASS CRITERIA
Required: move the camera sideways a known distance; compare the images; near branches shift more in the image than far ones; from shift and own movement calculate distance and compare it with the arm's length.

FAILS IF
Second camera, sonar, laser, focus; judging by apparent size or brightness in a single picture; only turning the camera on the spot without displacement. (Moving a known distance toward the branches and calculating the distance from how much each one grows in the image passes.)

=== Q779 ===
How it works: The robot rocks its body sideways by a known distance, mimicking the mantis's movement. It observes how branches shift in the image. Near branches shift greatly, far ones shift little.  
Why it works: Rocking creates a known sideways shift, allowing the robot to calculate branch distance via image shift. Near branches appear larger, far ones smaller, indicating proximity.  
How it meets the restrictions: No extra sensors; uses only a camera and body movement. No moving parts or external devices, adhering to the constraints.

=== Q780 ===
How it works: The robot rocks its body sideways by a known distance, mimicking the mantis' movement. It observes how branches shift in the image. Nearby branches shift more (like the finger), while distant ones shift less (like the tree).  
Why it works: The sideways movement creates a parallax effect. Nearby branches appear to move more in the image, allowing the robot to calculate depth based on shift magnitude.  
How it meets the restrictions: No additional sensors or cameras are used. The robot's body movement is precise and controlled, and the scene is static, ensuring accurate depth estimation.


---
# U01
PROBLEM
Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.

PASS CRITERIA
Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.

FAILS IF
Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.

=== Q879 ===
How it works: Drones use visual detection to identify neighbors circling down, triggering a relay signal to nearby drones.  
Why it works: Circles signal an injured animal, allowing drones to coordinate and converge on the target.  
How it meets the restrictions: No radio or maps, relying on visual cues and drone-to-dronet communication to locate and assist injured animals efficiently.


---
# U72
PROBLEM
A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.

PASS CRITERIA
Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)

FAILS IF
Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.

=== Q935 ===
How it works: The barge is divided into multiple sealed compartments, each with its own watertight wall and independent floodgate. A single hole allows water to enter only one compartment, which is then sealed off and drained.  
Why it works: The design ensures that water from a single hole is contained within one compartment, preventing the barge from sinking. The compartments remain buoyant as long as they are not fully flooded.  
How it meets the restrictions: The barge uses no pumps, repair robots, or thickening materials. It is divided into compartments, allowing it to handle any hole size without exceeding its load capacity.
