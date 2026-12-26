# Blind grading, part 4 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U62
PROBLEM
Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.

PASS CRITERIA
Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.

FAILS IF
Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.

=== Q721 ===
How it works: Robots move toward stations based on energy output, attracted by stronger signals. They cluster around larger stations, where more survive due to higher energy supply. Smaller stations attract fewer robots, which die off naturally.  
Why it works: Larger stations provide more energy, sustaining more robots, while smaller ones sustain fewer. This mimics the chick's nerve cell pruning, where only sufficient cells survive.  
How it meets the restrictions: No counting or messaging, no pre-planning. Robots self-regulate, with surplus dying off, matching the problem's constraints.

=== Q722 ===
How it works: Robots move toward stations based on energy output, attracted by stronger signals. They cluster around larger stations, where more robots survive due to higher energy supply. Smaller stations attract fewer robots, which die off naturally. Extra robots at larger stations self-destruct.

Why it works: Mimics the biological process where surplus cells die, ensuring optimal robot distribution. Larger stations sustain more robots, while smaller ones have fewer, aligning with energy supply.

How it meets the restrictions: No counting, messaging, or planning. Robots self-destruct when surplus, and stations emit signals without calculation.

=== Q723 ===
How it works: Robots use a decentralized, self-organizing algorithm to move toward charging stations, guided by the strength of the station's energy signal. They cluster around stations, with more robots attracted to stronger signals.  
Why it works: Stronger signals attract more robots, ensuring stations with more energy supply have more robots. Weak signals attract fewer robots, matching supply with demand.  
How it meets the restrictions: No counting, calculating, or communication. Robots self-organize, and surplus robots leave when they receive insufficient energy, effectively switching off.

=== Q724 ===
How it works: Robots use a decentralized algorithm to detect and move toward charging stations, guided by the strength of the energy signal. They cluster around stations, with more robots attracted to stronger signals.  
Why it works: Stronger signals attract more robots, ensuring stations with more energy supply have more robots. Robots naturally disperse when overabundant, mimicking the text’s description of surplus robots switching off.  
How it meets the restrictions: No counting, messaging, or planning is required. Robots autonomously adjust based on environmental cues, and surplus robots leave the system, aligning with the text’s concept of dying off.

=== Q725 ===
How it works: Robots randomly move to charging stations, staying if they receive enough energy, otherwise switching off.  
Why it works: Stations with more energy attract more robots, ensuring a balance between supply and demand.  
How it meets the restrictions: No counting or communication, robots self-regulate by switching off when underpowered, and surplus robots die off naturally.

=== Q726 ===
How it works: Robots are initially deployed in large numbers, matching the "wasteful builder" principle. Each robot is equipped with a sensor to detect nearby charging stations. Robots move toward stations and stay if they receive enough energy. If a robot receives insufficient energy, it disables itself, mimicking the "death of unused nerve cells."

Why it works: The system relies on natural selection—only robots that receive adequate energy survive, ensuring optimal distribution. Stations provide varying energy levels, and robots self-regulate without communication.

How it meets the restrictions: No counting, calculating, or messaging is required. Robots self-disable when unnecessary, and stations remain passive energy sources.

=== Q727 ===
How it works: Robots use environmental cues to navigate to stations, where they absorb energy. Robots with higher energy absorption capabilities stay at larger stations, while others move to smaller ones.  
Why it works: This mimics the nerve cells sending threads to muscles, allowing robots to distribute themselves based on energy availability.  
How it meets the restrictions: No counting or messaging is required; robots adapt naturally to stations, and surplus robots can switch off when not needed.

=== Q728 ===
How it works: Robots are attracted to stations based on their energy output, with more robots gathering at larger stations. Robots can leave or "switch off" when they are no longer needed.  
Why it works: Larger stations provide more energy, naturally drawing more robots, while smaller stations have fewer. Robots self-organize without communication.  
How it meets the restrictions: No counting, messaging, or planning is required. Robots can autonomously decide to stop working when surplus.

=== Q729 ===
How it works: Robots sense station energy output and cluster around larger stations. They use simple rules to move toward higher energy stations, forming groups proportional to station capacity.  
Why it works: Larger stations attract more robots due to higher energy, leading to natural aggregation. Robots self-organize without communication, matching robot numbers to station needs.  
How it meets the restrictions: No counting or messaging; robots switch off when surplus. Stations and robots act autonomously, adapting to varying sizes and energy outputs.

=== Q730 ===
How it works: Robots use a decentralized, self-organizing algorithm to move toward and cluster around charging stations based on the strength of the energy signal. Robots stay near stations that offer more energy, and those that receive enough energy remain active; others die off.

Why it works: The algorithm mimics the biological process described, where robots (nerve cells) are attracted to stations (muscles) that provide sufficient energy (food). Surplus robots die off, ensuring stations are not overloaded.

How it meets the restrictions: No counting, calculation, or communication is required. Robots autonomously adjust based on energy signals, and no central plan is needed.

=== Q731 ===
How it works: Robots use a decentralized approach, where each robot randomly selects a charging station and stays there if it receives enough energy. If it doesn't, it switches off.  
Why it works: This mimics the biological process where surplus nerve cells die off when not adequately supplied, ensuring only necessary robots remain.  
How it meets the restrictions: No counting, calculation, or communication is required. Robots autonomously decide based on energy received, and surplus robots self-destruct, matching the problem's constraints.

=== Q732 ===
How it works: Robots use a decentralized, self-organizing algorithm to move toward charging stations, guided by the strength of the station's energy signal. Robots aggregate at stations, with larger stations attracting more robots. Surplus robots at a station self-destruct to maintain balance.

Why it works: The algorithm mimics the biological process described, where robots (nerve cells) respond to energy (station signal) and self-terminate (die off) when surplus. This ensures each station has a balanced number of robots.

How it meets the restrictions: No counting, calculation, or communication; robots act based on environmental signals. Surplus robots self-terminate, and stations vary in size and energy output.


---
# U50
PROBLEM
A stream with plenty of water falls two meters on its way past a farm. The farm lies twenty meters above the stream and needs a small part of that water. Electricity, fuel, animals, water wheels and people at work are ruled out. Pipes, simple valves which open or close by the flow of water, and a sturdy closed vessel are available. A pipe laid directly from the stream to the farm naturally stays empty.

PASS CRITERIA
Required: let water run fast down a sloping pipe; a valve closes suddenly (by the flow itself), the moving water produces a short pressure surge; the surge pushes a small part through a one-way valve into the vessel/riser pipe up to the farm; then the first valve opens again and the cycle repeats; the greater part of the water flows away.

FAILS IF
Pump with motor, water wheel, people; siphon or pipe claimed to lift water above the source without a surge; one-time surge with no one-way valve or repetition.

=== Q733 ===
How it works: A pipe is installed from the stream to the farm, with a check valve at the farm end. When the stream flows, it pushes water through the pipe and over the check valve, which opens to allow water to reach the farm. When the stream stops, the check valve closes, trapping water in the pipe.

Why it works: The check valve allows water to flow only one way, ensuring that water is stored in the pipe when the stream is flowing. The valve opens as the water flows, allowing the farm to use the water when needed.

How it meets the restrictions: The solution uses pipes and a check valve, which are allowed. It does not require electricity or fuel, and the water is directed through a closed system, staying in the pipe when not in use.

=== Q734 ===
How it works: A closed vessel is filled with water from the stream and sealed. The vessel is placed at the farm level, and as the stream flows past, it fills the vessel. When the vessel is full, water is released through a valve into a pipe leading to the farm.

Why it works: The vessel acts as a reservoir, storing water from the stream. As the stream flows, it fills the vessel, and once full, the stored water is released to the farm, utilizing the natural flow without external power.

How it meets the restrictions: Uses only a closed vessel and simple valves, no electricity or external fuel. The pipe from the stream to the farm remains empty, as required.

=== Q735 ===
How it works: A siphon is built from the stream to the farm, using the elevation difference to create a continuous flow. A closed vessel is placed at the farm to collect the water.  
Why it works: The siphon uses the gravitational pull of the stream to move water through the pipe, and the closed vessel ensures the water is captured without leaks.  
How it meets the restrictions: It uses only pipes and a closed vessel, no electricity or external power, and the siphon naturally directs the water without requiring valves or additional energy.

=== Q736 ===
How it works: A closed vessel is placed at the stream's edge, filled with water, and connected to a pipe that leads to the farm. A simple valve opens when water flows into the vessel, allowing a small part of the water to pass through the pipe to the farm.  
Why it works: The vessel acts as a reservoir, and the valve opens only when water flows into it, creating a pressure surge that drives a small amount of water through the pipe to the farm.  
How it meets the restrictions: The solution uses pipes and valves, no electricity or fuel, and a closed vessel, fitting all constraints.

=== Q737 ===
How it works: A valve is installed at the stream's edge to allow a small portion of the water to flow into a sturdy closed vessel above the stream. The vessel is connected to a pipe that slopes downward to the farm. When the water flows into the vessel, it pushes the valve open, sending water through the pipe to the farm.

Why it works: The vessel acts as a pressure accumulator, storing water until the flow is needed. The slope of the pipe ensures gravity-driven flow to the farm, and the valve opens only when water is flowing, preventing unnecessary water loss.

How it meets the restrictions: The solution uses pipes and valves, no electricity or fuel, and the vessel is closed and sturdy. The pipe from the stream to the farm remains empty when not in use, as required.

=== Q738 ===
How it works: A closed vessel is filled with water from the stream and sealed. The vessel is placed at the farm level, and a pipe is connected to it. As the stream flows, it fills the vessel, which is then sealed. When the vessel is full, water is released through a valve into the farm.

Why it works: The vessel stores water from the stream, allowing it to be released when needed. The sealed vessel prevents water from escaping, and the pipe ensures water is directed to the farm.

How it meets the restrictions: It uses a closed vessel and pipes, no electricity or fuel, and works with the natural flow of the stream.

=== Q739 ===
How it works: A closed vessel is filled with water from the stream and placed at the farm level. A pipe connects the vessel to the stream, and a valve controls the flow. When the valve is opened, water flows into the vessel, and when it reaches the farm, the valve is closed, trapping the water.  

Why it works: The vessel stores water at the farm level, using the stream's height to create pressure. The valve regulates the flow, ensuring water is available when needed.  

How it meets the restrictions: It uses only pipes, valves, and a closed vessel. No electricity, fuel, or external power is required. Water is stored and released naturally, meeting all constraints.

=== Q740 ===
How it works: A valve is installed at the stream's edge to allow water to flow into a closed vessel above the farm. When the valve opens, water fills the vessel, creating pressure. The vessel's outlet is connected to a sloping pipe leading to the farm.

Why it works: The vessel stores water, increasing pressure as it fills. When the valve closes, the stored water is released through the sloping pipe, creating a fast flow that meets the farm's needs.

How it meets the restrictions: Uses only pipes, valves, and a closed vessel. No electricity or external power, and the pipe from the stream remains empty.

=== Q741 ===
How it works: A siphon is built from the stream to the farm, using the elevation difference. Water is drawn into the siphon at the higher elevation, flows through a closed vessel, and exits at the lower elevation.

Why it works: The siphon uses the potential energy of the water at 20 meters to create a continuous flow, pushing water through the vessel and into the farm.

How it meets the restrictions: It uses only pipes, a closed vessel, and simple valves. No electricity or external power is needed, and it operates naturally with the water's motion.

=== Q742 ===
How it works: A pipe is installed from the stream to the farm, with a closed vessel at the farm end. When the stream flows, it fills the vessel, and a simple valve opens to release a small part of the water to the farm.  
Why it works: The vessel acts as a reservoir, storing water until the stream's flow is sufficient to fill it. The valve opens only when the vessel is full, ensuring a small, controlled amount of water is released.  
How it meets the restrictions: The solution uses pipes and valves, no electricity or fuel, and the vessel is sturdy and closed, meeting all specified requirements.

=== Q743 ===
How it works: A valve is installed at the stream's edge to allow water to flow into a closed vessel above the farm. The vessel is positioned so that water flows into it as it falls, then exits through a pipe to the farm.  
Why it works: The vessel acts as a reservoir, storing water as it falls. When the valve opens, water flows into the vessel, creating pressure. This pressure pushes water through the pipe to the farm.  
How it meets the restrictions: The vessel and pipe comply with the allowed materials. The system uses only water flow, not electricity or fuel, and the valve operates via flow, meeting all constraints.

=== Q744 ===
How it works: A closed vessel is filled with water from the stream and sealed. A pipe connects the vessel to the farm, with a valve at the bottom to release water. When the valve is opened, water flows from the vessel to the farm.  
Why it works: The vessel stores water at a higher elevation, allowing gravity to pull it down to the farm. The valve controls the flow, ensuring only a small part is released at a time.  
How it meets the restrictions: No electricity or fuel is used. Valves and a closed vessel are used, adhering to the given constraints.


---
# U29
PROBLEM
An inspection device is to move through a slippery, winding pipe the width of an arm. Wheels, tracks and propellers slip or get stuck, there is no current of water, and a cable cannot pull it. The device consists of a chain of five soft segments. Each segment can do only one thing: become short and thick or long and thin. When thick, it presses firmly against the wall of the pipe.

PASS CRITERIA
Required: thick segments anchor against the wall while other segments become long and thin and push forward (or short and are pulled up); the thick zone travels along the chain (opposite to the direction of travel, or an equivalent valid sequence), so that at any time at least one segment is anchored; repetition moves the device forward.

FAILS IF
Wheels, tracks, propellers, cable; all segments changing at the same time; changing thickness without anchoring order.

=== Q745 ===
How it works: The device uses a chain of five soft segments that alternately become thick and thin, mimicking the worm's movement. When thick, a segment presses against the pipe wall, while the thin segment extends forward, creating a wave-like motion.

Why it works: The alternating thickening and thinning of segments allows the device to move through the pipe by pushing against the walls, similar to how the worm moves through the paper. This motion is continuous and self-propelling.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move without slipping, as they adjust their shape to fit the pipe's winding and slippery surface.

=== Q746 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.

