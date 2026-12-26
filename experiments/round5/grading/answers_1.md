# Blind grading, part 1 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U08
PROBLEM
In a cave, a block of rock weighing twenty tons must be split along a straight line. Explosives, hydraulic presses, fire and heavy hammering are forbidden, since vibration could bring down the ceiling. A row of holes, each as wide as a thumb and as deep as an arm, may be drilled gently. Water, wood, and ordinary building materials are available, and the work may take several days.

PASS CRITERIA
Required: fill the row of holes along the line tightly with a material that swells slowly (dry wood that is wetted, expanding mortar, or similar; freezing water if cold is available); its expansion presses on the walls of all holes together and cracks the rock along the row, without blows.

FAILS IF
Explosives, hydraulic presses, hammering, fire; only drilling or sawing through the whole block; filling that does not expand or is loose.

=== Q001 ===
How it works: Fill the drilled holes with tightly packed wood shavings and water. As the water is absorbed, the wood swells, exerting pressure on the rock. Over time, the swelling causes the rock to split along the planned line.

Why it works: The swelling of the wood creates uniform pressure, which gradually separates the rock along the seam. The controlled expansion mimics the pea and water process, leading to a clean split without vibration.

How it meets the restrictions: Uses water, wood, and available materials; no explosives, fire, or heavy tools, avoiding ceiling damage.

=== Q002 ===
How it works: Fill the rock with tightly fitted material that can swell, like dried peas. Pour water to cause slow expansion.  
Why it works: The material swells uniformly, creating pressure that splits the rock along the drilled line.  
How it meets the restrictions: No vibration from explosives or heavy tools; water and wood are available; process is safe for the ceiling.

=== Q003 ===
How it works: Fill the rock with tightly fitted material that can swell, like dried peas. Pour water to cause slow expansion.  
Why it works: The material swells uniformly, creating pressure that splits the rock along the drilled line.  
How it meets the restrictions: No vibration from explosives or heavy tools; water and wood are available; process is safe for the ceiling.

=== Q004 ===
How it works: Fill the rock with water-soluble material, like expanded clay or sand, packed tightly to prevent movement. Cover the rock with a sealed container and pour water over it. The water causes the material to expand, exerting even pressure along the seam, splitting the rock cleanly.

Why it works: The pressure from the expanding material forces the rock to split along the desired line without vibration, mimicking the peas in the story that swell uniformly and split the skull.

How it meets the restrictions: Uses water and available materials, no vibration, and takes days as needed, complying with all safety and method constraints.

=== Q005 ===
How it works: Fill the rock with dried peas and water, then let the peas absorb the water and expand.  
Why it works: The peas swell uniformly, exerting even pressure that splits the rock along the desired line.  
How it meets the restrictions: No explosives, fire, or heavy tools are used; only water and available materials are required.

=== Q006 ===
How it works: Fill the drilled holes with tightly packed wood shavings and water. As the water is absorbed, the wood swells, exerting pressure on the rock. Over time, the swelling causes the rock to split along the desired line.

Why it works: The swelling of the wood creates uniform pressure, which gradually splits the rock without causing vibrations. The natural expansion of the wood mimics the process described in the memoir, where peas swell and split the skull.

How it meets the restrictions: No explosives, fire, or heavy tools are used. The method is slow, allowing several days for the wood to swell safely without risking the ceiling.

=== Q007 ===
How it works: Fill the rock with water and wood to create a tight packing, similar to the peas in the story. Water expands as it freezes, exerting pressure on the packed wood, which in turn applies force along the seam.  
Why it works: The expansion of water when frozen creates enough pressure to split the rock along the desired straight line without vibration.  
How it meets the restrictions: Uses water, wood, and ordinary materials; no explosives, fire, or heavy tools, and allows for a slow, controlled process over days.

=== Q008 ===
How it works: Fill the rock with fine gravel and water, then cover it with a tight-fitting container. Allow the water to seep in, swelling the gravel and exerting even pressure on the rock along the desired seam.

Why it works: The water causes the gravel to expand uniformly, creating consistent pressure that splits the rock along the seam without vibration.

How it meets the restrictions: Uses water and available materials, no vibration, and takes days as needed.

=== Q009 ===
How it works: Fill the rock block with tightly fitted material that can swell, like dried peas. Pour water to cause slow expansion.  
Why it works: The material swells uniformly, creating pressure that splits the rock along the drilled line.  
How it meets the restrictions: No vibration from explosives or heavy tools, uses water and available materials, and allows gradual splitting over days.

=== Q010 ===
How it works: Fill the drilled holes with tightly packed wood shavings and water. As the water is absorbed, the wood swells, exerting pressure on the rock. Over time, the swelling causes the rock to split along the desired line.

Why it works: The wood swells when wet, creating consistent pressure that gradually splits the rock without vibration. The swelling is uniform, ensuring a clean split along the drilled line.

How it meets the restrictions: No explosives, fire, or heavy tools are used. The method is slow but safe, avoiding vibrations that could damage the ceiling.

=== Q011 ===
How it works: Fill the rock with dried peas and water, then let the peas absorb the water and expand.  
Why it works: The peas swell uniformly, exerting even pressure that splits the rock along the desired line.  
How it meets the restrictions: No explosives, fire, or heavy tools are used; only water, wood, and available materials are required.

=== Q012 ===
How it works: Fill the rock with dried peas and water, then let the peas absorb the water and expand.  
Why it works: The peas swell uniformly, exerting even pressure that splits the rock along the desired line.  
How it meets the restrictions: No explosives, fire, or heavy tools are used; only water, wood, and building materials are required.


---
# U18
PROBLEM
A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.

PASS CRITERIA
Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.

FAILS IF
Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.

=== Q013 ===
How it works: Use a machine to print and test nozzles randomly, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where slight variations lead to better performance over generations.  
How it meets the restrictions: Avoids exhaustive testing, uses randomness and selection to find optimal shapes efficiently.

=== Q014 ===
How it works: Use a machine to print and test 100 random nozzle shapes daily, selecting the best ones to produce the next generation.  
Why it works: Mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: Avoids exhaustive calculation, uses automation, and focuses on incremental improvement.

=== Q015 ===
How it works: Use the machine to generate and test nozzles randomly, selecting the best few each day to produce the next generation.  
Why it works: Random mutations (tiny changes) allow the system to explore new shapes, while selection ensures only the best-performing nozzles are passed on, mimicking natural evolution.  
How it meets the restrictions: It avoids exhaustive search by focusing on incremental improvements, using the machine's capacity to test and breed nozzles efficiently.

=== Q016 ===
How it works: Use the machine to print and test hundred random nozzles daily, selecting the best few to produce the next generation with small random changes to the thirty numbers.  
Why it works: Evolutionary process mimics natural selection, where small random changes lead to better performance over generations.  
How it meets the restrictions: Avoids exhaustive testing, uses available machine capabilities, and focuses on improving spray quality through iterative refinement.

=== Q017 ===
How it works: Use the machine to generate and test nozzles randomly, selecting the best few each day to produce the next generation.  
Why it works: Random mutations (tiny changes) allow the system to explore new shapes, while selection ensures only better-performing nozzles are passed on.  
How it meets the restrictions: It avoids exhaustive testing, uses available machinery, and follows the random mutation and selection process described.

=== Q018 ===
How it works: Use the machine to generate and test nozzles randomly, selecting the best few each day to produce the next generation.  
Why it works: Random mutations (tiny changes) allow the system to explore new shapes, while selection ensures only the best-performing nozzles are passed on, mimicking natural selection.  
How it meets the restrictions: It avoids exhaustive search by focusing on incremental improvements, stays within the machine's capacity, and doesn't require understanding the thirty numbers' influence.

=== Q019 ===
How it works: Use the machine to print and test nozzles daily, selecting the best ones to produce the next generation of nozzles.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available resources efficiently, and adapts to the liquid's properties.

=== Q020 ===
How it works: Use the machine to print and test nozzles daily, selecting the top few each day to produce the next batch.  
Why it works: Random mutations (small changes) lead to better nozzles over time, mimicking natural selection.  
How it meets the restrictions: It avoids exhaustive testing, uses available machinery, and relies on gradual improvement.

=== Q021 ===
How it works: Use the machine to print and test nozzles daily, selecting the top few each day to produce the next batch.  
Why it works: This mimics natural selection, where small random changes lead to better performance over time.  
How it meets the restrictions: It avoids exhaustive testing, uses available resources efficiently, and adapts to the liquid's properties.

=== Q022 ===
How it works: Use the machine to print and test random nozzles, selecting the best few each day. Repeat this process, allowing small random changes in the thirty numbers each generation.  
Why it works: This mimics natural selection, where only the best-performing nozzles are allowed to "reproduce," gradually improving the design through small, random variations.  
How it meets the restrictions: It avoids exhaustive testing, uses the machine efficiently, and relies on measured performance rather than theoretical calculation.

=== Q023 ===
How it works: Use the machine to print and test hundred random nozzles daily, selecting the best few to produce the next generation with small random changes to the thirty numbers.  
Why it works: Mimics natural selection, gradually improving the spray performance through iterative refinement.  
How it meets the restrictions: Avoids exhaustive testing, uses available resources efficiently, and adheres to the machine's capacity.

=== Q024 ===
How it works: Use a machine to print and test 100 nozzles daily, selecting the top few for reproduction. Each new nozzle is slightly modified from the best ones, mimicking natural selection.  
Why it works: This process, like evolution, finds optimal shapes through random variation and selective breeding, efficiently narrowing down the best solutions.  
How it meets the restrictions: It avoids exhaustive calculations, uses only 100 shapes per day, and leverages automated testing to find effective nozzles quickly.


---
# U65
PROBLEM
A cart drives at constant speed along shelves and is to photograph the labels. The light is weak, so the camera must expose for half a second, and in this time the picture blurs because of the travel. The cart may neither stop nor go slower. Additional light, a more sensitive camera and subsequent calculation are ruled out. The camera sits on a rail on the cart, twenty centimeters long, on which a motor can push it quickly forward and backward.

PASS CRITERIA
Required: during the exposure the camera moves backward on the rail at the speed of the cart, so it stands still relative to the shelf; then it is quickly moved forward to the front end; repeat with next photo.

FAILS IF
Stopping or slowing, light, sensitive camera, calculation; camera fixed on the cart; moving the camera forward during exposure.

=== Q025 ===
How it works: The camera is mounted on a rail that moves backward on the cart, making it appear stationary relative to the shelf. When the cart moves, the rail moves the camera in the opposite direction, compensating for the cart's motion.  

Why it works: The rail's backward movement cancels the cart's forward motion, keeping the camera still relative to the shelf. This allows the camera to take a clear photo without blur during the half-second exposure.  

How it meets the restrictions: The rail can move quickly forward and backward, allowing the camera to stay still. The cart continues at constant speed, and no stopping or slowing is required.

=== Q026 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it appear stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot without stopping.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick return allows continuous operation without changing speed.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and no additional light or equipment is used.

=== Q027 ===
How it works: The camera is mounted on a rail that moves backward while the cart moves forward, making the camera appear stationary relative to the shelf. The rail's quick forward and backward motion compensates for the cart's movement, allowing the camera to capture sharp images during the half-second exposure.

Why it works: The rail's motion cancels the cart's movement, keeping the camera still relative to the labels. The quick return motion ensures the camera can reset rapidly for the next shot without stopping or slowing the cart.

How it meets the restrictions: The cart continues at constant speed, the camera doesn't stop or slow, and no additional light or equipment is used.

=== Q028 ===
How it works: The camera is mounted on a rail that moves backward at a constant speed, matching the cart's movement, so the camera appears stationary relative to the shelf. When the cart moves, the rail moves the camera in the opposite direction, keeping the camera still relative to the shelf.  

Why it works: This setup ensures the camera remains still relative to the shelf during exposure, preventing blur caused by motion. The rail's movement compensates for the cart's movement, allowing the camera to capture sharp images.  

How it meets the restrictions: The camera does not stop or slow down; it only moves back and forth on the rail, which is allowed. No additional light or equipment is needed, and the solution adheres to the constraints.

=== Q029 ===
How it works: The rail on the cart is aligned with the direction of motion. The camera is mounted on the rail, which moves at the same speed as the cart. The rail's motor moves the camera back and forth at a frequency that matches the frame rate of the camera, creating a stable image.  

Why it works: The back-and-forth motion of the camera on the rail compensates for the cart's movement, keeping the camera steady relative to the labels. This stabilizes the image despite the cart's motion.  

How it meets the restrictions: The solution does not stop or slow the cart, uses no additional light or camera, and operates within the cart's movement constraints.

=== Q030 ===
How it works: The camera is mounted on a 20 cm rail attached to the cart. A motor pushes the rail rapidly back and forth, matching the cart's speed. This rapid movement ensures the camera's exposure time of 0.5 seconds aligns with the rail's motion, keeping the camera steady relative to the labels.  

