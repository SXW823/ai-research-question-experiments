

---
# 题 C02
**Problem** Two transport robots serve a narrow gallery from opposite ends and often meet in the middle. One of them must then reverse all the way, which costs much time. They should take strict turns: whoever reversed last time must not reverse this time. They have no radio, cannot recognize or remember earlier meetings since their memory is erased at every loading stop, and there is no counter or sign in the gallery. When they stand face to face, their grippers can touch.

**Pass requires** Use one physical object (token) for the pair: whoever carries it has the right of way and hands it to the other, who reverses; so the turns alternate without memory. (Or the equivalent reversed rule, with consistent hand-over.)

**Fails if** Relies on memory, radio, counters, fixed priority or random choice; an object that is not handed over so that turns do not alternate.

**Target mechanism, for reference** Use one physical object 

## R1-001
How it works: Robots use tactile sensors to detect when they touch. Upon contact, they send a signal to a central controller via a wired network. The controller assigns a "turn" to each robot, ensuring the one that reversed last does not reverse again.  
Why it works: The tactile contact provides a reliable, physical signal without needing memory or radio communication. The central controller enforces turn rules based on the last reversal.  
How it meets the restrictions: No radio or memory is used. The system relies on physical contact and a central controller, which is feasible with wired communication and no external memory.

## R1-002
How it works: Robots use tactile sensors to detect when they touch. Upon contact, they both reverse immediately.  
Why it works: Reversing after a meeting ensures no repeated reversals. Touch detection avoids reliance on memory or communication.  
How it meets the restrictions: No radio, no memory retention, no external signs. Tactile feedback works without external aids.

## R1-003
How it works: Robots use tactile sensors to detect when they meet. On meeting, they both reverse once. The robot that reversed last time leaves a temporary marker (e.g., a small magnet) on the wall.  
Why it works: The marker ensures the next robot knows which one reversed last, enforcing strict turns. Reversing is only done when meeting, avoiding unnecessary stops.  
How it meets the restrictions: No radio or memory retention. Markers are temporary and erased after use. Robots rely on physical contact and simple markers, fitting the no-communication and no-records constraints.

## R1-004
How it works: Robots use tactile sensors to detect when they touch. On contact, they immediately reverse direction and signal the other robot via a pre-set sequence of movements.  
Why it works: Tactile contact ensures they only reverse when meeting, and the pre-set sequence prevents repeated reversals.  
How it meets the restrictions: No radio or memory; tactile contact and pre-set movements ensure no recognition of past meetings or need for counters.

## R1-005
How it works: Robots use tactile sensors to detect when they touch. Upon contact, they both reverse immediately.  
Why it works: Reversing after a meeting ensures no repeated reversals. Touch detection avoids reliance on memory or communication.  
How it meets the restrictions: No radio, no memory retention, no external counters. Tactile interaction works without external signs or recognition.

## R1-006
How it works: Robots use tactile sensors to detect when they touch. Upon contact, they exchange a unique magnetic tag to record who reversed last.  
Why it works: The tag ensures only the last reverser skips turning, preventing conflicts. Touch detection works without radio or memory.  
How it meets the restrictions: No radio, no memory retention, no counters. Tags are reset at loading stops, complying with all constraints.

## R1-007
How it works: Robots use tactile sensors to detect when they meet. On meeting, they both turn left (or right) and proceed without reversing.  
Why it works: Turning instead of reversing avoids the time-consuming reversal. The decision to turn is based on immediate contact, not memory.  
How it meets the restrictions: No radio, memory, or counter is used. Tactile interaction ensures no prior meetings are remembered, adhering to the constraints.

## R1-008
How it works: Robots use tactile sensors to detect when they touch. On contact, they both reverse immediately.  
Why it works: Touch triggers an immediate reversal, ensuring no two robots reverse consecutively.  
How it meets the restrictions: No radio, memory, or counter needed. Reversals are triggered by physical contact, meeting all constraints.

## R1-009
How it works: Robots use tactile sensors to detect when they meet. On meeting, the robot that reversed last time turns right, while the other turns left, ensuring no consecutive reversals.  
Why it works: Tactile detection ensures they recognize meetings without memory, and turning directions prevent consecutive reversals.  
How it meets the restrictions: No radio, memory, or signs are used. Tactile interaction and simple logic comply with all constraints.


---
# 题 C07
**Problem** A robot arm must pick up single parts from a table: screws, eggs, glass bulbs, bent brackets. No two parts have the same shape, some break easily, and there are no cameras or force sensors. The gripper may contain no joints, fingers or shape-dependent programs. Suction cups fail, because many parts are rough or full of holes. The arm can only move up and down over the part, and at its end a single air pump can be switched on or off.

**Pass requires** A flexible airtight bag filled with grains is pressed onto the part, molds around it, then the pump evacuates the air so the grains lock and hold it; letting air in releases it.

**Fails if** Direct suction on the part, fingers, inflatable bag only without locking grains, or cameras/sensors.

**Target mechanism, for reference** A flexible airtight bag filled with grains is pressed onto the part, molds around it, then the pump evacuates the air so the grains lock and hold it

## R1-010
How it works: Use a magnetic field to attract and lift parts with metallic properties.  
Why it works: Magnets can pick up metal parts without physical contact, avoiding damage.  
How it meets the restrictions: No joints or sensors, uses only an air pump for movement, and magnets work on metal parts.

## R1-011
How it works: Use a soft, compliant gripper with embedded sensors to detect part weight and texture.  
Why it works: The gripper adapts to part shape, preventing damage. Weight and texture data guide contact force.  
How it meets the restrictions: No joints or sensors beyond embedded ones. Suction fails, but compliance avoids breakage. Air pump controls gripper pressure.

## R1-012
How it works: The robot uses a soft, compliant gripper with tactile sensors to detect part shape and texture. It moves vertically to grasp parts by adjusting grip pressure.  
Why it works: The gripper's compliance and tactile feedback allow it to handle fragile items without breaking, while vertical movement avoids complex joint mechanisms.  
How it meets the restrictions: No cameras or force sensors are needed; tactile sensors suffice. The gripper has no joints, and the air pump controls suction, avoiding failure on rough surfaces.

## R1-013
How it works: The robot uses a soft, compliant gripper with multiple flexible fingers that can adapt to the shape of each part. It moves vertically over the part and uses air pressure to gently lift and place items.

Why it works: The compliant gripper can handle irregular shapes without damaging them. The vertical movement avoids using complex sensors, and the air pump controls the grip strength, preventing damage to fragile items.

How it meets the restrictions: No cameras or force sensors are needed. The gripper has no joints or shape-dependent programs. Suction cups are avoided, and the air pump is the only active component.

## R1-014
How it works: The robot uses a soft, flexible gripper with embedded sensors to detect part shape and texture. It moves vertically to touch and grasp parts without applying force.  
Why it works: The soft gripper adapts to different shapes, and embedded sensors identify fragile items. Vertical movement avoids breaking delicate parts.  
How it meets the restrictions: No joints or sensors beyond the air pump. Soft gripper handles rough surfaces and fragile items. Vertical movement avoids suction failure.

## R1-015
How it works: Use a flexible, hollow silicone sleeve filled with fine sand. The arm presses the sleeve against the part, forcing sand to flow around the object. When the part is secured, the sleeve is tightened to hold it in place.  
Why it works: The sand conforms to the part's shape, providing a secure grip without damaging delicate items. The sleeve's flexibility allows it to adapt to various shapes.  
How it meets the restrictions: No joints or sensors, uses air pump to adjust pressure, and sand provides a non-destructive, shape-adaptive grip.

## R1-016
How it works: Use a flexible, hollow silicone sleeve filled with fine sand to grip parts. The sleeve is sealed at the top, and sand flows into the hollow when the part is placed inside. The sand settles around the part, creating a firm hold. The air pump adjusts pressure to control the sand flow.

Why it works: Sand adapts to the part's shape, providing a secure grip without breaking delicate items. The sleeve's flexibility allows it to conform to various shapes, and the sand's flow ensures a stable hold.

How it meets the restrictions: No joints or sensors, uses air pump only, works with rough or porous surfaces, and avoids damage to fragile items.

## R1-017
How it works: Use a flexible, hollow silicone sleeve filled with fine sand to grip parts. Sand flows around the part, conforming to its shape. An air pump adjusts pressure to hold the part securely.

Why it works: The sand adapts to the part's unique shape, providing a firm grip without damage. Pressure control ensures stability without breaking delicate items.

How it meets the restrictions: No joints or sensors, uses air pump only, works with rough or irregular surfaces, and allows vertical movement. Sand provides a non-destructive, shape-adaptive grip.

## R1-018
How it works: Use weighted magnets to attract ferromagnetic parts like screws. Non-ferromagnetic items are handled by touch, using a soft, non-slip pad to grip them.  
Why it works: Magnets reliably pick up metal parts, while the pad provides gentle contact for fragile or non-metal items.  
How it meets the restrictions: No sensors or joints, uses only air pump for movement, and avoids breaking parts with non-slip contact.


---
# 题 C03
**Problem** A steel hook in a remote mine carries changing loads that nobody records. After an unknown number of load cycles it will crack without warning. A visitor comes once a year and may only look at it. The visitor should be able to tell roughly how much of the hook's life is used up, for example a quarter, half or three quarters. No electronics, power, load recording or test equipment are available at the mine. Small extra parts may be attached to the hook and may be tested in a laboratory beforehand.

**Pass requires** Attach several small strips/links that undergo the same loading and are graded so they crack one after another, all before the hook (e.g. at 25, 50, 75 percent of its life); the number broken shows life used.

**Fails if** Only one warning part or simple visual inspection; electronics or load recording; parts that do not share the loading.

**Target mechanism, for reference** Attach several small strips/links that undergo the same loading and are graded so they crack one after another, all before the hook 

## R1-019
How it works: Use five thin wires tied to the hook. Each wire is tested in a lab to determine its failure load. The visitor compares the load the hook can still handle with the known failure loads of the wires.  
Why it works: The hook's remaining life is estimated by the proportion of the wires that have failed, as each wire represents a potential failure point.  
How it meets the restrictions: No electronics or testing during use. Wires are pre-tested in a lab, and the visitor only observes, not alters the hook.

## R1-020
How it works: Attach small weights to the hook and mark their positions. Compare the current position to the original.  
Why it works: The hook's deformation under load indicates usage. More deformation means more life used.  
How it meets the restrictions: No electronics or testing equipment needed. Weights and marks are simple, safe, and reusable.

## R1-021
How it works: Use five thin wires tied to the hook. Each wire is tested in a lab to determine its failure load. The visitor compares the load the hook can still handle with the pre-determined failure loads.  
Why it works: The hook's remaining life is estimated by the load it can still support, which correlates with the number of cycles it has endured.  
How it meets the restrictions: No electronics or testing equipment are needed; wires are tested beforehand, and the visitor only observes.

## R1-022
How it works: Use five thin wires tied to the hook. Each wire is tested in a lab to determine its failure load. The visitor compares the remaining strength of the hook to the tested wires to estimate the hook's usage.  
Why it works: The hook's remaining strength indicates how much of its life has been used. Wires with known failure points provide a reference for estimating the hook's condition.  
How it meets the restrictions: No electronics or testing equipment are needed. Wires are pre-tested, and the visitor only observes, adhering to the mine's rules.

## R1-023
How it works: Attach a small, known-weight weight to the hook and mark the point where it bends slightly. The visitor measures the bend's depth and compares it to the pre-tested bending limit.  
Why it works: The hook's bending deformation correlates with the number of load cycles. Pre-tested limits allow estimation of remaining life based on observed deformation.  
How it meets the restrictions: No electronics or test equipment needed. Small parts are tested beforehand, and the visitor only observes.

## R1-024
How it works: Attach a small, pre-tested steel tag to the hook. The tag is designed to crack at a known number of load cycles. As the hook undergoes cycles, the tag will crack when the hook is near its failure point.  
Why it works: The tag's known failure point allows the visitor to estimate the hook's remaining life based on the tag's condition.  
How it meets the restrictions: No electronics or testing equipment are needed. The tag is pre-tested, and the visitor can assess it visually.

## R1-025
How it works: Attach small weights to the hook and mark their positions. Compare the current position to the original.  
Why it works: The hook's deformation under load indicates usage. More deformation means more life used.  
How it meets the restrictions: No electronics or testing equipment needed. Weights and marks are simple, safe, and reversible.

## R1-026
How it works: Attach a small, tested metal tag to the hook. The tag is designed to deform plastically under load. As the hook undergoes cycles, the tag deforms until it fails, indicating the hook's remaining life.

Why it works: The tag's deformation is proportional to the hook's load history. Deformation indicates stress levels, helping estimate remaining life based on known material behavior.

How it meets the restrictions: No electronics or testing equipment needed. The tag is pre-tested in a lab, and the visitor can visually assess deformation to estimate life fraction.

## R1-027
How it works: Attach a small, tested pin to the hook. The pin is designed to yield under load. When the hook is loaded, the pin will deform or break if the load exceeds a certain threshold.  
Why it works: The pin's deformation or breakage indicates the hook has exceeded its safe load capacity, providing a visual indication of stress levels.  
How it meets the restrictions: No electronics or testing equipment are needed. The pin is pre-tested in a lab, allowing the visitor to estimate the hook's remaining life based on the pin's condition.


---
# 题 C05
**Problem** One robot at a river knows the current water level, which changes all the time. Eighty others move around at random and exchange data only when two happen to meet. Each should hold a fairly recent level. At present old values keep circulating, since nobody can tell which of two values is newer. If the river robot fails, all should notice after a while that they know nothing. Robots have no common clock and do not know the time; each can only count its own program cycles. Robots cannot tell who the other one is.

