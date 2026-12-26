# Blind grading, part 4 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.


---
# U06
PROBLEM
A round safety net, forty meters wide, hangs over a building site. When something falls into it, a guard device should at once tell in which direction, seen from the middle, the object lies. Cameras, radar and lights are not possible because of dust. Only one box with electronics may be mounted, exactly in the middle of the net; no sensors may be placed anywhere else. The way the net is knotted may be changed.

PASS CRITERIA
Required: taut radial lines run from the edge or all parts of the net to the center; the box measures vibration or tension separately on each radial line, where it ends at the center; the line or neighboring lines with the strongest (or first) signal indicate the direction. Optional: slack cross connections.

FAILS IF
Sensors distributed in the net, cameras, radar; one single sensor for the whole net without separate signals from different lines.

=== Q721 ===
How it works: Taut radial lines are woven into the net, with vibration sensors at the center. When an object falls, it vibrates the net, causing specific radial lines to vibrate more. The strongest signal from these lines indicates the object's direction.

Why it works: Vibration sensors detect the most intense vibration, which corresponds to the direction of the object due to the net's radial symmetry. The strongest signal aligns with the object's direction from the center.

How it meets the restrictions: One box houses sensors, placed exactly in the center. No additional sensors are used, and the net's structure is modified to include radial lines.

=== Q722 ===
How it works: Taut radial lines are woven into the net, creating a grid from the center. Vibration sensors are placed at the center. When an object falls, it vibrates the net, causing the strongest signal along the radial line in the object's direction. The box detects this line and reports the direction.

Why it works: Vibration travels along the taut lines, with the strongest signal along the direction of the object. The radial grid allows precise direction determination based on signal strength.

How it meets the restrictions: One box in the center, no external sensors, uses only the net's structure. Dust doesn't interfere with vibration detection.

=== Q723 ===
How it works: A series of evenly spaced, taut strings are woven into a spiral pattern across the net. When an object falls, it disturbs the tension in the strings, causing a slight vibration. The central box detects these vibrations and calculates the direction of the disturbance.

Why it works: The spiral pattern ensures that vibrations from an object falling in one direction will affect only one part of the spiral. The central box can detect the direction of the vibration, indicating where the object is.

How it meets the restrictions: The spiral is woven into the net, requiring no external sensors. The box is placed exactly in the center, and all electronics are contained within it, meeting the constraints.

=== Q724 ===
How it works: Taut radial lines are woven into the net, creating a grid from the center. Vibration sensors are placed at the center. When an object falls, it vibrates the net, causing the strongest signal along the radial line it lies on. The direction is determined by the strongest vibration signal.

Why it works: Vibration travels along the taut radial lines, so the object's position is indicated by the strongest signal. The center sensor detects this vibration and identifies the direction.

How it meets the restrictions: Only one box is used at the center, no external sensors, and the net's structure is modified to include radial lines.

=== Q725 ===
How it works: Taut radial lines are knotted from the center, with vibration sensors at the center. When an object falls, it vibrates the net, causing one radial line to tremble more. The sensor detects this and reports the direction.

Why it works: The vibration travels along the taut lines, with the strongest signal along the line closest to the object. The center sensor detects the direction of the strongest vibration, indicating the object's position.

How it meets the restrictions: One box with electronics is placed at the center, using only the existing net structure. No additional sensors are placed outside the box, and the net is modified with taut radial lines and vibration sensors.

=== Q726 ===
How it works: Taut radial lines are woven from the net, meeting at the center. Vibration sensors are placed at the center, detecting vibrations from objects falling. The sensor closest to the object's direction detects stronger vibrations, indicating the direction.

Why it works: Vibration travels along the taut lines, with the strongest signal from the line closest to the object. The net's structure ensures vibrations propagate along the radial lines, allowing direction detection based on sensor response.

How it meets the restrictions: One box with electronics is placed at the center, using vibration sensors. No external sensors are used, and the net's structure is modified to include taut radial lines.

=== Q727 ===
How it works: A series of evenly spaced, angled wires are woven into the net, forming a triangular grid. The guard device uses the tension in these wires to determine the object's direction.  
Why it works: The triangular grid creates a unique tension pattern based on the object's position, allowing the device to calculate direction through sensor readings.  
How it meets the restrictions: The system is mounted only at the center, uses no external sensors, and operates without dust interference.

=== Q728 ===
How it works: A series of evenly spaced, lightweight, reflective markers are attached to the net. When an object falls into the net, it disturbs the markers, causing them to tilt slightly. The box in the center detects these tilts using accelerometers and determines the direction of the disturbance.

Why it works: The tilt data from the accelerometers allows the box to calculate the direction of the object's impact based on the net's deformation. This method is reliable and unaffected by dust.

How it meets the restrictions: The solution uses only the central box, no external sensors, and relies on physical deformation of the net, which is achievable with the given constraints.

=== Q729 ===
How it works: Taut radial lines are woven from the net, meeting at the center. Vibration sensors are placed at the center, detecting vibrations from objects falling. The sensor closest to the object's direction detects stronger vibrations, indicating the direction.

Why it works: Vibration travels along the taut lines, with the strongest signal from the line closest to the object. The center sensor detects this difference, pinpointing the direction.

How it meets the restrictions: One box houses the sensor and electronics. No external sensors. The net's structure is modified to include taut radial lines.

=== Q730 ===
How it works: A series of evenly spaced, tensioned wires are arranged in a circular pattern around the net. Each wire is connected to a small, directional microphone that detects sound reflections. When an object falls into the net, it creates a unique sound pattern that is captured by the microphones.

Why it works: The sound reflections from the object's impact on the net are unique and can be analyzed to determine the direction of the object relative to the center. The microphones, positioned at regular intervals, allow for triangulation to pinpoint the location.

How it meets the restrictions: The system is mounted exactly in the center, uses only one box with electronics, and does not require any sensors or wiring outside the center. It operates without cameras, radar, or lights, making it suitable for dusty environments.

=== Q731 ===
How it works: A series of evenly spaced, taut wires are stretched across the net in multiple directions. When an object falls, it disturbs the tension in the wires, causing a slight vibration. The sensor in the center detects these vibrations and determines the direction of the disturbance.

Why it works: The unique pattern of vibrations from an object falling in a specific direction will be distinct. The sensor can analyze the frequency and amplitude of the vibrations to identify the direction of the object.

How it meets the restrictions: The sensor is placed exactly in the center, and no other sensors are used. The wires are tensioned and can be adjusted to ensure the system works effectively.

=== Q732 ===
How it works: A series of evenly spaced, taut strings are woven into a spiral pattern across the net. When an object falls, it disturbs the tension in the strings, causing a slight imbalance. The central box detects this imbalance and calculates the direction of the disturbance.

Why it works: The spiral arrangement ensures that disturbances from objects falling in different directions create unique tension patterns. The central box, using sensors, can detect these patterns and determine the direction of the object.

How it meets the restrictions: The setup uses only one box in the center, no external sensors, and the spiral is woven into the net, adhering to the constraints.


---
# U28
PROBLEM
Thin measuring sticks are dropped on dry, loose soil and lie on it or stand in small cracks. In the course of weeks, each should work its way a few centimeters down into the ground. It may contain no motor, battery, or electronics, and nobody can press it in. The only thing that changes at the site is the air: the nights are damp, the days are dry. The sticks can be made of any material with any surface.

PASS CRITERIA
Required: parts that change shape (bend, spread, lengthen) as humidity changes, driven by day and night; barbs or slanted hairs which let the stick slide downward but not back; so each daily cycle pushes it a little deeper.

FAILS IF
Motor, battery, pressing from outside, weight alone; movement to and fro with no one-way grip; barbs with no source of movement.

=== Q733 ===
How it works: Use biodegradable polymer sticks with hydrophilic coatings.  
Why it works: The hydrophilic coating absorbs moisture at night, creating capillary action that pulls the stick downward during the day as it dries.  
How it meets the restrictions: No motors, batteries, or electronics. The material is biodegradable, and the process is passive, relying on natural moisture cycles.

=== Q734 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating friction.  
Why it works: The daily cycle of dry days and damp nights causes the bristles to change shape, generating friction that pushes the sticks downward. The barbs ensure movement only in one direction.  
How it meets the restrictions: No motors or electronics are used. The sticks self-deepen using natural humidity changes, and their materials and design comply with the given constraints.

=== Q735 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating friction.  
Why it works: The daily cycle of dry days and damp nights causes the bristles to change shape, generating friction that pushes the sticks downward. The barbs ensure movement only in one direction.  
How it meets the restrictions: No motor or electronics are used. The sticks self-drive using natural humidity changes, and their materials are adaptable.

=== Q736 ===
How it works: Use biodegradable polymer sticks coated with a hydrophilic material.  
Why it works: The hydrophilic coating absorbs moisture at night, creating capillary action that pulls the stick downward during the day as it dries.  
How it meets the restrictions: No motors, batteries, or electronics. The material is inert and degrades naturally, complying with all conditions.

=== Q737 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces are designed to absorb moisture at night, causing them to expand slightly, and shrink during the day when dry. This expansion and contraction move the sticks downward over weeks.  
Why it works: The daily cycle of damp nights and dry days creates a consistent force that pushes the sticks into the soil. The barbs prevent lateral movement, ensuring progress only downward.  
How it works: No motor, battery, or electronics are needed. The sticks rely on natural humidity changes and mechanical deformation to function, meeting all restrictions.

=== Q738 ===
How it works: Use capillary action and soil moisture to drive the sticks downward. The sticks are coated with a hydrophilic material to enhance water absorption. As the soil dries during the day and nights become damp, water is drawn up the sticks, causing them to expand and push into the soil.

Why it works: Capillary action pulls water up the sticks, creating a force that pushes them into the soil. The hydrophilic coating increases water absorption, ensuring consistent movement over weeks.

How it meets the restrictions: No motors, batteries, or electronics are used. The system relies on natural soil moisture cycles, requiring no external power or manual intervention.

=== Q739 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces are designed to absorb moisture at night, causing them to expand slightly, and shrink during the day when dry. This expansion and contraction push the sticks deeper. A measuring stick that works itself deeper uses this natural cycle.

Why it works: The daily cycle of damp nights and dry days causes the sticks to expand and contract, using the soil's resistance to move them downward. The barbs prevent upward movement, ensuring progress.

How it meets the restrictions: No motor, battery, or electronics are used. The sticks rely on natural humidity changes, and their design allows them to be pressed into the soil without external force.

=== Q740 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces have bristles that spread apart during the day and close at night, creating a gripping effect.  
Why it works: The bristles' behavior—spreading in dry conditions and clumping in damp nights—creates a self-driving mechanism. During the day, the dry bristles allow the stick to slide down, while at night, the damp bristles grip the soil, pulling the stick deeper.  
How it meets the restrictions: No motors or electronics are used. The sticks rely on natural humidity changes, and their barbed design ensures they work independently and self-deepen.

=== Q741 ===
How it works: Use capillary action and soil moisture to drive the sticks downward. The sticks are coated with a hydrophilic material to enhance water absorption. As the soil dries during the day and nights become damp, water rises through the sticks via capillary action, pushing them into the soil.

Why it works: Capillary action allows water to move upward through the hydrophilic coating, creating a suction force that pushes the sticks into the soil. The natural moisture cycle of the soil provides the necessary energy without external power.

How it meets the restrictions: No motor, battery, or electronics are used. The sticks are driven by natural environmental conditions, and the material is chosen to be compatible with the soil and environmental conditions.

=== Q742 ===
How it works: Measuring sticks with barbs that allow sliding only downward are embedded in the soil. Their surfaces are designed to absorb moisture at night, causing them to expand slightly, and contract during the day when dry. This expansion and contraction, combined with the barbs, push the sticks deeper into the soil over weeks.

Why it works: The moisture-driven expansion and contraction create a self-propelling force. The barbs prevent upward movement, ensuring the sticks only slide down. The natural cycle of damp nights and dry days provides the energy without external power.

How it meets the restrictions: No motor, battery, or electronics are used. The sticks rely on environmental moisture changes, and their design allows them to be pushed into the ground without manual intervention.

=== Q743 ===
How it works: Use lightweight, porous materials like sand or gravel filled into hollow sticks. As moisture from nights seeps in and evaporates during days, capillary action pulls water upward, causing the sticks to expand and sink slightly.  
Why it works: Capillary action and moisture cycles create pressure differences, pushing the sticks into the soil. The porous material allows water movement without external power.  
How it meets the restrictions: No motor, battery, or electronics. Materials are natural and non-mechanical, meeting all site conditions over weeks.

=== Q744 ===
How it works: Use biodegradable polymer sticks with capillary action and hydrophilic surfaces.  
Why it works: Capillary action draws moisture at night, causing the sticks to absorb water and swell, while dry days allow water to evaporate, creating a suction effect that pulls the sticks downward.  
How it meets the restrictions: No motors, batteries, or electronics. Material is biodegradable, and the process is passive, relying on natural moisture cycles.


---
# U43
PROBLEM
At a research station in a dry desert, water is to be frozen in winter. The air never gets colder than 4 degrees, even at night. The nights are clear and windless, the ground is warmer than the air. There is no electricity, no cooling machine, no chemicals and no ice from elsewhere. Trays, straw, boards and unlimited space outdoors are available. Water that stood in a deep tub in a shed merely became as cold as the air.

PASS CRITERIA
Required: shallow water in open trays with a free view of the clear night sky, so that it loses heat by radiation to the sky and becomes colder than the air; insulated from the warm ground (straw, boards) and protected from wind/warm air. At least the open sky exposure, shallow layer and insulation from the ground must be present.

FAILS IF
Waiting for cold air; covering the trays from above; deep tub; machine or salts; evaporation alone claimed with no open sky (evaporation in addition is fine).

=== Q745 ===
How it works: Place water in shallow trays of straw or wood on the ground.  
Why it works: The ground is warmer than the air, so water freezes from the bottom up, utilizing the ground's heat.  
How it meets the restrictions: Uses only available materials, no electricity or chemicals, and leverages the warm ground and clear, windless nights.

