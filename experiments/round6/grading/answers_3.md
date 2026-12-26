# Blind grading, part 3 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U18
PROBLEM
A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.

PASS CRITERIA
Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.

FAILS IF
Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.

=== Q481 ===
How it works: Use a machine to print and test 100 nozzles daily, selecting the top few for reproduction. Each new nozzle is slightly modified from the best ones, mimicking natural selection.  
Why it works: This process, like evolution, finds optimal shapes through random variation and selective breeding, efficiently narrowing down the best solutions.  
How it meets the restrictions: It avoids exhaustive calculations, uses only 100 shapes per day, and leverages automated testing to find effective nozzles quickly.

=== Q482 ===
How it works: Use a machine to print and test 100 random nozzle shapes daily, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: Avoids exhaustive calculation, uses automation, and focuses on incremental improvement.

=== Q483 ===
How it works: Use genetic algorithms to evolve nozzle shapes based on spray performance. Start with the first 100 nozzles, select top performers, and combine their features to create new designs. Repeat over generations to refine the best shape.

Why it works: Genetic algorithms mimic natural selection, efficiently exploring the design space without exhaustive testing. They focus on promising candidates, avoiding the combinatorial explosion of trying all possibilities.

How it meets the restrictions: It avoids brute-force testing, uses available measurement data, and leverages the machine's ability to evaluate nozzles quickly.

=== Q484 ===
How it works: Use genetic algorithms to evolve nozzle shapes based on spray performance. Start with the first 100 nozzles, select top-performing ones, and combine their features to create new designs. Repeat over generations to improve performance.

Why it works: Genetic algorithms mimic natural selection, efficiently exploring the design space without exhaustive testing. They focus on promising areas, finding optimal solutions faster than random trials.

How it meets the restrictions: It avoids brute-force testing, uses existing measurements, and fits within the machine's capability to evaluate and modify nozzles.

=== Q485 ===
How it works: Use the machine to print and test random nozzles, selecting the best few each day. Repeat this process, allowing small random changes in the thirty numbers each generation.  
Why it works: This mimics natural selection, where only the best-performing nozzles are allowed to "reproduce," gradually improving the design through small, random variations.  
How it meets the restrictions: It avoids exhaustive testing, uses the machine efficiently, and relies on measured performance rather than theoretical calculation.

=== Q486 ===
How it works: Use genetic algorithms to evolve nozzle shapes based on spray performance. Start with the first 100 nozzles, rank them, and breed the top performers to create new designs. Mutate and select over generations.  
Why it works: Genetic algorithms efficiently explore design space by mimicking natural selection, focusing on promising areas without exhaustive testing.  
How it meets the restrictions: Avoids brute-force testing, uses available measurement data, and leverages automation for rapid evolution.

=== Q487 ===
How it works: Use random changes on the thirty numbers to generate new nozzle shapes. Print and test the best few from each batch.  
Why it works: Random changes explore the design space efficiently, while testing only the best finds optimal shapes without exhaustive trials.  
How it meets the restrictions: Limits printing to 100 per day, avoids impossible calculations, and uses measured spray performance to guide selection.

=== Q488 ===
How it works: Use the machine to print and test hundred random nozzles daily, selecting the best few to produce the next generation with small random changes to the thirty numbers.  
Why it works: Mimics natural selection, gradually improving the spray performance through iterative refinement.  
How it meets the restrictions: Avoids exhaustive testing, uses available resources efficiently, and adheres to the machine's capacity.

=== Q489 ===
How it works: Use random changes on the thirty numbers to generate new nozzle shapes. Print and test the best few from each batch.  
Why it works: Random changes explore the design space efficiently, while testing only the best finds optimal shapes without exhaustive trials.  
How it meets the restrictions: Limits printing to 100 per day, avoids impossible calculations, and uses measured spray performance to select top nozzles.

=== Q490 ===
How it works: Use random changes on the thirty numbers to generate new nozzle shapes. Print and test the top hundred, selecting the best measured spray.  
Why it works: Random changes explore the design space efficiently, finding slightly better solutions without exhaustive testing.  
How it meets the restrictions: Limits trials to 100 per day, avoids impossible calculations, and uses available printing and measuring capabilities.

=== Q491 ===
How it works: Use a machine to print and test nozzles randomly, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where slight variations lead to better performance over generations.  
How it meets the restrictions: Avoids exhaustive testing, uses randomness and selection to find optimal shapes efficiently.

=== Q492 ===
How it works: Use the machine to print and test hundred random nozzles daily, selecting the best few to produce the next generation with small random changes to the thirty numbers.  
Why it works: Evolutionary process mimics natural selection, where small random changes lead to better performance over generations.  
How it meets the restrictions: Avoids exhaustive testing, uses available machine capabilities, and focuses on improving spray quality through iterative refinement.


---
# U72
PROBLEM
A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.

PASS CRITERIA
Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)

FAILS IF
Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.

=== Q493 ===
How it works: Install a flexible, pressure-balanced inner chamber that can expand and contract to maintain buoyancy.  
Why it works: The chamber adjusts to water level changes and hole size, keeping the barge afloat by redistributing weight and maintaining pressure equilibrium.  
How it meets the restrictions: No external repairs or modifications needed; works with any hole size, and allows for internal load rearrangement.

=== Q494 ===
How it works: The barge is divided into dry compartments by watertight walls, each capable of holding half the barge's interior. If a hole appears, the affected compartment is sealed off, and the rest remain dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, allowing the barge to stay afloat even with a hole.  
How it meets the restrictions: The design uses no pumps, robots, or thicker hulls. Compartments are arranged to hold half the load, ensuring stability even with a hole.

=== Q495 ===
How it works: The barge is divided into dry compartments separated by watertight walls. If a hole appears, water enters only one compartment, leaving others dry.  
Why it works: The tree’s structure, with chambers and walls, shows that isolated sections can resist damage. By isolating parts, water is contained, preventing total submersion.  
How it meets the restrictions: Compartments avoid needing pumps or thickening the hull. The barge carries half its load, so flooded compartments remain manageable. Walls ensure water stays within bounds, even with any hole.

=== Q496 ===
How it works: The barge is filled with water to the brim, making it neutrally buoyant. Any hole allows water in but is balanced by the added weight of the water, keeping the barge afloat.  
Why it works: The barge’s weight equals the weight of the water it displaces, so a hole doesn’t affect buoyancy. Water fills the hole and balances the load.  
How it meets the restrictions: No pumps, robots, or thickening are needed. The load is half the barge’s capacity, and the water fills the hole without affecting stability.

=== Q497 ===
How it works: The barge is divided into multiple sealed compartments, each filled with a flexible, pressure-resistant material that can expand and fill any hole. When a hole appears, the material fills it, maintaining buoyancy.  
Why it works: The material expands to fill the hole, preventing water from entering and maintaining the barge's integrity. The compartments isolate the damage, so one hole doesn't compromise the whole structure.  
How it meets the restrictions: The solution uses no pumps, robots, or thickening materials. It relies on flexible, expandable compartments that can handle any hole size without exceeding the barge's load capacity.

=== Q498 ===
How it works: The barge is divided into dry compartments separated by watertight walls. If a hole appears, water enters only one compartment, leaving others dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, keeping the rest of the barge afloat.  
How it meets the restrictions: Compartments are dry, water enters only one, and the barge can still carry half its load without sinking.

=== Q499 ===
How it works: The barge is divided into multiple sealed compartments, each containing a flexible, pressure-balanced chamber filled with a dense, incompressible material. If a hole appears, the chamber containing the hole is isolated and the material fills the void, maintaining structural integrity.

Why it works: The incompressible material fills the hole and balances internal pressure, preventing water from entering and maintaining the barge's buoyancy.

How it meets the restrictions: The solution uses no pumps, repair robots, or thickening materials. It divides the interior as needed and works with any hole size.

=== Q500 ===
How it works: The barge is divided into dry compartments by watertight walls, each capable of holding half the barge’s interior. If a hole appears, only the compartment containing the hole fills with water, while others remain dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, maintaining buoyancy. The barge’s load is distributed to keep the dry compartments filled, ensuring stability.  
How it meets the restrictions: The design avoids pumps and thickening the hull. It allows the barge to stay afloat even with a hole, as only part of the interior is flooded, and the load is managed to balance the compartments.

=== Q501 ===
How it works: The barge is filled with a flexible, water-tight, compressible material that expands to fill any hole. This material is placed in compartments that can be sealed off from each other.  
Why it works: The compressible material fills the hole without adding significant weight, and sealed compartments prevent water from spreading.  
How it meets the restrictions: The solution uses no pumps, robots, or thicker hulls. It works with any hole size and allows for internal division and arrangement.

=== Q502 ===
How it works: The barge is divided into dry compartments separated by watertight walls. If a hole appears, water enters only one compartment, leaving others dry.  
Why it works: The tree’s structure, with chambers and walls, shows that isolated sections can prevent total submersion. Watertight walls contain water to one area.  
How it meets the restrictions: Compartments avoid needing pumps or thickening the hull. The barge carries half its load, so flooded compartments remain manageable. Walls ensure water stays isolated, allowing safe transport even with any hole.

=== Q503 ===
How it works: The barge is divided into sealed, independent compartments, each filled with a flexible, pressure-resistant material that can expand and contract. When a hole appears, the material in the affected compartment expands to seal the hole, maintaining internal pressure and preventing water from entering.

Why it works: The flexible material adapts to the hole's size and shape, creating a temporary but effective seal. The compartmentalization ensures that one hole doesn't compromise the entire barge.

How it meets the restrictions: The solution uses no pumps, robots, or thickening materials. It relies on flexible, expandable material and compartmentalization, which are within the allowed constraints.

=== Q504 ===
How it works: The barge is divided into dry compartments by watertight walls, each sealed and filled with a self-sealing material. If a hole appears, the affected compartment fills with water, but the rest remain dry.  
Why it works: Watertight walls prevent water from spreading beyond the flooded compartment, and the self-sealing material minimizes water ingress. The dry compartments keep the barge afloat.  
How it meets the restrictions: The solution uses no pumps, repair robots, or thicker hulls. The barge carries only half its interior's load, and the compartments can be arranged as needed.


---
# U79
PROBLEM
In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.

PASS CRITERIA
Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.

FAILS IF
Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.

=== Q505 ===
How it works: A series of microchannels are etched into the panel's surface to create capillary action. Water drops are drawn into the channels by surface tension.  
Why it works: Capillary action uses the panel's water-repellent surface and the contact angle of water to pull the drops along the channels toward the outlet.  
How it works: The microchannels are designed to guide the drops without mechanical parts, using only surface tension and the panel's properties.

=== Q506 ===
How it works: Fine wettable channels are etched into the panel surface to guide water drops toward the central outlet. Connected network from everywhere on the panel ensures all areas can direct fluid to the outlet.  
Why it works: The wettable channels create capillary action, naturally drawing water toward the outlet due to surface tension. The panel’s surface is modified to be wettable where needed, allowing fluid to flow without external power.  
How it works: No pumps, electricity, or moving parts are used. The design relies on capillary forces and a carefully structured network to move fluid to the outlet regardless of initial drop location.

=== Q507 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the natural flow of water in narrow spaces to move drops toward the outlet.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The panel is modified with wettable channels, allowing fluid to move by itself via capillary forces in microgravity.

=== Q508 ===
How it works: A series of microchannels are etched into the panel's surface to create capillary action. Water drops are drawn into the channels by the difference in surface tension between the water and the panel.

Why it works: Capillary action uses the panel's hydrophobic properties and the water's surface tension to move the drops without external energy or mechanical parts.

How it meets the restrictions: No pumps, electricity, or moving parts are used. The panel remains smooth and water-repellent, adhering to all constraints.

=== Q509 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the panel's water-repellent surface to guide liquid via surface tension.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The channels are permanent, and the solution works in zero gravity.

=== Q510 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel is modified to allow fluid movement via natural capillary forces.

=== Q511 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the panel is modified to allow fluid movement via surface texture.

=== Q512 ===
How it works: Fine wettable channels are etched into the panel surface to guide water drops toward the central outlet. Connected network from everywhere on the panel ensures all areas can direct fluid to the outlet.  
Why it works: The wettable channels create capillary action, drawing water toward the outlet due to surface tension. The central outlet captures the fluid regardless of initial drop location.  
How it works: No pumps, electricity, or moving parts are used. The panel surface is modified but remains smooth and water-repellent overall, meeting all restrictions.

=== Q513 ===
How it works: A pattern of microchannels is etched into the panel's surface, creating capillary action that draws water toward the center.  
Why it works: Capillary action uses the adhesive forces between water and the microchannel walls to pull water toward the outlet.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel remains smooth and water-repellent, ensuring only capillary forces act on the drops.

=== Q514 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the panel is modified to allow fluid movement via surface texture.

=== Q515 ===
How it works: Fine wettable channels are etched into the panel surface to guide water drops toward the central outlet. Connected network from everywhere on the panel ensures all areas can direct fluid to the outlet.  
Why it works: The wettable channels create capillary action, drawing water toward the outlet due to surface tension. The panel’s surface is modified to be wettable where needed, allowing controlled fluid movement.  
How it works: No pumps, electricity, or moving parts are used. The design relies on capillary forces and a carefully engineered network to move fluid naturally.

=== Q516 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the natural flow of water in narrow spaces to move drops toward the outlet.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The channels are etched into the panel, allowing liquid to flow by itself via capillary action.