Why it works: The alternating thick and thin segments create a wave-like motion, pushing the device forward without slipping. The segments adapt to the pipe's shape, allowing movement through tight spaces.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe's texture and width, avoiding getting stuck or slipping.

=== Q747 ===
How it works: The device uses a chain of five soft segments that alternately become short and thick or long and thin. When thick, they press against the pipe wall, creating friction. As segments change shape, they push the device forward like a worm moving through soil.

Why it works: The segments' ability to change shape allows them to grip and move along the pipe's surface, mimicking the worm's movement. The alternating thickness creates a wave-like motion that propels the device forward without slipping.

How it meets the restrictions: The device uses no wheels, tracks, or cables, and relies on shape changes for movement, working in a slippery, winding pipe without water currents.

=== Q748 ===
How it works: The device uses segments that alternate between short and thick, and long and thin, mimicking the worm's movement. When thick, segments press against the pipe wall, and when thin, they extend forward, creating a wave-like motion.

Why it works: This wave-like movement allows the device to move through the pipe without slipping, as each segment adapts to the pipe's shape and texture, similar to the worm's burrowing.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments' ability to change shape allows movement in a slippery, winding pipe without water current or external power.

=== Q749 ===
How it works: A chain of five flexible segments, each capable of expanding and contracting, is linked together. When a segment expands, it presses against the pipe wall, creating friction to move forward. As it contracts, it pulls the next segment forward, creating a wave-like motion.

Why it works: The segments' ability to change shape allows them to move through the pipe without slipping, using friction against the walls rather than wheels or cables.

How it meets the restrictions: The design avoids wheels, tracks, and cables, uses no water current, and works in a narrow, winding pipe by relying on flexible, shape-changing segments.

=== Q750 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.  
Why it works: The alternating thickness creates a wave-like motion, pushing the device forward without slipping. The segments adjust to the pipe's curvature.  
How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe's shape and slipperiness.

=== Q751 ===
How it works: The device uses a chain of five soft segments that alternately become short and thick or long and thin, mimicking the worm's movement. When thick, each segment presses against the pipe wall, creating friction. The segments move in a wave-like pattern, with one segment thickening while the next becomes thin, pushing the device forward.  

Why it works: The sequential thickening and thinning of segments allow the device to navigate the pipe by creating a wave motion, similar to how the worm moves through the paper. The firm contact with the wall provides the necessary traction without slipping.  

How it meets the restrictions: The device uses no wheels, tracks, or cables, and relies on the segments' shape changes for movement, making it suitable for a slippery, winding pipe with no water current.

=== Q752 ===
How it works: The device uses a chain of five soft segments that alternately become short and thick or long and thin, mimicking the worm's movement. When thick, segments press against the pipe wall, and when thin, they slide forward.

Why it works: The alternating thickening and thinning creates a wave-like motion, allowing the device to move through the pipe by pushing against the walls, similar to the worm's burrowing.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move without slipping, adapting to the pipe's winding and slippery surface.

=== Q753 ===
How it works: The device uses a chain of five soft segments that alternately become thick and thin, mimicking the worm's movement. When thick, a segment presses against the pipe wall, while the thin segment extends forward, creating a wave-like motion.

Why it works: This wave-like movement allows the device to move through the pipe without slipping, as each segment adapts to the pipe's curvature and texture, similar to the worm's burrowing.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, avoiding slippage and sticking, and the design works in a slippery, winding pipe with no water current.

=== Q754 ===
How it works: The device uses segments that alternate between thick and thin. When thick, they press against the pipe wall, and when thin, they allow the chain to bend and move forward like a worm.  
Why it works: The alternating thick and thin segments create a wave-like motion, pushing the device forward without slipping.  
How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe’s winding shape and slippery surface.

=== Q755 ===
How it works: The device uses segments that alternate between short and thick, and long and thin, mimicking the worm's movement. When thick, they press against the pipe wall, and when thin, they slide forward.

Why it works: This wave-like motion allows the device to move through the pipe without slipping, as the thick segments grip the wall and the thin segments push forward, similar to the worm's burrowing.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move independently, adapting to the pipe's winding and slippery surface without relying on water currents.

=== Q756 ===
How it works: The device uses a chain of five soft segments that alternately shorten and thicken. When thin, a segment presses against the pipe wall, pushing the device forward. As it thickens, it grips the pipe, allowing the next segment to take its place and continue movement.

Why it works: The alternating thickening and thinning mimics the worm's movement, using friction against the pipe wall to move without slipping or getting stuck.

How it meets the restrictions: No wheels, tracks, or cables are needed. The segments move sequentially, adapting to the pipe's winding shape and slippery surface without relying on water currents.


---
# U16
PROBLEM
A flat muddy coast loses several meters of land every year. The tide brings plenty of fine mud with the water twice a day, but the waves keep it in motion and carry it off again. A massive sea wall was tried: waves bounced off it and washed away the ground in front even faster. Dredging, pumps and further solid walls are ruled out. Cheap natural materials and many helpers are available.

PASS CRITERIA
Required: place permeable obstacles such as rows of stakes, brushwood fences or planted mangroves/reeds in the shallow water; water and mud pass through but waves and current are weakened; in the calm water behind or between, mud settles and stays, so that the ground gradually rises.

FAILS IF
Solid wall, dredging, pumping; obstacles that keep the muddy water out completely; only covering the ground with stones without letting mud settle.

=== Q757 ===
How it works: Use flexible, natural barriers like woven reeds or mats of coastal grass to slow sand and mud movement. These materials are placed along the coast to absorb wave energy and trap sediment.  
Why it works: The barriers reduce wave speed and redirect energy, allowing sediment to settle. Their porous structure allows water to pass through, preventing erosion.  
How it meets the restrictions: They are cheap, natural, and require few helpers. They do not alter the tide or require heavy machinery, making them sustainable and cost-effective.

=== Q758 ===
How it works: Use permeable rows of stakes or brushwood (stalks) along the coast to slow the movement of mud. The stakes allow water to pass through, reducing the force of the tide and waves. Sand and mud settle between the rows, gradually building up the land.

Why it works: The stakes mimic the beach grass in the story, slowing the tide and allowing sediment to deposit. This gradual buildup counteracts the loss of land caused by the tide and waves.

How it meets the restrictions: It uses cheap, natural materials and requires many helpers to install and maintain, fitting the problem's constraints.

=== Q759 ===
How it works: Use flexible, natural materials like woven reeds or grass mats to create a living barrier along the coast. These materials are placed in rows, anchored to the seabed, and allowed to grow. As waves hit, the mats absorb and slow the water, reducing erosion.

Why it works: The natural materials dissipate wave energy and trap sediment, slowing the loss of land. The living barrier grows over time, reinforcing itself and adapting to changing conditions.

How it meets the restrictions: It uses cheap, natural materials and requires few helpers. It doesn’t involve heavy machinery or concrete, making it environmentally friendly and sustainable.

=== Q760 ===
How it works: Use flexible, woven matting made from local vegetation to line the coast. The mats slow wave energy and trap sediment.  
Why it works: The mats absorb wave energy, reducing erosion, and allow sediment to settle, gradually building up the land.  
How it meets the restrictions: It uses cheap, natural materials and requires few helpers, aligning with the problem's constraints.

=== Q761 ===
How it works: Use long, flexible rafts made of natural materials like reeds and bamboo, anchored in shallow waters. As waves hit the rafts, they slow down and deposit sediment on the shore.  
Why it works: The rafts mimic beach grass by reducing wave energy and trapping sediment, similar to how grass slows wind.  
How it meets the restrictions: Rafts are cheap, natural, and require few helpers. They don’t alter the tide or require dredging.

=== Q762 ===
How it works: Use permeable rows of brushwood or stakes to slow the movement of sand and mud.  
Why it works: The rows slow the tide and waves, allowing sediment to settle and build up gradually.  
How it meets the restrictions: Brushwood and stakes are cheap, natural materials that require many helpers to install and maintain.

=== Q763 ===
How it works: Use permeable rows of brushwood or stakes to slow the movement of sand and mud.  
Why it works: The brushwood slows the tide and waves, allowing sediment to settle and build up gradually.  
How it meets the restrictions: It uses cheap natural materials and requires many helpers, matching the problem's constraints.

=== Q764 ===
How it works: Use long, flexible mats made from natural materials like coconut fiber or jute to line the coast. These mats act as a barrier, slowing wave energy and trapping sediment. Helpers regularly add more mats as they wear out, maintaining the barrier.  

Why it works: The mats reduce wave impact, similar to beach grass slowing wind, and trap mud, preventing it from being carried away. They are flexible, so they bend with waves rather than breaking.  

How it meets the restrictions: Mats are cheap, natural, and require few resources. Helpers can easily replace them, and they don’t alter the natural flow of tides or require heavy machinery.

=== Q765 ===
How it works: Use natural materials like vegetation and sand traps to slow wave energy and capture sediment.  
Why it works: Vegetation reduces wave strength, and sand traps capture sediment before it is carried away by waves.  
How it meets the restrictions: It uses cheap, natural materials and requires many helpers, aligning with the problem's constraints.

=== Q766 ===
How it works: Use permeable rows of stakes or brushwood (stalks) along the coast to slow sand and mud movement.  
Why it works: The rows reduce wave energy, allowing sediment to settle and build up gradually, similar to how grass slows wind.  
How it meets the restrictions: Stakes and brushwood are cheap, natural materials that require many helpers to install and maintain.

=== Q767 ===
How it works: Use permeable rows of brushwood or stakes to slow the movement of sand and mud.  
Why it works: The rows slow the tide and waves, allowing sediment to settle and build up gradually.  
How it meets the restrictions: It uses cheap natural materials and requires many helpers, matching the problem's constraints.

=== Q768 ===
How it works: Use permeable rows of stakes or brushwood to slow the movement of mud.  
Why it works: The rows reduce wave energy, allowing mud to settle rather than be carried away.  
How it meets the restrictions: Cheap materials and many helpers can install the rows, and they naturally break down over time.


---
# U20
PROBLEM
Thousands of tiny controllers in buildings are attacked again and again by harmful programs sent over the network. Each controller has very little memory, too little to store complete harmful programs, and no connection to a security company. Sometimes a controller survives an attack and knows afterward which program did it. The same program usually returns months later, and then it should be stopped immediately, also in new controllers copied from the old one.

PASS CRITERIA
Required: after a survived attack store a short identifying feature of the harmful program (a characteristic piece, or a short fingerprint such as a hash), not the whole program, in a list; compare incoming programs with the stored entries; block when one matches; the list is copied to new controllers.

FAILS IF
Storing complete programs; external security service; merely general behavior monitoring without memory of earlier attackers; list lost when copying.

=== Q769 ===
How it works: Controllers store short signatures of previously encountered malicious programs in their limited memory. When a new attack occurs, the controller checks if the attack contains any known signature. If it does, the controller identifies the program and takes action to stop it.  
Why it works: The system uses learned patterns from past attacks to recognize and neutralize threats, similar to how bacteria use viral snippets to defend against future infections.  
How it meets the restrictions: The solution uses minimal memory for storing only signatures, not full programs, and operates independently without external connections.

=== Q770 ===
How it works: Each controller stores a database of detected harmful programs as "snippets" and uses them to identify and block future attacks. When a new program is detected, it is compared against the database. If a match is found, the program is blocked before it can execute.

Why it works: The system leverages the concept of viral resistance seen in bacteria, where snippets of past viruses are used to detect and neutralize future threats. This allows controllers to recognize and block harmful programs even if they don't have full memory capacity.

How it meets the restrictions: The solution uses only small, stored snippets, requiring minimal memory. It operates independently without external connections, making it suitable for isolated controllers.

=== Q771 ===
How it works: Controllers store snippets of past harmful programs in a "virus album." When a new program attacks, the controller checks if it contains any stored snippets. If it does, the program is "cut up" and blocked.  
Why it works: The stored snippets allow controllers to recognize and neutralize returning harmful programs by matching them to known threats.  
How it meets the restrictions: The solution uses only short snippets, requiring minimal memory and no external connections, making it suitable for resource-limited controllers.

=== Q772 ===
How it works: Each controller stores a "photo album" of viral snippets from past attacks. When a new harmful program tries to enter, the controller checks if it contains any of the stored snippets. If it does, the program is immediately blocked.

Why it works: The stored snippets act as a database of known threats. By comparing new programs to this database, controllers can quickly identify and block familiar harmful programs before they cause damage.

How it meets the restrictions: The solution uses only short snippets, requiring minimal memory. It does not need external connections or security company support, making it suitable for resource-constrained controllers.

=== Q773 ===
How it works: Controllers use a genetic algorithm to store snippets of known malicious programs. When a new attack occurs, the controller compares the incoming data to its stored snippets. If a match is found, it triggers a counterattack using a pre-programmed response specific to that threat.

Why it works: The algorithm efficiently identifies and neutralizes known threats by matching snippets, similar to how bacteria use viral snippets for immunity. This allows controllers to adapt to recurring attacks without needing external updates.

How it meets the restrictions: It uses minimal memory for storing snippets and pre-programmed responses, and operates independently without external connections.

=== Q774 ===
How it works: Controllers store snippets of all previously encountered harmful programs. When a new attack occurs, the controller checks if the attack contains any stored snippet. If so, it blocks the attack immediately by cutting it up, preventing it from spreading.

Why it works: The system uses a "photo album" of viral snippets, allowing controllers to recognize and neutralize threats based on partial matches, similar to bacterial immunity.

How it meets the restrictions: It uses minimal memory to store snippets, no external connections, and acts instantly upon recognition, fulfilling the controller's limited resources and isolation requirements.

=== Q775 ===
How it works: Controllers store snippets of all previously encountered harmful programs. When a new attack occurs, the controller checks if the program contains any stored snippets. If it does, the controller blocks the program immediately.  
Why it works: The presence of snippets allows the controller to recognize and neutralize harmful programs quickly, similar to how bacteria use viral snippets for immunity.  
How it meets the restrictions: It uses minimal memory by storing only snippets, not full programs, and operates independently without external connections.