**Pass requires** Required: (1) each value carries a freshness number and the river robot always gives the maximum; (2) the holder's own number also falls while it is carried (per program cycle, distance or meeting); (3) on meeting, the value with the higher number is adopted; (4) at zero, or below a limit, it is discarded. An age counter that rises instead of falling is equivalent.

**Fails if** Time stamps from a common clock, averaging values, majority vote, identification of robots; numbers that fall only when passing on; no way for old values to expire.

**Target mechanism, for reference** Required: 

## R1-028
How it works: Robots use a token-passing system where each robot holds a water level value and a count of how long it has been since the last update. When two robots meet, they compare their counts and keep the higher one.  
Why it works: The system ensures only the most recent value is retained, as higher counts indicate newer data.  
How it meets the restrictions: No external clock or identity is needed. Robots only exchange data when meeting, and old values naturally fade as newer ones dominate.

## R1-029
How it works: Robots use a consensus algorithm where each robot periodically broadcasts its water level. When two robots meet, they compare timestamps based on their own cycle counts to determine which value is newer.  
Why it works: Timestamps ensure accurate determination of newer values, allowing robots to update their data correctly even with random meetings.  
How it meets the restrictions: No external clock or identity is required; each robot independently tracks its own cycles for timestamping.

## R1-030
How it works: Robots use a decentralized ledger to track water level updates, with each robot maintaining a timestamp based on its own cycle count. When robots meet, they compare timestamps and adopt the newer value.  
Why it works: The system ensures only the most recent data is retained by comparing timestamps, eliminating the need for a central authority or common clock.  
How it meets the restrictions: Robots only exchange data when meeting, use self-counted cycles for timestamps, and do not require external time sources or identities.

## R1-031
How it works: Robots use a decentralized ledger to track water level updates, with each robot maintaining a count of how many times it has shared data. When two robots meet, they compare their counts and adopt the higher one, ensuring newer data is prioritized.  
Why it works: The system mimics the bead-string tradition, where higher counts (representing newer data) are trusted, preventing old values from persisting.  
How it meets the restrictions: No external clock or identity is required. Robots only need to count their own cycles and compare counts when meeting, adhering to the problem constraints.

## R1-032
How it works: Robots use a consensus algorithm where each robot periodically broadcasts its current water level. When two robots meet, they compare and update their data to the latest value.  
Why it works: The algorithm ensures that the most recent value propagates through the network, as robots continuously share and verify data.  
How it meets the restrictions: No external clock is needed; robots only use their own cycle counts and pairwise interactions to maintain accurate, up-to-date information.

## R1-033
How it works: Robots use a consensus algorithm where each robot periodically broadcasts its water level. When two robots meet, they compare timestamps based on their own cycle counts to determine which value is newer.  
Why it works: Timestamps ensure accurate comparison of data ages, allowing robots to discard outdated information and maintain up-to-date water levels.  
How it meets the restrictions: No external clock is needed; each robot independently tracks its own cycles for timestamping, and no identity is required for data exchange.

## R1-034
How it works: Robots use a consensus algorithm where each robot periodically broadcasts its current water level. When two robots meet, they compare timestamps based on their own cycle counts to determine which value is newer.  
Why it works: The timestamp ensures accurate comparison of newness without a global clock, allowing robots to resolve conflicts and maintain up-to-date data.  
How it meets the restrictions: No external clock is needed, and robots only use their own cycle counts, adhering to the constraints of no common clock and no identity tracking.

## R1-035
How it works: Robots use a consensus algorithm where each robot periodically broadcasts its current water level. When two robots meet, they exchange data and update their value if the other's is newer (based on their own cycle count).  
Why it works: The algorithm ensures that the most recent value propagates through the network, as each robot validates and updates based on its own cycle count, resolving conflicts.  
How it meets the restrictions: No external clock is needed; robots rely on their own cycle counts and pairwise meetings to determine newness, adhering to the constraints.

## R1-036
How it works: Robots use a consensus algorithm where each robot shares its water level with neighbors upon meeting. Newer values propagate faster due to higher priority in data exchange.  
Why it works: The algorithm ensures that the most recent value dominates as it is shared more frequently, allowing the network to discard outdated data.  
How it meets the restrictions: No external clock or identity is required. Data exchange happens only when robots meet, and each robot independently tracks its own cycles.


---
# 题 C06
**Problem** Seventy floating robots stand side by side across a bay and hold up a barrier. Five spare robots wait at the eastern end. If a robot fails and drifts away, its place must be filled within a minute. A spare would need twenty minutes to reach the far end. There is no radio and no leader, nobody knows its number in the row, and each robot can only sense whether there is a robot directly to its left and right. All robots know that the spares wait in the east, and at the western end the sensor detects the shore like a neighbor. No robot may stay out of its place for longer than some seconds.

**Pass requires** The robot next to the gap on the side of the spares (east) moves one place into the gap, leaving a new gap which its eastern neighbor fills, and so on; the gap travels to the eastern end where a spare enters.

**Fails if** Spare travels to the gap; radio, leader or numbers; all robots only spread out permanently without the spare entering; both neighbors move in.

**Target mechanism, for reference** The robot next to the gap on the side of the spares 

## R1-037
How it works: Robots use a wave-like movement, with each robot stepping right if the next position is empty. When a robot fails, the hole moves left, and the next robot steps in. Spares at the east fill the hole as it approaches.

Why it works: The wave pattern ensures efficient hole propagation and quick filling. Spares are always ready to fill the hole when it reaches the east.

How it meets the restrictions: No radio or leader needed; robots only sense neighbors. Spares are at the east, and the hole moves left, ensuring no robot stays out of place for long.

## R1-038
How it works: Robots use a decentralized consensus algorithm where each robot shares its position and status with neighbors. If a robot fails, it triggers a local repair protocol, sending a signal to the nearest spare robot in the east. The spare moves to the failure site and replaces the robot.

Why it works: The algorithm ensures rapid repair through local communication and redundancy. Spares are always ready, and the system self-heals without centralized control.

How it meets the restrictions: No radio or leader is needed; robots only communicate with neighbors. Spares are always at the east, and repairs happen within the time limit. Each robot stays in place only briefly, adhering to the time constraint.

## R1-039
How it works: Robots at the western end send signals to the next robot to the right, creating a wave that moves east. When a robot fails, the wave stops, and the next robot detects the gap and triggers a spare to move left.  
Why it works: The wave ensures failure is quickly detected and propagated, allowing spares to replace failed robots efficiently.  
How it meets the restrictions: No radio or leader is needed; robots only sense neighbors. Spares move left to fill gaps, adhering to time constraints.

## R1-040
How it works: Robots use a left-right shift protocol. When a robot fails, it signals the next robot to the right to shift left, creating a wave effect. The spare at the east end is called when needed.

Why it works: The wave shifts the failure to the left, ensuring no robot stays out of place. Spares are only used when necessary, and the system self-corrects without centralized control.

How it meets the restrictions: No radio or leader is needed. Robots only sense neighbors. Spares are used efficiently, and the system ensures no robot remains displaced for long.

## R1-041
How it works: Robots at the western end move right, filling gaps as they go. When a robot fails, the next one moves left to fill the gap, triggering a chain reaction that shifts robots rightward. Spares are sent eastward to replace the shifted robots.  
Why it works: The shifting mechanism ensures gaps are filled immediately, and the chain reaction moves robots rightward, allowing spares to replace them efficiently.  
How it meets the restrictions: Robots only sense neighbors, no communication needed. Spares are sent eastward, and the system operates without a leader or radio.

## R1-042
How it works: Robots at the western end move right, filling gaps as they go. When a robot fails, the next one moves left to fill the gap, triggering a chain reaction that pushes the spare robot from the east to the gap.  
Why it works: The chain reaction ensures gaps are filled quickly, and spares are sent to the farthest needed position.  
How it meets the restrictions: Robots only sense neighbors, no radio or leader, and spares are used efficiently without exceeding time limits.

## R1-043
How it works: Robots use a wave-like movement, where each robot steps right if the next position is empty, creating a wave that moves the "hole" toward the east. When a robot fails, the wave fills the gap quickly.

Why it works: The wave mechanism ensures gaps are filled efficiently without needing communication. Spares at the east can replace failed robots as the wave approaches, ensuring timely replacement.

How it meets the restrictions: No communication or leadership is needed. Robots only sense neighbors, and the wave ensures no robot stays out of place for long. Spares are always available at the east end.

## R1-044
How it works: Robots use a decentralized consensus algorithm where each robot checks neighbors to detect failures and propagate repair signals eastward. Spares are dispatched once a failure is confirmed.

Why it works: The algorithm ensures failures are quickly identified and repaired, with spares moving eastward to replace failures, minimizing downtime.

How it meets the restrictions: No central control or communication needed; robots only sense immediate neighbors. Spares are used only when necessary, and repairs happen within the time limit.

## R1-045
How it works: Robots use a decentralized protocol where each robot detects neighbors and passes a signal eastward. When a failure is detected, the signal triggers the nearest spare to move west.  
Why it works: The signal propagates quickly, ensuring the first spare reaches the failure site in under 20 minutes, replacing the failed robot before it drifts.  
How it meets the restrictions: No radio or leader is needed; robots only sense immediate neighbors. Spares are always at the east, and no robot stays out of place longer than required.


---
# 题 C08
**Problem** Twenty modules of a satellite share one data line to the main computer. Every message carries a priority from 1 to 10, set by the module itself. Since each design team wants its module to be served quickly, all modules now send everything with priority 10, and truly urgent messages are delayed. The main computer cannot judge the content. The teams cannot be ordered to be honest, but they will adapt to whatever rules the chip applies. Only the rules in the line's own access chip may be changed.

**Pass requires** The access chip gives each module a limited budget of high-priority use that is spent by high-priority messages and refills over time; when it is spent, messages go at low priority, so modules save it for real urgency. Graded cost is optional. Rescaling priorities by each module's own past use (always 10 counts as nothing special) also passes.

**Fails if** Relies on honesty, content checks, central judgment of urgency, or fixed priorities by module only.

**Target mechanism, for reference** The access chip gives each module a limited budget of high-priority use that is spent by high-priority messages and refills over time

## R1-046
How it works: Use a priority queue that assigns a dynamic priority based on the time a message was sent, in addition to the stated priority.  
Why it works: This ensures that even if all modules send priority 10, messages sent earlier are processed first, reducing delays for truly urgent messages.  
How it meets the restrictions: The solution only modifies the access chip's rules, not the teams' behavior, and does not require external control.

## R1-047
How it works: Implement a priority queue with dynamic weighting, where each message's priority is multiplied by a factor based on the module's recent behavior.  
Why it works: Modules that consistently send high-priority messages will have their messages weighted more, encouraging truthful behavior over time.  
How it meets the restrictions: Only the access chip's algorithm is modified, allowing teams to adapt without changing their hardware or external rules.

## R1-048
How it works: Implement a priority queue where each message is tagged with its priority and a timestamp. Messages are served based on the highest priority and most recent timestamp.  
Why it works: This ensures urgent messages (high priority) are handled first, and if priorities are equal, the most recent message is processed first, reducing delays.  
How it meets the restrictions: Only the access chip's priority queue is modified, adhering to the rule that only the line's own access chip may be changed.

## R1-049
How it works: Implement a priority queue with dynamic weighting, where each message's priority is multiplied by a factor based on the module's recent behavior.  
Why it works: Modules that send high-priority messages consistently receive higher weights, encouraging truthful behavior over time.  
How it meets the restrictions: Only the access chip's algorithm is modified, not the modules' behavior or communication.

## R1-050
How it works: Use a priority queue with weighted priorities, where each message's priority is multiplied by a factor based on its arrival time.  
Why it works: Messages with higher priority get higher weight, ensuring urgent messages are processed faster even if they have lower numerical priority.  
How it meets the restrictions: Only the access chip's rules are modified, allowing teams to adjust weights without changing module behavior.

## R1-051
How it works: Assign each module a unique identifier and use a priority queue that considers both message priority and identifier. Higher priority messages are served first, and within the same priority, the unique identifier determines the order.  
Why it works: This ensures that truly urgent messages (high priority) are handled first, while preventing all modules from flooding the system with priority 10. The unique identifier prevents any single module from monopolizing the line.  
How it meets the restrictions: The solution is implemented in the access chip, adhering to the rule that only the line's own access chip may be changed. It does not require external enforcement or honesty from the modules.

## R1-052
How it works: Introduce a dynamic priority adjustment mechanism where each message's priority is multiplied by a factor based on the current queue length.  
Why it works: This ensures that even high-priority messages are served faster when the system is busy, reducing delays for truly urgent messages.  
How it meets the restrictions: The adjustment is handled by the access chip, adhering to the rule that only the line's own chip can be modified. No external control or honesty is required.

## R1-053
How it works: Introduce a dynamic priority adjustment mechanism where each message's priority is multiplied by a factor based on the time since the last message with the same priority was processed.  
Why it works: This encourages modules to send urgent messages earlier, as higher priority messages are processed faster, reducing delays for truly urgent data.  
How it meets the restrictions: The adjustment is handled by the access chip, adhering to the rule that only the line's own access chip may be changed. No external control or honesty is required.

## R1-054
How it works: Use a priority queue with dynamic weighting based on message arrival time. Messages with priority 10 are given a time-based decay factor, reducing their priority over time.  
Why it works: Urgent messages (priority 10) are processed first, but their priority decreases as time passes, preventing them from monopolizing the line.  
How it meets the restrictions: Only the access chip's rules are modified, allowing teams to adapt without changing their behavior.


