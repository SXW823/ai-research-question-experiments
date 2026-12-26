# Disputed answers

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U12
PROBLEM
A climbing robot is to walk up smooth glass facades. Each foot must hold firmly for as long as the robot hangs from it, and a moment later come off with almost no force, ten thousand times in a row, without residue. Suction cups, magnets, glue, and claws are ruled out. A dry material that is covered with millions of soft, slanted microscopic hairs and clings to glass on close contact is available. So far, the feet either slip off or cannot be pulled away.

PASS CRITERIA
Required: set the foot down and load it by pulling along the surface (downward/in the direction in which the hairs lie), which brings the hairs into contact and makes them hold; release it by peeling from one edge or changing the angle/direction so that hairs detach row by row with little force.

FAILS IF
Suction, glue, magnets, claws; pulling the whole foot straight off at once; no difference between holding and releasing motion.

=== Q145 ===
How it works: Lifting the pad from one edge, detaching with very little force, and pulling the pad along the glass so that it holds.  
Why it works: The foot pad with slanted hairs creates a vacuum seal upon contact, allowing firm grip. Detaching from one edge minimizes force, and pulling along the glass ensures clean release.  
How it meets the restrictions: No suction, magnets, glue, or claws are used. The slanted hairs provide adhesion without residue, enabling repeated use.

=== Q155 ===
How it works: Lifting the pad from one edge, detaching with very little force, and pulling the pad along the glass so that it holds.  
Why it works: The foot pad with slanted hairs creates a vacuum seal when pressed against the glass, allowing firm adhesion. Detaching from one edge minimizes the force needed to release, and pulling along the glass ensures the hairs reset properly.  
How it meets the restrictions: No suction cups, magnets, glue, or claws are used. The dry material with slanted hairs adheres and releases cleanly, meeting the requirement for ten thousand cycles with no residue.


---
# U36
PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

=== Q268 ===
How it works: Sensors agree on a single moment to send their message. All messages are sent simultaneously, ensuring the faulty device is overwhelmed and cannot process them all.  
Why it works: By sending all messages at once, the device is flooded with messages, making it impossible to destroy all of them due to its three-second cooldown.  
How it meets the restrictions: Messages are sent as a single batch, adhering to the one agreed moment. The device cannot be removed or fooled, and all sensors use exact clocks to synchronize.

=== Q269 ===
How it works: Sensors agree on a single moment to send their message. All messages are sent simultaneously, ensuring the faulty device is overwhelmed and cannot process them all.  
Why it works: Sending messages at the same time reduces the rate at which the device can destroy them, as it only has three seconds between each destruction.  
How it meets the restrictions: All sensors use exact clocks to synchronize, ensuring messages are sent at the agreed moment. The device cannot be removed or fooled, so the solution relies on timing and coordination.

=== Q272 ===
How it works: Sensors agree on a single moment to send their message, ensuring all messages are transmitted simultaneously. The device, which takes three seconds between messages, is overwhelmed by the burst of messages, preventing it from destroying all.  
Why it works: Sending all messages at once overwhelms the faulty device, which can only process one message every three seconds. With a thousand messages sent simultaneously, the device cannot destroy all, reducing losses.  
How it meets the restrictions: All sensors use exact clocks to synchronize, adhering to the requirement. The solution does not remove, outshout, or fool the device, staying within constraints.

=== Q273 ===
How it works: Sensors agree on a single moment to send their message. At that moment, all send simultaneously. The device, needing three seconds between destructions, cannot blot out all messages.  
Why it works: Mass transmission overwhelms the device’s destruction rate. It can only destroy one message every three seconds, so most messages survive.  
How it meets the restrictions: All sensors use exact clocks to synchronize. No device is removed or fooled. Messages are sent in one agreed moment, meeting the single message and three-second constraints.

=== Q276 ===
How it works: Sensors synchronize to send messages at one agreed moment, ensuring all transmit simultaneously.  
Why it works: The device needs three seconds between messages, so simultaneous sending avoids overlap.  
How it meets the restrictions: All sensors have exact clocks, ensuring synchronized transmission. The device cannot be fooled, and messages are sent as single messages, avoiding interference.


---
# U57
PROBLEM
Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.

PASS CRITERIA
Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.

FAILS IF
Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.