=== Q746 ===
How it works: Place water in shallow trays on the ground under the pear tree.  
Why it works: The ground is warmer than the air, and clear, windless nights allow the ground to radiate heat to the water.  
How it meets the restrictions: Uses only trays, ground, and available space; no electricity, chemicals, or ice.

=== Q747 ===
How it works: Use shallow water in trays insulated from the warm ground, and radiate heat to the clear night sky.  
Why it works: The clear, windless night allows heat to radiate directly to space, cooling the water more effectively than the air. The insulation prevents ground warmth from warming the water.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Shallow water and insulation are achievable with available materials.

=== Q748 ===
How it works: Shallow water in trays insulated from the warm ground is placed outdoors. A cover above the trays prevents heat loss to the clear night sky. Warmer moving air is kept away by using straw and boards as barriers.  
Why it works: Insulation from the ground and cover reduce heat loss, while keeping warmer air away minimizes heat transfer. The shallow water cools more efficiently in the cold night air.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Materials are available: trays, straw, boards, and space. The solution relies on natural conditions and available resources.

=== Q749 ===
How it works: Use the ground's warmth to create a insulated container filled with water, placed on the ground during the night. The container is covered with a thick, insulating material to minimize heat loss.  
Why it works: The ground is warmer than the air, so it transfers heat to the container, slowing the freezing process. The insulation reduces heat loss to the colder air.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Materials like trays, boards, and insulation are available. The solution relies on natural ground warmth and insulation, adhering to all constraints.

=== Q750 ===
How it works: Use a shallow, insulated container filled with water and place it on the ground during the night. The ground, being warmer than the air, transfers heat to the water, preventing it from freezing.  
Why it works: The ground's temperature is higher than the ambient air, especially at night when the air is cold but the ground retains heat from the day.  
How it meets the restrictions: No electricity, cooling machines, or chemicals are used. Materials like trays and boards are available, and the solution relies on natural heat transfer.

=== Q751 ===
How it works: Use shallow water in trays insulated from the warm ground, and radiate heat to the clear night sky.  
Why it works: The clear, windless night allows heat to radiate directly into space, cooling the water more effectively than the air. The insulation prevents the warm ground from warming the water.  
How it meets the restrictions: No electricity, chemicals, or ice is used. Trays, straw, and boards are available. The solution relies on natural processes and available materials.

=== Q752 ===
How it works: Place water in shallow trays filled with straw and insulate the trays from the warm ground. Cover the trays with a material that radiates heat to the clear night sky.  
Why it works: The clear, windless night allows heat to radiate directly into space, cooling the water more effectively than the surrounding air. The insulation prevents the ground's warmth from warming the water.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Shallow trays with straw and insulation are simple, available materials. The solution relies on natural heat loss to the sky, not active cooling.

=== Q753 ===
How it works: Shallow water in trays insulated from the warm ground is placed outdoors. Cover above the trays that must be avoided is removed to allow heat radiated to the clear night sky. Warmer moving air that must be kept away is circulated away from the trays.  
Why it works: Insulation from the ground minimizes heat gain, while allowing heat loss to the cold sky cools the water. Circulating warmer air prevents heat retention.  
How it meets the restrictions: No electricity, chemicals, or cooling machines are used. Materials are available: trays, straw, boards, and space.

=== Q754 ===
How it works: Use a shallow, insulated container filled with water and place it on the ground during the night. The ground retains heat from the day and radiates it back, keeping the water warmer than the air.  
Why it works: The ground acts as a thermal mass, absorbing daytime heat and releasing it at night, counteracting the cold air. The insulation minimizes heat loss to the environment.  
How it meets the restrictions: No electricity, chemicals, or cooling systems are used. Materials like trays and boards are available, and the solution relies on natural heat retention and ground warmth.

=== Q755 ===
How it works: Place water in shallow trays of straw or boards outdoors. Use the ground's warmth to keep the air above the water slightly warmer than the air temperature.  
Why it works: The ground, being warmer than the air, warms the air near the surface, preventing it from reaching the water's freezing point.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Straw and boards are available, and the setup uses natural ground heat and clear, windless nights.

=== Q756 ===
How it works: Shallow water in trays insulated from the warm ground is placed outdoors. Cover above the trays that must be avoided is removed to allow heat radiated to the clear night sky. Warmer moving air that must be kept away is minimized by using straw and boards to create a barrier.  
Why it works: Insulation from the ground prevents heat loss, while allowing radiated heat to escape increases cooling. The barrier reduces warmer air retention, enhancing freezing.  
How it meets the restrictions: No electricity, chemicals, or machines are used. Materials are available: trays, straw, boards, and space. No ice or cooling systems are needed.


---
# U35
PROBLEM
A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.

PASS CRITERIA
Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.

FAILS IF
Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.

=== Q757 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the reflective surface of water, making the platform appear lighter and less conspicuous to the seabirds.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.

=== Q758 ===
How it works: Install a high-intensity LED array on the platform's underside, powered by solar energy. The LEDs emit bright white light, making the platform visible to the seabirds from below.  
Why it works: The LEDs provide consistent brightness regardless of sky conditions, making the platform more visible to the birds. The white light mimics the natural environment, reducing the contrast between the platform and the sky.  
How it meets the restrictions: The system uses solar power, avoiding electrical grid reliance. It does not alter the platform's position or height, and the LEDs are installed on the underside, complying with all constraints.

=== Q759 ===
How it works: Install a high-intensity LED array on the camera platform that illuminates its underside during the day.  
Why it works: The LEDs provide bright white light that overrides the dark underside, making the platform more visible to the seabirds.  
How it meets the restrictions: The system uses available electric power and does not require changing the platform's position or adding new structures.

=== Q760 ===
How it works: A light sensor monitors sky brightness, adjusting the platform's LED lights to match the surrounding light levels.  
Why it works: The LEDs reflect off the white underside, making the platform less visible to birds by blending with the sky.  
How it meets the restrictions: Uses available power and sensors, avoids altering the platform's height or location, and doesn’t require painting.

=== Q761 ===
How it works: A light sensor monitors sky brightness, adjusting the platform's LED lights to match the surrounding light levels.  
Why it works: The LEDs reflect off the white underside, making the platform less visible to birds by blending with the sky.  
How it meets the restrictions: Uses available power and sensors, avoids altering the platform's height or location, and doesn’t require painting.

=== Q762 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the natural light patterns, making the platform less visible to the seabirds by matching the sky's brightness.  
How it meets the restrictions: Uses available power and sensors, avoids adding weight or structural changes, and remains within the 30-meter height limit.

=== Q763 ===
How it works: Install dynamic LED panels on the platform that adjust brightness based on ambient light levels and cloud cover.  
Why it works: The LEDs mimic the natural light patterns, making the platform appear lighter from below, confusing the birds and reducing their flight response.  
How it meets the restrictions: The system uses available power and sensors to adjust brightness, avoiding the need for additional infrastructure or changes to the platform's position.

=== Q764 ===
How it works: A light sensor monitors sky brightness, adjusting the platform's LED lights to match the surrounding light levels.  
Why it works: The LEDs reflect off the white underside, making the platform less visible to birds by blending with the sky.  
How it meets the restrictions: It uses available power and sensors, avoids raising the platform, and doesn’t alter the colony’s location.

=== Q765 ===
How it works: Install a solar-powered LED array on the camera platform that illuminates the underside during daylight.  
Why it works: The LEDs provide bright, even lighting that overrides the dark underside, making the platform more visible to the seabirds.  
How it meets the restrictions: Uses solar power, no external electricity, and doesn’t alter the platform’s position or structure.

=== Q766 ===
How it works: The platform uses a light sensor to adjust the brightness of its underside, matching the sky's brightness.  
Why it works: When the sky is bright, the platform's underside glows slightly, making it appear light against the sky. When the sky is dark, the underside remains dim, blending with the background.  
How it meets the restrictions: It doesn’t raise the platform or move it. It uses available power and sensors, avoiding painting, which was ineffective.

=== Q767 ===
How it works: The platform uses a light sensor to adjust the brightness of its underside, matching the sky's brightness.  
Why it works: When the sky is bright, the platform's underside glows slightly, making it appear light against the sky. When the sky is dark, the underside remains dim, blending with the background.  
How it meets the restrictions: It doesn’t raise the platform or move it. It uses available power and sensors, avoiding painting, which was ineffective.

=== Q768 ===
How it works: The platform uses a light sensor to detect sky brightness and adjusts its underside illumination accordingly.  
Why it works: When the sky is bright, the platform dims its lights to match the background, making it less visible to birds. When the sky is dark, it brightens to ensure visibility against the dark sky.  
How it meets the restrictions: It doesn’t raise the platform or move it. It uses available power and sensors, and avoids painting the underside, as it only illuminates when needed.


---
# U01
PROBLEM
Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.

PASS CRITERIA
Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.

FAILS IF
Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.

=== Q769 ===
How it works: Drones use visual recognition to detect animals within one km and share positions via radio signals to avoid collisions. When a drone spots an animal, it alerts nearby drones, which form a search pattern around the animal.  
Why it works: Radio signals allow drones to coordinate and share information, ensuring efficient search and avoiding redundant efforts.  
How it meets the restrictions: Drones can see each other from 6 km, enabling coordination. Radio is used for communication, and drones can form a group to provide the required ten drones at each site.

=== Q770 ===
How it works: Drones use visual recognition to detect injured animals within one kilometer. When an animal is found, nearby drones adjust their flight paths to form a visible descent, signaling others. Drones that detect a signal alter their flight to assist, ensuring multiple drones converge on the animal.

Why it works: The visible descent acts as a signal, allowing drones to coordinate without radio. Visual cues enable communication over long distances, and drones can react to neighbors' flight changes, improving efficiency.

How it meets the restrictions: No radio or control center is needed. Drones rely on visual recognition and flight patterns, adhering to the steppe's vastness and lack of infrastructure. Multiple drones converge on the animal, meeting the ten-drone requirement.

=== Q771 ===
How it works: Drones detect an injured animal within one kilometer and circle down to confirm. Neighboring drones sense the changed flight pattern and follow, forming a group. The group then communicates via visual signals to coordinate rescue and deliver supplies.

Why it works: Drones use visual recognition of each other and the animal, mimicking vulture behavior. The group formation ensures efficient resource sharing and coordination without radio.

How it meets the restrictions: No radio or maps used. Drones rely on visual cues and collective behavior, ensuring each animal is visited by a group of ten drones with supplies.

=== Q772 ===
How it works: Drones use acoustic beacons to signal their presence and location. When a drone detects an animal, it emits a unique sound signature. Other drones listen for these signals and navigate toward the source.  
Why it works: Acoustic signals are reliable over long distances and do not require line-of-sight or external infrastructure. Drones can detect and follow the sound to locate animals.  
How it meets the restrictions: Acoustic communication avoids radio interference. Drones can identify and follow signals without needing maps or control centers, ensuring operation in remote areas.

=== Q773 ===
How it works: Drones use ultrasonic beacons to communicate within 1 km, allowing them to identify and mark animals. When a drone finds an animal, it transmits a unique signal to nearby drones within range, alerting them to the location. Drones then relay supplies and assist in rescuing the animal.

Why it works: Ultrasonic signals are reliable, low-power, and not affected by radio interference, ensuring communication within the 1 km range. This allows drones to coordinate and share information effectively.

How it meets the restrictions: It uses no radio, maps, or control centers, relying only on direct drone-to-drone communication. It ensures each animal is visited by enough drones to provide necessary supplies without overloading any single drone.

=== Q774 ===
How it works: Drones detect injured animals within one kilometer and signal other drones via visible descent patterns. Neighboring drones react to changes in flight paths, forming a network to guide more drones to the animal.  
Why it works: Visible descent signals allow drones to communicate without radio, using visual cues for coordination. Drones share information through flight patterns, ensuring efficient coverage.  
How it meets the restrictions: No radio or control center is needed. Drones rely on visual signals and pre-programmed responses to neighbor drones, adhering to the lack of infrastructure.

=== Q775 ===
How it works: Drones use visual recognition to detect animals within one km and share location data via radio signals to coordinate movement. When a drone spots an animal, it alerts nearby drones, which then circle to confirm the location before converging.  
Why it works: Radio communication allows drones to share positions and confirm animal locations, ensuring efficient search and coordination without external infrastructure.  
How it meets the restrictions: Drones operate within visual range, use radio for communication, and avoid overuse by only sending one drone per animal once confirmed.

=== Q776 ===
How it works: Drones use ultrasonic beacons to communicate within 1 km, allowing them to share animal locations and coordinate rescue efforts.  
Why it works: Ultrasonic signals are reliable, low-power, and not blocked by environmental factors, ensuring effective communication within the required range.  
How it meets the restrictions: No external infrastructure is needed, and communication remains within the 1 km range, adhering to the drone's capability and ensuring only one drone interacts with each animal at a time.

=== Q777 ===
How it works: Drones detect injured animals within one kilometer using onboard cameras. When an animal is found, drones near it adjust their flight paths to form a visible descent, signaling others. Drones that detect a changed neighbor's flight react by grouping around the signal, bringing additional drones to the location.

Why it works: The visible descent acts as a visual signal, allowing drones to coordinate without radio. Grouping ensures enough drones reach the animal quickly, meeting the ten-drone requirement.

How it meets the restrictions: No radio or control center is needed. Drones rely on visual cues and pre-programmed responses, working within the steppe's vastness and limited communication.

=== Q778 ===
How it works: Drones use visual recognition to detect injured animals within one kilometer. When a drone spots an injured animal, it begins circling down, signaling others. Nearby drones detect the changed flight pattern and follow, forming a group to transport the animal.  
Why it works: Drones can see each other and recognize changes in flight, mimicking vulture behavior. This allows efficient coordination without external communication.  
How it meets the restrictions: No radio or maps are needed. Drones react to neighbors' movements, ensuring only the nearest drones respond, keeping the group size manageable and within the required ten.