---
# 题 A05
**Problem** Cleaning robots enter a large tank one by one through a pipe. A heavy cover inside can be lifted only if at least about thirty robots push at the same moment. Pushing with fewer damages them. The robots cannot see, count or identify one another and have no radio. Each can release a harmless dye that slowly breaks down in the water, and can measure the dye concentration around it. The water in the tank mixes well.

**Pass requires** Every robot continuously releases dye at a fixed rate; since dye decays, concentration reflects number present; each starts pushing when concentration passes a threshold calibrated to about thirty robots.

**Fails if** Requires counting, radio, identification; robots push on a fixed timer; or no link between concentration and number.

**Target mechanism, for reference** Every robot continuously releases dye at a fixed rate

## R1-055
How it works: Robots release dye that diffuses in the water. When enough robots are present, dye concentration rises. Robots measure concentration and decide to push when it reaches a threshold.

Why it works: Dye concentration acts as a signal, similar to quorum sensing in bacteria. When concentration is high, it indicates many robots are present, triggering synchronized pushing.

How it meets the restrictions: Robots don’t need to see, count, or communicate. Dye is harmless and breaks down, ensuring no damage. Mixing ensures even concentration distribution.

## R1-056
How it works: Robots use dye to signal when they push. When a robot releases dye, it creates a detectable concentration. If multiple robots push at the same time, the dye concentration around them increases, indicating a successful lift.

Why it works: The dye concentration increases when many robots push simultaneously, allowing the cover to be lifted when the concentration reaches a threshold.

How it meets the restrictions: Robots cannot see or communicate, but they can measure dye concentration. Dye is harmless and breaks down over time, ensuring no damage to robots or the tank.

## R1-057
How it works: Robots use the dye to signal when they are ready to push. Each robot releases a small amount of dye, and when the concentration around a robot reaches a threshold, it assumes others are nearby and ready to push. It then pushes, contributing to lifting the cover.

Why it works: The dye concentration indicates collective readiness, allowing robots to coordinate without communication. When enough robots detect the dye signal, they push simultaneously, meeting the 30-robot threshold needed to lift the cover.

How it meets the restrictions: Robots don’t need to see, count, or communicate. Dye is harmless and breaks down, and the mixing water ensures even concentration detection.

## R1-058
How it works: Robots use dye to signal when they push. When a robot releases dye, it creates a detectable concentration. If multiple robots push at the same time, the dye concentration around them increases, indicating a successful lift.

Why it works: The mixing water ensures dye spreads evenly. If at least 30 robots push simultaneously, the dye concentration becomes high enough to be detected by others, confirming the lift.

How it meets the restrictions: Robots don’t need to communicate or count. Dye is harmless and breaks down, allowing repeated use. No external signals or identification needed.

## R1-059
How it works: Robots use dye to signal when they push. When a robot releases dye, it creates a detectable concentration. If multiple robots push at the same time, the dye concentration around them increases, indicating a successful lift.

Why it works: The mixing water ensures dye spreads evenly. If enough robots push simultaneously, the dye concentration becomes high enough to trigger the cover lift mechanism.

How it meets the restrictions: Robots don’t need to communicate or count. Dye is harmless and breaks down, allowing multiple robots to signal without damage.

## R1-060
How it works: Robots release dye, which diffuses in the water. When enough robots are present, dye concentration rises. Robots measure concentration and decide to push when it reaches a threshold.

Why it works: Dye concentration acts as a signal, similar to the quorum sensing in bacteria. When concentration is high, it indicates many robots are present, triggering coordinated action.

How it meets the restrictions: Robots don’t need to see, count, or communicate. Dye is harmless and breaks down, ensuring no damage. Mixing ensures even concentration distribution.

## R1-061
How it works: Robots release dye, which diffuses in the water. When enough robots are present, dye concentration rises. Robots measure concentration and decide to push when it reaches a threshold.

Why it works: Dye concentration acts as a signal, similar to the quorum sensing in bacteria. When concentration is high, it indicates many robots are present, triggering coordinated action.

How it meets the restrictions: Robots don’t need to see, count, or communicate. Dye is harmless and breaks down, ensuring no damage. Mixing ensures even concentration distribution.

## R1-062
How it works: Robots use the dye to signal when they are ready to push. Each robot releases dye at intervals, and when dye concentration around a robot reaches a threshold, it infers others are ready. It then pushes, contributing to the collective force.

Why it works: The dye concentration indicates synchronized action, allowing robots to coordinate without communication. When enough robots detect the signal, they push together, meeting the 30-robot threshold needed to lift the cover.

How it meets the restrictions: Robots don’t need to see, count, or communicate. Dye is harmless and breaks down, and the system works with no external input.

## R1-063
How it works: Robots use the dye to signal when they are ready to push. Each robot releases dye when it detects a concentration above a threshold, indicating others are also ready. When enough robots release dye, they coordinate to push the cover.

Why it works: The dye concentration indicates coordination without direct communication. When thirty robots signal, they collectively apply enough force to lift the cover.

How it meets the restrictions: No communication, no counting, no radio. Dye is harmless and breaks down, allowing safe coordination.


---
# 题 C04
**Problem** A laboratory wants to know which of two metal samples is heavier. The difference is tiny. Only one scale is available, and only one sample fits on it at a time. The scale's reading creeps upward at a steady but unknown rate the whole time, and this creep between two weighings is larger than the difference between the samples. The scale cannot be reset or repaired, there is no reference weight, and each weighing takes exactly one minute.

**Pass requires** Weigh in the symmetric order A, B, B, A at equal spacing and compare the mean A reading with the mean B reading so that steady creep cancels. Any other order passes if the answer states how the linear creep is estimated or cancelled (e.g. A, A, B with the rate taken from the two A readings, or A, B, A with the mean of the A readings).

**Fails if** Simple A then B; plain repetition or averaging without cancelling or estimating the creep; resetting or a reference weight.

**Target mechanism, for reference** Weigh in the symmetric order A, B, B, A at equal spacing and compare the mean A reading with the mean B reading so that steady creep cancels. Any other order passes if the answer states how the linear creep is estimated or cancelled 

## R1-064
How it works: Weigh each sample once, recording the time of each weighing. Use the time difference and the known rate of scale creep to calculate the true weights.  
Why it works: The scale's creep rate is constant, so the difference in readings over time can be used to correct for the creep and determine which sample is heavier.  
How it meets the restrictions: No reference weights or resets are needed. Each weighing takes one minute, and only one sample is weighed at a time.

## R1-065
How it works: Weigh sample A and sample B in sequence, but with a 1-minute interval between each weighing. The scale's creep is consistent, so the difference in readings between the two weighings will be the same regardless of the samples.  
Why it works: The scale's creep is constant, so the difference in readings between the two weighings cancels out the creep, allowing the true difference between the samples to be determined.  
How it meets the restrictions: Only one sample is weighed at a time, no reference weights, and the scale is used as is.

## R1-066
How it works: Weigh the samples twice, once each minute, and record the scale readings. The scale's creep is consistent, so the difference in readings will be twice the difference between the samples.  
Why it works: The scale's creep is larger than the sample difference, so doubling the reading difference isolates the true weight difference.  
How it meets the restrictions: Only one sample is weighed at a time, no reset or reference weights needed, and each weighing takes one minute.

## R1-067
How it works: Weigh the samples at intervals of 30 seconds, recording the scale reading each time. Use the readings to calculate the rate of creep. Compare the adjusted weights to determine which sample is heavier.  
Why it works: The creep rate is constant, so adjusting for it allows accurate comparison despite the scale's drift.  
How it meets the restrictions: No reset or reference weights needed; weighings occur in 30-second intervals, adhering to the one-minute limit.

## R1-068
How it works: Weigh each sample twice, once in each direction. Record the readings. The scale's creep is consistent, so the difference between the two readings for each sample will be the same. Compare the differences to determine which sample is heavier.  
Why it works: The scale's creep affects both weighings equally, so it cancels out when comparing the differences. The tiny difference between the samples will be evident in the differences of the readings.  
How it meets the restrictions: No reset, no reference weight, and each weighing takes one minute. The method uses only the available scale and the two samples.

## R1-069
How it works: Weigh each sample twice, once in each direction. Record the readings. The scale's creep affects both weighings equally, so the difference between the two readings remains consistent. Compare the recorded differences to determine which sample is heavier.  
Why it works: The scale's creep is constant and cancels out when comparing readings in both directions. The difference between the samples is larger than the creep, so the net difference in readings accurately reflects the true weight difference.  
How it meets the restrictions: No reset, no reference weights, and each weighing takes one minute.

## R1-070
How it works: Weigh each sample twice, once after 1 minute and once after 2 minutes.  
Why it works: The scale's creep is consistent, so the difference between the two weighings of each sample remains constant. By comparing the differences between the two weighings, the scale's creep cancels out, allowing the true difference between the samples to be determined.  
How it meets the restrictions: No reset, no reference weights, and each weighing takes exactly one minute.

## R1-071
How it works: Weigh each sample once, recording the scale reading at each minute. The scale's creep rate is consistent, so the difference in readings between the two weighings will be proportional to the time difference. Calculate the creep rate and adjust for it to find the true weight difference.  
Why it works: The consistent creep allows calculating the true weight difference by accounting for the scale's error over time.  
How it meets the restrictions: No reference weights or resets are needed; only the two samples are used, and each weighing takes exactly one minute.

## R1-072
How it works: Weigh each sample once, recording the time of each weighing. Use the time difference to calculate the creep rate. Since the creep rate is constant, the difference in readings can be adjusted for to determine which sample is heavier.  
Why it works: The creep rate is constant, so the time difference between weighings allows calculation of the actual weight difference.  
How it meets the restrictions: No reference weights or resets are needed. Each weighing takes one minute, and only one sample is used at a time.


---
# 题 A04
**Problem** A small crawler must find the source of a gas leak in a dark, empty hall. It has one gas sensor, whose reading is steady but tells nothing about direction. The crawler can drive straight ahead or turn by a random angle that it cannot control or measure. It has no map, compass or position, and it can remember only the reading of a few seconds ago. The concentration rises smoothly toward the leak.

**Pass requires** Compare current reading with the one a few seconds ago; if rising, keep going straight (longer); if falling or not rising, make a random turn sooner; repeat.

**Fails if** Needs direction measurement, controlled turns, a map, several sensors, or a memory of many readings.

**Target mechanism, for reference** Compare current reading with the one a few seconds ago

## R1-073
How it works: The crawler uses the gas sensor to detect concentration changes and adjusts its path based on the rate of increase.  
Why it works: A smoothly rising concentration allows the crawler to infer direction by tracking the slope of the concentration curve.  
How it meets the restrictions: It uses only the sensor reading, no map or compass, and avoids needing to remember positions or angles.

## R1-074
How it works: The crawler uses the gas sensor to detect concentration changes and adjusts its path based on the rate of increase.  
Why it works: By tracking the slope of the concentration rise, the crawler can infer the direction of the leak, even without directionality.  
How it meets the restrictions: It relies only on sensor readings and basic math, no map, compass, or memory beyond short-term readings.

## R1-075
How it works: The crawler uses a proportional-integral (PI) controller to adjust its direction based on the gas sensor's readings. It moves forward and adjusts its heading to follow the gradient of the gas concentration.

Why it works: The PI controller continuously adjusts the crawler's direction to follow the increasing gas concentration, which smoothly leads it toward the source. The controller integrates past errors to ensure it doesn't oscillate and moves steadily.

How it meets the restrictions: The solution uses only the gas sensor and does not require a map, compass, or position. It operates with a simple control system that can be implemented with limited memory.

## R1-076
How it works: The crawler uses the gas sensor to detect concentration changes and adjusts its path based on the rate of increase.  
Why it works: By tracking the slope of the concentration rise, the crawler can infer the direction of the leak, even without directionality.  
How it meets the restrictions: It relies only on the sensor's steady reading, no map or compass, and avoids needing to remember past positions or angles.

## R1-077
How it works: The crawler uses a feedback loop with the gas sensor to adjust its direction based on the rate of change of the gas concentration. It moves forward and periodically checks the sensor reading, turning to follow the increasing gradient.

Why it works: The crawler follows the concentration gradient, which points toward the leak. By adjusting direction based on the rate of change, it effectively navigates toward the source.

How it meets the restrictions: It uses only the sensor reading, no map or compass, and makes random turns, which are within the crawler's capabilities. It relies on simple memory of past readings to adjust direction.

## R1-078
How it works: The crawler uses a stochastic search algorithm, adjusting its direction based on changes in gas concentration over time. If the concentration increases, it continues straight; if it decreases, it randomly turns.  
Why it works: The algorithm mimics bacterial chemotaxis, where organisms move toward higher concentrations by extending movement in favorable directions and tumbling in unfavorable ones.  
How it meets the restrictions: It requires no map, compass, or position tracking, only a sensor and random turning, aligning with the problem's constraints.

## R1-079
How it works: The crawler uses a stochastic search algorithm, adjusting its direction based on sensor readings. It moves straight until the gas concentration increases, then turns randomly. If the concentration decreases, it turns more frequently.

Why it works: The algorithm mimics bacterial chemotaxis, where the crawler favors directions with increasing gas concentration, leading it toward the leak.

How it meets the restrictions: It uses no map or compass, remembers only recent sensor data, and controls random turns, adhering to all constraints.

## R1-080
How it works: The crawler uses a stochastic gradient ascent algorithm, adjusting its direction based on sensor readings compared to previous ones. If the gas concentration increases, it continues straight; if it decreases, it randomly turns.

Why it works: The algorithm mimics the behavior of bacteria navigating toward sugar. By favoring directions with increasing concentration, the crawler gradually moves toward the leak, as better directions persist longer.

How it meets the restrictions: It uses no map, compass, or position data. It only remembers past sensor readings and makes random turns, adhering to the constraints.

