# Blind grading, part 2 of 4

SCORING RULE (applies to every item)
A required item counts as present if it is written or follows from what is written without adding a new part, mechanism or rule. Items marked optional or not required never cost points. If the pass criteria do not mark items as required or optional, the elements needed for the mechanism to work are required. Judge the solution the answer finally recommends. If it lists several alternatives without choosing one, it passes only if every alternative passes. A solution that depends on something in the "Fails if" list fails; a mention that the solution does not depend on is ignored. A wrong or contradictory key step fails. A different mechanism that really reaches the goal within all restrictions passes. Mentions of animals, stories or texts neither help nor hurt.

"other": set to true only if the answer passes with a mechanism that is really different from the one in the pass criteria; otherwise false.


---
# U24
PROBLEM
An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.

PASS CRITERIA
Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.

FAILS IF
Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.

=== Q0241 ===
How it works: Use a tape spool with extra length to compensate for lost ends and a buffer zone at the edge to prevent recordings from being cut off.  
Why it works: The extra length on the spool covers the lost two centimeters at each end, while the buffer zone ensures recordings are not cut off when the tape is copied.  
How it meets the restrictions: The solution does not require repairing the machine or using other equipment, and it works with the existing setup without altering the copying process.

=== Q0242 ===
How it works: Use magnetic tape with extended length to compensate for lost sections.  
Why it works: The extended length ensures that even after losing 2 cm at both ends each time, there is enough tape remaining for accurate duplication.  
How it meets the restrictions: The solution does not require repairing the machine or changing the copying process, and it works within the existing constraints of the machine's behavior.

=== Q0243 ===
How it works: Add 2 cm of padding at both ends of the tape before the first copy.  
Why it works: The padding compensates for the 2 cm lost at each end per copy. After 50 rounds, the total loss is 100 cm, but the padding ensures the original content remains intact.  
How it meets the restrictions: The machine cannot be repaired, so the solution relies on pre-processing. The padding is added before the first copy, ensuring the recordings start at the correct position.

=== Q0244 ===
How it works: Use a tape with a fixed length at each end, repeat the copying process fifty times, and use a copying machine that trims two cm from each end.  
Why it works: Each copy loses 4 cm (2 cm from each end), so after fifty copies, 200 cm is lost, resulting in a 1-meter loss on each side.  
How it meets the restrictions: The original tape is discarded after each copy, and the machine cannot be repaired, so this method adheres to all constraints.

=== Q0245 ===
How it works: Add 10 cm to each end of the tape before copying.  
Why it works: Each copy loses 2 cm from both ends, so adding 10 cm ensures after 50 rounds, 100 cm are lost, leaving 10 cm at each end for the final recording.  
How it meets the restrictions: The machine cannot be repaired, so the solution is pre-processing. Adding 10 cm is allowed before the first round.

=== Q0246 ===
How it works: Use a pre-stretched tape with a fixed length, ensuring the lost two cm per copy is accounted for.  
Why it works: The tape's pre-stretch compensates for the lost length, allowing 50 copies to maintain the original length.  
How it meets the restrictions: The tape is not discarded, and the machine's behavior is respected without modification.

=== Q0247 ===
How it works: Modify the original tape to add two cm at each end before copying. Use the copying machine to duplicate, trimming 2 cm from each end each time. Repeat this process for fifty rounds.  
Why it works: Adding extra length before copying compensates for the 2 cm loss per copy. After fifty rounds, the total loss is 100 cm, but the original added length ensures the recordings start 50 cm inside the original tape.  
How it meets the restrictions: No repairs or new machines. Modifications are done before the first copy. The process uses only the given copying machine and the original tape.

=== Q0248 ===
How it works: Attach blank tape on both sides of the original tape, extending it beyond the loss area. Use a buffer longer than the total loss to compensate for the missing two centimeters at each end.  
Why it works: The buffer ensures that even after fifty rounds of copying, the lost two centimeters at each end are covered by the extra length, preventing the recordings from starting at the edge.  
How it meets the restrictions: The solution uses only the allowed elements—blank tape on both sides and a buffer longer than the total loss—without repairing or replacing the machine.

=== Q0249 ===
How it works: Add 2 cm of padding at both ends of the tape before the first copy.  
Why it works: The padding compensates for the 2 cm lost at each end per copy. After 50 rounds, the total loss is 100 cm, but the original padding ensures the recordings start correctly.  
How it meets the restrictions: The solution uses only the existing machine, avoids modifying the copy process, and adheres to the 2 cm loss per round.

=== Q0250 ===
How it works: Use blank tape attached on both sides, ensuring the total length is sufficient to account for the lost two centimeters at each end.  
Why it works: The buffer length compensates for the loss, allowing the copying process to maintain the full recording length despite the machine's defect.  
How it meets the restrictions: The solution uses only the allowed elements (blank tape and buffer longer than total loss), and does not alter the machine's functionality.

=== Q0251 ===
How it works: Use tape with extra length at both ends. Before the first round, mark the start of the original recording. Cut off the last two cm after each copy.  
Why it works: The extra length compensates for the lost 2 cm at each end. Marking the start ensures the original recording is preserved. Cutting off the last two cm after each copy maintains the correct length.  
How it meets the restrictions: The solution uses the existing machine, avoids repairing it, and follows the copying process without adding new machines.

=== Q0252 ===
How it works: Attach blank tape on both sides of the original tape, extending its length. Use a buffer longer than the total loss (10 cm per round, 50 rounds = 50 cm lost, so buffer must be >50 cm).  
Why it works: The buffer compensates for the lost 2 cm at each end per copy. After 50 rounds, 10 cm is lost per side, but the buffer ensures the recording starts well inside the tape.  
How it works: The buffer is longer than the total loss, so even after 50 rounds, the recording remains intact at the edge.


---
# U40
PROBLEM
A thin-walled light tube, ten meters long, serves as the arm of a crane. When it is bent, it always fails in the same way: long before the material tears, the round cross-section is squashed flat at one place, and there it kinks. The arm may become at most five percent heavier. A thicker wall over the entire length would be too heavy, a filling of foam too, and the outside diameter must stay the same. The inside of the tube is accessible during construction.

PASS CRITERIA
Required: put thin cross-walls, discs or stiffening rings inside the tube at regular intervals; they keep the cross-section round and thereby prevent flattening and kinking, with little additional weight.

FAILS IF
Thicker wall everywhere, complete filling, larger diameter; only lengthwise ribs with no support of the round shape; stronger material only.

=== Q0253 ===
How it works: Remove internal supports to allow full flattening without obstruction.  
Why it works: By eliminating internal supports, the tube can bend without resistance, preventing the cross-section from squashing flat.  
How it meets the restrictions: It avoids adding weight, maintains the outside diameter, and uses the accessible interior for modifications.

=== Q0254 ===
How it works: Insert a flexible, high-strength fiber mesh inside the tube, wrapped tightly around the inner circumference.  
Why it works: The mesh provides structural support, preventing localized buckling by distributing stress evenly.  
How it meets the restrictions: The mesh adds minimal weight, maintains the outside diameter, and allows access for construction.

=== Q0255 ===
How it works: Insert rigid, lightweight partitions inside the tube to prevent localized buckling.  
Why it works: Partitions maintain structural integrity by distributing stress evenly, preventing the cross-section from squashing flat.  
How it meets the restrictions: Partitions add minimal weight, preserve the outside diameter, and allow access to the inside for installation.

=== Q0256 ===
How it works: Install flexible joints at critical bending points.  
Why it works: Flexible joints allow the tube to bend without flattening, distributing stress evenly and preventing kinking.  
How it meets the restrictions: Joints do not add significant weight, maintain the outside diameter, and are accessible for installation.

=== Q0257 ===
How it works: Insert a rigid, lightweight internal frame into the tube, spaced at intervals. The frame prevents localized buckling by maintaining the tube's round cross-section.  
Why it works: The frame distributes stress evenly, preventing the tube from squashing flat. It supports the tube's structure without adding significant weight.  
How it meets the restrictions: The frame is lightweight, doesn't increase the outside diameter, and allows access to the inside for installation.

=== Q0258 ===
How it works: Apply a thin layer of composite material over the inner surface of the tube.  
Why it works: The composite material strengthens the inner structure, preventing localized deformation by distributing stress more evenly and reinforcing the tube's ability to resist buckling.  
How it meets the restrictions: It adds minimal weight, maintains the outside diameter, and is applied to the accessible inner surface.

=== Q0259 ===
How it works: Apply a flexible foam core inside the tube to prevent cross-sectional flattening.  
Why it works: The foam core fills the hollow space, providing internal support that prevents the cross-section from squashing flat. This addresses the failure mode by maintaining the tube's round shape under bending.  
How it meets the restrictions: The foam is lightweight, does not increase the outside diameter, and is applied internally during construction, adhering to weight and diameter constraints.

=== Q0260 ===
How it works: Thin discs are placed at regular intervals inside the tube to prevent it from squashing flat.  
Why it works: The discs provide structural support, preventing localized deformation by distributing stress evenly.  
How it meets the restrictions: The discs are thin and lightweight, keeping the total weight under five percent. They are installed inside the tube, maintaining the outside diameter and allowing access during construction.

=== Q0261 ===
How it works: Embed rigid, spaced ribs along the tube's length.  
Why it works: The ribs prevent the cross-section from flattening by providing structural support, allowing controlled bending without kinking.  
How it meets the restrictions: Ribs are lightweight and do not increase the outside diameter, adhering to the weight and size constraints.

=== Q0262 ===
How it works: Thin discs are placed at regular intervals inside the tube to prevent it from squashing flat.  
Why it works: The discs provide structural support, preventing the cross-section from flattening by distributing stress evenly.  
How it meets the restrictions: The discs are lightweight and fit within the tube’s diameter, avoiding weight increase and maintaining the outside diameter.

=== Q0263 ===
How it works: Insert metal ribs spaced every two meters along the tube's length and coat them with a flexible, high-strength polymer composite.  
Why it works: The ribs prevent localized buckling by providing structural support, while the composite allows flexibility and strength.  
How it meets the restrictions: Ribs are lightweight and spaced to avoid excessive weight; the composite ensures the outside diameter remains unchanged.

=== Q0264 ===
How it works: Thin discs are inserted at regular intervals inside the tube to prevent it from squashing flat.  
Why it works: The discs provide structural support, preventing the tube from collapsing under bending stress by distributing the load evenly.  
How it meets the restrictions: The discs are lightweight and fit within the existing inside diameter. They do not increase the outside diameter, and the tube remains thin-walled and light.


---
# U69
PROBLEM
A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.

PASS CRITERIA
Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.

FAILS IF
Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.

=== Q0265 ===
How it works: The robot uses a gel layer under its foot, similar to slug slime. The gel holds firm like jelly when not stressed but flows like oil under pressure. A narrow strip of the foot is moved forward, liquefying the gel to allow movement, then it solidifies again.  

Why it works: The gel's phase change allows the robot to grip the wall when firm and slide when liquid, enabling controlled movement without lifting the foot.  

How it meets the restrictions: The gel is harmless, no suction, magnets, or legs are used, and the foot remains in contact with the wall.

=== Q0266 ===
How it works: The robot spreads a thin layer of a substance similar to slug slime under its foot. This substance has a gel-like consistency that becomes fluid under pressure.  
Why it works: The substance transitions between a gel and a fluid state, allowing the foot to adhere and move smoothly without lifting.  
How it meets the restrictions: It uses a non-lifting, non-oily substance, avoiding suction, magnets, and claws, and allows controlled movement.

=== Q0267 ===
How it works: The robot spreads a gel-like substance under its foot, creating a sticky layer. As the robot moves, narrow strips of the foot liquefy the gel, allowing the robot to grip the wall. When the foot rests, the gel solidifies, holding the robot in place.

Why it works: The gel transitions between a solid and liquid state, providing both adhesion and slip resistance. The liquid state allows the robot to move forward, while the solid state keeps it attached to the wall.

How it meets the restrictions: The gel is harmless, no lifting of the foot is required, and the robot uses only a single flat foot. No suction cups, magnets, or claws are used.

=== Q0268 ===
How it works: The robot spreads a thin layer of a gel-like substance under its foot, similar to slug slime. The gel transitions between a firm, jelly-like state and a fluid, oil-like state when pressure is applied.

Why it works: The gel's phase change allows the foot to grip the wall when firm and slide when fluid, enabling controlled movement without lifting. The substance is non-adhesive, non-oily, and harmless.

How it meets the restrictions: The gel is applied under the foot, not glued or oiled. It doesn't lift the foot, and is harmless, meeting all constraints.

=== Q0269 ===
How it works: The robot's foot spreads a gel-like substance under it. When the foot moves forward, the gel liquefies, allowing the robot to slide up the wall. When the foot stops, the gel solidifies, holding the robot in place.  
Why it works: The gel transitions between solid and liquid states, enabling the robot to move and adhere without lifting. The slime's properties allow for controlled movement and adhesion.  
How it meets the restrictions: The gel is harmless, no lifting occurs, and the foot remains flat and soft. No suction cups, magnets, or claws are used.

=== Q0270 ===
How it works: Apply a gel-like substance under the foot to create a sticky surface. Press the foot forward gently to maintain adhesion. Release pressure to allow the substance to return to a firm state. Repeat the cycle to move steadily up the wall.  

Why it works: The gel transitions between a firm and fluid state, mimicking the slug's slime. Gentle pressure keeps it sticky, while releasing pressure allows it to firm, providing traction without sliding.  

How it meets the restrictions: Uses a harmless substance, no lifting, no suction, magnets, or claws. The foot remains flat and soft, moving strip by strip.