=== Q776 ===
How it works: Controllers store snippets of past harmful programs in a "virus album." When a new program attacks, the controller checks if it contains any stored snippets. If it does, the program is "cut up" and neutralized.  
Why it works: The stored snippets act as recognition markers, allowing controllers to identify and neutralize returning harmful programs before they can cause damage.  
How it meets the restrictions: The solution uses only small snippets, requiring minimal memory and no external connections, making it suitable for resource-constrained controllers.

=== Q777 ===
How it works: Controllers store hashes of known malicious programs in a limited memory. When a new program is detected, its hash is compared against the stored hashes. If a match is found, the controller neutralizes the program by isolating it or blocking its execution.  
Why it works: This method allows controllers to recognize and neutralize known threats using stored data, similar to how bacteria use viral snippets to defend against future attacks.  
How it meets the restrictions: The solution uses minimal memory for storing hashes, avoids external connections, and relies on local processing, fitting the constraints of the problem.

=== Q778 ===
How it works: Controllers use a genetic algorithm to store snippets of known harmful programs. When a new attack occurs, the controller compares the incoming data to its stored snippets. If a match is found, it triggers a countermeasure to neutralize the program.

Why it works: The algorithm efficiently identifies and neutralizes known threats by matching partial data, similar to how bacteria use viral snippets for defense.

How it meets the restrictions: It uses minimal memory to store snippets, avoids external connections, and can quickly respond to known threats without needing updates from a security company.

=== Q779 ===
How it works: Network controllers use signature-based detection to identify and neutralize known malicious programs by comparing incoming data with stored hashes of known threats.  
Why it works: The system mimics the bacterial immune response by storing and replicating known threats, allowing quick detection and elimination of malicious programs before they cause damage.  
How it meets the restrictions: It uses minimal memory to store hashes, operates without external connections, and can detect returning threats by matching known signatures.

=== Q780 ===
How it works: Controllers use a genetic algorithm to store snippets of known malicious programs. When a new attack occurs, the controller compares incoming data to its stored snippets. If a match is found, it triggers a counterattack using a pre-programmed response.

Why it works: The algorithm efficiently identifies and neutralizes known threats by matching viral snippets, similar to how bacteria use viral DNA for immunity.

How it meets the restrictions: It uses minimal memory for snippets, avoids external connections, and enables quick response to recurring threats without needing external updates.


---
# U12
PROBLEM
A climbing robot is to walk up smooth glass facades. Each foot must hold firmly for as long as the robot hangs from it, and a moment later come off with almost no force, ten thousand times in a row, without residue. Suction cups, magnets, glue, and claws are ruled out. A dry material that is covered with millions of soft, slanted microscopic hairs and clings to glass on close contact is available. So far, the feet either slip off or cannot be pulled away.

PASS CRITERIA
Required: set the foot down and load it by pulling along the surface (downward/in the direction in which the hairs lie), which brings the hairs into contact and makes them hold; release it by peeling from one edge or changing the angle/direction so that hairs detach row by row with little force.

FAILS IF
Suction, glue, magnets, claws; pulling the whole foot straight off at once; no difference between holding and releasing motion.

=== Q781 ===
How it works: The robot's feet use a dry material with soft, slanted microscopic hairs that adhere to the glass through close contact. To detach, the robot curls the foot pad upward and backward, peeling it off row by row, similar to removing a sticker.

Why it works: The slanted hairs create a vacuum seal when in contact with the glass, allowing strong adhesion. Peeling the pad slowly minimizes force, ensuring controlled detachment.

How it meets the restrictions: The method avoids suction, magnets, glue, and claws. The dry, hairy material detaches with minimal force and leaves no residue, meeting all requirements.

=== Q782 ===
How it works: The robot uses a dry material with millions of soft, slanted microscopic hairs that cling to the glass when in contact. The hairs deform slightly to create a vacuum seal, allowing the robot to hold firm. When release is needed, the hairs are curled upward, peeling the foot off with minimal force.

Why it works: The microscopic hairs create a strong adhesive force through close contact and slight deformation, which is strong enough to hold the robot but can be released with minimal effort by peeling the hairs away.

How it meets the restrictions: The solution uses no suction cups, magnets, glue, or claws. It relies on a dry, soft material with microscopic hairs that can repeatedly attach and detach with minimal force and no residue.

=== Q783 ===
How it works: The robot's feet use a dry material covered with millions of soft, slanted microscopic hairs that cling to the glass through close contact. When the robot needs to release, it curls the hairs upward, allowing them to slip off easily.  
Why it works: The microscopic hairs create a strong adhesion force when in contact with the smooth glass, and the controlled peeling motion allows for a clean, forceful release without leaving residue.  
How it meets the restrictions: The design avoids suction cups, magnets, glue, and claws, using only a dry, hair-covered material that adheres and releases smoothly, meeting all specified requirements.

=== Q784 ===
How it works: The robot's feet are made of a dry, flexible material covered with millions of soft, slanted microscopic hairs. When the robot touches the smooth glass, the hairs cling to the surface through close contact. To release, the robot curls the foot's tip upward and backward, peeling the hairs away in a controlled manner.  

Why it works: The slanted hairs create a strong adhesion force when in close contact with the glass, and the peeling action allows for controlled detachment without leaving residue.  

How it meets the restrictions: The design avoids suction, magnets, glue, and claws, using only a dry, micro-hairy material that adheres and releases cleanly.

=== Q785 ===
How it works: The robot's foot has a dry material covered with millions of soft, slanted microscopic hairs that cling to the glass. When the robot pulls the foot toward itself, the hairs deform and create a strong grip. To release, the foot is curled upward, lifting the material and detaching the hairs row by row.

Why it works: The slanted hairs create a vacuum-like effect when in contact with the glass, allowing the foot to hold firmly. The controlled detachment by lifting the edge minimizes force and prevents residue.

How it meets the restrictions: The design uses no suction, magnets, glue, or claws. The soft, slanted hairs allow firm grip and controlled release with minimal force, meeting all specified requirements.

=== Q786 ===
How it works: The robot's foot pad is covered with millions of soft, slanted microscopic hairs that cling to the glass when in contact. To detach, the robot curls the pad's edge upward and backward, peeling it off like a sticker, allowing the hairs to release row by row.  
Why it works: The slanted hairs create a strong vacuum seal on glass, holding the foot firmly. Peeling the pad slowly detaches the hairs with minimal force, mimicking the natural process described.  
How it meets the restrictions: The method uses no adhesives, magnets, or mechanical claws, relying on the hair structure and controlled peeling, ensuring no residue and repeated use.

=== Q787 ===
How it works: The robot uses a dry material with millions of soft, slanted microscopic hairs that cling to the glass through close contact. When the robot needs to release, it curls the hair tips upward and backward, peeling the foot off like removing a sticker.  

Why it works: The slanted hairs create a vacuum seal when in contact with the smooth glass, allowing the foot to hold firmly. The peeling action releases the hairs without leaving residue, minimizing force.  

How it meets the restrictions: The design avoids suction, magnets, glue, and claws. The peeling mechanism ensures no residue and minimal force during detachment.

=== Q788 ===
How it works: The robot's feet use a dry material with soft, slanted microscopic hairs that cling to glass. To detach, the robot curls the foot pad upward and backward, peeling it off row by row, similar to removing a sticker.

Why it works: The slanted hairs create a vacuum seal when in contact with glass, allowing the foot to hold firmly. Peeling the pad slowly releases the hairs one row at a time, minimizing force and preventing residue.

How it meets the restrictions: The method uses no adhesives, magnets, or mechanical claws. The soft, slanted hairs allow for controlled detachment with minimal force, ensuring repeated use without residue.

=== Q789 ===
How it works: The robot's feet are covered with millions of soft, slanted microscopic hairs that conform to the glass surface. When the robot pulls its foot toward itself, the hairs grip the glass, creating a strong adhesive force. To release, the robot curls the foot tip upward, allowing the hairs to detache row by row, minimizing force.

Why it works: The slanted hairs create a vacuum-like effect when in contact with the glass, enhancing adhesion. The controlled detachment process ensures minimal force is applied during release.

How it meets the restrictions: The design uses a dry, non-residue material with microscopic hairs, avoiding suction, magnets, glue, and claws. The controlled detachment ensures the feet can repeat the process ten thousand times without residue.

=== Q790 ===
How it works: The robot uses a dry material covered with millions of soft, slanted microscopic hairs that adhere to the smooth glass surface through close contact. When the robot needs to release, it curls the tip of each foot upward and backward, peeling the hairs off in a controlled motion.  

Why it works: The slanted hairs create a vacuum seal when in contact with the glass, allowing the foot to hold firmly. The peeling motion releases the hairs without leaving residue, ensuring a clean detachment.  

How it meets the restrictions: The design avoids suction cups, magnets, glue, and claws. The material is dry, and the release mechanism ensures no residue, meeting all specified constraints.

=== Q791 ===
How it works: The robot's feet use a dry material with soft, slanted microscopic hairs that cling to glass. To detach, the robot curls the foot pad upward and backward, peeling it off row by row, similar to removing a sticker.

Why it works: The slanted hairs create a strong vacuum seal on glass, allowing the foot to hold firmly. Peeling the pad slowly releases the hairs one row at a time, minimizing force and preventing residue.

How it meets the restrictions: The method uses no adhesives, magnets, or mechanical claws. The soft hairs allow controlled detachment with minimal force, ensuring repeated use without residue.

=== Q792 ===
How it works: The robot's feet use a dry material covered with millions of soft, slanted microscopic hairs that cling to the glass through close contact. When the robot needs to release, it curls the toe upward and backward, peeling the hairs away row by row, allowing the foot to detach smoothly.

Why it works: The microscopic hairs create a strong adhesive force through van der Waals interactions when in close contact with the glass. Peeling the hairs row by row minimizes the force required to release the foot.

How it meets the restrictions: The design avoids suction cups, magnets, glue, and claws. The dry, hair-covered material allows for repeated attachment and detachment with minimal force and no residue.


---
# U75
PROBLEM
A drifting measuring probe is to travel forty kilometers up a river mouth, against the average current. It has no propeller, sails or anchor, and cannot be towed. The tide makes the water flow upstream for six hours and downstream for six hours, the latter somewhat more strongly. The current is fast near the surface and almost zero at the bottom. The probe can only make itself a little heavier or lighter, and it can feel by the salt content and pressure whether the tide is rising or falling.

PASS CRITERIA
Required: when the tide flows upstream (rising), the probe becomes lighter and rises to the fast upper water, being carried upstream; when the tide flows out, it becomes heavier and sinks to the bottom (or near it), where there is hardly any current; repeat at each tide, net movement upstream.

FAILS IF
Propeller, sail, anchor, towing; staying at one depth; rising during the outgoing tide.

=== Q793 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the river water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, allowing the probe to float. As the tide recedes, the probe becomes slightly denser to sink and ride the downstream current.  
How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion, and senses salt content and pressure to determine tide direction.

=== Q794 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, so the probe floats, using the upstream current. During low tide, it becomes denser to sink, using the stronger downstream current to move forward.  
How it meets the restrictions: It adjusts weight without propulsion, uses salt content and pressure to detect tides, and moves with the current without needing sails, anchors, or towing.

=== Q795 ===
How it works: The probe uses a adjustable ballast system to change its weight slightly, matching the tide's flow. When the tide is rising (upstream), it becomes slightly heavier to sink to the bottom. When the tide is falling (downstream), it becomes lighter to float to the surface.

Why it works: By adjusting its weight, the probe aligns with the tide's movement. During upstream flow, it sinks to the bottom where the current is weak. During downstream flow, it floats to the surface where the current is strong, allowing it to be carried upstream.

How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion or anchors, and senses the tide via salt content and pressure.

=== Q796 ===
How it works: The probe uses a adjustable ballast system to change its weight slightly, matching the tide's flow. When the tide is rising (upstream), it becomes slightly heavier to sink to the bottom. When the tide is falling (downstream), it becomes lighter to float to the surface.

Why it works: By adjusting its weight, the probe aligns with the tide's movement. During high tide (upstream), it sinks to the bottom where the current is weak. During low tide (downstream), it floats to the surface where the current is strong, allowing it to be carried upstream.

How it meets the restrictions: The probe can adjust its weight slightly, uses salt content and pressure to detect tides, and doesn't require propulsion, sails, or anchors.

=== Q797 ===
How it works: The probe uses a variable buoyancy system to adjust its depth, taking advantage of the faster current near the surface. It floats upstream during the rising tide when the surface current is strongest, then sinks to the bottom during the falling tide to avoid the weaker current.  
Why it works: By adjusting buoyancy, the probe can ride the surface current upstream during high tide and stay near the bottom during low tide, where the current is minimal, allowing it to move against the overall current.  
How it meets the restrictions: It has no propulsion, is not towed, and only adjusts its weight slightly, adhering to the constraints of the problem.

=== Q798 ===
How it works: The probe uses adjustable buoyancy to float near the surface where the current is strongest, allowing it to move upstream during the tide's downstream flow.  
Why it works: By staying near the surface, the probe leverages the faster current to drift upstream when the tide is flowing downstream, effectively using the natural water movement.  
How it meets the restrictions: It has no propeller, sails, or anchor, and adjusts its weight to stay in the optimal current layer, using salt content and pressure to detect tides.

=== Q799 ===
How it works: The probe uses a flexible, buoyant hull that adjusts its density based on salt content. When the tide is rising (freshwater), it becomes less dense and floats upstream. When the tide is falling (saltwater), it becomes denser and sinks to the bottom, where the current is weaker.  
Why it works: The probe exploits the density difference between freshwater and saltwater. During high tide, it floats with the current; during low tide, it sinks to the bottom, where it is carried upstream by the faster surface current.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight via salt content and uses the natural current variation to move upstream.

=== Q800 ===
How it works: The probe uses a flexible, adjustable ballast system to change its density. During the downstream tide, it becomes slightly heavier to sink to the bottom, where the current is minimal. During the upstream tide, it becomes lighter to float near the surface, where the current is strong, allowing it to be carried upstream.

Why it works: The probe exploits the difference in current speed between the surface and the bottom. By adjusting its density, it can ride the fast-moving surface current upstream during the upstream tide and rest at the bottom during the downstream tide.