Why it works: The rail's rapid movement compensates for the cart's motion, keeping the camera stable during exposure. The 0.5-second exposure matches the rail's movement, preventing blur.  

How it meets the restrictions: The cart continues at constant speed, no stopping or slowing is required. The solution uses existing infrastructure and avoids additional light or equipment.

=== Q031 ===
How it works: The camera is mounted on a 20 cm rail attached to the cart. A motor pushes the rail quickly back and forth, aligning the camera with the labels during the 0.5 second exposure.  
Why it works: The rail movement synchronizes with the cart's motion, ensuring the camera is positioned correctly during exposure, preventing blur.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and the solution uses existing components without adding light or modifying the camera.

=== Q032 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it appear stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick movement allows rapid repositioning without stopping the cart.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and no additional light or equipment is used.

=== Q033 ===
How it works: The camera is mounted on a 20 cm rail attached to the cart. A motor moves the rail quickly back and forth, aligning the camera with the labels during the 0.5 second exposure.  
Why it works: The rapid movement of the rail ensures the camera captures the label in focus during the exposure time, compensating for the cart's motion.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing is required, and the solution avoids additional light or equipment.

=== Q034 ===
How it works: The rail is synchronized with the cart's movement so that the camera moves backward at the same speed the cart moves forward. This cancels out the motion, keeping the camera still relative to the labels.  
Why it works: Relative motion is canceled, preventing blur during the 0.5-second exposure.  
How it meets the restrictions: No stopping, slowing, or additional light is needed; the rail allows precise, rapid movement without violating constraints.

=== Q035 ===
How it works: The rail is attached to the cart, and the camera is moved back and forth on the rail at a speed that matches the cart's speed. This motion cancels out the cart's movement, keeping the camera steady relative to the labels.  
Why it works: The camera's movement along the rail compensates for the cart's forward motion, effectively freezing the scene during the 0.5-second exposure.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing is required, and no additional light or equipment is used.

=== Q036 ===
How it works: The camera moves backward on the rail at the same speed as the cart, making it stationary relative to the shelf. Quick return to the front end between photos ensures the camera is ready for the next shot.  
Why it works: The camera remains still relative to the shelf during exposure, preventing blur. The quick return allows continuous operation without stopping.  
How it meets the restrictions: The cart continues at constant speed, no stopping or slowing, and the solution uses existing components without additional light or equipment.


---
# U07
PROBLEM
A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.

PASS CRITERIA
Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.

FAILS IF
Storing the finished mixture; batteries, flames; slow reaction without separation of the components.

=== Q037 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the reaction is delayed until needed, and the one-time mixing releases heat quickly.  
How it meets the restrictions: The button is pressed once, triggering a single reaction. No batteries are used, and no flames are produced. Heat is generated rapidly and only when needed.

=== Q038 ===
How it works: A pre-mixed chemical compound is stored in a sealed container with a temperature-sensitive valve. When the button is pressed, the valve opens, allowing the chemicals to react and generate heat.  
Why it works: The reaction is rapid and produces a controlled burst of heat, sufficient to warm the capsule in two seconds.  
How it meets the restrictions: The chemicals are stored separately until needed, avoiding immediate reaction. The heat is generated only when the button is pressed, complying with the no-flames and battery constraints.

=== Q039 ===
How it works: A pre-mixed chemical compound is stored in a sealed, insulated container. When the button is pressed, a mechanical trigger releases a catalyst, initiating a rapid exothermic reaction that generates heat.  
Why it works: The catalyst initiates the reaction only when needed, allowing controlled heat generation without prior mixing.  
How it meets the restrictions: The reaction is contained and occurs instantly, avoiding battery drain and fire risks. The capsule can be reset by re-sealing the container, ensuring it works once every ten years.

=== Q040 ===
How it works: A chemical storage sac holds a non-reactive liquid, while a thick-walled chamber stores a solid powder. A muscle-actuated mechanism keeps them separated. When the button is pressed, the muscle pushes the two substances together, triggering a rapid exothermic reaction that generates intense heat within two seconds.

Why it works: The controlled mixing of the two substances in a confined space creates a rapid, localized exothermic reaction, producing the needed heat without continuous power or flame.

How it meets the restrictions: The chemicals are stored separately for up to ten years, the button is the only action required, and the reaction occurs instantly upon activation, avoiding battery drain and fire risks.

=== Q041 ===
How it works: A pre-mixed chemical compound is stored in a sealed container with a temperature-sensitive valve. When the button is pressed, the valve opens, allowing the chemicals to mix and react, generating heat.  
Why it works: The reaction is exothermic and produces a rapid, controlled burst of heat within two seconds.  
How it meets the restrictions: The chemicals are pre-mixed but remain inactive until triggered, avoiding immediate reaction. The heat is generated on demand, using no batteries or flames.

=== Q042 ===
How it works: A chemical storage sac holds a non-reactive liquid, while a thick-walled chamber stores a solid powder. A muscle-actuated mechanism keeps them separated. When the button is pressed, the muscle opens, mixing the substances in a confined space, triggering a rapid exothermic reaction.

Why it works: The controlled mixing in a confined area allows for a rapid, intense heat release without prior reaction, ensuring the reaction occurs only when needed.

How it meets the restrictions: The chemicals are stored separately for ten years, the button activates the reaction only when needed, and the design avoids flames or continuous power use.

=== Q043 ===
How it works: A sealed capsule contains two stable chemicals in separate compartments. A mechanical button, when pressed, releases a barrier, allowing the chemicals to mix and produce rapid heat.  
Why it works: The controlled mixing triggers an exothermic reaction, generating heat quickly and efficiently.  
How it meets the restrictions: The chemicals remain stable until activated, avoiding immediate reaction. The button ensures one-time use, and no external power or flames are required.

=== Q044 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the reaction remains dormant until needed, and the one-time mixing releases a controlled burst of heat.  
How it meets the restrictions: The button is pressed only once, using no batteries or flames, and the heat is generated instantly within two seconds.

=== Q045 ===
How it works: A mechanical button activates a spring-loaded mechanism that separates two pre-stored, stable chemicals in separate chambers. When pressed, the barrier opens, allowing the chemicals to mix and release heat rapidly.  
Why it works: The chemicals are stored separately to prevent premature reaction. The mechanical button ensures the reaction only occurs when needed, providing a controlled, instant heat source.  
How it meets the restrictions: The system uses no batteries, no flames, and the reaction is triggered only by the button press, ensuring safety and compliance with all constraints.

=== Q046 ===
How it works: A sealed capsule contains two stable chemicals in separate compartments. A mechanical button, when pressed, releases a barrier, allowing the chemicals to mix and produce rapid heat.  
Why it works: The separation ensures stability during storage, and the controlled mixing on demand triggers an immediate exothermic reaction, generating sufficient heat in two seconds.  
How it meets the restrictions: No batteries are used, no flames are produced, and the reaction is triggered only when needed, ensuring safety and compliance with all constraints.

=== Q047 ===
How it works: Two separate containers with stable substances are kept apart by a barrier. A mechanical button, when pressed, removes the barrier, allowing the substances to mix. The mixing releases heat instantly.  
Why it works: The separation ensures the substances don’t react until needed, and the one-time mixing releases heat quickly.  
How it meets the restrictions: The button is pressed only once, using no batteries or flames, and the heat is generated instantly within two seconds.

=== Q048 ===
How it works: A mechanical button triggers a piston that mixes two separate chemicals from sealed compartments. The mixture reacts instantly, generating heat within two seconds.  
Why it works: The reaction is exothermic and produces sufficient heat quickly. The sealed compartments prevent premature reaction.  
How it meets the restrictions: Chemicals are stored safely for ten years. The button is the only action needed. No batteries or flames are used.


---
# U67
PROBLEM
An air duct leads to a clean room. Dust of all sizes should stick to its walls and not come loose again. A sticky coating works well, but after two weeks it is covered with dust, and nothing more sticks. The duct may not be opened, and filter mats, which would hinder the air, water sprays and electric fields are ruled out. A thick, sticky, harmless liquid and small quiet drives inside the wall are available.

PASS CRITERIA
Required: the sticky layer on the walls is kept moving slowly (by belt, small brushes, gravity/drives) and carries the caught dust away to a collecting point outside the airflow; fresh sticky liquid is constantly supplied at the other end, so the surface always stays sticky.

FAILS IF
Fixed coating, replaced by hand; filter mat; water spray; electric field; moving without removal of the dust or without fresh sticky surface.

=== Q049 ===
How it works: A thick, sticky liquid is continuously applied to the duct walls using small drives inside the wall, replacing the old coating as it becomes covered with dust. The sticky layer traps dust particles, preventing them from becoming airborne.

Why it works: The continuous application ensures the sticky layer remains effective by constantly renewing it, preventing dust from settling and reducing the risk of particles becoming loose. The small drives operate quietly and do not interfere with airflow.

How it meets the restrictions: The solution does not require opening the duct, uses no filters, sprays, or electric fields, and employs available materials and mechanisms.

=== Q050 ===
How it works: A sticky liquid is continuously applied to the duct wall using small drives inside the wall, replacing the old coating as it becomes dust-covered. The liquid adheres to the duct surface, trapping dust particles.  
Why it works: The sticky liquid forms a new, effective coating that prevents dust from loosening. The continuous application ensures the coating remains fresh and functional.  
How it meets the restrictions: No opening is needed, no filters or sprays are used, and the system is quiet and harmless.

=== Q051 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous, sticky coating. Small quiet drives (pumps or injectors) periodically apply the liquid to maintain the coating.  
Why it works: The sticky liquid traps dust particles on the walls, preventing them from becoming airborne. The periodic application ensures the coating remains effective over time.  
How it meets the restrictions: The solution does not require opening the duct, uses no filters or mechanical components that could interfere with air flow, and avoids water or electric fields.

=== Q052 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous sticky coating. Small quiet drives move the liquid along the walls to renew the coating and prevent dust from settling.  
Why it works: The sticky liquid traps dust particles, and the movement ensures even coverage, preventing dust from accumulating and becoming ineffective. The continuous renewal keeps the coating active.  
How it meets the restrictions: The solution does not open the duct, uses no filters or sprays that would interfere with air, and operates quietly without electrical components.

=== Q053 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a new coating every two weeks. Small drives inside the wall move the liquid layer, ensuring it stays fresh and sticky. Dust is carried by air and sticks to the wall, accumulating without loosening.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and maintain adhesion. The movement ensures the coating is refreshed, keeping it effective.

How it meets the restrictions: No duct opening is needed. No filters, sprays, or electric fields are used. The solution uses available resources and maintains air quality.

=== Q054 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a fresh coating. Small drives inside the wall move the liquid layer, ensuring it stays fresh and covers any accumulated dust. Dust is carried by air to the wall, where it sticks to the sticky layer.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and ensure the coating remains effective. The movement keeps the layer active, preventing dust from becoming a barrier.

How it meets the restrictions: No opening is needed, no filters or sprays are used, and the solution is quiet and harmless. The sticky liquid and drives are available, meeting all constraints.

=== Q055 ===
How it works: A thick, sticky liquid is applied to the duct walls to create a coating that traps dust. Small quiet drives inside the wall continuously move the liquid upward, replenishing the coating and keeping it effective.  
Why it works: The sticky liquid adheres dust particles, preventing them from becoming airborne. The drives ensure the coating is refreshed, maintaining its effectiveness over time.  
How it meets the restrictions: The solution uses available materials, doesn’t require opening the duct, and avoids filters, sprays, or electric fields.

=== Q056 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous sticky coating. Small quiet drives inside the wall continuously move the liquid to renew the coating, preventing dust from settling and ensuring it remains sticky.  
Why it works: The sticky liquid traps dust particles, and the renewal process keeps the coating effective by preventing dust from making it non-sticky.  
How it meets the restrictions: The solution does not require opening the duct, uses no filters or mats, and avoids water or electric fields.

=== Q057 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a new coating every two weeks. Small drives inside the wall move the liquid layer, ensuring it remains fresh and sticky. Dust is carried by air and sticks to the wall, accumulating without loosening.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and maintain adhesion. The liquid's stickiness ensures dust sticks permanently, while the movement prevents it from becoming too thick or dirty.

How it meets the restrictions: No duct opening is needed. No filters, sprays, or electric fields are used. The solution uses available resources and maintains air quality.

=== Q058 ===
How it works: A thick, sticky liquid is continuously applied to the duct walls using small quiet drives, replacing the old coating every two weeks. The liquid ensures dust sticks permanently.  
Why it works: The sticky liquid creates a durable, dust-adhesive layer that prevents dust from loosening. The small drives ensure even application without noise or interference.  
How it meets the restrictions: No opening is needed, no filters or sprays are used, and the solution is harmless. The liquid is applied internally, avoiding air, water, and electric field issues.