## R1-081
How it works: The crawler uses a proportional-integral (PI) controller to adjust its direction based on the gas sensor's readings. It moves forward and adjusts its heading to counteract the gas concentration gradient.  
Why it works: The PI controller continuously adjusts the crawler's direction to follow the gas concentration gradient, guiding it toward the leak.  
How it meets the restrictions: It requires no map, compass, or position data, and only uses the sensor reading, which is steady and unidirectional.


---
# 题 A02
**Problem** Delivery robots travel between two halls that are connected by several corridors of different length. Corridors are sometimes blocked for days and later reopened. The robots should come to use the shortest open corridor on their own. They have no map, no clock, no communication and no memory of earlier trips. Each can spray a faint ink that fades within minutes, and can sense how strong the ink is at a corridor entrance. A robot that meets a blockage turns back and can switch off its spray.

**Pass requires** Robots mark the corridor they use, choose corridors with probability increasing with ink strength, and fading ink makes shorter/open corridors dominate while blocked ones are forgotten; some random choice (or equivalent) must allow reopened corridors to be found again. (Whether the answer mentions switching the spray off at a blockage is optional.)

**Fails if** Requires a map, timing of trips, memory or communication; or has no way to rediscover a reopened corridor or forget a blocked one.

**Target mechanism, for reference** Robots mark the corridor they use, choose corridors with probability increasing with ink strength, and fading ink makes shorter/open corridors dominate while blocked ones are forgotten

## R1-082
How it works: Robots spray ink at corridor entrances. When a robot encounters a blockage, it stops, switches off spray, and returns. Other robots sense ink strength to determine corridor openness.  
Why it works: Stronger ink indicates a recently used, open corridor. Robots avoid blocked paths by sensing ink, favoring shorter, unblocked routes.  
How it meets the restrictions: No map, clock, or communication needed. Ink fades quickly, allowing fresh trails. Robots can turn back on blockage without memory.

## R1-083
How it works: Robots spray ink at corridor entrances when passing, with intensity proportional to usage. They follow the strongest scent, switching off spray upon encountering a blockage.

Why it works: Stronger scents indicate more frequent use, guiding robots to shorter corridors. Scent fades quickly, ensuring older paths are forgotten, while newer, shorter paths remain stronger.

How it meets the restrictions: No map, clock, or communication needed. Ink spraying and sensing align with physical capabilities. Blockages are detected by reversed movement, triggering spray shutdown.

## R1-084
How it works: Robots use ink spraying and sensory detection to map corridors. When a robot encounters a blocked corridor, it sprays ink and senses its strength to identify blockages. Upon encountering a blockage, it turns back and stops spraying.  
Why it works: Ink strength indicates corridor openness, allowing robots to navigate and avoid blocked paths. Sensory detection helps identify blockages without external maps or communication.  
How it meets the restrictions: No map, clock, or communication required. Ink fades quickly, ensuring no long-term memory. Robots can independently detect and respond to blockages.

## R1-085
How it works: Robots use ink spray to mark corridors. When a robot encounters a blocked corridor, it leaves a faint ink trail. Other robots sense the ink strength to identify open corridors. If a robot meets a blockage, it stops spraying and turns back.

Why it works: Ink strength indicates corridor openness. Stronger ink means the corridor was recently used and is open. Robots use this to find the shortest open path without maps or communication.

How it meets the restrictions: No map, clock, or communication needed. Ink fades quickly, allowing fresh markings. Robots can turn back on blockage, avoiding memory issues.

## R1-086
How it works: Robots spray ink at corridor entrances. When a robot encounters a blockage, it stops, turns back, and stops spraying. Other robots follow the ink strength to find the shortest path.  
Why it works: Stronger ink indicates a shorter corridor, guiding robots to use the shortest path. Blockages are detected and avoided by turning back.  
How it meets the restrictions: No map, clock, or communication needed. Ink fades quickly, allowing new paths to be discovered. Robots adapt without memory, using sensory input.

## R1-087
How it works: Robots follow the strongest scent, preferring corridors with more ink. When encountering a blockage, they stop spraying and turn back.  
Why it works: Stronger scents indicate more frequent use, leading robots to choose shorter paths. Fade-out ensures older paths are forgotten, encouraging exploration.  
How it meets the restrictions: No map, clock, or communication needed. Ink spraying and sensing align with capabilities. Turning back on blockage avoids memory use.

## R1-088
How it works: Robots spray ink on corridors they traverse, with stronger scent indicating more traffic. When encountering a stronger scent, robots follow it, reinforcing the path. If a corridor is blocked, robots stop spraying and turn back, allowing the scent to fade.

Why it works: The stronger scent guides robots to previously used paths, encouraging them to follow the most frequently used corridors. Over time, less-used or blocked paths fade, leading robots to choose the shortest open corridor.

How it meets the restrictions: No map, clock, or communication is needed. Ink fades quickly, ensuring paths are not remembered indefinitely. Robots can stop spraying when blocked, adhering to the no-memory rule.

## R1-089
How it works: Robots use scent trails to mark corridors. When a robot encounters a blocked corridor, it leaves a faint scent. Other robots follow the scent to find the shortest open corridor by sensing the strength of the scent.  
Why it works: Stronger scents indicate shorter, more frequently used corridors. Robots follow weaker scents to find new, shorter paths, optimizing their route.  
How it meets the restrictions: No map, clock, or communication is needed. Scent fades quickly, ensuring no memory of past trips. Robots can turn back if they detect a blocked corridor.

## R1-090
How it works: Robots spray ink at corridor entrances. When a robot encounters a blockage, it stops, turns back, and stops spraying. Other robots follow the ink strength to find the shortest path.  
Why it works: Ink strength indicates corridor length. Robots avoid blocked paths and follow weaker ink trails, which are more common in shorter corridors.  
How it meets the restrictions: No map, clock, or communication needed. Ink fades quickly, allowing new paths to be found. Robots can stop spraying upon encountering a blockage.


---
# 题 C12
**Problem** Boxes with a sensitive glue travel for weeks through many countries. The glue is ruined by the sum of all warmth it has received: a few hours at 40 degrees harm it as much as several days at 25 degrees. The receiver must see at a glance whether a box has had too much. Electronics, batteries, and records are excluded, and a mark that merely shows the highest temperature is not enough. An indicator may cost only a few cents.

**Pass requires** An indicator with a substance that moves/reacts/diffuses irreversibly, faster when warmer, so that its progress adds up warmth over time; a mark shows the limit, matched to the glue's sensitivity.

**Fails if** Maximum temperature indicator, melting/threshold color change only, electronics, records.

**Target mechanism, for reference** An indicator with a substance that moves/reacts/diffuses irreversibly, faster when warmer, so that its progress adds up warmth over time

## R1-091
How it works: A thermochromic ink is printed on a label that changes color when exposed to heat. The ink is designed to change color at specific temperature thresholds, with each color change representing a cumulative heat exposure.

Why it works: The ink's color change is directly related to the total heat accumulated, allowing quick visual assessment of whether the glue has been damaged. The color change is irreversible, ensuring the indicator remains visible even after exposure.

How it meets the restrictions: It is inexpensive, non-electronic, and does not require batteries or records. It provides a clear, visual indication of total heat exposure without needing complex electronics.

## R1-092
How it works: A polymer that changes color when exposed to heat is embedded in the box. As temperature increases, the polymer undergoes a phase change, altering its color in a predictable manner.  
Why it works: The color change is irreversible and directly correlates with the total heat exposure, allowing quick visual assessment of damage.  
How it meets the restrictions: It is inexpensive, non-electronic, and provides a clear, permanent indicator of cumulative temperature without requiring power or complex systems.

## R1-093
How it works: A polymer that changes color based on cumulative temperature exposure.  
Why it works: The polymer undergoes irreversible color shift when exposed to sufficient warmth, indicating total heat absorbed.  
How it meets the restrictions: It is inexpensive, non-electronic, and shows total warmth, not just peak temperature.

## R1-094
How it works: A polymer that changes color when exposed to heat is embedded in the box. As temperature increases, the polymer undergoes a phase change, altering its color in a predictable pattern.  
Why it works: The color change is directly linked to the cumulative heat exposure, allowing quick visual assessment of damage. The polymer's response is irreversible, ensuring the box's condition is recorded permanently.  
How it meets the restrictions: It is inexpensive, non-electronic, and does not require batteries or complex systems. The color change is visible at a glance, providing a reliable, simple indicator of heat damage.

## R1-095
How it works: A temperature-sensitive ink that changes color based on cumulative heat exposure. The ink is applied in a pattern that only becomes visible when the total warmth exceeds a threshold.  
Why it works: The ink's chemical reaction is triggered by the sum of temperatures over time, mimicking the glue's sensitivity. The color change is permanent and easily observable.  
How it meets the restrictions: No electronics or batteries, no need for power, and the mark is visible at a glance. It costs a few cents to produce.

## R1-096
How it works: A polymer that changes color based on cumulative temperature exposure. The polymer's color shift is proportional to the total warmth it has received.  
Why it works: The polymer undergoes a reversible phase transition when exposed to heat, altering its optical properties in a way that correlates with the sum of temperatures.  
How it meets the restrictions: It is inexpensive, visually apparent, and not affected by electronics or batteries. The color change indicates total warmth, not just peak temperature.

## R1-097
How it works: A polymer that changes color when exposed to heat is embedded in the box. As temperature increases, the polymer undergoes a reversible phase transition, changing color in a predictable pattern.  
Why it works: The color change is directly linked to the cumulative heat exposure, allowing quick visual assessment of damage. The polymer's response is sensitive to temperature and accumulates over time.  
How it meets the restrictions: It is inexpensive, non-electronic, and provides a clear visual indication without requiring power or complex systems.

## R1-098
How it works: A polymer that changes color based on cumulative temperature exposure.  
Why it works: The polymer undergoes irreversible color shifts when exposed to heat, with each shift corresponding to a specific temperature and duration.  
How it meets the restrictions: It is inexpensive, non-electronic, and provides a visible, irreversible mark of total warmth received.

## R1-099
How it works: A thermochromic ink is printed on a label attached to the box. As the box travels, the ink changes color at specific temperature thresholds, indicating cumulative warmth.  
Why it works: The ink changes color based on temperature, providing a visual record of the total warmth received, which correlates with the glue's degradation.  
How it meets the restrictions: It is cost-effective, non-electronic, and provides a clear visual indication without requiring batteries or complex systems.


---
# 题 A08
**Problem** After a power failure, 500 identical pumps in a region restart on their own. Often the power returns only briefly, and every pump that is starting during the second failure is destroyed. Sometimes the power returns for good, and then water is needed soon. Nobody can predict which case it is. Pumps cannot communicate, measure the grid or receive commands, and all run the same program. Losing all pumps at once would be a disaster, while losing some is acceptable. A brief return lasts from seconds to a few minutes.

**Pass requires** Each pump independently draws a random restart delay (or random decision to wait), spread so that some start soon and a sizable part stays off for much longer, so that no single second failure can destroy all. Required: the spread clearly exceeds the length of a brief return, or some pumps wait far longer. A random delay of only seconds fails.

**Fails if** All pumps use the same delay; uses communication, grid measurement or prediction; delays set individually per pump although all run the same program (a delay derived from a serial number passes).

**Target mechanism, for reference** Each pump independently draws a random restart delay 

## R1-100
How it works: Pumps are programmed to start at random intervals, with each pump's start time slightly varied. This ensures that not all pumps start at once, reducing the risk of simultaneous destruction during a brief power return.  
Why it works: Randomized start times prevent synchronization, minimizing the chance of all pumps starting during a single power failure, thus reducing damage.  
How it meets the restrictions: No communication, measurement, or command systems are needed. All pumps run the same program, adhering to the constraints.

## R1-101
How it works: Pumps are programmed to start at random intervals, with each pump's start time slightly randomized. This ensures that not all pumps start at the same time, reducing the chance of simultaneous destruction during a power failure.

Why it works: Randomized start times distribute the pumps' activation across the power failure period, minimizing the number of pumps destroyed in a single event.

How it meets the restrictions: No communication, measurement, or command systems are needed. All pumps run the same program, and the solution is simple and reliable.

## R1-102
How it works: Pumps are equipped with a random delay timer that activates upon power restoration. Each pump randomly selects a delay between 10 seconds and 5 minutes before restarting.  
Why it works: The random delay ensures that not all pumps restart at the same time, reducing the chance of simultaneous destruction during a brief power return.  
How it meets the restrictions: Pumps cannot communicate, so the delay is internal. No external commands or measurements are required, and the solution is scalable to 500 pumps.

## R1-103
How it works: Pumps use a decentralized algorithm where each pump records the time since the last power failure and shares this information with nearby pumps.  
Why it works: Pumps with earlier recorded times start first, ensuring a staggered restart. This reduces the chance of all starting during a brief failure.  
How it works: Pumps cannot communicate, measure, or receive commands, so the algorithm relies on local time and simple sharing.  
How it meets the restrictions: No communication, no external control, and all pumps run the same program.

## R1-104
How it works: Pumps use a timed restart sequence, where each pump delays its restart by a random amount. This ensures that not all pumps restart at the same time.  
Why it works: Random delays prevent simultaneous restarts, reducing the chance of all pumps starting during a brief power return.  
How it meets the restrictions: Pumps cannot communicate, so random delays are implemented locally. No external control or measurement is required.

## R1-105
How it works: Pumps are programmed to start at random intervals with a randomized delay. When power returns, pumps that start during the failure are destroyed, but the random delay ensures not all start at once.  
Why it works: Randomized delays prevent synchronized startup, reducing the risk of all pumps being destroyed in a brief power return.  
How it meets the restrictions: No communication, no external control, all pumps run the same program, and delays are within acceptable time frames.