=== Q779 ===
How it works: Drones detect an injured animal within one kilometer and signal others by circling down. Neighboring drones recognize the descent and follow, forming a flock around the animal.  
Why it works: The behavior mimics vultures, where a descending drone signals others, ensuring rapid response. Drones can identify and follow signals from six kilometers away.  
How it meets the restrictions: No radio or maps are needed; drones use visual cues and collective behavior to locate and assist injured animals efficiently.

=== Q780 ===
How it works: Drones use visual recognition to detect animals within one km and share location data via radio signals to coordinate movements. When a drone spots an animal, it alerts nearby drones, which then circle to confirm the location before converging.  
Why it works: Radio signals allow drones to communicate and coordinate without external infrastructure, ensuring efficient search and rescue.  
How it meets the restrictions: Drones operate within visual range, use radio for communication, and avoid overuse by only sending one drone per animal once confirmed.


---
# U71
PROBLEM
Thick sauce sticks to the inside of glass jars, and a tenth of it is thrown away. The glass can be structured with any fine roughness, and harmless edible liquids may be used. A smooth, water-repellent coating does not help, since the sauce contains fat as well as water and sticks to it. Scraping, shaking, heating, and squeezing are ruled out. If the glass is wetted with a little oil, it runs down to the bottom in a short time, and the sauce sticks again.

PASS CRITERIA
Required: make the inside of the glass finely rough/porous and fill this texture with a harmless edible liquid; the texture holds the liquid in place, so the sauce lies on a film of liquid instead of glass and slides off. The liquid must be one that stays in the texture; naming an edible oil is enough. It is optional to state that the liquid wets the glass better than the sauce does and does not mix with it. An answer that chooses a liquid which the sauce would clearly dissolve or wash away (e.g. plain water or sugar syrup) does not pass.

FAILS IF
Only smooth coating, only oil on smooth glass; heating, shaking, scraping; roughness alone with air pockets given as the solution against fatty sauce without liquid.

=== Q781 ===
How it works: Use a finely rough inner surface on the glass jar and apply an edible liquid with a texture that holds onto the roughness.  
Why it works: The fine roughness creates tiny grooves that trap the edible liquid, preventing sauce from sliding off. The sauce adheres to the liquid film rather than the glass.  
How it meets the restrictions: The glass is structured with fine roughness, edible liquids are used, and no scraping, heating, or oil is required.

=== Q782 ===
How it works: Apply a hydrophobic, oleophobic coating with micro-patterned texture.  
Why it works: The micro-patterned surface enhances oil and water repellence, while the coating prevents fat and water from adhering.  
How it meets the restrictions: The coating is edible-safe, allows sauce to run down, and avoids scraping, heating, or squeezing.

=== Q783 ===
How it works: A glass jar is coated with a finely rough inner surface that traps an edible liquid film. Sauce slides on the film instead of the glass.  
Why it works: The fine roughness creates a texture that holds the edible liquid, reducing sauce adhesion. The liquid film allows sauce to slide off easily.  
How it meets the restrictions: The coating is harmless, no smooth coatings are used, and the solution avoids scraping, heating, or squeezing. Oil wetting helps but isn’t required for effectiveness.

=== Q784 ===
How it works: Use a hydrophobic, oleophobic coating with microstructured texture.  
Why it works: The microstructure traps air, reducing adhesion, while the coating repels both water and oil.  
How it meets the restrictions: The coating is safe, allows sauce to run down, and avoids heating or scraping.

=== Q785 ===
How it works: Use a hydrophobic, oleophobic coating with microstructured surfaces to reduce adhesion.  
Why it works: The microstructure creates sites for liquid to spread, while the coating repels both water and oil, preventing sauce from sticking.  
How it meets the restrictions: The coating is harmless, allows for easy cleaning, and does not require scraping, heating, or squeezing. It works with fatty sauces and does not interfere with the sauce's ability to run down the jar when wetted with oil.

=== Q786 ===
How it works: A glass jar is coated with a finely rough inner surface that holds an edible liquid film. When sauce is poured in, it slides on the liquid film rather than the glass.  
Why it works: The edible liquid creates a thin, adherent layer that reduces sauce adhesion to the glass. The fine roughness enhances liquid retention and facilitates sauce sliding.  
How it meets the restrictions: The solution uses harmless edible liquids, avoids coatings, and does not require scraping, heating, or external force. Oil wetting allows sauce to run down, preventing re-adhesion.

=== Q787 ===
How it works: Use a finely rough inner surface on the glass jar, and apply an edible liquid with a texture that holds onto the roughness.  
Why it works: The fine roughness creates tiny grooves that trap the edible liquid, preventing sauce from sliding off. The sauce adheres to the liquid film rather than the glass.  
How it meets the restrictions: The glass is structured with fine roughness, edible liquids are used, and no scraping, heating, or oil is needed.

=== Q788 ===
How it works: Use a finely rough inner surface on the glass jar, and apply an edible liquid with a texture that holds onto the roughness.  
Why it works: The fine roughness creates tiny grooves that trap the edible liquid, preventing the sauce from sliding off. The sauce adheres to the liquid film rather than the glass.  
How it meets the restrictions: The glass is structured with fine roughness, edible liquids are used, and no scraping, heating, or oil is needed. The solution is harmless and effective.

=== Q789 ===
How it works: Use a microtextured surface with controlled grooves that trap air bubbles and create a physical barrier.  
Why it works: The texture wets the sauce slightly, allowing it to adhere to the grooves without running off, while the air bubbles prevent complete wetting.  
How it meets the restrictions: The surface is rough enough to hold the sauce but not so rough as to cause slipping. It uses harmless edible liquids and avoids heating or scraping. Oil wetting is optional but not required, and the solution is non-invasive.

=== Q790 ===
How it works: Use a microstructured surface with tiny grooves similar to the pitcher's rim, designed to trap and retain the sauce.  
Why it works: The grooves create capillary action, holding the sauce in place where it can be easily removed without scraping or heating.  
How it meets the restrictions: The surface is rough but safe, allows edible liquids, and the sauce can be removed by wiping, not by scraping, shaking, or heating. Oil wetting helps the sauce run down, but the structured surface ensures it sticks only where needed.

=== Q791 ===
How it works: A glass jar is coated with a finely rough inner surface that holds an edible liquid film. When sauce is poured in, it slides on the liquid film rather than the glass.  
Why it works: The edible liquid creates a thin, adherent layer that reduces sauce adhesion to the glass. The fine roughness enhances liquid retention and facilitates sauce sliding.  
How it meets the restrictions: The solution uses harmless edible liquids, avoids coatings, and doesn’t require scraping, heating, or external force. Oil-wetting allows sauce to run down, preventing re-adhesion.

=== Q792 ===
How it works: Use a microtextured silicone coating with hydrophilic and oleophobic properties.  
Why it works: The texture traps air bubbles, reducing contact between sauce and glass, while the hydrophilic part wets the surface to guide the sauce downward, and the oleophobic part repels fat.  
How it meets the restrictions: It avoids scraping, heating, or oil wetting. The texture is fine and safe, allowing sauce to run down without sticking.


---
# U67
PROBLEM
An air duct leads to a clean room. Dust of all sizes should stick to its walls and not come loose again. A sticky coating works well, but after two weeks it is covered with dust, and nothing more sticks. The duct may not be opened, and filter mats, which would hinder the air, water sprays and electric fields are ruled out. A thick, sticky, harmless liquid and small quiet drives inside the wall are available.

PASS CRITERIA
Required: the sticky layer on the walls is kept moving slowly (by belt, small brushes, gravity/drives) and carries the caught dust away to a collecting point outside the airflow; fresh sticky liquid is constantly supplied at the other end, so the surface always stays sticky.

FAILS IF
Fixed coating, replaced by hand; filter mat; water spray; electric field; moving without removal of the dust or without fresh sticky surface.

=== Q793 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a new coating every two weeks. Small drives inside the wall move the liquid layer, ensuring it stays fresh and sticky. Dust is carried by air and sticks to the wall, accumulating without loosening.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and maintain adhesion. The movement ensures the coating is refreshed, keeping it effective.

How it meets the restrictions: No duct opening is needed. No filters, sprays, or electric fields are used. The solution uses available resources and maintains air quality.

=== Q794 ===
How it works: A sticky layer is applied to the duct wall. Small drives inside the wall move a sticky liquid layer continuously over the duct. Dust is carried to a collecting point and sticks to the sticky layer.  
Why it works: The continuous supply of fresh sticky liquid replenishes the coating, preventing dust buildup. The sticky layer ensures dust sticks permanently.  
How it meets the restrictions: The system does not open the duct, avoids filters and water sprays, and uses available resources safely.

=== Q795 ===
How it works: A thin layer of the sticky liquid is applied to the duct walls. The liquid adheres to the surface and traps dust particles as they come into contact. Small quiet drives periodically release a controlled amount of the liquid to maintain the coating and prevent dust from accumulating.

Why it works: The sticky liquid effectively binds dust to the duct walls, and the drives ensure continuous maintenance without disturbing the air flow or introducing noise.

How it meets the restrictions: The solution uses a non-invasive, harmless liquid and quiet drives, avoiding the need to open the duct or use filters, sprays, or electric fields.

=== Q796 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous, sticky coating. Small quiet drives (pumps or injectors) periodically apply the liquid to maintain the coating.  
Why it works: The sticky liquid traps dust particles on the walls, preventing them from becoming airborne. The periodic application ensures the coating remains effective over time.  
How it meets the restrictions: The solution does not require opening the duct, uses no filters or mechanical components that could interfere with air flow, and avoids water or electric fields.

=== Q797 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous sticky coating. Small quiet drives inside the wall continuously move the liquid to renew the coating, preventing dust from settling and ensuring it remains sticky.  
Why it works: The sticky liquid traps dust particles, and the renewal process keeps the coating effective by preventing dust from making it non-sticky.  
How it meets the restrictions: The solution does not require opening the duct, uses no filters or mats, and avoids water or electric fields.

=== Q798 ===
How it works: A sticky layer is applied to the duct wall. Small drives inside the wall move a sticky liquid layer continuously over the duct surface, keeping it fresh and dust-free. Dust is carried to a collecting point by the airflow.

Why it works: The continuous supply of fresh sticky liquid ensures the coating remains effective, preventing dust from settling and blocking the duct. The sticky layer traps dust, keeping it adhered.

How it meets the restrictions: The system does not require opening the duct, uses no filters or sprays, and avoids electrical fields. It uses available resources safely and efficiently.

=== Q799 ===
How it works: A sticky layer is applied to the duct wall. Small drives inside the wall move a sticky liquid layer continuously over the duct. Dust is carried to a collecting point and sticks to the sticky layer.  
Why it works: The continuous supply of fresh sticky liquid replenishes the layer, preventing dust from settling and ensuring ongoing adhesion. The sticky layer traps dust effectively.  
How it meets the restrictions: The system does not require opening the duct, uses no filters or sprays, and avoids electrical fields. It relies on available components and maintains a clean environment.

=== Q800 ===
How it works: A thin layer of the sticky liquid is applied to the duct walls. The liquid forms a durable, dust-adhesive coating that traps dust particles as they come into contact with it. Small quiet drives periodically release a controlled amount of the liquid to maintain the coating and prevent dust from accumulating.

Why it works: The sticky liquid adheres to the duct walls and captures dust effectively. The quiet drives ensure the coating remains active without disturbing the system or introducing noise.

How it meets the restrictions: The solution does not require opening the duct, uses a harmless liquid, and avoids filters or electric fields. It is non-intrusive and maintains airflow without hindrance.

=== Q801 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a fresh coating. Small drives inside the wall move the liquid layer, ensuring it stays fresh and covers any accumulated dust. Dust is carried by air to the wall, where it sticks to the sticky layer.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and ensure the coating remains effective. The movement keeps the layer active, preventing dust from becoming a barrier.

How it meets the restrictions: No opening is needed, no filters or sprays are used, and the solution is quiet and harmless. The sticky liquid and drives are available, meeting all constraints.

=== Q802 ===
How it works: A thick, sticky liquid is injected into the duct wall, creating a durable, dust-adherent coating. Small quiet drives apply the liquid evenly and continuously.  
Why it works: The sticky liquid adheres strongly to the duct walls, trapping dust particles and preventing them from detaching. The quiet drives ensure even application without disrupting the system.  
How it meets the restrictions: The solution does not require opening the duct, uses no filters or electric fields, and is harmless, meeting all safety and operational constraints.

=== Q803 ===
How it works: A sticky liquid is continuously supplied to the duct wall, forming a new coating every two weeks. Small drives inside the wall move the liquid layer, ensuring it remains fresh and sticky. Dust is carried by air and sticks to the wall, accumulating without loosening.

Why it works: The continuous supply and movement of the sticky liquid prevent dust from settling and maintain adhesion. The liquid's stickiness ensures dust sticks permanently, while the movement prevents it from becoming too thick or dirty.

How it meets the restrictions: No duct opening is needed. No filters, sprays, or electric fields are used. The solution uses available resources and maintains air quality.

=== Q804 ===
How it works: A thin, sticky, harmless liquid is sprayed inside the duct walls to create a continuous sticky coating. Small quiet drives move the liquid along the walls to renew the coating and prevent dust from settling.  
Why it works: The sticky liquid traps dust particles, and the movement ensures even coverage, preventing dust from accumulating and becoming ineffective. The continuous renewal keeps the coating active.  
How it meets the restrictions: The solution does not open the duct, uses no filters or sprays that would interfere with air, and operates quietly without electrical components.


---
# U41
PROBLEM
A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.

PASS CRITERIA
Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.

FAILS IF
Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.

=== Q805 ===
How it works: Apply a thin layer of a high-strength polymer coating to the glass surface.  
Why it works: The polymer increases surface adhesion, making it harder for scratches to propagate into cracks under tension.  
How it works: The polymer is applied without changing the glass thickness or chemical composition, and uses existing factory furnaces for curing.