---
# U48
PROBLEM
A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.

PASS CRITERIA
Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.

FAILS IF
Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)

=== Q517 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The solution uses natural drying and surface properties, adhering to time and method constraints.

=== Q518 ===
How it works: Use a thin, hydrophobic tape to collect the glass particles by placing the drop on the tape and allowing surface tension to draw the particles onto the tape.  
Why it works: The hydrophobic surface repels water but attracts the glass particles, which are non-polar and may interact with the tape.  
How it works: The tape is placed on a flat surface, and the drop is allowed to spread, drawing the particles onto the tape due to capillary action and surface tension.

=== Q519 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves guide the particles into a narrow line as the water dries, leveraging surface tension and evaporation to concentrate them.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The process is passive, and the particles remain non-sticky and non-sinking.

=== Q520 ===
How it works: Use a thin, electrically conductive membrane stretched over a container with the water drop. Apply a voltage to create an electric field that aligns the glass particles. The aligned particles form a visible line.  
Why it works: The electric field induces polarization in the glass particles, causing them to align along the field direction, creating a visible line when viewed under light.  
How it works: The method uses only electric fields, avoiding centrifuges, filters, and other methods. It does not require physical contact or time-consuming processes, meeting all restrictions.

=== Q521 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The solution relies on surface properties and natural drying, adhering to time and method constraints.

=== Q522 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or magnets are used. The solution uses natural drying and surface properties, adhering to time and method constraints.

=== Q523 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves create channels that guide the particles into a narrow line as the water dries. The particles are evenly spaced due to the structured surface.  
How it works: The method uses only physical forces (capillary action and evaporation), avoiding centrifuges, filters, and external fields. The particles remain visible and non-sticky, meeting all constraints.

=== Q524 ===
How it works: Place the drop on a wettable surface with a fixed edge. As the water dries, the edge dries faster, creating a current that moves the glass particles toward the narrow visible line.  
Why it works: The drying current concentrates particles at the edge, where they align in a narrow line due to surface tension and particle interactions.  
How it works: The method uses natural drying, avoiding centrifuges, filters, and external fields, and works within the time limit and surface constraints.

=== Q525 ===
How it works: Use a thin, electrically conductive film coated with a hydrophobic layer. Place the water drop on the film, causing the particles to migrate toward the hydrophobic area due to surface tension. The particles align in a line as they cluster at the edge.

Why it works: Surface tension directs the particles to the hydrophobic region, where they gather and align. The electrically conductive film allows for controlled movement without external forces like centrifuges or magnets.

How it works: The method uses only surface tension and does not require external forces or equipment, meeting all restrictions.

=== Q526 ===
How it works: Place the drop on a textured surface with microscopic grooves. The glass particles, being tiny and non-sticky, will align along the grooves due to capillary action and surface tension.  
Why it works: The grooves guide the particles into a narrow line as the drop dries, leveraging natural forces without external devices.  
How it meets the restrictions: No centrifuges, filters, or electric fields are used. The method is passive, non-invasive, and allows for visible alignment within an hour.

=== Q527 ===
How it works: Place the drop on a wettable surface with a fixed edge. As the drop dries, current is caused by faster drying at the edge, creating a narrow visible line of collected glass particles.  
Why it works: The drying process concentrates particles at the edge due to evaporation rates, leading to close packing and visibility.  
How it works: The method uses natural drying, avoiding centrifuges, filters, and external fields, meeting all restrictions.

=== Q528 ===
How it works: Place the drop on a wettable surface with a fixed edge. As the drop dries, current is caused by faster drying at the edge, creating a narrow visible line of collected glass particles.  
Why it works: The drying process concentrates particles at the edge due to evaporation rates, while the wettable surface ensures controlled drying. The narrow line allows particles to lie close together, making them visible.  
How it meets the restrictions: No centrifuges, filters, or electric fields are used. The method relies on natural drying and surface properties, avoiding sticky particles and ensuring particles do not sink.


---
# U31
PROBLEM
A round measuring rod, as thick as a pencil, hangs from a boat into flowing water. It is to feel tiny water movements made by fish. But when the boat moves, the rod itself begins to tremble strongly, since eddies break away from it alternately left and right in a steady beat. The direction of flow changes all the time, so quickly that a streamlined fin or cover does not work, whether it is fixed or can swivel. The rod may not be made thicker, slower travel is impossible, and the trembling should be prevented at its source, not filtered out later.

PASS CRITERIA
Required: give the rod a shape that changes regularly along its length (wavy thickness, bulges, twisted ridge or spiral strake), so that the eddies break away at different times/places along the rod and do not act together; so the regular side force and trembling is greatly reduced. Thin added ridges, wires or bulges do not count as making the rod thicker.

FAILS IF
Filter or calculation afterward; thicker or stiffer rod only; slower boat; fixed or swiveling fin or streamlined cover; smooth uniform shape.

=== Q529 ===
How it works: Attach a flexible, wave-like strip to the measuring rod, mimicking the seal's whiskers.  
Why it works: The strip disrupts eddies by absorbing and redirecting water flow, preventing tremors.  
How it meets the restrictions: The strip is thin and flexible, not thickening the rod, and acts at the source, not filtering.

=== Q530 ===
How it works: Attach a flexible, damping sleeve around the rod to absorb and dissipate vibrations.  
Why it works: The sleeve reduces oscillations by converting mechanical energy into heat, minimizing tremors caused by water eddies.  
How it meets the restrictions: The sleeve is thin enough not to increase the rod’s thickness, allows for slow travel, and addresses vibrations at the source without altering the rod’s structure.

=== Q531 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal’s whiskers.  
Why it works: The varying thickness creates a natural resistance to eddies, disrupting their steady beat and reducing tremble.  
How it meets the restrictions: The rod remains round and thin, avoids thickening, and addresses tremble at the source without slowing travel.

=== Q532 ===
How it works: A trembling uniform rod with thickness that varies regularly along the rod is attached to the boat. The varying thickness disrupts the eddy formation, preventing them from pushing in a common beat.  
Why it works: The irregular thickness breaks the symmetry, disrupting the eddy pattern and reducing their synchronized push, thus minimizing tremble.  
How it meets the restrictions: The rod remains as thin as a pencil, allows slow travel, and prevents tremble at the source without increasing thickness.

=== Q533 ===
How it works: Attach a flexible, wave-like sleeve around the rod to mimic the seal's whiskers. The sleeve absorbs and dampens vibrations by flexing with the water flow.  
Why it works: The sleeve's flexible, undulating shape aligns with water currents, reducing turbulence and eddies that cause trembling.  
How it meets the restrictions: The sleeve is thin and lightweight, not thickening the rod. It directly addresses vibrations at the source without adding complexity.

=== Q534 ===
How it works: Attach a series of small, flexible dampers along the measuring rod to absorb and dissipate vibrational energy.  
Why it works: The dampers reduce the amplitude of vibrations by converting mechanical energy into heat, minimizing the rod's tremble.  
How it meets the restrictions: The dampers are lightweight and do not increase the rod's thickness, allowing for slow travel. They address the vibration at the source without altering the rod's design or flow conditions.

=== Q535 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal’s whiskers.  
Why it works: The varying thickness creates a natural resistance to eddies, disrupting their steady beat and reducing tremble.  
How it meets the restrictions: The rod remains thin and round, avoids thickening, and addresses tremble at the source without altering speed.

=== Q536 ===
How it works: Attach a flexible, segmented tube with internal chambers to the rod, filled with a viscous fluid. As water flows, the fluid moves within the chambers, dampening vibrations.  
Why it works: The viscous fluid absorbs and dissipates oscillations, preventing them from traveling up the rod. The segmented design allows for controlled fluid movement without obstructing water flow.  
How it meets the restrictions: The tube is thin and flexible, matching the rod’s size. It doesn’t add weight or thickness. It directly dampens vibrations at the source, not filtering them later.

=== Q537 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal's whiskers.  
Why it works: The varying thickness creates a natural flow resistance, disrupting the steady beat of eddies and reducing tremble.  
How it meets the restrictions: It doesn’t thickening the rod, avoids adding speed constraints, and addresses the issue at the source by altering the rod’s interaction with water.

=== Q538 ===
How it works: Attach a flexible, viscoelastic damping layer along the length of the rod.  
Why it works: The damping layer absorbs and dissipates vibrational energy, reducing tremors caused by water eddies.  
How it meets the restrictions: It doesn’t increase the rod’s thickness, doesn’t slow travel, and addresses vibrations at the source.

=== Q539 ===
How it works: A trembling uniform rod is wrapped with a flexible, tensioned band that absorbs and dampens oscillations.  
Why it works: The band redistributes energy from eddies, preventing them from creating a steady beat.  
How it meets the restrictions: The rod remains thin, allows slow travel, and stops tremble at the source without adding thickness.

=== Q540 ===
How it works: A trembling uniform rod with thickness that varies regularly along the rod is attached to the boat. The varying thickness disrupts the formation of eddies, preventing them from pushing in a common beat.  
Why it works: The regular variation in thickness breaks the symmetry of the rod, disrupting the consistent eddy formation that causes trembling. This prevents the steady beat of eddies.  
How it meets the restrictions: The rod remains as thin as a pencil, allowing slow travel. The solution prevents trembling at the source, not filtering it later.


---
# U60
PROBLEM
Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.

PASS CRITERIA
Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)

FAILS IF
Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.

=== Q541 ===
How it works: Robots follow predefined paths, with loaded ones staying center, empty ones swerving to sides.  
Why it works: Loaded robots stay steady, avoiding collisions; empty ones navigate around them, forming lanes naturally.  
How it meets the restrictions: No control center, no signals, no markings. Robots only react to immediate front obstacles, ensuring safe, uncontrolled flow.

=== Q542 ===
How it works: Robots use predefined paths, with loaded ones staying centered and empty ones swerving to the sides.  
Why it works: Loaded robots stay in the middle, avoiding collisions, while empty ones navigate around them, creating natural lanes.  
How it meets the restrictions: No control center, no signals, and no ground markings. Robots only respond to direct front obstacles, ensuring safe, self-organized traffic flow.

=== Q543 ===
How it works: Loaded robots go straight in the middle, while empty robots dodge to the side.  
Why it works: Loaded robots, being heavier and less maneuverable, stay in the center, allowing empty robots to navigate around them. This creates natural lanes without control systems.  
How it meets the restrictions: No signals, markings, or control centers are needed. Robots only perceive front-facing objects and load status, ensuring compliance with the problem constraints.

=== Q544 ===
How it works: Robots use a priority system where loaded ones have higher priority and yield to empty ones.  
Why it works: Loaded robots, being heavier, can't turn, so they yield to empty ones, which can maneuver around them.  
How it meets the restrictions: No control center, no signals, and no ground markings. Robots only act on direct perception, ensuring safe, continuous traffic flow.

=== Q545 ===
How it works: Loaded robots go straight in the middle, while empty robots dodge to the side.  
Why it works: Loaded robots, being heavier and less maneuverable, stay in the center, keeping traffic lanes clear. Empty robots, being faster, avoid collisions by moving to the sides.  
How it meets the restrictions: No control center, signals, or markings are needed. Robots only act on direct perception of others in front of them and whether they are loaded.

=== Q546 ===
How it works: Loaded robots stay in the middle lane, while empty robots take the side lanes. Loaded robots prioritize going straight, avoiding turns. Empty robots dodge to the side when they see a loaded robot ahead.

Why it works: Loaded robots, being heavier and less maneuverable, stay in the middle where traffic is most controlled. Empty robots, being faster, take side lanes to avoid collisions. This reduces head-on meetings and allows both directions to flow smoothly.

How it meets the restrictions: No control center, signals, or markings. Robots only use direct perception of front obstacles and load status. Lanes form naturally based on behavior, ensuring no external control is needed.

=== Q547 ===
How it works: Robots use onboard sensors to detect front-facing robots. Loaded robots prioritize yielding to empty ones, adjusting speed to avoid collisions. Empty robots accelerate to clear paths, creating flow.  
Why it works: Yielding behavior reduces conflicts, while speed adjustments maintain order. Loaded robots’ limited turning allows structured movement.  
How it meets the restrictions: No external signals or markings. Robots rely only on direct front-facing perception. Bidirectional flow is managed through natural yielding and speed adjustments.

=== Q548 ===
How it works: Robots use a priority system where loaded ones have higher priority and yield to empty ones.  
Why it works: Loaded robots, being heavier, can't turn, so they yield to empty ones, which can maneuver around them.  
How it meets the restrictions: No control center, signals, or markings; robots only act on direct perception.

=== Q549 ===
How it works: Robots use a priority system where loaded ones have higher priority and yield to empty ones.  
Why it works: Loaded robots, being heavier, can't turn, so they yield to empty ones, which can maneuver around them.  
How it meets the restrictions: No control center, no signals, and no ground markings. Robots only perceive directly in front of them, ensuring safe, unimpeded flow.

=== Q550 ===
How it works: Robots follow predefined paths, with loaded ones staying center, empty ones swerving to sides.  
Why it works: Loaded robots stay steady, empty ones dodge, creating lanes without control.  
How it meets the restrictions: No signals, no marking, robots only sense front and load status.

=== Q551 ===
How it works: Robots use simple sensors to detect front-facing obstacles and adjust speed accordingly. Loaded robots slow down when approaching an empty robot, allowing it to pass first. Empty robots yield to loaded ones to prevent collisions.