=== Q364 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values. Use the consistent relative changes to synchronize the two records.  
Why it works: The relative pressure patterns are the same, so aligning them based on these patterns ensures accuracy despite the time difference.  
How it meets the restrictions: It uses only relative data, avoiding absolute values. It doesn’t require knowing the exact time offset, and it works with the given data without additional events.

=== Q365 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends. Use the consistent, even rate of the faulty clock to synchronize the data.  
Why it works: The relative patterns of pressure changes are consistent over time, allowing alignment regardless of the initial offset. The even rate of the faulty clock ensures accurate synchronization.  
How it meets the restrictions: It avoids relying on absolute values, uses only relative trends, and accounts for the faulty clock's even rate, ensuring accurate merging of records.

=== Q367 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative trends.  
Why it works: Pressure changes follow consistent patterns over time, allowing synchronization through relative differences rather than absolute measurements.  
How it meets the restrictions: It avoids needing exact time alignment, uses relative data to bypass the clock error, and ensures no events are double-counted.


---
# U24
PROBLEM
An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.

PASS CRITERIA
Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.

FAILS IF
Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.

=== Q472 ===
How it works: Attach a blank tape on both sides of the original tape.  
Why it works: The blank tape compensates for the two centimeters lost at each end in each round. With 50 rounds, 10 centimeters are lost per side, so the blank tape covers the missing meter.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape, no repairs, no other machines). The blank tape is attached on both sides, and the total loss is accounted for.


---
# U72
PROBLEM
A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.

PASS CRITERIA
Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)

FAILS IF
Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.

=== Q494 ===
How it works: The barge is divided into dry compartments by watertight walls, each capable of holding half the barge's interior. If a hole appears, the affected compartment is sealed off, and the rest remain dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, allowing the barge to stay afloat even with a hole.  
How it meets the restrictions: The design uses no pumps, robots, or thicker hulls. Compartments are arranged to hold half the load, ensuring stability even with a hole.

=== Q500 ===
How it works: The barge is divided into dry compartments by watertight walls, each capable of holding half the barge’s interior. If a hole appears, only the compartment containing the hole fills with water, while others remain dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, maintaining buoyancy. The barge’s load is distributed to keep the dry compartments filled, ensuring stability.  
How it meets the restrictions: The design avoids pumps and thickening the hull. It allows the barge to stay afloat even with a hole, as only part of the interior is flooded, and the load is managed to balance the compartments.


---
# U35
PROBLEM
A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.

PASS CRITERIA
Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.

FAILS IF
Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.

=== Q763 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the natural light patterns, making the platform appear lighter from below, confusing the birds and reducing their flight response.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.


---
# U41
PROBLEM
A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.

PASS CRITERIA
Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.

FAILS IF
Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.

=== Q808 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing the scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only heat treatment and compression.

=== Q810 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only thermal treatment and compression.

=== Q811 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only thermal treatment and compression.


---
# U62
PROBLEM
Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.

PASS CRITERIA
Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.

FAILS IF
Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.

=== Q876 ===
How it works: Robots use the energy from charging stations to navigate and gather. They stay at stations until energy is low, then move to others. Surplus robots switch off when energy is insufficient.

Why it works: Stations with more energy attract more robots, balancing distribution. Robots self-regulate by switching off when energy is low, ensuring efficient use.

How it meets the restrictions: No counting or messaging; robots act based on energy levels. Charging stations vary in size, and robots adapt without prior planning. Surplus robots self-destruct, meeting the surplus condition.


---
# U80
PROBLEM
A knife in a harvesting machine cuts stalks that contain sand. After one day its edge is round, and the machine must be stopped for grinding. The knife may not be made completely of the hardest material, since this breaks as soon as a stone hits it. Automatic grinding devices, coolants, replaceable blades and lower speed are ruled out. It does not matter if the knife loses some material over the months. The blade may be made up of several materials.

PASS CRITERIA
Required: build the blade in layers: a thin very hard layer (on one side or in the middle) and a tougher, softer material beside it; in use the softer material wears away faster, so the thin hard layer constantly protrudes as a sharp edge; the tough part protects from breaking.

FAILS IF
Blade completely of hard material; grinding device, exchange, coolant, slower; coating both sides equally hard with no difference in wear at the edge; soft blade only.