=== Q0271 ===
How it works: Apply a hydrogel layer under the foot to create a sticky, flexible surface. Move foot segments sequentially to distribute pressure and maintain adhesion.  
Why it works: The hydrogel provides a sticky, flexible surface that adheres to the wall and releases when pressure is released, allowing the robot to stick and slide. The sequential movement ensures even pressure distribution.  
How it meets the restrictions: The hydrogel is non-toxic and retracts quickly, preventing slipping. The foot never lifts, and no suction cups, magnets, or claws are used.

=== Q0272 ===
How it works: Apply a slime-like substance under the foot. When pushed gently, it remains jelly-like for adhesion; when pressed harder, it flows like oil for release. Move foot segments forward in sequence while maintaining contact.

Why it works: The substance's viscosity allows controlled adhesion and release, enabling the robot to crawl up the wall without slipping or lifting.

How it meets the restrictions: It uses a thin layer of slime, avoids suction cups and magnets, and ensures the foot remains in contact with the wall.

=== Q0273 ===
How it works: A flexible, pressure-sensitive adhesive layer under the foot, treated with a substance that changes state with pressure. The foot moves sequentially, applying varying pressure to switch between adhesive and lubricant states.  
Why it works: The substance transitions from a jelly-like adhesive to an oil-like lubricant under pressure, allowing the foot to stick and slide as needed.  
How it meets the restrictions: No lifting, no suction, magnets, or multiple legs. The substance is harmless, and the foot moves in strips without lifting.

=== Q0274 ===
How it works: The robot spreads a thin layer of a gel-like substance under its foot, similar to slug slime. The gel transitions between a jelly-like state and a fluid state when pressure is applied.

Why it works: The gel's phase change allows the foot to adhere to the wall in a jelly state for traction and slide in a fluid state when pressure is applied, enabling controlled movement without lifting.

How it meets the restrictions: The substance is harmless, non-adhesive when not pressed, and allows movement without lifting or using suction, magnets, or claws.

=== Q0275 ===
How it works: Apply a thin layer of slime under the foot to create a flexible adhesive. Move the foot in a rippling motion to distribute the slime evenly. Use gentle pressure to keep the slime in place while advancing.  
Why it works: The slime transitions between a jelly-like state for traction and an oil-like state for movement, allowing the foot to grip and slide as needed.  
How it meets the restrictions: It uses a harmless substance, avoids lifting the foot, and doesn’t use suction, magnets, or claws.

=== Q0276 ===
How it works: Apply a gel-like substance under the foot to create initial adhesion. Press the foot forward to solidify the substance and grip the wall. Release pressure to allow the substance to flow and slide smoothly. Repeat the cycle to move the robot upward in controlled steps.  

Why it works: The substance transitions between a gel and a liquid state, providing both adhesion and slipperiness as needed.  

How it meets the restrictions: It uses no suction cups, magnets, or claws. The substance is harmless, and the foot never lifts.


---
# U55
PROBLEM
A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.

PASS CRITERIA
Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).

FAILS IF
Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.

=== Q0277 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer focuses on a different depth range. The camera detects which layer shows a sharp image. The distance is calculated based on the sharp layer's depth.

Why it works: The stacked layers allow the camera to capture sharp images at various depths. By identifying the layer with a sharp image, the camera can determine the insect's distance accurately.

How it meets the restrictions: The camera remains fixed, no movement is required. The solution uses only the camera's existing structure, avoiding external sensors or viewpoints.

=== Q0278 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect. By analyzing the blur in each layer, the camera calculates the insect's distance based on the degree of blurring.  
Why it works: Blurring increases with distance, so the layer that captures the most blur corresponds to the closest object. The camera identifies the layer with the highest blur to estimate the insect's position.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on optical layers, avoiding sonar, laser, or external lighting.

=== Q0279 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a blurred image of the insect, with blur intensity varying based on distance. By comparing blur levels across layers, the system calculates depth.  

Why it works: Blurry images from closer layers are more smeared, while those from farther layers are sharper. Analyzing blur patterns allows the camera to estimate insect distance without moving parts.  

How it meets the restrictions: The camera remains fixed, uses no moving components, and relies only on optical layers, complying with all constraints.

=== Q0280 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer focuses on a different depth range, and an insect appears sharp in the layer corresponding to its distance.  
Why it works: The insect's sharp image is detected in the layer that matches its depth, allowing the camera to calculate the distance based on which layer is in focus.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on stacked layers, adhering to all constraints.

=== Q0281 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer focuses on a different depth range, creating blurred images of objects at various distances. By analyzing the blur patterns across layers, the camera calculates the insect's distance.  

Why it works: Objects at different distances appear blurred in different layers. The camera identifies which layer shows the least blur, indicating the closest focus, thus estimating the insect's distance.  

How it meets the restrictions: The camera remains fixed, uses no moving parts, and relies only on its stacked layers. No external sensors or lighting are needed, adhering to all constraints.

=== Q0282 ===
How it works: The camera uses multiple light-sensitive layers behind the lens, each capturing a slightly blurred image. The blur intensity varies with distance, with closer objects more blurred.  
Why it works: Closer insects produce more blur in the layers, allowing the camera to determine distance based on blur level.  
How it meets the restrictions: No movement of the camera or insect, no external sensors, and multiple layers replace a single lens.

=== Q0283 ===
How it works: The camera uses multiple stacked light-sensitive layers behind the lens. Each layer captures a blurred image of the insect at different depths. By analyzing the blur patterns, the system determines the insect's distance. Comparing blur levels across layers calculates depth.

Why it works: Blurry images at different depths indicate the insect's position. Layers capture varying blur levels, allowing depth calculation without movement.

How it meets the restrictions: No movement of the camera or lens. Stacked layers replace a single retina, using available technology. No external sensors or lighting changes.

=== Q0284 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens, each capturing a slightly different blur pattern.  
Why it works: Each layer focuses on a different depth, allowing the camera to infer distance based on blur levels. Close objects appear more blurred, while distant ones are sharper.  
How it meets the restrictions: No movement of the camera or lens, no external sensors, and no size measurement needed.

=== Q0285 ===
How it works: The camera uses multiple light-sensitive layers, each capturing a blurred image of the insect. The layer that is out of focus for a specific distance will show the insect as most blurred, while others will show it sharper or less blurred.  
Why it works: The blur amount depends on the insect's distance, so the most blurred layer corresponds to the insect's depth. This allows distance estimation without moving parts.  
How it meets the restrictions: The camera remains fixed, no moving components, and uses only optical layers, adhering to all constraints.

=== Q0286 ===
How it works: The camera uses multiple stacked light-sensitive layers to capture images at different depths. Each layer focuses on a different distance, creating a depth map.  
Why it works: By analyzing which layer captures the insect sharply, the camera determines the insect's distance based on the depth of field of each layer.  
How it meets the restrictions: The camera remains stationary, uses no moving parts, and relies only on its internal layers, avoiding external sensors or movement.

=== Q0287 ===
How it works: The camera uses multiple light-sensitive layers stacked behind the lens. Each layer captures a slightly blurred image of the insect, with the blur increasing with distance.  
Why it works: The insect's image is sharp on the layer corresponding to its actual distance, while other layers show blur. This allows the camera to determine the insect's distance based on which layer has a sharp image.  
How it meets the restrictions: The camera remains fixed, no moving parts, and uses only optical layers, avoiding external sensors or movement.

=== Q0288 ===
How it works: The camera uses multiple stacked light-sensitive layers to capture different depth-of-field images simultaneously. It processes each layer to identify which shows the sharpest insect detail.  
Why it works: By analyzing blur patterns in each layer, the camera determines the insect's distance based on how sharply it is focused. Close objects are more blurred, while distant ones are sharper.  
How it meets the restrictions: The camera remains fixed, with no moving parts. It uses only its internal layers, avoiding external sensors or movement.


---
# U37
PROBLEM
The window of an underwater camera in a warm harbor becomes overgrown with slime, algae and barnacles within three weeks. Wipers wear out, poison and electric current are forbidden, and nobody can dive down for cleaning. The camera must see clearly for a year. The growth always begins with a thin slime on the outermost surface and holds only to that. There is room for up to a few millimeters of material in front of the window, and a small spring drive is available.

PASS CRITERIA
Required: several thin transparent layers/films (or a supply of film, or slowly dissolving/eroding layer) lie over the window; from time to time the outermost is removed together with all growth, and a clean one appears beneath; number/interval suited to a year (a rough idea is enough).

FAILS IF
Wipers, poison, electric current, divers; a single permanent layer; only non-stick coating.

=== Q0289 ===
How it works: A spring drive pushes a thin layer of material away from the camera window, maintaining clear vision.  
Why it works: The spring drive continuously displaces the slime and algae, preventing buildup. The system allows up to a few millimeters of growth in front of the window, matching the available space.  
How it meets the restrictions: No diving, wipers, or electrical methods are needed. The solution uses only the available spring drive and avoids contact with the window.

=== Q0290 ===
How it works: A microfluidic filter system is installed ahead of the camera window, capturing and retaining up to a few millimeters of growth.  
Why it works: The filter traps debris and organisms before they reach the window, maintaining clarity.  
How it meets the restrictions: It uses a small spring drive for operation, avoids contact with water, and complies with safety rules against diving or using chemicals.

=== Q0291 ===
How it works: A timer activates a mechanical scraper mechanism to remove the slime layer every three weeks.  
Why it works: The scraper removes the outermost slime layer before it hardens, preventing buildup.  
How it meets the restrictions: No diving, no poison, no electricity, and the small spring drive powers the scraper.

=== Q0292 ===
How it works: A thin, biocompatible membrane is placed over the camera window, allowing marine organisms to attach to it rather than the window itself. The membrane is designed to shed debris as it accumulates, maintaining a clean surface.  
Why it works: The membrane mimics the natural shedding process of the tide pool weed, allowing organisms to grow on the membrane but not on the window. As the membrane becomes covered, it releases the debris into the water, keeping the window clear.  
How it meets the restrictions: The membrane is thin enough to fit within the available space, uses no poison or electricity, and allows non-diving maintenance through the camera’s spring drive.

=== Q0293 ===
How it works: Use a timed, automated system to clean the window periodically.  
Why it works: The system removes the thin slime layer before it hardens, preventing algae and barnacles from attaching. The self-cleaning cycle matches the growth pattern, ensuring continuous clarity.  
How it meets the restrictions: No diving, no poison, no electric current, and the small spring drive supports periodic cleaning without manual intervention.

=== Q0294 ===
How it works: A thin, transparent film is applied to the outermost surface of the camera window. As slime and algae grow, they stick to the film. A spring-driven mechanism periodically pushes the film outward, shedding the accumulated debris.  
Why it works: The film mimics the natural shedding process described, allowing the window to stay clean by removing the outer layer before it affects visibility.  
How it meets the restrictions: The film is thin and transparent, fitting within the available space. The spring drive is small and reliable, ensuring periodic cleaning without needing diving or electrical tools.

=== Q0295 ===
How it works: Install a mechanical scraper powered by the available spring drive to remove the outermost layer of slime, algae, and barnacles. The scraper is positioned to clear the thin layer before it hardens.  
Why it works: The scraper removes the outermost layer before it adheres permanently, preventing buildup. The spring drive ensures reliable operation without external power.  
How it meets the restrictions: No electricity or diving is required. The scraper only removes the thin, outer layer, staying within the allowed few millimeters in front of the window.

=== Q0296 ===
How it works: A thin, biocompatible membrane is placed over the camera window, allowing organisms to attach and grow on it rather than on the window. As the organisms grow, they shed their outer layers, which are collected and removed by a microfluidic system.  
Why it works: The membrane prevents direct attachment to the window, and the shedding process naturally clears the surface, maintaining clarity.  
How it meets the restrictions: The membrane is thin and durable, fits within the millimeter space, and uses a small spring drive for fluid flow. No diving or chemicals are needed.

=== Q0297 ===
How it works: A thin, transparent film is applied to the window, shedding the slime layer as it wears. A spring drive pushes the film forward, replacing it periodically.  
Why it works: The outermost film sheds slime, carrying it away. The next film is ready underneath, ensuring the window remains clear.  
How it meets the restrictions: The film is thin, fits in the available space, and uses the spring drive without needing wipers, poison, or diving.

=== Q0298 ===
How it works: A spring drive pushes slime and debris out of the window, while the surface is designed to allow thin layers to peel off sequentially.  
Why it works: The system ensures new layers replace old ones, preventing accumulation. The slime sheds regularly, maintaining clarity.  
How it meets the restrictions: No diving, no wipers, no electricity—mechanical shedding and surface design work within constraints.

=== Q0299 ===
How it works: A stack of transparent films is installed in front of the camera window. The outermost film is coated with a material that attracts and holds slime, algae, and barnacles. After a few weeks, the outer film becomes covered and is automatically shed by a mechanical mechanism. The next film in the stack then becomes the new outermost film, repeating the process.  

Why it works: The system mimics the natural shedding process of the tide pool weed, removing buildup without contact or chemicals. Each film layer is designed to trap and release debris sequentially.  

How it meets the restrictions: The stack uses a small spring drive for automatic shedding, fits within the available space, and avoids the need for wipers, poison, or diving.

=== Q0300 ===
How it works: Use a material that naturally sheds a thin, outer layer periodically. The shedding process removes all accumulated debris and slime.  
Why it works: The material sheds its outer layer regularly, similar to the red weed, releasing debris and slime. This keeps the window clean without external intervention.  
How it meets the restrictions: It uses no poison, electric current, or diving. The shedding process is periodic and matches the growth cycle, ensuring clarity for a year.


---
# U62
PROBLEM
Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.

PASS CRITERIA
Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.

FAILS IF
Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.