Why it works: This behavior mimics traffic rules, with empty robots prioritizing passage to clear paths for loaded ones. It relies on direct perception without external signals.

How it meets the restrictions: No control center, signals, or markings. Robots only perceive immediate front obstacles and load status, adhering to the problem constraints.

=== Q552 ===
How it works: Robots use onboard sensors to detect front-facing obstacles and adjust speed accordingly. Loaded robots slow down when approaching an empty robot, allowing it to pass first. Empty robots yield to loaded ones to prevent collisions.

Why it works: This behavior mimics traffic rules, with empty robots prioritizing passage to clear paths for loaded ones. It leverages natural instinct to avoid collisions and maintain flow.

How it meets the restrictions: No external control, signals, or markings. Robots rely only on direct front-facing perception, adhering to the no-control and no-marking constraints.


---
# U47
PROBLEM
A closed drum is filled with fine dry powder, and somewhere deep in it are ten hard lumps the size of walnuts. The lumps are about as dense as the powder. They have to be removed, but the powder may not be poured out, sieved, stirred, or made wet, since it is sensitive. The lid at the top can be opened, though only the uppermost layer can be reached. The drum may be moved from outside in any manner.

PASS CRITERIA
Required: shake/vibrate the drum up and down (repeated jolts); fine powder trickles into gaps beneath the large lumps, so they rise step by step to the top; there they are picked out through the lid.

FAILS IF
Pouring out, sieving, stirring, wetting; claiming the lumps sink; turning it upside down only once with no shaking.

=== Q553 ===
How it works: Shake the drum repeatedly to cause the dense lumps to rise toward the top.  
Why it works: The lumps, being denser than the powder, will settle lower, but repeated shaking moves them upward due to inertia.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is moved by shaking, and only the uppermost layer is accessed.

=== Q554 ===
How it works: Vibrate the drum at a frequency that matches the natural resonance of the lumps. This causes the lumps to oscillate and rise toward the top.  
Why it works: Resonance amplifies the vertical motion of the lumps, lifting them due to their density matching the powder, allowing them to rise and be accessed through the open lid.  
How it meets the restrictions: No powder is poured, sieved, or made wet. Vibration is safe for the sensitive powder, and the lid allows access to the upper layer where the lumps have risen.

=== Q555 ===
How it works: Shake the drum repeatedly to cause the dense lumps to rise toward the top. The lumps, being denser, will settle above the fine powder due to gravity. Once they reach the reachable upper layer, they can be removed.  
Why it works: The lumps are denser than the powder, so shaking causes them to migrate upward. This leverages gravity to separate the lumps from the powder without disturbing the powder.  
How it meets the restrictions: No powder is poured out, sieved, stirred, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed, complying with all constraints.

=== Q556 ===
How it works: Use a vacuum pump to create a partial vacuum inside the drum, reducing air pressure. This causes the powder to settle closer to the bottom, pushing the lumps downward.  
Why it works: Lower pressure forces the less dense powder to compress, sinking the denser lumps closer to the bottom where they can be accessed through the lid.  
How it meets the restrictions: No powder is poured, sieved, or wetted. The drum is moved as needed, and only the uppermost layer is accessed.

=== Q557 ===
How it works: Use a vacuum pump to create a partial vacuum inside the drum, reducing air pressure. This causes the powder to settle and the lumps to rise slightly.  
Why it works: Lower pressure makes the powder compact, pushing the lumps closer to the top.  
How it meets the restrictions: No powder is poured, sieved, or wetted. The lid is opened to retrieve the lumps.

=== Q558 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top due to their density and the motion-induced fluidization of the powder.  
Why it works: The lumps, being denser, will settle lower, but shaking creates turbulence that lifts them upward, allowing them to reach the accessible upper layer.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is moved (shaken) and the lid is opened to retrieve the lumps.

=== Q559 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, sink, but repeated shaking allows them to move upward through the powder, as described in the letter.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.

=== Q560 ===
How it works: Shake the drum vigorously to cause the lumps to rise toward the top due to their density.  
Why it works: The lumps are as dense as the powder, so shaking causes them to settle toward the top over time.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is moved (shaken), and only the uppermost layer is accessible.

=== Q561 ===
How it works: Use a vacuum pump to create a partial vacuum inside the drum, causing the powder to settle and the lumps to rise slightly.  
Why it works: The vacuum reduces air pressure, making the powder denser and the lumps more buoyant, allowing them to move upward.  
How it meets the restrictions: No powder is poured, sieved, or wetted; the lid is opened to remove the lumps directly.

=== Q562 ===
How it works: Shake the drum repeatedly to dislodge the lumps, allowing them to rise to the upper layer where they can be removed through the open lid.  
Why it works: The lumps, being denser than the powder, sink initially but are lifted by shaking. Once near the top, they can be manually removed without disturbing the powder.  
How it meets the restrictions: No powder is poured, sieved, or made wet. Only the upper layer is accessed, and the drum is moved as needed.

=== Q563 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, settle lower, but repeated shaking allows them to move upward, eventually reaching the top layer.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.

=== Q564 ===
How it works: Shake the drum repeatedly to cause the lumps to rise due to their density and size.  
Why it works: The lumps, being denser, sink, but repeated shaking allows them to move upward through the powder, as described in the letter.  
How it meets the restrictions: No powder is poured, sieved, or made wet. The drum is shaken, which is allowed, and only the uppermost layer is accessed.


---
# U63
PROBLEM
A guard robot must keep an eye on a wide square and be able to read name tags on it. Its computer can process only ten thousand image points at a time. If these are spread evenly over the entire square, no tag is legible. If they are concentrated on a small section, the robot misses everything else. More computing power and a second camera are ruled out. The camera can be turned quickly, and the distribution of the image points on the chip may be chosen freely.

PASS CRITERIA
Required: image points dense in a small central area and sparse/coarse over the wide rest; the coarse part detects movement or interesting things; then the camera turns quickly so that the dense center points there and reads the tag.

FAILS IF
More computing power, second camera; even distribution; sharp center with no wide coarse surroundings, or without turning toward the interesting place.

=== Q565 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, capturing images in rapid succession. Each image focuses on a small area, and the computer processes the most relevant points for each section.  
Why it works: By scanning in a grid, the robot ensures all areas are covered, and the computer can focus on the most relevant image points for each section, allowing legible name tags to be detected.  
How it meets the restrictions: It uses one camera, no extra computing power, and focuses image points on small sections, adhering to the processing limit and the need for a single camera.

=== Q566 ===
How it works: The robot focuses its camera on a small area where name tags are likely, using dense image points there. It quickly turns the camera to scan the wide square, using few image points in the surrounding areas.  
Why it works: Dense image points in the center ensure name tags are legible, while few image points in the surroundings allow the robot to detect movement in the coarse area.  
How it meets the restrictions: It uses only ten thousand image points, concentrates them where needed, and turns the camera quickly to cover the square.

=== Q567 ===
How it works: The robot uses a rapidly rotating camera to scan the square, dividing it into multiple sectors. Each sector is captured in quick succession, with image points focused on each sector轮流.  
Why it works: Rapid rotation ensures continuous coverage, while dynamic allocation of image points to sectors allows focused processing on potential tag areas without missing others.  
How it meets the restrictions: No additional computing power or cameras are needed. The camera's speed and adjustable image point distribution satisfy the processing limit and coverage requirements.

=== Q568 ===
How it works: The robot focuses its camera on a small section where name tags are likely, using dense image points there. It quickly turns to scan the rest of the square with few image points.  
Why it works: Dense points ensure name tags are legible, while sparse points cover the wide area, allowing the robot to detect movement without exceeding its processing limit.  
How it meets the restrictions: It uses only ten thousand image points, concentrates them where needed, and turns the camera quickly to scan the square.

=== Q569 ===
How it works: The robot scans the square in a grid pattern, focusing on dense image points in the center for name tags while using few image points over the wide surroundings. It turns the camera to the place where movement is noticed in the coarse area.  
Why it works: This approach concentrates processing on high-priority areas (name tags) and uses minimal resources for less critical regions, ensuring legibility without overloading the computer.  
How it meets the restrictions: It uses only ten thousand image points, avoids additional computing power, and leverages the camera’s quick turn capability to adjust focus dynamically.

=== Q570 ===
How it works: The robot divides the square into regions. It focuses image processing on dense areas (name tags) and scans sparse areas with quick camera turns.  
Why it works: Dense image points ensure legible name tags, while sparse areas are covered by rapid camera movement, balancing processing load.  
How it meets the restrictions: Uses only 10,000 image points, avoids extra computing power, and allows camera repositioning for efficient coverage.

=== Q571 ===
How it works: The camera uses a spatial light modulator to dynamically redistribute image points across the square, focusing on areas where name tags are likely.  
Why it works: This allows the robot to prioritize high-probability regions for detailed processing, ensuring legibility without overwhelming the computer.  
How it meets the restrictions: It uses no extra computing power or cameras, and the light modulator enables rapid, controlled redistribution of image points.

=== Q572 ===
How it works: The robot uses a rapidly rotating camera to scan the square, dividing it into multiple sectors. Each sector is captured in quick succession, with image points focused on each sector轮流.  
Why it works: By rotating the camera and focusing image points on different sectors, the robot can capture details in each area without overloading the processor.  
How it meets the restrictions: It uses no additional computing power or cameras, relies on fast rotation, and distributes image points efficiently across the square.

=== Q573 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, focusing on small sections sequentially.  
Why it works: By focusing on small, sharp areas, the robot can read name tags when they are in the focused region, while the rest remains in a rough sketch.  
How it meets the restrictions: It uses one camera, no extra computing power, and focuses within the 10,000 image points limit by scanning efficiently.

=== Q574 ===
How it works: The robot focuses its camera on a small area where name tags are likely, using dense image points. It quickly turns to scan the wide square, using few image points in the surrounding areas.  
Why it works: Dense image points in the center ensure name tags are legible, while sparse points in the periphery allow the robot to detect movement without overloading the computer.  
How it meets the restrictions: It uses only ten thousand image points, concentrates them where needed, and turns the camera quickly to cover the square efficiently.

=== Q575 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, capturing images in rapid succession. Each image focuses on a small section, and the computer processes the most relevant points in each section.  
Why it works: By scanning in a grid, the robot ensures all areas are covered, and the computer processes only the most relevant points, avoiding the need for excessive computation.  
How it meets the restrictions: The camera can be turned quickly, and the image points are concentrated in small sections, meeting the processing limit and ensuring legibility.

=== Q576 ===
How it works: The camera is turned to the dense image point area, focusing on the center where name tags are likely. Movement noticed in the coarse area triggers a rapid camera turn to scan the wide surroundings.  
Why it works: Concentrating image points on the tag area ensures clarity, while rapid camera turns cover the wide square without exceeding processing limits.  
How it meets the restrictions: Only one camera is used, processing ten thousand points at a time, with no additional computing power or cameras.


---
# U51
PROBLEM
Two sirens on two ships should have exactly the same pitch. They sound at about 440 vibrations per second, and the difference must be less than one vibration in five seconds. An assistant with ordinary hearing stands between them and can turn a screw on one of the sirens, which changes its pitch slightly. There are no measuring instruments, no computer, no tuning device, only a wristwatch. If the sirens sound one after the other, nobody can hear such a small difference.

PASS CRITERIA
Required: sound both sirens at the same time; the listener hears the loudness swelling and fading (beats), whose rate is equal to the difference in frequency; turn the screw until the swelling becomes slower and there are more than five seconds between beats, or it disappears.

FAILS IF
Comparison one after the other; measuring instruments; judging the pitch by feeling; beats interpreted wrongly (faster means closer).

=== Q577 ===
How it works: The assistant uses the wristwatch to time the interval between the two sirens. When the sirens sound simultaneously, the assistant listens for the beat frequency created by the slight pitch difference. By adjusting the screw on one siren, the assistant changes the pitch until the beat frequency is minimized, indicating the pitches are nearly identical.

Why it works: The beat frequency is the difference in frequencies of the two sirens. By listening for and minimizing this beat, the assistant ensures the pitches are nearly equal, meeting the requirement of less than one vibration in five seconds.

How it meets the restrictions: It uses only a wristwatch for timing and no instruments or computers, adhering to the constraints. The method relies on human hearing and simple mechanical adjustment, which is feasible with ordinary hearing.

=== Q578 ===
How it works: The assistant adjusts the screw on one siren to match the frequency of the other by listening for when the beats (interference patterns) disappear.  
Why it works: When two sounds have the same frequency, the beats cancel out, making the sound constant.  
How it meets the restrictions: No instruments or computers are used, and the adjustment is done by ear, meeting the no-measuring-instrument requirement.

=== Q579 ===
How it works: The assistant adjusts the screw on one siren until both sirens sound simultaneously, with their sirens sounding at the same time. The common tone swells and fades, and the assistant listens for the pitches getting closer. When the pitches are close, the assistant waits for more than five seconds between two swells to check if the difference remains less than one vibration.

Why it works: Synchronizing the sirens allows the assistant to detect pitch differences through timing and auditory cues. The swelling and fading create a rhythmic pattern that highlights pitch changes, making it easier to adjust the siren.

How it meets the restrictions: No instruments or computers are used. The assistant relies on a wristwatch to time the five-second interval, ensuring the difference is within the required limit.