How it meets the restrictions: The ballast system allows minimal weight adjustment, and the probe uses salt content and pressure sensors to detect tides, complying with the constraints. No propulsion or anchors are needed.

=== Q801 ===
How it works: The probe adjusts its weight to match the tide's direction. When the tide is rising (upstream), it becomes slightly heavier to sink and travel downstream with the current. When the tide is falling (downstream), it becomes slightly lighter to float and move upstream with the current.

Why it works: By changing its weight, the probe aligns with the current direction. During rising tide, it sinks and is carried upstream; during falling tide, it floats and is carried downstream.

How it meets the restrictions: It uses only weight adjustment, no propeller, sails, or anchor, and can sense salt content and pressure to determine tide direction.

=== Q802 ===
How it works: The probe adjusts its weight to match the tide's direction. When the tide is rising (upstream), it becomes slightly heavier to sink and follow the current. When the tide is falling (downstream), it becomes slightly lighter to float and ride the current.  
Why it works: By adjusting its weight, the probe aligns with the water's movement. During rising tides, it sinks to follow the upstream flow; during falling tides, it floats to ride the downstream current.  
How it meets the restrictions: It uses only weight adjustment, no propellers, sails, or anchors, and operates within the allowed weight changes.

=== Q803 ===
How it works: The probe uses a flexible, buoyant hull with adjustable ballast to match the water's density and current. It floats near the surface where the current is strongest, using the tide's movement to drift upstream.  
Why it works: The probe's design allows it to ride the tide's upstream flow during high tide and use the downstream flow during low tide, effectively using the river's natural currents.  
How it meets the restrictions: It has no propeller, sails, or anchor, and adjusts its weight to match the water's density, relying on sensors to detect tides and adjust accordingly.

=== Q804 ===
How it works: The probe adjusts its weight to match the tide's direction. When the tide is rising (upstream), it becomes slightly heavier to sink and follow the current. When the tide is falling (downstream), it becomes slightly lighter to float and ride the current.

Why it works: By changing its weight, the probe can align with the water's movement. During rising tides, it sinks to follow the upstream current; during falling tides, it floats to ride the downstream current, effectively moving upstream overall.

How it meets the restrictions: The probe only adjusts weight slightly, uses salt content and pressure to detect tides, and has no propulsion or anchors.


---
# U35
PROBLEM
A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.

PASS CRITERIA
Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.

FAILS IF
Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.

=== Q805 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the natural light patterns, making the platform less visible to the seabirds by matching the sky's brightness.  
How it meets the restrictions: Uses available power and sensors, avoids adding weight or structural changes, and remains within the 30-meter height limit.

=== Q806 ===
How it works: Install a dynamic LED lighting system on the platform that adjusts brightness and color based on sky conditions and time of day.  
Why it works: The LED system mimics the squid's bioluminescence, creating a bright, contrasting surface that overwhelms the birds' vision, making the platform more visible.  
How it meets the restrictions: The system uses available electric power and light sensors, avoids altering the platform's structure, and adapts to changing environmental conditions.

=== Q807 ===
How it works: The platform uses a light sensor to detect sky brightness and adjusts its underside LED lights to match the surrounding light levels.  
Why it works: The LEDs mimic the natural brightness of the sky, making the platform less visible to the birds. When the sky is bright, the LEDs brighten; when it's dark, they dim.  
How it meets the restrictions: The system uses available power and sensors, avoids painting the underside, and stays at the required height.

=== Q808 ===
How it works: The platform uses a light sensor to detect sky brightness and adjusts the intensity of its underside lights accordingly.  
Why it works: The lights match the sky's brightness, making the platform appear as a dark outline against the sky, similar to the squid's adaptation.  
How it meets the restrictions: The system uses available power and sensors, avoids altering the platform's position, and doesn't paint the underside, staying within constraints.

=== Q809 ===
How it works: The platform uses a light sensor to detect cloud cover and time of day, adjusting the brightness of its underside LEDs to match the sky's brightness.  
Why it works: The LEDs mimic the squid's bioluminescence, making the platform's underside appear as bright as the sky, confusing the seabirds and preventing them from fleeing.  
How it meets the restrictions: The system uses available power and sensors, avoids painting, and stays at the required height.

=== Q810 ===
How it works: The platform uses a light sensor to detect sky brightness and adjusts its underside illumination via electric power to match the sky's brightness.  
Why it works: By matching the underside's brightness to the sky, the platform appears less contrasting to the birds, reducing their flight response.  
How it meets the restrictions: It doesn't raise the platform, doesn't paint the underside, and uses available electric power and light sensors.

=== Q811 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the natural light patterns, making the platform appear lighter from below, confusing the birds and reducing their flight response.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.

=== Q812 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the reflective surface of water, making the platform appear lighter and less conspicuous to the seabirds.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.

=== Q813 ===
How it works: The platform is equipped with an adaptive LED lighting system that mimics the squid's bioluminescence, adjusting brightness and color based on sky conditions and time of day.  
Why it works: The dynamic lighting creates a bright, contrasting appearance against the sky, making the platform visible to birds even when painted white.  
How it meets the restrictions: The system uses available electric power and light sensors, operates at a fixed 30-meter height, and avoids adding extra weight or structural changes.

=== Q814 ===
How it works: The platform uses a light sensor to detect cloud cover and time of day, adjusting the brightness of its underside LEDs to match the sky's brightness.  
Why it works: The LEDs mimic the squid's bioluminescence, making the platform's underside appear as bright as the sky, confusing the seabirds and preventing them from fleeing.  
How it meets the restrictions: The system uses available power and sensors, avoids altering the platform's position, and does not paint the underside, staying within physical and environmental constraints.

=== Q815 ===
How it works: The platform uses a light sensor to detect sky brightness and adjusts the platform's underside illumination via electric power to match the sky's brightness.  
Why it works: By matching the underside's brightness to the sky, the platform appears less contrasting to the birds, reducing their flight response.  
How it meets the restrictions: It doesn't raise the platform, doesn't paint the underside, and uses available power and sensors.

=== Q816 ===
How it works: The platform is painted white on the underside and equipped with adjustable lights that change based on sensor input.  
Why it works: The white color reflects the bright sky, making the platform less visible to the birds, while the lights mimic the squid's glow, making it more visible to the birds and encouraging them to flee.  
How it meets the restrictions: The platform cannot be raised or moved, so the solution uses reflective white and adaptive lighting to comply with the constraints.


---
# U72
PROBLEM
A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.

PASS CRITERIA
Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)

FAILS IF
Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.

=== Q817 ===
How it works: The barge is divided into multiple watertight compartments, each sealed with flexible, self-healing materials that close gaps instantly.  
Why it works: The self-healing materials fill any hole, preventing water from entering. The compartments isolate damage, keeping the barge afloat even if one is flooded.  
How it meets the restrictions: Compartments are arranged to allow load distribution. The materials prevent water ingress without adding weight or requiring pumps. The barge can handle any hole size due to the self-healing system.

=== Q818 ===
How it works: The barge is divided into multiple sealed compartments, each containing a flexible, pressure-balanced chamber filled with a dense, incompressible material. If a hole appears, the chamber containing the hole is isolated and the material fills the void, maintaining structural integrity.

Why it works: The incompressible material fills the hole and balances internal pressure, preventing water from entering and maintaining the barge's buoyancy.

How it meets the restrictions: The solution uses no pumps, repair robots, or thickening materials. It divides the interior as needed and works with any hole size.

=== Q819 ===
How it works: The barge is divided into multiple sealed, independent compartments, each capable of holding a portion of the load. Each compartment is designed to fail independently if a hole appears, isolating the damage and preventing it from spreading to other parts of the barge.  
Why it works: By compartmentalizing the interior, the barge can sustain a hole in one compartment without compromising the entire structure, as the damage is contained within a single section.  
How it meets the restrictions: The barge carries only half its interior's worth of load, ensuring that even if one compartment is compromised, the remaining compartments can still safely transport the load to port.

=== Q820 ===
How it works: The barge is divided into multiple watertight compartments, each sealed with flexible, pressure-resistant membranes. A central control system monitors each compartment's integrity and automatically seals any breach with a self-healing material that hardens upon contact with water.

Why it works: The flexible membranes allow the barge to flex with the water, preventing water from entering through the hole. The self-healing material quickly fills and seals the hole, maintaining the structural integrity of the compartments.

How it meets the restrictions: The solution uses no pumps, repair robots, or thicker hulls. The compartments are arranged to hold the load, and the self-healing material seals any hole without adding extra weight or complexity.

=== Q821 ===
How it works: The barge is divided into sealed, independent compartments, each filled with a flexible, pressure-resistant material that can expand and contract. When a hole appears, the material in the affected compartment expands to seal the hole, maintaining internal pressure and preventing water from entering.

Why it works: The flexible material adapts to the hole's size and shape, creating a temporary but effective seal. The compartmentalization ensures that one hole doesn't compromise the entire barge.

How it meets the restrictions: The solution uses no pumps, robots, or thickening materials. It relies on flexible, expandable material and compartmentalization, which are within the allowed constraints.

=== Q822 ===
How it works: The barge is divided into multiple sealed compartments, each with its own watertight wall and independent floodgate. A single hole allows water to enter only one compartment, which is then sealed off and drained.  
Why it works: The design ensures that water from a single hole is contained within one compartment, preventing the barge from sinking. The compartments remain buoyant as long as they are not fully flooded.  
How it meets the restrictions: The barge uses no pumps, repair robots, or thickening materials. It is divided into compartments, allowing it to handle any hole size without exceeding its load capacity.

=== Q823 ===
How it works: The barge is divided into multiple sealed, independent compartments, each filled with a dense, water-impermeable material like expanded polystyrene. These compartments are arranged to maximize load distribution and minimize the risk of water ingress.  
Why it works: Compartmentalization limits the damage of a single hole by isolating it, preventing the barge from sinking. The dense material acts as a secondary containment, holding water and preserving the structure.  
How it meets the restrictions: The solution avoids self-repair, uses no pumps or thickening, and relies on internal design rather than external fixes, adhering to all constraints.

=== Q824 ===
How it works: The barge is divided into multiple watertight compartments, each sealed with flexible, pressure-resistant membranes. A central control system monitors each compartment’s integrity and automatically seals any breach with a self-healing material that fills the hole and creates a watertight wall.

Why it works: The flexible membranes and self-healing material adapt to any hole size, sealing it instantly. The compartments isolate the damage, preventing the barge from sinking even if one compartment is compromised.

How it meets the restrictions: The solution uses no pumps, repair robots, or thicker hulls. It divides the interior as needed and handles any hole size, ensuring the barge remains afloat with its load.

=== Q825 ===
How it works: The barge is divided into multiple sealed compartments, each filled with a flexible, pressure-resistant material that can expand and fill any hole. When a hole appears, the material fills it, maintaining buoyancy.  
Why it works: The material expands to fill the hole, preventing water from entering and maintaining the barge's integrity. The compartments isolate the damage, so one hole doesn't compromise the whole structure.  
How it meets the restrictions: The solution uses no pumps, robots, or thickening materials. It relies on flexible, expandable compartments that can handle any hole size without exceeding the barge's load capacity.

=== Q826 ===
How it works: The barge is divided into multiple sealed compartments, each filled with buoyant material. A hole creates a flooded chamber, but the watertight walls prevent water from spreading. The buoyant material floats, keeping the barge afloat.  
Why it works: The compartments act as individual "chambers given up" in the tree, where water is contained. The buoyant material ensures the barge remains afloat even with a flooded compartment.  
How it meets the restrictions: Compartments allow division and arrangement as needed. Buoyant material avoids needing pumps or thickening the hull. The barge carries only half its interior, matching the load capacity.

=== Q827 ===
How it works: The barge is divided into multiple sealed compartments, each with its own watertight wall and independent buoyancy system. Each compartment is filled with a flexible, water-repellent material that expands to seal any hole.  
Why it works: The watertight walls prevent water from spreading beyond the hole's location. The flexible material seals the hole, maintaining buoyancy by keeping the compartments dry and afloat.  
How it meets the restrictions: Compartments can be arranged as needed. The solution does not require pumps, repair robots, or a thicker hull. It works with any hole size, ensuring the barge remains afloat.

=== Q828 ===
How it works: The barge is divided into multiple sealed, watertight compartments, each designed to hold a portion of the load. Each compartment is independently pressurized and sealed to prevent water from spreading beyond the hole.  
Why it works: Compartmentalization limits the damage of a single hole, preventing the barge from sinking. The load is distributed across multiple compartments, ensuring stability even if one is compromised.  
How it meets the restrictions: The barge carries only half its interior's worth of load, matching the tree's "chamber" sacrifice. The compartments are sealed, avoiding the need for pumps, repair robots, or thickening the hull.


---
# U41
PROBLEM
A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.

PASS CRITERIA
Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.

FAILS IF
Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.

=== Q829 ===
How it works: Apply a thin layer of a material with a higher coefficient of thermal expansion than glass, heat it to expand, then cool it rapidly to create a compressive layer on the glass surface.  
Why it works: The compressive layer resists tensile stress, preventing cracks from forming or growing under load.  
How it meets the restrictions: The glass thickness remains the same, no film is added, and the chemical composition stays unchanged.

=== Q830 ===
How it works: Heat the glass in a furnace to soften it, then press it with a metal mold to create a slight curvature.  
Why it works: The curvature introduces compressive stress on the outer surface and tensile stress on the inner surface. The compressive stress prevents cracks from forming, while the tensile stress is distributed more evenly, reducing the likelihood of sudden fracture.  
How it meets the restrictions: The glass remains the same thickness, no film or plastic is added, and the chemical composition stays unchanged.

=== Q831 ===
How it works: Heat the glass pane in a furnace to soften it, then press it with a metal mold to create a slight compression layer on the surface.  
Why it works: The compression layer resists tensile stress, preventing scratches from growing into cracks. The metal mold applies pressure that hardens the glass surface, making it more resistant to pulling forces.  
How it meets the restrictions: The glass thickness remains the same, no film or plastic is added, and the chemical composition stays unchanged. The process uses existing factory furnaces.