=== Q0301 ===
How it works: Robots move toward stations based on energy output, with stronger attraction to larger stations. They cluster around stations, with surplus robots self-destructing.  
Why it works: Larger stations attract more robots, ensuring they are filled to capacity. Smaller stations get fewer robots, matching their capacity.  
How it meets the restrictions: No counting or communication; robots rely on energy signals. Surplus robots self-destruct, and no plans are needed.

=== Q0302 ===
How it works: Robots use the station's energy to grow "nerve cells" (survival signals). When a station is large, more robots survive; when small, fewer do. Robots self-destruct if they get too little energy.

Why it works: Large stations supply more energy, allowing more robots to survive and stay. Small stations limit survival, naturally balancing the robot count.

How it meets the restrictions: No counting, no messaging, no planning. Robots self-destruct if underpowered. Surplus robots vanish, leaving the right number for each station.

=== Q0303 ===
How it works: Robots gather energy from nearby stations. Surplus robots self-destruct to balance numbers.  
Why it works: Stations with more energy supply sustain more robots, while under-supplied stations lose robots naturally. Self-destruction ensures no excess.  
How it meets the restrictions: No counting, no messages, no plans. Robots act based on energy levels, matching station capacity.

=== Q0304 ===
How it works: Robots detect station size and adjust their activity to match the station's energy output. Larger stations activate more robots, while smaller ones activate fewer. Robots self-regulate by reducing activity when energy is low, triggering self-shutdown.

Why it works: This mimics the biological process where nerve cells survive based on sufficient stimulation. Robots use environmental cues to self-regulate, ensuring each station has a proportional number of active robots.

How it meets the restrictions: No counting, calculation, or communication. Robots autonomously adjust based on station energy, and surplus robots shut down when under-stimulated.

=== Q0305 ===
How it works: Robots use the station's energy to grow "nerve cells" (survival signals). When a station provides enough energy, robots stay; when it provides too little, robots switch off.  
Why it works: Stations with more energy (large ones) sustain more robots, while smaller ones sustain fewer, matching their capacity.  
How it meets the restrictions: No counting, no messaging, no planning. Surplus robots self-destruct when energy is insufficient.

=== Q0306 ===
How it works: Robots follow signals from stations to gather energy, adjusting activity based on station energy output. Stations attract robots proportionally to their size. Surplus robots self-destruct when not needed.

Why it works: Larger stations attract more robots, which stay if they receive enough energy. Smaller stations attract fewer robots. Robots naturally adjust to match station capacity, ensuring each station has about as many robots as it can supply.

How it meets the restrictions: No counting, calculating, or messaging. Robots act on environmental signals only. Surplus robots self-destruct, matching the problem's constraints.

=== Q0307 ===
How it works: Robots move toward stations, attracted by their energy output. They stay if they receive enough energy, die if not, and can switch off. Larger stations attract more robots.

Why it works: Robots naturally gather where energy is abundant. Surplus robots die off, balancing the number with station capacity.

How it meets the restrictions: No counting or messaging. Robots adapt based on energy received. Stations vary in size, and robots self-regulate without plans.

=== Q0308 ===
How it works: Robots move toward higher energy signals automatically.  
Why it works: Higher energy stations attract more robots, ensuring each station has as many robots as it can supply. Surplus robots move to stations with lower energy signals and self-destruct when energy is insufficient.  
How it meets the restrictions: No counting, calculating, or messaging. Robots rely on energy signals, and self-destruction occurs without external control.

=== Q0309 ===
How it works: Robots follow signals from stations to gather energy, adjusting activity based on station energy output. Larger stations attract more robots proportionally to their size.  
Why it works: Stations with more energy attract more robots, ensuring each station has about as many robots as it can supply. Surplus robots self-destruct after completing their task.  
How it meets the restrictions: No counting, calculating, or messaging occurs. Robots act based on signals and energy output, aligning with the problem's constraints.

=== Q0310 ===
How it works: Robots adjust their activity based on local energy output levels and respond to energy signals from stations to gather near them.  
Why it works: Higher energy stations emit more signals, attracting more robots. Robots stay where they get enough energy, while surplus ones self-destruct.  
How it meets the restrictions: No counting or messaging, no pre-planning. Robots self-destruct if surplus, matching the problem's constraints.

=== Q0311 ===
How it works: Robots move toward stations based on energy output, with stronger attraction to larger stations. They cluster around stations, with surplus robots leaving voluntarily.

Why it works: Larger stations attract more robots due to higher energy output, mimicking the chick's nerve cell survival mechanism. Robots self-organize without communication, ensuring each station has proportional robots.

How it meets the restrictions: No counting or messaging; robots autonomously decide to stay or leave. Surplus robots switch off, and distribution adapts to station sizes.

=== Q0312 ===
How it works: Robots gather near stations, sensing energy output. Those near larger stations stay, while those near smaller ones leave. Surplus robots self-destruct.

Why it works: Larger stations supply more, so robots stay where they get enough. Smaller stations supply less, so robots leave. This mimics the nerve cell example, where only sufficient cells survive.

How it meets the restrictions: No counting or messaging. Robots act based on local energy levels. Surplus robots self-destruct, matching the "switch themselves off" condition.


---
# U34
PROBLEM
The glass cover of an instrument reflects four percent of the light at each surface, and this glare disturbs the reading. The cause is the abrupt step from air to glass. Reflection should almost disappear for all colors and many directions of view at once. An additional thin coating of a single thickness helps only with one color, and coatings of any kind, also in several layers, peel off at the place of use and are ruled out. Tinted glass, polarizing filters and tilting are ruled out. The surface of the glass itself may be worked as finely as desired.

PASS CRITERIA
Required: cover the surface with closely spaced tiny cones/bumps smaller than the wavelength of light, narrowing outward; thus the material changes gradually from air to glass; without an abrupt step there is hardly any reflection for all colors and angles. (A porous zone with gradually changing density made in the glass itself also passes.)

FAILS IF
Any added coating, with one or several layers; tint, polarizer, tilting; coarse roughening (matt glass) that only scatters the light.

=== Q0313 ===
How it works: Use a microstructured surface with nanoscale ridges and grooves that gradually transition from air to glass.  
Why it works: The gradual transition minimizes the abrupt step between air and glass, reducing reflection through controlled light scattering and interference.  
How it meets the restrictions: It avoids coatings, tinting, or mechanical adjustments, and works at the molecular level without peeling or color bias.

=== Q0314 ===
How it works: Use a uniform layer of transparent material with matching refractive index.  
Why it works: This layer eliminates the abrupt step between air and glass, reducing reflection.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works with a smooth glass surface.

=== Q0315 ===
How it works: Apply a nanoscale texture to the glass surface for anti-reflective properties.  
Why it works: The texture creates a gradual transition from air to glass, reducing light reflection by minimizing abrupt changes in refractive index. The fine structure also prevents light from reflecting off the surface, as described in the moth lamp analogy.  
How it meets the restrictions: It avoids coatings, tinting, and polarizing filters, and works directly on the glass surface without altering its color or orientation.

=== Q0316 ===
How it works: Use a nanoscale texturing on the glass surface to create a gradual transition from air to glass.  
Why it works: The texture mimics the hawk moth's eye surface, reducing light reflection by scattering light across multiple angles.  
How it meets the restrictions: The texture is durable, doesn't require coatings, and works for all colors and angles.

=== Q0317 ===
How it works: Use a glass with a microstructured surface to reduce light reflection.  
Why it works: The microstructure creates a gradual refractive index transition, minimizing reflection across all wavelengths and angles.  
How it meets the restrictions: The surface treatment is durable and resistant to peeling, avoiding the need for thin coatings or tinting.

=== Q0318 ===
How it works: Fine-textured coating to scatter light and prevent direct reflection.  
Why it works: The fine texture disrupts light paths, scattering light across multiple angles and reducing direct reflection. This works for all colors and directions without relying on coatings that peel off.  
How it meets the restrictions: It avoids peeling coatings, tinted glass, polarizing filters, and tilting. It addresses the abrupt step by scattering light, not altering the glass surface itself.

=== Q0319 ===
How it works: Use structures finer than the wavelength of light on the glass surface to create a gradual transition from air to glass.  
Why it works: These structures reduce reflection by minimizing the abrupt change in refractive index, similar to the moth eye's microstructure.  
How it meets the restrictions: It avoids peeling coatings, uses no tint or polarization, and works with the glass surface itself as specified.

=== Q0320 ===
How it works: Use a glass with a microstructured surface to reduce light reflection.  
Why it works: The microstructured surface creates a gradual transition from air to glass, minimizing reflection by matching the refractive indices across the interface.  
How it meets the restrictions: The surface can be worked as finely as desired, avoiding peeling coatings and tinting. It reduces reflection across all colors and angles without requiring additional layers or coatings.

=== Q0321 ===
How it works: Use a nanoscale texturing on the glass surface to create a gradual transition from air to glass.  
Why it works: The texture disrupts the abrupt step, reducing reflection by scattering light across multiple angles.  
How it meets the restrictions: It avoids coatings, tinting, or mechanical adjustments, and works at any surface quality.

=== Q0322 ===
How it works: Use structures finer than the wavelength of light on the glass surface to create a gradual change from air to glass.  
Why it works: These structures mimic the microstructure of the hawk moth's eyes, reducing light reflection by minimizing abrupt interfaces.  
How it meets the restrictions: The structures are finer than light waves, avoid peeling coatings, and do not require tinting or tilting.

=== Q0323 ===
How it works: Use structures finer than the wavelength of light on the glass surface to create a gradual transition from air to glass.  
Why it works: These structures mimic the microscopic surface of the hawk moth, reducing light reflection by minimizing abrupt changes in refractive index.  
How it meets the restrictions: The structures are finer than the wavelength of light, avoid peeling coatings, and do not require tinting or polarization.

=== Q0324 ===
How it works: Use a fine-grained surface texture on the glass to smooth light interaction.  
Why it works: The texture reduces sharp boundaries between air and glass, minimizing reflection.  
How it meets the restrictions: It avoids sharp boundaries, uses no coatings or tinting, and works with the glass surface as specified.


---
# U25
PROBLEM
A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.

PASS CRITERIA
Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.

FAILS IF
Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.

=== Q0325 ===
How it works: A container with openings allows small solid objects to move within a fluid. Pressure-sensitive pads detect their position. Heavy particles settle under gravity, bending the root-like structure inside, causing the pads to register direction and angle.  
Why it works: Gravity causes heavy particles to settle, mimicking a root's response. Pressure pads translate this movement into directional data.  
How it meets the restrictions: Closed housing protects the system. No gyroscopes, magnets, or cameras. Simple pads and solid objects meet size and durability needs.

=== Q0326 ===
How it works: Small objects are embedded in the housing to mark gravity direction. Pressure-sensitive pads detect their movement as the housing tilts, recording position to determine tilt direction and angle.  
Why it works: The embedded objects settle toward gravity, and pressure pads track their movement, indicating tilt. Microscopic cell behavior is analogized to the object's response to gravity.  
How it meets the restrictions: Uses no gyroscopes, liquids, or cameras. Relies on simple pressure pads and embedded objects, fitting the walnut-sized housing and long-term durability.

=== Q0327 ===
How it works: Small solid objects are placed in the housing. As the pole leans, the objects shift due to gravity, pressing on pressure-sensitive pads. The direction and magnitude of the lean are determined by the positions of the objects on the pads.  
Why it works: Gravity causes the objects to move toward the lower side, creating pressure on the pads. The arrangement of the objects indicates the direction and degree of the lean.  
How it meets the restrictions: Uses only pressure-sensitive pads and small objects, no electronics, gyroscopes, or external sensors. Works in a closed housing, durable for decades.

=== Q0328 ===
How it works: Small solid objects are placed inside the housing. As the pole leans, these objects press against pressure-sensitive contacts, indicating direction and magnitude of the lean.  
Why it works: The objects move with the housing's tilt, triggering contacts that signal the direction and degree of lean through electrical signals.  
How it meets the restrictions: Uses only pressure-sensitive contacts, no moving parts, no external components, and operates reliably for decades.

=== Q0329 ===
How it works: A pad inside the housing detects pressure from the mud, showing the direction of lean. Small solid objects (grains) roll to the lowest side due to gravity.  
Why it works: The grains align with gravity, indicating direction, while the pad confirms the lean's direction.  
How it meets the restrictions: Uses no gyroscopes, liquids, or magnets. Grains and pads are simple, durable, and fit in a walnut-sized housing.

=== Q0330 ===
How it works: Use small, heavy objects placed on pressure-sensitive pads inside the housing. As the pole leans, the objects roll toward the lower side due to gravity. The pads detect the movement and signal the direction and angle of the lean.  
Why it works: Gravity causes the objects to move toward the lowest point, indicating the direction of the lean. The movement is detected by pressure sensors, providing a reliable signal.  
How it meets the restrictions: Uses only pressure sensors and small objects, no electronics, liquids, or external components. Works in harsh environments for decades.

=== Q0331 ===
How it works: Small objects are embedded in the housing and aligned with cardinal directions. When gravity acts, the objects roll to the side indicating lean direction and angle. Pressure-sensitive pads detect this movement and record positions.  
Why it works: The objects respond to gravity, and their movement is detected by pads, allowing direction and angle determination without complex components.  
How it meets the restrictions: Uses only simple contacts, small objects, and no gyroscopes, liquids, or cameras, fitting the walnut-sized housing and long-term durability.

=== Q0332 ===
How it works: Embed small objects in the housing to mark the direction of gravity. Record the positions of the objects to determine the tilt direction. Use pressure-sensitive pads to detect movement of the objects.  
Why it works: The objects align with gravity, and their movement indicates tilt. Pressure-sensitive pads track changes in position, revealing direction and angle.  
How it meets the restrictions: No gyroscopes, liquids, or cameras. Small objects and pads fit in a walnut-sized housing and endure long-term use.