=== Q806 ===
How it works: Treat the glass pane with a thin, even layer of a compressive coating that hardens upon cooling, creating a compressive stress layer on the surface.  
Why it works: The compressive layer prevents surface pulling by counteracting tensile stresses from bending, inhibiting scratch expansion into cracks.  
How it meets the restrictions: The coating is applied without adding thickness or external materials, maintaining glass composition and using available furnace treatment.

=== Q807 ===
How it works: Apply a thin layer of a high-strength polymer coating to the glass surface.  
Why it works: The polymer increases surface strength, making it more resistant to scratches and cracks under tension.  
How it meets the restrictions: The coating does not change the glass's chemical composition, does not add thickness, and can be applied using the factory's furnaces.

=== Q808 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing the scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only heat treatment and compression.

=== Q809 ===
How it works: Apply a thin layer of a compressive coating to the surface that experiences tension when bent.  
Why it works: The compressive coating counteracts the pulling force, preventing scratches from growing into cracks.  
How it meets the restrictions: The coating is thin, doesn’t add thickness, and doesn’t change the glass’s chemical composition.

=== Q810 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only thermal treatment and compression.

=== Q811 ===
How it works: Add an iron hoop in the fire, press it over the glass rim, and pour water on it to create permanent compression.  
Why it works: The iron hoop induces compression, closing scratches and preventing them from growing into cracks under bending loads.  
How it meets the restrictions: No thickness change, no film, and no chemical alteration—only thermal treatment and compression.

=== Q812 ===
How it works: Apply a thin layer of a harder material, like a metal alloy, to the inner surface of the glass pane using a furnace.  
Why it works: The harder layer resists scratches and prevents tiny cracks from forming by reducing surface deformation under load.  
How it meets the restrictions: The glass thickness and chemical composition remain unchanged, and no additional materials are added beyond the alloy layer.

=== Q813 ===
How it works: Apply a thin layer of metal foil over the glass surface. When the glass is bent, the foil resists pulling by providing a compressive force.  
Why it works: The foil's compressive force counteracts the tensile stress on the glass surface, preventing tiny scratches from growing into cracks.  
How it works: The foil is applied without changing the glass's thickness or chemical composition, and it uses existing furnaces for treatment.

=== Q814 ===
How it works: Apply a thin layer of a flexible polymer to the inner surface of the glass pane.  
Why it works: The polymer fills microcracks and distributes stress more evenly, reducing tensile stress on the surface.  
How it works: The polymer is applied without changing the glass thickness or chemical composition, and uses existing factory furnaces for curing.

=== Q815 ===
How it works: Treat the glass pane with a thin layer of a compressive coating that hardens on the surface, creating a compressive stress layer.  
Why it works: The compressive layer prevents surface pulling by counteracting tensile stresses, inhibiting scratch growth into cracks.  
How it meets the restrictions: The coating is thin, doesn’t add thickness, and doesn’t alter the glass’s chemical composition.

=== Q816 ===
How it works: Apply a thin layer of metal foil over the glass surface. The foil distributes the load across the glass, reducing tensile stress.  
Why it works: The foil acts as a stress reliever, preventing the glass from being pulled apart. It allows the glass to handle compression better, preventing tiny scratches from growing into cracks.  
How it works: The foil is applied without changing the glass's thickness or chemical composition, meeting all restrictions.


---
# U22
PROBLEM
In an archive, robots copy old books letter by letter. A checking robot arrives a few minutes after copying. It lays the original and the copy side by side and finds places where they differ. But both look exactly alike, the same paper and ink, and are often swapped, so it does not know which of the two is wrong, and half of its corrections spoil the original. A third version does not exist. The working steps of both robots may be changed. In the end, all books in the archive, old and new, should contain the same correct text, and every copy may itself be copied later.

PASS CRITERIA
Required: at the time of checking, a visible sign shows reliably which book of the pair is the original and which is the fresh copy; the checking robot corrects the fresh copy to match the original. The sign must also work when a copy is copied later. Typical solution: finished books carry a stamp, a fresh copy has none at first, and it is stamped only after the check or with delay. Also passes: a temporary mark on the fresh copy that is removed after the check, or marks such as a date or generation number that show the order of every pair.

FAILS IF
Third version or majority vote; guessing by language or meaning; telling the books apart only by their place on the table; marking the copy so that both look the same during checking; a mark that no longer shows the order when a copy is copied.

=== Q817 ===
How it works: Robots stamp each copied book with a unique identifier after copying. When checking, robots compare the stamped copy with the original. If differences are found, they use the unstamped copy as the source to correct the stamped one, ensuring the original remains unaltered.  
Why it works: Stamping identifies copies, allowing robots to correct only the stamped book, preventing damage to the original. The unstamped book is used as a reliable source for corrections.  
How it meets the restrictions: All books, old and new, are stamped, ensuring correct text is preserved. Copies can be replicated later without affecting the original.

=== Q818 ===
How it works: Use a dual-checking system where each book is copied by two robots. After the first copy, the second robot compares the original and copy, marking discrepancies. If discrepancies are found, both copies are revised to match a third, neutral source. If no discrepancies are found, the copy is accepted as correct.

Why it works: The dual-checking ensures that errors are minimized by cross-verification. Revising both copies to match a neutral source reduces the chance of error propagation.

How it meets the restrictions: It ensures all books end up with the same correct text, avoids introducing errors by using a neutral source, and allows for future copies to be accurate.

=== Q819 ===
How it works: Use timestamped layers. Each copy is tagged with a unique timestamp. When a checking robot compares originals and copies, it identifies discrepancies and applies corrections to the newer copy, preserving the original. Corrections are logged with timestamps to track changes.

Why it works: Timestamps ensure only the most recent copy is modified, preventing accidental corruption of originals. Discrepancies are resolved without altering the original, maintaining accuracy.

How it meets the restrictions: All books, old and new, are timestamped, ensuring correct text is preserved. Copies can be later copied without affecting the original, as corrections are applied to the latest version.

=== Q820 ===
How it works: Use a dual-robot system where each robot copies a book and generates a hash of the text. When comparing, they check if the hashes match. If not, they flag the books for manual review.  
Why it works: Hashes uniquely identify text, ensuring accurate comparison without physical inspection. Manual review reduces error risk.  
How it meets the restrictions: No third version exists, so hashes ensure consistency. Robots can adjust steps, but hashes guarantee final text accuracy.

=== Q821 ===
How it works: Use timestamped layers. Each copy is tagged with a unique timestamp. When a checking robot compares originals and copies, it identifies discrepancies and applies corrections to the newer timestamped copy.  
Why it works: Timestamps ensure only the most recent copy is modified, preventing accidental changes to originals. Corrections are applied to the newer version, maintaining the original's integrity.  
How it meets the restrictions: All books, old and new, are updated with the same correct text. Copies can be copied later without affecting the original, as each version retains its timestamp.

=== Q822 ===
How it works: Use a dual-checking system where each book is copied by two robots with different algorithms. After initial copying, the second robot compares the two copies and only accepts the consensus as the correct text. If discrepancies are found, a third review by a human is required.  
Why it works: The dual-checking reduces the chance of errors from a single robot, and consensus minimizes the risk of incorrect corrections.  
How it meets the restrictions: Ensures all books have the same correct text, avoids altering the original, and allows for future copies to be accurate.

=== Q823 ===
How it works: Use timestamped layers. Each copy is tagged with a unique time stamp. When a checking robot compares texts, it identifies discrepancies and applies corrections to the newer version, preserving the older one. Corrections are logged with timestamps to track changes.

Why it works: Timestamps ensure only the most recent copy is modified, preventing accidental overwriting. Discrepancies are resolved without altering the original, maintaining accuracy.

How it meets the restrictions: All books remain correct by always modifying the latest copy. Copies can be replicated later without affecting the original. No third version exists, as only the latest is updated.

=== Q824 ===
How it works: Use fresh copies that are not stamped yet. When a checking robot finds differences, it compares the original and fresh copy. It corrects the unstamped book from the stamped one, ensuring the correct text is preserved.  
Why it works: The fresh copy is unaltered, so corrections are based on the original. The stamped book is trusted after a short delay, preventing errors from spreading.  
How it meets the restrictions: All books, old and new, are corrected to the same text. Copies can be re-copied later without affecting the original. No third version exists, and the process avoids damaging the original.

=== Q825 ===
How it works: Robots stamp each copied book with a unique identifier after copying. When a checking robot compares the original and copy, it identifies the unstamped one as the fresh copy. It then corrects differences in the stamped book, ensuring the original remains unaltered.  
Why it works: Unique stamps allow identification of the fresh copy, preventing accidental corrections to the original. Corrections are applied only to the stamped book, preserving the original's integrity.  
How it meets the restrictions: All books eventually have the same correct text. Stamped books can be copied later, and the original remains unaltered.

=== Q826 ===
How it works: Use fresh copies that are not stamped yet. When a checking robot finds differences, it compares the original and fresh copy. It corrects the unstamped book using the stamped original.  
Why it works: Stamped books are trusted as correct, so corrections are made to the unstamped copy, preserving the original.  
How it meets the restrictions: All books eventually become stamped, ensuring correct text. No third version exists, and copies can be reused.

=== Q827 ===
How it works: Use fresh copies that are not stamped yet. When a checking robot finds differences, it compares the original and fresh copy. It corrects the unstamped book using the stamped original.  
Why it works: Stamped books are trusted as correct, so using them to correct unstamped ones ensures accuracy without damaging the original.  
How it meets the restrictions: All books eventually get stamped, ensuring consistency. Copies can be re-copied later without conflict.

=== Q828 ===
How it works: Robots stamp each copied book with a unique identifier after copying. When checking, robots compare the stamped copy with the original. If differences are found, they correct the unstamped book using the stamped one as a reference.  
Why it works: The stamp ensures only the copy is corrected, preventing damage to the original. The unique identifier allows accurate identification of which book needs correction.  
How it meets the restrictions: All books, old and new, end up with the correct text. Copies can be reused, and no third version exists, ensuring consistency.


---
# U69
PROBLEM
A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.

PASS CRITERIA
Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.

FAILS IF
Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.

=== Q829 ===
How it works: A gel layer is spread under the robot's flat foot. When the foot moves forward, the gel liquefies, allowing the robot to slide up the wall. As the foot stops, the gel solidifies, creating a sticky surface to hold the robot in place.  
Why it works: The gel transitions between solid and liquid states, providing both adhesion and mobility. This mimics the behavior of a slug's slime, enabling the robot to climb without lifting its foot.  
How it meets the restrictions: The gel is harmless, no suction cups or magnets are used, and the foot never lifts. The substance is spread under the foot, allowing controlled movement up the wall.

=== Q830 ===
How it works: The robot spreads a thin layer of a substance similar to slug slime under its foot. This substance transitions between a gel-like and liquid state when pressure is applied.

Why it works: The gel-like state provides adhesion, allowing the robot to crawl upward, while the liquid state reduces friction, enabling controlled sliding. The substance's phase change mimics the slug's slime, adapting to movement needs.

How it meets the restrictions: The substance is harmless, non-lifting, and allows controlled movement without suction, magnets, or legs. It adheres without glue and slides when oiled, meeting all constraints.

=== Q831 ===
How it works: The robot applies a thin layer of a hydrophobic substance under its foot, creating a water-repellent surface. As the robot moves, the foot's slight forward movement causes the hydrophobic layer to interact with the wall's surface, generating a controlled adhesion effect through capillary action and surface tension.

Why it works: The hydrophobic layer reduces surface wetting, allowing the foot to maintain contact with the wall through molecular forces, enabling the robot to climb without lifting its foot.

How it meets the restrictions: The substance is harmless, non-slip, and does not involve suction, magnets, or claws, adhering to all given constraints.

=== Q832 ===
How it works: A gel layer is spread under the foot, creating a thin, adhesive layer that allows the robot to stick to the wall. The robot moves a narrow strip of its foot forward, liquefying the gel to create a stronger bond, then pulls the foot forward.  

Why it works: The gel provides a controlled, adjustable adhesion force, allowing the robot to climb without lifting its foot. Liquefying the gel enhances adhesion temporarily, enabling movement.  

How it meets the restrictions: No suction cups, magnets, or claws are used. The gel is harmless, and the foot never lifts. The solution uses only the flat foot and allowed substances.

=== Q833 ===
How it works: A gel layer is spread under the foot, creating a thin, sticky surface. The robot moves a narrow strip forward, liquefying the gel to create a temporary adhesive bond. The flat foot remains in contact with the wall, using the gel's viscosity to grip the surface.

Why it works: The gel provides a controlled, adhesive force without lifting the foot. Liquefying the gel allows for controlled movement and retraction, enabling the robot to climb smoothly.

How it meets the restrictions: No suction cups, magnets, or claws are used. The foot never lifts, and the gel is harmless. The solution uses only the flat foot and a controlled substance under it.

=== Q834 ===
How it works: The robot spreads a thin layer of microstatic powder under its foot, creating tiny static charges that grip the wall.  
Why it works: The static charges generate a frictional force that holds the foot against the wall, allowing the robot to crawl upward without sliding.  
How it meets the restrictions: The powder is harmless, non-lifting, and does not involve suction, magnets, or claws, adhering to all constraints.

=== Q835 ===
How it works: The robot spreads a thin layer of a gel-like substance under its foot, similar to slug slime. The gel transitions between a jelly-like state and a fluid state when pressure is applied.

Why it works: The gel's phase change allows the foot to stick to the wall in a jelly state for traction and slide in a fluid state when moving forward, mimicking the slug's ability to adhere and move.

How it meets the restrictions: The substance is harmless, no lifting, no suction or magnets, and the foot remains flat and soft.

=== Q836 ===
How it works: The robot applies a thin layer of a hydrophobic substance under its foot, creating a water-repellent surface. As the robot moves, the foot's slight forward movement causes the hydrophobic layer to interact with the wall's surface, generating a controlled adhesion effect through capillary forces.

Why it works: The hydrophobic layer reduces surface tension, allowing the foot to maintain contact with the wall through molecular attraction and capillary action, which provides sufficient friction without requiring physical attachments.

How it meets the restrictions: The substance is harmless, non-lifting, and allows controlled movement without sliding or sticking. It adheres to all constraints by using a passive, non-mechanical method.