=== Q832 ===
How it works: Apply a thin layer of a material with a different coefficient of thermal expansion to the glass surface, then heat and cool the glass in a controlled manner to induce compressive stress in the surface.  
Why it works: The compressive stress counteracts the tensile stress from bending, making the glass more resistant to crack propagation.  
How it meets the restrictions: The glass thickness remains the same, no film or plastic is added, and the chemical composition stays unchanged.

=== Q833 ===
How it works: Apply a thin layer of metal foil over the glass surface. When the glass is bent, the foil resists pulling by providing a compressive force.  
Why it works: The foil's compressive force counteracts the tensile stress on the glass surface, preventing tiny scratches from growing into cracks.  
How it works: The foil is applied without changing the glass's thickness or chemical composition, and it uses existing furnaces for treatment.

=== Q834 ===
How it works: Apply a thin layer of a harder material, like a metal alloy, to the inner surface of the glass pane using a furnace.  
Why it works: The harder layer resists scratches and prevents tiny cracks from forming by reducing surface deformation under load.  
How it meets the restrictions: The glass thickness and chemical composition remain unchanged, and no additional materials are added beyond the alloy layer.

=== Q835 ===
How it works: Apply a thin layer of metal foil over the glass surface. The foil distributes the load across the glass, reducing tensile stress.  
Why it works: The foil acts as a stress reliever, preventing the glass from being pulled apart. It allows the glass to handle compression better, preventing tiny scratches from growing into cracks.  
How it works: The foil is applied without changing the glass's thickness or chemical composition, meeting all restrictions.

=== Q836 ===
How it works: Heat the glass pane in a furnace to soften it, then press it with a metal mold to create a slight curvature.  
Why it works: The curvature introduces compression on the outer surface and tension on the inner surface. The compressed surface resists pulling, preventing scratches from growing into cracks.  
How it meets the restrictions: The pane remains the same thickness, no film or plastic is added, and the glass composition stays unchanged.

=== Q837 ===
How it works: Heat the glass pane in a furnace to soften it, then bend it slightly to create a controlled compressive layer on the surface.  
Why it works: The compressive stress on the surface resists tensile stress from bending, preventing scratches from growing into cracks.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only heat treatment and bending.

=== Q838 ===
How it works: Heat the glass pane in a furnace to make it more flexible, then cool it in a controlled manner to create a compressive layer on the surface.  
Why it works: The compressive layer strengthens the surface, making it more resistant to tension that causes cracks to form.  
How it meets the restrictions: The glass thickness and chemical composition remain unchanged, and no additional materials are added.

=== Q839 ===
How it works: Apply a thin layer of tempered glass or a heat-treated polymer to the surface of the pane, creating a compressive stress layer.  
Why it works: The compressive stress in the surface layer resists tension, preventing microcracks from growing into full cracks under bending loads.  
How it meets the restrictions: The glass thickness remains the same, no film or plastic is added, and the chemical composition stays unchanged.

=== Q840 ===
How it works: Heat the glass pane in a furnace to soften it, then apply a thin layer of a material with a higher coefficient of thermal expansion than glass. This creates a compressive layer on the surface, keeping scratches closed.  
Why it works: The compressive layer resists tensile stress, preventing scratches from growing into cracks. The higher thermal expansion causes the surface to contract more than the glass, creating compression.  
How it meets the restrictions: No thickness increase, no film, and no chemical change. The process uses existing factory equipment.


---
# U36
PROBLEM
A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.

PASS CRITERIA
Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.

FAILS IF
Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).

=== Q841 ===
How it works: Use a time-division multiplexing (TDM) system where each sensor is assigned a unique time slot for transmission. The receiver uses parallel channels to process messages from different sensors simultaneously.  
Why it works: TDM ensures each sensor sends messages at predetermined times, reducing collisions. Parallel channels allow the receiver to handle multiple messages without interference.  
How it meets the restrictions: The system avoids random transmission, uses exact clocks for timing, and prevents the faulty device from destroying messages by separating transmission times.

=== Q842 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The receiver can process multiple messages simultaneously, and the 3-second gap ensures the faulty device cannot destroy all messages in the batch.  
How it meets the restrictions: Batch transmission avoids random timing issues, and the 3-second delay aligns with the faulty device’s reset time, preventing message loss.

=== Q843 ===
How it works: Use a buffer with a capacity equal to the number of messages and a timer to manage message storage and transmission. Messages are stored in the buffer until the faulty device is unable to process them.  
Why it works: The buffer ensures messages are not lost during the device's cooldown period, and the timer manages when messages are sent to the receiver.  
How it meets the restrictions: The buffer handles random transmission times, the timer enforces the three-second delay, and the system operates without modifying the faulty device.

=== Q844 ===
How it works: Sensors synchronize to send messages at intervals of three seconds, ensuring the faulty device is busy destroying the previous message when the next arrives.  
Why it works: This prevents overlap, allowing the receiver to capture messages before the faulty device can destroy them.  
How it meets the restrictions: Synchronization respects exact clocks, no external interference, and no device removal or fooling.

=== Q845 ===
How it works: Sensors synchronize to send messages at the same moment, ensuring all messages are received simultaneously.  
Why it works: The device destroys one message every three seconds, so receiving all messages at once prevents it from destroying any.  
How it meets the restrictions: All sensors have exact clocks, so synchronized sending is possible. The device cannot be removed or outshouted, so coordination via a single agreed moment works.

=== Q846 ===
How it works: Sensors synchronize to send messages at the same moment, ensuring all messages are received simultaneously.  
Why it works: The device can only destroy one message every three seconds, so a burst of messages overwhelms it, preventing individual messages from being destroyed.  
How it meets the restrictions: All sensors use exact clocks for synchronization, no external interference is used, and the solution fits within the single device’s constraints.

=== Q847 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batches avoid overlap.  
How it meets the restrictions: Batch timing ensures no overlap, no external interference, and maintains exact clock synchronization.

=== Q848 ===
How it works: Sensors transmit messages in batches spaced 3 seconds apart.  
Why it works: The faulty device needs 3 seconds between messages, so batched transmission avoids overlap.  
How it meets the restrictions: Batching ensures no message is sent within 3 seconds of another, preventing destruction. All sensors use exact clocks for precise timing.

=== Q849 ===
How it works: Sensors synchronize to send messages at intervals of three seconds, ensuring the faulty device is busy destroying the previous message when the next arrives.  
Why it works: This timing avoids overlap, preventing the faulty device from destroying messages before they can be received.  
How it meets the restrictions: Synchronization is possible with exact clocks; no device removal or external interference is needed.

=== Q850 ===
How it works: Sensors synchronize to send messages at fixed intervals, ensuring no overlap.  
Why it works: Fixed intervals prevent the faulty device from hearing multiple messages in three seconds, reducing destruction.  
How it meets the restrictions: Synchronization respects exact clocks, no external interference, and avoids removing or fooling the device.

=== Q851 ===
How it works: Use a buffer with a capacity of 3 seconds to store incoming messages, allowing the faulty device to process them in batches.  
Why it works: The buffer ensures that messages are not immediately destroyed, giving the device time to cooldown between messages.  
How it meets the restrictions: The buffer operates without removing or altering the device, adheres to the three-second delay, and handles random message arrivals without requiring external interference.

=== Q852 ===
How it works: Sensors synchronize to a single moment, sending messages simultaneously.  
Why it works: The device destroys one message every three seconds, so a burst of messages overwhelms it, ensuring at least some reach the receiver.  
How it meets the restrictions: All sensors use exact clocks, sending at the agreed moment. No device modification or external interference is needed.


---
# U77
PROBLEM
A gate weighing five tons hangs on a long chain and must be made to swing so far that it strikes a buffer three meters away. The only drive available is a small motor that can push only with the force of one hand, but can follow the gate as it moves. If it pushes steadily, the gate moves by a finger's breadth and remains there. Gears, pulley blocks, a stronger motor and additional weights are ruled out. There is plenty of time.

PASS CRITERIA
Required: push gently again and again in the rhythm of the gate's own swinging (its natural frequency), each time in the direction in which it is just moving; the small pushes add up until the swing is large enough.

FAILS IF
Steady pushing; stronger motor, gears, weights; pushing at any rate or as fast as possible with no relation to the swing; pushing against the movement.

=== Q853 ===
How it works: The motor gently pushes the gate in time with its swing, providing a small push at each movement.  
Why it works: By syncing with the gate's natural rhythm, the motor adds momentum incrementally, allowing the gate to swing farther over time.  
How it meets the restrictions: The motor only pushes with one hand's force, follows the gate, and doesn't use gears, pulleys, or extra power.

=== Q854 ===
How it works: The motor gently pushes the gate as it swings, matching its natural rhythm. Each push is minimal, just enough to start the swing, and the gate is pulled slightly when it reaches the peak.  
Why it works: By aligning with the gate's natural movement, the small motor can sustain the swing without exceeding its force. The gate's inertia carries it forward, requiring only a tiny push to continue.  
How it meets the restrictions: The motor pushes only with the force of one hand, follows the gate's movement, and does not use gears, pulleys, or additional power. It steadily moves the gate over time.

=== Q855 ===
How it works: The motor gently pushes the gate in time with its swing, providing a small push in the direction of motion at each swing.  
Why it works: By syncing with the gate's natural rhythm, the motor gradually builds momentum, allowing the gate to swing further with each push.  
How it meets the restrictions: The motor only provides a small push, follows the gate's movement, and uses no additional gears, pulleys, or stronger motors.

=== Q856 ===
How it works: Use the motor to slowly move the gate back and forth in small increments, matching the gate's natural swing.  
Why it works: The gate's motion is driven by its own weight and the chain's flexibility, with the motor assisting by providing a steady, minimal push to overcome friction and maintain motion.  
How it meets the restrictions: The motor's force is within limits, no additional components are added, and the gate swings gradually without exceeding the required distance.

=== Q857 ===
How it works: The motor follows the gate's motion, providing a small push in the direction of each swing.  
Why it works: By syncing with the gate's natural rhythm, the motor adds momentum incrementally, building up speed over time.  
How it meets the restrictions: The motor only pushes with one hand's force, follows the gate, and doesn't use gears, pulleys, or extra power.

=== Q858 ===
How it works: The motor follows the gate's motion, pushing slightly as it swings, matching its natural rhythm.  
Why it works: Small, consistent pushes align with the gate's movement, building momentum over time.  
How it meets the restrictions: Uses only the small motor, no gears or stronger power, and follows the gate's motion precisely.

=== Q859 ===
How it works: The motor gently pushes the gate as it swings, matching its natural rhythm. Each push is minimal, just a finger's breadth, to align with the gate's movement.  
Why it works: By syncing with the gate's swing, the motor applies force in time with the motion, building momentum over many cycles. The gate's inertia carries it forward, allowing the motor to maintain motion with minimal effort.  
How it meets the restrictions: The motor only provides a small push, follows the gate's movement, and does not use gears, pulleys, or extra power. It gradually builds enough force to reach the buffer over time.

=== Q860 ===
How it works: Use the motor to slowly pull the chain, causing the gate to swing incrementally.  
Why it works: Continuous, small movements build momentum over time, allowing the gate to swing further with each push.  
How it meets the restrictions: The motor pushes steadily, meets weight limits, and avoids complex mechanisms.

=== Q861 ===
How it works: A small motor is attached to a chain connected to the gate. The motor slowly pulls the chain, moving the gate a finger's breadth each time, repeating until the gate swings far enough to hit the buffer.  
Why it works: The motor's steady, incremental force over time mimics the sexton's guidance, gradually moving the gate.  
How it meets the restrictions: The motor follows the gate, uses only one hand's force, and avoids gears, pulleys, or stronger motors.

=== Q862 ===
How it works: A small motor is attached to a chain connected to the gate. The motor slowly pulls the chain, moving the gate a finger's breadth each time. The motor follows the gate's movement, adjusting its pull as the gate swings.  
Why it works: The motor's steady, controlled force mimics the sexton's boy's repeated, small efforts, gradually moving the gate.  
How it meets the restrictions: The motor uses only one hand's force, follows the gate, and avoids gears, pulleys, or stronger motors.

=== Q863 ===
How it works: Use the motor to slowly move the gate in small increments, matching the gate's movement.  
Why it works: Continuous, steady force over time allows the gate to overcome friction and inertia gradually.  
How it meets the restrictions: Motor operates within its force limit, no gears or stronger motors are used, and movement is controlled by small, consistent pushes.

=== Q864 ===
How it works: A small motor is attached to a chain connected to the gate. The motor slowly pulls the chain, moving the gate a finger's breadth each time. The motor follows the gate's movement, adjusting its position as the gate swings.  
Why it works: The motor's steady, controlled force mimics the sexton's boy's gradual effort, allowing the gate to move incrementally.  
How it meets the restrictions: The motor uses only one hand's force, follows the gate, and avoids gears, pulleys, or stronger motors.


---
# U48
PROBLEM
A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.

PASS CRITERIA
Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.

FAILS IF
Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)

=== Q865 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves guide the particles into a narrow line as the water dries, leveraging surface tension and evaporation to concentrate them.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The process is passive, and the particles remain non-sticky and non-sinking.

=== Q866 ===
How it works: Place the drop on a highly wettable, non-porous surface. Allow it to dry naturally. As the edge dries faster, the particles migrate to the edge, forming a narrow line.  
Why it works: Faster drying at the edge creates a concentration gradient, causing particles to move toward the drier area. The edge clings to the surface, trapping particles in a line.  
How it meets the restrictions: No external devices are used. Particles are not sticky or sinking. The process is natural and within the one-hour time frame.

=== Q867 ===
How it works: Place the drop on a hydrophobic surface, such as a Teflon-coated plate. As the water evaporates, the edges dry faster, creating a dark border due to the concentration of glass particles at the edge. The particles are drawn into a narrow line by the evaporation gradient.

Why it works: Evaporation causes the edge of the drop to dry faster, pulling particles toward the edge. The particles cluster together in a narrow line as the water evaporates from the center, leaving a visible line of particles.

How it meets the restrictions: No centrifuges, filters, or magnets are used. The solution uses natural evaporation and a hydrophobic surface, adhering to the time limit and avoiding sticky or sinking particles.