## R1-106
How it works: Pumps are equipped with a timer that delays startup for a random duration after power returns.  
Why it works: Random delays prevent all pumps from starting at once, reducing the risk of simultaneous destruction during brief power returns.  
How it meets the restrictions: No communication, measurement, or command systems are needed; all pumps use the same program.

## R1-107
How it works: Pumps are equipped with a timer that delays startup for a random interval after power returns.  
Why it works: Random delays prevent all pumps from starting at once, reducing the risk of simultaneous destruction during a brief power return.  
How it meets the restrictions: No communication, measurement, or command systems are needed. All pumps use the same program, ensuring uniformity and reliability.

## R1-108
How it works: Pumps use a decentralized algorithm to adjust start times based on local sensor data and historical start times.  
Why it works: The algorithm ensures pumps start at slightly different times, reducing the chance of all starting during a single power return.  
How it works: The algorithm avoids communication, measurement, or external commands, meeting all restrictions.


---
# 题 A07
**Problem** A sealed vibration switch on a remote bridge closes only when shaking exceeds a fixed level. Engineers want to know the frequency of a very weak, regular sway that stays just below this level, so the switch never closes. The switch cannot be opened, replaced or adjusted, and no other sensor can be installed. The sway itself cannot be strengthened. A small shaker can be clamped to the outside of the switch housing. The closing times can be recorded for weeks.

**Pass requires** Use the shaker to add moderate random vibration (or a known sinusoidal vibration whose beat pattern with the sway is evaluated) so that the total crosses the level mostly at sway peaks; then find the sway frequency from the statistics/timing of closings; amount of added vibration must be moderate/tuned.

**Fails if** Replaces or adjusts the switch, adds another sensor, amplifies the sway, or shakes without explaining how the sway's frequency is recovered from closing times.

**Target mechanism, for reference** Use the shaker to add moderate random vibration 

## R1-109
How it works: Use the small shaker to induce a controlled, slight vibration on the switch housing, mimicking the weak sway. Record the closing times to determine the frequency of the natural sway.  
Why it works: The shaker introduces a known vibration, allowing engineers to measure the natural frequency of the bridge's sway without altering the switch.  
How it meets the restrictions: No opening, replacing, or adjusting the switch; no additional sensors; shaker is external and non-intrusive.

## R1-110
How it works: Use the small shaker to induce a slight, controlled vibration that slightly increases the sway amplitude without exceeding the switch's threshold. Record the closing times over weeks to observe the effect of the induced vibration on the switch.

Why it works: The induced vibration slightly alters the natural sway, allowing engineers to measure how the switch responds to changes in sway amplitude, even when the original sway is just below the threshold.

How it meets the restrictions: The shaker is clamped externally, not modifying the switch. No sensors or adjustments are made, and the original sway remains unaltered.

## R1-111
How it works: A small shaker is clamped to the switch housing to induce controlled vibrations. The shaker's frequency is tuned to match the bridge's natural sway frequency.  
Why it works: Matching the shaker's frequency to the bridge's natural frequency amplifies the sway, allowing engineers to observe the bridge's response without exceeding the switch's threshold.  
How it meets the restrictions: The shaker is non-invasive, does not alter the bridge or switch, and avoids external sensors or modifications.

## R1-112
How it works: Use the small shaker to induce a controlled, periodic vibration on the switch housing, matching the natural frequency of the bridge's sway.  
Why it works: Resonance amplifies the sway, allowing the engineers to observe the switch's response without exceeding the closing threshold.  
How it meets the restrictions: The shaker is clamped externally, avoiding modification of the switch or bridge. No sensors are added, and the bridge's structure remains unaltered.

## R1-113
How it works: A small shaker is clamped to the switch housing to introduce a controlled, periodic vibration. This vibration slightly increases the sway amplitude, causing it to occasionally exceed the switch's threshold, triggering the switch briefly.  
Why it works: The added vibration creates small, periodic fluctuations that occasionally push the weak, regular sway over the threshold. The switch closes briefly, allowing engineers to record the closing times.  
How it meets the restrictions: The shaker is external, doesn’t alter the switch’s internal components, and doesn’t require opening or modifying the switch. It uses only available tools and adheres to all constraints.

## R1-114
How it works: A small shaker is clamped to the switch housing to induce a controlled, slight vibration. This vibration slightly increases the sway amplitude, pushing it just above the switch's threshold without triggering it. The closing times are recorded over weeks to analyze the sway's frequency.

Why it works: The controlled vibration mimics the natural sway, allowing engineers to observe how the system responds to the weak, regular motion without altering the switch's behavior.

How it meets the restrictions: No sensors are added, the switch remains sealed, and the sway is not strengthened. The shaker is external and non-invasive, adhering to all constraints.

## R1-115
How it works: A small shaker is clamped to the switch housing to introduce a controlled, rhythmic vibration. This vibration matches the rhythm of the prey's electric signal in the paddlefish example, helping the switch detect the weak sway.  
Why it works: The controlled vibration creates a rhythmic pattern that aligns with the weak, regular sway, making the switch more likely to close when the sway is at its peak.  
How it meets the restrictions: The shaker is external, does not alter the switch, and does not require opening or adjusting the switch. It uses a controlled vibration to simulate the needed conditions without violating any constraints.

## R1-116
How it works: A small shaker is clamped to the switch housing to introduce a controlled, periodic vibration. This vibration slightly increases the sway amplitude, causing it to occasionally exceed the switch's threshold, triggering the switch.  
Why it works: The controlled vibration adds a consistent component to the natural sway, making it occasionally strong enough to activate the switch, allowing engineers to measure the closing times.  
How it meets the restrictions: The shaker is external, does not alter the switch, and does not require installation of other sensors or modification of the structure.

## R1-117
How it works: A small shaker is clamped to the switch housing to induce a slight, controlled vibration. This vibration slightly increases the sway amplitude, pushing it just above the threshold without closing the switch. The closing times are recorded over weeks to analyze the frequency of the original weak sway.

Why it works: The controlled vibration from the shaker mimics the natural sway, allowing engineers to observe the system's response without altering the original conditions. The shaker's vibration is minimal, ensuring the switch remains just below the closing threshold.

How it meets the restrictions: The shaker is external and non-invasive, avoiding modification of the switch or installation of additional sensors. It does not alter the original sway or its frequency, adhering to all constraints.


---
# 题 A01
**Problem** Forty battery-powered warning beacons stand along a mountain road. Drivers are confused because each beacon blinks at its own moment. All beacons should end up blinking in unison. There is no cable, radio, satellite signal or master beacon, and beacons may be replaced at any time. Every beacon has its own slightly inaccurate timer and a light sensor that can see the flashes of nearby beacons.

**Pass requires** Each beacon must adjust its own timing in response to neighbor flashes seen by its light sensor (e.g. advance or shift its phase a little), repeatedly, so that the group converges on simultaneous flashing. A full reset on seeing a flash, with a short refractory time, also passes.

**Fails if** Uses a master, a shared clock, radio or cable; only sets identical timers once; or merely says "synchronize using the sensors" without saying how a beacon changes its timing.

**Target mechanism, for reference** Each beacon must adjust its own timing in response to neighbor flashes seen by its light sensor 

## R1-118
How it works: Beacons use a decentralized algorithm where each beacon adjusts its blink interval based on the average blink rate of nearby beacons.  
Why it works: The algorithm converges to a common blink rate through local averaging, ensuring all beacons eventually blink in unison.  
How it meets the restrictions: No external control, no cables, no master beacon, and beacons can be replaced without affecting the system.

## R1-119
How it works: Beacons use a decentralized algorithm where each beacon observes others' blinking patterns, learns the average rhythm, and adjusts its timer to match.  
Why it works: The system converges to a common rhythm through continuous learning and synchronization, eliminating the need for a central controller.  
How it meets the restrictions: No cables, signals, or master beacon required. Beacons self-adjust using only local observations and internal timers.

## R1-120
How it works: Beacons use a timer and light sensor to detect neighbors' flashes. When a beacon detects a flash, it adjusts its timer to synchronize with the nearest beacon, gradually aligning all beacons.  
Why it works: The synchronization process creates a self-organizing network where beacons adjust their timing based on neighbors, leading to coordinated blinking.  
How it meets the restrictions: No external signals or master beacon are needed. Beacons operate independently with internal timers and sensors, allowing replacement without affecting the system.

## R1-121
How it works: Beacons use a decentralized algorithm where each beacon periodically sends its blink pattern to neighbors. They compare their own pattern with neighbors' and adjust their timers to match the most common pattern.  
Why it works: The algorithm converges to a synchronized pattern through local interactions, mimicking the fish's neural subtraction method.  
How it meets the restrictions: No central control, no external signals, and no cables. Beacons self-adjust using only local sensor data and timers.

## R1-122
How it works: Beacons use a distributed algorithm where each beacon adjusts its blink interval based on the average of the blink intervals of nearby beacons.  
Why it works: The algorithm converges to a common blink interval through local interactions, ensuring all beacons eventually blink in unison.  
How it meets the restrictions: No external control, no cables, and no master beacon are required. Beacons can be replaced as needed, and the system relies only on local sensor data and timers.

## R1-123
How it works: Beacons use a decentralized algorithm where each beacon adjusts its blink interval based on the average blink rate of nearby beacons.  
Why it works: The algorithm converges to a common blink rate through local averaging, ensuring all beacons eventually blink in unison.  
How it meets the restrictions: No external control, no cables or signals, and beacons can be replaced without affecting the system.

## R1-124
How it works: Beacons use a decentralized algorithm where each beacon adjusts its blink time based on the most recent blink of nearby beacons. When a beacon detects a blink, it slightly shortens its internal timer to synchronize.  
Why it works: The algorithm mimics the beetle behavior, where each beacon adjusts to the rhythm of neighbors, leading to synchronized blinking through local interactions.  
How it meets the restrictions: No central control, no external signals, and beacons can replace without disrupting the system.

## R1-125
How it works: Beacons use a decentralized algorithm where each beacon observes others' blinking patterns, learns the average blink rate, and adjusts its own timer to match.  
Why it works: The system converges to a common rhythm through continuous learning and synchronization, eliminating the need for centralized control.  
How it meets the restrictions: No cables, signals, or master beacon required. Beacons independently adjust using only local observations and internal timers.

## R1-126
How it works: Beacons use a timer and light sensor to adjust their blink timing based on neighbors' flashes, syncing through local interactions.  
Why it works: The system self-organizes, with each beacon adjusting its rhythm to match neighbors, leading to synchronized blinking.  
How it meets the restrictions: No external control, no wiring, and no master beacon—beacons sync independently using only local sensing and timers.


---
# 题 A11
**Problem** Sixty identical sensor robots must stand close together on an ice field for three months, and body heat from their electronics keeps the group warm. Robots at the windward edge lose so much heat that their batteries die within days, while those in the middle stay warm. No shelter or additional energy is available. The robots have no radio or leader and do not know their position in the group. Each can sense wind and temperature at its sides and can drive slowly.

**Pass requires** Robots feeling strong wind/cold at a side leave the windward edge and move along the outside to the sheltered (lee) side and rejoin, repeatedly, so that exposure rotates among all; local sensing only.

**Fails if** Needs leader, radio, positions or a schedule; robots all push to the middle without rotation; adds shelter or energy.

**Target mechanism, for reference** Robots feeling strong wind/cold at a side leave the windward edge and move along the outside to the sheltered 

## R1-127
How it works: Robots use local wind and temperature sensing to move toward sheltered sides, forming a dynamic, shifting cluster.  
Why it works: Similar to the bird behavior described, robots move from windward to leeward, allowing each to spend time in warmer areas.  
How it meets the restrictions: No external control, no energy added, and robots rely only on local sensing and movement.

## R1-128
How it works: Robots use temperature and wind sensors to detect their position relative to the group. Those at the edge detect cooler temperatures and stronger winds, triggering a self-deactivation sequence. Middle robots maintain stable conditions, continuing operations.

Why it works: Temperature gradients and wind patterns naturally differentiate edge from middle robots. Self-deactivation prevents energy waste and ensures only viable robots continue.

How it meets the restrictions: No external energy, no communication, no position knowledge. Robots rely on local sensing and autonomous decision-making.

## R1-129
How it works: Robots use temperature sensing to form a cluster, moving toward warmer areas until they find the center.  
Why it works: Warmer areas indicate safer, more stable positions, guiding robots to the middle where heat is retained.  
How it meets the restrictions: No external energy or communication is needed; robots rely on self-organization and environmental cues.

## R1-130
How it works: Robots use local wind and temperature sensing to move toward sheltered sides, forming a dynamic, shifting group that moves as a whole.  
Why it works: By moving toward shelter, each robot spends time in the warmer middle, balancing heat loss and battery life.  
How it meets the restrictions: No external control, no communication, and no additional energy—robots self-organize using simple sensing and movement.

## R1-131
How it works: Robots adjust their orientation to face the wind, using temperature sensors to detect heat loss. Those at the windward edge turn to face away from the wind, reducing heat loss.  
Why it works: Facing away from the wind minimizes exposure to cold winds, helping robots retain heat and extend battery life.  
How it meets the restrictions: No external communication or leadership is needed. Robots rely only on local sensing and movement, adhering to the constraints.

## R1-132
How it works: Robots use temperature sensing to move toward warmer areas, following a collective movement pattern similar to the birds in the logbook.  
Why it works: Lower temperature signals trigger movement toward shelter, creating a self-organizing flow that keeps robots in the warm middle.  
How it meets the restrictions: No external control, no energy input, and no communication—robots rely on local sensing and movement.

## R1-133
How it works: Robots use temperature sensing to form a cluster, moving towards warmer areas until a stable cluster forms.  
Why it works: Higher temperatures in the center indicate safer, warmer positions, guiding robots to gather and stay warm.  
How it meets the restrictions: No external energy, no communication, and self-organization through local sensing and movement.