=== Q580 ===
How it works: The assistant turns the screw to make both sirens sound simultaneously, listening for a stable, calm tone. If the pitches differ, the tone will swell and fade. The assistant adjusts until the tone remains steady.  
Why it works: When sirens have the same pitch, their sound combines into a stable tone. Differences cause fluctuations, which the assistant identifies by listening for consistency.  
How it meets the restrictions: The solution uses only hearing and a wristwatch to time the swell and fade, ensuring no instruments or technology are used.

=== Q581 ===
How it works: The assistant turns the screw to make both sirens sound simultaneously, listening for a steady, calm tone. When the tone is steady, the assistant stops.  
Why it works: When both sirens match, their sounds combine into a single, stable tone. If they don’t match, the tone swells and fades, indicating a pitch difference.  
How it meets the restrictions: The assistant uses only a wristwatch to time the steady tone, ensuring the difference is less than one vibration in five seconds.

=== Q582 ===
How it works: The assistant turns the screw to make both sirens sound simultaneously, listening for a stable, calm tone. When the tone is steady, the assistant stops.  
Why it works: When two tones are the same, they create a stable, unchanging sound. If they differ, the sound swells and fades. A steady tone indicates matching pitches.  
How it meets the restrictions: The assistant uses only a wristwatch to time the stable tone, ensuring the difference is less than one vibration in five seconds.

=== Q583 ===
How it works: The assistant uses the wristwatch to time the interval between the two sirens. When the sirens sound, the assistant listens for the beat frequency between them. If the pitch difference is too large, the assistant adjusts the screw on one siren until the beat frequency is less than one vibration every five seconds.

Why it works: The beat frequency is the difference in pitch between the two sirens. By adjusting the siren until the beat frequency is within the allowed range, the assistant ensures the pitches are nearly identical.

How it meets the restrictions: The solution uses only a wristwatch for timing and no measuring instruments, meeting the requirement of no computers or tuning devices. The assistant listens for the beat, which is audible, allowing them to adjust the siren without direct measurement.

=== Q584 ===
How it works: The assistant uses the wristwatch to time the interval between the two sirens. When the pitches are nearly equal, the time between the sirens' sounds remains consistent. If the pitches differ, the time between sounds changes slightly.  
Why it works: The difference in pitch affects the beat frequency, which is heard as a fluctuation in volume. By timing the interval, the assistant can detect when the beat frequency is minimized, indicating matching pitches.  
How it meets the restrictions: It uses only a wristwatch, no instruments, and relies on human hearing to detect the beat, adhering to the problem's constraints.

=== Q585 ===
How it works: The assistant adjusts the screw on one siren to match the frequency of the other by listening for beat frequencies.  
Why it works: Beat frequencies occur when two slightly different frequencies interfere, creating a pulsing sound. By adjusting the siren until the beat frequency is minimized, the assistant ensures the pitches are nearly identical.  
How it meets the restrictions: No instruments or computers are used, and the adjustment is done by ear, meeting the requirement of relying only on a wristwatch and hearing.

=== Q586 ===
How it works: The assistant adjusts the screw on one siren until both sirens sound simultaneously, with their sirens sounding at the same time. The common tone swells and fades, and the assistant listens for when the pitches get closer. If more than five seconds pass between two swells, the pitch difference is too large.  

Why it works: Synchronizing the sirens ensures the assistant can detect pitch differences through timing and auditory cues. The swelling and fading create distinct intervals, allowing the assistant to judge pitch alignment.  

How it meets the restrictions: No instruments or computers are used. The assistant relies on a wristwatch to time the swells and ensure the difference is less than one vibration in five seconds.

=== Q587 ===
How it works: The assistant adjusts the screw on one siren until both sirens sound simultaneously, with their sirens sounding at the same time. The common tone swells and fades, and the assistant listens for when the pitches get closer. If more than five seconds pass between two swells, the pitch difference is too large.  
Why it works: Synchronizing the sirens allows the assistant to detect pitch differences through timing and auditory cues. The swelling and fading create a rhythmic pattern that highlights pitch changes.  
How it meets the restrictions: No instruments or computers are used. The assistant uses a wristwatch to time the swells and ensure the difference is less than one vibration in five seconds.

=== Q588 ===
How it works: The assistant adjusts the screw on one siren to match the frequency of the other by listening for when the beat frequency becomes inaudible.  
Why it works: When two sounds are slightly different in frequency, they create a beat frequency that is audible. By adjusting the siren until the beat disappears, the assistant ensures the pitches are nearly identical.  
How it meets the restrictions: No instruments or technology are used, relying solely on human hearing and a wristwatch to time the beat frequency.


---
# U65
PROBLEM
A cart drives at constant speed along shelves and is to photograph the labels. The light is weak, so the camera must expose for half a second, and in this time the picture blurs because of the travel. The cart may neither stop nor go slower. Additional light, a more sensitive camera and subsequent calculation are ruled out. The camera sits on a rail on the cart, twenty centimeters long, on which a motor can push it quickly forward and backward.

PASS CRITERIA
Required: during the exposure the camera moves backward on the rail at the speed of the cart, so it stands still relative to the shelf; then it is quickly moved forward to the front end; repeat with next photo.

FAILS IF
Stopping or slowing, light, sensitive camera, calculation; camera fixed on the cart; moving the camera forward during exposure.

=== Q589 ===
How it works: The rail motor moves the camera back and forth along the 20 cm rail during the 0.5 second exposure, counteracting the cart's motion.  
Why it works: This motion cancels the cart's movement, keeping the camera still relative to the labels.  
How it meets the restrictions: The cart doesn't stop or slow, and no additional light or equipment is used.

=== Q590 ===
How it works: The camera moves backward on the rail at the same rate the cart moves forward, making the camera stationary relative to the shelf. During the 0.5-second exposure, the camera remains still, preventing blur.  
Why it works: By matching the cart's speed with the camera's rail movement, the camera stays still relative to the shelf, ensuring sharp images despite the cart's motion.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing is required, and the solution uses existing components without adding external light or equipment.

=== Q591 ===
How it works: The rail is attached to the cart, and the camera is moved back and forth on the rail at a speed that matches the cart's speed. This motion cancels out the cart's movement, keeping the camera steady relative to the labels.  
Why it works: The camera's movement along the rail compensates for the cart's forward motion, effectively freezing the scene during the 0.5-second exposure.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing is required, and no additional light or equipment is used.

=== Q592 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it appear stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick movement allows rapid repositioning without stopping the cart.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and no additional light or equipment is used.

=== Q593 ===
How it works: The rail motor moves the camera back and forth along the 20 cm rail during the 0.5 second exposure, counteracting the cart's movement.  
Why it works: This motion creates a stable image by balancing the cart's speed with the camera's oscillation, reducing blur.  
How it meets the restrictions: The cart doesn't stop or slow, and no additional light or equipment is used.

=== Q594 ===
How it works: The rail is synchronized with the cart's movement so that the camera moves backward at the same speed the cart moves forward. This cancels out the motion, keeping the camera still relative to the labels.  
Why it works: Relative motion is canceled, preventing blur during the 0.5-second exposure.  
How it meets the restrictions: No stopping, slowing, or additional light is needed; the rail allows precise, rapid movement without violating constraints.

=== Q595 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it appear stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot without stopping.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick return allows continuous operation without changing speed.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and no additional light or equipment is used.

=== Q596 ===
How it works: The camera moves backward on the rail at the same rate the cart moves forward, so the camera remains still relative to the shelf. The cart continues at constant speed, and the camera quickly returns to the front end between photos to capture the next image.  
Why it works: The camera's backward movement cancels the cart's forward motion, keeping the subject steady during the 0.5-second exposure.  
How it meets the restrictions: The cart doesn’t stop or slow, and no additional light or equipment is used.

=== Q597 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick return allows continuous operation without stopping.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and the solution uses existing components without additional light or equipment.

=== Q598 ===
How it works: The camera is mounted on a rail that can move quickly forward and backward. The rail is synchronized with the cart's movement so that the camera moves in the opposite direction of the cart's travel during the 0.5-second exposure. This counter-movement cancels the blur caused by the cart's motion.  

Why it works: By moving the camera in the opposite direction at the same speed as the cart, the relative motion between the camera and the labels is minimized, resulting in a sharp image.  

How it meets the restrictions: The cart cannot stop or slow down, but the camera's rail can move independently, allowing for blur cancellation without violating the cart's speed constraints.

=== Q599 ===
How it works: The camera moves backward on the rail at the same rate the cart moves forward, so the camera remains still relative to the shelf. The cart continues at constant speed, and the camera quickly returns to the front end between photos to capture the next image.  
Why it works: The camera's backward movement cancels the cart's forward motion, keeping the subject steady during the 0.5-second exposure.  
How it meets the restrictions: The cart doesn't stop or slow, and no additional light or equipment is used.

=== Q600 ===
How it works: The rail on the cart is aligned with the direction of motion. The camera is mounted on the rail, which moves at the same speed as the cart. The rail's motor moves the camera back and forth at a frequency that matches the frame rate of the camera, creating a stable image.  

Why it works: The back-and-forth motion of the camera on the rail compensates for the cart's movement, keeping the camera steady relative to the labels. This stabilizes the image despite the cart's motion.  

How it meets the restrictions: The solution does not stop or slow the cart, uses no additional light or camera, and operates within the cart's movement constraints.


---
# U44
PROBLEM
Seed trays in a remote mountain hut must be kept at 33 degrees for seven weeks, with a deviation of at most one or two degrees, although the weather changes. There is no electricity, no fuel, no fire, and no hot spring. Huge amounts of damp leaves and grass lie around the hut, as well as sand. A gardener is there all day, has a thermometer and a shovel, and nothing else to do.

PASS CRITERIA
Required: make a large heap of damp rotting leaves/grass, whose decay gives off heat, with the trays in or on it; check the temperature regularly; when too warm, open/remove cover or let air/heat out; when too cold, add cover (sand) or fresh material.

FAILS IF
Fire, electricity, fuel; heap without control of temperature; insulation only without source of heat.

=== Q601 ===
How it works: The gardener uses damp leaves and grass to insulate the seed trays, creating a thick layer to retain heat. Sand is piled around the trays to further insulate and absorb excess moisture. The thermometer monitors temperature, and the shovel helps adjust the insulation as needed.

Why it works: Insulation from leaves and sand minimizes heat loss, while the gardener's adjustments maintain the required temperature range. The natural materials provide thermal mass and moisture retention without external energy sources.

How it meets the restrictions: No electricity, fuel, or fire is used. Damp leaves, grass, and sand are available, and the gardener's tools and resources align with the constraints.

=== Q602 ===
How it works: Use damp leaves and grass as insulation to retain heat, and sand as a heat source. The gardener spreads the leaves around the trays and uses the shovel to mix sand with the leaves, creating a warm bed. A thermometer monitors temperature, and excess heat is released by allowing warm air to escape through gaps.

Why it works: Damp leaves and grass retain moisture and heat, while sand has high thermal mass to store and release heat. The thermometer ensures temperature stays within range, and ventilation prevents overheating.

How it meets the restrictions: No electricity, fuel, or fire is used. Sand and leaves are available, and the gardener has the tools to implement and monitor the system.

=== Q603 ===
How it works: The gardener uses the male mallee fowl's method by building a sand heap with damp leaves and grass. He stirs the heap daily to regulate temperature, letting heat escape when it's too warm and retaining heat when it's too cold.  
Why it works: The organic material insulates and retains heat, while stirring controls temperature. The heap acts as a natural thermal mass.  
How it meets the restrictions: No electricity, fuel, or fire is used. The materials are available, and the gardener has the tools to maintain the heap.

=== Q604 ===
How it works: Use damp leaves and grass as insulation to retain heat, and sand as a heat mass to store and release warmth. The gardener uses a shovel to mix the materials and adjust the insulation. A thermometer monitors the temperature.

Why it works: Damp leaves and grass retain moisture, which helps insulate and moderate temperature. Sand absorbs heat during the day and releases it at night, stabilizing the temperature. The thermometer ensures the temperature stays within the desired range.

How it meets the restrictions: No electricity, fuel, or fire is used. Materials are available locally. The gardener’s tools and the thermometer are all that is needed.

=== Q605 ===
How it works: Use the male mallee fowl's method to create a heat retention heap. Stack damp leaves and grass into a large heap, cover with sand, and use the shovel to adjust the heap, ensuring even heat distribution.  
Why it works: The organic material decomposes slowly, generating heat, and the sand insulates the heap, maintaining a stable temperature.  
How it meets the restrictions: No electricity or fuel is needed. Damp leaves and sand are available. The shovel allows manual adjustments, and the heap remains within the desired temperature range.

=== Q606 ===
How it works: The gardener uses damp leaves and grass to insulate the seed trays, creating a natural insulating layer. Sand is layered on top to further insulate and absorb excess moisture. The thermometer monitors temperature, and the shovel helps remove excess moisture or adjust the insulation as needed.

Why it works: The insulation from leaves and sand minimizes temperature fluctuations, maintaining the required 33°C with minimal deviation. The natural materials provide thermal stability without external energy sources.

How it meets the restrictions: No electricity, fuel, or heat sources are used. Damp leaves and sand are available, and the tools (thermometer and shovel) are provided. The solution is sustainable and fits the remote, resource-limited environment.

=== Q607 ===
How it works: The gardener uses the male mallee fowl's method by building a sand heap with damp leaves and grass. He stirs the heap daily to regulate temperature, letting heat escape when it's too warm and retaining heat when it's too cold.  
Why it works: The organic material insulates and retains heat, while stirring controls temperature. The heap acts as a natural thermostat.  
How it meets the restrictions: No electricity, fuel, or fire is used. The heap is made from available materials, and the gardener uses a shovel and thermometer as required.