=== Q837 ===
How it works: A gel layer is spread under the foot, creating a thin, adhesive layer. The robot moves a narrow strip of its foot forward, liquefying the gel to create a temporary, strong bond with the wall. Resting areas on the wall help maintain contact.

Why it works: The gel provides a flexible, adjustable adhesive force that can be controlled by liquefying it. The narrow strip allows for controlled movement without lifting the foot, and the gel's properties prevent sliding.

How it meets the restrictions: No suction cups, magnets, or claws are used. The gel is harmless, and the foot never lifts. The solution uses only the flat foot and allowed substances.

=== Q838 ===
How it works: A gel layer is spread under the robot's flat foot. When the foot moves forward, the gel liquefies, allowing the robot to slide up the wall. Upon stopping, the gel solidifies, holding the robot in place.  
Why it works: The gel transitions between solid and liquid states, providing both adhesion and lubrication. This allows the robot to move without lifting its foot or using suction, magnets, or claws.  
How it meets the restrictions: The gel is harmless, the foot never lifts, and the robot moves by sliding, not by lifting or using external attachments.

=== Q839 ===
How it works: A gel layer is spread under the robot's flat foot. When the foot moves forward, the gel liquefies, allowing the robot to slide up the wall. Upon stopping, the gel solidifies, holding the robot in place.  
Why it works: The gel transitions between solid and liquid states, providing both adhesion and mobility. This mimics the slug's slime, enabling controlled movement without lifting the foot.  
How it meets the restrictions: The gel is harmless, no suction cups or magnets are used, and the foot remains in contact with the wall throughout movement.

=== Q840 ===
How it works: The robot spreads a thin layer of a substance similar to slug slime under its foot. This substance transitions between a gel-like and liquid state when pressure is applied.  
Why it works: The gel-like state provides adhesion, allowing the robot to crawl upward, while the liquid state reduces friction, enabling controlled movement.  
How it meets the restrictions: The substance is harmless, doesn't require lifting the foot, and avoids suction, magnets, or claws. It mimics the slug's ability to stick and slide.


---
# U34
PROBLEM
The glass cover of an instrument reflects four percent of the light at each surface, and this glare disturbs the reading. The cause is the abrupt step from air to glass. Reflection should almost disappear for all colors and many directions of view at once. An additional thin coating of a single thickness helps only with one color, and coatings of any kind, also in several layers, peel off at the place of use and are ruled out. Tinted glass, polarizing filters and tilting are ruled out. The surface of the glass itself may be worked as finely as desired.

PASS CRITERIA
Required: cover the surface with closely spaced tiny cones/bumps smaller than the wavelength of light, narrowing outward; thus the material changes gradually from air to glass; without an abrupt step there is hardly any reflection for all colors and angles. (A porous zone with gradually changing density made in the glass itself also passes.)

FAILS IF
Any added coating, with one or several layers; tint, polarizer, tilting; coarse roughening (matt glass) that only scatters the light.

=== Q841 ===
How it works: Use a nanoscale surface texturing to create a gradual refractive index transition between air and glass.  
Why it works: The textured surface reduces the abrupt step in refractive index, minimizing reflection at both surfaces.  
How it meets the restrictions: It avoids coatings, tinting, and mechanical adjustments, and works at all wavelengths and angles.

=== Q842 ===
How it works: Use a glass surface with a gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual transition and fine structures reduce reflection by minimizing abrupt changes in refractive index, eliminating reflection for all colors.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works without peeling or altering the glass's optical properties.

=== Q843 ===
How it works: Use a microstructured surface with sub-wavelength features to gradually transition from air to glass, reducing reflection.  
Why it works: The structured surface minimizes the abrupt step between air and glass, reducing reflection through gradual optical transition.  
How it meets the restrictions: It avoids coatings, tinting, and mechanical adjustments, adhering to all constraints.

=== Q844 ===
How it works: Use a glass surface with a gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual interface and fine structures reduce reflection by minimizing abrupt changes and preventing light from reflecting off the surface.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works with the glass surface itself as specified.

=== Q845 ===
How it works: Use a nanoscale texturing on the glass surface to create a gradual transition from air to glass.  
Why it works: The texture mimics the hawk moth's eye surface, reducing light reflection by scattering light across multiple angles.  
How it meets the restrictions: The texture is durable, doesn't require coatings, and works for all colors and angles.

=== Q846 ===
How it works: Use a microstructured surface with nanoscale ridges and grooves that gradually transition from air to glass.  
Why it works: The gradual transition minimizes the abrupt step between air and glass, reducing reflection through controlled light scattering and interference.  
How it meets the restrictions: It avoids coatings, tinting, and mechanical adjustments, using only surface modification to suppress reflection across all wavelengths and angles.

=== Q847 ===
How it works: Use a glass surface with a gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual transition and fine structures reduce reflection by minimizing the abrupt interface, allowing light to pass through with minimal reflection across all colors.  
How it meets the restrictions: The solution avoids coatings, tinting, and polarizing filters, and works with the existing glass surface without peeling or altering its function.

=== Q848 ===
How it works: Use a glass surface with a gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual transition and fine structures reduce reflection by minimizing the abrupt interface and preventing light from reflecting off the surface.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works with the glass surface itself as specified.

=== Q849 ===
How it works: Use a glass surface with gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual transition and sub-wavelength structures minimize reflection by reducing the abrupt interface, preventing light from reflecting off the surface. The tiny structures scatter light, eliminating glare.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters. The structure is fine enough to meet the requirement of being finer than the wavelength of light.

=== Q850 ===
How it works: Use a nanoscale etching technique to create a smooth, continuous gradient surface on the glass.  
Why it works: The gradient reduces the abrupt step between air and glass, minimizing reflection through gradual refractive index change.  
How it meets the restrictions: It avoids coatings, tinting, or physical tilting, and works at all angles and colors without peeling.

=== Q851 ===
How it works: Use a glass surface with a gradual change from air to glass and structures finer than the wavelength of light.  
Why it works: The gradual transition and fine structures reduce reflection by minimizing abrupt changes in refractive index, eliminating reflection for all colors.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works without peeling or altering the glass surface.

=== Q852 ===
How it works: Use a nanoscale texturing pattern on the glass surface to create a gradual transition from air to glass.  
Why it works: The texture disrupts the abrupt step between air and glass, reducing reflection by scattering light across multiple angles.  
How it meets the restrictions: The texture can be applied without peeling, doesn’t require coatings, and doesn’t alter the glass’s tint or polarization.


---
# U75
PROBLEM
A drifting measuring probe is to travel forty kilometers up a river mouth, against the average current. It has no propeller, sails or anchor, and cannot be towed. The tide makes the water flow upstream for six hours and downstream for six hours, the latter somewhat more strongly. The current is fast near the surface and almost zero at the bottom. The probe can only make itself a little heavier or lighter, and it can feel by the salt content and pressure whether the tide is rising or falling.

PASS CRITERIA
Required: when the tide flows upstream (rising), the probe becomes lighter and rises to the fast upper water, being carried upstream; when the tide flows out, it becomes heavier and sinks to the bottom (or near it), where there is hardly any current; repeat at each tide, net movement upstream.

FAILS IF
Propeller, sail, anchor, towing; staying at one depth; rising during the outgoing tide.

=== Q853 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the river water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, allowing the probe to float. As the tide recedes, the probe becomes slightly denser to sink and ride the downstream current.  
How it meets the restrictions: The probe can adjust its weight slightly, uses no propulsion, and senses salt content and pressure to determine tide direction.

=== Q854 ===
How it works: The probe uses a buoyant hull with adjustable ballast to counteract the current. It adjusts its density to match the surrounding water, allowing it to float upstream by leveraging the slower current near the bottom.  
Why it works: By matching the water's density, the probe floats without propulsion, utilizing the natural current variations. The slower current near the bottom helps it move upstream against the stronger surface current.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight to match the water, using salt content and pressure to detect tides, adhering to all constraints.

=== Q855 ===
How it works: The probe is made slightly heavier and rests at the bottom. During high tide, it is carried upstream by the fast surface current. When the tide turns, the probe remains at the bottom, where the current is weak, allowing it to drift downstream.  
Why it works: The probe uses the difference in current strength between the surface and bottom. High tide pushes it upstream, while low tide allows it to drift downstream naturally.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight slightly and uses tide-induced currents, complying with the constraints.

=== Q856 ===
How it works: The probe uses a flexible, buoyant hull that adjusts its density based on salt content. When the tide is rising (freshwater), it becomes less dense and floats upstream. When the tide is falling (saltwater), it becomes denser and sinks to the bottom, where the current is weaker.  
Why it works: The probe exploits the density difference between freshwater and saltwater. During high tide, it floats with the current; during low tide, it sinks to the bottom, where it is carried upstream by the faster surface current.  
How it meets the restrictions: It has no propeller, sails, or anchor. It adjusts its weight via salt content and uses the natural current variation to move upstream.

=== Q857 ===
How it works: The probe uses a buoyant balloon at the top and a weighted bottom to create a net upward force, allowing it to drift upstream against the current.  
Why it works: The balloon floats with the surface current, while the weight at the bottom counteracts the downstream flow, creating a net movement upstream.  
How it meets the restrictions: It has no propulsion, uses natural buoyancy, and adjusts weight to stay within allowed limits.

=== Q858 ===
How it works: The probe becomes light in the fast upper water to ride the current upstream, then becomes heavy at the bottom to rest, using tide changes to navigate.  
Why it works: The probe uses the faster upper current to move upstream during rising tides and rests at the bottom during falling tides when the current is weaker.  
How it meets the restrictions: It adjusts weight to match tide conditions, uses natural currents, and avoids propulsion or anchoring.

=== Q859 ===
How it works: The probe becomes light near the surface during high tide to ride the fast current upstream, then becomes heavy at the bottom during low tide to rest and conserve energy.  
Why it works: The probe uses the fast surface current during high tide to travel upstream and rests at the bottom during low tide to avoid being swept downstream.  
How it meets the restrictions: It adjusts weight to match tide conditions, uses natural currents, and avoids propulsion or towing.

=== Q860 ===
How it works: The probe is made slightly heavier to sink to the bottom during downstream tides. When the tide is rising, it floats upstream with the fast surface current.  
Why it works: The probe uses the difference in current speed between the surface and bottom. During downstream tides, it sinks to the bottom, where the current is weak, and floats upstream with the strong surface current during rising tides.  
How it meets the restrictions: It only adjusts weight slightly, uses natural currents, and senses tides via salt content and pressure without external propulsion.

=== Q861 ===
How it works: The probe uses a buoyant hull with adjustable ballast to counteract the current. It adjusts its weight to match the density of the water at different depths, allowing it to float upstream against the current.  
Why it works: By matching the water density, the probe can stay afloat and move with the tide's flow, using the natural current differences to navigate.  
How it meets the restrictions: It doesn't require propulsion, has no anchor, and adjusts weight without exceeding its allowed modification. It uses environmental cues (salt content, pressure) to detect tides.

=== Q862 ===
How it works: The probe uses a adjustable ballast system to adjust its density, matching the density of the water during high tide to float upstream with the current.  
Why it works: During high tide, the water is less dense, so the probe floats, using the upstream current. During low tide, it becomes denser to sink, using the stronger downstream current to move forward.  
How it meets the restrictions: It adjusts weight without propulsion, uses salt content and pressure to detect tides, and moves with the current without needing sails, anchors, or towing.

=== Q863 ===
How it works: The probe is made slightly heavier and rests at the bottom. During high tide, it floats upstream with the fast surface current. When the tide recedes, it sinks to the bottom where the current is weak.  
Why it works: The probe uses the strong surface current during high tide to move upstream and settles at the bottom during low tide, where the current is minimal, allowing it to drift slowly.  
How it meets the restrictions: It is not propelled, has no anchor, and adjusts its weight to stay at the bottom. It uses the tide's natural flow and senses salt content to navigate.

=== Q864 ===
How it works: The probe becomes light near the surface during high tide to ride the fast current upstream, then becomes heavy at the bottom during low tide to rest at the bottom, waiting for the next tide.  
Why it works: The probe uses the fast upper current during high tide to move upstream and rests at the bottom during low tide to avoid being swept downstream.  
How it meets the restrictions: It adjusts weight to match tide conditions, uses natural currents, and avoids propulsion or towing.


---
# U62
PROBLEM
Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.

PASS CRITERIA
Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.

FAILS IF
Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.

=== Q865 ===
How it works: Robots are equipped with sensors to detect station energy output and move toward it. They aggregate at stations, with more robots attracted to larger stations. Surplus robots leave the station area, turning off autonomously.

Why it works: Larger stations emit more energy, attracting more robots. Robots naturally cluster where energy is higher, balancing robot distribution without communication or planning.

How it meets the restrictions: No counting, messaging, or planning required. Robots autonomously decide to stay or leave based on energy levels. Surplus robots turn off, meeting the surplus requirement.

=== Q866 ===
How it works: Robots use the energy from charging stations to charge themselves. They stay at stations with higher energy output to stay charged longer, moving to smaller stations only when they are too low on energy.  
Why it works: Higher energy stations keep robots charged, allowing them to remain there longer. Lower energy stations cause robots to leave when they run out, balancing the load.  
How it meets the restrictions: No counting or communication, robots self-regulate by leaving when low on energy. Surplus robots switch off when unneeded.

=== Q867 ===
How it works: Robots sense station energy output and cluster around larger stations. They use simple rules to move toward higher energy stations, forming groups proportional to station capacity.  
Why it works: Larger stations attract more robots due to higher energy, leading to natural aggregation. Robots self-organize without communication, matching robot numbers to station needs.  
How it meets the restrictions: No counting or messaging; robots switch off when surplus. Stations and robots act autonomously, adapting to varying sizes and energy outputs.

=== Q868 ===
How it works: Robots are equipped with sensors to detect station energy output and move toward it. They aggregate at stations, with more robots attracted to larger stations. Surplus robots leave the station, turning off autonomously.