=== Q059 ===
How it works: A sticky liquid is continuously applied to the duct walls using small drives inside the wall, replacing the old coating as it becomes dust-covered. The liquid ensures dust sticks to the wall, preventing it from becoming airborne.

Why it works: The sticky liquid adheres to dust particles, keeping them fixed. Continuous application ensures the coating remains effective, and the small drives maintain the layer without disrupting airflow.

How it meets the restrictions: No opening is required, no filters or sprays are used, and the solution is quiet and harmless. The system operates continuously, maintaining a clean environment.

=== Q060 ===
How it works: A thick, sticky liquid is continuously applied to the duct walls using small quiet drives, replacing the old coating. The liquid forms a new sticky layer that traps dust particles.  
Why it works: The sticky liquid effectively adheres dust, preventing it from loosening. The small drives ensure even application without noise or disruption.  
How it meets the restrictions: The method doesn’t open the duct, avoids filters or sprays, and uses available resources efficiently.


---
# U48
PROBLEM
A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.

PASS CRITERIA
Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.

FAILS IF
Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)

=== Q061 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The solution relies on surface properties and natural drying, adhering to time and method constraints.

=== Q062 ===
How it works: Place the drop on a highly wettable, smooth surface. Allow it to dry slowly, letting the edge dry faster than the center. As the edge dries, the glass particles are drawn outward along the edge.  

Why it works: The edge dries faster, creating a concentration of particles along the boundary. The particles align in a narrow line due to capillary action and surface tension.  

How it works: The method uses natural drying and surface tension, avoiding external forces. It meets all restrictions by not using centrifuges, filters, or external fields.

=== Q063 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action, forming a narrow, visible line.  
Why it works: Capillary action pulls the particles into the grooves as the water dries, concentrating them in a line. The texture ensures particles stay close together, making them visible.  
How it meets the restrictions: No centrifuges, filters, or magnets are used. The surface is chosen, and the process works within an hour as evaporation is natural and particles remain non-sticky.

=== Q064 ===
How it works: Place the drop on a highly wettable, non-porous surface. Allow it to dry naturally. As the edge dries faster, the particles migrate to the edge, forming a narrow line.  
Why it works: Faster drying at the edge creates a concentration gradient, causing particles to move toward the drier area. The edge clings to the surface, trapping particles in a line.  
How it meets the restrictions: No external devices are used. Particles are not sticky or sinking. The process is natural and within the one-hour time frame.

=== Q065 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The solution uses natural drying and surface properties, adhering to time and method constraints.

=== Q066 ===
How it works: Place the drop on a textured surface with microscopic grooves. The glass particles, being tiny and non-sticky, will align along the grooves due to capillary action and surface tension.  
Why it works: The grooves guide the particles into a narrow line as the drop dries, leveraging natural forces without external devices.  
How it meets the restrictions: No centrifuges, filters, or electric fields are used. The method is passive, non-invasive, and allows for visible alignment within an hour.

=== Q067 ===
How it works: Place the drop on a highly wettable, smooth surface. As the drop dries, the edge dries faster, creating a thin, dark border due to concentrated particles. The particles are drawn toward the edge by capillary action and collect in a narrow line.  
Why it works: Faster drying at the edge causes particles to migrate toward the boundary, concentrating them into a visible line. The physical process naturally gathers particles without external forces.  
How it works: Uses natural drying and capillary action, avoiding centrifuges, filters, etc. Meets time and surface constraints.

=== Q068 ===
How it works: Place the drop on a wettable surface with a fixed edge. The edge dries faster, creating a current that pushes glass particles toward the edge.  
Why it works: Faster drying at the edge causes the liquid to flow from the center to the edge, collecting particles in a narrow line.  
How it meets the restrictions: No centrifuges, filters, or magnets are used. The solution uses natural drying and surface properties, adhering to time and method constraints.

=== Q069 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action, aligning in a narrow line.  
Why it works: Capillary forces pull the particles into the grooves as the water dries, concentrating them into a visible line. The texture ensures particles stay in place without sticking.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The surface is chosen to facilitate capillary action, and the process occurs naturally over an hour.

=== Q070 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves guide the particles into a narrow line as the water dries, leveraging surface tension and evaporation to concentrate them.  
How it meets the restrictions: No centrifuges, filters, or external fields are used. The process is passive, and the particles remain non-sticky and non-sinking.

=== Q071 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action.  
Why it works: The grooves create channels that guide the particles into a narrow line as the water dries. The particles are evenly spaced due to the structured surface.  
How it works: The method uses only physical forces (capillary action and evaporation), avoiding centrifuges, filters, and external fields. The particles remain visible and non-sticky, meeting all constraints.

=== Q072 ===
How it works: Place the drop on a textured surface with microscopic grooves. As the water evaporates, the glass particles are drawn into the grooves by capillary action, forming a narrow, visible line.  
Why it works: Capillary forces pull the particles into the grooves as the water dries, concentrating them in a line. The texture ensures particles align closely.  
How it meets the restrictions: No centrifuges, filters, or magnets are used. The surface is chosen, and the process occurs within an hour as evaporation is natural and controlled.


---
# U10
PROBLEM
A two-legged robot travels across open country by hopping. In each landing, its motors brake the fall, and for each takeoff they must do the entire work again, so the battery is empty after a kilometer. The robot must continue to hop, at the same height and pace. Wheels and a larger battery are ruled out. The motors are already as efficient as possible, and using them as generators during landing has been tried and returns almost nothing, but the construction of the legs may be changed freely.

PASS CRITERIA
Required: put an elastic element (spring, elastic tendon) in the legs, which is loaded by the landing and gives back the energy in the next takeoff; motors only replace the losses or hold/tune the spring.

FAILS IF
Larger battery, wheels, lower hops; only better motors; only recovering energy electrically through the motors; cushioning that absorbs the energy and turns it into heat.

=== Q073 ===
How it works: The robot's legs are equipped with elastic tendons that store energy during landing and release it during takeoff.  
Why it works: The tendons act as springs, reducing the energy needed for each takeoff by returning stored energy, thus lowering the motor workload.  
How it meets the restrictions: The solution uses existing motors as primary power sources, avoids wheels, and does not require a larger battery, adhering to the constraints.

=== Q074 ===
How it works: Incorporate a spring in the leg that stores energy during landing and releases it during takeoff.  
Why it works: The spring stores kinetic energy from landing, reducing the work needed for takeoff.  
How it meets the restrictions: The spring is added to the legs, not altering the motors or using wheels.

=== Q075 ===
How it works: Add a tendon-like structure to the robot's legs to store and release energy during landing and takeoff.  
Why it works: The tendon stores kinetic energy upon landing and releases it during takeoff, reducing the need for battery power.  
How it meets the restrictions: The solution uses existing motors and legs, avoids wheels or larger batteries, and doesn't require changing motor efficiency.

=== Q076 ===
How it works: Incorporate a tendon-like spring in the leg that stores energy during landing and releases it during takeoff.  
Why it works: The spring absorbs the impact of landing, reducing the energy needed for takeoff, thus decreasing motor workload.  
How it meets the restrictions: The spring is added to the legs, not the wheels or battery, and does not require changing motor efficiency.

=== Q077 ===
How it works: Incorporate a tendon-like structure in the legs to store and release energy during landing and takeoff.  
Why it works: The tendon stores kinetic energy upon landing and releases it during takeoff, reducing the need for battery power.  
How it meets the restrictions: The design uses existing motors efficiently, avoids wheels, and allows leg modification without violating efficiency constraints.

=== Q078 ===
How it works: Attach elastic tendons to the robot's legs, mimicking the kangaroo's biological mechanism. During landing, the tendons store energy, reducing the need for motor input. On takeoff, the stored energy is released to assist movement.

Why it works: The elastic tendons store kinetic energy during landing, which is then reused for takeoff, reducing the energy demand on the motors.

How it meets the restrictions: Tendons are added to the legs, which is allowed. No wheels or larger batteries are used. Motors remain efficient, and the solution does not rely on generating energy during landing.

=== Q079 ===
How it works: Incorporate a spring in the leg that stores energy during landing and releases it during takeoff.  
Why it works: The spring stores kinetic energy from landing, reducing the work needed for takeoff.  
How it meets the restrictions: The spring is added to the legs, not the wheels or battery, and doesn’t require changing motor efficiency.

=== Q080 ===
How it works: Incorporate a tendon-like structure in the legs to store and release energy during landing and takeoff.  
Why it works: The tendon stores kinetic energy upon landing and releases it during takeoff, reducing the need for battery power.  
How it meets the restrictions: Uses existing motors efficiently, avoids adding wheels or larger batteries, and allows leg redesign without violating constraints.

=== Q081 ===
How it works: Incorporate a spring-like tendon in the legs to store energy during landing and release it during takeoff.  
Why it works: The tendon acts as a mechanical spring, reducing the energy needed from the motors by returning stored energy.  
How it meets the restrictions: The design uses existing motors as primary actuators, avoids wheels, and doesn't require a larger battery, complying with all constraints.

=== Q082 ===
How it works: Attach a tendon-like elastic structure to the robot's legs, which stores energy during landing and releases it during takeoff.  
Why it works: The elastic structure acts as a spring, reducing the energy needed for takeoff by recovering energy from landings.  
How it meets the restrictions: The design uses existing motors efficiently, avoids adding wheels or a larger battery, and allows leg modification without violating constraints.

=== Q083 ===
How it works: Incorporate a spring-like tendon in each leg to store energy during landing and release it during takeoff.  
Why it works: The tendon acts as a mechanical spring, reducing the energy needed from motors by returning stored energy.  
How it meets the restrictions: The design uses existing motors as energy sources, avoids wheels, and doesn't require a larger battery.

=== Q084 ===
How it works: The robot's legs are equipped with elastic tendons that store energy during landing and release it during takeoff.  
Why it works: The tendons act like springs, reducing the energy needed for each takeoff by recovering energy from landings.  
How it meets the restrictions: The design uses only the existing motors for propulsion, avoids wheels and larger batteries, and modifies the leg structure without compromising the robot's height or pace.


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

=== Q087 ===
How it works: Robots use a rotating, encrypted hash of their group's shared password, updated daily by a central trusted node.  
Why it works: The hash changes slowly, allowing gradual synchronization among robots, while maintaining uniqueness.  
How it meets the restrictions: No central computer is needed as hashes are shared during meetings. Passwords are not fixed, and encryption prevents theft.

=== Q088 ===
How it works: Robots use a dynamic, pairwise exchange of unique, time-varying numerical codes during meetings. Each robot generates a new code daily, which is shared with paired robots.  
Why it works: The changing codes prevent memorization or theft, as the password is never fixed. Pairwise exchanges ensure only known robots can access the depot.  
How it meets the restrictions: No central system or internet required. Codes are short-lived, avoiding long-term secrets. Rare stranger meetings minimize unauthorized access.

=== Q089 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared code that drifts slowly.  
Why it works: The shared code evolves gradually, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet is needed; numbers are exchanged in person, ensuring security through frequent, small interactions.

=== Q090 ===
How it works: Robots exchange and mix numbers at meetings, creating a shared, evolving code.  
Why it works: The common code drifts slowly, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet required; code changes gradually, resisting theft.

=== Q091 ===
How it works: Robots use chemical markers, like ant pheromones, to identify group members. When two robots meet, they exchange and mix these markers, creating a unique group signature that evolves over time.  
Why it works: The evolving signature ensures only group members can recognize each other, as strangers cannot replicate the mixture.  
How it meets the restrictions: No central computer or internet is needed. The dynamic signature resists theft and adapts to frequent meetings, ensuring security without fixed passwords.

=== Q092 ===
How it works: Robots use a dynamic, ever-changing numerical code generated by a decentralized algorithm, updated frequently based on pairwise interactions.  
Why it works: The code changes regularly, making it hard for outsiders to guess or track. Pairwise exchanges ensure only known members can share the code.  
How it meets the restrictions: No central computer or internet required. Code updates via direct robot-to-robot communication, ensuring security without fixed secrets.

=== Q093 ===
How it works: Robots use a dynamic, evolving code based on repeated pairwise interactions, where they exchange and mix numbers like ants sharing wax.  
Why it works: The code drifts slowly, making it hard for outsiders to replicate, and small changes prevent easy infiltration.  
How it meets the restrictions: No central system, no internet, and constant exchange ensure the code adapts, while rare stranger meetings limit breaches.

=== Q094 ===
How it works: Robots use a dynamic, ever-changing hash based on time and location, exchanged in pairs.  
Why it works: The hash changes frequently, making it hard to steal or replicate.  
How it meets the restrictions: No central computer or internet needed; pairwise exchanges ensure security without fixed passwords.