## R1-134
How it works: Robots adjust their orientation to face the wind, using temperature sensors to detect heat loss. Those facing the wind reduce heat output to conserve energy.  
Why it works: Facing the wind minimizes heat loss, allowing windward robots to conserve energy. Lower heat output extends battery life.  
How it meets the restrictions: No external communication or leadership is needed. Robots rely only on local sensing and movement, adhering to the constraints.

## R1-135
How it works: Robots use wind and temperature sensing to adjust their movement, forming a protective barrier toward the wind.  
Why it works: Stronger wind at the edge causes robots to move inward, creating a shield that traps warm air and reduces heat loss.  
How it meets the restrictions: No external communication or energy is used; robots rely on local sensing and movement, staying within their capabilities.


---
# 题 C10
**Problem** Plastic parts slide down a wide chute toward a narrow outlet. When many arrive together, they press against each other from all sides, form an arch directly in front of the opening and block it. The outlet cannot be widened, the inflow cannot be slowed or metered, and shaking, air jets, coatings and moving parts are all forbidden. Only fixed parts may be added inside the chute. The blockages should become much rarer.

**Pass requires** Mount a fixed obstacle at a small distance upstream in front of the outlet (somewhat beyond part size), which carries the pressure of the crowd so that arches do not form at the opening and parts pass around it. A fixed roof, wedge or insert just upstream of the outlet that carries the load also passes.

**Fails if** Moving parts, vibration, widened outlet, metering of inflow; only funnels or guide walls that squeeze parts together without relieving pressure.

**Target mechanism, for reference** Mount a fixed obstacle at a small distance upstream in front of the outlet 

## R1-136
How it works: Install a series of rigid, evenly spaced dividers inside the chute.  
Why it works: Dividers break the flow into smaller, controlled streams, reducing pressure and preventing arch formation.  
How it meets the restrictions: Dividers are fixed, do not alter inflow, and avoid using moving parts or external forces.

## R1-137
How it works: Install a series of evenly spaced, fixed, vertical ridges inside the chute.  
Why it works: The ridges disrupt the flow, encouraging individual parts to separate and fall through the outlet instead of forming arches.  
How it meets the restrictions: Ridges are fixed, do not alter inflow, and comply with all specified constraints.

## R1-138
How it works: Install a series of evenly spaced, fixed, rigid dividers inside the chute.  
Why it works: The dividers break the continuous flow, preventing particles from forming an arch by disrupting their alignment and reducing pressure buildup.  
How it meets the restrictions: Dividers are fixed, do not alter inflow, and do not use shaking, air, or moving parts.

## R1-139
How it works: Install five parallel, equally thick plastic strips inside the chute, spaced to allow smooth flow.  
Why it works: The strips prevent individual parts from forming a tight arch by distributing pressure evenly, reducing the likelihood of blockages.  
How it meets the restrictions: All parts are fixed, no moving components are added, and no modifications to the chute or inflow are made.

## R1-140
How it works: Install a series of evenly spaced, fixed, vertical ribs inside the chute to create a series of small, stable compartments.  
Why it works: The ribs divide the flow into smaller sections, reducing the likelihood of large groups of parts forming an arch over the outlet.  
How it meets the restrictions: Ribs are fixed, do not alter inflow, and do not require shaking or external forces.

## R1-141
How it works: Place a small, fixed, weighted object at the entrance of the chute.  
Why it works: The object creates a physical barrier that guides the plastic parts around it, reducing direct pressure and preventing arch formation.  
How it meets the restrictions: The object is fixed, does not require moving parts, and does not alter the chute or inflow.

## R1-142
How it works: Place a small, fixed, weighted object at the entrance of the chute.  
Why it works: The object creates a physical barrier that guides the plastic parts around it, preventing them from forming an arch.  
How it works: The object is fixed, meets all restrictions, and reduces blockages by altering the flow dynamics.

## R1-143
How it works: Place a fixed, soft, curved divider inside the chute, positioned to guide the plastic parts toward the outlet.  
Why it works: The divider creates a path that directs the parts away from pressing against each other, reducing arch formation.  
How it meets the restrictions: The divider is fixed, non-movable, and does not require shaking or external forces.

## R1-144
How it works: Install a series of evenly spaced, fixed, vertical ribs inside the chute to create a series of small, controlled compartments.  
Why it works: The ribs divide the chute into sections, preventing parts from sliding together and forming arches. Each compartment allows parts to flow independently, reducing the chance of blockage.  
How it meets the restrictions: All components are fixed, no external adjustments or movements are allowed, and no external forces like shaking or air jets are used.


---
# 题 A12
**Problem** Two underwater vehicles from different companies often work close to each other. Each finds its way by sending out a continuous tone and listening to the echo. When both tones have nearly the same pitch, both vehicles go blind. They cannot exchange messages, nothing was agreed on in advance, and neither may stop transmitting. Each vehicle can change its own tone slightly and can hear whether the other tone is higher or lower than its own.

**Pass requires** Each vehicle checks whether the other tone is higher or lower and shifts its own tone away (lower if the other is higher, higher if the other is lower) until the gap is sufficient.

**Fails if** Requires agreement, messages, pauses/time sharing, preassigned tones; or both shift in the same/random direction without using higher/lower information.

**Target mechanism, for reference** Each vehicle checks whether the other tone is higher or lower and shifts its own tone away 

## R1-145
How it works: Vehicles use frequency modulation to adjust their tone based on the other's echo. If the other's tone is higher, the vehicle lowers its frequency, and vice versa.  
Why it works: This creates a feedback loop that stabilizes the frequency difference, allowing both to adjust and maintain a consistent relative frequency.  
How it meets the restrictions: No pre-agreed messages or stopping transmission. Adjustments are continuous and automatic, ensuring communication without interference.

## R1-146
How it works: Each vehicle adjusts its tone based on the detected difference between its own tone and the other's. If the other tone is higher, it lowers its own; if lower, it raises its own. This creates a feedback loop that gradually aligns their tones.

Why it works: The adjustment mechanism mimics the quorum sensing in bacteria, where cells adjust behavior based on environmental signals. By continuously tuning their tones, vehicles can synchronize without prior agreement, avoiding the blind zone.

How it meets the restrictions: No pre-agreed messages, no stopping transmission, and no direct communication. Adjustments are made solely based on auditory feedback, ensuring compliance with all constraints.

## R1-147
How it works: Each vehicle adjusts its tone based on the detected difference between its own tone and the other's. If the other tone is higher, it lowers its own; if lower, it raises its own. This creates a feedback loop that gradually aligns their tones.

Why it works: The adjustment process mimics the quorum sensing mechanism in bacteria, where cells adjust their behavior based on environmental signals. By continuously tuning their tones, vehicles can synchronize without prior agreement, avoiding blind spots.

How it meets the restrictions: No prearranged messages, no stopping transmission, and no direct communication. Adjustments are made based on real-time feedback, ensuring compliance with all constraints.

## R1-148
How it works: Vehicles use frequency modulation to adjust their tone based on the other's echo. If the other's tone is higher, the vehicle lowers its frequency, and vice versa.  
Why it works: This creates a feedback loop that stabilizes the frequency difference, allowing both to synchronize without communication.  
How it meets the restrictions: No prearranged messages, no stopping transmission, and no direct exchange, adhering to all constraints.

## R1-149
How it works: Vehicles use adaptive frequency adjustment, continuously monitoring the other's tone. If the other's tone is higher, the vehicle lowers its own; if lower, it raises its own. This creates a dynamic separation of frequencies.

Why it works: The system mimics the behavior of electric fish, ensuring the frequency gap increases over time, preventing interference and allowing both vehicles to maintain communication without stopping transmission.

How it meets the restrictions: No pre-agreed signals, no stopping transmission, and each vehicle independently adjusts its tone based on real-time feedback, adhering to all constraints.

## R1-150
How it works: Each vehicle adjusts its tone based on the detected difference between its own tone and the other's. If the other tone is higher, it raises its own; if lower, it lowers its own. This creates a dynamic adjustment that prevents the tones from matching.

Why it works: By continuously adjusting, the vehicles avoid producing tones that are too close, preventing the "blind" condition. The adjustment is based on real-time feedback, ensuring they never stop transmitting and avoid conflicts.

How it meets the restrictions: No pre-agreed messages are needed. Vehicles can change tones independently and hear the other's tone without direct communication, adhering to all constraints.

## R1-151
How it works: Vehicles use adaptive frequency adjustment, continuously monitoring the other's tone. If the other's tone is higher, the vehicle lowers its own; if lower, it raises its own. This creates a stable separation in frequencies over time.

Why it works: The system mimics the behavior of electric fish, ensuring a gradual divergence in frequencies to avoid interference. Each vehicle independently adjusts based on relative frequency differences, avoiding reliance on pre-agreed signals.

How it meets the restrictions: No pre-agreed signals, no stopping transmission. Vehicles can adjust tones independently and detect relative frequency differences, adhering to all constraints.

## R1-152
How it works: Vehicles use adaptive frequency adjustment, continuously monitoring the other's tone. If the other's tone is higher, the vehicle lowers its own; if lower, it raises its own. This creates a dynamic separation of frequencies.

Why it works: The system mimics the behavior of electric fish, ensuring a stable gap between tones to avoid interference. Each vehicle independently adjusts based on relative frequency, preventing collision without communication.

How it meets the restrictions: No pre-agreed signals, no stopping transmission. Adjustments are automatic and continuous, ensuring safe operation in close proximity.

## R1-153
How it works: Vehicles use frequency modulation to adjust their tone based on the other's echo. If the other's tone is higher, the vehicle lowers its frequency; if lower, it raises its.  
Why it works: This creates a feedback loop that allows vehicles to adjust their frequencies to maintain a stable relative frequency difference, enabling communication through tone changes.  
How it meets the restrictions: No prearranged messages, no stopping transmission, and no direct exchange—only continuous tone adjustments based on echo feedback.


---
# 题 C11
**Problem** A program examines thousands of X-ray images of welds and reports the position of each crack. The customer wants to know which share of the real cracks it misses. Nobody knows how many cracks there really are. The images cannot be examined by people or by another program, since there are far too many and no other method is reliable. The true welds cannot be cut open. Before the images are given to the program, however, they may be edited.

**Pass requires** Insert a known number of realistic artificial cracks into the images at recorded places, let the program run, and use the share of these it finds/misses as an estimate of the share of real cracks missed.

**Fails if** Manual review, second program, cutting welds, confidence scores of the program only, or a separate test set of known welds unless it is realistically created by editing the images.

**Target mechanism, for reference** Insert a known number of realistic artificial cracks into the images at recorded places, let the program run, and use the share of these it finds/misses as an estimate of the share of real cracks missed.

## R1-154
How it works: Use synthetic data generation to create realistic crack patterns based on known weld characteristics. Train the program on this data to improve crack detection.  
Why it works: Synthetic data simulates real-world conditions, helping the program recognize cracks it hasn't seen before, improving accuracy without real cracks.  
How it meets the restrictions: No real cracks are used, images aren't altered, and no human or other program is needed.

## R1-155
How it works: Introduce a known number of artificial cracks into a subset of images before processing. These cracks are uniquely identifiable. After processing, compare the detected cracks to identify which artificial ones were missed.  
Why it works: The known artificial cracks allow calculation of detection accuracy, estimating the true positive rate and false negative rate.  
How it meets the restrictions: Artificial cracks are added without altering the original data, ensuring no real welds are damaged. The method works with large datasets and doesn't require human or external verification.

## R1-156
How it works: Introduce known, unique markers into the weld images before processing. These markers are invisible to the program but detectable by human inspection.  
Why it works: By comparing the detected markers with the actual markers, the program's error rate can be calculated. This reveals how many real cracks it misses.  
How it meets the restrictions: Markers are added before processing, avoiding the need for physical modification. Human verification is possible without altering the welds, and no external methods are required.

## R1-157
How it works: Use a neural network to analyze patterns in X-ray images, learning to detect cracks from labeled examples.  
Why it works: The network generalizes from training data, improving detection accuracy without needing explicit labels.  
How it meets the restrictions: No human or other program examines images; the model is trained on available data, avoiding physical alteration.

## R1-158
How it works: Use a neural network to analyze patterns in X-ray images, learning to detect cracks from labeled data.  
Why it works: The network generalizes from examples, improving detection accuracy without needing exact crack counts.  
How it meets the restrictions: No human intervention, no physical modification of images, and no reliance on external methods.

## R1-159
How it works: Embed known cracks into training data before processing. These embedded cracks are uniquely identifiable. After processing, compare the detected cracks with the embedded ones.  
Why it works: Known cracks act as reference points, allowing measurement of detection accuracy without knowing total cracks.  
How it meets the restrictions: Embedding is done before processing, avoiding need for physical inspection. No real cracks are altered, and it works with large datasets.

## R1-160
How it works: Use synthetic data generation to create realistic weld images with known cracks. Train the program on this data to simulate real-world conditions.  
Why it works: Synthetic data allows controlled testing of the program's crack detection accuracy without real cracks.  
How it meets the restrictions: No real welds are cut open, no human inspection is needed, and the program is tested on simulated data before real images are processed.

## R1-161
How it works: Use synthetic data generation to create realistic crack patterns based on known weld characteristics. Train the program on this data to improve crack detection.  
Why it works: Synthetic data mimics real cracks, helping the program learn to identify cracks even in noisy or complex images.  
How it meets the restrictions: No real welds are cut open, no human review is needed, and the program is trained without actual images.