Why it works: Larger stations emit more energy, attracting more robots. Robots naturally cluster where energy is stronger, balancing the load without communication or planning.

How it meets the restrictions: No counting, messaging, or planning required. Robots self-organize based on energy signals. Surplus robots autonomously shut down, leaving only needed ones at each station.

=== Q869 ===
How it works: Robots gather at charging stations, using the energy from the station to stay active. Stations with more energy per hour sustain more robots. Robots that receive enough energy stay; those that get too little switch off.  
Why it works: The system mimics natural selection, where robots "die" when not adequately supplied, ensuring only those at sufficient stations remain.  
How it meets the restrictions: No counting or messaging, no pre-planning. Surplus robots self-destruct when underpowered. Stations vary in size and energy output, matching robot distribution naturally.

=== Q870 ===
How it works: Robots are equipped with sensors to detect station energy output and move toward higher energy stations. They cluster around stations, with more robots gathering at larger stations due to their higher energy. Surplus robots leave the station area, turning off autonomously.

Why it works: Larger stations attract more robots due to higher energy, balancing robot distribution. Robots self-organize without central control, adapting to station sizes and energy levels.

How it meets the restrictions: No counting, messaging, or planning. Robots autonomously decide to stay or leave. Surplus robots turn off, meeting the surplus requirement.

=== Q871 ===
How it works: Robots move toward stations based on energy output, attracted by stronger signals. They cluster around larger stations, where more survive due to higher energy supply. Smaller stations attract fewer robots, which die off naturally.  
Why it works: Larger stations provide more energy, sustaining more robots, while smaller ones sustain fewer. This mimics the chick's nerve cell pruning, where only sufficient cells survive.  
How it meets the restrictions: No counting or messaging, no pre-planning. Robots self-regulate, with surplus dying off, matching the problem's constraints.

=== Q872 ===
How it works: Robots self-organize near charging stations, attracted by the energy output. Robots with excess energy switch off, reducing surplus.  
Why it works: Stations with more energy attract more robots, which stay; those with less energy have fewer robots, matching supply.  
How it meets the restrictions: No counting or messaging; robots switch off when energy is low; surplus robots disappear, matching the wasteful builder metaphor.

=== Q873 ===
How it works: Robots move toward stations based on energy output, attracted by stronger signals. They cluster around larger stations, where more robots survive due to higher energy supply. Smaller stations attract fewer robots, which die off naturally. Extra robots at larger stations self-destruct.

Why it works: Mimics the biological process where surplus cells die, ensuring optimal robot distribution. Larger stations sustain more robots, while smaller ones have fewer, aligning with energy supply.

How it meets the restrictions: No counting, messaging, or planning. Robots self-destruct when surplus, and stations emit signals without calculation.

=== Q874 ===
How it works: Robots are attracted to charging stations based on energy output. Those near larger stations stay, while those near smaller stations may switch off if they receive too little energy.  
Why it works: Larger stations provide more energy, keeping more robots active, while smaller ones naturally lose robots due to insufficient energy, balancing the swarm.  
How it meets the restrictions: No counting or messaging, robots self-regulate, surplus robots switch off, and stations vary in size.

=== Q875 ===
How it works: Robots use the energy from charging stations to navigate and gather. They follow the energy output to move toward larger stations, where they stay to be used. Smaller stations have fewer robots, and surplus robots switch off.

Why it works: Robots are attracted to higher energy stations, ensuring larger stations have more robots. This balances the load based on station size and energy output.

How it meets the restrictions: No counting, calculating, or messaging. Robots self-regulate by switching off when surplus. Charging stations vary in size and energy, and robots adapt without prior planning.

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

=== Q878 ===
How it works: The knife is made of a composite material with a hard, wear-resistant outer layer and a softer, more ductile inner core. The hard layer wears down faster against the sand, while the softer core prevents fracture from impact.  
Why it works: The hard layer wears away unevenly, allowing the softer core to maintain structural integrity. The composite balances durability and resistance to chipping.  
How it meets the restrictions: The blade uses multiple materials, avoids hard materials that break on impact, and allows for gradual material loss without requiring frequent replacement.

=== Q879 ===
How it works: A blade with a thin hard layer and a tougher softer material behind it, with a cutting edge that stays sharp by itself. Sand is removed faster by the softer material.  
Why it works: The hard layer resists wear from sand, while the softer material behind it absorbs impact and removes sand efficiently, maintaining the edge.  
How it meets the restrictions: The blade uses multiple materials, avoiding complete hardness. It doesn’t require grinding, coolants, or replaceable parts, and can lose material over time.

=== Q880 ===
How it works: A blade with a thin hard layer and a tougher softer material behind it, with a cutting edge that stays sharp by itself. Sand is removed faster by the softer material.  
Why it works: The hard layer resists wear from sand, while the softer material behind it removes sand efficiently. The edge remains sharp due to self-sharpening properties.  
How it meets the restrictions: The blade uses multiple materials, avoiding complete hardness. It doesn’t require grinding, coolants, or replaceable parts, and allows for material loss over time.

=== Q881 ===
How it works: The knife has a thin hard layer on the edge, with a softer material behind it. The hard layer cuts through the stalks, while the softer material removes sand.  
Why it works: The hard layer resists wear from sand, while the softer material is worn down faster, keeping the hard edge sharp.  
How it meets the restrictions: The knife isn’t made entirely of the hardest material, avoiding breakage from stones. Sand is removed by the softer material, and the knife can lose material over time without issue.

=== Q882 ===
How it works: The blade is composed of a layered material, with a hard outer layer and a tougher inner core. The hard layer cuts the stalks, while the inner core absorbs impacts from stones, preventing breakage.  
Why it works: The layered structure allows the hard layer to handle cutting tasks, while the inner core protects against damage from stones, balancing efficiency and durability.  
How it meets the restrictions: The design avoids using a single hardest material, uses no automatic grinding or coolants, and allows for gradual material loss over time.

=== Q883 ===
How it works: The knife has a thin hard layer on the edge for cutting, with a softer material behind it. The hard layer wears faster, removing sand more efficiently. The softer material behind it is worn back slowly, maintaining the cutting edge.

Why it works: The hard layer effectively cuts through sand, while the softer material behind it resists wear, allowing the hard layer to self-sharpen by wearing down the softer part. This balances efficiency and durability.

How it meets the restrictions: The knife isn’t made entirely of the hardest material, avoiding breakage from stones. It doesn’t require grinding, coolants, or replaceable parts, and allows material loss over time.

=== Q884 ===
How it works: The blade is made of a composite material with a hard outer layer and a flexible inner core. The hard layer cuts the stalks, while the flexible core absorbs impact from stones, reducing stress on the hard layer.  
Why it works: The composite design balances hardness for cutting and flexibility for impact absorption, preventing cracks from stone impacts.  
How it meets the restrictions: It avoids hard materials that break on stone impact, uses no automatic grinding or coolants, and allows material loss over time.

=== Q885 ===
How it works: The knife is made of a composite material with a hard, wear-resistant outer layer and a softer, more ductile inner core. The hard layer wears down faster against the sand, while the soft core absorbs impact and prevents shattering.  
Why it works: The hard layer wears away gradually, maintaining the knife's edge, while the soft core resists breaking on contact with stones. This design balances durability and wear resistance.  
How it meets the restrictions: The composite allows for a hard edge without using the hardest material, preventing breakage. It doesn’t require grinding, cooling, or speed changes, and material loss is acceptable over time.

=== Q886 ===
How it works: The knife is made of a layered composite, with a hard, wear-resistant outer layer and a softer, tougher inner layer. The hard layer wears down faster against the sand, while the softer layer resists chipping.  
Why it works: The hard layer wears away quickly, allowing the softer layer to take over, reducing damage from stones. The balance ensures the knife remains functional without breaking.  
How it meets the restrictions: The composite avoids using the hardest material, prevents breakage from stones, and allows gradual material loss over time.

=== Q887 ===
How it works: The knife is made of a composite material with a hard, wear-resistant outer layer and a flexible, impact-absorbing inner core.  
Why it works: The hard layer wears down from cutting, while the flexible core absorbs impact from stones, preventing breakage.  
How it meets the restrictions: The composite avoids complete hardness, uses no grinding or coolants, and allows blade wear over time.

=== Q888 ===
How it works: The knife has a thin hard layer on the edge, with a softer material behind it. The hard layer cuts through the stalks, while the softer material removes sand.  
Why it works: The hard layer resists wear from sand, while the softer material wears down faster, allowing the hard edge to stay sharp.  
How it meets the restrictions: The knife isn’t made entirely of the hardest material, avoiding breakage from stones. Sand is removed by the softer material, and the knife can lose material over time without issue.


---
# U66
PROBLEM
Small plastic grains are to be removed from river water that contains much plant matter. Each sieve whose holes are smaller than the grains is clogged within minutes. Rinsing, brushes, changing the filter, centrifuges and chemicals are ruled out. The water flows quickly through a wide channel, and it is enough if most of it comes out clean, while a small remainder with all the grains flows on into a collecting basin. Built-in parts of any shape may be placed in the channel.

PASS CRITERIA
Required: water flows along (not head-on into) a row of slanted plates/slats with gaps larger than the grains; water turns sharply through the gaps to the clean side; grains, due to inertia, cannot follow, bounce off plates and are carried along to the end into the collecting basin; so nothing sits in the gaps and it does not clog.

FAILS IF
Sieve with holes smaller than the grains and head-on flow; rinsing, brushing, changing; centrifuge; chemicals; merely settling.

=== Q889 ===
How it works: Use a series of inclined plates arranged at angles to guide water flow, similar to manta ray filtration. Small plastic grains are trapped between the plates, while water slips through the gaps.  
Why it works: The angled plates create a path that allows water to flow through wide gaps, while larger grains are blocked and accumulate. The design mimics the manta ray's ability to filter without choking.  
How it meets the restrictions: The system avoids clogging by using angled plates, doesn't require rinsing or chemicals, and allows most water to pass cleanly with grains collected in a basin.

=== Q890 ===
How it works: Use a series of inclined plates arranged at angles to guide water flow, with gaps larger than the plastic grains. As water flows, the grains get trapped between the plates, while water slips through.  
Why it works: The angled plates create a path that allows water to pass through easily, while grains, being smaller and less flexible, get caught and remain in the system.  
How it meets the restrictions: The setup avoids clogging by using angled plates, doesn’t require rinsing or chemicals, and allows most water to exit clean, with grains collected in a basin.

=== Q891 ===
How it works: Slats along the channel with wide gaps allow clean water to pass through, while plastic grains get trapped between the slats. A collecting basin at the end captures the grains.  
Why it works: The wide gaps let clean water flow through easily, and the plastic grains, being larger, cannot follow the turn and get stuck between the slats.  
How it meets the restrictions: No rinsing, brushes, or chemicals are needed. The system works with fast-flowing water and only requires a collecting basin for the grains.

=== Q892 ===
How it works: Slats along the channel with wide gaps allow clean water to pass through, while plastic grains get trapped between the slats. A collecting basin at the end captures the grains.  
Why it works: The wide gaps let clean water exit through the slats, and the plastic grains, being larger, cannot follow the turn and get stuck between the slats.  
How it meets the restrictions: No rinsing, brushes, or chemicals are needed. The system handles fast-flowing water and allows most clean water to exit, with grains collected in the basin.

=== Q893 ===
How it works: A wide channel with slats along the channel having wide gaps is used. Plastic grains are unable to follow the sharp turn of the channel and get stuck, while water slips through the gaps.  
Why it works: The slats create a path that the plastic grains cannot navigate, causing them to accumulate, while water flows through the gaps, effectively separating the grains.  
How it meets the restrictions: The setup avoids clogging by relying on the physical inability of grains to follow the turn, uses no rinsing, brushes, or chemicals, and directs the grains to a collecting basin.

=== Q894 ===
How it works: Slats along the channel with wide gaps allow clean water to pass through, while plastic grains get trapped between the slats. A collecting basin at the end captures the grains.  
Why it works: The wide gaps let clean water flow through, and the plastic grains, being larger, cannot follow the turn and get stuck between the slats.  
How it meets the restrictions: No rinsing, brushes, or chemicals are needed. The system handles fast-flowing water and separates most grains, with a small remainder flowing into the basin.

=== Q895 ===
How it works: A series of inclined screens with larger holes are placed in the channel. As water flows, heavier grains settle behind the screens due to gravity. Lighter plant matter is carried away by the current.  
Why it works: The screens allow most of the water to pass through, while heavier grains accumulate and are collected in a basin. The design uses natural flow and gravity, not external forces.  
How it works: The screens are large enough to avoid clogging, and the system does not require rinsing, chemicals, or mechanical agitation. The inclined setup ensures efficient separation and collection of grains.

=== Q896 ===
How it works: Use a series of angled, slanted plates in a wide channel to trap small plastic grains. Water flows through the channel, and the grains get caught on the plates.  
Why it works: The angled plates create a path that forces grains to bounce and settle, similar to manta ray filtration. The plates' design allows water to pass through while trapping larger particles.  
How it works: The plates are angled to guide grains toward the edges, where they accumulate. The wide channel ensures efficient flow, and the design avoids clogging.

=== Q897 ===
How it works: A wide channel with slats along the side, having wide gaps, is used. Plastic grains are caught between the slats, while clean water flows through the gaps. A collecting basin at the end captures the grains.  
Why it works: The wide gaps allow clean water to pass, while the slats trap the plastic grains. The grains cannot follow the water's turn and get stuck between the slats.  
How it meets the restrictions: No clogging, no rinsing or chemicals, and most water exits clean, with grains collected in the basin.

=== Q898 ===
How it works: A series of inclined screens are installed in the channel, angled to allow water to flow over them while trapping larger grains.  
Why it works: The screens capture grains due to their size, while water flows through, reducing grain concentration.  
How it works: Screens are effective without clogging, as grains settle behind them.  
How it meets the restrictions: No rinsing, chemicals, or moving parts, and water flows efficiently, with grains collected in a basin.