=== Q877 ===
How it works: A blade with a thin hard layer and a tougher softer material behind it, with a cutting edge that stays sharp by itself. Sand is removed faster by the softer material.  
Why it works: The hard layer resists wear from sand, while the softer material behind it removes sand efficiently. The edge remains sharp due to self-sharpening properties.  
How it meets the restrictions: The blade uses multiple materials, avoiding complete hardness. It doesn’t require grinding, coolants, or replaceable parts, and can lose material over time.

=== Q879 ===
How it works: A blade with a thin hard layer and a tougher softer material behind it, with a cutting edge that stays sharp by itself. Sand is removed faster by the softer material.  
Why it works: The hard layer resists wear from sand, while the softer material behind it absorbs impact and removes sand efficiently, maintaining the edge.  
How it meets the restrictions: The blade uses multiple materials, avoiding complete hardness. It doesn’t require grinding, coolants, or replaceable parts, and can lose material over time.

=== Q880 ===
How it works: A blade with a thin hard layer and a tougher softer material behind it, with a cutting edge that stays sharp by itself. Sand is removed faster by the softer material.  
Why it works: The hard layer resists wear from sand, while the softer material behind it removes sand efficiently. The edge remains sharp due to self-sharpening properties.  
How it meets the restrictions: The blade uses multiple materials, avoiding complete hardness. It doesn’t require grinding, coolants, or replaceable parts, and allows for material loss over time.


---
# U37
PROBLEM
The window of an underwater camera in a warm harbor becomes overgrown with slime, algae and barnacles within three weeks. Wipers wear out, poison and electric current are forbidden, and nobody can dive down for cleaning. The camera must see clearly for a year. The growth always begins with a thin slime on the outermost surface and holds only to that. There is room for up to a few millimeters of material in front of the window, and a small spring drive is available.

PASS CRITERIA
Required: several thin transparent layers/films (or a supply of film, or slowly dissolving/eroding layer) lie over the window; from time to time the outermost is removed together with all growth, and a clean one appears beneath; number/interval suited to a year (a rough idea is enough).

FAILS IF
Wipers, poison, electric current, divers; a single permanent layer; only non-stick coating.

=== Q918 ===
How it works: A camera window is covered with an outermost transparent film. Algae and barnacles grow on the film's outer surface, but are blocked by a thin layer of clean film in front. The clean film is replaced periodically.  
Why it works: The clean film prevents growth from reaching the camera window. Regular replacement maintains clarity.  
How it meets the restrictions: The film stack allows up to a few mm of growth. Replacement is done via spring drive without diving or electricity.


---
# U38
PROBLEM
A light bridge of metal bars stands in a remote valley. How it will be used is unknown, and traffic changes over the years. It should have as little material as possible, yet be strong where it is needed. A small robot lives permanently on the bridge. It can rework the bars in any way, but only a few grams of metal a day, and it may carry simple measuring instruments for the bar on which it stands. It has no plan of the bridge, no computer model and no contact with engineers.

PASS CRITERIA
Required: the robot goes around and measures strain at each bar under real use; where strain is high, it adds material; where strain stays low, it removes material; it keeps doing this permanently, so the structure adapts to changing traffic, by local rule only. Optional: minimum thickness.

FAILS IF
Central plan, model or engineer; one-time reinforcement; the same thickness everywhere; only adding without removing.

=== Q927 ===
How it works: The robot continuously monitors stress points by measuring deformation on each bar. It reinforces thinnest areas by adding metal, and removes excess metal from less stressed regions.  
Why it works: The robot adapts the bridge's structure in real-time, optimizing strength where needed while minimizing material.  
How it meets the restrictions: It uses minimal daily metal, no external plans, and no complex systems, relying on simple measurements and local adjustments.

=== Q928 ===
How it works: The robot continuously monitors stress points by measuring subtle deformations in the metal bars. It reinforces thin areas by adding small, strategically placed metal segments and removes excess material from less stressed regions.  
Why it works: The robot uses real-time data to adapt the bridge's structure, ensuring strength where needed and minimal material use.  
How it meets the restrictions: It uses only a few grams daily, no computer models, and operates autonomously without external contact.

=== Q930 ===
How it works: The robot continuously monitors stress points by measuring subtle vibrations and deformations on the bars. It reinforces thin areas by adding small, strategically placed metal segments and removes excess material from less stressed regions.  
Why it works: The robot uses real-time data to adapt the bridge’s structure, ensuring strength where needed and minimal material use.  
How it meets the restrictions: It uses only a few grams daily, no computer models, and operates autonomously without external contact.