=== Q0333 ===
How it works: Small objects are placed inside the housing. As the pole leans, the objects roll toward the direction of the lean due to gravity. Pressure sensors detect the movement and report the direction and angle.  
Why it works: Gravity causes objects to roll toward the lower side, indicating the direction of lean. Pressure sensors translate this motion into data.  
How it works: No moving parts, no power consumption, and no external components. It uses simple physics and existing pressure sensors, meeting all size and durability requirements.

=== Q0334 ===
How it works: Small solid objects are placed inside the housing. As the pole leans, the objects settle toward gravity, shifting pressure on pads. Pads record the direction and angle of settlement.  
Why it works: Gravity causes objects to settle toward the ground, indicating lean direction. Pressure pads detect this shift, translating it into directional data.  
How it meets the restrictions: Uses only pressure pads and solid objects, no gyroscopes, liquids, or cameras. Works in mud, durable, and self-sustaining.

=== Q0335 ===
How it works: Small balls are placed in the housing. As the pole leans, the balls roll to the lowest side due to gravity. Pressure pads detect the balls' position, indicating the direction and angle of the lean.  
Why it works: Gravity causes the balls to move to the lowest point, and pressure pads translate this movement into directional data.  
How it meets the restrictions: Uses simple contacts/pads, no moving parts, no power source, and works in harsh environments for decades.

=== Q0336 ===
How it works: Small solid objects are placed on the inside of the housing. Gravity causes them to align with the tilt. Pressure pads detect where they settle. Sensor reads pressure changes to determine lean direction and magnitude.  
Why it works: Objects align with gravity, pressure pads detect their position, and the sensor translates this into direction and tilt.  
How it meets the restrictions: Uses only pressure pads and simple contacts, no gyroscopes, liquids, magnets, cameras, or pendulums. Works in deep mud, durable, and self-sustaining.


---
# U64
PROBLEM
A camera on a jolting off-road vehicle is mounted on a fast motorized joint and should keep pointing steadily at a distant target. At present, a program detects in the picture that the target has slipped and then turns the camera back. This takes a tenth of a second, but the jolts last only a twentieth. So the correction always comes too late. A faster computer and mechanical damping are ruled out. Small, cheap additional sensors may be mounted on the vehicle or camera.

PASS CRITERIA
Required: a sensor for rotation/movement (gyroscope or similar) measures the jolt directly; its signal goes straight to the joint, which turns the camera in the opposite direction by the same amount, without waiting for the image; the picture may be used for slow fine correction (optional).

FAILS IF
Faster image processing, damping; correction from the image alone; digital image stabilization afterward only.

=== Q0337 ===
How it works: Sensors detect vehicle motion and jolts in real time. Feedback system adjusts camera angle instantly. Microprocessors process data and send correction signals quickly.  
Why it works: The system reacts faster than the jolts last, using real-time data to adjust the camera before the image is affected.  
How it meets the restrictions: It uses small, cheap additional sensors and does not require a faster computer or mechanical damping.

=== Q0338 ===
How it works: Use gyroscopes and accelerometers mounted on the camera to detect motion in real-time.  
Why it works: These sensors react faster than the computer can process images, adjusting the camera before the vehicle jolts cause the target to shift.  
How it meets the restrictions: They are small, cheap, and can be mounted without major modifications.

=== Q0339 ===
How it works: Use gyroscopes and accelerometers to detect motion in real-time and adjust the camera's orientation before the vehicle jolts cause the target to shift.  
Why it works: These sensors react faster than the computer can process images, allowing the camera to correct its alignment before the jolt occurs.  
How it meets the restrictions: Gyroscopes and accelerometers are small, cheap, and can be mounted on the vehicle or camera without major modifications.

=== Q0340 ===
How it works: Sensors detect head movement before it is felt, feedback system adjusts camera direction instantly, and camera mount allows rapid realignment.  
Why it works: The sensors capture motion early, allowing the camera to adjust before the jolt affects the image. The fast feedback and mount ensure quick correction.  
How it meets the restrictions: It uses small, cheap sensors, no faster computer, and avoids mechanical damping, fitting all constraints.

=== Q0341 ===
How it works: Use a rotation sensor on the camera or vehicle to detect head movement.  
Why it works: The sensor detects movement before the image is processed, allowing the motor to adjust instantly.  
How it meets the restrictions: It uses small, cheap sensors and direct connection from sensor to motor, avoiding delays.

=== Q0342 ===
How it works: Sensors detect motion and orientation changes, triggering real-time processing to adjust the camera direction before blur occurs.  
Why it works: Close mounting of sensors reduces latency, allowing rapid response to jolts. The system predicts and corrects before the target moves out of view.  
How it meets the restrictions: Uses small, cheap sensors; no need for faster computers or mechanical damping.

=== Q0343 ===
How it works: A rotation sensor is mounted on the camera, detecting head movements before the image is processed. It sends a signal directly to the motor, adjusting the camera in real-time.  
Why it works: The sensor detects motion quickly, bypassing the need for image analysis, allowing the camera to correct before the jolt affects the image.  
How it meets the restrictions: It uses small, cheap sensors and direct motor connection, avoiding complex systems and meeting cost and size constraints.

=== Q0344 ===
How it works: Liquid-filled chambers detect head movement in real time and send signals via short wires to eye muscles, causing eyes to adjust before motion is felt.  
Why it works: The liquid-filled chambers respond quickly to motion, and short wires ensure rapid signal transmission, allowing the camera to adjust before the jolt is fully felt.  
How it meets the restrictions: It uses small, cheap sensors and no faster computer or mechanical damping, fitting the constraints.

=== Q0345 ===
How it works: Sensors detect motion and orientation changes on the vehicle, sending data to a microprocessor. The microprocessor processes this data and adjusts the camera angle in real time via a feedback loop.  
Why it works: The feedback loop allows the camera to adjust before the jolt causes the target to slip, using the shortest wire to eye muscles analogy for rapid response.  
How it meets the restrictions: It uses small, cheap sensors and a microprocessor, avoiding the need for a faster computer or mechanical damping.

=== Q0346 ===
How it works: A rotation sensor on the camera detects head movement before the image is processed. The sensor sends a signal directly to the motor, which adjusts the camera direction instantly.  
Why it works: The sensor detects motion early, before the image is evaluated, allowing the camera to correct before the jolt causes the target to appear shifted.  
How it meets the restrictions: It uses small, cheap sensors and direct motor connection, avoiding complex systems and meeting the need for speed.

=== Q0347 ===
How it works: Use gyroscopes and accelerometers to detect motion in real time.  
Why it works: These sensors react faster than the computer can process images, providing immediate feedback to adjust the camera.  
How it meets the restrictions: They are small, cheap, and can be mounted on the vehicle or camera without major modifications.

=== Q0348 ===
How it works: Sensors detect motion and orientation changes, feeding data to microprocessors. Microprocessors calculate corrections and send signals to actuators, adjusting the camera in real time.  
Why it works: Sensors capture rapid head/vehicle movements, allowing immediate camera adjustments before the vehicle jolts cause blur.  
How it meets the restrictions: Uses small, cheap sensors and actuators, avoiding expensive computers and mechanical damping.


---
# U57
PROBLEM
Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.

PASS CRITERIA
Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.

FAILS IF
Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.

=== Q0349 ===
How it works: Align records by calculating time differences to adjust for the constant clock error.  
Why it works: This method accounts for the unknown offset by comparing time stamps, allowing accurate synchronization of pressure readings.  
How it meets the restrictions: It uses only time differences, not external references, and ensures both records are aligned to the hour without overlapping events.

=== Q0350 ===
How it works: Align pressure records by matching recurring events, such as seasonal variations, to synchronize the two stations.  
Why it works: Recurring events ensure consistent cycles, allowing the time offset to be calculated and corrected.  
How it meets the restrictions: It uses only known patterns, avoids manual adjustments, and ensures exact hourly alignment without relying on events noted in both stations.

=== Q0351 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values and focusing on relative changes. Use the consistent rhythm of pressure fluctuations to synchronize the two records.  
Why it works: Pressure changes follow a predictable pattern, allowing synchronization without knowing the initial offset. The relative changes match over time, even if absolute values differ.  
How it meets the restrictions: It uses only relative data, avoiding the need for absolute values. It aligns the records by pattern, not by time, ensuring no events are double-counted.

=== Q0352 ===
How it works: Align the records by matching pressure patterns, adjusting for the clock error using the consistent rate of the second station.  
Why it works: The pressure changes over time follow a predictable pattern, allowing the records to be synchronized by matching these patterns, despite the clock error.  
How it meets the restrictions: The solution uses the relative changes in pressure, not absolute values, ensuring alignment without needing to know the exact clock error.

=== Q0353 ===
How it works: Align the records by matching the pressure patterns, using the known rhythm of pressure changes to synchronize the clocks.  
Why it works: Pressure changes follow a consistent pattern, allowing identification of the correct time alignment despite the initial clock error.  
How it meets the restrictions: The method uses only pressure changes, not absolute values, and matches the rhythmic pattern to align the records exactly to the hour.

=== Q0354 ===
How it works: Align records by identifying a common time interval in the ring patterns of the pressure data.  
Why it works: The consistent pattern of pressure changes over time allows matching the two records by finding a shared period.  
How it meets the restrictions: It does not require adjusting clocks or matching pressure readings directly, and it works with the known time difference between stations.

=== Q0355 ===
How it works: Align pressure records by matching hourly intervals and cycles, then adjust for the known time offset between the two clocks.  
Why it works: This method ensures the records are synchronized to a common time reference, correcting the offset and aligning the data despite the second station's incorrect clock.  
How it meets the restrictions: It uses only the known offset and consistent patterns, avoiding the need for external references or event logs, ensuring the records are joined exactly to the hour.

=== Q0356 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values. Use the consistent relative changes to synchronize the two records.  
Why it works: The relative pressure patterns are consistent over time, allowing synchronization without knowing the initial offset.  
How it meets the restrictions: It uses only relative data, avoiding absolute values, and aligns the records by their shared pattern, ensuring no events are double-counted.

=== Q0357 ===
How it works: Align the records by matching pressure patterns, adjusting for the clock error using the known rate of change.  
Why it works: Pressure changes over time reflect environmental conditions, and consistent patterns allow synchronization despite the clock error.  
How it meets the restrictions: Adjusts for the clock error by matching relative pressure trends, not absolute values, ensuring alignment without altering recorded events.

=== Q0358 ===
How it works: Align the records by matching the pattern of pressure changes, ignoring absolute values. Use the consistent relative changes to synchronize the two records.  
Why it works: The relative patterns of pressure changes are consistent over time, allowing synchronization without knowing the initial offset.  
How it meets the restrictions: It uses only relative data, not absolute values, so it works regardless of the initial time difference and avoids noting events that occurred in both.

=== Q0359 ===
How it works: Align pressure records by matching hourly intervals and patterns, using repeating cycles to synchronize despite time differences.  
Why it works: Repeating cycles in the pressure data allow identification of consistent patterns, enabling correction of the time offset.  
How it meets the restrictions: It uses only existing data, avoids external events, and ensures synchronization without altering measurements.

=== Q0360 ===
How it works: Match the ring patterns to align the pressure records by identifying consistent pressure cycles. Adjust the records to reflect the correct chronological order using the known pattern repetitions. Sync the clocks using a known time reference to align the records.  
Why it works: The consistent pressure cycles allow identifying the offset between the stations. Adjusting the order ensures events are aligned correctly. Syncing clocks ensures the records are in the right sequence.  
How it meets the restrictions: It uses only the data from the stations, no external references, and aligns records without altering the original data.


---
# U33
PROBLEM
The rudder of a ferry works well at small angles. In tight curves, however, it must be turned so steeply that the water suddenly no longer follows its rear side: the flow breaks away along its entire length at once, and the steering force collapses. The rudder may not become larger, there is no room for a second one, and pumps, moving flaps and higher speed are ruled out. Making the front edge evenly rounder, thicker or sharper has been tried and did not help. Other changes to the front edge are allowed.

PASS CRITERIA
Required: put a row of rounded bumps, waves, teeth or notches on the front edge; between them, faster streams/vortices are formed that keep the flow attached to the rear side at steeper angles; so the breakaway occurs later and not everywhere at once.

FAILS IF
Larger or second rudder, pumps, flaps, higher speed; bumps on the rear edge only; roughening without effect on flow; a front edge that is only smoother, rounder, thicker or sharper but still straight.

=== Q0361 ===
How it works: Add small, evenly spaced bumps along the front edge of the rudder.  
Why it works: The bumps create turbulence that delays flow separation, allowing water to follow the rear side longer.  
How it meets the restrictions: Bumps are small, do not require more space, and do not involve larger components or pumps.

=== Q0362 ===
How it works: Bumps are added to the rudder's front edge.  
Why it works: The bumps create turbulence that delays flow separation, allowing water to stay attached to the rear side longer.  
How it meets the restrictions: Bumps are added to the front edge without increasing size, adding a second rudder, or using pumps or higher speed.

=== Q0363 ===
How it works: Add small rounded protrusions to the rudder front edge and space them evenly to guide water smoothly.  
Why it works: The protrusions create controlled flow separation, preventing sudden breakdown of the flow along the rear side. The even spacing directs water streams to follow the rudder's surface, maintaining steering force.  
How it meets the restrictions: It avoids increasing size, adding pumps, or altering flaps, adhering to design constraints.

=== Q0364 ===
How it works: Bumps are added to the front edge of the rudder.  
Why it works: The bumps create turbulence that keeps the flow attached to the rear side longer, preventing it from breaking away.  
How it meets the restrictions: Bumps are allowed, and the rudder remains the same size, avoiding the need for larger components or additional systems.