=== Q608 ===
How it works: Use the male mallee fowl's method to create a heat retention heap. Stack damp leaves and grass into a large heap, cover with sand, and use the shovel to manage the heap, keeping it warm.  
Why it works: The heap retains heat from decomposing organic matter, similar to the mallee fowl's heap, maintaining a stable temperature.  
How it meets the restrictions: No electricity or fuel is needed; uses available damp leaves, grass, and sand. Shovel is used for heap management, meeting all constraints.

=== Q609 ===
How it works: Use the male mallee fowl's heap method. Build a large sand heap with damp leaves and grass, covering the seed trays. The heap retains heat from decomposing organic matter, maintaining warmth.  
Why it works: Decomposing leaves and grass generate heat through microbial activity, similar to the mallee fowl's heap. This natural insulation keeps the temperature stable.  
How it meets the restrictions: No electricity or fuel needed. Uses available damp leaves, grass, and sand. Shovel is used to manage the heap, ensuring temperature control without violating constraints.

=== Q610 ===
How it works: The gardener uses damp leaves and grass to insulate the seed trays, creating a natural thermal mass. Sand is layered around the trays to absorb and retain heat. The thermometer monitors temperature, and the shovel adjusts insulation as needed.

Why it works: Insulation from leaves and grass minimizes heat loss, while sand stores and releases heat slowly, maintaining a stable temperature. The gardener adjusts insulation based on temperature readings to counteract weather changes.

How it meets the restrictions: No electricity, fuel, or fire is used. Materials are natural and available. The solution is sustainable and does not require external energy sources.

=== Q611 ===
How it works: The gardener uses the male mallee fowl's behavior to create a natural heating system. He builds a heap of damp leaves and grass, covering it with sand. He regularly stirs the heap to release steam when it's too warm and adds more leaves when it's too cold, using the shovel.  
Why it works: The organic material decomposes, generating heat, and the sand insulates it. Stirring regulates temperature by controlling decomposition rate.  
How it meets the restrictions: No electricity, fuel, or fire is used. Damp leaves and sand are available. The thermometer monitors temperature, and the gardener manually adjusts the system.

=== Q612 ===
How it works: Use damp leaves and grass as insulation to retain heat, and sand as a heat mass to store and release heat slowly. The gardener uses a shovel to mix the materials and adjust the layer thickness. A thermometer monitors the temperature.  
Why it works: Insulation reduces heat loss, while sand absorbs heat during the day and releases it at night, stabilizing temperature. The thermometer ensures precise control.  
How it meets the restrictions: No electricity, fuel, or fire needed. Uses available natural materials. No hot spring or mechanical systems required.


---
# U42
PROBLEM
A trader in a hot, dry region wants to keep vegetables fresh for a week. At midday it is 40 degrees, and his hut has shade and a light wind. Electricity, ice, and digging a cellar are ruled out. He has clay vessels of different sizes, sand, cloth, and a bucket of water every day, whose temperature is the same as that of the air. Simply sprinkling the vegetables with water makes them rot.

PASS CRITERIA
Required: keep the vegetables dry in an inner container; around it is a porous wet layer (wet sand between two clay pots, wet cloth, porous outer clay); water evaporates to the outside in dry air/wind, which removes heat from the inside; the layer is kept moist with the daily water.

FAILS IF
Ice, electricity, cellar; putting the vegetables in water or wetting them; sealed wet layer from which nothing can evaporate; insulation only.

=== Q613 ===
How it works: Fill the clay vessel with dry vegetables, place it in wet sand or cloth, and cover it with a lid. Sprinkle water on the sand or cloth to keep it moist.  
Why it works: The wet sand or cloth absorbs heat, cools the vessel through evaporation, and maintains a cooler microclimate around the vegetables. The clay vessel insulates and retains coolness.  
How it works: It uses only available materials (sand, cloth, water) and no electricity, ice, or digging. The wetting of the sand or cloth provides cooling via evaporation without directly watering the vegetables.

=== Q614 ===
How it works: Cover the vegetables with a layer of wet sand in the clay vessels.  
Why it works: The wet sand absorbs moisture and releases coolness through evaporation, maintaining a lower temperature around the vegetables.  
How it meets the restrictions: Uses only sand, clay vessels, and water, avoiding electricity, ice, and digging.

=== Q615 ===
How it works: Cover the vegetables with a cloth and place clay vessels filled with sand over them. Pour water into the vessels, allowing it to absorb and slowly release coolness.  
Why it works: The clay vessels act as insulators, retaining the coolness from the water. The sand absorbs and releases heat slowly, maintaining a stable temperature. The cloth prevents water loss and direct sunlight.  
How it works: It uses only available resources (clay, sand, water, cloth) and avoids electricity, ice, and digging. It keeps vegetables cool without direct water contact, preventing rot.

=== Q616 ===
How it works: Place the vegetables in a clay vessel filled with sand, then pour water into the vessel until the sand is moist but not saturated. Cover the vessel with a cloth and place it in the shade.  
Why it works: Clay vessels retain moisture and regulate temperature. The sand absorbs heat during the day and releases it slowly at night, keeping the vegetables cool. Moisture in the sand helps evaporate, cooling the vegetables through evaporative cooling.  
How it works: Uses clay, sand, water, and cloth—no electricity, ice, or digging. Meets all restrictions.

=== Q617 ===
How it works: Fill clay vessels with sand and water, place them in the shade, and use a cloth to wick water from the vessels to the vegetables.  
Why it works: Clay vessels retain moisture and cool through evaporation. The cloth wicks water to the vegetables, keeping them moist and cool without direct ice or electricity.  
How it meets the restrictions: Uses available materials (clay, sand, water, cloth) and avoids electricity, ice, and cellars.

=== Q618 ===
How it works: Place wet sand or cloth around a clay vessel containing dry vegetables. Hang the vessel in the shade with a light wind.  
Why it works: The wet sand or cloth evaporates, cooling the vessel and vegetables through evaporation. The wind carries away the water vapor, promoting continuous evaporation.  
How it meets the restrictions: Uses only clay vessels, sand, cloth, and water. No electricity, ice, or cellars. Evaporation cools without freezing or digging.

=== Q619 ===
How it works: Place the inner vessel with dry vegetables in a clay vessel filled with wet sand or cloth. Sprinkle water on the sand to maintain moisture. The clay vessel cools the inner vessel through evaporation into the dry air.  
Why it works: Evaporation from the wet sand or cloth absorbs heat, cooling the inner vessel. The clay vessel insulates the vegetables, reducing temperature rise.  
How it works: No electricity, ice, or digging is needed. Wet sand and cloth are available. Sprinkling water directly on vegetables is avoided, preventing rot.

=== Q620 ===
How it works: Fill clay vessels with sand and water, place them in the hut. Cover the vessels with cloth. Use the bucket of water to moisten the cloth regularly.  
Why it works: Clay is a good insulator, slowing heat transfer. Sand retains moisture and helps regulate temperature. The cloth wicks water, cooling through evaporation.  
How it works: Clay vessels insulate, sand regulates temperature, cloth facilitates evaporation without direct water contact.  
How it meets the restrictions: Uses only clay, sand, cloth, and water. No electricity, ice, or cellars. Prevents rot by indirect cooling.

=== Q621 ===
How it works: Use a clay vessel filled with hot sand, place wet cloth around it, and put the vegetables inside. As the sand heats, it warms the cloth, causing evaporation. The evaporation cools the vessel and vegetables through evaporative cooling.  
Why it works: Evaporation removes heat, lowering the temperature of the vessel and vegetables. The hot sand absorbs heat from the environment, while the wet cloth facilitates evaporation.  
How it meets the restrictions: No electricity, ice, or cellar. Uses available materials: clay vessels, sand, cloth, and water.

=== Q622 ===
How it works: Use a clay vessel with wet sand around it, covered with a cloth. Place the vegetables inside. As the sun heats the sand, water evaporates from the wet sand into the dry air, cooling the vessel and vegetables.  
Why it works: Evaporation removes heat, cooling the vessel. The cloth prevents excessive water loss and keeps the vegetables dry.  
How it meets the restrictions: No electricity, ice, or cellar. Uses available materials: clay, sand, cloth, and water.

=== Q623 ===
How it works: Place the inner vessel with dry vegetables in a larger vessel filled with wet sand or cloth. Cover the vessel with a lid and sprinkle water on the sand or cloth. As the sun heats the sand, it evaporates, cooling the vessel and vegetables through evaporative cooling.  

Why it works: Evaporative cooling lowers the temperature of the sand and vessel, keeping the vegetables fresh. The wet sand or cloth absorbs heat and evaporates, reducing the surrounding temperature.  

How it meets the restrictions: No electricity, ice, or digging is used. The solution uses available materials (clay vessels, sand, cloth, water) and avoids direct watering of vegetables.

=== Q624 ===
How it works: Cover the vegetables with wet cloth and place the clay vessels filled with sand over them. The water in the bucket is used to mist the cloth regularly.  
Why it works: The wet cloth evaporates, cooling the vegetables through evaporative cooling. The clay vessels retain moisture and help maintain a cooler microclimate.  
How it meets the restrictions: No electricity, ice, or digging. Uses natural materials and available resources.


---
# U77
PROBLEM
A gate weighing five tons hangs on a long chain and must be made to swing so far that it strikes a buffer three meters away. The only drive available is a small motor that can push only with the force of one hand, but can follow the gate as it moves. If it pushes steadily, the gate moves by a finger's breadth and remains there. Gears, pulley blocks, a stronger motor and additional weights are ruled out. There is plenty of time.

PASS CRITERIA
Required: push gently again and again in the rhythm of the gate's own swinging (its natural frequency), each time in the direction in which it is just moving; the small pushes add up until the swing is large enough.

FAILS IF
Steady pushing; stronger motor, gears, weights; pushing at any rate or as fast as possible with no relation to the swing; pushing against the movement.

=== Q625 ===
How it works: A small motor pushes gently in the direction of the gate's swing at each movement, using the natural rhythm of swinging to guide the gate.  
Why it works: The motor's weak force, combined with the gate's natural swing, creates a continuous, controlled motion that gradually moves the gate toward the buffer.  
How it meets the restrictions: No gears, pulleys, or stronger motors are used. The motor pushes only when the gate swings, avoiding steady force and adhering to the one-hand push limit.

=== Q626 ===
How it works: Use the small motor to provide a small push in the direction of the gate's movement at each swing, following its natural rhythm.  
Why it works: The gate's natural swinging motion is harnessed, and the small motor adds minimal force at the right moments, building momentum over time.  
How it meets the restrictions: The motor follows the gate, uses no gears or stronger motors, and pushes only a small amount each time, matching the described limitations.

=== Q627 ===
How it works: Use the motor to slowly rotate a pulley system attached to the gate, converting linear motion into rotational, which then translates back into linear motion via a belt or rope.  
Why it works: The pulley system multiplies the motor's force over a longer distance, allowing the gate to move gradually and steadily toward the buffer.  
How it meets the restrictions: No gears, pulleys, or stronger motors are needed; the system uses only the available motor and chain, adhering to all constraints.

=== Q628 ===
How it works: Use the motor to slowly pull the chain, causing the gate to swing incrementally.  
Why it works: Continuous, small movements build momentum over time, allowing the gate to swing further with each push.  
How it meets the restrictions: The motor pushes steadily, meets weight limits, and avoids complex mechanisms.

=== Q629 ===
How it works: Use the motor to drive a pulley system that converts linear motion into rotational motion, which turns a flywheel. The flywheel stores kinetic energy as the gate swings, and releases it to push the gate forward.  
Why it works: The flywheel stores energy during the gate's swing, allowing the motor to push steadily with minimal effort, converting stored energy into motion.  
How it meets the restrictions: No gears, pulleys, or stronger motors are needed. The system uses only a small motor and a flywheel, adhering to all constraints.

=== Q630 ===
How it works: Use the small motor to provide a small push in the direction of the movement at each swing, following the gate's natural rhythm of swinging.  
Why it works: The motor matches the gate's swing pattern, accumulating energy over many swings to overcome friction and move the gate progressively.  
How it meets the restrictions: It uses only the available motor, no gears or stronger motors, and follows the gate's natural motion without additional weights.

=== Q631 ===
How it works: A small motor pushes slightly in the direction of swing at each movement, using the gate's natural rhythm.  
Why it works: The motor's gentle push aligns with the gate's swing, building momentum over time.  
How it meets the restrictions: No gears, pulleys, or stronger motors are used. The motor's weak force is sufficient to guide the gate smoothly.

=== Q632 ===
How it works: Use the motor to slowly move the gate in small increments, matching the gate's movement.  
Why it works: Continuous, steady force over time allows the gate to overcome friction and inertia gradually.  
How it meets the restrictions: Motor operates within its force limit, no gears or stronger motors are used, and movement is controlled by small, consistent pushes.

=== Q633 ===
How it works: Use the small motor to provide a small push in the direction of the movement at each swing, following the gate's natural rhythm of swinging.  
Why it works: The motor matches the gate's swing pattern, accumulating energy over many swings to overcome friction and move the gate further with each push.  
How it meets the restrictions: It uses only the available motor, avoids gears and stronger motors, and follows the gate's movement without additional weights or pulleys.