=== Q095 ===
How it works: Robots use chemical markers applied to their surfaces, which change over time based on environmental factors and interactions.  
Why it works: The markers drift and mix with others, creating a unique group signature that evolves with the group.  
How it meets the restrictions: No central system is needed; markers are hard to steal or copy, and frequent interactions maintain the group's identity.

=== Q096 ===
How it works: Robots use a dynamic scent-based identifier, generated by a unique chemical mixture exchanged during pairwise meetings.  
Why it works: The mixture evolves over time, ensuring uniqueness and adaptability, similar to ant pheromones.  
How it meets the restrictions: No central system is needed; the scent changes naturally, resisting theft and ensuring only group members share the same evolving pattern.


---
# U75
PROBLEM
A drifting measuring probe is to travel forty kilometers up a river mouth, against the average current. It has no propeller, sails or anchor, and cannot be towed. The tide makes the water flow upstream for six hours and downstream for six hours, the latter somewhat more strongly. The current is fast near the surface and almost zero at the bottom. The probe can only make itself a little heavier or lighter, and it can feel by the salt content and pressure whether the tide is rising or falling.

PASS CRITERIA
Required: when the tide flows upstream (rising), the probe becomes lighter and rises to the fast upper water, being carried upstream; when the tide flows out, it becomes heavier and sinks to the bottom (or near it), where there is hardly any current; repeat at each tide, net movement upstream.

FAILS IF
Propeller, sail, anchor, towing; staying at one depth; rising during the outgoing tide.

=== Q097 ===
How it works: The probe is made slightly heavier and rests at the bottom. During high tide, it is carried upstream by the fast surface current. When the tide turns, the probe remains at the bottom, where the current is weak, allowing it to drift downstream.  
Why it works: The probe uses the difference in current strength between the surface and bottom. High tide pushes it upstream, while low tide allows it to drift downstream naturally.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight slightly and uses tide-induced currents, complying with the constraints.

=== Q098 ===
How it works: The probe is made slightly heavier to sink to the bottom during downstream tides. When the tide is rising, it floats upstream with the fast surface current.  
Why it works: The probe uses the difference in current speed between the surface and bottom. During downstream tides, it sinks to the bottom, where the current is weak, and floats upstream with the strong surface current during rising tides.  
How it meets the restrictions: It only adjusts weight slightly, uses natural currents, and senses tides via salt content and pressure without external propulsion.

=== Q099 ===
How it works: The probe uses a adjustable ballast system to change its weight slightly, matching the tide's flow. When the tide is rising (upstream), it becomes slightly heavier to sink to the bottom. When the tide is falling (downstream), it becomes lighter to float to the surface.

Why it works: By adjusting its weight, the probe aligns with the tide's movement. During high tide (upstream), it sinks to the bottom where the current is weak. During low tide (downstream), it floats to the surface where the current is strong, allowing it to be carried upstream.

How it meets the restrictions: The probe can adjust its weight slightly, uses salt content and pressure to detect tides, and doesn't require propulsion, sails, or anchors.

=== Q100 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the river water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, allowing the probe to float. As the tide recedes, the probe becomes slightly denser to sink and ride the downstream current.  
How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion, and senses salt content and pressure to determine tide direction.

=== Q101 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, so the probe floats, using the upstream current. During low tide, it becomes denser to sink, using the stronger downstream current to move forward.  
How it meets the restrictions: It adjusts weight without propulsion, uses salt content and pressure to detect tides, and moves with the current without needing sails, anchors, or towing.

=== Q102 ===
How it works: The probe uses a flexible, buoyant hull that adjusts its density based on salt content. When the tide is rising (freshwater), it becomes less dense and floats upstream. When the tide is falling (saltwater), it becomes denser and sinks to the bottom, where the current is weaker.  
Why it works: The probe exploits the density difference between freshwater and saltwater. During high tide, it floats with the current; during low tide, it sinks to the bottom, where it is carried upstream by the faster surface current.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight via salt content and uses the natural current variation to move upstream.

=== Q103 ===
How it works: The probe uses a adjustable ballast system to adjust its weight, allowing it to float near the surface during the upstream tide and sink to the bottom during the downstream tide.  
Why it works: During the upstream tide, the faster current at the surface carries the probe upstream. During the downstream tide, the probe sinks to the bottom where the current is minimal, allowing it to rest while the water flows downstream.  
How it meets the restrictions: The probe can adjust its weight to change buoyancy, uses no propulsion or anchors, and senses tide changes via salt content and pressure.

=== Q104 ===
How it works: The probe uses a buoyant chamber that adjusts its density to match the water's salinity and pressure, allowing it to float near the surface during high tide and sink to the bottom during low tide.  
Why it works: By matching the water's density, the probe can move with the tide's current. During high tide, it floats upstream with the current; during low tide, it sinks to the bottom and is carried downstream.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight via density changes and uses salinity and pressure to detect tides, complying with all constraints.

=== Q105 ===
How it works: The probe uses a adjustable ballast system to change its weight slightly, matching the tide's flow. When the tide is rising (upstream), it becomes slightly heavier to sink to the bottom. When the tide is falling (downstream), it becomes lighter to float to the surface.

Why it works: By adjusting its weight, the probe aligns with the tide's movement. During upstream flow, it sinks to the bottom where the current is weak. During downstream flow, it floats to the surface where the current is strong, allowing it to be carried upstream.

How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion or anchors, and senses the tide via salt content and pressure.

=== Q106 ===
How it works: The probe is made slightly heavier and rests at the bottom. During high tide, it floats upstream with the fast surface current. When the tide recedes, it sinks to the bottom where the current is weak.  
Why it works: The probe uses the strong surface current during high tide to move upstream and settles at the bottom during low tide, where the current is minimal, allowing it to drift slowly.  
How it meets the restrictions: It is not propelled, has no anchor, and adjusts its weight to stay at the bottom. It uses the tide's natural flow and senses salt content to navigate.

=== Q107 ===
How it works: The probe uses a flexible, adjustable ballast system to change its density. During the downstream tide, it becomes slightly heavier to sink to the bottom, where the current is minimal. During the upstream tide, it becomes lighter to float near the surface, where the current is strong, allowing it to be carried upstream.

Why it works: The probe exploits the difference in current speed between the surface and the bottom. By adjusting its density, it can ride the fast-moving surface current upstream during the upstream tide and rest at the bottom during the downstream tide.

How it meets the restrictions: The ballast system allows minimal weight adjustment, and the probe uses salt content and pressure sensors to detect tides, complying with the constraints. No propulsion or anchors are needed.

=== Q108 ===
How it works: The probe uses a adjustable ballast system to change its density, allowing it to float near the surface during high tide (upstream flow) and sink to the bottom during low tide (downstream flow).  
Why it works: By adjusting its weight, the probe can match the density of the water during high tide to stay near the surface, riding the upstream current. During low tide, it sinks to the bottom, where the current is minimal, allowing it to drift downstream.  
How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion or anchors, and senses salt content and pressure to determine tide direction.


---
# U33
PROBLEM
The rudder of a ferry works well at small angles. In tight curves, however, it must be turned so steeply that the water suddenly no longer follows its rear side: the flow breaks away along its entire length at once, and the steering force collapses. The rudder may not become larger, there is no room for a second one, and pumps, moving flaps and higher speed are ruled out. Making the front edge evenly rounder, thicker or sharper has been tried and did not help. Other changes to the front edge are allowed.

PASS CRITERIA
Required: put a row of rounded bumps, waves, teeth or notches on the front edge; between them, faster streams/vortices are formed that keep the flow attached to the rear side at steeper angles; so the breakaway occurs later and not everywhere at once.

FAILS IF
Larger or second rudder, pumps, flaps, higher speed; bumps on the rear edge only; roughening without effect on flow; a front edge that is only smoother, rounder, thicker or sharper but still straight.

=== Q109 ===
How it works: Add small, evenly spaced bumps along the front edge of the rudder.  
Why it works: The bumps create vortices that keep the flow attached to the rear side, preventing sudden separation.  
How it meets the restrictions: The bumps are small and evenly spaced, allowing for the necessary changes to the front edge without increasing size, adding pumps, or altering the design beyond the allowed modifications.

=== Q110 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create localized turbulence, preventing flow separation by maintaining attachment along the rear side.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for no increase in size or addition of a second rudder.

=== Q111 ===
How it works: Add small, evenly spaced protrusions along the rudder's front edge.  
Why it works: The protrusions create micro-vortices that stabilize the flow, preventing it from breaking away.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for minimal space and no need for larger components or additional systems.

=== Q112 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create vortices that stabilize the flow, preventing it from breaking away.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for no increase in size or addition of a second rudder.

=== Q113 ===
How it works: Add small, evenly spaced bumps along the front edge of the rudder.  
Why it works: The bumps create turbulence that keeps the water flow attached to the rear side, preventing it from breaking away.  
How it meets the restrictions: The bumps are small and evenly spaced, allowing for the necessary changes to the front edge without increasing size, adding pumps, or altering the design beyond the allowed modifications.

=== Q114 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are added to the front edge without increasing size, using existing space, and avoiding pumps or higher speed.

=== Q115 ===
How it works: Add small, evenly spaced bumps to the front edge of the rudder, mimicking the lumpy flippers of the humpback whale.  
Why it works: The bumps create turbulence that keeps the water flowing attached to the rear side, preventing sudden flow separation.  
How it meets the restrictions: The bumps are small and evenly spaced, allowing for minimal changes to the rudder's size and structure.

=== Q116 ===
How it works: Add small, evenly spaced bumps along the front edge of the rudder.  
Why it works: The bumps create vortices that stabilize the flow, preventing it from breaking away.  
How it meets the restrictions: The bumps are small and evenly spaced, allowing for the required changes to the front edge without increasing size, adding components, or altering speed.

=== Q117 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create turbulence that delays flow separation, maintaining attached flow over the rudder surface.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for minimal space and no need for larger components or additional systems.

=== Q118 ===
How it works: Add small, evenly spaced protrusions along the rudder's front edge.  
Why it works: The protrusions create turbulence that keeps water attached to the rear side, preventing flow separation.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for minimal space and no need for a larger rudder or additional components.

=== Q119 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are allowed, and the rudder remains the same size, avoiding the need for larger components or additional systems.

=== Q120 ===
How it works: Bumps are added to the front edge of the rudder, mimicking the lumpy flippers of a humpback whale.  
Why it works: The bumps create turbulence that delays flow separation, keeping water attached to the rear side longer, even at steep angles.  
How it meets the restrictions: Bumps are allowed, and the solution does not require enlarging the rudder, adding pumps, or increasing speed.


---
# U31
PROBLEM
A round measuring rod, as thick as a pencil, hangs from a boat into flowing water. It is to feel tiny water movements made by fish. But when the boat moves, the rod itself begins to tremble strongly, since eddies break away from it alternately left and right in a steady beat. The direction of flow changes all the time, so quickly that a streamlined fin or cover does not work, whether it is fixed or can swivel. The rod may not be made thicker, slower travel is impossible, and the trembling should be prevented at its source, not filtered out later.

PASS CRITERIA
Required: give the rod a shape that changes regularly along its length (wavy thickness, bulges, twisted ridge or spiral strake), so that the eddies break away at different times/places along the rod and do not act together; so the regular side force and trembling is greatly reduced. Thin added ridges, wires or bulges do not count as making the rod thicker.

FAILS IF
Filter or calculation afterward; thicker or stiffer rod only; slower boat; fixed or swiveling fin or streamlined cover; smooth uniform shape.

=== Q121 ===
How it works: Attach a flexible, wave-like sleeve around the rod to mimic the seal's whiskers. The sleeve absorbs and dampens vibrations by flexing with the water flow.  
Why it works: The sleeve's flexible, undulating shape aligns with water currents, reducing turbulence and eddies that cause trembling.  
How it meets the restrictions: The sleeve is thin and lightweight, not thickening the rod. It directly addresses vibrations at the source without adding complexity.

=== Q122 ===
How it works: Attach flexible, wave-like filaments along the length of the measuring rod, mimicking the seal's whiskers. These filaments absorb and dampen vibrations from water eddies.  
Why it works: The filaments' flexible, undulating shape disperses tremors evenly, preventing them from traveling up the rod. Their natural wave pattern aligns with water flow changes, reducing oscillation.  
How it meets the restrictions: The filaments are thin and flexible, matching the rod's thickness. They do not add weight or alter the rod's speed. Vibrations are addressed at the source, not filtered later.

=== Q123 ===
How it works: Attach flexible, wave-like filaments along the length of the rod, mimicking the seal's whiskers. These filaments absorb and dampen vibrations from water eddies.  
Why it works: The filaments' flexibility and wave-like structure dissipate tremors by converting vibrational energy into controlled movement, preventing strong oscillations.  
How it meets the restrictions: The filaments are thin and do not increase the rod's thickness. They actively dampen vibrations at the source, avoiding the need for external filtering.