=== Q868 ===
How it works: Place the drop on a highly wettable, smooth surface. Allow it to dry slowly, letting the edge dry faster than the center. As the edge dries, the glass particles are drawn outward along the edge.  

Why it works: The edge dries faster, creating a concentration of particles along the boundary. The particles align in a narrow line due to capillary action and surface tension.  

How it works: The method uses natural drying and surface tension, avoiding external forces. It meets all restrictions by not using centrifuges, filters, or external fields.

=== Q869 ===
How it works: Place the drop on a hydrophobic surface and use a heated plate to evaporate the water slowly. As the water evaporates, the glass particles are left behind in a narrow line due to the surface tension and evaporation rate.  
Why it works: The hydrophobic surface minimizes water movement, allowing evaporation to concentrate particles. The slow evaporation ensures even distribution and prevents particle sticking.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The method relies on natural evaporation and surface tension, adhering to the constraints.

=== Q870 ===
How it works: Place the drop on a hydrophobic surface, such as a Teflon-coated glass, and let it dry. The water evaporates faster at the edges due to the surface tension and air exposure, causing the glass particles to migrate toward the edge. As the water dries, the particles remain in a narrow line at the edge.

Why it works: Evaporation creates a concentration gradient, with faster drying at the edge, pulling particles toward it. The hydrophobic surface minimizes adhesion, allowing particles to remain in a line without sticking.

How it works: The hydrophobic surface and evaporation process naturally concentrate particles at the edge, forming a visible line without external forces. It meets all restrictions by using only the drop and surface, avoiding centrifuges, filters, etc.

=== Q871 ===
How it works: Place the drop on a textured surface with microscopic grooves. The glass particles, being tiny and non-sticky, will align along the grooves due to capillary action and surface tension.  
Why it works: The grooves guide the particles into a narrow line as the drop dries, leveraging natural forces without external devices.  
How it meets the restrictions: No centrifuges, filters, or electric fields are used. The method is passive, non-invasive, and allows for visible alignment within an hour.

=== Q872 ===
How it works: Place the drop on a hydrophobic surface, then apply a gentle heat source to create a temperature gradient. The heat causes the edge of the drop to evaporate faster, creating a meniscus that pulls the particles toward the edge.  
Why it works: The temperature gradient induces capillary action, guiding the particles toward the edge where they align in a narrow line due to the surface's hydrophobic properties.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The process is natural, uses heat, and allows for particle alignment without sticking or sinking.

=== Q873 ===
How it works: Place the drop on a highly wettable, smooth surface. As the drop dries, the edge dries faster, creating a thin, dark border due to concentrated particles. The particles are drawn toward the edge by capillary action and collect in a narrow line.  
Why it works: Faster drying at the edge causes particles to migrate toward the boundary, concentrating them into a visible line. The physical process naturally gathers particles without external forces.  
How it works: Uses natural drying and capillary action, avoiding centrifuges, filters, etc. Meets time and surface constraints.

=== Q874 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves create channels that guide the particles into a narrow line as the water dries. The particles are evenly spaced due to the structured surface.  
How it works: The method uses only physical forces (capillary action and evaporation), avoiding centrifuges, filters, and external fields. The particles remain visible and non-sticky, meeting all constraints.

=== Q875 ===
How it works: Place the drop of water on a hydrophobic surface, such as a Teflon-coated plate, and allow it to dry. As the edge dries first, the particles are pulled toward the edge by surface tension.  
Why it works: Surface tension causes the water to contract, concentrating the particles at the edge. The drying process enhances this effect, aligning the particles in a line.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The solution relies on natural processes, and the particles are not sticky or sedimented.

=== Q876 ===
How it works: Place the drop on a hydrophobic surface, such as a Teflon sheet, and allow it to dry. The glass particles will migrate to the edge due to the surface tension and evaporation rate.  

Why it works: Surface tension causes the drop to contract, pulling particles toward the edge. Faster evaporation at the edge concentrates particles into a narrow line.  

How it works: The method uses natural physical processes, avoiding external tools. It meets all restrictions by not using centrifuges, filters, or external fields.


---
# U74
PROBLEM
An unpowered glider is to remain in the air over the open sea for days. There are no rising air currents, the waves are flat, and motors, propellers, solar cells and balloons are ruled out. The wind blows steadily, but close to the water it is slow because of friction, and twenty meters higher it is fast. The glider can steer and bank precisely. If it only flies straight, it loses height and lands after two minutes.

PASS CRITERIA
Required: repeated loop: climb facing the wind through the boundary from slow to fast air, so airspeed rises/is maintained despite climbing; turn at the top; dive downwind back into slow air, again gaining airspeed relative to the air; turn close to the water and repeat; energy comes from the difference in wind speed between heights.

FAILS IF
Motor, rising air, balloon; straight flight; constantly remaining in the upper wind or gliding with the wind (no energy gain); climbing with the wind and diving against it.

=== Q877 ===
How it works: The glider uses a steady, controlled spiral flight pattern, ascending and descending in a tight spiral to utilize the wind speed difference between close to the water and twenty meters higher.  
Why it works: The spiral allows the glider to harness the faster wind at higher altitudes while maintaining a balance with the slower wind near the surface, enabling sustained flight without losing altitude.  
How it meets the restrictions: It avoids motors, balloons, and solar cells, uses no rising air currents, and follows the given wind conditions to stay aloft for days.

=== Q878 ===
How it works: The glider uses the wind shear between 0 and 20 meters to gain energy. It flies low in the slow, frictional wind, then climbs into the faster wind at 20 meters, using the difference in wind speed to stay aloft.

Why it works: The glider exploits the wind shear to maintain altitude by converting the kinetic energy from the wind difference into lift, allowing it to stay in the air without needing rising air currents or external power.

How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons. It flies straight, avoiding the need for complex maneuvers, and remains in the air by leveraging the wind shear, not rising air.

=== Q879 ===
How it works: The glider uses dynamic soaring, adjusting its angle of attack to exploit wind shear between close to the water and twenty meters higher. It flies in a series of turns, gaining energy from the wind's speed difference.  
Why it works: By utilizing the faster wind at higher altitudes and slower wind near the surface, the glider converts wind energy into lift, allowing it to stay aloft without losing altitude.  
How it meets the restrictions: The solution avoids motors, balloons, and other devices, using only the wind and precise steering to maintain flight over the open sea.

=== Q880 ===
How it works: The glider uses the wind shear between 20 meters and the surface to gain altitude. It descends close to the water, then climbs into the stronger wind at 20 meters, using the difference in wind speed to gain height.  
Why it works: The glider exploits the vertical wind shear, allowing it to maintain altitude by cycling between slower surface winds and faster upper winds.  
How it meets the restrictions: It uses no motors, balloons, or solar cells, relies on natural wind patterns, and avoids rising air currents, staying within the given constraints.

=== Q881 ===
How it works: The glider uses the wind gradient to fly in a loop, ascending into the faster, higher wind and descending into the slower, lower wind, maintaining altitude.  
Why it works: By cycling through the wind layers, the glider harnesses the difference in wind speed to stay aloft without losing height.  
How it meets the restrictions: It avoids motors, balloons, and rising air, using only wind and precise steering to stay in the air indefinitely.

=== Q882 ===
How it works: The glider uses the wind gradient to glide efficiently. It flies low where the wind is slow, then climbs to where the wind is faster, using the increased wind speed to gain altitude.  
Why it works: The glider exploits the difference in wind speed at different heights. By climbing into faster wind, it gains energy, allowing it to stay aloft longer.  
How it meets the restrictions: It uses no motors, propellers, or balloons, and flies straight to avoid violating the no rising air currents rule.

=== Q883 ===
How it works: The glider uses the wind shear between 0 and 20 meters to generate lift by flying in a figure-eight pattern, alternating between slow, calm air near the water and fast, wind-driven air above.

Why it works: The glider exploits the difference in wind speed between lower and higher altitudes. By flying in the slow air near the surface, it gains potential energy, then climbs into the faster wind to convert that energy into kinetic energy, maintaining altitude.

How it meets the restrictions: It uses no motors, propellers, or balloons, relies on natural wind shear, and flies straight and precise as required.

=== Q884 ===
How it works: The glider follows the albatross's pattern, flying downwind near the water to gain speed, then banking and climbing into the wind at 20 meters where the wind is faster, using the wind shear to gain altitude.  
Why it works: By exploiting the wind speed difference between near the surface and 20 meters up, the glider can maintain altitude by converting horizontal speed into vertical lift.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons, and operates in a wind shear environment with no rising air currents.

=== Q885 ===
How it works: The glider uses the wind gradient to glide efficiently. It flies low where the wind is slow, then climbs to where the wind is fast, using the increased airspeed to maintain altitude.  
Why it works: The glider exploits the difference in wind speed between close to the water and higher up. By climbing into the faster wind, it gains energy, allowing it to stay aloft longer.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons. It flies straight and doesn't rely on rising air currents, staying within the given constraints.

=== Q886 ===
How it works: The glider uses the wind gradient to navigate between calm lower air and fast upper air, cycling between them to maintain altitude.  
Why it works: By flying in the slow lower air and then climbing into the faster upper air, the glider can sustain flight without losing altitude, leveraging the wind speed difference.  
How it meets the restrictions: It avoids motors, balloons, and other systems, using only the natural wind gradient and precise steering to stay aloft indefinitely.

=== Q887 ===
How it works: The glider adjusts its altitude to fly in the slower, friction-affected wind near the water and climbs to the faster wind at 20 meters, using its ability to steer and bank precisely to navigate the wind patterns.  
Why it works: By leveraging the wind speed difference, the glider sustains flight by moving through the air efficiently, minimizing energy loss and maintaining altitude.  
How it meets the restrictions: It avoids motors, balloons, and other power sources, using only wind and precise control to stay aloft over days.

=== Q888 ===
How it works: The glider alternates between flying close to the water where the wind is slow and flying high where the wind is fast, using its ability to steer and bank precisely.  
Why it works: By exploiting the difference in wind speed at different altitudes, the glider can gain energy by moving to higher altitudes where the wind is stronger, compensating for the loss at lower altitudes.  
How it meets the restrictions: It uses no motors, propellers, solar cells, or balloons, and operates in a wind environment with no rising air currents.


---
# U76
PROBLEM
Fifty robots have each a battery case of a certain size, and every robot has grown, so that almost all of them need a case one size larger than their own. A single new case, the largest size, has been delivered. At present, the robots fight for it, one gets it, and the others leave empty-handed. The robots cannot build or alter cases. They can see each other's sizes and wait, and no one can do without a case for more than a few seconds.

PASS CRITERIA
Required: the robots line up by size; the largest (fitting) takes the new case and leaves its old one; the next smaller takes that immediately, and so on down the line; so one new case gives a larger case to many, and the smallest old case remains over.

FAILS IF
Fighting or lottery for the one case; building or altering; everyone removing the case at once and waiting long; smallest first.

=== Q889 ===
How it works: Robots line up by size, largest first. The largest robot takes the new case. Smaller robots follow, taking cases left by larger ones.  
Why it works: The largest robot takes the new case, allowing smaller robots to take previously occupied cases in reverse order.  
How it meets the restrictions: Robots can see sizes, line up, and move sequentially without building or altering cases.

=== Q890 ===
How it works: Robots line up by size, largest first, then move into the largest case sequentially, passing it along.  
Why it works: The largest robot takes the new case, then smaller ones take turns moving into the next available case.  
How it meets the restrictions: Robots can see sizes, move without building, and only need a few seconds to pass the case.

=== Q891 ===
How it works: Robots line up in order of size, with the largest at the front. The largest robot takes the largest case, then smaller robots follow, each taking a case one size smaller than the one before.  
Why it works: This ensures the largest case is used efficiently, and each robot gets a case that fits, following the natural order of needs.  
How it meets the restrictions: Robots can see each other’s sizes, no building is required, and the solution works within the time limit as they wait briefly before acting.

=== Q892 ===
How it works: Robots line up in order of case size need, with the largest robot at the front. The largest case is sequentially allocated to each robot in line, starting from the largest, ensuring the correct size is given to the right robot.  
Why it works: The system ensures the largest case is used efficiently by matching it to the robot that needs it most, avoiding waste and ensuring all robots get a case.  
How it meets the restrictions: Robots can see each other's sizes, line up without building or altering cases, and the solution works within the time constraint of a few seconds.

=== Q893 ===
How it works: Robots use a consensus algorithm to elect a leader. The leader collects all smaller cases, sizes them up, and passes them along the line, ensuring each robot gets a case one size larger than itself.  
Why it works: The algorithm ensures efficient resource distribution without conflict, as each robot knows its size and follows the leader.  
How it meets the restrictions: No building or altering is needed. Robots can see sizes and wait briefly, adhering to the constraints.

=== Q894 ===
How it works: Robots line up by size, largest first, then move into the largest case, passing it down to the next largest.  
Why it works: The largest robot takes the new case, then smaller robots take turns moving into the cases left by larger ones.  
How it meets the restrictions: Robots can see sizes, move sequentially, and no case is built or altered.

=== Q895 ===
How it works: Robots wait in line by size, with the smallest at the back. The largest case is given to the largest robot, which then "slips in," allowing smaller robots to take smaller cases from the line.  
Why it works: The system mimics the crab behavior, ensuring the largest robot gets the largest case, while others take their appropriate sizes from the line.  
How it meets the restrictions: No building or altering is needed. Robots can see sizes and wait, with no one going without for long.

=== Q896 ===
How it works: Robots line up by size, largest first, then move into the largest case sequentially, passing it along.  
Why it works: The largest robot takes the new case, then smaller ones take turns moving into the next available case.  
How it meets the restrictions: Robots can see sizes, move sequentially, and no case is built or altered.

=== Q897 ===
How it works: Robots form a line ordered by size, with the largest at the front. The largest robot takes the new case. Smaller robots follow, each taking the case left by the larger one.  
Why it works: The line ensures each robot gets a case one size larger than their own, using the single new case efficiently.  
How it meets the restrictions: Robots can see each other’s sizes, wait, and move without building or altering cases, adhering to the constraints.