=== Q634 ===
How it works: Use the motor to slowly move the gate back and forth in small increments, matching the gate's natural swing.  
Why it works: The gate's motion is driven by its own weight and the chain's flexibility, with the motor assisting by providing a steady, minimal push to overcome friction and maintain motion.  
How it meets the restrictions: The motor's force is within limits, no additional components are added, and the gate swings gradually without exceeding the required distance.

=== Q635 ===
How it works: Use the motor to create a continuous, controlled oscillation of the gate via a pendulum mechanism.  
Why it works: The pendulum converts the motor's steady force into rhythmic motion, allowing the gate to swing with minimal energy input.  
How it meets the restrictions: No gears, pulleys, or stronger motors are used; the motor's force is sufficient for controlled oscillation, and the gate moves incrementally as required.

=== Q636 ===
How it works: A small motor pushes gently in the direction of the gate's swing at each movement, using the natural rhythm of swinging to guide the gate.  
Why it works: The motor's weak force, applied at the right moment, complements the gate's motion, allowing it to swing further with minimal energy.  
How it meets the restrictions: No gears, pulleys, or stronger motors are used. The motor follows the gate, pushing only when needed, ensuring it doesn't overexert.


---
# U68
PROBLEM
Hard dried grains must be ground to fine flour in a closed, soft rubber container, which can only be squeezed and kneaded from outside by two weak motors. Blades, rollers, millstones and any firmly installed hard parts would damage the rubber or need bearings and are not permitted. The kneading alone only pushes the grains around. Loose things may be put in, provided they can be separated from the flour easily afterward.

PASS CRITERIA
Required: put loose hard bodies (pebbles, steel or ceramic balls) together with the grains in the container; the kneading makes them rub and press against each other, crushing the grains between them; then separate them from the flour by sieving (separation may be mentioned briefly).

FAILS IF
Blades, rollers, millstones, fixed hard parts; stronger kneading only; soaking the grains so there is no flour.

=== Q637 ===
How it works: A rotating drum with soft, flexible internal walls gently grinds grains into flour. The drum is driven by two weak motors, which rotate the drum without using hard parts.  
Why it works: The flexible walls allow grains to be crushed without damaging the container, while the rotation ensures even grinding. The soft material prevents wear and tear.  
How it works: The drum's rotation and soft walls meet all restrictions, including no hard parts, no bearings, and easy separation of loose materials.

=== Q638 ===
How it works: A series of flexible, soft rubber paddles rotate within a closed container, agitating the grains without direct contact.  
Why it works: The paddles create gentle, continuous motion that separates and mixes the grains, allowing them to pass through the rubber walls.  
How it meets the restrictions: No blades or hard parts are used; the rubber container is only squeezed and kneaded from the outside, ensuring safety and compliance with the design constraints.

=== Q639 ===
How it works: A series of flexible, mesh-like rollers rotate gently inside a sealed rubber container, pushing grains through the mesh to separate loose particles.  
Why it works: The mesh allows loose particles to pass through while retaining grains, and gentle motion prevents damage to the rubber.  
How it meets the restrictions: No hard parts are used; mesh is soft, and motion is external, avoiding damage to the rubber container.

=== Q640 ===
How it works: Use pebbles from the goose to act as hard bodies during kneading. The rubber container is squeezed and kneaded by motors, pushing grains and pebbles together. The pebbles help break down the hard grains through friction and pressure.

Why it works: The pebbles, being hard and smooth, assist in breaking down the grains without damaging the rubber. Kneading with pebbles increases the effectiveness of the mechanical action, aiding in grinding the grains into flour.

How it meets the restrictions: Pebbles are loose and can be separated from flour afterward. No blades or hard installations are used, avoiding damage to the rubber container. The process relies solely on external kneading and soft materials.

=== Q641 ===
How it works: A rubber container is kneaded from outside to push grains, with loose hard balls added to help break up the grains.  
Why it works: The hard balls fragment the grains, while kneading moves them, allowing fine flour to form without damaging the rubber.  
How it meets the restrictions: No blades or hard parts are used, avoiding rubber damage. Hard balls are removable, ensuring separation of flour from loose materials.

=== Q642 ===
How it works: Use pebbles from the goose to act as loose hard balls among the grains. The rubber container is kneaded by the motors, causing the pebbles to roll and break up the hard grains.  
Why it works: The pebbles help grind the hard grains through friction and rolling, similar to how a millstone works, but without damaging the rubber.  
How it meets the restrictions: Pebbles are loose and can be separated from the flour, no blades or hard parts are used, and the rubber container is only squeezed and kneaded from outside.

=== Q643 ===
How it works: A rubber container is kneaded from outside, incorporating loose hard balls that break apart during kneading to help grind the grains.  
Why it works: The hard balls act as grinding agents, breaking down the grains as the rubber container is squeezed and kneaded, facilitating fine flour production without internal hard parts.  
How it meets the restrictions: The rubber container remains intact, no internal hard parts are used, and loose hard balls can be separated from the flour after processing.

=== Q644 ===
How it works: A rubber container is kneaded from outside to push grains, with loose hard balls added to help break up the grains.  
Why it works: The hard balls break up the grains, allowing kneading to mix and separate them into flour.  
How it meets the restrictions: No blades or hard parts, uses only rubber, and allows separation of loose materials after kneading.

=== Q645 ===
How it works: A rotating drum with soft, flexible paddles grinds grains into flour. The drum is sealed and made of soft rubber, allowing it to flex under pressure.  
Why it works: The flexible paddles move the grains without hard surfaces, reducing friction and damage to the rubber. The rotation ensures even grinding and separation of loose materials.  
How it meets the restrictions: No hard parts are used. The rubber container is squeezed and kneaded externally, and loose materials can be separated after grinding.

=== Q646 ===
How it works: A series of soft, flexible paddles rotate inside a closed rubber container, gently moving grains without direct contact.  
Why it works: The paddles create a tumbling motion that separates and mixes grains, allowing them to be ground by friction without sharp edges.  
How it meets the restrictions: Paddles are soft and flexible, avoiding hard parts. The container is closed and rubber, allowing external squeezing and kneading without damage. Loose materials can be separated after grinding.

=== Q647 ===
How it works: A rotating drum with soft, flexible paddles inside gently moves the grains. The drum is sealed with a soft rubber liner that allows movement but resists damage.  
Why it works: The flexible paddles move the grains without hard surfaces, reducing friction and preventing damage to the rubber. The sealed drum ensures no dust escapes.  
How it meets the restrictions: No hard parts are used. The rubber liner allows squeezing and kneading from the outside, and loose materials can be separated after grinding.

=== Q648 ===
How it works: Use pebbles from the goose's stomach to act as grinding agents during kneading. The pebbles, being hard but not firmly installed, move within the rubber container as it is squeezed and kneaded, helping to break down the hard grains.  
Why it works: The pebbles grind the grains through friction and mechanical action, similar to how stones are used in traditional grinding. The rubber container remains intact as the pebbles are loose and can be separated from the flour.  
How it meets the restrictions: Pebbles are loose and can be removed after use, avoiding damage to the rubber. No blades or fixed hard parts are used, adhering to the closed, soft container and external kneading constraints.


---
# U33
PROBLEM
The rudder of a ferry works well at small angles. In tight curves, however, it must be turned so steeply that the water suddenly no longer follows its rear side: the flow breaks away along its entire length at once, and the steering force collapses. The rudder may not become larger, there is no room for a second one, and pumps, moving flaps and higher speed are ruled out. Making the front edge evenly rounder, thicker or sharper has been tried and did not help. Other changes to the front edge are allowed.

PASS CRITERIA
Required: put a row of rounded bumps, waves, teeth or notches on the front edge; between them, faster streams/vortices are formed that keep the flow attached to the rear side at steeper angles; so the breakaway occurs later and not everywhere at once.

FAILS IF
Larger or second rudder, pumps, flaps, higher speed; bumps on the rear edge only; roughening without effect on flow; a front edge that is only smoother, rounder, thicker or sharper but still straight.

=== Q649 ===
How it works: Bumps on the front edge of the rudder are added to create localized turbulence.  
Why it works: The bumps disrupt the flow, delaying separation and maintaining attachment to the rear side.  
How it meets the restrictions: The bumps are minor modifications, not increasing size or adding pumps, flaps, or speed.

=== Q650 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are added to the front edge without increasing size, using existing space, and avoiding pumps or higher speed.

=== Q651 ===
How it works: Bumps on the front edge of the rudder create localized turbulence, delaying flow separation.  
Why it works: The bumps disrupt the boundary layer, keeping the flow attached longer, even at steep angles.  
How it meets the restrictions: It doesn’t increase size, add pumps, or alter the front edge’s shape significantly, adhering to all constraints.

=== Q652 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are allowed, and the solution does not require enlarging the rudder, adding pumps, or increasing speed.

=== Q653 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create localized turbulence, preventing flow separation by maintaining attachment along the rear side.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for no increase in size or addition of a second rudder.

=== Q654 ===
How it works: Add a small, curved bump on the front edge of the rudder.  
Why it works: The bump creates a smoother transition from the rudder to the water, delaying flow separation and maintaining steering force.  
How it meets the restrictions: The bump is small, does not increase size, and does not require pumps or higher speed.

=== Q655 ===
How it works: Add a small, curved protrusion to the front edge of the rudder.  
Why it works: The protrusion creates a controlled vortex that delays flow separation, maintaining steering force.  
How it meets the restrictions: The protrusion is small, does not increase size, and does not require pumps or changes to the hull.

=== Q656 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create turbulence that delays flow separation, maintaining attached flow over the rudder surface.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for minimal space and no need for larger components or additional systems.

=== Q657 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are allowed, and the rudder remains the same size, avoiding the need for larger components or additional systems.

=== Q658 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create vortices that stabilize the flow, preventing it from breaking away.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for no increase in size or addition of a second rudder.

=== Q659 ===
How it works: Add a small, curved bump on the front edge of the rudder.  
Why it works: The bump creates a more gradual pressure gradient, delaying flow separation and maintaining steering force.  
How it meets the restrictions: The bump is small, does not increase size, and does not require pumps or higher speed.

=== Q660 ===
How it works: Bumps on the front edge are added to create localized turbulence.  
Why it works: The bumps disrupt the flow, delaying separation and maintaining attachment to the rear side.  
How it meets the restrictions: The bumps are minor, do not require enlarging the rudder, and fit within the design constraints.


---
# U03
PROBLEM
A robot must pick up very different objects one after another: a screw, a cup, a light bulb, a key. It has no fingers, and fingers, magnets, glue and suction directly on the object are ruled out, since many objects are porous or rough. There is no camera that recognizes the shape. The robot can press a single soft tool onto the object, and one small air pump is available for this tool.

PASS CRITERIA
Required: a soft airtight bag filled with loose grains is pressed on the object so that it molds around it; the pump removes air from the bag; the grains lock and the bag becomes stiff, holding the object. Optional: letting air back in releases it.

FAILS IF
Fingers, magnets, glue; suction applied to the object itself; a bag that is only inflated and does not become stiff around the object.

=== Q661 ===
How it works: The robot uses a soft, flexible tool with a built-in air pump to apply controlled air pressure to each object. The air expands inside the tool, creating a gentle but firm grip that conforms to the object's shape.  
Why it works: Air pressure adapts to the object's surface, allowing the tool to securely hold porous or rough items without damage. The pressure lifts the object slightly, enabling the robot to pick it up.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump provides the only external force, and the tool's flexibility works with any surface texture.

=== Q662 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that stiffens the bag, allowing it to hold the object firmly without damaging it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool adapts to porous or rough surfaces and works without a camera.

=== Q663 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that holds the object in place, allowing the tool to press and lift it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction. The tool adapts to porous or rough surfaces by adjusting to their shape.

=== Q664 ===
How it works: The robot uses a soft, inflatable sponge tool that can conform to object shapes. It presses the sponge onto each object and uses the air pump to inflate it, creating a gentle but firm grip.  
Why it works: The sponge's flexibility allows it to adhere to porous or rough surfaces, and inflation provides enough pressure to hold the object without damaging it.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The sponge is a single soft tool, and the air pump is the only tool used for inflation.

=== Q665 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to create a vacuum, stiffening the tool to hold the object.  
Why it works: The vacuum adheres the tool to the object, providing enough force to pick it up without damaging it.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The solution works with a single air pump and avoids cameras, suitable for porous or rough surfaces.

=== Q666 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to create a vacuum, stiffening the tool to hold the object.  
Why it works: The vacuum adheres the tool to the object, providing a secure grip without physical contact.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The solution works with porous and rough surfaces and lacks a camera.

=== Q667 ===
How it works: The robot uses a soft, adaptive robotic hand with tactile sensors to grasp objects. The hand applies gentle pressure to conform to the object's shape. An air pump inflates a flexible sleeve that adjusts to the object's contours.  
Why it works: The adaptive hand and sleeve allow the robot to handle rough, porous, or irregularly shaped objects without damage. The tactile sensors provide feedback for precise pressure control.  
How it meets the restrictions: No fingers, magnets, or glue are used. The air pump provides the only necessary actuation, and the soft hand avoids direct contact issues with porous surfaces.

=== Q668 ===
How it works: The robot uses a soft, flexible tool with a built-in air pump to apply pressure to each object. Air is pumped into the tool, expanding it to conform to the object's shape and creating a seal. The air pressure helps grip the object by pressing against its surface.