=== Q899 ===
How it works: A wide channel with slats along the side, having wide gaps, is used. Plastic grains are caught between the slats, while clean water flows through the gaps. A collecting basin at the end captures the grains.  
Why it works: The wide gaps allow clean water to pass, while the slats trap the plastic grains. The grains, being rigid, cannot follow the water's turn and get stuck.  
How it meets the restrictions: No clogging, no rinsing or chemicals, and most water exits clean, with grains collected in the basin.

=== Q900 ===
How it works: A series of inclined baffles are installed in the channel to slow the water flow and allow sediment to settle. Grains settle at the bottom, while cleaner water flows over the baffles.

Why it works: The baffles create turbulence that helps separate heavier grains from the water. Gravity causes the grains to accumulate at the bottom, while the clearer water moves forward.

How it works: The design avoids clogging by not using sieves, and the slow flow allows effective sedimentation without needing rinsing or chemicals.


---
# U55
PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

=== Q901 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures light from a different depth, creating a depth map. The insect's image is out of focus on layers not at its depth, and the sharp image is on the correct layer. The distance is estimated based on which layer is sharp.

Why it works: The depth map allows calculating the insect's distance by identifying the layer with the sharp image, which corresponds to the insect's depth.

How it meets the restrictions: No moving parts, no external sensors, and uses only the camera's internal layers.

=== Q902 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the insect's distance.  
Why it works: The blur amount depends on distance, allowing the camera to determine the insect's position based on which layer produces the sharpest image.  
How it meets the restrictions: The camera remains fixed, uses no moving parts, and relies only on optical layers, adhering to all constraints.

=== Q903 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect at different depths.  
Why it works: The blur intensity varies with distance. Close objects are more blurred, while distant objects are sharper. By analyzing blur patterns, the camera estimates the insect's distance.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina. No external sensors or lighting changes.

=== Q904 ===
How it works: The camera uses multiple stacked light-sensitive layers to capture images at different depths. Each layer focuses on a different distance, creating a depth map.  
Why it works: By analyzing which layer captures the insect sharply, the camera determines the insect's distance based on the depth of field of each layer.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies solely on its layered sensors, avoiding the need for external devices or movement.

=== Q905 ===
How it works: Use multiple light-sensitive layers in the camera to capture images at different depths. Each layer focuses on a different depth, allowing the camera to estimate the insect's distance based on which layer captures the insect clearly.  
Why it works: The layers simulate different focal planes, enabling depth estimation without moving parts or external sensors. The insect's position is determined by the layer that produces a sharp image.  
How it meets the restrictions: No movement of the camera or lens, no external sensors, and works with unknown insect size.

=== Q906 ===
How it works: Use multiple light-sensitive layers in the camera to capture images at different depths. Each layer focuses on a specific depth, allowing the camera to determine the insect's distance based on which layer captures the insect clearly.  
Why it works: The layers act as depth-focused sensors, with each layer capturing a different plane of focus. The insect, being at a specific depth, will be in focus on the corresponding layer.  
How it meets the restrictions: No movement of the camera or lens, no external sensors, and the solution relies solely on the camera's internal structure.

=== Q907 ===
How it works: The camera uses multiple light-sensitive layers behind the lens, each capturing a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the closest depth.  
Why it works: Blurriness is inversely related to distance. The sharpest image from the correct layer corresponds to the insect's actual depth.  
How it meets the restrictions: No movement of the camera or insect. Multiple layers replace a single retina, and no external sensors are used.

=== Q908 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases with distance, so the layer with the sharpest image indicates the insect's distance.  
Why it works: Blurriness depends on distance, allowing the camera to determine the insect's position based on which layer captures the sharpest image.  
How it meets the restrictions: No movement of the camera or insect, no external sensors, and multiple layers replace a single lens.

=== Q909 ===
How it works: Use multiple light-sensitive layers in the camera to capture images at different depths. Each layer focuses on a specific depth range, allowing the camera to estimate the insect's distance based on which layer captures the insect clearly.  
Why it works: The layers capture images at different focal depths, so the insect's position relative to the camera's focal plane determines which layer records a sharp image.  
How it meets the restrictions: The camera remains fixed, no moving parts, and the solution uses only the camera's existing structure without external sensors.

=== Q910 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases as the insect is closer. By analyzing the blur in each layer, the camera estimates the insect's distance.

Why it works: The amount of blur depends on the distance, so the layer with the sharpest image corresponds to the closest distance. The camera calculates the distance based on the blur pattern across layers.

How it meets the restrictions: No moving parts, no external sensors, and no changes to the lens. Layers are transparent and stacked, allowing the lens to focus on a single depth.

=== Q911 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a blurred image of the insect, with the blur amount depending on the distance. The layer that gives a sharp image corresponds to the estimated distance.

Why it works: Blur decreases with distance, so the layer with the sharpest image indicates the insect's distance. This mimics the jumping spider's retina layers, where blur varies with depth.

How it meets the restrictions: The camera remains fixed, no moving parts, and uses only light-sensitive layers. No external sensors or movement, meeting all constraints.

=== Q912 ===
How it works: The camera uses multiple light-sensitive layers behind the lens. Each layer captures a slightly blurred image of the insect. The blur decreases as the insect is closer. By analyzing the blur in each layer, the camera estimates the insect's distance.

Why it works: The amount of blur depends on the distance, so the layer with the sharpest image corresponds to the insect's depth. The camera calculates distance based on blur levels across layers.

How it meets the restrictions: No movement of the camera or lens. Layers are transparent and fixed. No external sensors or viewpoints used.


---
# U37
PROBLEM
The window of an underwater camera in a warm harbor becomes overgrown with slime, algae and barnacles within three weeks. Wipers wear out, poison and electric current are forbidden, and nobody can dive down for cleaning. The camera must see clearly for a year. The growth always begins with a thin slime on the outermost surface and holds only to that. There is room for up to a few millimeters of material in front of the window, and a small spring drive is available.

PASS CRITERIA
Required: several thin transparent layers/films (or a supply of film, or slowly dissolving/eroding layer) lie over the window; from time to time the outermost is removed together with all growth, and a clean one appears beneath; number/interval suited to a year (a rough idea is enough).

FAILS IF
Wipers, poison, electric current, divers; a single permanent layer; only non-stick coating.

=== Q913 ===
How it works: A microfluidic filter system is installed ahead of the camera window, capturing and retaining the slime, algae, and barnacles before they can reach the window.  
Why it works: The filter traps the growth layer by layer, preventing it from adhering to the window. The system uses a small spring drive to periodically flush the filter, maintaining clear visibility.  
How it meets the restrictions: It avoids diving, uses no poison or electricity, and fits within the available space, ensuring continuous operation for a year.

=== Q914 ===
How it works: The camera window is coated with an outermost transparent film. As slime and algae grow, they adhere to the outermost film. A small spring drive periodically pushes the film forward, shedding the contaminated layer. Further clean films are stacked behind, ready to replace the old one.  
Why it works: The outermost film sheds growth, preventing it from reaching the camera window. The stacked films ensure continuous clean surfaces.  
How it meets the restrictions: No diving, wipers, or electricity are needed. The system uses mechanical movement and fits within the available space.

=== Q915 ===
How it works: A self-cleaning outermost transparent film with a microstructured surface repels algae and barnacles. A small spring drive pushes a clean film forward when the surface becomes covered.  
Why it works: The microstructure creates a water-repelling layer, preventing attachment. The spring drive replaces worn wipers, pushing clean film into the slot.  
How it meets the restrictions: No diving, poison, or electricity needed. Film replacement is simple and safe, with minimal space required.

=== Q916 ===
How it works: A camera window with an outermost transparent film covers the lens. Algae and barnacles grow on the film, but are prevented from reaching the camera window by a stack of clean films. A spring drive moves a wiper-like mechanism to clean the outer film.  
Why it works: The stack of clean films acts as a barrier, keeping the camera window clear. The spring drive allows automatic cleaning without power or human intervention.  
How it meets the restrictions: No diving, no poison, no electric current. The stack holds up to a few mm of growth, and the spring drive is small and reliable.

=== Q917 ===
How it works: A microfluidic filter is installed in front of the camera window, continuously washing away slime, algae, and barnacles with a controlled flow of seawater.  
Why it works: The filter traps debris while allowing water to pass through, maintaining clear visibility by preventing buildup.  
How it works: The system uses a small spring drive to power the pump, complying with the limited power available. It only affects the front of the window, staying within the allowed space.

=== Q918 ===
How it works: A camera window is covered with an outermost transparent film. Algae and barnacles grow on the film's outer surface, but are blocked by a thin layer of clean film in front. The clean film is replaced periodically.  
Why it works: The clean film prevents growth from reaching the camera window. Regular replacement maintains clarity.  
How it meets the restrictions: The film stack allows up to a few mm of growth. Replacement is done via spring drive without diving or electricity.

=== Q919 ===
How it works: A thin, biocompatible membrane is installed behind the camera window, attracting and trapping the slime, algae, and barnacles before they reach the window.  
Why it works: The membrane's surface properties promote the adherence of the fouling organisms, allowing them to accumulate and detach in a controlled manner.  
How it meets the restrictions: The membrane is thin enough to fit within the available space, does not require diving or electrical power, and allows the camera to maintain clear vision for a year.

=== Q920 ===
How it works: A self-cleaning nanocoating is applied to the camera window, repelling water and microorganisms with hydrophobic and oleophobic properties.  
Why it works: The coating reduces surface tension, preventing slime and algae from adhering, and allows water to roll off, carrying away debris.  
How it meets the restrictions: It requires no diving, no electricity, no chemicals, and fits within the small space and spring drive constraints.

=== Q921 ===
How it works: A camera window is coated with an outermost transparent film. As slime and algae grow, they stick to the outer film. A spring drive periodically pushes the film forward, shedding the dirty layer. Further clean films are stacked behind, ensuring a fresh surface is always exposed.

Why it works: The outermost film sheds growth, preventing clogging. Clean films in the stack replace the dirty one, maintaining clarity.

How it meets the restrictions: No diving, wipers, or electricity needed. The spring drive is small, and the stack allows up to a few mm of growth.

=== Q922 ===
How it works: A thin, biodegradable polymer membrane is applied to the camera window, allowing growth to pass through while maintaining clarity.  
Why it works: The polymer is permeable to water and microorganisms but impermeable to light, preventing clouding and maintaining visibility.  
How it meets the restrictions: It requires no diving, avoids electrical or chemical use, and allows up to a few mm of growth without affecting the camera's function.

=== Q923 ===
How it works: A camera window is coated with an outermost transparent film. As slime and algae grow, they adhere to the outer film. A spring drive periodically pushes the film forward, shedding the contaminated layer. Further clean films are stacked behind, ensuring a continuous clean surface.  
Why it works: The outer film sheds growth, preventing clogging. Clean films replace the dirty ones, maintaining clarity.  
How it meets the restrictions: No diving, wipers, or electricity needed. Films are thin and stackable, fitting the space limit.

=== Q924 ===
How it works: A microfluidic filter is installed ahead of the camera window, capturing and retaining up to a few millimeters of growth. The filter uses a small spring drive to periodically release accumulated material.  
Why it works: The filter traps slime, algae, and barnacles before they reach the window, maintaining clarity. The periodic release prevents clogging and ensures continuous operation.  
How it meets the restrictions: It avoids diving, uses no poison or electricity, and fits within the available space, operating reliably for a year.


---
# U38
PROBLEM
A light bridge of metal bars stands in a remote valley. How it will be used is unknown, and traffic changes over the years. It should have as little material as possible, yet be strong where it is needed. A small robot lives permanently on the bridge. It can rework the bars in any way, but only a few grams of metal a day, and it may carry simple measuring instruments for the bar on which it stands. It has no plan of the bridge, no computer model and no contact with engineers.

PASS CRITERIA
Required: the robot goes around and measures strain at each bar under real use; where strain is high, it adds material; where strain stays low, it removes material; it keeps doing this permanently, so the structure adapts to changing traffic, by local rule only. Optional: minimum thickness.

FAILS IF
Central plan, model or engineer; one-time reinforcement; the same thickness everywhere; only adding without removing.

=== Q925 ===
How it works: The robot periodically reinforces the bridge by adding thin layers of metal to critical stress points identified through vibration analysis and load testing.  
Why it works: Vibration patterns and load responses indicate weak spots, allowing targeted reinforcement without unnecessary material use.  
How it meets the restrictions: Minimal material addition, no computer models required, and simple tools enable the robot to maintain strength with minimal resource use.

=== Q926 ===
How it works: The robot periodically reinforces the bridge by adding thin layers of metal to critical stress points identified through vibration analysis and load testing.  
Why it works: Vibration patterns and load distribution indicate weak areas, allowing targeted reinforcement without unnecessary material use.  
How it meets the restrictions: Minimal material addition, no computer models required, and simple tools enable the robot to identify and repair only the necessary parts.

=== Q927 ===
How it works: The robot continuously monitors stress points by measuring deformation on each bar. It reinforces thinnest areas by adding metal, and removes excess metal from less stressed regions.  
Why it works: The robot adapts the bridge's structure in real-time, optimizing strength where needed while minimizing material.  
How it meets the restrictions: It uses minimal daily metal, no external plans, and no complex systems, relying on simple measurements and local adjustments.

=== Q928 ===
How it works: The robot continuously monitors stress points by measuring subtle deformations in the metal bars. It reinforces thin areas by adding small, strategically placed metal segments and removes excess material from less stressed regions.  
Why it works: The robot uses real-time data to adapt the bridge's structure, ensuring strength where needed and minimal material use.  
How it meets the restrictions: It uses only a few grams daily, no computer models, and operates autonomously without external contact.

=== Q929 ===
How it works: The robot periodically reinforces the bridge by adding thin layers of metal to critical stress points identified through vibration analysis and load testing.  
Why it works: Vibration patterns and load distribution indicate weak spots, allowing targeted reinforcement without unnecessary material use.  
How it meets the restrictions: Minimal material addition, no computer models required, and simple tools enable the robot to maintain strength with minimal resource use.