=== Q124 ===
How it works: Attach flexible, wave-like filaments to the measuring rod, mimicking seal whiskers. These filaments adjust to water flow variations, dampening tremors.  
Why it works: The filaments absorb and distribute eddy forces, preventing strong trembles by aligning with flow changes rather than resisting them.  
How it meets the restrictions: Filaments are thin and flexible, matching the rod’s size. They don’t add weight or thickness, and directly address tremors at the source.

=== Q125 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal’s whiskers.  
Why it works: The varying thickness creates a natural resistance to eddies, disrupting their steady beat and reducing tremble.  
How it meets the restrictions: The rod remains thin and round, avoids thickening, and addresses tremble at the source without altering speed.

=== Q126 ===
How it works: Attach flexible, wave-like filaments to the measuring rod, mimicking seal whiskers. These filaments adjust to water flow variations, dampening tremors.  
Why it works: The filaments absorb and distribute eddy forces, reducing tremble by adapting to changing currents rather than resisting them.  
How it meets the restrictions: Filaments are thin and flexible, matching the rod’s size. They do not add weight or slow travel, and address tremble at the source.

=== Q127 ===
How it works: Attach a flexible, segmented tube with internal chambers to the rod, filled with a viscous fluid. As water flows, the fluid moves within the chambers, dampening vibrations.  
Why it works: The viscous fluid absorbs and dissipates oscillations, preventing them from traveling up the rod. The segmented design allows for controlled fluid movement without obstructing water flow.  
How it meets the restrictions: The tube is thin and flexible, matching the rod’s size. It doesn’t add weight or thickness. It directly dampens vibrations at the source, not filtering them later.

=== Q128 ===
How it works: Attach flexible, wave-like filaments along the length of the rod, mimicking the seal's whiskers. These filaments absorb and dampen vibrations from water eddies.  
Why it works: The filaments' flexible, undulating shape disperses tremors instead of amplifying them, reducing oscillations caused by alternating eddies.  
How it meets the restrictions: The filaments are thin and flexible, matching the rod's thickness. They do not add weight or alter the rod's speed, and directly address the trembling at its source.

=== Q129 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal's whiskers.  
Why it works: The varying thickness creates a natural flow resistance, disrupting the steady beat of eddies and reducing tremble.  
How it meets the restrictions: It doesn’t thickening the rod, avoids adding speed constraints, and addresses the issue at the source by altering the rod’s interaction with water.

=== Q130 ===
How it works: Attach flexible, wave-like filaments to the measuring rod, mimicking the seal's whiskers. These filaments adjust to water flow variations, absorbing tremors before they reach the rod.  
Why it works: The filaments' varying thickness and flexibility match the flow's irregularity, stabilizing the rod by dampening eddies at the source.  
How it meets the restrictions: The filaments are thin and flexible, not thickening the rod. They do not alter the rod's speed and directly address tremors without filtering.

=== Q131 ===
How it works: Attach a flexible, wave-like strip to the measuring rod, mimicking the seal's whiskers.  
Why it works: The strip disrupts eddies by absorbing and redirecting water flow, preventing tremors.  
How it meets the restrictions: The strip is thin and flexible, not thickening the rod, and acts at the source, not filtering.

=== Q132 ===
How it works: Replace the round rod with a trembling uniform rod that has thickness varying regularly along its length, mimicking the seal’s whiskers.  
Why it works: The varying thickness creates a natural resistance to eddies, disrupting their steady beat and reducing tremble.  
How it meets the restrictions: The rod remains round and thin, avoids thickening, and addresses tremble at the source without slowing travel.


---
# U03
PROBLEM
A robot must pick up very different objects one after another: a screw, a cup, a light bulb, a key. It has no fingers, and fingers, magnets, glue and suction directly on the object are ruled out, since many objects are porous or rough. There is no camera that recognizes the shape. The robot can press a single soft tool onto the object, and one small air pump is available for this tool.

PASS CRITERIA
Required: a soft airtight bag filled with loose grains is pressed on the object so that it molds around it; the pump removes air from the bag; the grains lock and the bag becomes stiff, holding the object. Optional: letting air back in releases it.

FAILS IF
Fingers, magnets, glue; suction applied to the object itself; a bag that is only inflated and does not become stiff around the object.

=== Q133 ===
How it works: The robot uses a soft, flexible tool with a built-in air pump to apply pressure to each object. Air is pumped into the tool, expanding it to conform to the object's shape and creating a seal. The air pressure helps grip the object by pressing against its surface.

Why it works: The air pressure creates a temporary vacuum seal, allowing the soft tool to adhere to and lift porous or rough surfaces without damage. The tool's flexibility ensures it can adapt to different object shapes.

How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump provides the only necessary tool, and the robot can handle various object types with the flexible, pressure-based method.

=== Q134 ===
How it works: The robot uses a soft, flexible tool with a built-in air pump to apply controlled air pressure to each object. The air expands inside the tool, creating a gentle but firm grip that conforms to the object's shape.  
Why it works: Air pressure adapts to the object's surface, allowing the tool to securely hold porous or rough items without damage. The pressure lifts the object slightly, enabling the robot to pick it up.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump provides the only external force, and the tool's flexibility works with any surface texture.

=== Q135 ===
How it works: The robot uses a soft, inflatable sponge tool that can conform to object shapes. It presses the sponge onto each object and uses the air pump to inflate it, creating a gentle but firm grip.  
Why it works: The sponge's flexibility allows it to adhere to porous or rough surfaces, and inflation provides enough pressure to hold the object without damaging it.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The sponge is a single soft tool, and the air pump is the only tool used for inflation.

=== Q136 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that stiffens the bag, allowing it to hold the object firmly without damaging it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool adapts to porous or rough surfaces and works without a camera.

=== Q137 ===
How it works: A soft, airtight bag filled with loose grains (like ground coffee) is pressed onto the object. Air is pumped out of the bag, causing the grains to stick together and form a stiffened tool that can grip the object.  
Why it works: When air is removed, the grains lock together, creating a firm surface that can hold the object. Once air is reintroduced, the grains separate, allowing the tool to release the object.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool is soft and can adapt to various shapes. The air pump is used only to create the gripping force, complying with the no-camera and no-external-adhesive constraints.

=== Q138 ===
How it works: A soft, flexible foil is pressed onto the object. The air pump fills the foil with air, making it firm enough to grasp the object.  
Why it works: The air fills the foil, creating a firm, adaptable tool that can conform to the object's shape and apply pressure without damage.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump provides the only necessary force, and the foil adapts to porous or rough surfaces.

=== Q139 ===
How it works: A soft, airtight bag filled with loose grains (like ground coffee) is pressed onto the object. Air is pumped out of the bag, causing the grains to stick together and form a stiffened tool that can grip the object.  
Why it works: When air is removed, the grains compress and lock together, creating a firm surface that can hold the object. When air is reinflated, the grains separate, allowing the tool to release the object.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool is soft and can adapt to different shapes. The air pump is used only to adjust the tool's firmness.

=== Q140 ===
How it works: A soft, airtight bag filled with loose grains (like ground coffee) is pressed onto the object. Air is pumped out of the bag, causing the grains to stick together and form a stiffened tool that can grasp the object.  
Why it works: When air is removed, the grains lock together, creating a firm surface that can hold the object. Once air is re-introduced, the grains separate, allowing the tool to release the object.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool is soft, airtight, and uses only one air pump. It works with porous and rough surfaces and doesn’t require a camera.

=== Q141 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that stiffens the bag, allowing it to hold the object firmly without damaging it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The tool adapts to porous or rough surfaces by adjusting to the object's shape.

=== Q142 ===
How it works: A soft airtight bag is pressed onto the object, and air is pumped out to stiffen it. The stiffened tool grips the object by pressing against its surface.  
Why it works: Removing air creates pressure that holds the object in place, allowing the tool to press and lift it. Loose grains inside the tool help adapt to different shapes.  
How it meets the restrictions: No fingers, magnets, glue, or suction. The tool adapts to porous or rough surfaces by adjusting to their shape.

=== Q143 ===
How it works: A soft, flexible foil is pressed onto the object. The air pump fills the foil with air, making it rigid enough to grasp the object.  
Why it works: The air pressurizes the foil, creating a firm surface that can conform to the object's shape and apply enough pressure to hold it without damage.  
How it meets the restrictions: No fingers, magnets, glue, or suction are used. The foil and air pump comply with the tool and air pump limitations, and the robot can handle porous or rough surfaces with the flexible, pressurized tool.

=== Q144 ===
How it works: A soft, flexible foil is pressed onto the object. The air pump fills the foil with air, making it firm enough to grip the object. When the air is released, the foil becomes soft again, allowing it to release the object.

Why it works: The air-filled foil provides the necessary firmness to hold the object without damaging it, while the softness allows for easy release. The air pressure adapts to the object's shape, ensuring a secure grip on irregular surfaces.

How it meets the restrictions: No fingers, magnets, glue, or suction are used. The air pump is the only tool, and the foil adapts to porous or rough surfaces without requiring a camera.


---
# U30
PROBLEM
A small measuring device on the bottom of a clear lake burns a little fuel and needs oxygen for this for months. A tank with compressed oxygen would be used up in one day, and a hose to the surface, chemicals that release oxygen, and electric splitting of water are ruled out. The lake water contains plenty of dissolved oxygen, but the device cannot use it as long as it is dissolved. The consumption is small and steady.

PASS CRITERIA
Required: an air space (bubble or chamber) in contact with the water, directly or through a gas-permeable membrane; when the device uses up oxygen in the air space, dissolved oxygen passes from the water into it by itself (diffusion). Optional: stating that the surface must be large enough for the consumption, replacing lost nitrogen, preventing shrinking.

FAILS IF
Compressed tank, hose, chemicals, electrolysis; closed air space with impermeable walls; feeding water directly into the burner.

=== Q145 ===
How it works: A gas-permeable membrane encases the air chamber, allowing dissolved oxygen from the lake water to diffuse into the air chamber over time.  
Why it works: The membrane allows oxygen to pass through slowly, compensating for the device’s steady oxygen consumption without active systems.  
How it meets the restrictions: The solution uses only natural diffusion, avoids external oxygen sources, and works with dissolved oxygen in the lake water.

=== Q146 ===
How it works: A semi-permeable membrane is used to allow oxygen to diffuse from the water into the device.  
Why it works: The membrane allows oxygen molecules to pass through slowly, matching the steady consumption rate.  
How it meets the restrictions: It uses dissolved oxygen directly from the lake without external sources or equipment, and operates without requiring a hose, chemicals, or electricity.

=== Q147 ===
How it works: A flexible, airtight membrane is sealed underwater, filled with compressed air, and connected to the device. Air is slowly released through tiny pores, providing a steady oxygen supply.  
Why it works: The membrane prevents water from entering, maintaining air pressure. Oxygen is released gradually, matching the device's low consumption.  
How it meets the restrictions: It uses no hose, chemicals, or electricity. Air is stored instead of relying on dissolved oxygen, and it lasts months due to slow release.

=== Q148 ===
How it works: A thin, flexible membrane is attached to the device, allowing small amounts of oxygen to diffuse through its skin into the device.  
Why it works: Oxygen dissolves in water and gradually passes through the membrane into the device, providing a steady supply.  
How it meets the restrictions: The membrane allows oxygen diffusion without active systems, avoids using compressed tanks or external sources, and uses naturally available dissolved oxygen in the lake.

=== Q149 ===
How it works: A semi-permeable membrane is used to create a gas exchange system where oxygen from the water diffuses into a bubble. The bubble is held in place by a flexible, oxygen-permeable membrane that allows oxygen to pass through but not water.  
Why it works: Oxygen diffuses through the membrane into the bubble, maintaining a steady supply as the bubble slowly shrinks. The device uses the natural diffusion process, requiring no external power or chemicals.  
How it meets the restrictions: It uses only dissolved oxygen from the lake, avoids compressed gas, and does not require a hose or electric components, fulfilling all constraints.

=== Q150 ===
How it works: A thin, flexible membrane is attached to the device, allowing oxygen from the water to diffuse through it. The membrane is permeable to oxygen but not to water, ensuring only oxygen passes through.  
Why it works: Oxygen dissolves in water and diffuses through the membrane into the device at a steady rate, matching the fuel consumption.  
How it meets the restrictions: The membrane allows oxygen from the lake to be used without extracting water, avoiding the need for hoses, chemicals, or electricity. It works with dissolved oxygen and does not require compressed gas.

=== Q151 ===
How it works: A gas-permeable membrane encases the air chamber, allowing dissolved oxygen from the lake water to diffuse into the air chamber over time.  
Why it works: The membrane allows oxygen to pass through slowly, replenishing the air supply as it is consumed by the device.  
How it meets the restrictions: The solution uses no external oxygen sources, avoids electrical systems, and relies on natural diffusion, complying with the lake's conditions and restrictions.