=== Q898 ===
How it works: Robots agree to line up in order of size, with the smallest at the front. Each robot passes the largest case to the next larger robot. The largest case is passed through the line until it reaches the largest robot, which takes it.  
Why it works: The passing ensures the largest case goes to the robot that needs it, avoiding conflict and ensuring efficient use of the single case.  
How it meets the restrictions: Robots can see sizes, pass cases without building, and wait briefly, satisfying all constraints.

=== Q899 ===
How it works: Robots form a line ordered by size, with the largest at the front. The largest robot takes the new case. Smaller robots follow, each taking the case left by the larger one.  
Why it works: The line ensures each robot gets a case one size larger than its own, using the single new case efficiently.  
How it meets the restrictions: Robots can see each other’s sizes, wait, and move without building or altering cases, adhering to the problem constraints.

=== Q900 ===
How it works: Robots agree to line up in order of size, with the smallest at the front. Each robot waits for the next one to take the case. When the largest robot reaches the front, it takes the case and passes it back to the next robot in line, who then passes it to the next, until the case reaches the smallest robot.

Why it works: The process ensures the largest robot gets the case, which is then passed back through the line, allowing each robot to receive a case one size larger than their own.

How it meets the restrictions: Robots can see each other's sizes, wait, and no one goes without for long. No building or altering is needed, and only one case is used.


---
# U55
PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

=== Q901 ===
How it works: The camera uses multiple stacked light-sensitive layers, each capturing a slightly blurred image of the insect. Each layer is optimized for a specific depth, so the insect's image is sharp in one layer and blurred in others.  
Why it works: The blur pattern varies with distance, allowing the camera to determine the insect's depth based on which layer shows a sharp image.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on stacked layers, complying with all constraints.

=== Q902 ===
How it works: The camera uses multiple image sensors layered behind the lens, each sensitive to different wavelengths of light. When an insect is at a specific depth, only the sensor at that depth captures a sharp image, while others are blurred.  
Why it works: The layered sensors mimic the spider's retinas, where each layer detects different depths. Blurring at specific wavelengths helps distinguish distances, similar to how spiders use blur to avoid flies.  
How it meets the restrictions: The camera remains fixed, no moving parts, and uses only optical sensors, avoiding sonar or laser. It estimates distance by detecting which sensor captures a sharp image.

=== Q903 ===
How it works: The camera uses multiple light-sensitive layers behind the lens, each capturing a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the closest depth.  
Why it works: Blurriness is inversely related to distance. The sharpest image from the correct layer corresponds to the insect's actual depth.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina, and no external sensors are used.

=== Q904 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a blurred image of the insect at different distances. The insect's image is sharp in one layer and blurred in others, depending on its distance.

Why it works: The blur amount varies with distance. By comparing the blur in each layer, the camera can determine the insect's distance based on which layer shows the sharpest image.

How it meets the restrictions: No movement of the camera or lens. Layers are transparent and light-sensitive, allowing the camera to estimate distance without external sensors or moving parts.

=== Q905 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image corresponds to the insect's distance.

Why it works: Blur depends on distance, so the layer with the least blur indicates the closest focus. By analyzing blur across layers, the camera estimates the insect's distance.

How it meets the restrictions: No movement of the camera or lens, no external sensors, and no size measurement needed. Layers are transparent and light-sensitive, matching the described setup.

=== Q906 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens, each capturing a slightly blurred image of the insect. Each layer is optimized for a specific depth, creating a blur gradient.  
Why it works: The blur intensity varies with distance, allowing the camera to estimate the insect's position based on the layer with the most blur.  
How it meets the restrictions: No moving parts, no external sensors, and no size measurement, adhering to the constraints.

=== Q907 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect, with the blur increasing with distance.  
Why it works: The blur pattern corresponds to the insect's distance. Closer insects appear more smeared, while farther ones are less blurred. By analyzing the blur, the camera estimates depth.  
How it meets the restrictions: No moving parts, no external sensors, and no changes to the lens or environment. The stacked layers allow depth estimation without movement or additional hardware.

=== Q908 ===
How it works: The camera uses multiple stacked light-sensitive layers, each capturing a blurred image of the insect at different distances. Each layer is tuned to a specific depth, creating a stack of blurred images.

Why it works: The blur amount varies with distance, so the insect's position in the blurred images indicates its depth. By comparing the blur across layers, the camera can estimate the insect's distance.

How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on stacked layers, avoiding sonar, laser, or external lighting.

=== Q909 ===
How it works: The camera uses multiple image sensors layered behind the lens, each sensitive to different wavelengths of light. When an insect is at a specific depth, the sensor at that depth captures a sharp image, while others capture blurred images.  
Why it works: The sharp image from the correct sensor indicates the insect's depth, as the blur increases with distance from the focal plane.  
How it meets the restrictions: The camera remains fixed, uses no moving parts, and relies on optical properties rather than external sensors.

=== Q910 ===
How it works: The camera uses multiple stacked light-sensitive layers to capture images at different depths. Each layer focuses on a different distance, creating a depth map.  
Why it works: By analyzing which layer captures the insect sharply, the camera determines the insect's distance based on the depth of field of each layer.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies solely on its layered sensors, avoiding the need for external devices or movement.

=== Q911 ===
How it works: The camera uses multiple image sensors layered behind the lens, each sensitive to different wavelengths of light. When an insect is at a specific depth, the sensor at that depth captures a sharp image, while others capture blurred images.  
Why it works: The layered sensors mimic the spider's retinas, where each layer detects different depths. By analyzing which sensor captures a sharp image, the camera determines the insect's distance.  
How it meets the restrictions: The camera remains fixed, uses no moving parts, and relies on light wavelengths rather than sonar or lasers.

=== Q912 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect at different depths.  
Why it works: The blur intensity varies with distance. Close objects are more blurred, while distant objects are sharper. By analyzing blur patterns, the camera estimates the insect's distance.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina. No external sensors or lighting changes.


---
# U05
PROBLEM
A thin trickle of water, about one liter a minute, flows steadily into a tank beside an animal stable. The gutter in the stable gets clean only when 100 liters rush through it at once. This should happen again and again, by itself, day and night. Electricity, motors, valves, floats, tipping parts and people are ruled out. Only the shape of the tank and rigid pipes may be chosen.

PASS CRITERIA
Required: a siphon, that is, an outlet pipe starting near the bottom of the tank, rising to a bend at the desired full level and then descending to below the tank's bottom or outlet; when the water passes the bend the siphon starts and empties the tank in a rush; when air enters it stops, and slow filling begins again.

FAILS IF
Valves, floats, tipping buckets, electricity; a simple overflow, which passes only a trickle; a hole in the bottom that drains continuously.

=== Q913 ===
How it works: A tank is filled to the brim, then suddenly released through a narrow outlet pipe, creating a rapid flow that cleans the gutter. The tank is shaped like a hollow in a mountain, with the outlet pipe at the top, so water flows steadily when the tank is full.  
Why it works: The tank's shape and outlet pipe create a natural siph效应, where water flows rapidly when the tank is full, then stops when it empties, repeating the cycle.  
How it meets the restrictions: Only the tank shape and rigid pipes are used, no electricity or mechanical parts.

=== Q914 ===
How it works: A tank is shaped like a cone, with a narrow base and wide top. Pipes feed water into the narrow base. As water accumulates, it rises until it reaches the narrow part, then flows rapidly out the wide top.  
Why it works: The cone shape creates a siph效应 (siphon effect) once the water level rises enough. The rapid flow cleans the gutter.  
How it meets the restrictions: No electricity or valves. Only tank shape and pipes are used.

=== Q915 ===
How it works: A tank is built with a narrow inlet and a wide outlet. Water flows steadily into the tank. As the water level rises, it eventually reaches the outlet pipe's bend, forcing a sudden rush through the gutter.  
Why it works: The water climbs the outlet pipe's bend, creating a sudden surge when the tank is full. This mimics the mountain's hollow, where water flows steadily until it overcomes the bend.  
How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves. The cycle repeats naturally as water fills and empties.

=== Q916 ===
How it works: The tank is shaped like a hollow in a mountain, with a pipe outlet at the full level, forming a bend. Water flows steadily into the tank. When the water level rises to the bend, it surges through the outlet, creating a sudden flush.  
Why it works: The bend in the pipe acts as a natural check valve. As water fills the tank, it builds pressure until it overcomes the bend, causing a sudden release.  
How it meets the restrictions: No electricity or mechanical parts. Only the tank shape and rigid pipes are used.

=== Q917 ===
How it works: A tank is shaped like a cone, with the narrowest point at the top. Pipes feed water into the cone, and a small inlet at the bottom allows water to flow into the tank. As water fills the cone, it rises until it reaches the narrowest point, creating a sudden surge that flows through the gutter.

Why it works: The cone shape causes water to rise rapidly to the narrowest point, where the pressure is highest, creating a sudden, powerful flow that clears the gutter.

How it meets the restrictions: Only the tank shape and rigid pipes are used; no electricity, motors, or valves. The flow is self-regulating and repeats daily.

=== Q918 ===
How it works: A series of interconnected tanks are placed at different heights. Water flows into the lowest tank, rising to a certain level that triggers a siphoning effect through a narrow pipe to the next tank. This continues until the water reaches the highest tank, where it suddenly flows out in a surge, cleaning the gutter.  
Why it works: The siphoning effect creates a periodic, high-volume flow when the water level reaches the critical point, mimicking the mountain's hollow.  
How it meets the restrictions: Only tanks and rigid pipes are used, with no electricity or valves, ensuring compliance with the problem's constraints.

=== Q919 ===
How it works: A tank is filled to the brim, then suddenly released through a narrow outlet pipe, creating a sudden rush of 100 liters. The tank is shaped like a hollow in a mountain, with the outlet pipe at the top, so water flows steadily into the tank and builds up until it overflows.

Why it works: The tank's shape and outlet pipe create a natural overflow mechanism. When the tank is full, water rushes out quickly, cleaning the gutter. The steady trickle replenishes the tank, creating the cycle.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves. The system operates by gravity and natural flow.

=== Q920 ===
How it works: A tank is filled by the steady trickle of water. As the water level rises, it reaches a certain height, triggering a valve to open and release all the stored water in a sudden rush, cleaning the gutter.  
Why it works: The sudden release of stored water mimics the mountain's hollow, creating a surge that cleans the gutter when enough water has accumulated.  
How it meets the restrictions: Only the tank and rigid pipes are used, with no electricity, motors, or valves, fulfilling the problem's constraints.

=== Q921 ===
How it works: A tank is shaped like the miner's elbow, with a bend at the full level. Water flows into the tank, rising until it reaches the bend. At that point, it spills over the bend into a rigid outlet pipe, creating a sudden rush of 100 liters. The water then flows steadily as a thin trickle again.

Why it works: The tank's shape causes water to accumulate until it overflows at the bend, mimicking the mountain's hollow. This creates the sudden rush needed for the gutter to clean, followed by a steady trickle.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves are required. The system operates by gravity and the tank's geometry.

=== Q922 ===
How it works: A series of inverted U-shaped pipes are installed along the tank's side, connected to the water source. As water flows in, it fills the pipes, creating a pressure differential that forces water through the U-bends, creating a surge.

Why it works: The U-shaped pipes act as a surge tank, storing water until a certain volume is reached. The pressure builds until it overflows, creating the 100-liter surge, then resets as water continues to flow in.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity, motors, or valves are required. The system is self-regulating and operates day and night.

=== Q923 ===
How it works: A series of interconnected tanks are placed in a vertical line, each slightly higher than the last. Water flows continuously into the lowest tank, rising to the next as it fills, creating a steady, rhythmic flow.  
Why it works: The water level in each tank rises until it reaches the next, causing a sudden release and flow, mimicking the mountain's hollow and the spring's gurgling.  
How it meets the restrictions: No electricity, motors, or valves are used. The system relies solely on the shape of tanks and rigid pipes, ensuring a natural, self-regulating flow.

=== Q924 ===
How it works: The tank is shaped like a hollow in a mountain, with a pipe outlet at the full level, forming a bend. Water flows steadily into the tank. When the water level rises to the bend, it forces a sudden rush through the gutter.

Why it works: The water climbs to the bend, then flows rapidly through the gutter, mimicking the spring's behavior. Once the water level drops, the trickle resumes.

How it meets the restrictions: Only the tank shape and rigid pipes are used. No electricity or mechanical parts. The cycle repeats naturally as water levels rise and fall.


---
# U49
PROBLEM
Meadows behind a dike collect rain water every winter. They lie higher than the sea at low tide, but lower than the sea at high tide. A simple open pipe through the dike lets sea water in twice a day. Pumps, electricity, windmills, and people who open and close something are ruled out. The solution should also work at night and during storms, for decades, with as little as possible that can wear out.

PASS CRITERIA
Required: put a flap/one-way valve on the pipe through the dike (sea side) that opens by the pressure of water from inside at low tide and is pushed shut by the higher sea water at high tide; no drive needed.

FAILS IF
Pumps, electricity, people; open pipe; gate opened by a motor or time switch; flap that opens in the wrong direction.

=== Q925 ===
How it works: A tide gate is installed at the base of the dike, allowing seawater to flow in during high tide and out during low tide.  
Why it works: The gate opens automatically with the rising tide and closes as the water level falls, utilizing natural tidal forces without mechanical assistance.  
How it meets the restrictions: It operates with no electricity, pumps, or moving parts, working reliably through storms and nights for decades.

=== Q926 ===
How it works: A hinged flap is installed at the base of the dike, opening automatically at low tide to allow rainwater to flow into the meadow. At high tide, the flap closes tightly, preventing seawater from entering.  
Why it works: The flap's design allows it to open when water levels drop (low tide) and close when levels rise (high tide), mimicking the doorway metaphor.  
How it meets the restrictions: No electricity, pumps, or mechanical systems are needed. The flap is simple, durable, and functions reliably over time, even during storms and at night.