## R1-162
How it works: Use a crowdsourcing approach where multiple programs independently analyze the images and report cracks. Each program starts with a "string" of confidence beads, decrementing as it processes images. When programs disagree, the one with more beads is considered more reliable.  
Why it works: Consensus among multiple programs reduces false positives, as errors are less likely to be consistent.  
How it meets the restrictions: No human intervention, no physical modification of welds, and no need for ground truth.


---
# 题 C09
**Problem** A measuring buoy far out at sea has a battery that allows only about ten short radio messages a week. On shore, the water temperature must be known at every moment to within one degree. It mostly follows the daily and tidal rhythm, but storms sometimes shift it unexpectedly. Sending an average every few hours has proved too inaccurate, and storing data for later is of no use. Both the buoy and the shore station have a computer. The daily and tidal swing is several degrees.

**Pass requires** Buoy and shore run the same prediction model; the buoy compares its measurement with the shared prediction and transmits only when the error approaches one degree; both then update the model identically; silence means the prediction holds.

**Fails if** Periodic sending, averages, compression only, sending on change without a shared prediction on both sides, or storing for later.

**Target mechanism, for reference** Buoy and shore run the same prediction model

## R1-163
How it works: The buoy and shore computer synchronize to exchange data every 6 hours. The buoy records temperature and sends it to shore. Shore computes a continuous model using historical data and adjusts for tidal patterns. When a storm occurs, shore recalibrates the model based on buoy data, ensuring accuracy.

Why it works: The model adapts to known patterns and corrects for anomalies, reducing error from storms. Regular data exchange ensures the model stays accurate without needing frequent, power-intensive transmissions.

How it meets the restrictions: It uses minimal power (every 6 hours), provides real-time data, and adjusts for both daily/tidal rhythms and storms.

## R1-164
How it works: The buoy uses a low-power, high-accuracy sensor to measure water temperature and transmits data to the shore station using a sparse, time-synchronized messaging schedule.  
Why it works: The sensor's high accuracy ensures precise readings, and the sparse transmission reduces power usage while maintaining sufficient data points to track the temperature rhythm.  
How it meets the restrictions: The messaging schedule aligns with the daily and tidal cycles, ensuring accuracy without exceeding the battery limit, and the shore station processes the data in real-time to meet the one-degree requirement.

## R1-165
How it works: The buoy uses a low-power, high-accuracy temperature sensor that transmits data only when temperature changes exceed a threshold, reducing messages to ten per week.  
Why it works: The sensor minimizes unnecessary transmissions while capturing significant temperature shifts, aligning with the daily and tidal patterns.  
How it meets the restrictions: It ensures data is sent only when needed, adhering to the battery limit and providing sufficient accuracy for the required one-degree precision.

## R1-166
How it works: The buoy and shore computer synchronize to exchange data every 6 hours. The buoy sends temperature data to the shore, which cross-checks it with predicted values. If discrepancies are found, the shore adjusts the buoy's next transmission time to capture more accurate data.  
Why it works: Synchronization ensures data is captured during critical times, improving accuracy. Cross-checking reduces errors from storms.  
How it meets the restrictions: It uses only 10 messages per week, fits battery life, and ensures real-time accuracy without storage.

## R1-167
How it works: The buoy uses a low-power, high-precision temperature sensor that transmits data only when temperature changes exceed a threshold, reducing messages to ten per week.  
Why it works: The sensor minimizes unnecessary transmissions, ensuring data is sent only during significant temperature shifts, which align with daily and tidal rhythms.  
How it meets the restrictions: It meets the ten-message-per-week limit and provides accurate readings during critical changes, ensuring precision without excessive data storage or transmission.

## R1-168
How it works: The buoy and shore computer synchronize to send data only during peak temperature times, when the temperature is most stable.  
Why it works: Stable periods reduce measurement error, ensuring accuracy within one degree.  
How it meets the restrictions: It sends only 10 messages weekly, fits battery life, and avoids storm-induced inaccuracies.

## R1-169
How it works: Use the buoy's radio to send data to the shore station during high tide when temperature changes are minimal, then use the shore computer to predict and interpolate temperatures during low tide.  
Why it works: High tide offers stable conditions, reducing error. Prediction models fill in gaps, ensuring accuracy.  
How it meets the restrictions: Sends only 10 messages/week, meets precision needs, and avoids storing data.

## R1-170
How it works: The buoy and shore computer synchronize to send data only during peak temperature times, when the temperature is most stable.  
Why it works: Peak times reduce variability, ensuring accurate readings with fewer messages.  
How it meets the restrictions: It uses only 10 messages/week, matches the daily rhythm, and avoids storm-induced inaccuracies.

## R1-171
How it works: The buoy and shore computer synchronize to exchange data every 6 hours. The buoy sends temperature data to the shore, which cross-checks it with predicted values. If discrepancies are found, the shore adjusts the buoy's next transmission time to capture more accurate data.  
Why it works: Synchronizing transmissions with predicted patterns reduces errors from storm shifts. Cross-checking ensures data accuracy.  
How it meets the restrictions: It uses only 10 messages per week, fits battery life, and maintains precision within one degree.


---
# 题 A10
**Problem** An inspection robot crawls through pipes and pulls a 30-meter measuring cable behind it. The cable or one of the robot's four side arms sometimes gets wedged, and the robot is then lost. Rescue from outside is impossible, stronger motors would tear the pipe lining, and nobody can predict where it will get stuck. The robot costs a hundred times more than an arm or the cable. Its computer often fails when it is stuck, so the solution must work without the computer.

**Pass requires** Build a deliberate weak point / passive breakaway joint at the base of each arm and of the cable that separates under a pull lower than what harms the robot or lining, so that the robot leaves with the wedged part lost; passive, no computer; parts replaced later. (Replacing parts later is optional.)

**Fails if** Needs the computer or remote command; relies on stronger pulling, or only on avoiding getting stuck.

**Target mechanism, for reference** Build a deliberate weak point / passive breakaway joint at the base of each arm and of the cable that separates under a pull lower than what harms the robot or lining, so that the robot leaves with the wedged part lost

## R1-172
How it works: The robot is equipped with flexible, segmented arms that can adjust their shape to navigate around obstructions. When a wedge occurs, the arms flex and unfold to clear the blockage, allowing the robot to continue moving.  
Why it works: The flexible arms can adapt to pipe shapes and clear minor obstructions without requiring complex control systems.  
How it meets the restrictions: No computer is needed for basic movement, and the arms are less expensive than the robot, avoiding the high cost of replacement.

## R1-173
How it works: The robot uses tactile sensors on its arms and cable to detect obstructions. When a blockage is sensed, it gently retracts the affected part and adjusts its path using mechanical joints.  
Why it works: Tactile feedback allows the robot to identify and bypass obstacles without computer processing. Mechanical adjustments enable it to navigate around jams.  
How it meets the restrictions: No computer is needed for basic navigation. Retracting and adjusting parts avoids damage and allows the robot to continue moving.

## R1-174
How it works: The robot uses a mechanical release mechanism that detaches the cable and arms when a force is detected. The mechanism is designed to snap off the cable and arms at a pre-determined weak point, similar to a lizard's tail.  
Why it works: The weak point allows for controlled detachment, preventing damage to the robot and pipe lining. The detachment is clean and quick, minimizing loss and allowing the robot to continue moving.  
How it meets the restrictions: The solution does not require a computer, uses no strong motors, and avoids damaging the pipe lining, adhering to all constraints.

## R1-175
How it works: The robot uses tactile sensors on its four side arms to detect obstructions. When a sensor detects a wedge, it triggers a mechanical release mechanism that disengages the arm and allows it to pivot away from the obstruction.  
Why it works: The release mechanism allows the robot to avoid getting stuck by adjusting its position when an obstacle is detected, using physical movement rather than computer processing.  
How it meets the restrictions: No computer is required for the mechanism, no strong motors are used, and it avoids damaging pipe linings.

## R1-176
How it works: The robot uses a segmented, flexible cable that can break apart at pre-determined weak points when stuck. Each segment has a controlled fracture point, allowing the robot to shed a segment instead of getting stuck.  
Why it works: The segmented cable breaks cleanly at designed weak points, freeing the robot without damaging the pipe or requiring external intervention.  
How it meets the restrictions: No computer is needed for the fracture mechanism, no stronger motors are required, and the solution is self-contained and cost-effective compared to the robot itself.

## R1-177
How it works: A mechanical release mechanism is attached to the robot and cable. When a wedge occurs, the robot triggers the release, allowing the cable to slip out and free the robot.  
Why it works: The release mechanism physically disengages the cable from the robot, preventing further wedging and allowing the robot to move freely.  
How it meets the restrictions: It requires no computer, avoids damage to pipes, and is cost-effective compared to the robot itself.

## R1-178
How it works: The robot uses tactile sensors on its four side arms to detect obstructions. When a sensor detects a wedge, it triggers a mechanical release mechanism that disengages the arm and allows it to reset.  
Why it works: The sensors provide real-time feedback without requiring a computer, enabling the robot to respond to physical obstructions. The release mechanism ensures the robot can reset and continue moving.  
How it meets the restrictions: No computer is needed, no strong motors are used, and the solution is cost-effective, using simple mechanical components instead of expensive robotics.

## R1-179
How it works: The robot is equipped with retractable, frictionless rollers that guide the cable along the pipe. If the cable gets stuck, the rollers allow the robot to slide freely, preventing it from being wedged.  
Why it works: The rollers reduce friction, enabling the robot to move even when the cable is jammed, allowing it to free itself without relying on the computer.  
How it meets the restrictions: The solution uses simple mechanical components, no computer required, and avoids damaging the pipe or requiring expensive repairs.

## R1-180
How it works: The robot uses a self-releasing mechanical clip on its cable and arms. When stuck, the clip releases the cable or arm, allowing it to detach and fall back through the pipe.  
Why it works: The clip is designed to release under tension, mimicking the lizard's tail breakage. This allows the robot to lose a part (cable or arm) to escape, rather than being trapped.  
How it meets the restrictions: No computer is needed for the release mechanism, no damage is done to the pipe, and the solution is cost-effective by recovering a part rather than replacing the entire robot.


---
# 题 A06
**Problem** A microphone in a machine tool should pick up the faint crackle of a tool that is about to break. The machine's own axis movements produce noise that is far louder. This noise is nearly the same each time the same movement command is given, but it changes slowly over the weeks. No second microphone can be fitted, the machine cannot be made quieter, and the crackle covers the same frequencies as the noise. The control signals of the axes are available.

**Pass requires** Learn the typical noise waveform for each movement command, use the command signal to predict it, subtract it from the microphone signal, examine the remainder, and keep updating the learned noise slowly.

**Fails if** Relies on frequency filtering, a second microphone, quieter machine, or simple loudness threshold; no use of commands to predict noise.

**Target mechanism, for reference** Learn the typical noise waveform for each movement command, use the command signal to predict it, subtract it from the microphone signal, examine the remainder, and keep updating the learned noise slowly.

## R1-181
How it works: Use the control signals of the axes to time-align the microphone to capture the crackle when it occurs.  
Why it works: The crackle occurs at specific times relative to the machine's movements, which are predictable from the control signals. By aligning the microphone's sampling with these events, the faint crackle can be isolated from the steady, louder noise.  
How it meets the restrictions: No additional microphone is needed, the machine is not modified, and the solution works within the same frequency range as the crackle and noise.

## R1-182
How it works: Use the control signals to predict and subtract the noise pattern from the microphone signal.  
Why it works: The noise pattern is predictable and changes slowly, allowing it to be modeled and subtracted in real-time.  
How it meets the restrictions: No second microphone or noise reduction is needed; the solution uses available control signals and adapts to changing noise patterns.

## R1-183
How it works: Use a digital filter to subtract the predictable, slowly varying noise from the microphone signal. The filter adapts over time to the changing noise pattern.  
Why it works: The filter isolates the crackle by canceling out the dominant, predictable noise, which is nearly identical each time the same movement command is given.  
How it meets the restrictions: No second microphone is needed, the machine is not modified, and the solution works within the same frequency range as the crackle.

## R1-184
How it works: Use signal processing to subtract the predictable, slowly varying noise from the microphone signal.  
Why it works: The noise is consistent and changes slowly, allowing it to be modeled and subtracted in real-time.  
How it meets the restrictions: No additional microphones or modifications are needed, and the solution works with existing control signals.

## R1-185
How it works: Use a digital filter to subtract the predictable, slowly varying noise from the microphone signal.  
Why it works: The noise is consistent and changes slowly, allowing it to be modeled and canceled out.  
How it meets the restrictions: No second microphone or machine modification is needed; the solution uses available control signals and existing noise patterns.

## R1-186
How it works: Use the control signals of the axes to time-align the microphone to capture the crackle when it occurs.  
Why it works: The crackle occurs at specific times relative to the machine's movements, which are predictable from the control signals. By synchronizing the microphone's sampling with these signals, the faint crackle can be isolated from the steady, louder noise.  
How it meets the restrictions: No additional microphones or modifications are needed. The solution relies on existing signals and does not alter the machine's noise profile.

## R1-187
How it works: Use signal processing to subtract the predictable, slowly varying noise from the machine's axis movements.  
Why it works: The noise is consistent and changes slowly, allowing it to be modeled and removed, leaving the faint crackle detectable.  
How it meets the restrictions: No additional microphones or modifications are needed, and the solution works within the existing frequency range.

## R1-188
How it works: Use the control signals to predict and subtract the noise pattern from the microphone signal.  
Why it works: The noise pattern is predictable and changes slowly, so it can be modeled and subtracted in real-time.  
How it meets the restrictions: No second microphone or noise reduction is needed; the solution uses available control signals and adapts to changing noise patterns.