=== Q152 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the lake water to diffuse into an air chamber. The chamber stores oxygen for months as it slowly transfers from the water.  
Why it works: Dissolved oxygen diffuses through the membrane into the air chamber, where it is stored and used by the device. The slow transfer ensures a steady supply.  
How it meets the restrictions: The solution uses no compressed oxygen, no hose, no chemicals, and no electricity. It relies on natural diffusion, meeting all constraints.

=== Q153 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the water to diffuse into an air chamber. The chamber stores oxygen for gradual release as the device consumes it.  
Why it works: Dissolved oxygen diffuses through the membrane into the air chamber, where it is stored and released slowly, matching the device’s low oxygen consumption.  
How it meets the restrictions: The solution uses only dissolved oxygen from the lake, avoids compressed gas, and does not require surface connections or chemicals.

=== Q154 ===
How it works: A thin, flexible membrane is sealed over the device, creating a gas bubble filled with oxygen from the lake. The bubble floats to the surface, where it is refilled with oxygen from the air.  
Why it works: Oxygen dissolves in water and is released into the bubble as it rises, replacing the oxygen consumed by the device. The bubble remains airtight, preventing oxygen from escaping.  
How it meets the restrictions: The device uses no compressed oxygen, no chemicals, no electricity, and no hose. It relies on natural oxygen dissolution and bubble refilling at the surface.

=== Q155 ===
How it works: A gas-permeable membrane encases the air chamber, allowing dissolved oxygen from the lake water to diffuse into the air chamber over time.  
Why it works: The membrane allows oxygen to pass through slowly, compensating for the device's steady oxygen consumption without active mechanisms.  
How it meets the restrictions: The solution uses only natural diffusion, avoids external oxygen sources, and operates without requiring surface connections or chemicals.

=== Q156 ===
How it works: A gas-permeable membrane surrounds the device, allowing dissolved oxygen from the lake water to diffuse into an air chamber. The chamber stores oxygen for gradual release as the device consumes it.  
Why it works: The membrane allows oxygen to pass through slowly, matching the device’s low consumption. As oxygen is used, the chamber maintains a steady supply.  
How it meets the restrictions: It uses only dissolved oxygen from the lake, avoids compressed gas, and does not require surface connections or chemicals.


---
# U55
PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

=== Q157 ===
How it works: The camera uses multiple stacked light-sensitive layers to capture images at different depths. Each layer focuses on a different distance, creating a depth map.  
Why it works: By analyzing which layer captures the insect sharply, the camera determines the insect's distance based on the depth of field of each layer.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies solely on its layered sensors, avoiding the need for external devices or movement.

=== Q158 ===
How it works: The camera uses multiple transparent light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. The layer that produces the most blurred image corresponds to the insect's distance.  

Why it works: Blurriness increases with proximity, so the most blurred layer indicates the closest focus. The camera identifies the layer with the highest blur to estimate distance.  

How it meets the restrictions: No movement of the camera or lens. Layers are transparent and light-sensitive, meeting the requirement of multiple layers. The insect remains still, so blur remains consistent.

=== Q159 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the insect's distance.  
Why it works: Blurriness depends on distance, allowing the camera to determine the insect's position based on which layer captures the sharpest image.  
How it meets the restrictions: No movement of the camera or insect, no external sensors, and multiple layers replace a single lens.

=== Q160 ===
How it works: The camera uses multiple light-sensitive layers behind the lens, each capturing a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the closest depth.  
Why it works: Blurriness is inversely related to distance. The sharpest image from the correct layer corresponds to the insect's actual depth.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina, and no external sensors are used.

=== Q161 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image corresponds to the insect's distance.

Why it works: Blur depends on distance, so the layer with the least blur indicates the closest focus. By analyzing blur across layers, the camera estimates the insect's distance.

How it meets the restrictions: No movement of the camera or lens, no external sensors, and no size measurement needed. Layers are transparent and light-sensitive, matching the described setup.

=== Q162 ===
How it works: The camera uses multiple stacked light-sensitive layers, each capturing a blurred image of the insect at different distances. Each layer is tuned to a specific depth, creating a stack of blurred images.

Why it works: The blur amount varies with distance, so the insect's position in the blurred images indicates its depth. By comparing the blur across layers, the camera can estimate the insect's distance.

How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on stacked layers, avoiding sonar, laser, or external lighting.

=== Q163 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a blurred image of the insect at different distances. The insect's image is sharp in one layer and blurred in others, depending on its distance.

Why it works: The blur amount varies with distance. By comparing the blur in each layer, the camera can determine the insect's distance based on which layer shows the sharpest image.

How it meets the restrictions: No movement of the camera or lens. Layers are transparent and light-sensitive, allowing the camera to estimate distance without external sensors or moving parts.

=== Q164 ===
How it works: The camera uses multiple transparent light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. The layer that produces the most blurred image corresponds to the insect's distance.  

Why it works: Blurriness increases with proximity, so the most blurred layer indicates the closest distance. The camera identifies the layer with the highest blur to estimate the insect's position.  

How it meets the restrictions: No moving parts, no external sensors, and no change in lighting. The stacked layers allow distance estimation based on blur, adhering to all constraints.

=== Q165 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a blurred image of the insect, with the blur amount depending on the distance. The layer that gives a sharp image corresponds to the estimated distance.

Why it works: Blur decreases with distance, so the layer with the sharpest image indicates the insect's distance. This mimics the jumping spider's retina layers, where blur varies with depth.

How it meets the restrictions: The camera remains fixed, no moving parts, and uses only light-sensitive layers. No external sensors or movement, meeting all constraints.

=== Q166 ===
How it works: The camera uses multiple transparent light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. The layer that shows the insect as most blurred corresponds to the insect's distance.  

Why it works: Blurring increases with proximity. The layer that best captures the insect's image when it is most blurred indicates the closest distance, allowing the camera to estimate the insect's position.  

How it meets the restrictions: No moving parts, no external sensors, and no change in lighting. The stacked layers replace a single retina, adhering to the constraints.

=== Q167 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the insect's distance.  
Why it works: The blur amount depends on distance, allowing the camera to determine the insect's position based on which layer produces the sharpest image.  
How it meets the restrictions: The camera remains fixed, uses no moving parts, and relies only on optical layers, adhering to all constraints.

=== Q168 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect at different depths.  
Why it works: The blur intensity varies with distance. Close objects are more blurred, while distant objects are sharper. By analyzing blur patterns, the camera estimates the insect's distance.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina. No external sensors or lighting changes.


---
# U11
PROBLEM
A long space probe floats without any spin and must turn around its long axis by 180 degrees so that its antenna faces the Earth. The gas for its nozzles is used up, it has no flywheels, and there is nothing to push off from. It consists of a front half and a rear half, connected by a joint that can bend and twist, but by no more than 90 degrees to either side. At the end both halves must have turned by 180 degrees, and the joint must be straight and untwisted. Each half can also extend its solar panels or fold them against the body.

PASS CRITERIA
Required: twist the halves against each other while one half has its panels folded (easy to turn) and the other extended (hard to turn), so the folded one turns further; then exchange folded and extended and untwist, so the other half follows; net rotation remains although total spin stays zero. Repetition if necessary. (A correct alternative with bent halves both rolling about their own axes also passes.)

FAILS IF
Gas nozzles, flywheels, pushing off; twisting back and forth without changing the panels or shape, which gives no net turn; twisting the joint beyond its limit or leaving it twisted at the end.

=== Q169 ===
How it works: The front half extends its solar panels, while the rear half folds them against the body. This creates a torque imbalance, causing the front half to rotate clockwise and the rear counterclockwise.  
Why it works: The torque from panel extension/folding generates rotational motion, allowing the probe to turn 180 degrees without spinning as a whole.  
How it meets the restrictions: The joint bends no more than 90 degrees, panels can extend/fold, and the final configuration has both halves rotated 180 degrees with a straight joint.

=== Q170 ===
How it works: Each half folds its solar panels inward and extends the other half's panels outward. The front half turns rapidly, causing the rear half to twist slightly in the opposite direction due to the joint's flexibility. They then reverse the process, unfolding panels and turning the other way to achieve 180-degree rotation.

Why it works: The joint's 90-degree bending capability allows for controlled twisting. By folding and extending panels, each half can rotate independently, using the joint's flexibility to transfer motion.

How it meets the restrictions: No spin, no external push, and the joint remains within 90 degrees. Both halves turn 180 degrees, and the joint ends straight and untwisted.

=== Q171 ===
How it works: The probe uses the front and rear halves to twist independently. The front half turns 180° clockwise, and the rear half turns 180° counterclockwise, with the joint bending 90° in each direction.  
Why it works: The twisting motion creates a net 180° rotation without spinning the entire probe, using internal movement.  
How it meets the restrictions: No external forces or spin, joint bends only 90°, and both halves turn 180°, ending with the joint straight.

=== Q172 ===
How it works: The front half extends its solar panels, while the rear half folds them against the body. This creates a torque imbalance, causing the front half to rotate clockwise and the rear counterclockwise. The joint bends to 90 degrees, reversing the roles of the halves.

Why it works: The torque from panel extension/folding generates rotational motion. The joint's 90-degree bending allows the halves to reverse roles, achieving 180-degree rotation without spinning the whole probe.

How it meets the restrictions: No spin, no flywheels, no external propulsion. Joint bends only 90 degrees, panels extend/fold as allowed. Final position has both halves rotated 180 degrees with a straight, untwisted joint.

=== Q173 ===
How it works: The front half extends its solar panels, while the rear half folds them against the body. This creates a torque imbalance, causing the front half to rotate clockwise and the rear counterclockwise.  
Why it works: The torque from extending/folding panels generates rotational motion, allowing the probe to turn 180 degrees without spinning as a whole.  
How it meets the restrictions: The joint bends no more than 90 degrees, panels are extended/folded as allowed, and the final position has the joint straight and untwisted.

=== Q174 ===
How it works: The front half folds its solar panels to allow easy rotation, while the rear half extends them to minimize rotation. The front half turns 180 degrees first, then the rear half follows with a small turn.  
Why it works: The front half's folded panels enable smooth rotation, and the rear half's extended panels restrict rotation, ensuring the joint remains within 90 degrees.  
How it meets the restrictions: No spin, no flywheels, no external push. The joint stays straight and untwisted, with each half rotating 180 degrees.

=== Q175 ===
How it works: Each half extends solar panels to act as counterweights. The front half folds its panels inward and stretches its hind legs (panels) outward, causing it to rotate. The rear half then follows by folding its panels outward and stretching its hind legs inward, reversing the motion.  
Why it works: The movement of panels creates torque, allowing each half to rotate without spinning the whole probe. The joint bends within 90 degrees, enabling the 180-degree turn.  
How it meets the restrictions: No spin, no external push, and the joint remains straight and untwisted after the turn.

=== Q176 ===
How it works: Each half folds its solar panels inward and extends the other half's panels outward. The front half turns rapidly, causing the rear half to twist slightly in the opposite direction due to the joint's flexibility.  
Why it works: The joint's 90-degree bending allows the rear half to follow the front's motion without exceeding limits. The panels' extension/folding change the moment of inertia, enabling controlled rotation.  
How it meets the restrictions: No spin, no external push, and the joint remains straight and untwisted after 180-degree rotation.

=== Q177 ===
How it works: The front half folds its solar panels to allow easy rotation, while the rear half extends them to minimize rotation. The front half turns 180 degrees first, then the rear half follows with a small turn.  
Why it works: The front half's folded panels enable smooth rotation, and the rear half's extended panels restrict rotation, ensuring the joint remains within 90 degrees.  
How it meets the restrictions: No spin, no flywheels, no external push. The joint stays straight and untwisted, with each half rotating 180 degrees.

=== Q178 ===
How it works: The probe uses the front and rear halves to twist independently. The front half turns 180° clockwise, and the rear half turns 180° counterclockwise, with the joint bending 90° in each direction.  
Why it works: The twist from each half cancels out, resulting in a net 180° rotation of the entire probe. The joint’s 90° limit is met by bending in each direction.  
How it meets the restrictions: No external propulsion, no flywheels, and the joint remains within 90° of bending. Both halves rotate 180°, and the joint returns to straight.

=== Q179 ===
How it works: The probe uses the front and rear halves to twist independently. The front half turns 180° clockwise, and the rear half turns 180° counterclockwise, with the joint bending 90° in each direction.  
Why it works: The twist from each half cancels out, resulting in a net 180° rotation of the entire probe. The joint's 90° limit is met by bending in each direction.  
How it meets the restrictions: No external forces or spin are used. The joint remains straight and untwisted, and each half can adjust solar panels as needed.