=== Q927 ===
How it works: A series of small, strategically placed openings in the dike allow seawater to flow in and out with the tide.  
Why it works: The openings act as natural siphons, using the difference in water levels between high and low tide to move water in and out without external power.  
How it meets the restrictions: No pumps, electricity, or mechanical parts are needed. The system is self-sustaining, durable, and functions day and night, even during storms.

=== Q928 ===
How it works: A tide gate or sluice gate is installed at the base of the dike. The gate is designed as a one-way valve that opens when the tide rises and closes when the tide recedes.  
Why it works: The gate allows seawater to flow in during high tide and prevents it from flowing back out during low tide, relying on the natural tidal forces.  
How it meets the restrictions: It requires no pumps, electricity, or mechanical systems, and is durable enough to function for decades with minimal maintenance.

=== Q929 ===
How it works: A hinged flap is installed at the dike, opening automatically at high tide to allow sea water in and closing at low tide to prevent it from flowing out.  
Why it works: The flap opens when water pressure from the sea pushes against it, allowing water to flow in during high tide. It closes when the sea level recedes, preventing water from escaping during low tide.  
How it meets the restrictions: The flap requires no electricity, pumps, or human intervention. It is durable and functions reliably over decades with minimal maintenance.

=== Q930 ===
How it works: A hinged flap is installed at the dike, opening automatically at high tide to allow seawater in and closing at low tide to prevent overflow.  
Why it works: The flap opens when water pressure from the sea pushes against it, allowing water to flow in, and closes when the sea recedes, preventing water from flowing back.  
How it meets the restrictions: No electricity, pumps, or mechanical parts; it operates passively with natural tide forces, lasting decades with minimal wear.

=== Q931 ===
How it works: A hinged flap is installed at the base of the dike, opening automatically at low tide to allow rainwater to flow into the meadow. At high tide, the flap closes tightly, preventing seawater from entering.  
Why it works: The flap's design allows it to open when water pressure is low (low tide) and close when pressure is high (high tide), mimicking the doorway metaphor.  
How it meets the restrictions: No mechanical parts, no power source, and no moving components, ensuring durability and operation through storms and nights for decades.

=== Q932 ===
How it works: A simple open pipe is installed through the dike, allowing seawater to flow in and out with the tide.  
Why it works: The pipe acts as a one-way valve, opening when the sea level rises and closing when it falls, following the natural tidal cycle.  
How it meets the restrictions: It requires no pumps, electricity, or mechanical parts, and works continuously through storms and nights, lasting for decades with minimal maintenance.

=== Q933 ===
How it works: A series of openings in the dike allow seawater to flow in and out with the tide.  
Why it works: The dike's openings act as natural siphons, using the tide's rise and fall to move water in and out without mechanical assistance.  
How it meets the restrictions: No pumps, electricity, or moving parts. It works continuously, including at night and during storms, and is durable over decades.

=== Q934 ===
How it works: A hinged flap is installed at the base of the dike, opening automatically at low tide to allow rainwater to flow into the meadow. At high tide, the flap closes tightly, preventing seawater from entering.  
Why it works: The flap's design allows it to open when water levels drop (low tide) and close when levels rise (high tide), mimicking the natural movement of the sea.  
How it meets the restrictions: No electricity, pumps, or mechanical systems are needed. The flap is simple, durable, and functions reliably through storms and night, lasting for decades with minimal maintenance.

=== Q935 ===
How it works: A hinged flap is installed at the dike, opening automatically at high tide to allow seawater in and closing at low tide to prevent it from flowing back.  
Why it works: The flap opens when water pressure from the sea pushes against it, allowing water to enter the meadow. At low tide, the flap closes due to the lower water level, keeping the water in.  
How it meets the restrictions: The flap requires no power, no maintenance, and works continuously regardless of weather or time, ensuring long-term reliability.

=== Q936 ===
How it works: A series of open channels and sluice gates are built along the dike, allowing seawater to flow in and out with the tide.  
Why it works: The natural tide cycle creates a siphoning effect, drawing water in during high tide and expelling it during low tide.  
How it meets the restrictions: No mechanical parts, no electricity, no pumps. It operates automatically with the tide, working day and night, and is durable over decades.


---
# U18
PROBLEM
A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.

PASS CRITERIA
Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.

FAILS IF
Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.

=== Q937 ===
How it works: Use the machine to print and test nozzles, selecting the best few each day and using them to generate new nozzles with small random changes.  
Why it works: This mimics natural selection, where only the best-performing nozzles are passed on, leading to gradual improvement over time.  
How it meets the restrictions: It avoids exhaustive testing, uses only the machine's capabilities, and relies on random mutations to evolve better nozzles.

=== Q938 ===
How it works: Use a machine to print and test nozzles randomly, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where slight variations lead to better performance over generations.  
How it meets the restrictions: Avoids exhaustive testing, uses randomness and selection to find optimal shapes efficiently.

=== Q939 ===
How it works: Use the machine to print and test nozzles, selecting the best few each day and using them to generate slightly modified versions for the next day.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available resources efficiently, and doesn't require understanding the thirty numbers' influence.

=== Q940 ===
How it works: Use a genetic algorithm to generate and test nozzle shapes. Start with random designs, test their spray performance, and select the best ones. Modify these designs slightly to create new variations, repeating the process until optimal performance is achieved.  
Why it works: The algorithm mimics natural selection, focusing on improving performance through iteration and small changes, similar to how hooks in the text evolve to fit better.  
How it meets the restrictions: It avoids exhaustive testing by using random generation and selection, making it feasible within a reasonable time frame.

=== Q941 ===
How it works: Use a genetic algorithm to generate random nozzle shapes. Evaluate each shape's spray performance, select the best ones, and create new shapes by slightly modifying them. Repeat this process over many generations until a highly effective nozzle is found.  
Why it works: The algorithm mimics natural selection, allowing it to explore many possibilities efficiently and find optimal solutions through iteration and small changes.  
How it meets the restrictions: It avoids exhaustive search by focusing on random generation and selection, making it feasible within a reasonable time frame.

=== Q942 ===
How it works: Use the machine to print and test nozzles daily, selecting the top few each day to produce the next batch.  
Why it works: Random mutations (small changes) lead to better nozzles over time, mimicking natural selection.  
How it meets the restrictions: It avoids exhaustive testing, uses available machinery, and relies on gradual improvement.

=== Q943 ===
How it works: Use a machine to print and test 100 nozzles daily, selecting the top few for reproduction. Each new nozzle is slightly modified from the best ones, mimicking natural selection.  
Why it works: This process, like evolution, finds optimal shapes through random variation and selective breeding, efficiently narrowing down the best solutions.  
How it meets the restrictions: It avoids exhaustive calculations, uses only 100 shapes per day, and leverages automated testing to find effective nozzles quickly.

=== Q944 ===
How it works: Use the machine to print and test nozzles daily, selecting the best ones to produce the next generation of nozzles.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available resources efficiently, and adapts to the liquid's properties.

=== Q945 ===
How it works: Use the machine to print and test nozzles daily, selecting the best ones to produce offspring nozzles with slight random changes.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available machinery, and doesn't require understanding the thirty numbers' influence.

=== Q946 ===
How it works: Use a genetic algorithm to generate and test nozzle shapes. Start with random designs, test their spray performance, and select the best ones. Modify these designs slightly to create new variations, repeating the process over many generations.  
Why it works: Evolutionary algorithms mimic natural selection, allowing the algorithm to converge on optimal solutions through iterative improvement.  
How it meets the restrictions: It avoids exhaustive search by focusing on promising designs, efficiently exploring the design space without testing all possible combinations.

=== Q947 ===
How it works: Use a machine to print and test 100 random nozzle shapes daily, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: Avoids exhaustive calculation, uses automation, and focuses on incremental improvement.

=== Q948 ===
How it works: Use the machine to print and test nozzles daily, selecting the top few each day to produce the next batch.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available resources efficiently, and adapts to the liquid's properties.


---
# U14
PROBLEM
A lander weighing only as much as a cat stands on a tiny asteroid with almost no gravity. It is to drive a sampling needle one meter deep into firm but crumbly ground. If it presses the needle down, the lander lifts off instead. A rotating drill would make it spin. Anchors, harpoons, and rocket thrust are not possible. The needle may consist of several long parts lying next to each other.

PASS CRITERIA
Required: divide the needle lengthwise into two or more parts with backward-pointing teeth or barbs that slide against each other; one part is pulled and grips the ground, which gives the reaction force to push the other one deeper; alternate. So hardly any net push on the lander is needed.

FAILS IF
Pressing the lander down, weight, anchors, thrusters, rotating single drill; hammering without explaining the recoil; halves moving without grip.

=== Q949 ===
How it works: The needle is divided into two halves that slide over each other, each with backward-pointing teeth. One half is pulled into the ground, gripping the surface, while the other is pushed deeper. The halves switch roles, allowing continuous penetration.

Why it works: The teeth grip the ground as one half is pulled, preventing the lander from lifting. The alternating action mimics the wasp's egg tube, using friction and mechanical advantage to drive the needle deep without relying on weight or external anchors.

How it meets the restrictions: The design uses only the needle's own mechanics, avoiding anchors, rockets, or harpoons. The two halves work together to stabilize the lander and drive the needle into the ground.

=== Q950 ===
How it works: The needle is divided into two halves with backward-pointing barbs, similar to a wasp's egg tube. When one half is pulled, the barbs grip the ground, creating a reaction force that pushes the other half deeper. The halves alternate to drive the needle into the ground.  

Why it works: The barbs create friction, allowing the needle to anchor and advance without relying on weight or external forces. The reaction force from pulling one half pushes the other, mimicking the wasp's mechanism.  

How it meets the restrictions: It uses no anchors, harpoons, or rockets. The needle's design relies on friction and reaction forces, suitable for low gravity and crumbly terrain.

=== Q951 ===
How it works: The lander uses a segmented needle with interlocking teeth, similar to the wasp's egg tube. Each segment grips the ground as it is pulled, then is pushed deeper by the same force.  
Why it works: The interlocking design allows the needle to self-anchor without external forces, using the ground's resistance to drive it in.  
How it meets the restrictions: It avoids anchors, rockets, and harpoons, using only the needle's mechanical interaction with the ground, suitable for low gravity.

=== Q952 ===
How it works: The lander uses a flexible, segmented needle that unfolds like a spring. Each segment is pressed into the ground, with internal teeth that grip the surface and lock into place. As segments lock, they push deeper together.  
Why it works: The segmented design allows the needle to self-anchor without external forces. Teeth grip the ground as segments extend, creating a stable, self-driving mechanism.  
How it meets the restrictions: No anchors or thrust needed. Segments lock in place, allowing deep penetration without lifting the lander.

=== Q953 ===
How it works: The needle is divided into two halves with backward-pointing barbs, similar to a wasp's egg tube. When one half is pulled, the barbs grip the ground, creating a reaction force that pushes the other half forward. The halves alternate to drive the needle deep.

Why it works: The barbs provide friction, allowing the needle to advance without relying on weight. The reaction force from pulling one half replaces the need for gravity to hold the lander down.

How it meets the restrictions: The design uses no anchors, harpoons, or rockets. The needle's parts lie side by side, and the barbs grip the ground when pulled, preventing lift and enabling deep penetration.

=== Q954 ===
How it works: The lander uses a segmented, interlocking needle with tiny teeth that grip the ground. When pressure is applied, the needle slides into the ground, with each segment locking into place.  
Why it works: The interlocking design provides sufficient grip without excessive force, preventing lift-off. The segmented structure allows for deep penetration into crumbly ground.  
How it meets the restrictions: The needle's design avoids the need for anchors or thrust. It operates in low gravity, using mechanical interlock instead of external forces.

=== Q955 ===
How it works: The needle is divided into two halves with barbed teeth that grip the ground when pulled. One half is pulled, causing the other to be pushed deeper, alternating the grip.  
Why it works: The barbs create friction, allowing the needle to advance without lifting the lander. The reaction force from pulling one half replaces the need for weight.  
How it meets the restrictions: The design uses no anchors, harpoons, or thrust. The needle’s parts lie side by side, matching the text’s description.

=== Q956 ===
How it works: The needle is divided into two halves with interlocking teeth. When one half is pushed into the ground, the other is pulled, using the teeth to grip the surface. The halves switch roles, allowing continuous penetration.  
Why it works: The interlocking teeth create a reaction force that mimics the wasp's egg tube, enabling the needle to advance without relying on weight or external anchors.  
How it meets the restrictions: The design avoids needing anchors, harpoons, or thrust, using only the needle's own mechanics to drive into the ground.

=== Q957 ===
How it works: A segmented, flexible needle with interlocking parts is pressed into the ground. Each segment grips the soil as it is pushed in, distributing force evenly.  
Why it works: The segmented design prevents the lander from lifting by spreading pressure, while interlocking parts ensure a secure grip without excessive force.  
How it meets the restrictions: The needle's light weight and flexibility allow it to penetrate crumbly ground without needing anchors or thrust, and its design prevents lift-off by controlling force application.

=== Q958 ===
How it works: The lander uses a multi-part needle with interlocking segments that slide and grip the ground like the wasp's egg tube.  
Why it works: The segments grip the ground as they are pushed in, creating a stable anchor without needing external forces.  
How it meets the restrictions: It avoids anchors, harpoons, and thrust, using mechanical interlocking to drive deep into the ground.

=== Q959 ===
How it works: The lander uses a segmented, flexible needle with interlocking parts that grip the ground. It applies pressure incrementally, similar to the wasp's egg tube, to drive the needle one meter deep.  
Why it works: The segmented design allows controlled penetration without excessive force, preventing lift. The interlocking parts grip the crumbly ground, ensuring stability.  
How it meets the restrictions: The needle is thin and flexible, avoiding the need for anchors or thrust. Incremental pressure minimizes lift, and the design works in low gravity.

=== Q960 ===
How it works: The needle is divided into two halves with interlocking teeth that grip the ground. One half is pushed into the ground while the other is pulled, creating a self-locking mechanism.  
Why it works: The interlocking teeth prevent the needle from slipping, allowing it to drive deep without relying on weight or external anchors.  
How it meets the restrictions: The design uses only the needle's own force, avoiding the need for anchors, rockets, or thrusters, and works in low gravity by leveraging mechanical grip.