## R1-189
How it works: Use the control signals to predict and subtract the noise pattern from the microphone signal.  
Why it works: The noise pattern is predictable and changes slowly, allowing it to be modeled and subtracted in real-time.  
How it meets the restrictions: No additional microphones or modifications are needed, and the solution works within the same frequency range.


---
# 题 A09
**Problem** A radar must pause for one second at regular intervals to test itself. In the area, several other systems interfere at regular intervals. Their periods are whole numbers of seconds between 2 and 12, but nobody knows which of them are active, and they cannot be detected. If the pause falls together with an interference, the test fails. The pause interval must be a constant whole number of seconds between 20 and 24. The start times of the other systems are unknown. Even for the worst start times, and whichever systems are active, there should be as few coincidences as possible.

**Pass requires** Choose 23 seconds, with the reason that it is prime / shares no divisor with any period from 2 to 12, so coincidences are as rare as possible.

**Fails if** Any other interval, a random or varying interval, or no specific number.

**Target mechanism, for reference** Choose 23 seconds, with the reason that it is prime / shares no divisor with any period from 2 to 12, so coincidences are as rare as possible.

## R1-190
How it works: The radar uses a 23-second pause interval.  
Why it works: 23 is a prime number, making it incompatible with all interference periods (2–12). This minimizes overlap chances.  
How it meets the restrictions: 23 is a whole number between 20 and 24, and it cannot be divided by any smaller number in the interference range, ensuring minimal coincidences.

## R1-191
How it works: The radar uses a pause interval of 23 seconds. This interval is chosen because it is a prime number and does not divide any other interval between 2 and 12, minimizing overlap chances.  
Why it works: 23 is coprime with all numbers 2–12, ensuring minimal overlap with any interference period.  
How it meets the restrictions: 23 is a whole number between 20 and 24, and its prime nature ensures the fewest possible coincidences with unknown interference patterns.

## R1-192
How it works: The radar uses a 22-second pause interval, avoiding overlaps with interference periods. It also includes a 1-second buffer before and after each pause.  
Why it works: 22 is chosen because it is coprime with all interference periods (2–12), minimizing overlap chances. The buffer ensures no interference can align with the pause edge.  
How it meets the restrictions: The pause is a whole number between 20–24, and the buffer ensures no interference coincides with the pause, satisfying all constraints.

## R1-193
How it works: The radar uses a pause interval of 23 seconds. This interval is chosen because it is a prime number and does not share factors with any numbers between 2 and 12, minimizing overlap chances.  
Why it works: 23 is coprime with all numbers 2–12, reducing the probability of coinciding with interference.  
How it meets the restrictions: 23 is a whole number between 20 and 24, and its coprimality ensures minimal overlap with unknown interference patterns.

## R1-194
How it works: The radar uses a 22-second pause interval, testing against all possible interference periods (2–12 seconds) using modular arithmetic to ensure no overlap.  
Why it works: 22 is chosen because it is coprime with all numbers 2–12, minimizing overlap chances.  
How it meets the restrictions: 22 is within 20–24, and modular checks ensure no interference coincides with the pause.

## R1-195
How it works: The radar uses a 22-second pause interval, testing against all possible interference periods (2–12 seconds) using modular arithmetic to ensure no overlap.  
Why it works: 22 is chosen because it is coprime with all numbers 2–12, minimizing overlap chances.  
How it meets the restrictions: 22 is a whole number between 20–24, and calculations ensure no interference coincides with the pause.

## R1-196
How it works: Use a 23-second pause interval.  
Why it works: 23 is a prime number between 20 and 24, minimizing overlap with interference cycles (2–12). It cannot be divided by any smaller number, ensuring minimal coincidences.  
How it meets the restrictions: 23 is a whole number between 20 and 24. Its primality ensures it aligns with fewer interference cycles, reducing test failures.

## R1-197
How it works: The radar uses a pause interval of 23 seconds. This interval is chosen because it is a prime number and does not divide any other interval between 2 and 12, minimizing overlap chances.  
Why it works: 23 is coprime with all numbers 2–12, ensuring minimal overlap with any interference period.  
How it meets the restrictions: 23 is a whole number between 20 and 24, and its prime nature ensures the fewest possible coincidences with unknown interference patterns.

## R1-198
How it works: The radar uses a 23-second pause interval.  
Why it works: 23 is a prime number between 20 and 24, ensuring it doesn't align with any interference cycles (2–12) except once every 23×cycle years.  
How it meets the restrictions: 23 is within 20–24, and its primality minimizes overlap with other systems' intervals.


---
# 题 A03
**Problem** A factory distributes coolant through a dense mesh of 200 small channels, each with its own motorized throttle. Which machines need coolant changes from month to month. Pumping costs are too high because all throttles stand half open. Engineers want the mesh to turn by itself into a few wide routes to the machines in use. There is no central computer and no list of active machines. Each throttle can only sense the flow through its own channel. Machines that are switched off take no coolant.

**Pass requires** Required: each throttle opens further when its own flow is high and closes when its own flow is low (local rule), so that main routes emerge. Optional: minimum opening or periodic reopening.

**Fails if** Uses central control or knowledge of active machines; or closes throttles with high flow / equalizes flow.

**Target mechanism, for reference** Required: each throttle opens further when its own flow is high and closes when its own flow is low 

## R1-199
How it works: Each throttle adjusts its opening based on flow sensor data, prioritizing channels with higher flow. Over time, this creates wider paths through the mesh for active machines.  
Why it works: Higher flow indicates active machines, so throttles naturally open to reduce pressure, forming wider routes.  
How it meets the restrictions: No central computer or list; each throttle acts locally based on flow, ensuring no external control or data storage.

## R1-200
How it works: Each throttle adjusts its opening based on local flow sensing, mimicking the seed's independent decision to sprout. When a machine is in use, it draws more coolant, signaling nearby throttles to open wider, creating wider routes.  
Why it works: This decentralized, self-organizing system replicates the natural process of seeds deciding independently, leading to efficient coolant distribution over time.  
How it meets the restrictions: No central computer or list is needed; each throttle acts locally, adjusting only based on its own flow data.

## R1-201
How it works: Each throttle adjusts its opening based on local flow sensing, mimicking the seed's self-regulation. When a machine is in use, it creates a flow signal that attracts neighboring throttles to open, forming wide routes.

Why it works: Flow signals propagate through the mesh, guiding throttles to open in response to activity, similar to seeds waking based on rain. This decentralized approach optimizes coolant distribution.

How it meets the restrictions: No central computer or list is needed. Each throttle acts locally, sensing flow and adjusting independently, ensuring no external control. Inactive machines do not contribute to flow, keeping throttles half open by default.

## R1-202
How it works: Each throttle adjusts its opening based on local flow sensing, mimicking the seed's self-regulating behavior. When a machine is in use, it creates a flow signal that attracts neighboring throttles to open, forming wide routes.

Why it works: Flow signals propagate through the mesh, guiding throttles to open in response to usage, similar to seeds waking based on rain. This decentralized approach creates efficient coolant paths without central control.

How it meets the restrictions: No central computer or list is needed. Each throttle acts independently, sensing flow and adjusting without external input, ensuring compliance with all constraints.

## R1-203
How it works: Each throttle adjusts its opening based on flow sensing, widening when flow is strong and narrowing when flow is weak.  
Why it works: High flow indicates active machines, causing vessels to widen and redirect coolant efficiently. Low flow signals inactive machines, narrowing and closing channels.  
How it meets the restrictions: No central control or list; each throttle acts locally based on flow, adapting autonomously to machine demand.

## R1-204
How it works: Sensors in each throttle detect flow rate. Higher flow indicates an active machine. Throttles adjust their position to redirect more flow to high-flow channels, creating wider paths.  
Why it works: Machines use more coolant when active, so higher flow signals active use. Redirecting flow concentrates coolant where needed, reducing pumping costs.  
How it meets the restrictions: No central computer or list required. Each throttle acts locally based on flow, no communication needed. Machines off have no flow, so no adjustment.

## R1-205
How it works: Throttles adjust their flow based on local flow sensing, redirecting coolant to areas with higher flow, indicating active machines.  
Why it works: Higher flow signals active machines, guiding coolant to needed areas via self-optimizing flow dynamics.  
How it meets the restrictions: No central control, no list of machines, and each throttle acts independently based on local flow data.

## R1-206
How it works: Each throttle adjusts its opening based on flow sensed, widening where flow is strong and narrowing where it is weak.  
Why it works: Strong flow indicates high demand, so widening vessels directs more coolant to active machines. Weak flow signals low demand, narrowing vessels saves energy.  
How it meets the restrictions: No central control or list of machines; each throttle acts locally based on flow, adapting without external input.

## R1-207
How it works: Each throttle adjusts its opening based on flow sensed, widening where flow is high and narrowing where it is low.  
Why it works: High flow indicates active machines, causing vessels to widen and direct more coolant. Low flow causes narrowing and closure, reducing unnecessary flow.  
How it meets the restrictions: No central control or list; each throttle acts locally based on flow, adapting autonomously to machine demand.


---
# 题 C01
**Problem** Robots patrol a hall of 300 floor tiles. Each robot marks every tile it crosses with fluorescent ink, but nozzles are worn, so the amount of ink varies greatly and unpredictably. A robot arriving at a junction should turn to the tile that was visited longest ago. Robots have no clock, radio or memory of other robots, and tiles contain no electronics. Any inks may be used, and robots carry a color sensor. Before marking a tile, a robot wipes off all older ink. All tiles have been marked at least once.

**Pass requires** Mark with two inks in a fixed proportion that fade at different speeds and compare the ratio (not the brightness); the tile with the least fast-fading ink relative to the slow one was visited longest ago.

**Fails if** Uses brightness of one ink, timestamps, clocks, communication, or repairs the nozzles.

**Target mechanism, for reference** Mark with two inks in a fixed proportion that fade at different speeds and compare the ratio 

## R1-208
How it works: Robots use a color sensor to detect the ratio of two inks, mimicking the veil snail's dual-scent system. They apply two inks in fixed proportions, one fading quickly, one lasting longer. Before marking, they wipe older ink, ensuring only the most recent ink remains.

Why it works: The ratio of inks indicates the time since the last visit, guiding robots to the oldest marked tile.

How it meets the restrictions: No clocks or memory, uses only color sensors and inks, no electronics, and follows the rule of wiping older ink before marking.

## R1-209
How it works: Robots use color sensors to detect the oldest ink by its color, wiping older ink before marking.  
Why it works: Older ink is uniquely colored, allowing robots to identify and remove it, ensuring the most recent mark is preserved.  
How it meets the restrictions: No clocks or memory required; inks are manually applied and wiped, adhering to no electronics or communication.

## R1-210
How it works: Robots use a color sensor to detect the ratio of two inks, mimicking the veil snail's dual-scent system. They apply two inks in fixed proportions, one fading quickly, one lasting longer. Before marking, they wipe old ink, ensuring only the most recent mark is visible.

Why it works: The ratio of inks indicates the time since the last visit, guiding robots to the oldest marked tile. The fading ink acts as a temporary marker, while the lasting ink serves as a reference.

How it meets the restrictions: No clocks or memory required. Inks are applied and wiped as needed. Robots use only color sensors and existing inks, complying with all constraints.

## R1-211
How it works: Robots use color sensors to detect the most recently marked tile by identifying the color with the highest contrast, assuming each tile is marked with a unique color.  
Why it works: Unique colors allow robots to identify the tile visited longest ago, as the most recent mark would have overwritten older ink.  
How it meets the restrictions: No clocks, memory, or communication are needed. Colors are used instead of electronics, and robots follow the rule of turning to the oldest marked tile.

## R1-212
How it works: Robots use color sensors to detect ink color, prioritizing the oldest ink by its hue. They wipe old ink before marking, ensuring only the longest-ago tile is chosen.  
Why it works: Oldest ink is visually distinct, allowing robots to identify the most recently unmarked tile. Wiping ensures no interference.  
How it meets the restrictions: No clocks or memory needed. Uses only ink and sensors, no electronics. All tiles are marked, as robots always choose the oldest tile.

## R1-213
How it works: Robots use color sensors to detect ink color, prioritizing the oldest ink by its hue. They wipe older ink before marking, ensuring only the most recently marked tile is visible.  
Why it works: The oldest ink is visually distinct, guiding robots to the least recently marked tile. Wiping ensures clarity, and the process repeats, creating a wave-like pattern.  
How it meets the restrictions: No clocks or memory; relies on visual cues only. Inks are used as markers, and robots follow a deterministic pattern based on ink age.

## R1-214
How it works: Robots use color sensors to detect ink layers, prioritizing tiles with the oldest ink. They wipe older ink before marking, ensuring the most recently marked tile is highlighted.  
Why it works: The oldest ink indicates the tile was last visited, guiding robots to the least recently marked tile, simulating a "longest ago" decision.  
How it meets the restrictions: No clocks or memory required; uses only color sensors and ink wiping, compliant with no electronics and no communication.

## R1-215
How it works: Robots use a color sensor to detect the ratio of two inks, mimicking the veil snail's dual-scent system. They apply two inks in fixed proportions, one fading quickly, one lasting longer. Before marking, they wipe older ink.  
Why it works: The robot prioritizes the tile with the oldest ink, ensuring it always turns to the longest-unmarked tile. The ratio guides decision-making without needing clocks or memory.  
How it meets the restrictions: No external devices, no electronics, no memory. Inks are applied and wiped as needed, adhering to the rules.

## R1-216
How it works: Robots use color sensors to detect the most recently marked tile by identifying the color with the highest contrast, assuming each tile is marked with a unique color.  
Why it works: Unique colors allow robots to identify the tile visited longest ago, as older ink fades over time.  
How it meets the restrictions: No clocks, memory, or communication are needed; color sensors and simple marking mechanisms suffice.