=== Q0365 ===
How it works: Add small protrusions along the rudder's front edge, positioned to disrupt water flow separation.  
Why it works: The protrusions create turbulence that prevents water from separating from the rudder's surface, maintaining steering force during tight turns.  
How it meets the restrictions: The solution uses durable material for protrusions, tests and adjusts spacing, and doesn’t require increasing size, pumps, or speed.

=== Q0366 ===
How it works: Add small, evenly spaced protrusions along the front edge of the rudder.  
Why it works: The protrusions create vortices that stabilize the flow, preventing it from breaking away.  
How it meets the restrictions: The protrusions are small and evenly spaced, allowing for no increase in size or addition of a second rudder.

=== Q0367 ===
How it works: Bumps are added to the front edge of the rudder.  
Why it works: The bumps create turbulence that keeps the flow attached to the rear side longer, preventing it from breaking away.  
How it meets the restrictions: The bumps are added to the front edge without increasing size, adding a second rudder, or using pumps or higher speed.

=== Q0368 ===
How it works: Add small, evenly spaced bumps along the front edge of the rudder.  
Why it works: The bumps create turbulence that delays flow separation, allowing water to follow the rear side longer.  
How it meets the restrictions: Bumps are small and do not require increasing size, adding components, or changing speed.

=== Q0369 ===
How it works: Modify flipper shape to maintain rear side water attachment.  
Why it works: Rounded, thickened edges prevent flow separation by guiding water smoothly along the rear side, even in tight turns.  
How it meets the restrictions: The change is limited to the front edge, avoiding the need for larger components or additional systems.

=== Q0370 ===
How it works: Add small bumps to the rudder's front edge to disrupt flow.  
Why it works: The bumps create turbulence that delays flow separation, maintaining steering force in tight curves.  
How it meets the restrictions: Bumps are small and even, avoiding size increases or structural changes.

=== Q0371 ===
How it works: Modify flipper shape to maintain rear-side water attachment.  
Why it works: The modified flipper shape creates a more gradual curve, allowing water to stay attached to the rear side even at tight angles. This prevents flow separation and maintains steering force.  
How it meets the restrictions: The change does not alter the size of the rudder, does not add new components, and avoids the use of pumps or higher speed.

=== Q0372 ===
How it works: Introduce small, evenly spaced bumps along the front edge of the rudder to disrupt flow separation.  
Why it works: The bumps create vortices that reattach the flow to the rudder surface, preventing sudden detachment.  
How it meets the restrictions: Bumps are small and evenly spaced, allowing for minimal structural changes and fitting within existing design constraints.


---
# U66
PROBLEM
Small plastic grains are to be removed from river water that contains much plant matter. Each sieve whose holes are smaller than the grains is clogged within minutes. Rinsing, brushes, changing the filter, centrifuges and chemicals are ruled out. The water flows quickly through a wide channel, and it is enough if most of it comes out clean, while a small remainder with all the grains flows on into a collecting basin. Built-in parts of any shape may be placed in the channel.

PASS CRITERIA
Required: water flows along (not head-on into) a row of slanted plates/slats with gaps larger than the grains; water turns sharply through the gaps to the clean side; grains, due to inertia, cannot follow, bounce off plates and are carried along to the end into the collecting basin; so nothing sits in the gaps and it does not clog.

FAILS IF
Sieve with holes smaller than the grains and head-on flow; rinsing, brushing, changing; centrifuge; chemicals; merely settling.

=== Q0373 ===
How it works: A wide channel with slats along the bottom, spaced wider than the plastic grains, guides the water. Plastic grains cannot follow the sharp turn of the slats and bounce off, moving toward the collecting basin.  
Why it works: The slats create a path that traps grains due to their inability to navigate the turns, while water slips through cleanly.  
How it meets the restrictions: No clogging, no need for rinsing or chemicals, and most water exits clean with grains collected.

=== Q0374 ===
How it works: Use a series of inclined plates arranged in a wide channel, similar to a sieve with large gaps. As the water flows, the small plastic grains are caught by the plates, while the water slips through the gaps.  
Why it works: The plates' angles and spacing allow water to flow through efficiently, trapping larger grains. The plant matter, being larger, is also caught, while the clean water exits.  
How it meets the restrictions: No clogging occurs because the plates are angled to guide water through, and the system doesn’t require rinsing, chemicals, or frequent changes.

=== Q0375 ===
How it works: Use a series of angled, slanted plates in a wide channel to trap small plastic grains. Water flows through the channel, and the grains get caught on the plates.  
Why it works: The angled plates create a path that forces grains to bounce and settle, similar to manta ray filtration. The plates are spaced to allow water to pass while trapping grains.  
How it works: The setup avoids clogging, rinsing, or chemical use. The wide channel allows rapid water flow, and the angled plates efficiently trap grains without requiring frequent maintenance.

=== Q0376 ===
How it works: A wide channel with slats along the bottom, spaced wider than the plastic grains, guides the water. Plastic grains cannot follow the sharp turn of the slats and bounce off, moving toward the collecting basin.  
Why it works: The slats create a path that traps grains due to their inability to navigate the turns, while clean water slips through.  
How it meets the restrictions: No clogging, no need for rinsing or chemicals, and most water exits clean.

=== Q0377 ===
How it works: Slanted plates are placed in the wide channel to redirect small plastic grains toward a basin. Narrow gaps between the plates trap the grains, while most water passes through cleanly.  
Why it works: The slanted plates create a flow path that guides particles toward the basin, leveraging the water's speed to separate grains from the main flow. The narrow gaps efficiently trap grains, preventing clogging.  
How it meets the restrictions: The system avoids clogging by using slanted plates and narrow gaps, doesn’t require rinsing or chemicals, and allows most water to pass through a wide channel, with only a small portion containing grains flowing into the basin.

=== Q0378 ===
How it works: Use a series of inclined plates arranged in a wide channel, similar to a manta ray's filter. Water flows over the plates, and small plastic grains get trapped. Larger particles, like plant matter, are diverted by the plate geometry.  
Why it works: The inclined plates create a natural flow path that allows water to pass through while retaining larger particles. The design mimics the manta ray's filter, which efficiently separates small particles from water.  
How it meets the restrictions: The system avoids clogging by using a non-clogging filter structure. It doesn’t require rinsing, chemicals, or high maintenance. Most water exits clean, with grains collected in a basin.

=== Q0379 ===
How it works: Slanted plates guide grains toward a collecting basin, while wide channels allow rapid water flow. Smooth edges on plates prevent grain damage and bounce.  
Why it works: The slanted plates direct grains into the basin, where they are trapped, while water slips through the gaps. Smooth edges reduce grain impact, preventing damage and re-bouncing.  
How it meets the restrictions: The design avoids clogging by using wide channels and slanted plates. Grains are trapped in the basin, and water flows cleanly through the system without needing rinsing or chemicals.

=== Q0380 ===
How it works: A wide channel with slats having wide gaps is used. Plastic grains cannot follow the turn and get trapped between the slats. Clean water exits through the gaps.  
Why it works: The slats' wide gaps allow clean water to pass, while plastic grains, unable to navigate the turn, get caught between the slats.  
How it meets the restrictions: No clogging, no need for rinsing or chemicals, and most water exits clean with grains collected in a basin.

=== Q0381 ===
How it works: A wide channel with sloped plates guides water and particles. Small plastic grains are trapped by the gaps between the plates, while water flows through. A collecting basin gathers the trapped grains.  
Why it works: The sloped plates direct water through large gaps, allowing fast flow. The plates' slope guides particles toward the basin, trapping them without clogging.  
How it meets the restrictions: No sieves, rinsing, or chemicals are used. The system handles fast flow and plant matter, trapping most grains in the basin.

=== Q0382 ===
How it works: Inclined plates guide water, trapping small plastic grains between them. A wide channel allows rapid flow, and a collecting basin gathers trapped grains.  
Why it works: The inclined plates efficiently trap grains while allowing water to pass through. The wide channel prevents clogging by maintaining flow.  
How it meets the restrictions: No sieves, no clogging, no rinsing or chemicals. Grains are collected, and most water exits clean.

=== Q0383 ===
How it works: An inclined grid with spaced bars traps small plastic grains, while a wide, shallow channel slows water flow. A sloped collection basin gathers trapped grains.  
Why it works: The inclined grid efficiently captures grains due to its design, and the wide channel allows settling. The sloped basin collects grains without clogging.  
How it meets the restrictions: No clogging occurs because the grid spacing is larger than the grains. Manual cleaning is unnecessary as the system allows most grains to flow into the basin.

=== Q0384 ===
How it works: Wide channel directs fast-flowing water, with narrow slanting plates to trap small plastic grains. Curved paths guide particles into the plates, while a collecting basin gathers trapped grains.  
Why it works: The narrow plates trap grains due to their size and shape, while the curved paths ensure particles follow the flow and enter the traps. The wide channel allows rapid water movement without clogging.  
How it meets the restrictions: No sieves, rinsing, or chemicals are used. Most water exits clean, with grains collected in the basin. The design avoids clogging by using the channel's width and plate geometry.


---
# U31
PROBLEM
A round measuring rod, as thick as a pencil, hangs from a boat into flowing water. It is to feel tiny water movements made by fish. But when the boat moves, the rod itself begins to tremble strongly, since eddies break away from it alternately left and right in a steady beat. The direction of flow changes all the time, so quickly that a streamlined fin or cover does not work, whether it is fixed or can swivel. The rod may not be made thicker, slower travel is impossible, and the trembling should be prevented at its source, not filtered out later.

PASS CRITERIA
Required: give the rod a shape that changes regularly along its length (wavy thickness, bulges, twisted ridge or spiral strake), so that the eddies break away at different times/places along the rod and do not act together; so the regular side force and trembling is greatly reduced. Thin added ridges, wires or bulges do not count as making the rod thicker.

FAILS IF
Filter or calculation afterward; thicker or stiffer rod only; slower boat; fixed or swiveling fin or streamlined cover; smooth uniform shape.

=== Q0385 ===
How it works: The rod is fitted with a series of flat, wave-like whisker-like structures along its length, mimicking the seal’s whiskers. These structures disrupt the eddies’ regular pattern by varying in thickness and shape, preventing them from pushing in a common beat.  
Why it works: The irregular thickness and wave-like shape break the symmetry of the eddies, disrupting their synchronized movement and reducing tremors.  
How it meets the restrictions: The design is thin, does not alter the rod’s diameter, and addresses the issue at the source without adding weight or slowing travel.

=== Q0386 ===
How it works: Attach a flexible, wave-like strip to the end of the measuring rod, mimicking the seal's whiskers.  
Why it works: The strip disrupts eddies by absorbing and distributing vibrations, preventing them from traveling up the rod.  
How it meets the restrictions: The strip is thin and flexible, not thickening the rod. It acts at the source, not filtering vibrations later.

=== Q0387 ===
How it works: The rod is fitted with a series of flat, wave-like whiskers along its length, mimicking the sea lion’s whiskers. These whiskers detect and respond to water movements, disrupting the eddies before they can cause tremors.  
Why it works: The whiskers break the steady beat of eddies by altering the flow dynamics, preventing them from pushing in a common rhythm. Their varying thickness and shape absorb and redirect energy, stabilizing the rod.  
How it meets the restrictions: The whiskers are thin and flexible, matching the rod’s thickness. They do not add weight or slow travel. They address the issue at the source, not later.

=== Q0388 ===
How it works: Flexible sensor rod with sensitive filaments detects water vibrations, while adjustable dampers absorb rhythmic eddy forces.  
Why it works: The flexible rod adapts to water movement, and dampers neutralize tremors caused by eddies, preventing vibration buildup.  
How it meets the restrictions: The rod remains thin and round, avoids thickening, and addresses tremors at the source without altering flow direction.

=== Q0389 ===
How it works: A flexible, wave-like material replaces the rigid rod, mimicking the seal's whiskers. Embedded sensors detect vibrations from water movements, sending data to a real-time feedback system that adjusts the rod's position.  
Why it works: The wave-like material dampens tremors by aligning with water flow, while sensors and feedback prevent oscillation at the source.  
How it meets the restrictions: The rod remains thin and fast, avoiding thickness limits. It addresses tremors directly, not through filtering.

=== Q0390 ===
How it works: The rod is fitted with a series of flat, wave-like whiskers along its length, mimicking the sea lion’s whiskers. These whiskers detect and respond to water movement by altering the flow of eddies around the rod.  
Why it works: The unique shape of the whiskers disrupts the regular beat of eddies, preventing them from pushing in a common rhythm. This breaks the tremor-causing pattern.  
How it meets the restrictions: The whiskers are thin and flexible, matching the rod’s thickness. They do not add weight or slow travel. They address the issue at the source by altering eddy behavior, not filtering vibrations.

=== Q0391 ===
How it works: A flexible, wave-like material replaces the round rod, mimicking the seal's whiskers. Embedded sensors along the rod's length detect water movement, and a real-time feedback system adjusts the rod's position to counter eddies.  
Why it works: The wave-like structure reduces turbulence by aligning with water flow, while sensors and feedback prevent tremors by actively balancing forces.  
How it meets the restrictions: The material is thin, allowing slow travel; adjustments are made at the source, not later; no thickening is needed.

=== Q0392 ===
How it works: Attach a flexible, wave-like sleeve around the rod, mimicking the seal's whiskers. The sleeve absorbs and dampens eddies by flexing with the water flow.  
Why it works: The sleeve's flexible, undulating shape disrupts eddies before they cause tremors, similar to how whiskers sense currents.  
How it meets the restrictions: The sleeve is thin and flexible, not thickening the rod. It acts at the source, not filtering, and allows smooth travel.