Why it works: The air pressure creates a temporary vacuum seal, allowing the soft tool to adhere to and lift porous or rough surfaces without damage. The tool's flexibility ensures it can adapt to different object shapes.

How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump provides the only necessary tool, and the robot can handle various object types with the flexible, pressure-based method.

=== Q669 ===
How it works: The robot uses a soft, adaptive robotic hand with pressure sensors to grasp objects. It applies gentle pressure to conform to the object's shape.  
Why it works: The soft hand adapts to the object's texture and shape, allowing secure contact without damaging the object.  
How it meets the restrictions: No fingers, magnets, or suction are used. The soft hand works with porous and rough surfaces, and the air pump provides the necessary pressure.

=== Q670 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to create a vacuum, stiffening the tool to hold the object.  
Why it works: The vacuum adheres the object to the tool, allowing the robot to lift and move it despite the object's texture and shape.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The solution works with a single air pump and does not require a camera.

=== Q671 ===
How it works: The robot uses a soft, compliant tool with integrated sensors to gently press against each object. The tool's shape adapts to the object's surface, allowing it to grasp without direct contact. A small air pump inflates the tool to apply controlled pressure.

Why it works: The soft tool conforms to the object's shape, enabling contact without damaging porous or rough surfaces. The air pump provides adjustable pressure, ensuring a secure grip without relying on fingers, magnets, or glue.

How it meets the restrictions: No fingers, magnets, or glue are used. The tool adapts to various surfaces, and the air pump provides the necessary force without requiring a camera or external recognition system.

=== Q672 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that stiffens the bag, allowing it to hold the object firmly without damaging it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool adapts to porous or rough surfaces by adjusting to the object's shape.


---
# U30
PROBLEM
A small measuring device on the bottom of a clear lake burns a little fuel and needs oxygen for this for months. A tank with compressed oxygen would be used up in one day, and a hose to the surface, chemicals that release oxygen, and electric splitting of water are ruled out. The lake water contains plenty of dissolved oxygen, but the device cannot use it as long as it is dissolved. The consumption is small and steady.

PASS CRITERIA
Required: an air space (bubble or chamber) in contact with the water, directly or through a gas-permeable membrane; when the device uses up oxygen in the air space, dissolved oxygen passes from the water into it by itself (diffusion). Optional: stating that the surface must be large enough for the consumption, replacing lost nitrogen, preventing shrinking.

FAILS IF
Compressed tank, hose, chemicals, electrolysis; closed air space with impermeable walls; feeding water directly into the burner.

=== Q673 ===
How it works: A solid oxygen storage tank is used, which releases oxygen through a controlled chemical reaction when needed.  
Why it works: The chemical reaction provides a steady supply of oxygen without requiring external power or water.  
How it meets the restrictions: It avoids using dissolved oxygen, doesn’t need water, and doesn’t require electricity or external fuel sources.

=== Q674 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the water to diffuse into an air chamber. The chamber stores oxygen for gradual release as the device consumes it.  
Why it works: Dissolved oxygen diffuses through the membrane into the air chamber, where it is stored and released slowly, matching the device’s low oxygen consumption.  
How it meets the restrictions: The solution uses only dissolved oxygen from the lake, avoids compressed gas, and does not require surface connections or chemicals.

=== Q675 ===
How it works: A solid oxygen storage material, such as a metal oxide, is used to store oxygen in a solid state. The device uses a catalyst to release oxygen when needed.  
Why it works: The solid oxygen storage material can store oxygen efficiently and release it on demand through catalytic decomposition.  
How it meets the restrictions: It avoids using dissolved oxygen, does not require a hose or external power, and provides a steady, long-term oxygen supply.

=== Q676 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the lake water to diffuse into an air chamber. The chamber stores oxygen for gradual release as the device consumes it.  
Why it works: The membrane allows oxygen to pass through slowly, matching the device’s low consumption. As oxygen is used, the chamber maintains a steady supply.  
How it meets the restrictions: It uses only dissolved oxygen from the lake, avoids compressed gas, and does not require surface connections or chemicals.

=== Q677 ===
How it works: A flexible, airtight membrane is sealed underwater, filled with compressed air, and connected to the device. Air is slowly released through tiny pores, providing a steady oxygen supply.  
Why it works: The membrane prevents water from entering, maintaining air pressure. Oxygen is released gradually, matching the device's low consumption.  
How it meets the restrictions: It uses no hose, chemicals, or electricity. Air is stored instead of relying on dissolved oxygen, and it lasts months due to slow release.

=== Q678 ===
How it works: A semi-permeable membrane is used to create a gas exchange system where oxygen from the water diffuses into a bubble. The bubble is held in place by a flexible, oxygen-permeable membrane that allows oxygen to pass through but not water.  
Why it works: Oxygen diffuses through the membrane into the bubble, maintaining a steady supply as the bubble slowly shrinks. The device uses the natural diffusion process, requiring no external power or chemicals.  
How it meets the restrictions: It uses only dissolved oxygen from the lake, avoids compressed gas, and does not require a hose or electric components, fulfilling all constraints.

=== Q679 ===
How it works: An air chamber surrounds the fuel burner, allowing air to pass into the water. Dissolved oxygen passes into the air by itself, creating a large gas-permeable boundary to the water.  
Why it works: The air chamber facilitates oxygen transfer from the water to the air, leveraging the lake's abundant dissolved oxygen. The oxygen consumption is small and steady, making this method efficient.  
How it meets the restrictions: It avoids compressed oxygen tanks, hoses, chemicals, and electricity. The device uses natural oxygen transfer through the air chamber, complying with all constraints.

=== Q680 ===
How it works: A solid oxygen storage material, such as a metal oxide, is used to store oxygen in a solid form. The device uses a chemical reaction to release oxygen when needed.  
Why it works: The solid oxygen storage material can release oxygen on demand through controlled chemical reactions, providing a steady supply without requiring dissolved oxygen.  
How it meets the restrictions: It avoids using dissolved oxygen, does not require a hose, and does not need electricity or chemicals, making it suitable for long-term use in the lake.

=== Q681 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the lake water to diffuse into an air chamber. The chamber stores oxygen for months as it slowly transfers from the water.  
Why it works: Dissolved oxygen diffuses through the membrane into the air chamber, where it is stored and used by the device. The slow transfer ensures a steady supply.  
How it meets the restrictions: The solution uses no compressed oxygen, no hose, no chemicals, and no electricity. It relies on natural diffusion, meeting all constraints.

=== Q682 ===
How it works: A thin, flexible membrane is sealed over the device, creating a gas bubble filled with oxygen from the lake. The bubble floats to the surface, where it is refilled with oxygen from the air.  
Why it works: Oxygen dissolves in water and is released into the bubble as it rises, replacing the oxygen consumed by the device. The bubble remains airtight, preventing oxygen from escaping.  
How it meets the restrictions: The device uses no compressed oxygen, no chemicals, no electricity, and no hose. It relies on natural oxygen dissolution and bubble refilling at the surface.

=== Q683 ===
How it works: An air chamber surrounds the fuel burner, allowing air to pass into the water. Dissolved oxygen passes into the air by itself, increasing the oxygen available for the device.  
Why it works: The large gas-permeable boundary to the water facilitates oxygen transfer from the air into the water, where it can be used by the device.  
How it meets the restrictions: The solution uses the lake’s natural dissolved oxygen without chemicals or external power, avoiding the need for a compressed oxygen tank or electric splitting of water.

=== Q684 ===
How it works: An air chamber around the fuel burner allows air to pass into the water, increasing oxygen availability.  
Why it works: The large gas-permeable boundary facilitates efficient oxygen transfer from the air into the water, overcoming the limitation of dissolved oxygen.  
How it meets the restrictions: It uses available lake water and air, avoids chemicals or electricity, and ensures steady oxygen supply without depleting compressed oxygen tanks.


---
# U23
PROBLEM
A machine picks out one type of magnetic clip from a mixture. The right clips cling to the test plate for about ten seconds on average, the wrong ones for about three seconds. A clip counts as right if it is still clinging when a gate is tested. For technical reasons a gate must be tested at most five seconds after a clip has been put on a plate, and with one single test too many wrong ones slip through. Any number of plates and gates can be built. Stronger differences between the clips cannot be produced, cameras are ruled out, and many clips are available, so the loss of right ones does not matter.

PASS CRITERIA
Required: several waiting/testing stages one after another; at each stage clips that have let go are removed and cannot return; only those that hold through all stages are accepted; the error is reduced at each stage (multiplies), while loss of right ones is accepted. Every stage must add new waiting time: the clips still clinging are put on a plate again, the same or the next one, and tested again. Several tests within the same five seconds on one plate count as a single test.

FAILS IF
One single test, even with a longer waiting time than five seconds; cameras; changing the clips; repeated tests where dropped clips get back in.

=== Q685 ===
How it works: Use a timer that starts when a clip is placed on the plate. If the clip clings for more than 5 seconds, it is considered correct. If it clings less, it is rejected.  
Why it works: Correct clips cling longer, so they pass the 5-second test. Wrong clips fail quickly, ensuring only correct ones are accepted.  
How it meets the restrictions: Timers ensure clips are tested within 5 seconds. Only one test per clip, preventing wrong clips from slipping through.

=== Q686 ===
How it works: Use a timer that starts when a clip is placed on the plate. If the clip still clings after 10 seconds, it's considered right; otherwise, it's wrong. A gate checks the clip every 3 seconds, and if it's wrong, it's discarded.  
Why it works: The timer ensures clips are tested within 5 seconds, and the 3-second check allows distinguishing right from wrong clips based on clinging time.  
How it meets the restrictions: The system adheres to the 5-second rule, avoids camera use, and ensures no more than one wrong clip is lost per test.

=== Q687 ===
How it works: Clips are placed on test plates, which are then moved to gates for testing. Test plates are checked at intervals, and clips clinging after 10 seconds are accepted. Clips that fall off after 3 seconds are removed. A clip is accepted only after all stages.  
Why it works: The test duration (5 seconds) ensures clips are tested quickly. Clips clinging longer are correct, while those that fall off are wrong. Acceptance only after all stages ensures accuracy.  
How it meets the restrictions: Test plates are used at each stage, clips are removed after failure, and acceptance is final. No cameras, no loss of right clips.

=== Q688 ===
How it works: Clips are placed on a test plate. After 3 seconds, a gate tests the clip. If it clings, it's correct; otherwise, it's rejected. The test plate is replaced after 10 seconds, allowing enough time for correct clips to cling.

Why it works: Correct clips cling longer, so they pass the 10-second test. Wrong clips fall off after 3 seconds, ensuring only correct ones remain.

How it meets the restrictions: Tests occur within 5 seconds of placement. Only one test per clip. No cameras or complex differences needed. Loss of correct clips is acceptable.

=== Q689 ===
How it works: Clips are placed on test plates, which are then moved to gates for testing. Test plates are checked at intervals, and clips clinging after 10 seconds are accepted. Clips that fall off after 3 seconds are rejected. A clip is accepted only if it remains attached through all stages.

Why it works: The test duration (5 seconds) ensures clips have enough time to stick (10 seconds) but not too long. Clips that stick longer are correctly identified, while those that fall off too soon are rejected. The system ensures no more than one wrong clip slips through.

How it meets the restrictions: Test plates are checked at intervals, clips are removed after rejection, and only one wrong clip is allowed. No cameras or stronger differences are needed.

=== Q690 ===
How it works: Clips are placed on a test plate. After 3 seconds, wrong clips fall off. After 10 seconds, right clips stay. A gate checks the plate at 5, 10, 15, etc., seconds. Right clips stay until the gate checks.

Why it works: Right clips cling longer, so they remain on the plate during gate tests. Wrong clips fall off before the gate checks, avoiding false positives.

How it meets the restrictions: Tests occur within 5 seconds of placement. Only one test per clip. No cameras or strong differences needed. Loss of right clips is acceptable.

=== Q691 ===
How it works: Clips are placed on a test plate. After 3 seconds, wrong clips fall off. At 5 seconds, the gate tests. Right clips stay. Clips that stay are accepted; others are removed.

Why it works: Right clips cling longer, passing the 5-second test. Wrong ones fall off before testing, avoiding false positives.

How it meets the restrictions: Test occurs within 5 seconds. Only one test per clip. No cameras or strong differences needed. Loss of right clips is negligible.

=== Q692 ===
How it works: Use a timer that triggers a gate test after 5 seconds. Clips cling longer (10s) than the test duration (5s). Right clips stay, wrong ones fall off. The test captures only clips that cling beyond 5s, ensuring only right clips are counted.

Why it works: Right clips cling longer, so they remain after 5s. Wrong clips fall off before the test, preventing false positives. The test is quick and efficient.

How it meets the restrictions: Tests occur within 5s, no extra tests. No need for cameras or complex differences. Works with many clips, minimal loss.

=== Q693 ===
How it works: Use a timer that opens a gate after 5 seconds. Clips cling for 10 seconds, so right clips stay. Wrong ones fall off after 3 seconds. The gate tests only once, catching wrong clips before they stay.

Why it works: Right clips cling longer than the 5-second test window, ensuring they are detected. Wrong clips fall off before the test, preventing false positives.

How it meets the restrictions: Timers are simple, no cameras, and multiple plates/gates can be used. Loss of right clips is negligible due to many available.