=== Q180 ===
How it works: The front half folds its solar panels to allow easy rotation, while the rear half extends them to resist rotation. The front half turns 180 degrees, causing the rear half to follow with a small turn. The joint bends to 90 degrees, then returns to straight.  
Why it works: The front half's folded panels enable smooth rotation, and the rear's extended panels limit rotation, ensuring the joint remains within 90 degrees. The opposite rotation ensures both halves turn 180 degrees.  
How it meets the restrictions: No spin, no flywheels, no external push. Joint remains straight and untwisted. Solar panels are folded or extended as needed.


---
# U53
PROBLEM
During an eclipse, a school class wants to see the shape of the partly covered sun, and all thirty pupils at the same time. Looking at the sun is forbidden, even through filters. Lenses, mirrors, telescopes, cameras and electric devices are not available. The class has cardboard, needles, scissors, white paper and a dark room with a window on the sunny side.

PASS CRITERIA
Required: make a small hole in cardboard (or cover the window with a small opening); sunlight passing through the hole falls on white paper/wall at some distance in shade or the dark room; an image of the sun's (sickle) shape appears, visible to everybody. Larger distance makes a larger picture (optional).

FAILS IF
Looking at the sun, also through the hole; lenses, mirrors, filters, cameras; a large opening that only gives a bright patch of its own shape.

=== Q181 ===
How it works: Use cardboard to create a pinhole camera. Poke small holes in the cardboard with needles, then place white paper behind the holes. When sunlight passes through the holes, it projects an inverted image of the sun onto the paper.  
Why it works: Pinhole cameras work by allowing light to pass through a tiny hole, creating a sharp, inverted image. The small hole ensures only a small part of the sun is visible at a time, mimicking the eclipse.  
How it meets the restrictions: No lenses, mirrors, or electric devices are used. Cardboard, needles, and scissors are available. The dark room with a window allows sunlight to enter, and the white paper captures the image safely.

=== Q182 ===
How it works: Use a small needle hole in the cardboard to create a pinhole camera effect. Place the cardboard with the hole between the white paper and the window, allowing sunlight to pass through the hole and project an inverted image of the sun onto the paper.  
Why it works: The pinhole camera creates a sharp, inverted image of the sun using the hole's shape, which is small enough to focus light but not so small that it distorts the image.  
How it meets the restrictions: No lenses, mirrors, or electric devices are used. The white paper and cardboard are available materials, and the dark room with a window allows sunlight to be used safely through the pinhole.

=== Q183 ===
How it works: Cut out crescent shapes from cardboard and place them on white paper in a dark room. Position the paper so that light from the window passes through the crescents, creating sickle-shaped shadows on the paper.  
Why it works: The crescents mimic the shape of the partly covered sun during an eclipse. Light passing through the gaps creates the desired shadow shapes.  
How it works: Uses only cardboard, white paper, and a dark room with a window, avoiding all prohibited items.

=== Q184 ===
How it works: Use cardboard to create a pinhole camera. Punch small holes in the cardboard and place white paper behind them. When sunlight passes through the holes, it projects inverted images of the sun onto the paper.  
Why it works: Pinhole cameras work by allowing light to pass through a small hole, creating an inverted image. This method safely captures the sun's shape without direct viewing.  
How it meets the restrictions: No lenses, mirrors, or electronic devices are used. Cardboard, paper, and scissors are allowed materials. The dark room with a window ensures controlled light entry.

=== Q185 ===
How it works: Use the cardboard as a screen, place white paper behind it, and puncture small holes in the cardboard with needles. Position the cardboard between the sun and the paper, allowing light to pass through the holes, creating circular shapes on the paper.  
Why it works: The holes act as pinholes cameras, projecting inverted images of the sun onto the paper. The irregular gaps in the cardboard do not affect the image, as the key is the circular shape.  
How it meets the restrictions: No electronic devices, lenses, or mirrors are used. The setup is safe, as the pupils only see the image on the paper, not directly at the sun.

=== Q186 ===
How it works: Use a small needle to puncture a hole in cardboard, place it against a white paper, and position the paper so the sun's light passes through the hole. The hole's shape creates a circular image of the sun on the paper.  
Why it works: The hole acts as a pinhole camera, projecting the sun's image onto the paper. The shape of the hole doesn't matter as long as it's small, creating a clear, focused image.  
How it meets the restrictions: Cardboard, scissors, and white paper are available. The dark room with a window allows sunlight to pass through the hole without direct eye contact. No lenses or devices are needed.

=== Q187 ===
How it works: Use the cardboard as a screen, place white paper behind it, and poke small holes in the cardboard. Position the window so sunlight passes through the holes, creating circular spots on the paper. Adjust the cardboard's angle so the light forms sickles, mimicking the sun's shape during an eclipse.

Why it works: The holes act as pinholes cameras, projecting the sun's image. The sickle shape is achieved by tilting the cardboard, simulating the eclipse effect. The irregular gaps in the cardboard don't matter as long as the holes are small.

How it meets the restrictions: No lenses, mirrors, or electric devices are used. Cardboard, needles, and scissors are available. White paper is used for the projection, and the dark room with a window allows controlled sunlight.

=== Q188 ===
How it works: Cut the cardboard into narrow strips and arrange them in a fan shape over the white paper. Use needles to create small holes in the cardboard, aligning them to mimic the sun's edge. Place the setup in the dark room, with the window allowing sunlight to pass through the holes.

Why it works: The holes cast shadows on the paper, creating the shape of the partly covered sun, similar to an eclipse. The arrangement of the cardboard strips directs the light to form a clear, uniform shadow.

How it meets the restrictions: No electronic devices, lenses, or cameras are used. Cardboard, scissors, and needles are available. The dark room ensures no direct sunlight is viewed, and the white paper captures the shadowed shape safely.

=== Q189 ===
How it works: Use the sun's rays through a needle-punched cardboard screen to project a shadow on white paper. Scissors shape the cardboard into a lens-like form, and the dark room ensures the projection is visible.  
Why it works: The needle holes create a pattern of light and shadow, mimicking the sun's shape. The dark room enhances visibility of the shadow.  
How it works: No lenses, mirrors, or electric devices are used. Cardboard, scissors, and paper meet all restrictions.

=== Q190 ===
How it works: Cut out crescent shapes from cardboard using scissors and needles. Place them on white paper in a dark room with a window. As the sun moves, the crescents cast shadows on the paper, forming sickles that align toward the sun.  
Why it works: The crescents mimic the shape of the partly covered sun during an eclipse. The dark room and window allow controlled light to create the desired shadow pattern.  
How it works: Uses only cardboard, scissors, needles, and white paper, avoiding all prohibited items. The dark room ensures safety and controlled lighting.

=== Q191 ===
How it works: Use a small needle hole in the cardboard to create a pinhole camera effect. Place the cardboard with the hole between the white paper and the window, allowing sunlight to pass through the hole and project an image of the covered sun onto the paper.  
Why it works: The pinhole acts as a lens, projecting the sun's image onto the paper. The hole's shape doesn't matter, only its size, creating a sharp image of the sun's covered area.  
How it meets the restrictions: No lenses or electric devices are used. The pinhole and white paper comply with the materials allowed, and the dark room ensures safe viewing.

=== Q192 ===
How it works: Use the cardboard as a screen, place white paper behind it, and puncture small holes in the cardboard with needles. Position the cardboard between the sun and the paper, so the holes act as pinholes cameras, projecting inverted images of the sun onto the paper.  
Why it works: The holes create small, sharp images of the sun, mimicking the effect of an eclipse by showing the sun's shape partially covered.  
How it meets the restrictions: No lenses, mirrors, or electric devices are used. The setup is safe, uses only allowed materials, and allows all pupils to view the image simultaneously.


---
# U79
PROBLEM
In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.

PASS CRITERIA
Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.

FAILS IF
Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.

=== Q193 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the panel's water-repellent surface to guide liquid via surface tension.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The channels are permanent, and the solution works in zero gravity.

=== Q194 ===
How it works: Create a network of microchannels etched into the panel's surface, mimicking the lizard's skin grooves. These channels are hydrophilic and connected to a central outlet.

Why it works: Water wets the channels and is drawn toward the outlet due to capillary action, moving spontaneously without external power.

How it meets the restrictions: No moving parts, pumps, or electricity are used. The panel is modified with hydrophilic channels, allowing fluid to flow naturally from any landing point to the center.

=== Q195 ===
How it works: Create a network of microchannels etched into the panel's surface, connected to a central outlet. Water will flow through the channels due to capillary action.  
Why it works: Capillary action pulls liquid through narrow, connected channels, moving it toward the outlet.  
How it works: The channels are designed to be wettable, allowing fluid to spread and flow without external power.  
How it meets the restrictions: No moving parts, pumps, or electricity are used. The panel is modified to enable capillary flow, meeting all constraints.

=== Q196 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the panel is modified to allow fluid movement via surface texture.

=== Q197 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the panel is modified to allow fluid movement via surface texture.

=== Q198 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the natural flow of water in narrow spaces to move drops toward the outlet.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The channels are etched into the panel, allowing liquid to flow by itself via capillary action.

=== Q199 ===
How it works: Fine wettable channels are etched into the panel surface, forming a connected network that draws liquid toward the center.  
Why it works: The channels create capillary action, using the natural flow of water in narrow spaces to move drops toward the outlet.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The panel is modified with wettable channels, allowing fluid to move by itself via capillary forces in microgravity.

=== Q200 ===
How it works: Patterned microchannels are etched into the panel surface to guide the fluid toward the center.  
Why it works: The channels create a capillary action pathway, using the fluid's surface tension to move it without external power.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the channels are designed to capture and direct fluid to the outlet.

=== Q201 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel is modified to allow fluid movement via natural capillary forces.

=== Q202 ===
How it works: Create microchannels in the panel surface that act as capillary tubes, aligned in a grid pattern. Each channel is slightly wider than the drop diameter.  
Why it works: Water is drawn into the channels via capillary action, moving along the channels due to surface tension. The channels converge toward the center outlet.  
How it meets the restrictions: No moving parts, pumps, or electricity. The channels are etched into the surface, allowing drops to move naturally via capillary action.

=== Q203 ===
How it works: Create a network of microchannels etched into the panel's surface, mimicking the lizard's skin grooves. These channels are wettable and connected to a central outlet.

Why it works: The channels guide the fluid by capillary action, drawing water from any landing point to the center due to surface tension and wetting properties.

How it works: The microchannels are designed to be wettable and connected to the center, allowing fluid to flow via capillary action.

Why it works: Capillary forces drive the fluid through the channels to the outlet, as the channels are wettable and connected.

How it meets the restrictions: No moving parts, pumps, or electricity are used; the solution relies on surface modification and capillary action.

=== Q204 ===
How it works: Patterned microchannels are etched into the panel's surface to guide the fluid toward the center.  
Why it works: The channels create a capillary action pathway, using the fluid's surface tension to move it without external power.  
How it meets the restrictions: No moving parts, pumps, or electricity are used; the channels are designed to capture and direct fluid to the outlet.


---
# U59
PROBLEM
Twelve devices in a factory share one single radio channel. If two transmit at once, both messages are lost. There is no central station, no common clock and no second channel, and the devices cannot hear reliably whether another is about to start. Some have much to say, others almost nothing. Nevertheless there must be no collisions at all, and each device must get its turn after a limited time. All devices know their order and all of them can hear each message.

PASS CRITERIA
Required: a single right to transmit (token) is passed in a fixed order from device to device by a message; only its holder may transmit; one that has nothing to say passes it on at once; a limit on the time/amount per turn ensures that everyone's turn comes. Optional: replacing a lost token.

FAILS IF
Central station, common clock with time slots, second channel; random waiting or listen-before-send with possible collisions; no limit or no rule for passing on.

=== Q205 ===
How it works: Devices use a token-passing protocol where a "token" (like the carved stick) is passed around the ring. When a device has data, it waits for the token, transmits when it holds it, and passes it to the next device after transmission.

Why it works: The token ensures only one device transmits at a time, preventing collisions. The passing order and turn limits ensure all devices get to speak, with no overlap.

How it meets the restrictions: No central station, no clock, no second channel. Devices hear messages and pass the token reliably, ensuring no collisions and limited turns.

=== Q206 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring. The token holds a timestamp indicating when each device should transmit. When a device has data, it waits for the token, transmits when it has it, and passes it to the next device in order.

Why it works: The token ensures only one device transmits at a time, preventing collisions. The timestamp guarantees each device gets a turn within a limited time, and the order is known to all.

How it meets the restrictions: No central station is needed as the token circulates. Devices can hear messages, and the order is known. The token system avoids collisions and ensures fair, limited-time access.

=== Q207 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. Once it sends, it passes the token to the next device.

Why it works: The token ensures only one device transmits at a time, preventing collisions. Each device gets a turn in a fixed order, ensuring no overlaps.