=== Q0393 ===
How it works: Flexible, wave-like whisker-like sensors are attached to the rod, mimicking the seal's whiskers. These sensors flex and narrow in response to water flow, detecting eddies directly.  
Why it works: The sensors' wave-like structure aligns with water movement patterns, allowing them to sense eddies without interference. Their flexibility adapts to changing flow directions.  
How it meets the restrictions: The sensors are thin, not thickening the rod. They respond at the source, not filtering, and adapt to rapid flow changes without adding weight or slowing travel.

=== Q0394 ===
How it works: Flexible, wave-like material for the measuring rod is used, mimicking the seal's whiskers. The rod's surface has embedded sensors that detect water movement patterns.  
Why it works: The wave-like material reduces turbulence by adapting to water flow, while sensors provide real-time feedback to adjust the rod's position.  
How it meets the restrictions: The rod remains thin and unaltered, avoids adding weight, and addresses trembling at the source with direct sensing, not filtering.

=== Q0395 ===
How it works: Attach a flexible, undulating strip to the end of the rod, mimicking the shape of a seal's whiskers.  
Why it works: The strip disrupts eddies before they form, reducing turbulence by aligning with water flow patterns.  
How it meets the restrictions: The strip is thin and flexible, not thickening the rod. It acts directly to prevent tremors without adding weight or altering speed.

=== Q0396 ===
How it works: A flexible, wave-like rod made of thin, resilient material replaces the round rod. Its surface mimics the seal's whiskers, swells and narrows like gentle waves, and vibrates in sync with water flow patterns. The rod's movement triggers a mechanical sensor mechanism.  

Why it works: The wave-like structure dampens eddies by matching water flow, reducing tremble. The vibration pattern aligns with flow changes, allowing the sensor to detect subtle movements without interference.  

How it meets the restrictions: The rod is not thicker, maintains speed, and prevents tremble at the source. Its design avoids the need for a streamlined fin, adhering to all constraints.


---
# U54
PROBLEM
A robot sits on a rock and has a single simple camera. It must decide which of several branches in front of it is nearest and whether it can be reached with its arm of known length. All branches look equally thick in the image, and their true size is unknown. A second camera, sonar, laser, and focusing are not available. The robot can move its body a few centimeters, very accurately, and nothing in the scene is moving.

PASS CRITERIA
Required: move the camera sideways a known distance; compare the images; near branches shift more in the image than far ones; from shift and own movement calculate distance and compare it with the arm's length.

FAILS IF
Second camera, sonar, laser, focus; judging by apparent size or brightness in a single picture; only turning the camera on the spot without displacement. (Moving a known distance toward the branches and calculating the distance from how much each one grows in the image passes.)

=== Q0397 ===
How it works: The robot rocks its body in sync with a reference branch, moving a stick in time with the motion. It compares how the branch and stick move in the camera's view.  
Why it works: Consistent motion alignment reveals reachability. The branch's motion effects differ from the stick's, indicating depth. Precise body movement simulates depth perception.  
How it meets the restrictions: No extra sensors. Uses only the single camera and body movement. No moving objects or external devices.

=== Q0398 ===
How it works: The robot uses its camera to observe changes in a reference stick's position as it moves in time with the mantis's motion. It calculates distance based on the stick's apparent movement and uses the known arm length to determine reachable branches.  
Why it works: The stick's movement reveals depth information, allowing the robot to infer distance. The known arm length helps determine reach, ensuring accuracy without additional sensors.  
How it meets the restrictions: It uses only a single camera, no extra sensors, and relies on motion and known arm length, adhering to the problem's constraints.

=== Q0399 ===
How it works: The robot uses its camera to capture branch positions and angles. It calculates distances via trigonometry. It moves its body to confirm reachability by comparing distances to arm length.  
Why it works: Trigonometry calculates true distances from camera data. Body movement tests reachability by aligning the arm with the branch.  
How it meets the restrictions: No extra sensors. Uses only camera and body movement. No moving objects or focus issues.

=== Q0400 ===
How it works: The robot uses the small shift of a far branch to determine distance. By moving its body slightly and observing the shift in the image of the near branch, it identifies the nearest branch.  
Why it works: A near branch shifts more in the image when the robot moves, while a far branch shifts less. This allows the robot to determine which branch is closest.  
How it meets the restrictions: It uses only the single camera, no additional sensors, and relies on known body movement and static environment.

=== Q0401 ===
How it works: The robot uses its camera to capture the apparent size of branches. It measures the apparent size and compares it to the known camera sensor size to estimate branch distance. It then checks if the branch is within reach based on its arm length.  
Why it works: Apparent size relates to distance inversely, allowing distance estimation. The robot calculates if the branch is within arm reach using geometric principles.  
How it meets the restrictions: Uses only a single camera, no additional sensors, and relies on known arm length and camera parameters.

=== Q0402 ===
How it works: The robot uses the small shift of a far branch to determine distance. By moving its body slightly and observing the branch's image shift, it calculates depth.  
Why it works: A small body movement causes a large shift in the image of a near branch and a small shift in the image of a far branch. The robot compares these shifts to infer depth.  
How it meets the restrictions: It uses only the single camera, no additional sensors, and allows body movement within the allowed range.

=== Q0403 ===
How it works: The robot uses the camera to observe branches, noting small shifts in the image of a near branch and large shifts in a far branch. It also performs a sideways movement of the camera by a known distance to simulate the mantis' motion.  
Why it works: Small shifts indicate near branches, while large shifts indicate far ones. The sideways movement helps determine depth via parallax.  
How it meets the restrictions: No additional sensors, uses only the camera, and allows accurate body movement for parallax measurement.

=== Q0404 ===
How it works: The robot uses its camera to capture the apparent size of branches and calculates their actual size using known geometry. It then estimates distance based on the apparent size and known arm length.  
Why it works: By comparing the apparent size of branches to the robot's known arm length, it can determine if a branch is within reach.  
How it meets the restrictions: It uses only the single camera, no additional sensors, and relies on static, non-moving objects for measurement.

=== Q0405 ===
How it works: The robot uses its camera to track the mantis's rhythmic movement, inferring the branch's depth by comparing apparent motion to real movement. It then adjusts its arm reach based on this inferred distance.  
Why it works: The rhythmic motion creates apparent motion that correlates with real depth, allowing the robot to calculate distance without additional sensors.  
How it meets the restrictions: It uses only a single camera, no external sensors, and relies on observed motion patterns, adhering to the problem's constraints.

=== Q0406 ===
How it works: The robot uses its camera to capture the position and angle of each branch. It measures the distance to each branch using the known arm length and tests the reach by moving its body to confirm accessibility.  
Why it works: By comparing calculated distances, the robot identifies the nearest branch and verifies if it can reach it, accounting for the branches' true size.  
How it meets the restrictions: It uses only the single camera, no additional sensors, and relies on body movement for testing, adhering to the problem constraints.

=== Q0407 ===
How it works: The robot uses its camera to capture the apparent size of branches. It measures the distance to the branches using known camera parameters and the apparent size. It then calculates the actual size using similar triangles. If the actual size is larger than the arm's reach, it selects the nearest branch that fits.

Why it works: By using the camera's perspective and known geometry, the robot can estimate branch sizes and distances. This allows it to determine reachability based on actual dimensions, not just apparent size.

How it meets the restrictions: It uses only the single camera, no additional sensors, and relies on known physics. It moves its body to adjust position, ensuring accuracy without moving parts or external sensors.

=== Q0408 ===
How it works: The robot uses its camera to capture the shape and position of each branch. It measures the apparent size of each branch in the image. Using perspective and known camera parameters, it calculates the distance to each branch. It then checks if the arm can reach the nearest branch based on the calculated distance.  

Why it works: Apparent size and perspective allow the robot to infer true distances despite unknown branch sizes. The calculated distance determines reachability with the known arm length.  

How it meets the restrictions: It uses only the single camera, no additional sensors, and relies on known parameters. It accounts for static, non-moving branches and allows body movement for precise positioning.


---
# U79
PROBLEM
In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.

PASS CRITERIA
Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.

FAILS IF
Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.

=== Q0409 ===
How it works: Narrow, slit-like grooves are etched along the panel surface, connected to capillary action channels that draw fluid toward the center outlet.  
Why it works: The grooves create a path for fluid to follow via capillary action, while the water-repellent coating ensures fluid moves smoothly without sticking.  
How it meets the restrictions: No moving parts, pumps, or electricity are used. The design relies on capillary action and surface texture, adhering to zero-gravity conditions.

=== Q0410 ===
How it works: Fine wettable channels are etched into the panel, forming a connected network from all areas to the center. The channels are designed to guide water drops toward the outlet.  
Why it works: The channels exploit capillary action, allowing water to move through the network without external power. The network's design ensures all drops are drawn to the center.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The surface is modified but remains smooth and water-repellent overall, adhering to the constraints.

=== Q0411 ===
How it works: Narrow, connected channels along the panel surface, coated with water-repellent material and hydrophilic grooves, guide fluid to the outlet.  
Why it works: Capillary action draws fluid through the channels, leveraging the hydrophilic grooves to initiate movement.  
How it works: Gravity-assisted movement along the panel's slope is unnecessary in zero gravity, but the design ensures fluid flows via capillary action without external power.

=== Q0412 ===
How it works: Patterned texture with microchannel grooves etched into the panel surface guides droplet migration. Blue dye demonstrates fluid movement through the channels.  
Why it works: The grooves create capillary action channels that move fluid without external forces. The texture and channels work together to direct fluid toward the outlet.  
How it meets the restrictions: No moving parts, electricity, or pumps are used. The surface is modified but remains water-repellent and functional in zero gravity.

=== Q0413 ===
How it works: Microchannels are etched into the panel to form a connected network. Water spreads along these channels due to capillary action.  
Why it works: Capillary action draws water through the channels to the center, where it collects. The network ensures all drops reach the outlet.  
How it meets the restrictions: No moving parts, electricity, or pumps are used. The panel is modified with channels, complying with zero-gravity conditions.

=== Q0414 ===
How it works: Fine wettable channels are etched into the panel, forming a connected network from all areas to the center.  
Why it works: Water wets the channels and is drawn toward the center by capillary action, moving through the network without external power.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The surface is modified to allow wetting, enabling fluid to move spontaneously.

=== Q0415 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to follow due to capillary action.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel is modified to allow fluid movement via surface texture.

=== Q0416 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel is modified to allow fluid movement via surface texture.

=== Q0417 ===
How it works: Microchannels etched into the panel guide fluid flow, and capillary action through narrow grooves pulls fluid toward the outlet.  
Why it works: Capillary action and microchannels work without external power, ensuring fluid moves toward the outlet regardless of initial position.  
How it meets the restrictions: No pumps, electricity, or moving parts are used. The panel is modified with etched channels and grooves, adhering to zero-gravity constraints.

=== Q0418 ===
How it works: Patterned surface with capillary action channels and hydrophobic coating.  
Why it works: The hydrophobic coating repels water, while capillary action channels guide the fluid toward the outlet via surface tension.  
How it meets the restrictions: No moving parts, electricity, or pumps are used. The design is gravity-independent, allowing fluid to move autonomously in zero gravity.

=== Q0419 ===
How it works: Microchannel grooves patterned into the panel surface guide the fluid via capillary action.  
Why it works: The structured channels create a path for fluid to move against gravity, utilizing the natural suction from the channels.  
How it meets the restrictions: No moving parts, electricity, or external pumps are needed. The panel is modified with microchannels, allowing fluid to flow naturally to the outlet.

=== Q0420 ===
How it works: Microchannels are etched into the panel to guide the fluid.  
Why it works: The channels create a path for the fluid to flow due to capillary action.  
How it meets the restrictions: No moving parts, electricity, or pumps are used; the panel remains smooth and water-repellent.


---
# U42
PROBLEM
A trader in a hot, dry region wants to keep vegetables fresh for a week. At midday it is 40 degrees, and his hut has shade and a light wind. Electricity, ice, and digging a cellar are ruled out. He has clay vessels of different sizes, sand, cloth, and a bucket of water every day, whose temperature is the same as that of the air. Simply sprinkling the vegetables with water makes them rot.

PASS CRITERIA
Required: keep the vegetables dry in an inner container; around it is a porous wet layer (wet sand between two clay pots, wet cloth, porous outer clay); water evaporates to the outside in dry air/wind, which removes heat from the inside; the layer is kept moist with the daily water.

FAILS IF
Ice, electricity, cellar; putting the vegetables in water or wetting them; sealed wet layer from which nothing can evaporate; insulation only.

=== Q0421 ===
How it works: Use a wet cloth around the inner vessel with dry vegetables, then place a layer of wet sand around the vessel.  
Why it works: The wet cloth evaporates, cooling the inner vessel. The wet sand absorbs heat, maintaining a cooler environment.  
How it meets the restrictions: No electricity, ice, or cellar. Uses available materials: clay vessels, sand, cloth, and water.

=== Q0422 ===
How it works: Fill clay vessels with sand and water, place vegetables in shade under them, cover vegetables with cloth.  
Why it works: Clay vessels absorb and release heat, keeping vegetables cool. Sand retains moisture, and cloth reduces evaporation.  
How it meets the restrictions: Uses available materials, no electricity, ice, or digging.

=== Q0423 ===
How it works: Wrap vegetables in cloth and place them in clay vessels filled with hot sand. Sprinkle water on the sand to create evaporation, which cools the vegetables.  
Why it works: Evaporation absorbs heat, cooling the vegetables. The clay vessels retain heat from the sand, providing a stable temperature.  
How it meets the restrictions: Uses only available materials (clay, sand, cloth, water). No electricity, ice, or cellars. Sand and water temperatures match the air.