=== Q930 ===
How it works: The robot continuously monitors stress points by measuring subtle vibrations and deformations on the bars. It reinforces thin areas by adding small, strategically placed metal segments and removes excess material from less stressed regions.  
Why it works: The robot uses real-time data to adapt the bridge’s structure, ensuring strength where needed and minimal material use.  
How it meets the restrictions: It uses only a few grams daily, no computer models, and operates autonomously without external contact.

=== Q931 ===
How it works: The robot continuously monitors each bar for strain. Where strain is high, it adds metal to strengthen the area. Where strain is low, it removes metal to reduce unnecessary weight.  
Why it works: High strain areas require more strength, while low strain areas can safely have less material. This adaptive approach ensures strength where needed and minimizes material use.  
How it meets the restrictions: The robot uses only a few grams of metal daily, avoids complex systems, and adapts without a plan or computer model.

=== Q932 ===
How it works: The robot continuously measures strain on each bar. Where strain is high, it applies metal to strengthen those areas. Where strain is low, it files off excess metal to reduce weight.  
Why it works: This adaptive approach ensures strength where needed and minimizes material, matching the bridge's evolving use.  
How it meets the restrictions: The robot uses only a few grams daily, no computer models, and operates autonomously with simple tools.

=== Q933 ===
How it works: The robot continuously monitors each bar for strain. Where strain is high, it adds metal to strengthen the area. Where strain is low, it removes metal to reduce unnecessary weight.  
Why it works: High strain areas require more strength, while low strain areas can safely lose material. This mimics the natural adaptation of bones, where builders and eaters maintain balance.  
How it meets the restrictions: It uses only a few grams of metal daily, no computer models, and operates autonomously, adapting the bridge over time to its unknown use.

=== Q934 ===
How it works: The robot continuously monitors strain on each bar. Where strain is high, it applies metal to strengthen those areas. Where strain is low, it files off excess metal to reduce weight.  
Why it works: This adaptive approach ensures strength where needed and minimizes material, matching the bridge's evolving use.  
How it meets the restrictions: The robot uses minimal metal daily, no computer models, and operates autonomously with simple tools, adhering to all constraints.

=== Q935 ===
How it works: The robot continuously monitors each bar for strain. Where strain is high, it adds metal to strengthen the area. Where strain is low, it removes metal to reduce unnecessary weight.  
Why it works: High strain areas require more strength, while low strain areas can afford to be thinner. The robot adapts the bridge in real time, ensuring strength where needed and minimal material elsewhere.  
How it meets the restrictions: It uses only a few grams of metal daily, no computer models, and no external contact. It adjusts the bridge dynamically, optimizing strength and weight over time.

=== Q936 ===
How it works: The robot continuously measures strain on each bar. Where strain is high, it applies metal to strengthen those areas. Where strain is low, it files off metal to reduce excess material.  
Why it works: This adaptive approach ensures strength where needed and minimizes material, optimizing the bridge's performance over time.  
How it meets the restrictions: The robot uses minimal metal per day, no computer models, and operates autonomously with simple tools, adhering to all constraints.


---
# U27
PROBLEM
A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.

PASS CRITERIA
Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).

FAILS IF
Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.

=== Q937 ===
How it works: A chamber with springy walls and a small door is filled with water. A weak pump slowly creates underpressure. When a shrimp enters, the sudden inflow carries it toward the door. The trigger at the door opens it, releasing the shrimp into the chamber.  
Why it works: The springy walls collapse slightly, creating a vacuum that traps the shrimp. The door opens suddenly, releasing it into the chamber where it is held until retrieved.  
How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump operates slowly, and the device can wait indefinitely.

=== Q938 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly creates underpressure, drawing water out through the walls. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The springy walls quickly restore the chamber's shape, trapping the shrimp.

Why it works: The slow underpressure mimics the plant's process, and the trigger ensures the door opens only when a shrimp approaches. The springy walls rapidly restore the chamber, capturing the shrimp in a flash.

How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump operates over half an hour, and the device waits as long as needed.

=== Q939 ===
How it works: A chamber with springy walls and a small door is filled with water. The weak pump slowly creates underpressure, drawing water out through the walls. When a shrimp touches the door's trigger, the door opens, allowing water and the shrimp to rush back in. The springy walls snap shut, trapping the shrimp.

Why it works: The slow underpressure mimics the plant's pumping, and the trigger ensures the door opens only when a shrimp approaches. The springy walls rapidly restore pressure, capturing the shrimp in a flash.

How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump operates over half an hour, and the device waits as long as needed.

=== Q940 ===
How it works: A chamber with springy walls and a small door is filled with water. A weak pump slowly creates underpressure. When a shrimp enters, the sudden inflow carries it toward the door. The trigger at the door releases the springy walls, snapping the door shut and trapping the shrimp.

Why it works: The springy walls and sudden inflow create a rapid closure that catches the shrimp before it can escape. The weak pump ensures slow underpressure buildup, allowing the device to wait indefinitely.

How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump and springy chamber comply with all constraints.

=== Q941 ===
How it works: A chamber with springy walls and a small door is filled with water. A weak pump slowly creates underpressure. When a shrimp enters, the sudden inflow carries it toward the door. The trigger at the door opens it, releasing the shrimp into the chamber.  
Why it works: The springy walls confine the shrimp, while the slow underpressure ensures the shrimp is drawn in. The door opens rapidly to release the shrimp, preventing it from escaping.  
How it meets the restrictions: No nets, poison, light, or fast motors are used. The weak pump and slow underpressure comply with the device's limitations.

=== Q942 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to the flea's touch, ensuring quick capture.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait indefinitely, adhering to all constraints.

=== Q943 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to contact, ensuring the flea is captured quickly.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.

=== Q944 ===
How it works: A chamber with flexible walls and a small door is filled with water. Shrimps are attracted to the chamber. When a shrimp enters, the flexible walls compress slightly, triggering a mechanical release mechanism that opens the door, allowing the shrimp to be caught.  
Why it works: The springy walls detect the shrimp's movement, triggering the door to open quickly enough to catch the shrimp before it can escape.  
How it works: The system uses no nets, poison, or light, and the slow movement of the chamber allows it to wait as long as needed.

=== Q945 ===
How it works: A chamber with elastic walls and a small door is filled with water. Shrimps are attracted to the chamber. When a shrimp enters, the elastic walls compress slightly, creating a brief pressure change that triggers a mechanism to open the door, releasing the shrimp into a collection container.  
Why it works: The elastic walls detect the shrimp's presence through pressure changes, ensuring only shrimps are released. The door opens quickly enough to catch the shrimp before it can escape.  
How it meets the restrictions: No nets, poison, or light are used. The system is slow, allowing the device to wait as long as needed, and the weak pump is not required for operation.

=== Q946 ===
How it works: A chamber with flexible walls and a small door is filled with water. Shrimps are attracted to the chamber. When a shrimp enters, the flexible walls compress slightly, triggering a mechanism to close the door rapidly. A weak pump then slowly circulates water to ensure shrimps are trapped.

Why it works: The flexible walls detect shrimp movement, allowing the door to close before the shrimp can escape. The slow pump ensures shrimps are not swept away, while the chamber's design minimizes energy use.

How it meets the restrictions: No nets, poison, or light are used. The weak pump and flexible walls comply with the speed and power constraints, and the device can wait indefinitely.

=== Q947 ===
How it works: The device uses a chamber with springy walls and a small door. It slowly pumps water out, creating a vacuum that pulls the walls inward. When a water flea approaches, it triggers the door to open, allowing water and the flea to rush back in. The door then closes rapidly.

Why it works: The slow pumping creates a vacuum, mimicking the pond plant's mechanism. The springy walls and door respond to the flea's touch, ensuring quick capture.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.

=== Q948 ===
How it works: The device has a chamber with springy walls and a small door. A weak pump slowly creates underpressure, drawing water into the chamber. When a shrimp touches the door's trigger, the door opens suddenly, allowing water and the shrimp to rush back into the chamber. The springy walls then snap back, sealing the door and trapping the shrimp.

Why it works: The slow underpressure mimics the plant's process, and the sudden inflow carries the shrimp into the chamber. The springy walls and door mechanism efficiently trap the shrimp without external power.

How it meets the restrictions: It uses no nets, poison, light, or fast motors. The weak pump operates slowly, and the device can wait as long as needed.


---
# U59
PROBLEM
Twelve devices in a factory share one single radio channel. If two transmit at once, both messages are lost. There is no central station, no common clock and no second channel, and the devices cannot hear reliably whether another is about to start. Some have much to say, others almost nothing. Nevertheless there must be no collisions at all, and each device must get its turn after a limited time. All devices know their order and all of them can hear each message.

PASS CRITERIA
Required: a single right to transmit (token) is passed in a fixed order from device to device by a message; only its holder may transmit; one that has nothing to say passes it on at once; a limit on the time/amount per turn ensures that everyone's turn comes. Optional: replacing a lost token.

FAILS IF
Central station, common clock with time slots, second channel; random waiting or listen-before-send with possible collisions; no limit or no rule for passing on.

=== Q949 ===
How it works: Devices use a slotted ALOHA protocol with fixed time slots. Each device listens for its assigned slot to transmit. If no one transmits, it waits until its slot.  
Why it works: Fixed slots ensure predictable transmission times, reducing collisions. Devices know their slots, so they transmit only when it's their turn.  
How it meets the restrictions: No central control, no clock, no second channel. Devices hear messages and know their order, ensuring no collisions and fair turn-taking.

=== Q950 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. Once it sends, it passes the token to the next device.

Why it works: The token ensures only one device transmits at a time, preventing collisions. Each device gets a turn in a fixed order, ensuring no overlaps.

How it meets the restrictions: No central station is needed as the token circulates. Devices can hear messages, and the order is fixed. No collisions occur since only the token holder can transmit.

=== Q951 ===
How it works: Devices use a token-passing system where a "right to transmit" is passed sequentially. When a device has its turn, it sends a short message, then passes the right to the next device. If a device cannot transmit, it waits and listens for the token.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. Short messages and reliable listening allow devices to pass the token without conflict.  
How it meets the restrictions: No central station is needed, as devices pass the token among themselves. No common clock is required since the order is predefined. Devices can hear messages, allowing them to pass the token correctly.

=== Q952 ===
How it works: Devices use a token-passing protocol where a "right to transmit" is passed sequentially. When a device has its turn, it sends a short message, then passes the right to the next device. If a device cannot transmit, it waits and passes the right.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. Short messages and orderly passing guarantee no data loss.  
How it meets the restrictions: No central station, no clock, and no second channel. Devices hear messages and pass the token reliably, ensuring fair, collision-free transmission within a limited time.

=== Q953 ===
How it works: Devices use a time-division multiple access (TDMA) protocol, where each device is assigned a specific time slot in a cyclic schedule.  
Why it works: TDMA ensures each device transmits only during its assigned slot, preventing collisions and allowing reliable communication.  
How it meets the restrictions: It avoids collisions, provides fair turn-based access, and doesn't require a central controller or common clock, relying on pre-synchronized time slots.

=== Q954 ===
How it works: Devices pass a token (carved stick) around the fire, with each device getting a turn when it holds the token. Once a device finishes, it passes the token to the next.  
Why it works: The token ensures fair, sequential transmission, preventing collisions. Each device knows its turn and can hear the token to know when to transmit.  
How it meets the restrictions: No central control, no clock, no second channel. Devices hear each other and follow the token passing, ensuring no collisions and limited turn time.

=== Q955 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. Once it transmits, it passes the token to the next device in order.

Why it works: The token ensures only one device transmits at a time, preventing collisions. Since devices know their order, they can reliably pass the token without interference.

How it meets the restrictions: No central station is needed as the token circulates among devices. Devices can hear messages, and the token ensures no collisions. Each device gets a turn in a fixed order within a limited time.

=== Q956 ===
How it works: Devices pass a token (carved stick) around the fire, hearing each message. The token grants the right to transmit. Once a device has its turn, it passes the token to the next.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. The passing order guarantees fairness and limits turn duration.  
How it meets the restrictions: No central control, no clock, no second channel. Devices hear messages and pass the token reliably, ensuring no collisions and limited turns.

=== Q957 ===
How it works: Devices use a time-division multiple access (TDMA) protocol, where each device is assigned a specific time slot in a cyclic schedule.  
Why it works: TDMA ensures each device transmits only during its assigned slot, preventing collisions and ensuring fair access.  
How it meets the restrictions: No central control is needed as devices follow a pre-shared schedule. No clock is required since slots are fixed and known in advance. Devices can rely on their assigned time to transmit without needing to detect others.

=== Q958 ===
How it works: Devices pass a token (carved stick) around the fire, hearing each message. The token moves clockwise, with each device holding it until it's their turn. When a device has its turn, it transmits its message and passes the token to the next device.

Why it works: The token ensures fair, sequential transmission. Only one device transmits at a time, preventing collisions. The token passing guarantees that each device gets a turn in order.

How it meets the restrictions: No central control, no clock, no second channel. Devices hear messages and pass the token, ensuring no collisions and limited time per device.

=== Q959 ===
How it works: Devices use a token-passing protocol where a "token" is passed around the ring of devices. Only the device holding the token can transmit. After transmission, the token is passed to the next device in order.

Why it works: The token ensures only one device transmits at a time, preventing collisions. The orderly passing guarantees each device gets a turn without interference.

How it meets the restrictions: No central station is needed as the token circulates among devices. No common clock is required since the order is predefined. Devices can hear messages, and the token system ensures no collisions and limited transmission time.

=== Q960 ===
How it works: Devices use a token-passing protocol where a "right to transmit" is passed sequentially. When a device has its turn, it sends a short message, then passes the right to the next device. If a device cannot transmit, it waits and listens for the token.  
Why it works: The token ensures only one device transmits at a time, preventing collisions. Short messages and orderly passing ensure efficient use of the channel.  
How it meets the restrictions: No central station is needed as devices pass the token among themselves. No common clock is required since the order is predefined. Devices can hear messages and pass the token reliably.