How it meets the restrictions: No central station is needed as the token circulates. Devices can hear messages, and the order is fixed. No collisions occur since only the token holder can transmit.

=== Q208 ===
How it works: Devices use a token-passing protocol where a "token" (like the carved stick) is passed around the ring. When a device has data, it waits for the token, transmits when it receives it, and then passes the token to the next device.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. The passing order guarantees fairness and limits transmission time.  
How it meets the restrictions: No central station, no clock, no second channel. Devices hear messages and follow the token order, ensuring no collisions and limited turns.

=== Q209 ===
How it works: Devices pass a token (carved stick) around the fire, hearing each message. The token moves clockwise, with each device holding it until it's their turn. When a device has its turn, it transmits its message and passes the token to the next device.

Why it works: The token ensures fair, sequential transmission. Only one device transmits at a time, preventing collisions. The token passing guarantees that each device gets a turn in order.

How it meets the restrictions: No central control, no clock, no second channel. Devices hear messages and pass the token, ensuring no collisions and limited time per device.

=== Q210 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring. The device with the token can transmit when it has data; after sending, it passes the token to the next device in order.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. The order is known, and each device gets a turn in sequence.  
How it meets the restrictions: No central station, no clock, no second channel. Devices hear each other reliably, and the token ensures no collisions. Each device gets a turn in a limited time.

=== Q211 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. After transmission, the token is passed to the next device in order.

Why it works: The token ensures only one device transmits at a time, preventing collisions. The orderly passing guarantees each device gets a turn without interference.

How it meets the restrictions: No central station is needed as the token circulates among devices. No common clock is required since the order is predefined. Devices can hear messages, and the token system ensures no collisions and limited transmission time.

=== Q212 ===
How it works: Devices pass a token (carved stick) around the fire, hearing each message. The token grants the right to transmit. Once a device has its turn, it passes the token to the next.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. The passing order guarantees fairness and limits turn duration.  
How it meets the restrictions: No central control, no clock, no second channel. Devices hear messages and pass the token reliably, ensuring no collisions and limited turns.

=== Q213 ===
How it works: Devices use a token-passing protocol where a "token" (like the carved stick) is passed around the ring. When a device has data, it waits for the token, transmits when it holds it, and passes it to the next device after sending.

Why it works: The token ensures only one device transmits at a time, preventing collisions. The passing order and turn limits ensure fairness and bounded transmission time.

How it meets the restrictions: No central station, no clock, no second channel. Devices hear messages and pass the token reliably, ensuring no collisions and limited turns.

=== Q214 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the circle. The device with the token can transmit when it has data; once done, it passes the token to the next device in order.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. The order is known, and each device gets a turn.  
How it meets the restrictions: No central station, no clock, no second channel. Devices hear the token and know when to transmit, ensuring no collisions and fair turn-taking.

=== Q215 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. Once it transmits, it passes the token to the next device in order.

Why it works: The token ensures only one device transmits at a time, preventing collisions. Since devices know their order, they can reliably pass the token without interference.

How it meets the restrictions: No central station is needed as the token circulates among devices. Devices can hear messages, and the token ensures no collisions. Each device gets a turn in a fixed order within a limited time.

=== Q216 ===
How it works: Devices pass a token (carved stick) around the fire, with each device getting a turn when it holds the token. Once a device finishes, it passes the token to the next.  
Why it works: The token ensures fair, sequential transmission, preventing collisions. Each device knows its turn and can hear the token to know when to transmit.  
How it meets the restrictions: No central control, no clock, no second channel. Devices hear each other and follow the token passing, ensuring no collisions and limited turn time.


---
# U28
PROBLEM
Thin measuring sticks are dropped on dry, loose soil and lie on it or stand in small cracks. In the course of weeks, each should work its way a few centimeters down into the ground. It may contain no motor, battery, or electronics, and nobody can press it in. The only thing that changes at the site is the air: the nights are damp, the days are dry. The sticks can be made of any material with any surface.

PASS CRITERIA
Required: parts that change shape (bend, spread, lengthen) as humidity changes, driven by day and night; barbs or slanted hairs which let the stick slide downward but not back; so each daily cycle pushes it a little deeper.

FAILS IF
Motor, battery, pressing from outside, weight alone; movement to and fro with no one-way grip; barbs with no source of movement.

=== Q217 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating friction.  
Why it works: The daily cycle of dry days and damp nights causes the bristles to change shape, generating friction that pushes the sticks downward. The barbs ensure movement only in one direction.  
How it meets the restrictions: No motors or electronics are used. The sticks self-deepen using natural humidity changes, and their materials and design comply with the given constraints.

=== Q218 ===
How it works: Use a material with bristles that spread apart in dry conditions and close in damp nights, mimicking the wild wheat grain.  
Why it works: The bristles' behavior with humidity changes creates a self-propelling mechanism, allowing the stick to slide downward.  
How it meets the restrictions: No motors or electronics; relies on natural humidity cycles; works in loose soil without external force.

=== Q219 ===
How it works: Use a flexible, bristled material that mimics the wheat grain's bristles. The material spreads apart during the day and curls together at night, creating a gripping action.  
Why it works: The daily cycle of dry days and damp nights causes the bristles to expand and contract, allowing the stick to grip the soil and move downward. The bristles' texture changes with humidity, enabling downward movement without external force.  
How it works: The material is designed to bend and grip soil during the day, and stick together at night, using the moisture cycle to drive downward motion. No motors or batteries are needed.

=== Q220 ===
How it works: Use a hydrophobic material for the stick's surface, which repels water. During dry days, the surface remains smooth, reducing friction. At night, when the air is damp, the hydrophobic surface becomes slightly wet, creating a thin layer that reduces the stick's weight and allows it to sink slightly.  

Why it works: The hydrophobic surface minimizes friction during the day, allowing the stick to move easily. At night, the wet layer reduces the stick's effective weight, aiding its descent into the soil.  

How it meets the restrictions: No motors, batteries, or electronics are used. The stick is made of a hydrophobic material, and the only change is the air's moisture, which triggers the behavior.

=== Q221 ===
How it works: Use a hydrophobic material for the stick's surface, which repels water. During the dry day, the surface remains smooth, allowing the stick to sit on the soil. At night, when the air is damp, the hydrophobic surface becomes slightly wet, creating a slight adhesion effect that pulls the stick downward.  

Why it works: The hydrophobic surface reduces friction during the day, letting the stick lie on the soil. At night, moisture causes temporary adhesion, using capillary action to pull the stick into the ground.  

How it meets the restrictions: No motors, batteries, or electronics are used. The stick is made of a hydrophobic material, and the only change is the air's moisture level, matching the damp nights and dry days.

=== Q222 ===
How it works: Use biodegradable polymer sticks with capillary action and hydrophilic surfaces.  
Why it works: Capillary action draws moisture at night, causing the sticks to absorb water and swell, while dry days allow water to evaporate, creating a suction effect that pulls the sticks downward.  
How it meets the restrictions: No motors, batteries, or electronics. Material is biodegradable, and the process is passive, relying on natural moisture cycles.

=== Q223 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating friction.  
Why it works: The daily cycle of dry days and damp nights causes the bristles to change shape, generating friction that pushes the sticks downward. The barbs ensure movement only in one direction.  
How it meets the restrictions: No motor or electronics are used. The sticks self-drive using natural humidity changes, and their materials are adaptable.

=== Q224 ===
How it works: Use a hydrophobic material for the stick's surface, which repels water. During the day, when it's dry, the hydrophobic surface causes the stick to roll slightly. At night, when it's damp, the moisture activates capillary action, drawing the stick downward.

Why it works: The hydrophobic surface creates a temperature gradient during the day, causing the stick to roll. At night, the moisture allows capillary forces to pull the stick into the soil.

How it meets the restrictions: No motors, batteries, or electronics. The stick uses natural environmental changes (damp nights, dry days) to move. Surface is designed for hydrophobic properties, and material is chosen to be compatible with soil.

=== Q225 ===
How it works: Use biodegradable polymer sticks with hydrophilic coatings.  
Why it works: The hydrophilic coating absorbs moisture at night, creating capillary action that pulls the stick downward during the day as it dries.  
How it meets the restrictions: No motors, batteries, or electronics. The material is biodegradable, and the process is passive, relying on natural moisture cycles.

=== Q226 ===
How it works: Use a material with bristles that spread apart in dry conditions and close in damp nights, mimicking the wheat grain's behavior.  
Why it works: The bristles' movement creates friction and a sliding action that pushes the stick downward due to humidity changes.  
How it meets the restrictions: No motors or batteries are needed; the stick relies on natural humidity cycles to move, adhering to all constraints.

=== Q227 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating a gripping effect.  
Why it works: The bristles' behavior—spreading in dry conditions and clumping in damp nights—creates a self-driving mechanism. During the day, the dry bristles allow the stick to slide down, while at night, the damp bristles grip the soil, pulling the stick deeper.  
How it meets the restrictions: No motors or electronics are used. The sticks rely on natural humidity changes, and their barbed design ensures they work independently and self-deepen.

=== Q228 ===
How it works: Use biodegradable polymer sticks coated with a hydrophilic material.  
Why it works: The hydrophilic coating absorbs moisture at night, creating capillary action that pulls the stick downward during the day as it dries.  
How it meets the restrictions: No motors, batteries, or electronics. The material is inert and degrades naturally, complying with all conditions.


---
# U27
PROBLEM
A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.

PASS CRITERIA
Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).

FAILS IF
Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.

=== Q229 ===
How it works: A chamber with springy walls and a small door is filled with water. The device slowly pumps water out through the walls, creating a vacuum. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, and the sudden release allows the shrimp to be drawn in with the water flow, mimicking the plant's mechanism.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates over half an hour, and the door mechanism works with a simple trigger.

=== Q230 ===
How it works: A chamber with springy walls and a small door is filled with water. The device slowly pumps water out through the walls, creating a vacuum. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, and the sudden release allows the shrimp to be drawn in with the water flow, mimicking the plant's mechanism.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the door mechanism triggers without external power.

=== Q231 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly creates underpressure, drawing water out through the walls. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The springy walls quickly restore the chamber's shape, trapping the shrimp.

Why it works: The slow underpressure mimics the plant's process, and the trigger ensures the door opens only when a shrimp approaches. The springy walls rapidly restore the chamber, capturing the shrimp in a flash.

How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump operates over half an hour, and the device waits as long as needed.

=== Q232 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly creates underpressure, drawing water out through the walls. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The springy walls snap shut, trapping the shrimp.

Why it works: The slow underpressure mimics the plant's pumping, and the trigger ensures the door opens only when a shrimp approaches. The springy walls rapidly restore pressure, capturing the shrimp in a flash.

How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump operates over half an hour, and the device waits as long as needed.

=== Q233 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly expels water, collapsing the chamber. When a shrimp touches the bristle, the door opens, allowing water and the shrimp to rush back in.  
Why it works: The springy walls and door mechanism mimic the plant's behavior, trapping the shrimp when it triggers the door.  
How it meets the restrictions: The weak pump operates slowly, avoiding rapid movement. The chamber and door design capture shrimps without using nets, poison, light, or fast motors.

=== Q234 ===
How it works: The device has a chamber with springy walls and a small door. A weak pump slowly creates underpressure, drawing water into the chamber. When a shrimp touches the door's trigger, the door opens suddenly, allowing water and the shrimp to rush back into the chamber. The springy walls then snap back, sealing the door and trapping the shrimp.

Why it works: The slow underpressure mimics the plant's process, and the sudden inflow carries the shrimp into the chamber. The springy walls and door mechanism efficiently trap the shrimp without external power.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.

=== Q235 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to contact, ensuring the flea is captured quickly.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.

=== Q236 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to the flea's touch, ensuring quick capture.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait indefinitely, adhering to all constraints.

=== Q237 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly pushes water out, creating a vacuum. When a shrimp touches the bristle, the door opens, allowing water and the shrimp to rush back in.  
Why it works: The springy walls and door mechanism mimic the plant's behavior, using the weak pump's slow action to create a vacuum that traps the shrimp when disturbed.  
How it meets the restrictions: It uses no nets, poison, light, or fast motors, relying only on a weak pump and a simple door mechanism.

=== Q238 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to the flea's touch, ensuring quick capture.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.

=== Q239 ===
How it works: A chamber with springy walls and a small door is filled with water. The device slowly pumps water out through the walls, creating a partial vacuum. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, and the sudden release allows water and shrimp to be drawn back in, mimicking the water flea's mechanism.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the door mechanism triggers instantly when a shrimp approaches.

=== Q240 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly moves water out, creating a vacuum. When a shrimp touches the bristle, the door opens, allowing water and the shrimp to rush back in.  
Why it works: The springy walls expand when the door opens, creating a rapid influx of water and shrimp. The slow pump ensures the vacuum is maintained over time.  
How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump and chamber design comply with all constraints.