=== Q694 ===
How it works: Clips are placed on test plates, which are then moved to gates for testing. Each plate is tested once within five seconds. If a clip clings for ten seconds, it passes; otherwise, it is removed. A clip is only accepted after all stages, ensuring accuracy.

Why it works: The test duration (five seconds) allows enough time for correct clips to cling, while incorrect ones slip through. The test plate ensures each clip is tested once, minimizing errors.

How it meets the restrictions: Clips are removed only after testing, no cameras used, and multiple plates/gates allow for efficient processing. Loss of correct clips is acceptable.

=== Q695 ===
How it works: Use a timer that starts when a clip is placed on the plate. If the clip clings for more than 5 seconds, it is considered correct. If it clings less, it is rejected.  
Why it works: Correct clips cling longer, so they pass the 5-second test. Wrong clips fail quickly, ensuring only correct ones are accepted.  
How it meets the restrictions: The timer ensures clips are tested within 5 seconds. Only one test per clip, preventing wrong clips from slipping through.

=== Q696 ===
How it works: Use a timer that triggers the gate test after 5 seconds. Clips cling longer (10s) than the test duration (5s). Right clips stay, wrong ones fall off. The gate tests only once, ensuring no more than five seconds after placement.

Why it works: Right clips cling longer than the test window, so they remain attached. Wrong clips fall off before the test, preventing false positives. The test is quick and efficient.

How it meets the restrictions: Tests occur within 5 seconds, no extra tests. No cameras or complex differences. Many clips available, so loss of right ones is negligible.


---
# U13
PROBLEM
A thin anchor, as long as an arm, is to dig itself upright into firm, water-covered sand on the sea floor. Its motor is weak: pushing the anchor in with steady force gets it only a hand's breadth deep, since the sand packs tightly around it and grips it. Drilling heads, water jets, pumps and hammering from above are ruled out. The anchor's housing may consist of two halves that the motor can move slightly apart and together.

PASS CRITERIA
Required: contract the housing quickly, so that the surrounding sand no longer grips it (because the sand loosens to a fluid-like mixture with inflowing water, or because a short-lived gap or loose zone arises beside the housing); move downward during or directly after the contraction, before the sand packs tightly again; then expand and repeat the cycle. Mentioning water or fluid sand is not required.

FAILS IF
Steady stronger pushing; drill, jets, pump, hammer; opening and closing slowly so that the sand packs again before the anchor moves; only expanding for hold, with no reduction of the grip of the sand while moving down.

=== Q697 ===
How it works: The anchor's housing is moved apart and together to create tiny gaps, allowing sand to escape. This reduces friction and allows the anchor to sink deeper.  
Why it works: By creating gaps, the tight packing of sand is disrupted, reducing grip and enabling the anchor to move further into the sand.  
How it meets the restrictions: The solution uses only the motor's movement, no drilling, jets, or hammering, and fits the housing's adjustable design.

=== Q698 ===
How it works: The anchor's housing is moved apart and together to create tiny gaps, allowing sand to flow through and reduce friction.  
Why it works: Alternating opening and closing of the housing creates pressure changes that loosen the sand, enabling the anchor to sink deeper.  
How it meets the restrictions: No drilling, jets, or hammering; uses only the motor to adjust housing, adhering to weak motor and water-covered sand conditions.

=== Q699 ===
How it works: The anchor uses a hydraulic system to slowly expand and contract its housing, creating pressure to break the sand's grip.  
Why it works: The pressure from the expanding housing loosens the tightly packed sand, allowing the anchor to sink deeper.  
How it meets the restrictions: It avoids drilling, water jets, and hammering, using only the motor to move the housing, adhering to the weak motor and environmental constraints.

=== Q700 ===
How it works: The anchor uses a hydraulic system to slowly expand and contract its housing, creating a vacuum that loosens the sand around it.  
Why it works: The vacuum weakens the sand's grip, allowing the anchor to move deeper without being packed tightly.  
How it meets the restrictions: It avoids drilling, water jets, and hammering, using only the motor to adjust the housing.

=== Q701 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the motor moves the housing apart, it rapidly contracts, loosening the sand around the anchor. This allows the anchor to move deeper while resistance is low. Inflowing water helps loosen the sand, enabling the anchor to dig itself upright.

Why it works: The rapid contraction and sand loosening reduce resistance, allowing the anchor to penetrate deeper without excessive force. The two-part housing enables controlled movement, which is essential given the weak motor.

How it meets the restrictions: The solution avoids drilling, jets, and hammering. It uses the motor's ability to move the housing, which is allowed, and relies on water to loosen sand, complying with the constraints.

=== Q702 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the motor moves the housing apart, it rapidly contracts, loosening the sand. This allows the anchor to move deeper while resistance is low. Inflowing water helps loosen the sand, enabling the anchor to dig itself upright.

Why it works: The rapid contraction and loosening of sand reduce resistance, allowing the anchor to penetrate deeper. The two-part housing enables controlled movement, and inflowing water helps maintain low resistance.

How it meets the restrictions: It avoids drilling, water jets, and hammering. The two-part housing allows the motor to operate with minimal force, meeting the weak motor's capability.

=== Q703 ===
How it works: The anchor's housing is moved apart and together to create tiny gaps, allowing sand to flow through. This creates a vacuum that lifts the anchor slightly, reducing sand packing.  
Why it works: The alternating opening and closing of the housing creates pressure changes that help the anchor move deeper by reducing friction and sand grip.  
How it meets the restrictions: It uses no drilling, jets, or hammering, only mechanical movement. The housing can adjust slightly, fitting the weak motor's capabilities.

=== Q704 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the housing is slightly apart, water flows in, loosening the sand. The motor then pushes the housing rapidly together, causing the sand to be squeezed out and the anchor to move deeper.  

Why it works: The inflowing water loosens the sand, reducing resistance. Rapid contraction of the housing creates pressure that expels sand, allowing the anchor to move deeper with less resistance.  

How it meets the restrictions: The solution avoids drilling heads, water jets, and hammering. It uses the motor to move the housing, which is allowed, and works in water-covered sand without additional tools.

=== Q705 ===
How it works: The anchor uses a hydraulic system to slowly expand and contract its housing, creating pressure changes that loosen the sand around it.  
Why it works: The pressure changes weaken the sand's grip, allowing the anchor to move deeper despite the tight packing.  
How it meets the restrictions: It avoids drilling, water jets, and hammering, using only the motor's weak force with precise, controlled movements.

=== Q706 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the motor moves the housing apart, it rapidly contracts, loosening the sand. This allows the anchor to move deeper while resistance is low. Inflowing water helps loosen the sand, enabling the anchor to dig itself upright.

Why it works: Rapid contraction and sand loosening reduce resistance, allowing the anchor to penetrate deeper without excessive force. The two-part housing enables controlled movement, optimizing digging efficiency.

How it meets the restrictions: It avoids drilling, jets, and hammering. The two-part housing and water inflow comply with the weak motor and firm sand conditions.

=== Q707 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the housing is slightly apart, water flows in, loosening the sand. The motor then pushes the anchor deeper while resistance is low. As the sand is loosened by inflowing water, the housing contracts rapidly, allowing the anchor to dig itself upright.

Why it works: The rapid contraction of the housing and loosening of sand by water reduce resistance, enabling the anchor to move deeper with the weak motor.

How it meets the restrictions: The solution avoids drilling heads, water jets, pumps, and hammering. It uses the two-part housing and water inflow to loosen sand, fitting the weak motor and water-covered sand conditions.

=== Q708 ===
How it works: The anchor uses a two-part housing that the motor can move apart and together. When the housing is slightly apart, water flows in, loosening the sand. The motor then pushes the housing rapidly together, causing the sand to be forced out, allowing the anchor to move deeper.  
Why it works: The inflowing water loosens the sand, reducing resistance, and the rapid contraction of the housing creates a suction effect, helping to move the anchor deeper with less force.  
How it meets the restrictions: The solution avoids drilling heads, water jets, and hammering. It uses the motor's ability to move the two-part housing, adhering to the weak motor and water-covered sand conditions.


---
# U09
PROBLEM
A delicate enzyme for a medical test loses its shape within hours when it is warm and moves freely in water. The test must be kept in tropical villages for a year without refrigerators, ice or electricity. If the enzyme is simply dried, it collapses and clumps together and is useless after wetting. Harmless substances may be added to the solution before the test is packed, and it may be dissolved in clean water before use.

PASS CRITERIA
Required: add a protective sugar or similar glass-forming substance (such as trehalose) to the enzyme and dry it gently, so that the substance forms a solid glass around the molecules, which holds their shape and prevents movement and clumping; before use, water dissolves the glass and the enzyme works again. Naming a suitable protective substance added before gentle drying is enough; the word glass is not needed. Freeze-drying or other drying with machines at the factory, before the test is packed, is allowed.

FAILS IF
Cooling or electricity during transport, storage or use in the villages; drying with no protective substance; keeping it in liquid solution only.

=== Q709 ===
How it works: A protective substance is added to the solution before drying, which stabilizes the enzyme molecules. The dry glass holds the molecules in place, and water that dissolves the glass before use reactivates the enzyme without causing it to lose shape.  
Why it works: The protective substance prevents denaturation, while the dry glass maintains structural integrity. When dissolved in water, the enzyme regains its active form.  
How it meets the restrictions: It avoids refrigeration, ice, and electricity, works in tropical conditions, and ensures the enzyme remains functional after drying and rehydration.

=== Q710 ===
How it works: A protective substance is added to the solution before drying, which stabilizes the enzyme molecules. The dry glass holds the molecules in place, and water that dissolves the glass before use reactivates the enzyme without causing it to lose shape.  
Why it works: The protective substance prevents the enzyme from denaturing when dry, and the dry glass maintains structural integrity. When dissolved in water, the enzyme regains its active form.  
How it meets the restrictions: It works without refrigeration, ice, or electricity, and the drying process prevents clumping, ensuring the enzyme remains functional after rehydration.

=== Q711 ===
How it works: A protective substance is added to the solution before drying, which stabilizes the enzyme molecules. The dry glass holds the molecules in place, and water that dissolves the glass before use rehydrates the enzyme without causing it to move freely.  
Why it works: The protective substance prevents the enzyme from denaturing, while the dry glass maintains structural integrity. When dissolved in water, the enzyme regains its shape.  
How it meets the restrictions: It works without refrigeration, ice, or electricity, and the drying process prevents clumping, ensuring the enzyme remains functional after rehydration.

=== Q712 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs water and releases the enzyme slowly.  
Why it works: The hydrogel stabilizes the enzyme when dry, preventing denaturation, and releases it in clean water for use.  
How it meets the restrictions: It requires no refrigeration, ice, or electricity, and remains stable when dried for a year.

=== Q713 ===
How it works: Dry glass holds enzyme molecules in place. Protective substance is added before drying, preventing clumping. When dissolved in water, the enzyme retains its shape.  
Why it works: The protective substance stabilizes the enzyme, and dry glass maintains its structure. Water dissolves the glass, releasing the enzyme without damaging it.  
How it works: The solution meets all restrictions by using dry glass and protective substances, allowing the enzyme to remain functional for a year in tropical conditions.

=== Q714 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs and retains moisture.  
Why it works: The hydrogel prevents the enzyme from denaturing by maintaining a stable environment.  
How it meets the restrictions: The hydrogel remains stable at high temperatures and doesn't clump when dried, allowing safe storage and rehydration in clean water.

=== Q715 ===
How it works: Dry glass holds enzyme molecules in place. Protective substance is added before drying, preventing clumping. When dissolved in water, the enzyme retains its shape.  
Why it works: The protective substance stabilizes the enzyme, and dry glass maintains its structure. Water dissolves the glass, releasing the enzyme without damaging it.  
How it works: The solution meets all restrictions by using dry glass and protective substance, allowing the enzyme to remain functional for a year in tropical conditions.

=== Q716 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs water and releases the enzyme slowly.  
Why it works: The hydrogel protects the enzyme from heat and maintains its structure until rehydration.  
How it meets the restrictions: The hydrogel remains stable at high temperatures, doesn’t require refrigeration, and dissolves in clean water without clumping.

=== Q717 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs and retains moisture.  
Why it works: The hydrogel prevents the enzyme from denaturing by maintaining a stable, hydrated environment.  
How it meets the restrictions: The hydrogel remains stable at high temperatures and does not clump when dried, allowing the enzyme to dissolve cleanly in water when needed.

=== Q718 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs and retains moisture.  
Why it works: The hydrogel prevents the enzyme from denaturing by maintaining a stable environment.  
How it meets the restrictions: The hydrogel remains stable at high temperatures and does not clump when dried, allowing safe rehydration in clean water.

=== Q719 ===
How it works: Dry glass holds enzyme molecules in place. Protective substance is added before drying, preventing clumping. When dissolved in water, the enzyme remains stable.  
Why it works: The protective substance and dry glass preserve the enzyme's structure by preventing movement and collapse. The dissolved glass allows the enzyme to function without denaturation.  
How it works: The solution meets restrictions by using dry glass and protective substance to maintain enzyme integrity. It can be stored for a year without refrigeration and reactivates in clean water.

=== Q720 ===
How it works: Encapsulate the enzyme in a hydrogel matrix that absorbs water and releases the enzyme slowly.  
Why it works: The hydrogel stabilizes the enzyme when dry and allows controlled dissolution in water, maintaining its structure.  
How it meets the restrictions: It requires no refrigeration, electricity, or ice, and remains stable when dried for a year.