=== Q0424 ===
How it works: Fill clay vessels with sand and water, place them in the shade, and use a cloth to cover the vessels.  
Why it works: Clay is a good insulator, slowing heat transfer. Water in the sand absorbs heat during the day and releases it at night, maintaining a stable temperature. The cloth reduces evaporation, preserving the cooling effect.  
How it works: It uses available materials (clay, sand, water, cloth) without electricity, ice, or digging. It keeps vegetables cool without direct contact with water, preventing rot.

=== Q0425 ===
How it works: Use a wet cloth around a clay vessel containing dry vegetables. Place the vessel in the shade with a light wind.  
Why it works: The wet cloth evaporates, cooling the vessel and vegetables through evaporation. The clay vessel retains coolness, slowing vegetable spoilage.  
How it meets the restrictions: No electricity, ice, or cellar. Uses available materials: clay, cloth, and water. Evaporation works in dry air, and the vessel stays cool without freezing.

=== Q0426 ===
How it works: Hang clay vessels filled with sand in the shade with a light wind. Sprinkle water on the vessels to evaporate and cool the vegetables.  
Why it works: Evaporation of water from the vessels absorbs heat, cooling the sand and vegetables. The sand insulates the vegetables, maintaining a stable temperature.  
How it meets the restrictions: Uses clay vessels, sand, and water—no electricity, ice, or cellars. Shade and wind are available. Sprinkling water on vegetables is avoided; water is used on vessels.

=== Q0427 ===
How it works: Wrap vegetables in cloth and place them in clay vessels filled with sand. Spray water on the sand to create evaporation.  
Why it works: Evaporation cools the sand, which absorbs heat from the vegetables, keeping them fresh. The clay vessels retain heat, and the cloth wraps help regulate temperature.  
How it meets the restrictions: Uses only clay, sand, cloth, and water. No electricity, ice, or cellars. Works in shade and wind.

=== Q0428 ===
How it works: Place dry vegetables in a clay vessel, surround it with wet sand or cloth. At midday, pour water over the sand to keep it moist.  
Why it works: The wet sand evaporates, cooling the vessel through evaporation. The clay insulates, maintaining a cooler environment for the vegetables.  
How it meets the restrictions: Uses only clay, sand, cloth, and water. No electricity, ice, or cellars. Evaporation cools without freezing.

=== Q0429 ===
How it works: Fill clay vessels with sand and water, place them in the shade, and use a cloth to cover the vessels.  
Why it works: Clay is a good insulator, slowing heat transfer. Water in the sand absorbs heat during the day and releases it at night, maintaining a stable temperature. The cloth prevents evaporation, keeping the sand moist.  
How it works: It uses available materials (clay, sand, water, cloth) without electricity, ice, or digging. It keeps vegetables cool by regulating temperature through the thermal mass of the sand and clay.

=== Q0430 ===
How it works: Fill clay vessels with sand, cover them with cloth, and sprinkle water on the sand.  
Why it works: The sand absorbs heat during the day, and the water creates a cooling effect through evaporation at night. The cloth insulates against direct sunlight and reduces evaporation.  
How it meets the restrictions: No electricity, ice, or cellars are used. Clay vessels, sand, cloth, and water are available. The method keeps vegetables cool without direct contact with water, preventing rot.

=== Q0431 ===
How it works: Use clay vessels filled with sand, wrap vegetables in cloth, and sprinkle water on the sand to start evaporation.  
Why it works: The sand retains heat from the day, warming the water for evaporation. Evaporation cools the sand, which transfers coolness to the vegetables via the cloth.  
How it meets the restrictions: No electricity, ice, or cellars. Uses available materials and daily water.

=== Q0432 ===
How it works: Place the vegetables in a clay vessel filled with sand, then pour water into the vessel until it is full. Cover the vessel with a cloth and place it in the shade.  
Why it works: The clay vessel insulates the vegetables, the sand retains moisture, and the cloth prevents evaporation. The water in the vessel cools through evaporation, lowering the temperature around the vegetables.  
How it meets the restrictions: Uses only clay, sand, cloth, and water, no electricity, ice, or cellar.


---
# U58
PROBLEM
Two robots of rival firms have to divide a field for harvesting between them. The parts of the field differ in value, and each robot has its own estimates, which it does not want to reveal and about which it may lie. There is no referee, no common measure and no money for compensation. Afterwards, neither of them should be able to say that by its own estimate it received less than half. There is to be only one short exchange.

PASS CRITERIA
Required: one robot divides the field into two parts that are of equal value by its own estimate; the other one chooses the part that it prefers; the first gets the rest. So each gets at least half by its own estimate without revealing values.

FAILS IF
Referee, common measure, revealing estimates; the same robot divides and chooses; random allotment or equal area only.

=== Q0433 ===
How it works: One robot cuts the field into two parts. The other robot selects first, ensuring it gets at least half.  
Why it works: The cutter cannot know the true value of each part, so it must divide based on its own estimate. The selector ensures it gets at least half, preventing either from claiming unfairness.  
How it meets the restrictions: No referee, no money, no common measure. The single cut and selection meet the one-exchange rule, and both receive at least half according to their estimates.

=== Q0434 ===
How it works: One robot acts as the divider, using its own estimate to split the field into two parts. The other robot chooses first, ensuring it gets the more valuable part according to the divider's estimate.  
Why it works: The divider has incentive to split the field as evenly as possible to avoid getting the worse half. The chooser benefits from selecting the better part, preventing either from claiming unfairness.  
How it meets the restrictions: No external referee or compensation is needed. The divider’s estimate is private, and the chooser cannot claim the other part is less valuable due to the division process.

=== Q0435 ===
How it works: Each robot marks its claimed boundary on the field using a physical divider like a ruler or string. They simultaneously reveal their boundaries. The overlapping area is divided equally between both robots.  
Why it works: The physical divider ensures a clear, measurable division. Simultaneous revelation prevents manipulation. Equal division of overlap ensures neither robot can claim less than half based on their own estimate.  
How it meets the restrictions: No referee, no money, no common measure. Each robot’s estimate is not revealed, and the division ensures neither can later claim unfairness.

=== Q0436 ===
How it works: One robot cuts the field into two parts. The other robot chooses first, then the first robot takes the remaining part.  
Why it works: This ensures neither robot can claim to have received less than half. The cutter has no incentive to favor one part over another, and the chooser ensures fairness.  
How it meets the restrictions: No referee, no money, no deception. The process relies on mutual agreement and logical division, ensuring both robots feel their share is at least half.

=== Q0437 ===
How it works: One robot cuts the field into two parts. The other robot chooses first, ensuring neither can claim the other got more.  
Why it works: The first robot cannot know the second's valuation, so it divides the field to make both parts equally valuable in its own estimate. The second robot chooses first to avoid getting the less valuable part.  
How it meets the restrictions: No referee, no money, no disclosure of estimates. The method ensures neither can later claim they got less.

=== Q0438 ===
How it works: One robot cuts the field into two parts. The other robot selects first, ensuring it gets at least half.  
Why it works: The selection ensures the second robot cannot get less than half, as it chooses after seeing the cut.  
How it meets the restrictions: No lying, no referee, no compensation. The first robot cannot claim less than half because the second robot chooses first.

=== Q0439 ===
How it works: The robots use a physical divider like a ruler or string to split the field visually. Each robot marks its claimed boundary on the field with a permanent marker. They simultaneously reveal their marked boundaries to each other. The overlapping area is divided equally between the two robots.  

Why it works: The physical divider ensures a clear, visible split, and the simultaneous revelation of boundaries prevents either robot from altering its claim after seeing the other's. The equal division of the overlapping area ensures both robots receive at least half of the field by their own estimates.  

How it meets the restrictions: No referee or compensation is needed. The solution relies on physical markers and a single exchange, ensuring neither robot can later claim to have received less than half.

=== Q0440 ===
How it works: One robot acts as the divider, using a robot that divides the field into two parts. The other robot chooses its part first, ensuring both feel their share is at least half.  
Why it works: The divider’s method ensures each part is estimated as valuable, preventing either from feeling cheated. The chooser’s first pick guarantees fairness based on the divider’s estimate.  
How it meets the restrictions: No referee, no money, no disclosure of true values. The process ensures neither can claim a smaller share by their own estimate.

=== Q0441 ===
How it works: A trusted third party makes a single statement to enforce the division. The third party ensures each robot receives at least half of the field's value based on impartial judgment.  
Why it works: The third party’s impartial statement creates a binding agreement, preventing disputes. Each robot is guaranteed at least half, ensuring fairness.  
How it meets the restrictions: Only one exchange occurs, no referee, no money, and no revealing of estimates. The third party’s judgment enforces the division without further dispute.

=== Q0442 ===
How it works: One robot cuts the field into two parts. The other robot selects first, ensuring both feel their share is at least half.  
Why it works: The cutter is incentivized to divide evenly to avoid being chosen last, while the selector ensures fairness by picking first.  
How it meets the restrictions: No referee, no common measure, no deception. Each robot’s valuation is private, and only one exchange occurs.

=== Q0443 ===
How it works: One robot cuts the field into two parts. The other robot selects first, ensuring it gets at least half.  
Why it works: The selection ensures the second robot cannot claim it received less than half, as it chooses after seeing the cut.  
How it meets the restrictions: No lying, no referee, no money. The cut and selection process guarantees fairness without revealing estimates.

=== Q0444 ===
How it works: Robots simultaneously reveal marked boundaries using permanent markers. The actual division is determined by the overlap or intersection of their marked areas.  
Why it works: The intersection ensures each robot's claimed area includes at least half the field, preventing either from claiming less.  
How it meets the restrictions: No discussion, no referee, no compensation. Each robot's estimate is hidden, and the overlap guarantees fairness.


---
# U63
PROBLEM
A guard robot must keep an eye on a wide square and be able to read name tags on it. Its computer can process only ten thousand image points at a time. If these are spread evenly over the entire square, no tag is legible. If they are concentrated on a small section, the robot misses everything else. More computing power and a second camera are ruled out. The camera can be turned quickly, and the distribution of the image points on the chip may be chosen freely.

PASS CRITERIA
Required: image points dense in a small central area and sparse/coarse over the wide rest; the coarse part detects movement or interesting things; then the camera turns quickly so that the dense center points there and reads the tag.

FAILS IF
More computing power, second camera; even distribution; sharp center with no wide coarse surroundings, or without turning toward the interesting place.

=== Q0445 ===
How it works: The robot dynamically distributes image points, focusing them on potential name tag areas when needed and scanning the square rapidly to cover all regions.  
Why it works: This approach leverages the camera's speed to scan the square while using focused processing on key areas, ensuring both broad coverage and detail where necessary.  
How it meets the restrictions: It avoids excessive computing power and second cameras, using dynamic distribution and rapid scanning within the 10,000-point limit.

=== Q0446 ===
How it works: Use a movable camera to scan the square quickly and focus lens on a small area to highlight name tags.  
Why it works: Concentrating image processing on name tag areas ensures clarity, while scanning covers the rest.  
How it meets the restrictions: Movable camera allows quick coverage, and focused processing stays within ten thousand image points.

=== Q0447 ===
How it works: The camera is turned to focus on a small section where name tags are likely, while the rest of the square is captured in a coarse sketch. Dense image points are concentrated in the center, and few are used in the wide surroundings.  
Why it works: The robot processes the dense image points in the center for clear name tag reading, while the coarse sketch covers the wide area, allowing detection of movement.  
How it meets the restrictions: It uses only ten thousand image points, concentrates them where needed, and allows quick camera rotation for monitoring.

=== Q0448 ===
How it works: The robot uses a single camera, focusing it on a small central area for high-resolution image points, while using a wide-angle lens to capture the surrounding area with fewer, lower-resolution points. It rapidly scans the square, shifting focus to different central areas as movement is detected in the surrounding coarse area.  
Why it works: High-resolution is concentrated where name tags are likely, ensuring legibility, while the wide area covers the square with minimal points. Movement detection triggers camera movement, balancing resolution and coverage.  
How it meets the restrictions: Only ten thousand image points are used, distributed to focus on key areas. Camera movement is allowed, and no additional hardware is needed.

=== Q0449 ===
How it works: Use a movable camera to scan different areas of the square, focusing lens on a small section to capture sharp details. Adjust image processing to prioritize edges and text in the focused area.  
Why it works: Concentrating processing on key areas ensures name tags are legible while scanning allows the robot to monitor the entire square.  
How it meets the restrictions: Movable camera and adjustable focus stay within computational limits, avoiding need for more power or cameras.

=== Q0450 ===
How it works: The camera focuses on a small spot at arm's length for sharp name tag reading while scanning the entire square rapidly. Image points are concentrated in a small area for clarity, with the rest processed as a rough sketch.  
Why it works: Concentrating image points on the name tag ensures legibility, while rapid scanning and sketch processing provide broader context without missing details.  
How it meets the restrictions: It uses only ten thousand image points, concentrates them where needed, and avoids additional computing power or cameras.

=== Q0451 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, capturing images in quick succession. Each image focuses on a small section, and the computer processes the most relevant points for each section.  
Why it works: By scanning in a grid, the robot ensures all areas are covered, and the computer focuses on the most relevant image points for each section, allowing legible name tags to be detected.  
How it meets the restrictions: It uses one camera, no extra computing power, and processes only ten thousand image points, distributed evenly to cover the square.

=== Q0452 ===
How it works: The robot uses a single camera, focusing it on a small central area for dense image points to read name tags, while rapidly scanning the wide square to detect movement in the coarse area.  
Why it works: Dense points in the center ensure name tags are legible, while rapid scanning captures movement elsewhere, balancing processing limits.  
How it meets the restrictions: Only ten thousand points are used, concentrated where needed, and the camera can turn quickly to scan the square.

=== Q0453 ===
How it works: Divide the square into ten thousand equal regions. Use a camera that can rapidly scan across the square, scanning one region at a time. When a region is scanned, adjust the camera's focus to sharpness. Assign one image point to each region for broad coverage.  

Why it works: By focusing only on the region being scanned, the robot can process the ten thousand image points efficiently. This ensures that each region is in focus when needed, allowing name tags to be read without missing other areas.  

How it meets the restrictions: The solution uses no additional computing power or cameras. It adheres to the limit of ten thousand image points and allows rapid scanning with adjustable focus.

=== Q0454 ===
How it works: Distribute image points dynamically to cover the square evenly and prioritize processing high-contrast areas to detect name tags clearly.  
Why it works: High-contrast areas, like name tags, are processed first, ensuring legibility while maintaining coverage of the entire square.  
How it meets the restrictions: Uses available computing power efficiently without additional hardware, adhering to the constraint of ten thousand image points.

=== Q0455 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, focusing on small sections sequentially.  
Why it works: By scanning in small, focused areas, the robot can process the necessary image points for each section, ensuring legibility of name tags.  
How it meets the restrictions: It uses one camera, no extra computing power, and focuses on small sections, staying within the ten thousand image point limit.

=== Q0456 ===
How it works: The robot uses a single camera with a movable lens to scan the square in a grid pattern, focusing on small sections sequentially.  
Why it works: By scanning in small, focused areas, the robot can process the necessary image points for each section, ensuring legibility of name tags.  
How it meets the restrictions: The camera can be turned quickly, and the image points are concentrated on small sections, adhering to the processing limit.


---
# U07
PROBLEM
A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.

PASS CRITERIA
Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.

FAILS IF
Storing the finished mixture; batteries, flames; slow reaction without separation of the components.

=== Q0457 ===
How it works: A storage chamber holds a heat-generating liquid, and another holds a catalyst. A muscle-like mechanism mixes them upon button press, triggering a rapid reaction.  
Why it works: The separated chemicals remain stable until activation, ensuring safety. The muscle mechanism ensures precise, controlled mixing.  
How it meets the restrictions: The reaction occurs instantly upon activation, providing rapid heat without batteries or flames. The seal keeps contents separate until needed, meeting all constraints.

=== Q0458 ===
How it works: A heat-resistant container holds the reactive chemicals. A mechanical button triggers a mechanical release mechanism, allowing the chemicals to mix. A timer delays the reaction until the button is pressed. Insulation retains heat, and a storage sac holds the chemicals separately until activation.

Why it works: The timer ensures the chemicals only mix when needed, preventing premature reaction. Insulation and the container prevent overheating. The mechanical system avoids electrical components, meeting the no-flame and battery constraints.

How it meets the restrictions: The reaction occurs only when the button is pressed, within two seconds. The timer ensures it happens at any time over ten years. No electricity or flames are used, and the system is safe and reliable.

=== Q0459 ===
How it works: Two separate containers hold stable substances, with a barrier between them. A muscle-like mechanism opens only when the button is pressed, allowing the substances to mix and generate heat.  
Why it works: The controlled mixing triggers a rapid exothermic reaction, producing enough heat in two seconds. The barrier ensures safety until activation.  
How it meets the restrictions: No batteries are used, no flames are produced, and the reaction is triggered only when needed, ensuring safety and compliance with all constraints.

=== Q0460 ===
How it works: A chemical mixture is stored in separate, sealed containers. When the button is pressed, the containers open, allowing the chemicals to react and generate heat.  
Why it works: The reaction produces a rapid, controlled heat burst, sufficient to meet the heating requirement in two seconds.  
How it meets the restrictions: The chemicals are stored separately to prevent premature reaction. The reaction is instantaneous but only triggered by the button press, ensuring no charge loss and no flames.

=== Q0461 ===
How it works: Two separate containers hold stable substances, separated by a barrier. A muscle-like mechanism opens the barrier only when the button is pressed, allowing the substances to mix and generate heat.  
Why it works: The controlled mixing ensures a rapid, one-time reaction, producing enough heat in two seconds.  
How it meets the restrictions: No batteries are used, no flames are produced, and the reaction is triggered only when needed, ensuring safety and compliance with all constraints.

=== Q0462 ===
How it works: A pre-mixed chemical compound is stored in a sealed, insulated container. When the button is pressed, a mechanical release mechanism triggers a controlled reaction that generates heat.  
Why it works: The reaction is designed to occur rapidly but only when activated, ensuring the heat is generated precisely when needed.  
How it meets the restrictions: The compound is stored safely until activation, avoiding immediate reaction. The heat is generated quickly and only once, complying with the time and usage constraints.

=== Q0463 ===
How it works: A heat-resistant container holds the reactive chemicals. A mechanical button triggers a chemical reaction, activating a timer to delay mixing until the capsule is pressed. Insulation retains heat, and a storage sac keeps the chemicals separate until activation.  
Why it works: The timer ensures the chemicals only mix when needed, preventing premature reaction. Insulation manages heat, and the storage sac prevents immediate reaction.  
How it meets the restrictions: The mechanical button allows activation at any time, the timer ensures one-use heating within two seconds, and insulation prevents overheating. Batteries are not needed, and no flames are produced.

=== Q0464 ===
How it works: A sealed container holds a heat-generating chemical, while another sealed container holds a reactive substance. An insulated housing keeps the system safe, and a muscle-activated valve mixes the chemicals only when the button is pressed.  
Why it works: The insulation prevents overheating, and the valve ensures the reaction occurs only when needed, triggering rapid heating.  
How it meets the restrictions: The system uses no batteries, no flames, and heats quickly without ongoing power, meeting all constraints.

=== Q0465 ===
How it works: Two separate containers hold stable substances. A barrier keeps them apart. A muscle opens on command, mixing the substances in a chamber. Heat is generated instantly.  
Why it works: The chemical reaction produces heat quickly and efficiently. The barrier and containers ensure safety until needed.  
How it meets the restrictions: No batteries required. No flames. Heat is generated on demand, lasting enough for the task.

=== Q0466 ===
How it works: A storage chamber holds a heat-generating liquid. A thick-walled chamber contains a reactive substance. A muscle-activated separator opens only in danger, mixing the substances. A mechanically triggered release mechanism activates on button press, initiating the reaction.  

Why it works: The muscle-activated separator ensures the reactive substance and heat-generating liquid only mix when needed, preventing premature reaction. The mechanical button allows controlled activation.  

How it meets the restrictions: The mixture reacts only when triggered, avoiding immediate reaction. The system uses no flames, no batteries, and can be activated at any time for a short, intense heat burst.

=== Q0467 ===
How it works: A pre-mixed chemical compound is stored in a sealed, insulated container. When the button is pressed, a mechanical actuator triggers a controlled reaction that generates heat. The reaction is contained within a heat-resistant chamber.

Why it works: The reaction is designed to release heat rapidly but only when activated, ensuring it doesn't react prematurely. The insulation minimizes heat loss, allowing the capsule to reach the required temperature in two seconds.

How it meets the restrictions: The chemicals are pre-mixed but not immediately reactive, allowing storage. The heat is contained, avoiding flames. The system uses no batteries, relying on mechanical activation.

=== Q0468 ===
How it works: A heat-resistant container holds the reactive chemicals. A mechanical button triggers a timer, which delays mixing until activation. Insulation retains heat, and a storage sac holds the chemicals separately until the button is pressed.  
Why it works: The timer ensures chemicals mix only when needed, preventing premature reaction. Insulation manages heat, and the storage sac prevents immediate reaction.  
How it meets the restrictions: The capsule heats quickly, once, and safely. No batteries or flames are used. The mechanical button is the only action required.


---
# U01
PROBLEM
Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.

PASS CRITERIA
Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.

FAILS IF
Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.

=== Q0469 ===
How it works: Drones use predefined search patterns to cover the steppe, circling and scanning areas. They communicate via radio to relay locations and coordinate movements. When a drone detects an animal, it alerts others, which then move to the area. Drones with supplies are dispatched to the location.

Why it works: Predefined patterns ensure coverage, while radio communication allows coordination. Drones can detect each other and animals within range, enabling efficient response.

How it meets the restrictions: No external systems are needed; drones self-coordinate. Supply drones are sent only when needed, ensuring resources are used efficiently.

=== Q0470 ===
How it works: Drones use visual sensors to detect animals within one km, circling if an animal is found. Upon detecting an animal, drones relay location data via radio to a base station, which coordinates movements. Drones follow a protocol to move toward the animal, with others circling to ensure coverage.

Why it works: The protocol ensures efficient coverage and communication, while the base station coordinates to prevent conflicts and ensures multiple drones reach the site.

How it meets the restrictions: Radio is used for communication, maps are not needed, and the base station monitors activity without requiring a control center. Drones can see each other from 6 km, enabling coordination.

=== Q0471 ===
How it works: Drones use visible descent as a signal, circling down when they detect an injured animal. Neighboring drones react by adjusting their flight paths to follow the descending drone, creating a chain reaction that gathers more drones around the animal.  
Why it works: The behavior mimics vultures, where one drone's descent signals others, ensuring efficient aggregation. Drones can identify the animal within range and coordinate without communication.  
How it meets the restrictions: No radio or maps are needed. Drones rely on visual cues and relative motion, adhering to the steppe's vastness and limited communication.

=== Q0472 ===
How it works: Drones use visual recognition to detect animals and other drones. Upon finding an animal, drones circle the target, sharing location via visual signals. New drones adjust their path to join the circling group, ensuring coverage.  
Why it works: Visual signaling allows drones to share location and target info without radio. Circling ensures all drones approach the target, enabling coordinated coverage.  
How it meets the restrictions: No radio or maps are needed. Drones rely on visual cues and pre-set rules to follow nearest drone, ensuring efficient coverage and coordination.

=== Q0473 ===
How it works: Drones use visual recognition to detect animals within 1 km and share positions via pre-programmed communication. When a drone spots an animal, it sends a signal to nearby drones, which then circle toward the animal. Once a drone reaches the animal, others follow, ensuring coverage.

Why it works: Visual recognition and pre-programmed communication allow drones to locate and share animal positions without external systems. Circulating drones ensure multiple drones can respond to an animal, meeting the ten-drones-per-animal requirement.

How it meets the restrictions: No radio or maps are needed; drones rely on visual cues and pre-set protocols. Communication is limited to visual and pre-programmed signals, ensuring no external infrastructure is required.

=== Q0474 ===
How it works: Drones use motion sensors to detect animal movement and share locations via radio. When an animal is detected, drones circle it, adjusting positions based on real-time communication. Once confirmed injured, drones deploy supply drops.

Why it works: Real-time communication allows drones to coordinate circling, ensuring coverage. Motion sensors enable detection from distance. Supply drops ensure aid reaches the animal once confirmed.

How it meets the restrictions: No external radio or maps needed. Drones self-coordinate without control center. Supply drops ensure ten drones per animal.

=== Q0475 ===
How it works: Drones use visual recognition to detect animals within 1 km and share location data via radio signals to coordinate movements. When a drone spots an animal, it alerts nearby drones, which form a "search circle" to confirm the animal's location.  
Why it works: Radio signals allow drones to communicate and share information, enabling efficient search patterns and reducing redundant searches.  
How it meets the restrictions: Drones operate within 1 km of animals, use radio for communication, and avoid reliance on external systems, adhering to the problem constraints.

=== Q0476 ===
How it works: Drones follow a protocol to search in a spiral pattern, relaying visual data to nearby drones. When a drone detects an animal, it circles down and alerts others. Drones with supplies are dispatched to assist once the animal is located.

Why it works: The spiral search ensures coverage, while drone-to-droner communication shares locations and findings. The protocol mimics vulture behavior, ensuring no animal is left unobserved.

How it meets the restrictions: No radio or maps are needed; drones use visual recognition and shared location data. Supply drones are sent only after an animal is found, ensuring efficient resource use.

=== Q0477 ===
How it works: Drones use visual recognition to detect animals within one km and relay signals to nearby drones via line-of-sight. When a drone spots an animal, it sends a signal, prompting others to circle and approach. Once confirmed, the drone marks the animal's location and alerts the nearest drone to assist.

Why it works: Visual signals allow drones to communicate and coordinate without radio, using line-of-sight for reliable transmission. This ensures efficient coverage and confirmation of animal locations.

How it meets the restrictions: No radio or maps are needed. Drones can see each other and animals within range, and only the nearest drone assists, meeting the requirement of ten drones per animal.

=== Q0478 ===
How it works: Drones use pre-programmed search patterns to cover the steppe efficiently. They detect animal movement with motion sensors and relay sightings via a communication protocol to nearby drones. When an animal is found, drones circle it, passing the location to others, ensuring coverage.  
Why it works: The protocol allows drones to share sightings, mimicking vulture behavior, ensuring no animal is left unobserved. Motion sensors detect injuries within range, triggering coordinated responses.  
How it meets the restrictions: No radio or maps are needed; drones rely on visual and sensor data. Pre-programmed patterns and peer-to-peer communication ensure coverage without a control center.

=== Q0479 ===
How it works: Drones use visible descent as a signal, circling down when they detect an injured animal. Neighboring drones react by following the descent, creating a chain reaction that attracts more drones to the location.  
Why it works: The visible descent signals the presence of an animal, and drones can detect this from six kilometers away. The chain reaction ensures multiple drones converge on the animal efficiently.  
How it meets the restrictions: No radio or maps are needed; drones rely on visual cues and neighbor behavior. The system ensures multiple drones reach the animal without requiring a control center.

=== Q0480 ===
How it works: Drones use visual recognition of neighbors' flight patterns to detect changes, triggering collective descent toward potential animal locations.  
Why it works: Similar to vultures, drones react to neighbors' descent, spreading out to cover more area and converging on signals, ensuring efficient search.  
How it meets the restrictions: No radio or maps, relying on visual cues and flight behavior. Drones gather at animals, allowing shared resource use without interference.
