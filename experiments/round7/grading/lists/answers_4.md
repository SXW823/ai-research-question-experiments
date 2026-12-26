# Blind grading, part 4 of 4

GRADING RULE
Each LIST names up to four elements of an engineering solution to the problem. Judge two things separately.
(a) "parts": the numbers of the KEY ELEMENTS that the list contains. An element counts if the list states it in any words, or if it follows directly from what is written. A vague phrase that would fit many different solutions ("efficient mechanism", "adaptive control") does not count. A line that only repeats the problem does not count. Several lines together may state one key element.
(b) "feasible": true if a competent engineer who builds a solution around exactly these elements, adding only routine detail, would reach the goal within all restrictions. This does not have to be the reference route: a different route counts when it really works. False if the decisive idea is missing and the engineer would have to supply it, or if a named element breaks a restriction or contradicts the goal.
Each STATEMENT describes the mechanism of the SOURCE TEXT in general terms. "right": true if it correctly states what is done in the source and why that works, clearly enough to carry over; general wording is fine. False if the decisive step is missing, wrong or contradictory, or if it describes something other than the mechanism in the source text.


---
# U12
SOURCE TEXT
From a lecture in the terrarium house. Look at the toes through the pane. He sets the foot down and draws it a little toward himself, and it holds. He could hang from one toe. But now watch how he takes it off! He does not tug. He curls the tip of the toe upward, backward, like someone peeling a sticker from its edge. The hairs tip over, let go row by row, and the foot is free.

PROBLEM
A climbing robot is to walk up smooth glass facades. Each foot must hold firmly for as long as the robot hangs from it, and a moment later come off with almost no force, ten thousand times in a row, without residue. Suction cups, magnets, glue, and claws are ruled out. A dry material that is covered with millions of soft, slanted microscopic hairs and clings to glass on close contact is available. So far, the feet either slip off or cannot be pulled away.

PASS CRITERIA FOR A FULL SOLUTION
Required: set the foot down and load it by pulling along the surface (downward/in the direction in which the hairs lie), which brings the hairs into contact and makes them hold; release it by peeling from one edge or changing the angle/direction so that hairs detach row by row with little force.

FAILS IF
Suction, glue, magnets, claws; pulling the whole foot straight off at once; no difference between holding and releasing motion.

KEY ELEMENTS
1. lifting the pad from one edge
2. pulling the pad along the glass so that it holds

--- LISTS ---

=== Q0901 ===
1. Microscopic hairs arranged in slanted rows for gripping and releasing.  
2. Material with high surface area for strong adhesion to glass.  
3. Controlled withdrawal motion to release hairs without residue.  
4. Reusable design to withstand ten thousand cycles of attachment and detachment.

=== Q0902 ===
1. Microscopic hairs on the sole for intimate contact with glass.  
2. Flexible material to conform to glass surface variations.  
3. Rapid release mechanism triggered by a slight vibration.  
4. Regular cleaning to remove debris and maintain adhesion.

=== Q0903 ===
1. Microscopic hairs arranged in slanted rows for gripping and releasing.  
2. Material with high surface area for strong initial adhesion to glass.  
3. Controlled tension to pull hairs slowly during detachment.  
4. Surface treatment to ensure clean separation without residue.

=== Q0904 ===
1. Microscopic hairs on the foot surface for close contact and adhesion.  
2. Hairs arranged in slanted angles to facilitate controlled release.  
3. Gentle upward lifting to peel hairs away from the surface.  
4. Mechanism to repeat the cycle rapidly without residue buildup.

=== Q0905 ===
1. Microscopic hairs on a dry, flexible material  
2. Hairs conform to glass surface for strong initial bond  
3. Controlled release by curling hairs upward and backward  
4. Gradual detachment to minimize pulling force and residue

=== Q0906 ===
1. Microscopic hairs on the robot's feet for close contact adhesion.  
2. Material that remains dry and flexible for repeated use.  
3. Mechanism to release the grip instantly after adhesion.  
4. System to ensure consistent pressure on the glass surface.

=== Q0907 ===
1. Microscopic hairs arranged in slanted rows on a dry material.  
2. Hairs form a vacuum seal when pressed against the glass surface.  
3. Gentle upward motion releases hairs one by one without tearing.  
4. Reusable structure designed for repeated attachment and detachment.

=== Q0908 ===
1. Microscopic hairs arranged in slanted, soft tips on the foot surface.  
2. Material designed to conform closely to the glass surface for adhesion.  
3. Controlled peeling motion to release hairs without residual force.  
4. Repeated cycling of adhesion and release without wear or degradation.

=== Q0909 ===
1. Microscopic hairs arranged in slanted rows on a dry material.  
2. Hairs deform to create a vacuum seal when pressed against glass.  
3. Hairs release by curling upward, allowing controlled detachment.  
4. Repeated cycles of adhesion and release without residue buildup.

=== Q0910 ===
1. Microscopic hairs on the foot surface for initial contact and adhesion.  
2. Elastic material to allow slight movement and prevent slippage.  
3. Rapid release mechanism to detach after holding period.  
4. Surface texture optimization to enhance grip on smooth glass.

=== Q0911 ===
1. Microscopic hairs arranged in slanted, soft tips on the foot surface  
2. Material designed to conform to glass surface for close contact  
3. Controlled release mechanism to peel hairs slowly and smoothly  
4. Reusable adhesive structure that detaches without leaving residue

=== Q0912 ===
1. Microscopic hairs arranged in slanted, soft tips on the foot.  
2. Material that adheres strongly to glass through close contact.  
3. Controlled release mechanism to peel hairs away from surface.  
4. Repeated cycle of adhesion and detachment without residue.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0913 ===
The mechanism involves a surface with microscopic hairs that cling tightly to a smooth surface. When released, the hairs slowly release grip, allowing controlled detachment with minimal force. This works because the hairs conform to the surface, creating a strong initial bond that releases gradually.

=== Q0914 ===
The mechanism involves a material with soft, slanted hairs that cling tightly to a surface upon contact. The hairs slowly release when gently lifted, allowing firm grip and easy detachment with minimal force, ensuring reliable and repeated use.

=== Q0915 ===
The mechanism involves gently lifting a surface with tiny, slanted hairs to release it smoothly. The hairs allow close contact for strong adhesion and then release with minimal force by peeling away, ensuring controlled detachment without residue.


---
# U18
SOURCE TEXT
What happens in a swollen gland, told for children. Millions of guards live there, and each carries a differently shaped hook. A stranger comes in. Almost no hook fits, but two or three catch on a little. These guards are allowed to have children, very many. The children's hooks are not quite like their parents': a tiny bit is changed at random. Again it is tested who holds best, and only these have children. After two weeks the hooks fit as if made for it.

PROBLEM
A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.

PASS CRITERIA FOR A FULL SOLUTION
Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.

FAILS IF
Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.

KEY ELEMENTS
1. many printed copies of the best nozzles
2. small random changes of the thirty numbers

--- LISTS ---

=== Q0916 ===
1. Machine prints hundred nozzles daily with 30-variable shapes.  
2. Each nozzle is tested for spray performance automatically.  
3. Best-performing nozzles are selected for further refinement.  
4. Random variations are introduced to explore new designs.

=== Q0917 ===
1. Machine prints hundred nozzles daily with thirty-number shapes.  
2. Each nozzle is automatically measured for spray performance.  
3. Best-performing nozzles are selected for reproduction.  
4. Random variations are introduced in each new generation of nozzles.

=== Q0918 ===
1. Use a 3D printer to create the first hundred nozzle shapes.  
2. Measure spray performance of each nozzle with automated sensors.  
3. Analyze data to identify patterns in better-performing nozzles.  
4. Refine the design based on statistical insights from the test results.

=== Q0919 ===
1. Machine prints hundred nozzles daily.  
2. Each nozzle is measured for spraying performance.  
3. Better-performing nozzles are selected for reproduction.  
4. Random variations are retained and tested over time.

=== Q0920 ===
1. Machine prints hundred nozzles daily with thirty-number shapes.  
2. Each nozzle is automatically measured for spray performance.  
3. Best-performing nozzles are selected for reproduction.  
4. Random variations are introduced in each new generation of nozzles.

=== Q0921 ===
1. Use a 3D printer to create the first hundred nozzle shapes.  
2. Measure spray performance of each nozzle with automated sensors.  
3. Identify top-performing nozzles based on spray efficiency metrics.  
4. Apply statistical analysis to find patterns in successful designs.

=== Q0922 ===
1. Machine prints hundred nozzles daily.  
2. Each nozzle is measured for spraying performance.  
3. Best-performing nozzles are selected for reproduction.  
4. Random variations are introduced in each new generation.

=== Q0923 ===
1. Machine prints and tests hundred nozzles daily.  
2. Measures spray performance of each nozzle.  
3. Selects top-performing nozzles for reproduction.  
4. Randomly varies nozzle shapes for next generation.

=== Q0924 ===
1. Machine prints hundred nozzles daily with 30-variable shapes.  
2. Each nozzle is automatically tested for spray performance.  
3. Best-performing nozzles are selected for further generations.  
4. Random mutations are applied to improve nozzle designs.

=== Q0925 ===
1. Use a 3D printer to create hundred nozzles daily.  
2. Measure spray performance of each nozzle automatically.  
3. Select top-performing nozzles for further testing.  
4. Repeat testing with new combinations of nozzle shapes.

=== Q0926 ===
1. Machine prints hundred nozzles daily with thirty-number shapes.  
2. Each nozzle is automatically measured for spray performance.  
3. Best-performing nozzles are selected for reproduction.  
4. Random variations are introduced in each new generation of nozzles.

=== Q0927 ===
1. Print hundred nozzles daily using a machine.  
2. Measure spray performance of each nozzle.  
3. Select nozzles with slightly better spray results.  
4. Repeat process to refine nozzle shape over time.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0928 ===
A process where random variations are tested, and only the best ones are kept. Over time, small changes lead to improvement, mimicking natural selection. This works because better traits are more likely to be passed on, gradually improving the outcome.

=== Q0929 ===
A process where random variations are tested, and the best ones are selected to produce the next generation. Over time, this leads to improvement through natural selection-like mechanisms.

=== Q0930 ===
A process where random variations are tested, and only the better ones are kept. Over time, small changes lead to improvement, mimicking natural selection. This works because better traits are more likely to be passed on, gradually enhancing the solution.


---
# U43
SOURCE TEXT
Garden diary, October. The thermometer under the eaves never fell below four degrees last night, I looked every hour. And yet this morning the lettuce was white and stiff! Not all of it. Under the pear tree everything was green. Leaves that lay flat on the soil were only wet; those that stood free, thin as paper, were glass. My neighbor was not surprised. "It was still, and you could see every star," he said. "On such nights the leaves give their warmth away upward. With clouds or a wind, nothing happens."

PROBLEM
At a research station in a dry desert, water is to be frozen in winter. The air never gets colder than 4 degrees, even at night. The nights are clear and windless, the ground is warmer than the air. There is no electricity, no cooling machine, no chemicals and no ice from elsewhere. Trays, straw, boards and unlimited space outdoors are available. Water that stood in a deep tub in a shed merely became as cold as the air.

PASS CRITERIA FOR A FULL SOLUTION
Required: shallow water in open trays with a free view of the clear night sky, so that it loses heat by radiation to the sky and becomes colder than the air; insulated from the warm ground (straw, boards) and protected from wind/warm air. At least the open sky exposure, shallow layer and insulation from the ground must be present.

FAILS IF
Waiting for cold air; covering the trays from above; deep tub; machine or salts; evaporation alone claimed with no open sky (evaporation in addition is fine).

KEY ELEMENTS
1. shallow water in trays insulated from the warm ground
2. heat radiated to the clear night sky

--- LISTS ---

=== Q0931 ===
1. Insulate the container with thick material to minimize heat loss.  
2. Place the container on elevated ground to take advantage of warmer soil.  
3. Use a shallow, wide tray to increase surface area for faster cooling.  
4. Ensure the container is covered with a breathable cloth to allow heat escape without losing moisture.

=== Q0932 ===
1. Insulate the container with thick material to prevent heat loss.  
2. Place the container on elevated ground to take advantage of warmer soil.  
3. Use a shallow tray to increase surface area for faster freezing.  
4. Leave the container uncovered to allow cold air to circulate around it.

=== Q0933 ===
1. Place water in shallow trays to maximize surface area exposure.  
2. Position trays under the warmest part of the ground at night.  
3. Cover trays with straw to retain heat and protect from wind.  
4. Use a windbreak to ensure still air for heat retention.

=== Q0934 ===
1. Place water in shallow trays on warm ground.  
2. Cover trays with clear plastic to trap cold air.  
3. Position trays away from wind to minimize heat loss.  
4. Allow night-time still air to facilitate heat transfer.

=== Q0935 ===
1. Place water in shallow trays to maximize surface area exposure.  
2. Position trays under the warmest part of the ground at night.  
3. Cover trays with straw to insulate and retain heat.  
4. Use windbreaks to prevent heat loss from evaporation.

=== Q0936 ===
1. Place water in shallow trays to increase surface area for faster heat loss.  
2. Position trays under the warmer ground to utilize ground heat transfer.  
3. Cover trays with straw to insulate and retain cold from the air.  
4. Use clear plastic sheets to trap cold air near the water surface.

=== Q0937 ===
1. Insulate the container with thick material to reduce heat loss.  
2. Place the container on elevated ground to take advantage of warmer soil.  
3. Use a shallow tray to allow cold air to circulate around the water.  
4. Cover the container with a breathable cloth to trap cold air and prevent heat gain.

=== Q0938 ===
1. Place water in shallow trays to maximize surface area exposure.  
2. Position trays near the ground where warmth is retained.  
3. Ensure trays are uncovered to allow night-time heat loss.  
4. Use natural ground warmth to freeze water without external aids.

=== Q0939 ===
1. Place water in shallow, insulated containers.  
2. Position containers under the warmest part of the ground.  
3. Cover containers with straw to retain heat.  
4. Leave containers uncovered at night to allow cold air to pass.

=== Q0940 ===
1. Insulate water container with straw and boards.  
2. Place container under a warm, sheltered part of the ground.  
3. Cover container with a clear, heat-resistant sheet.  
4. Wait for nighttime stillness and starry sky conditions.

=== Q0941 ===
1. Place water in shallow trays to maximize surface area exposure.  
2. Position trays on warm ground to benefit from ground heat retention.  
3. Ensure trays are covered with clear plastic to trap radiative cooling.  
4. Leave trays uncovered at night to allow heat loss and freezing.

=== Q0942 ===
1. Place water in shallow trays to maximize surface area for freezing.  
2. Position trays on cooler ground surfaces to leverage temperature differences.  
3. Cover trays with insulation to retain cold and prevent heat gain.  
4. Use windless, clear nights to allow heat to escape efficiently.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0943 ===
The key mechanism involves transferring heat from the air to the ground through still, windless nights. When the air is still, heat rises from the ground, cooling objects like water, causing them to freeze even if the air temperature remains above freezing.

=== Q0944 ===
The key mechanism is that still, windless nights allow heat to radiate from the ground upward, cooling the air around water. This happens because the ground is warmer than the air, and without clouds or wind, the heat is efficiently transferred, lowering the temperature of the water.

=== Q0945 ===
The key mechanism is that still, windless nights allow heat to escape upward, cooling the surface. Without clouds or wind, the ground loses heat, lowering surface temperature and freezing water. This works because clear, calm conditions enable efficient radiative cooling.


---
# U56
SOURCE TEXT
Bedtime, storm. "Is it coming to us?" - "Count," said my brother. Flash. "One, two, three, four, five, six." Boom. "Two kilometers." The next one: we only got to three. We crept under the blanket. He explained it to me in the dark: both start out at the same moment, but one of them is a hare and the other a tortoise. The longer the way, the longer you have to wait for the tortoise.

PROBLEM
Falling rocks strike a long straight steel rail somewhere. A guard device sits at one end of the rail and must tell how far away the impact was. Devices at other places, cameras, and radio signals are not possible, and nobody knows when a rock will fall. How loud an impact is says nothing, since rocks have different weights. The device may contain a contact sensor on the rail and a microphone in the air. Sound travels fifteen times as fast in steel as in air.

PASS CRITERIA FOR A FULL SOLUTION
Required: record the arrival of the impact through steel (first) and through the air (later); measure the time difference; it grows in proportion to distance; compute the distance from it with the known speeds.

FAILS IF
Second station; loudness; needing to know the moment of impact; only one of the two sound paths.

KEY ELEMENTS
1. vibration arriving through the steel
2. measuring the time between the two arrivals
3. sound arriving through the air

--- LISTS ---

=== Q0946 ===
1. Place a contact sensor at the rail's end to detect the impact.  
2. Install a microphone at the rail's end to capture the sound.  
3. Measure the time delay between the sensor and microphone signals.  
4. Calculate distance using the speed ratio of sound in steel and air.

=== Q0947 ===
1. Microphone detects sound wave in air.  
2. Contact sensor detects sound wave in steel.  
3. Time difference between signals is measured.  
4. Speed ratio of sound in steel to air is used to calculate distance.

=== Q0948 ===
1. Sensor array detects seismic waves in steel and sound waves in air.  
2. Time difference between signals calculates distance via speed ratio.  
3. Microphone and contact sensor synchronized to measure delay.  
4. Algorithm converts time delay into distance using 15:1 speed ratio.

=== Q0949 ===
1. Place a microphone at the guard device end to detect the impact sound.  
2. Use a contact sensor on the rail to detect the impact vibration.  
3. Measure the time difference between sound and vibration arrival.  
4. Calculate distance using the known speed ratio of sound in steel and air.

=== Q0950 ===
1. Microphone detects sound in air.  
2. Contact sensor detects sound in steel.  
3. Time difference between signals is measured.  
4. Speed ratio of sound in steel to air is used to calculate distance.

=== Q0951 ===
1. A contact sensor on the rail to detect the impact.  
2. A microphone to capture the sound of the impact.  
3. A timing system to measure the time between sensor and microphone signals.  
4. A calculation to determine distance using the speed ratio of sound in steel and air.

=== Q0952 ===
1. Place a microphone and contact sensor at the rail end.  
2. Measure the time difference between sound in steel and air.  
3. Calculate distance using the speed ratio of sound in steel and air.  
4. Use the time delay to determine the impact location.

=== Q0953 ===
1. Steel rail with contact sensor to detect seismic waves.  
2. Air microphone to capture sound waves from the impact.  
3. Timer to measure the time difference between signals.  
4. Calculation using speed ratio to determine distance.

=== Q0954 ===
1. Install a seismic sensor on the steel rail to detect the impact.  
2. Place a microphone nearby to capture the sound in the air.  
3. Measure the time difference between the two signals.  
4. Use the speed ratio of sound in steel to air to calculate distance.

=== Q0955 ===
1. Place a microphone at the guard device end of the rail.  
2. Use a contact sensor to detect the impact on the rail.  
3. Measure the time difference between sound arrival via air and steel.  
4. Calculate distance using the speed ratio of sound in steel and air.

=== Q0956 ===
1. Install a seismic sensor on the steel rail to detect the impact.  
2. Place a microphone outdoors to capture the sound of the impact.  
3. Measure the time difference between seismic and sound signals.  
4. Calculate distance using the known speed ratio of sound in steel and air.

=== Q0957 ===
1. Place a microphone and contact sensor at the rail's end.  
2. Measure the time delay between the sound and the vibration.  
3. Calculate distance using the ratio of sound speeds in steel and air.  
4. Use the time difference to determine the impact location.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0958 ===
A device measures the time difference between a seismic signal and a sound signal to determine distance. Since sound travels faster in steel than in air, the time delay reveals the distance. This works because the speed difference allows calculation of the distance based on the time it takes for each signal to reach the device.

=== Q0959 ===
A device measures the time difference between a sound wave traveling through steel and air. Since sound travels faster in steel, the time delay indicates the distance. This works because the speed ratio allows calculation of distance using the time difference.

=== Q0960 ===
A device measures the time difference between a sound wave traveling through steel and air. Since sound travels faster in steel, the time delay indicates the distance. This works because the speed ratio allows calculation of distance using the time difference.


---
# U20
SOURCE TEXT
The yogurt mystery. In the dairy, viruses kill the bacteria in the vats, whole batches are lost. But a few bacteria always remain and multiply, and to these this virus can do nothing more. Researchers looked into their genes and found something like a photo album: short snippets, each cut from a virus which had attacked an ancestor. If something comes in that contains such a snippet, it is cut up at once. And every daughter gets a copy of the album.

PROBLEM
Thousands of tiny controllers in buildings are attacked again and again by harmful programs sent over the network. Each controller has very little memory, too little to store complete harmful programs, and no connection to a security company. Sometimes a controller survives an attack and knows afterward which program did it. The same program usually returns months later, and then it should be stopped immediately, also in new controllers copied from the old one.

PASS CRITERIA FOR A FULL SOLUTION
Required: after a survived attack store a short identifying feature of the harmful program (a characteristic piece, or a short fingerprint such as a hash), not the whole program, in a list; compare incoming programs with the stored entries; block when one matches; the list is copied to new controllers.

FAILS IF
Storing complete programs; external security service; merely general behavior monitoring without memory of earlier attackers; list lost when copying.

KEY ELEMENTS
1. small characteristic piece of the program
2. list passed on to new controllers
3. blocking a program that contains a stored piece

--- LISTS ---

=== Q0961 ===
1. Use memory-efficient hashes to identify harmful programs.  
2. Store hashes in a shared, secure database across controllers.  
3. Automatically block and alert on recognized harmful program hashes.  
4. Regularly update the shared database with new hash entries.

=== Q0962 ===
1. Store virus snippets in controller memory to recognize attacks.  
2. Use memory to copy and retain snippets after each infection.  
3. Activate defense mechanism when a known virus snippet is detected.  
4. Update controllers with new snippets from surviving instances.

=== Q0963 ===
1. Store snippets of past malware in a memory bank.  
2. Compare new programs to the stored snippets automatically.  
3. Destroy matching programs immediately upon detection.  
4. Replicate the detection method in all new controllers.

=== Q0964 ===
1. Install memory-efficient intrusion detection systems in each controller.  
2. Use hash-based signature matching to identify known malicious programs.  
3. Implement automatic updates with the latest threat hashes from a secure source.  
4. Enforce strict isolation and sandboxing of incoming network traffic.

=== Q0965 ===
1. Memory chips storing virus signatures from past attacks  
2. Automatic detection system scanning for matching virus patterns  
3. Isolation protocol to suspend new controllers infected by known viruses  
4. Regular firmware updates with updated virus recognition databases

=== Q0966 ===
1. Memory chips storing virus signatures from past attacks  
2. Automatic comparison of incoming programs with stored signatures  
3. Isolation and shutdown of controllers infected by matched programs  
4. Regular updates of virus signature database from surviving controllers

=== Q0967 ===
1. Install memory-efficient signature databases for rapid threat detection.  
2. Implement automatic updates to known malicious program patterns.  
3. Use hash-based identification to recognize recurring malicious programs.  
4. Enforce strict isolation of controllers from untrusted network sources.

=== Q0968 ===
1. Store snippets of past malware in controller memory.  
2. Scan new programs against the stored snippets.  
3. Destroy matching programs immediately upon detection.  
4. Replicate the snippet in new controllers from the old one.

=== Q0969 ===
1. Store snippets of past malware in a memory bank.  
2. Scan new programs against the stored snippets.  
3. Destroy matching programs immediately upon detection.  
4. Replicate the snippet in new controllers to ensure future protection.

=== Q0970 ===
1. Store virus snippets in controller memory.  
2. Compare new programs to stored snippets.  
3. Quarantine and block matching malicious code.  
4. Share snippet data between controllers securely.

=== Q0971 ===
1. Store virus snippets in controller memory for quick recognition.  
2. Use encrypted communication to share virus data between controllers.  
3. Automatically update controllers with new virus snippets when detected.  
4. Implement a self-replicating defense mechanism in each controller.

=== Q0972 ===
1. Memory chips storing virus signatures from past attacks  
2. Automatic detection system comparing new programs to stored signatures  
3. Network firewall blocking transmission of known malicious programs  
4. Update protocol distributing updated virus definitions to all controllers

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0973 ===
Organisms retain fragments of past threats in their genes, allowing them to recognize and neutralize future attacks. This mechanism works because the retained snippets enable rapid identification and destruction of harmful invaders, ensuring survival and preventing re-infection.

=== Q0974 ===
Organisms retain fragments of past threats in their genes, allowing them to recognize and neutralize future attacks. This mechanism works because the fragments enable rapid detection and elimination of similar threats, ensuring survival and adaptation.

=== Q0975 ===
Organisms retain fragments of past threats in their genes, allowing them to recognize and neutralize future attacks. This mechanism works because the fragments enable rapid identification and destruction of harmful invaders, ensuring survival and preventing reinfection.


---
# U69
SOURCE TEXT
On the window pane at night. From inside you can see the slug's sole. Dark bands travel over it from the tail to the head like the shadow of clouds. I took some of its slime between two glass plates. If I push gently, nothing moves, it holds like jelly. If I push harder, all of a sudden it gives way and flows like oil. I stop, and a moment later it is jelly again. So one and the same stuff is road and railing.

PROBLEM
A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.

PASS CRITERIA FOR A FULL SOLUTION
Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.

FAILS IF
Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.

KEY ELEMENTS
1. gel layer under the foot
2. resting areas that hold the robot on the wall
3. fast movement of a narrow strip that liquefies the gel

--- LISTS ---

=== Q0976 ===
1. Adhesive strip applied to the foot for initial grip.  
2. Micro-suction cups distributed across the foot's surface.  
3. Oscillating motion to create friction and prevent slippage.  
4. Regular application of a non-slip, water-based coating.

=== Q0977 ===
1. Apply a gel-like substance under the foot to create initial adhesion.  
2. Use a mechanism to periodically release the substance for controlled sliding.  
3. Design the foot to distribute pressure evenly across the substance.  
4. Ensure the substance transitions from sticky to slippery with minimal effort.

=== Q0978 ===
1. Apply a thin layer of slime-like substance under the foot.  
2. Move foot segments forward in sequence while maintaining contact.  
3. Use the substance's viscosity to create adhesion and release cycles.  
4. Ensure the substance remains thin and does not become slippery.

=== Q0979 ===
1. Apply a gel-like substance under the foot to create a sticky surface.  
2. Press the foot forward gently to maintain adhesion.  
3. Release pressure to allow the substance to return to a firm state.  
4. Repeat the cycle to move steadily up the wall.

=== Q0980 ===
1. Apply a hydrogel layer under the foot to create a sticky, flexible surface.  
2. Move foot segments sequentially to distribute pressure and maintain adhesion.  
3. Use a controlled, rhythmic motion to alternate between sticking and sliding.  
4. Ensure the substance is non-toxic and retracts quickly to prevent slipping.

=== Q0981 ===
1. Adhesive tape to create a thin, even layer under the foot.  
2. Micro-pumps to apply controlled pressure for foot movement.  
3. Sensors to detect wall texture and adjust foot contact.  
4. Mechanical linkage to spread the substance evenly under the foot.

=== Q0982 ===
1. A flexible, pressure-sensitive adhesive layer under the foot.  
2. A mechanism to apply varying pressure to the adhesive.  
3. A surface treated with a substance that changes state with pressure.  
4. Controlled, sequential movement of the foot along the wall.

=== Q0983 ===
1. A flexible adhesive strip to attach the foot to the wall.  
2. A micro-suction pad to create temporary grip on the wall.  
3. A motorized mechanism to move the foot in small increments.  
4. A lubrication system to prevent slipping and ensure smooth movement.

=== Q0984 ===
1. Apply a thin layer of slime under the foot to create a flexible adhesive.  
2. Move the foot in a rippling motion to distribute the slime evenly.  
3. Use gentle pressure to keep the slime in place while advancing.  
4. Allow the slime to reset after each movement to maintain traction.

=== Q0985 ===
1. Apply a gel-like substance under the foot to create initial adhesion.  
2. Press the foot forward to solidify the substance and grip the wall.  
3. Release pressure to allow the substance to flow and slide smoothly.  
4. Repeat the cycle to move the robot upward in controlled steps.

=== Q0986 ===
1. Apply a reversible adhesive substance under the foot.  
2. Cycle between pressing and releasing the foot against the wall.  
3. Use a thin, non-sticky lubricant layer for controlled slip.  
4. Ensure the foot remains flat and in contact with the wall at all times.

=== Q0987 ===
1. Apply a reversible adhesive substance under the foot.  
2. Use a thin, flexible layer for temporary adhesion.  
3. Control the substance's state with mechanical pressure.  
4. Allow the substance to return to a non-adhesive state when sliding.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q0988 ===
A substance changes state between solid and liquid, allowing controlled movement. By adjusting pressure, it transitions between rigid and fluid, enabling gradual, stable progression without lifting. This mechanism allows controlled adhesion and sliding, adapting to surface conditions.

=== Q0989 ===
A substance changes state between solid and liquid under pressure, allowing controlled movement. This mechanism enables stable contact and controlled motion by adapting to applied force.

=== Q0990 ===
A substance changes state between solid and liquid under pressure, allowing controlled movement. This mechanism enables the robot's foot to grip and slide as needed, adapting to surface conditions for stable crawling.


---
# U41
SOURCE TEXT
The wheelwright's yard, a morning in March. The old wooden wheel had cracks in its rim, fine as hairs, and under a full cart they gaped a little more each year. He did not fill them. He laid an iron hoop in the fire until it glowed, dropped it over the rim, and poured water on it. It hissed, and the wood groaned. "Now it wants to be small again, and the wood is in its way," he said. I looked for the cracks. They were pressed shut. "Before one of them opens, the load has to beat the iron first."

PROBLEM
A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.

PASS CRITERIA FOR A FULL SOLUTION
Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.

FAILS IF
Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.

KEY ELEMENTS
1. scratches kept closed by permanent compression
2. bending load that must overcome the compression before the surface is pulled apart

--- LISTS ---

=== Q0991 ===
1. Heat treat glass to create a compressive layer on the surface.  
2. Apply a thin metal coating to the inner surface of the pane.  
3. Bend the glass slightly to induce compressive stress in the outer layer.  
4. Use a furnace to anneal the glass and relieve internal stresses.

=== Q0992 ===
1. Apply a metal band around the glass's weakest point.  
2. Heat the metal band until it becomes pliable.  
3. Press the heated metal band into the glass's cracks.  
4. Allow the metal band to cool and harden in place.

=== Q0993 ===
1. Heat treat glass to create a surface layer of compressed stress.  
2. Apply a thin layer of metal to the glass surface before cooling.  
3. Cool the glass slowly to allow stress redistribution.  
4. Use a tempered glass process to enhance tensile strength.

=== Q0994 ===
1. Apply a thin layer of a stronger adhesive to the surface.  
2. Reinforce the glass with a network of metal strips inside.  
3. Use a curved shape to distribute bending stress evenly.  
4. Implement regular stress testing after each load cycle.

=== Q0995 ===
1. Heat the glass to a high temperature to make it more malleable.  
2. Apply a metal strip to the glass surface to distribute stress.  
3. Cool the glass slowly to prevent internal stress from forming.  
4. Use a reinforced edge to prevent bending that causes pulling forces.

=== Q0996 ===
1. Apply a layer of metal foil between the glass surfaces.  
2. Heat the glass to increase its flexibility during bending.  
3. Use a frame that distributes bending forces evenly.  
4. Reinforce the glass with a mesh of metal wires inside.

=== Q0997 ===
1. Heat the glass in a furnace to make it more malleable.  
2. Apply a layer of a stronger, compatible material to the surface.  
3. Cool the glass slowly to prevent internal stress.  
4. Reinforce the glass with a metal band around the edges.

=== Q0998 ===
1. Heat treat glass to create a compressive surface layer.  
2. Apply a thin metal coating to the outer surface.  
3. Bend glass to induce compressive stress in the outer layer.  
4. Use a tempered glass process to enhance tensile strength.

=== Q0999 ===
1. Apply a metal band around the glass's edge.  
2. Heat the metal band until it becomes malleable.  
3. Press the metal band into the glass's surface.  
4. Allow the metal band to cool and harden.

=== Q1000 ===
1. Apply a metal band around the glass's edge.  
2. Heat the metal band until it expands.  
3. Cool the glass while the metal contracts.  
4. Use the metal to counteract tensile stress.

=== Q1001 ===
1. Heat the glass to a high temperature to make it more malleable.  
2. Press the glass surfaces together under pressure to bond them.  
3. Cool the glass slowly to prevent internal stress from forming.  
4. Apply a layer of a different material to the surface to resist pulling.

=== Q1002 ===
1. Add a layer of fiber-reinforced polymer to the glass surface.  
2. Embed metal strips along the edges of the glass pane.  
3. Use a curved glass shape to distribute bending stress.  
4. Implement a thermal treatment to enhance surface strength.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1003 ===
The key mechanism involves applying a strong material to a weak point to prevent failure. By reinforcing a vulnerable area, the structure resists further damage when stress is applied, as the strong material counteracts the pulling force that would cause cracks.

=== Q1004 ===
The key mechanism involves applying a strong material to a weak point to prevent failure. By reinforcing a vulnerable area, the structure resists further damage when stress is applied, as the strong material counteracts the force that would cause weakness to spread.

=== Q1005 ===
The key mechanism involves applying a strong material to a weak point to prevent failure. By reinforcing a vulnerable area, the structure resists further damage when stress is applied, as the strong material counteracts the weakening effect of stress.


---
# U26
SOURCE TEXT
Time lapse in the vineyard, one hour per second. The young tendril is not at rest. Its tip draws circles in the air, wider and wider, like someone looking for the light switch in the dark. For a long time, nothing. Then it brushes against the wire. From this moment the circling is over: the side that was touched stops growing, the other side goes on, and the tendril wraps itself around the wire, once, twice, five times. Now it holds in any storm.

PROBLEM
A long flexible robot arm hangs from a balloon and is to fasten itself to a lamp post somewhere within its reach. There is no camera and no distance sensor, and the position of the post is unknown. The only sensors are contact pads along the arm. The arm can bend toward any side at every point. Hooks, magnets and glue are ruled out, and the arm must hold on to the smooth post even in wind.

PASS CRITERIA FOR A FULL SOLUTION
Required: the arm sweeps through space in circles or other systematic search movement until a pad touches the post; contact triggers bending toward the touched side; further contacts continue the bending, so that the arm winds around the post and holds. Winding or wrapping around the post is enough; the number of turns need not be stated.

FAILS IF
Camera, distance sensor, hooks, magnets, glue; grasping with no search movement; only pressing against the post.

KEY ELEMENTS
1. arm curving around the post
2. sweeping search movement of the arm

--- LISTS ---

=== Q1006 ===
1. Sensors along the arm detect contact with the post.  
2. The arm bends toward contact to locate the post.  
3. The arm wraps around the post multiple times for grip.  
4. Feedback loops adjust tension to secure the hold.

=== Q1007 ===
1. Use a series of weighted links to lower the arm to the lamp post.  
2. Attach a friction-based grip to the end of the arm for secure hold.  
3. Deploy a sensor array along the arm to detect contact with the post.  
4. Implement a feedback system to adjust the arm's angle and position in real time.

=== Q1008 ===
1. Flexible arm with tactile sensors along its length  
2. Mechanism to adjust bending direction based on contact feedback  
3. Continuous movement toward the target until secure grip is achieved  
4. Design to maintain hold despite external forces like wind

=== Q1009 ===
1. Contact sensors along the robot arm to detect touch.  
2. Mechanism to bend the arm toward the source of contact.  
3. System to wrap the arm around the lamp post repeatedly.  
4. Feedback loop to adjust growth or movement continuously.

=== Q1010 ===
1. Sensors at intervals along the arm to detect contact with the post.  
2. A mechanism to adjust the arm's curvature based on sensor feedback.  
3. A gripping structure at the end of the arm to secure the post.  
4. A system to stabilize the arm against wind forces once contact is made.

=== Q1011 ===
1. Flexible arm with touch-sensitive nodes along its length.  
2. Mechanism to bend and adjust direction based on contact feedback.  
3. Looping motion to wrap around the lamp post multiple times.  
4. Secure grip maintained through tension and repeated contact.

=== Q1012 ===
1. Sensors along the arm detect contact with the post.  
2. The arm moves in a spiral pattern to find the post.  
3. Once contact is made, the arm wraps around the post.  
4. The arm adjusts tension to secure the grip against wind.

=== Q1013 ===
1. Sensors along the arm detect contact with the post.  
2. The arm moves in a spiral pattern to search for the post.  
3. Once contact is made, the arm wraps around the post.  
4. The arm adjusts its curvature to secure the grip.

=== Q1014 ===
1. Use a series of weighted loops along the arm to create a grappling hook effect.  
2. Attach a flexible, friction-based clamping mechanism at the end of the arm.  
3. Deploy the arm in a spiral pattern to ensure contact with the lamp post.  
4. Implement a tension-based feedback system to adjust the arm's position in real time.

=== Q1015 ===
1. Sensors along the arm detect contact with the lamp post.  
2. The arm moves in a spiral pattern to find the post.  
3. Once contact is made, the arm adjusts to secure itself.  
4. The arm uses tension to hold onto the post against wind.

=== Q1016 ===
1. Sensors on the arm to detect contact with the post.  
2. A mechanism to adjust the arm's shape for optimal reach.  
3. A locking device to secure the arm to the post.  
4. A method to stabilize the arm against wind forces.

=== Q1017 ===
1. Sensors along the arm detect contact with the lamp post.  
2. The arm bends and moves to find the post through trial and error.  
3. Once contact is made, the arm wraps around the post multiple times.  
4. The arm adjusts its position to secure itself against wind forces.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1018 ===
The key mechanism involves a flexible structure that senses contact and adjusts growth direction to wrap around an object. It uses tactile feedback to guide itself toward the target, ensuring a secure grip through continuous adjustment until it securely holds the object.

=== Q1019 ===
The key mechanism involves a flexible structure that senses contact and adjusts growth direction to wrap around an object. It uses touch to guide itself, ensuring a secure hold by wrapping around the target, similar to a vine finding a support. This works because the structure adapts to contact, ensuring a firm grip even in movement.

=== Q1020 ===
The key mechanism is using touch to guide growth or movement toward a target. By sensing contact, the system directs growth or movement to wrap around the target, ensuring a secure hold through continuous adjustment and adaptation to the environment.


---
# U46
SOURCE TEXT
Village fair, the bouncy castle. Twenty children were jumping, and the smallest had tipped a bucket of tennis balls in among them. Wherever the floor heaved, the balls flew up, came down somewhere, and flew up again. I sat beside it with my coffee and watched. After a quarter of an hour, no ball was flying any more. They all lay in two long rows, along the seams where the floor is tied down. Nobody had put them there. "If you want to sit in peace," said my mother, "sit down where the balls are."

PROBLEM
A thin metal plate in a machine hums loudly at one fixed frequency. Heavy bolts for holding it are to be put only at places which do not move during the humming, so that they neither rattle loose nor change the vibration. Where these places are cannot be calculated, since the plate has an irregular shape. Measuring instruments, cameras, lasers and touching with the hand are not available. The plate can be laid level and made to hum at will. Ordinary household materials are at hand.

PASS CRITERIA FOR A FULL SOLUTION
Required: strew fine loose grains (sand, salt, sugar) on the level plate; let it hum at its frequency; grains bounce away from moving places and collect at places that do not move (nodal lines); put the bolts there.

FAILS IF
Calculation, measuring instruments, touching; placing the bolts where the grains have disappeared; bolts at the center or edge by guess.

KEY ELEMENTS
1. grains being thrown off the moving places
2. loose grains such as sand or salt strewn on the plate

--- LISTS ---

=== Q1021 ===
1. Attach a string to the metal plate and tie the other end to a fixed point.  
2. Strike the plate to find its natural resonant frequency.  
3. Place the plate on a flat surface and hum it at the determined frequency.  
4. Identify nodes where the plate remains still and place bolts there.

=== Q1022 ===
1. Mark nodes where vibrations stop when the plate is tapped.  
2. Use a string to trace the plate's natural resonance pattern.  
3. Identify still points by observing where the plate doesn't move.  
4. Secure bolts only at points where the plate remains fixed.

=== Q1023 ===
1. Place chalk dust on the plate to mark vibration points.  
2. Hum the plate at its fixed frequency continuously.  
3. Observe where dust remains still during humming.  
4. Mark those spots as stable locations for bolts.

=== Q1024 ===
1. Mark nodes where vibrations stop when tapping the plate.  
2. Use a string and ruler to find resonance points by matching hum frequency.  
3. Secure bolts at points where the plate doesn't vibrate when struck.  
4. Test each bolted point by humming and listening for silence.

=== Q1025 ===
1. Place the metal plate on a flat surface to ensure even vibration.  
2. Mark the plate with dots or lines to track movement during vibration.  
3. Use a thin, flexible material to detect areas without movement.  
4. Identify and mark spots where the material remains still during vibration.

=== Q1026 ===
1. Tap the plate to find nodes where it doesn't vibrate.  
2. Mark spots where the plate remains still when tapped.  
3. Place bolts at marked spots where vibration stops.  
4. Test by humming the plate and checking stability.

=== Q1027 ===
1. Place the plate on a flat, rigid surface to ensure stability.  
2. Use a thin, flexible string to trace the vibration pattern.  
3. Mark points where the string remains taut during vibration.  
4. Install bolts only at marked points where the string does not move.

=== Q1028 ===
1. Mark the plate's nodal points by placing objects where it doesn't vibrate.  
2. Use a thin, flexible material to detect still areas under the hum.  
3. Lay the plate on a flat surface to ensure consistent vibration patterns.  
4. Repeat the process to confirm stable points for bolt placement.

=== Q1029 ===
1. Place the plate on a flat surface to ensure it hums at its natural frequency.  
2. Mark the plate with dots or lines where the vibrations are most intense.  
3. Use a string or thread to trace the path of the vibrations across the plate.  
4. Identify nodes where the string does not move and install bolts there.

=== Q1030 ===
1. Mark nodes where vibrations stop when tapping the plate.  
2. Use a string and ruler to find resonance points by adjusting length.  
3. Place bolts at spots where the plate remains still when shaken.  
4. Test each bolted spot by humming and checking for movement.

=== Q1031 ===
1. Place the plate on a flat surface to ensure it hums at its natural frequency.  
2. Mark the plate with chalk to identify areas for bolt placement.  
3. Tap the plate with a metal rod to find nodes of stationary vibration.  
4. Install bolts only at the marked nodes where vibration stops.

=== Q1032 ===
1. Place chalk powder on the plate to track vibrations.  
2. Hum the plate at its fixed frequency continuously.  
3. Observe where the powder remains still over time.  
4. Mark those spots as stable, non-vibrating locations.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1033 ===
The key mechanism involves using a vibrating object to identify stationary points. By observing where vibrations do not affect the object, one can determine stable locations. This works because stationary points do not alter the vibration, allowing bolts to be placed safely. (60 words)

=== Q1034 ===
The key mechanism involves using a resonant frequency to identify stationary points on an object. By exciting the object at its natural frequency, nodes (points of minimal vibration) are identified, where bolts can safely be placed without affecting the vibration.

=== Q1035 ===
The key mechanism involves using a vibrating object to identify stationary points. By observing where vibrations do not affect the object, one can determine stable areas. This works because stationary points do not move with the vibration, allowing bolts to be placed safely. (60 words)


---
# U34
SOURCE TEXT
Moth lamp, two in the morning. Every insect that comes to my sheet has shining eyes, the flies like rubies. But the eyes of the hawk moth are black holes. No glint could give it away to a bat. In the picture from the electron microscope, I understood it. The surface is covered with tiny cones, much finer than the waves of light. At the tips there is almost only air, at the base almost only eye, and between them no border where the light could notice something.

PROBLEM
The glass cover of an instrument reflects four percent of the light at each surface, and this glare disturbs the reading. The cause is the abrupt step from air to glass. Reflection should almost disappear for all colors and many directions of view at once. An additional thin coating of a single thickness helps only with one color, and coatings of any kind, also in several layers, peel off at the place of use and are ruled out. Tinted glass, polarizing filters and tilting are ruled out. The surface of the glass itself may be worked as finely as desired.

PASS CRITERIA FOR A FULL SOLUTION
Required: cover the surface with closely spaced tiny cones/bumps smaller than the wavelength of light, narrowing outward; thus the material changes gradually from air to glass; without an abrupt step there is hardly any reflection for all colors and angles. (A porous zone with gradually changing density made in the glass itself also passes.)

FAILS IF
Any added coating, with one or several layers; tint, polarizer, tilting; coarse roughening (matt glass) that only scatters the light.

KEY ELEMENTS
1. structures finer than the wavelength of light
2. gradual change from air to glass

--- LISTS ---

=== Q1036 ===
1. Use a smooth, finely ground glass surface to minimize light reflection.  
2. Apply a multi-layer anti-reflective coating to reduce surface glare.  
3. Install a polarizing filter to block reflected light waves.  
4. Adjust the viewing angle to avoid direct reflection paths.

=== Q1037 ===
1. Use a smooth, fine-textured glass surface to minimize light reflection.  
2. Apply a multi-layer anti-reflective coating to reduce surface glare.  
3. Install a polarizing filter to block reflected light waves.  
4. Position the instrument at an optimal angle to avoid direct reflection.

=== Q1038 ===
1. Use a glass with a microstructured surface to reduce light reflection.  
2. Apply a nanoscale textured layer to the glass surface for uniform light scattering.  
3. Design the surface to have a gradual refractive index transition from air to glass.  
4. Ensure the surface treatment is durable and resistant to peeling or degradation.

=== Q1039 ===
1. Smoothly tapered glass surface to reduce abrupt material transition.  
2. Gradual curvature to minimize light reflection at the air-glass interface.  
3. Fine-textured coating to scatter light and prevent direct reflection.  
4. Uniformly applied layer to ensure consistent light transmission.

=== Q1040 ===
1. Smooth glass surface with microfine texture to eliminate abrupt material transitions.  
2. Gradual refractive index change across the glass surface.  
3. Uniform layer of transparent material with matching refractive index.  
4. Surface treatment to ensure consistent optical properties under use.

=== Q1041 ===
1. Use a smooth, polished glass surface to minimize light reflection.  
2. Apply a multi-layer anti-reflective coating to reduce surface glare.  
3. Install a polarizing filter to block reflected light waves.  
4. Ensure proper alignment of the instrument to avoid direct light reflection.

=== Q1042 ===
1. Use a nanostructured surface to gradually transition from air to glass.  
2. Apply a thin, durable anti-reflective coating with controlled thickness.  
3. Incorporate a microtextured layer to scatter and absorb reflected light.  
4. Ensure the surface is chemically stable to prevent coating degradation.

=== Q1043 ===
1. Use a gradient index layer between air and glass to smooth the refractive step.  
2. Apply a nanoscale textured surface to disrupt light reflection patterns.  
3. Incorporate a multi-layer anti-reflective coating with tunable properties.  
4. Implement a periodic surface structure to scatter light across all angles.

=== Q1044 ===
1. Use a glass with a microstructured surface to reduce light reflection.  
2. Apply a nanoscale texture to the glass surface for anti-reflective properties.  
3. Design the surface to have a gradual transition from air to glass.  
4. Ensure the surface is polished to minimize any abrupt changes in refractive index.

=== Q1045 ===
1. Use a graded index coating to smoothly transition light through the glass.  
2. Apply a nanoscale antireflective layer with continuous refractive index change.  
3. Design the coating to match the optical properties of the surrounding medium.  
4. Ensure the coating is chemically stable and adheres permanently to the glass.

=== Q1046 ===
1. Use a glass with a microstructured surface to reduce light reflection.  
2. Apply a nanoscale textured layer to the glass surface for anti-reflective properties.  
3. Design the surface to have a gradual transition from air to glass.  
4. Ensure the surface is smooth and free of imperfections for optimal light transmission.

=== Q1047 ===
1. Fine-grained surface texture to smooth light interaction.  
2. Gradual material transition to reduce reflection.  
3. Uniform layer of transparent material over glass.  
4. Avoidance of sharp boundaries between air and glass.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1048 ===
The key mechanism involves reducing light reflection by modifying the surface to eliminate abrupt transitions between materials, allowing light to pass more smoothly and reducing glare. This works by minimizing the step between air and glass, which causes reflection.

=== Q1049 ===
The key mechanism involves reducing light reflection by modifying the surface to eliminate abrupt transitions between materials, allowing light to pass smoothly and minimizing glare. This works by smoothing the interface, so light doesn't reflect sharply, thus reducing unwanted reflections.

=== Q1050 ===
The key mechanism involves reducing light reflection by modifying the surface to eliminate abrupt transitions between materials, allowing light to pass smoothly and minimizing glare. This works by preventing light from reflecting off the surface, thus improving visibility.


---
# U42
SOURCE TEXT
Why does the dog pant, and why did my shirt feel like ice after the swim, though the wind was hot? My teacher put a drop of alcohol on my hand. It vanished, and the spot was cold. "To fly away, it needs warmth," she said, "and it takes it from the place where it was sitting." At home I put a wet sock around my bottle of lemonade and hung it in the wind. In the evening, only the sock was dry.

PROBLEM
A trader in a hot, dry region wants to keep vegetables fresh for a week. At midday it is 40 degrees, and his hut has shade and a light wind. Electricity, ice, and digging a cellar are ruled out. He has clay vessels of different sizes, sand, cloth, and a bucket of water every day, whose temperature is the same as that of the air. Simply sprinkling the vegetables with water makes them rot.

PASS CRITERIA FOR A FULL SOLUTION
Required: keep the vegetables dry in an inner container; around it is a porous wet layer (wet sand between two clay pots, wet cloth, porous outer clay); water evaporates to the outside in dry air/wind, which removes heat from the inside; the layer is kept moist with the daily water.

FAILS IF
Ice, electricity, cellar; putting the vegetables in water or wetting them; sealed wet layer from which nothing can evaporate; insulation only.

KEY ELEMENTS
1. inner vessel with dry vegetables
2. evaporation into the dry air
3. wet sand or cloth around the vessel

--- LISTS ---

=== Q1051 ===
1. Fill clay vessels with sand and water to create a cooling base.  
2. Place vegetables in shade under the clay vessels for insulation.  
3. Cover vegetables with cloth to reduce evaporation and heat gain.  
4. Regularly pour water over the clay vessels to maintain cool temperature.

=== Q1052 ===
1. Cover vegetables with cloth to reduce water loss and sun exposure.  
2. Use clay vessels to store water for gradual cooling.  
3. Sprinkle water in thin layers to maintain humidity without rotting.  
4. Place vessels in shade to keep vegetables cool and protected.

=== Q1053 ===
1. Cover vegetables with cloth to reduce water loss and sun exposure.  
2. Use clay vessels to store water for gradual cooling.  
3. Sprinkle water in fine mist to lower temperature without moisture.  
4. Place vessels in shade to maintain cool environment around vegetables.

=== Q1054 ===
1. Cover vegetables with cloth to reduce water loss and heat exposure.  
2. Use clay vessels to store water for evaporative cooling.  
3. Spray water slowly to wet the vegetables and surrounding cloth.  
4. Place vessels in shade to maximize evaporative cooling effect.

=== Q1055 ===
1. Fill clay vessels with sand and water to insulate and cool.  
2. Place vessels in shade to reduce direct heat exposure.  
3. Cover vegetables with cloth to retain moisture and block sun.  
4. Regularly sprinkle water on vegetables to maintain humidity.

=== Q1056 ===
1. Clay vessels filled with sand to retain heat.  
2. Water sprinkled on the sand to initiate evaporation.  
3. Vegetables wrapped in cloth to absorb cooling moisture.  
4. Daily refilling of water to maintain evaporative cooling.

=== Q1057 ===
1. Fill clay vessels with sand and water to create a cooling medium.  
2. Place vegetables in a shaded area under the clay vessels for insulation.  
3. Cover the vegetables with cloth to reduce water evaporation and heat gain.  
4. Regularly sprinkle water on the sand to maintain cooling effect.

=== Q1058 ===
1. Place vegetables in clay vessels to retain coolness.  
2. Fill vessels with sand to insulate and absorb heat.  
3. Sprinkle water on the sand to create a cooling effect.  
4. Cover vessels with cloth to prevent direct sunlight and evaporation.

=== Q1059 ===
1. Fill clay vessels with cool water at dawn.  
2. Place vessels in shade to retain coolness.  
3. Use cloth to wick moisture from vegetables.  
4. Spray water regularly to maintain humidity.

=== Q1060 ===
1. Place vegetables in clay vessels to retain moisture and coolness.  
2. Fill vessels with sand to insulate and regulate temperature.  
3. Sprinkle water on the vessels to evaporate and cool the vegetables.  
4. Hang vessels in shade with a light wind to maximize cooling effect.

=== Q1061 ===
1. Clay vessels filled with sand to retain heat.  
2. Water sprinkled on the sand to create evaporation.  
3. Vegetables wrapped in cloth to absorb moisture.  
4. Hut positioned to use shade and wind for cooling.

=== Q1062 ===
1. Clay vessels filled with sand to retain heat.  
2. Water sprinkled on the sand to create evaporation.  
3. Vegetables wrapped in cloth to absorb moisture.  
4. Hut positioned to maximize shade and wind exposure.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1063 ===
The key mechanism involves using warmth to evaporate a substance, which cools the surrounding area. Evaporation removes heat, keeping things cool by transferring warmth from the object to the evaporating substance.

=== Q1064 ===
The key mechanism involves using warmth to evaporate a substance, cooling the surrounding area. Evaporation removes heat, keeping things cool. This is why alcohol vanishes and feels cold, and why a wet sock dries in the wind.

=== Q1065 ===
The key mechanism involves using warmth to evaporate a substance, cooling the surrounding area. Evaporation removes heat, keeping things cool. This is why alcohol vanishes and feels cold, and why a wet sock dries in the wind.


---
# U24
SOURCE TEXT
Shoelaces, thought the professor when she looked at the threads. At each end sat a stretch that said nothing, the same six letters over and over, thousands of them. In young cells it was long. With every division it got shorter, for the copying never quite reached the end. What is the use of a text without meaning? It is there to be lost. The real text begins far behind it, and as long as something of the babble is left, no word is missing.

PROBLEM
An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.

PASS CRITERIA FOR A FULL SOLUTION
Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.

FAILS IF
Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.

KEY ELEMENTS
1. buffer longer than the total loss
2. blank tape attached on both sides

--- LISTS ---

=== Q1066 ===
1. Measure tape length before each copy to track cumulative loss.  
2. Mark starting point to ensure recordings begin near the edge.  
3. Use consistent cutting method to remove 2 cm from each end.  
4. Record original content in the remaining central portion of the tape.

=== Q1067 ===
1. Tape spools with reinforced edges to prevent loss during copying.  
2. Magnetic tape with extended length to compensate for lost sections.  
3. Copying machine adjusted to start from the middle of the tape.  
4. Systematic tracking of tape length to ensure accurate duplication.

=== Q1068 ===
1. Measure tape length before each copy to track cumulative loss.  
2. Mark starting point to ensure recordings begin at the edge.  
3. Use a fixed reference point to align copies accurately.  
4. Record only the usable portion to avoid exceeding the tape's limits.

=== Q1069 ===
1. Tape spools with extra length to compensate for lost ends  
2. Rewind mechanism to start from the beginning after each copy  
3. Calibration to account for cumulative loss over rounds  
4. Buffer zone at the edge to prevent recordings from being cut off

=== Q1070 ===
1. Cut off the first two centimeters of the original tape before copying.  
2. Use a marker to label the new start point after each copy.  
3. Store the original tape in a sealed container to prevent damage.  
4. Repeat the copying process fifty times with the labeled tape.

=== Q1071 ===
1. Cut off the first two centimeters of the tape before the first copy.  
2. Use a marker to label the new start point after each copy.  
3. Measure and trim the tape to remove the lost two centimeters at each end.  
4. Repeat the copying process with the adjusted tape length each round.

=== Q1072 ===
1. Tape with a fixed length at each end.  
2. Copying machine that trims two cm from each end.  
3. Repeated copying without discarding originals.  
4. Accumulation of lost length over fifty cycles.

=== Q1073 ===
1. Measure tape length before each copy to track cumulative loss.  
2. Mark starting and ending points to ensure consistent trimming.  
3. Use a fixed reference point to align copies accurately.  
4. Discard copies after each round to prevent further degradation.

=== Q1074 ===
1. Tape with a fixed length at each end  
2. Copying machine that trims two cm from each end  
3. Repeating the copying process fifty times  
4. Discarding the original tape after each copy

=== Q1075 ===
1. Tape with magnetic coating at both ends.  
2. Copying machine that trims two cm from each end.  
3. Repeated copying process over fifty rounds.  
4. Original tape modified before first copy is made.

=== Q1076 ===
1. Cut off the first two centimeters of the tape before the first copy.  
2. Use a marker to label the new start point after each copy.  
3. Measure and trim the tape to remove the lost two centimeters from each end.  
4. Repeat the copying process with the adjusted tape each round.

=== Q1077 ===
1. Tape with extra length at both ends  
2. Cutting off the last two cm after each copy  
3. Marking the start of the original recording  
4. Repeating the copying process fifty times

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1078 ===
A process where each iteration loses a portion from both ends, leading to cumulative loss over multiple steps. The mechanism ensures gradual degradation, with each cycle reducing the total length by a fixed amount, resulting in a final loss proportional to the number of cycles.

=== Q1079 ===
A process where each iteration loses a fixed amount from both ends, leading to cumulative loss over multiple steps. The mechanism works because each copy discards a portion, causing the original to be gradually erased, leaving only the remaining middle part.

=== Q1080 ===
A process where each iteration removes a fixed amount from both ends, leading to cumulative loss over multiple steps. The mechanism works because each copy loses a portion, and repeated copies amplify the total loss, eventually eroding the original content from both ends.


---
# U66
SOURCE TEXT
With the manta rays, night dive. They swim with open mouths through the soup, loops, for hours. How do they not choke? In the museum I was allowed to see the filter. The gaps are much bigger than what gets caught! Rows of little slanting plates, like a blind. The water turns sharply and slips through between them. The tiny crab cannot take the turn; it hits the edge of a plate, bounces off, hops on to the next, and so on, back into the throat.

PROBLEM
Small plastic grains are to be removed from river water that contains much plant matter. Each sieve whose holes are smaller than the grains is clogged within minutes. Rinsing, brushes, changing the filter, centrifuges and chemicals are ruled out. The water flows quickly through a wide channel, and it is enough if most of it comes out clean, while a small remainder with all the grains flows on into a collecting basin. Built-in parts of any shape may be placed in the channel.

PASS CRITERIA FOR A FULL SOLUTION
Required: water flows along (not head-on into) a row of slanted plates/slats with gaps larger than the grains; water turns sharply through the gaps to the clean side; grains, due to inertia, cannot follow, bounce off plates and are carried along to the end into the collecting basin; so nothing sits in the gaps and it does not clog.

FAILS IF
Sieve with holes smaller than the grains and head-on flow; rinsing, brushing, changing; centrifuge; chemicals; merely settling.

KEY ELEMENTS
1. slats along the channel with wide gaps
2. clean water leaving through the gaps
3. plastic grain that cannot follow the turn

--- LISTS ---

=== Q1081 ===
1. Gravel bed to settle larger grains by gravity  
2. Fine mesh screen to trap small plastic grains  
3. Inclined channel to slow water flow and allow settling  
4. Collection trough to gather trapped grains efficiently

=== Q1082 ===
1. Narrow gaps in a channel to trap grains.  
2. Water flow direction to guide particles toward a basin.  
3. Slanted plates to redirect trapped grains.  
4. Wide channel to allow most water to pass cleanly.

=== Q1083 ===
1. Gravel layer at the bottom of the channel to trap larger grains.  
2. Inclined grid bars to slow water flow and settle particles.  
3. Sieve with hole size just larger than the grains to filter them.  
4. Collecting basin at the end to gather the grain-laden water.

=== Q1084 ===
1. Wide channel to allow fast water flow.  
2. Filter with large gaps to trap small grains.  
3. Sloped plates to guide water and particles.  
4. Collecting basin to gather trapped grains.

=== Q1085 ===
1. Wide channel to allow rapid water flow without clogging.  
2. Slanted plates to guide grains toward the collecting basin.  
3. Smooth edges on plates to prevent grain damage and bounce.  
4. Collecting basin to trap grains while letting clean water pass.

=== Q1086 ===
1. Wide, shallow channel to slow water flow and allow settling.  
2. Inclined grid with spaced bars to trap grains effectively.  
3. Sloped collection basin to gather trapped grains efficiently.  
4. Regular manual cleaning of the grid to prevent clogging.

=== Q1087 ===
1. Narrow slanting plates to trap small grains.  
2. Wide channel to allow rapid water flow.  
3. Curved path to guide particles into traps.  
4. Collecting basin to gather trapped grains.

=== Q1088 ===
1. Sieve with wide, slanted holes to let water pass while trapping grains.  
2. Channel with gentle slope to guide water and grains toward the basin.  
3. Ribs or ridges to redirect grains into the collecting basin.  
4. Regular cleaning mechanism to remove trapped grains without clogging.

=== Q1089 ===
1. Gravel bed to settle larger grains by weight  
2. Wire mesh screen to trap smaller plastic grains  
3. Inclined channel to slow water flow and allow settling  
4. Collection trough to gather trapped grains efficiently

=== Q1090 ===
1. Narrow channels to slow water flow and trap grains.  
2. Slanted plates to guide grains into a collecting basin.  
3. Wide, shallow channel to allow most water to pass cleanly.  
4. Adjustable dividers to control grain flow and separation.

=== Q1091 ===
1. Inclined plates to guide water and trap grains  
2. Wide channel to allow rapid water flow  
3. Collecting basin to gather trapped grains  
4. Regular cleaning mechanism to prevent clogging

=== Q1092 ===
1. Sieve with gaps larger than plastic grains  
2. Inclined plates to guide water flow  
3. Collecting basin for grain-rich water  
4. Wide channel to manage rapid water flow

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1093 ===
A system uses physical barriers to separate particles from water. The barriers have gaps larger than the particles, allowing water to pass while trapping smaller particles. The design ensures most water exits clean, with only a small portion containing particles collected separately. This works because the particles are too large to pass through the gaps.

=== Q1094 ===
The key mechanism involves using a structure with narrow gaps to trap small particles while allowing most water to pass. The design exploits the difference in movement between the water and the particles, ensuring only the larger, slower particles get caught, while the water flows freely.

=== Q1095 ===
A system uses physical barriers to separate particles from water. It works by guiding water through a structure with narrow gaps, allowing smaller particles to pass while trapping larger ones. The design exploits the movement of water to direct particles into a collection area, effectively removing them.


---
# U29
SOURCE TEXT
After the rain, on a sheet of paper. If you hold your ear close, you can hear it scratch. The worm makes itself thin in front and pushes forward. Then the front gets fat and sits tight; tiny bristles hold on to the paper. The fat place wanders backward along the body like a wave, and what is behind it is drawn up. It has no legs, and still it moves on, and in its narrow burrow even better than on my paper.

PROBLEM
An inspection device is to move through a slippery, winding pipe the width of an arm. Wheels, tracks and propellers slip or get stuck, there is no current of water, and a cable cannot pull it. The device consists of a chain of five soft segments. Each segment can do only one thing: become short and thick or long and thin. When thick, it presses firmly against the wall of the pipe.

PASS CRITERIA FOR A FULL SOLUTION
Required: thick segments anchor against the wall while other segments become long and thin and push forward (or short and are pulled up); the thick zone travels along the chain (opposite to the direction of travel, or an equivalent valid sequence), so that at any time at least one segment is anchored; repetition moves the device forward.

FAILS IF
Wheels, tracks, propellers, cable; all segments changing at the same time; changing thickness without anchoring order.

KEY ELEMENTS
1. sequence in which segments become thick one after another
2. segment that lengthens while others hold

--- LISTS ---

=== Q1096 ===
1. Segments alternate between thick and thin to create wave-like motion.  
2. Thick segments press against the pipe wall for traction.  
3. Thin segments allow the chain to bend around pipe curves.  
4. Segments shift in sequence to propagate movement through the chain.

=== Q1097 ===
1. Segments alternate between thick and thin to navigate pipe curves.  
2. Flexible joints allow segments to bend and adjust to pipe shapes.  
3. Segments are made of compliant materials to prevent slipping.  
4. A central actuator controls segment expansion and contraction.

=== Q1098 ===
1. Soft segments that contract and expand to navigate the pipe  
2. Segments aligned to press against the pipe wall when thick  
3. Sequential movement to create a wave-like motion through the pipe  
4. Flexible connections allowing segments to adjust and move together

=== Q1099 ===
1. Segments alternate between thick and thin to grip and move through the pipe.  
2. Soft segments are made of flexible, pressure-sensitive materials.  
3. Segments contract and expand in sequence to create a wave-like motion.  
4. The chain moves by transferring motion through sequential segment deformation.

=== Q1100 ===
1. Segments that alternate between thick and thin to press against the pipe wall.  
2. Flexible connections allowing segments to change shape without breaking.  
3. Mechanism to trigger thickening and thinning in sequence.  
4. Surface texture on segments to prevent slipping on the pipe interior.

=== Q1101 ===
1. Soft segments that shorten and thicken to press against the pipe wall.  
2. Alternating thick and thin states to create a wave-like motion.  
3. Segments connected in a chain to transfer movement sequentially.  
4. No fixed points of contact to prevent slipping in a slippery environment.

=== Q1102 ===
1. Segments alternate between thick and thin to navigate pipe bends.  
2. Flexible joints allow segments to bend without breaking the chain.  
3. Segments adjust length to conform to pipe width variations.  
4. A central actuator controls segment expansion and contraction.

=== Q1103 ===
1. Segments alternate between thick and thin to navigate pipe curves.  
2. Flexible joints allow segments to bend and adjust shape.  
3. Segments use internal pressure to push against the pipe wall.  
4. A central control system coordinates segment movements in real time.

=== Q1104 ===
1. Segments that alternate between thick and thin shapes.  
2. Thick segments press against the pipe wall firmly.  
3. Thin segments allow the chain to bend and move forward.  
4. Segments coordinate to create a wave-like motion.

=== Q1105 ===
1. Soft segments that shorten and thicken to press against the pipe wall.  
2. Segments that alternate between thick and thin to create a wave-like motion.  
3. Flexible connections allowing segments to move independently.  
4. Mechanism to coordinate segment movements in a rhythmic pattern.

=== Q1106 ===
1. Segments alternate between thick and thin to create wave-like motion.  
2. Thick segments press against the pipe wall for grip and traction.  
3. Thin segments allow the chain to bend around pipe curves.  
4. Segments shift in sequence to propagate movement through the chain.

=== Q1107 ===
1. Segments alternate between thick and thin to push and pull through the pipe.  
2. Segments are connected in a linked chain to transfer motion sequentially.  
3. Thick segments press against the pipe wall for traction and stability.  
4. Thin segments flex to navigate bends and maintain flexibility.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1108 ===
The key mechanism involves using flexible segments that change shape to move through tight spaces. By alternating between thick and thin states, they press against walls and push forward, allowing movement without slipping or getting stuck. This mimics the worm's undulating motion through a narrow environment.

=== Q1109 ===
The key mechanism involves using flexible segments that change shape to move through tight spaces. By alternating between thick and thin states, they press against walls and push forward, mimicking the movement of a worm. This allows movement without slipping or getting stuck.

=== Q1110 ===
The key mechanism involves using flexible segments that change shape to move through tight spaces. By alternating between thick and thin states, they press against walls and push forward, allowing movement without slipping or getting stuck. This mimics the worm's undulating motion through a narrow environment.


---
# U51
SOURCE TEXT
My first lesson with the blind piano tuner. "Forget whether it is high or low," he said. "Strike both strings together. What do you hear?" I heard a tone that went wow, wow, wow, as if someone were opening and closing a door. "Now I tighten it." The wow became slower, like a tired swing, one, then a long nothing, then another. "And now?" The tone stood in the room, calm and straight. "Finished," he said. "You do not listen to the strings. You listen to the quarrel between them."

PROBLEM
Two sirens on two ships should have exactly the same pitch. They sound at about 440 vibrations per second, and the difference must be less than one vibration in five seconds. An assistant with ordinary hearing stands between them and can turn a screw on one of the sirens, which changes its pitch slightly. There are no measuring instruments, no computer, no tuning device, only a wristwatch. If the sirens sound one after the other, nobody can hear such a small difference.

PASS CRITERIA FOR A FULL SOLUTION
Required: sound both sirens at the same time; the listener hears the loudness swelling and fading (beats), whose rate is equal to the difference in frequency; turn the screw until the swelling becomes slower and there are more than five seconds between beats, or it disappears.

FAILS IF
Comparison one after the other; measuring instruments; judging the pitch by feeling; beats interpreted wrongly (faster means closer).

KEY ELEMENTS
1. more than five seconds between two swells
2. swelling and fading of the common tone
3. both sirens sounding at the same time

--- LISTS ---

=== Q1111 ===
1. Adjust one siren's pitch until beats between sirens become steady.  
2. Use a wristwatch to time the beat interval accurately.  
3. Listen for the rhythmic pattern of the beats between the sirens.  
4. Turn the screw on the siren to change its pitch incrementally.

=== Q1112 ===
1. Use a wristwatch to time the interval between siren sounds.  
2. Adjust the screw on one siren to change its pitch slightly.  
3. Listen for the beat frequency between the two sirens.  
4. Ensure the pitch difference is less than one vibration in five seconds.

=== Q1113 ===
1. Use a wristwatch to time five seconds between siren sounds.  
2. Adjust the screw on one siren to match the other's pitch.  
3. Listen for changes in the combined sound frequency.  
4. Ensure both sirens are equidistant from the listener.

=== Q1114 ===
1. Use a wristwatch to time the siren beats precisely.  
2. Adjust the screw on one siren to change its pitch slowly.  
3. Listen for the beat pattern between the two sirens.  
4. Stop adjusting when the beat interval matches the watch's timing.

=== Q1115 ===
1. Use a screw to adjust the pitch of one siren manually.  
2. Measure time intervals with a wristwatch to check synchronization.  
3. Listen for pitch differences by comparing sound waves.  
4. Ensure both sirens produce the same frequency through iterative adjustments.

=== Q1116 ===
1. Use a watch to time the interval between siren sounds.  
2. Adjust the siren's screw to change its pitch slightly.  
3. Listen for a beat frequency between the two sirens.  
4. Stop adjusting when the beat frequency is less than one per five seconds.

=== Q1117 ===
1. Use a wristwatch to time the interval between siren sounds.  
2. Adjust the screw on one siren to change its pitch slightly.  
3. Listen for the beat frequency between the two sirens.  
4. Ensure the pitch difference is less than one vibration in five seconds.

=== Q1118 ===
1. Use a wristwatch to time the siren vibrations precisely.  
2. Adjust the screw on one siren to change its pitch gradually.  
3. Compare the two sirens' sounds by listening for rhythmic differences.  
4. Repeat the adjustment until the siren tones align in rhythm.

=== Q1119 ===
1. Adjust one siren's pitch until beats between sirens become steady.  
2. Use a wristwatch to time the beat interval accurately.  
3. Listen for the rhythmic pattern of the combined sound.  
4. Turn the screw on the siren to change its frequency gradually.

=== Q1120 ===
1. Use a wristwatch to time the interval between siren sounds.  
2. Adjust the screw on one siren to change its pitch slightly.  
3. Listen for the beat frequency between the two sirens.  
4. Stop adjusting when the beat frequency is less than one vibration per five seconds.

=== Q1121 ===
1. Adjust siren pitch until beat frequency stabilizes.  
2. Use wristwatch to time and measure beat intervals.  
3. Listen for consistent, steady beat pattern.  
4. Turn screw on siren to fine-tune pitch manually.

=== Q1122 ===
1. Use a screw to adjust the pitch of one siren manually.  
2. Measure time intervals with a wristwatch to check synchronization.  
3. Listen for pitch differences by comparing sound waves visually.  
4. Ensure both sirens are equidistant from the listener for accurate hearing.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1123 ===
The key mechanism involves listening to the interaction between two sounds. By adjusting one sound until the beats between them become steady, you align their frequencies, ensuring they match. This works because steady beats indicate synchronized frequencies.

=== Q1124 ===
The key mechanism involves listening to the interaction between two sounds. By adjusting one sound until the beats between them become steady, you align their frequencies, ensuring they match. This works because steady beats indicate equal frequencies.

=== Q1125 ===
The key mechanism involves listening to the interaction between two sounds. By adjusting one sound until the beats between them become steady, you align their pitches. This works because steady beats indicate matching frequencies.


---
# U54
SOURCE TEXT
Behind the glass, the mantis is dancing, the children think. It holds its head upright and rocks its body from left to right, left to right. Then a pause, and then a jump that lands exactly on the stick. Try it yourselves: close one eye and rock like that. The finger in front of your nose rushes to and fro, the tree behind it barely stirs. When a researcher secretly moved the stick in time with the rocking, the animal jumped short.

PROBLEM
A robot sits on a rock and has a single simple camera. It must decide which of several branches in front of it is nearest and whether it can be reached with its arm of known length. All branches look equally thick in the image, and their true size is unknown. A second camera, sonar, laser, and focusing are not available. The robot can move its body a few centimeters, very accurately, and nothing in the scene is moving.

PASS CRITERIA FOR A FULL SOLUTION
Required: move the camera sideways a known distance; compare the images; near branches shift more in the image than far ones; from shift and own movement calculate distance and compare it with the arm's length.

FAILS IF
Second camera, sonar, laser, focus; judging by apparent size or brightness in a single picture; only turning the camera on the spot without displacement. (Moving a known distance toward the branches and calculating the distance from how much each one grows in the image passes.)

KEY ELEMENTS
1. large shift in the image of a near branch
2. sideways movement of the camera by a known distance
3. small shift of a far branch

--- LISTS ---

=== Q1126 ===
1. Use a laser range finder to measure distance to each branch.  
2. Move body slightly to check if arm can reach each branch.  
3. Record image data to compare branch positions and angles.  
4. Calculate branch distances using triangulation and image data.

=== Q1127 ===
1. Use a laser rangefinder to measure distance to each branch.  
2. Calculate branch positions using known camera angles.  
3. Compare distances to determine nearest branch.  
4. Check arm length against branch distance to assess reach.

=== Q1128 ===
1. Use the camera to capture the positions and angles of all branches.  
2. Measure the distances from the robot to each branch using trigonometry.  
3. Compare calculated distances to the robot's arm length.  
4. Move the robot's body to confirm the nearest branch's reachability.

=== Q1129 ===
1. Use the camera to track branch movement during subtle body shifts.  
2. Measure shadow length to estimate branch height and distance.  
3. Compare branch positions in consecutive images for depth cues.  
4. Calculate reach based on arm length and inferred branch distance.

=== Q1130 ===
1. Use a moving stick to simulate depth perception by tracking motion parallax.  
2. Measure branch displacement with precise body movement and camera feedback.  
3. Calculate 3D distance using known arm length and observed motion.  
4. Compare distances to determine closest reachable branch.

=== Q1131 ===
1. Use the camera to capture the shape and position of each branch.  
2. Measure the apparent size of each branch in the image.  
3. Calculate the distance to each branch using perspective and known camera parameters.  
4. Check if the arm can reach the nearest branch based on calculated distance.

=== Q1132 ===
1. Move a reference stick in time with the mantis's motion.  
2. Observe changes in the stick's position in the camera's view.  
3. Calculate distance based on the stick's apparent movement.  
4. Use the known arm length to determine reachable branches.

=== Q1133 ===
1. Use the camera to capture the position and angle of each branch.  
2. Measure the distance to each branch using the known arm length.  
3. Compare the calculated distances to determine the nearest branch.  
4. Test the reach by moving the body to confirm the branch is accessible.

=== Q1134 ===
1. Use the camera to track branch movement during subtle body shifts.  
2. Measure shadow length to estimate branch depth and size.  
3. Test arm reach by moving the body to check if the branch is accessible.  
4. Compare branch positions to determine the closest one visually.

=== Q1135 ===
1. Use a laser rangefinder to measure distance to each branch.  
2. Attach a mechanical arm with known length to test reach.  
3. Move body incrementally to adjust perspective for depth calculation.  
4. Compare measured distances to determine nearest reachable branch.

=== Q1136 ===
1. Move a stick in time with observed rocking motion.  
2. Use a camera to track the mantis's rhythmic movement.  
3. Compare apparent motion to real movement for depth calculation.  
4. Adjust arm reach based on inferred distance from motion data.

=== Q1137 ===
1. Move a reference object in sync with observed motion patterns.  
2. Use precise body movement to simulate depth perception.  
3. Compare motion effects on the target and reference object.  
4. Determine reachability based on consistent motion alignment.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1138 ===
The key mechanism involves using motion to simulate depth perception. By moving an object in time with an observed motion, one can infer depth, as the object's apparent movement reveals its true position relative to the observer. This works because apparent motion translates to real distance.

=== Q1139 ===
The key mechanism involves using motion to simulate depth perception. By moving an object in sync with observed motion, one can infer distance and determine if a target is reachable. This works because consistent motion patterns reveal relative depth and size, allowing judgment of proximity and reachability.

=== Q1140 ===
The key mechanism involves using motion to infer depth: by moving an object and observing changes in its appearance, one can determine distance. This works because movement reveals how objects shift in the field of view, indicating their relative position.


---
# U05
SOURCE TEXT
The spring that breathes. For some hours there is nothing but damp stones. Then it gurgles in the rock, and a brook shoots out, so strong that children jump back. After a while it stops as suddenly as it began. An old miner explained it with his arm. He raised his elbow higher than his hand and shoulder. "In the mountain is a hollow, always fed by seepage. The water must first climb up to the elbow. But once it is over, it drags all the rest behind it, until the hollow swallows air."

PROBLEM
A thin trickle of water, about one liter a minute, flows steadily into a tank beside an animal stable. The gutter in the stable gets clean only when 100 liters rush through it at once. This should happen again and again, by itself, day and night. Electricity, motors, valves, floats, tipping parts and people are ruled out. Only the shape of the tank and rigid pipes may be chosen.

PASS CRITERIA FOR A FULL SOLUTION
Required: a siphon, that is, an outlet pipe starting near the bottom of the tank, rising to a bend at the desired full level and then descending to below the tank's bottom or outlet; when the water passes the bend the siphon starts and empties the tank in a rush; when air enters it stops, and slow filling begins again.

FAILS IF
Valves, floats, tipping buckets, electricity; a simple overflow, which passes only a trickle; a hole in the bottom that drains continuously.

KEY ELEMENTS
1. bend of the outlet pipe at the full level

--- LISTS ---

=== Q1141 ===
1. Tank shaped like a cone to collect and concentrate water.  
2. Pipe leading to a narrow outlet to build up pressure.  
3. Overflow pipe to release water when it reaches a level.  
4. Daily reset mechanism to restart the flow cycle.

=== Q1142 ===
1. A sloped tank to direct water toward the gutter.  
2. A narrow pipe to control water flow rate.  
3. A sudden drop in the pipe to create a rush.  
4. A timed opening to release stored water periodically.

=== Q1143 ===
1. Inclined tank to collect water and create a sudden surge.  
2. Narrow pipe at the bottom to control flow rate and build pressure.  
3. Overflow rim to trigger rapid drainage when volume reaches 100 liters.  
4. Sloped surface to direct water toward the overflow rim automatically.

=== Q1144 ===
1. Tank with a narrow inlet to control water flow rate.  
2. Pipe leading to the gutter with a steep slope for rapid flow.  
3. Overflow pipe to release excess water when it reaches 100 liters.  
4. Sloped bottom of the tank to encourage water accumulation and sudden release.

=== Q1145 ===
1. Tank with a narrow outlet to control water flow.  
2. Pipe leading to the gutter to direct the surge.  
3. Slope in the tank to create a natural rise in water level.  
4. Valve that opens when water reaches a certain level.

=== Q1146 ===
1. Tank shaped like a cone to slowly collect water.  
2. Pipe leading to a narrow opening in the tank.  
3. Overflow pipe to release water when full.  
4. Daily manual refill to reset the system.

=== Q1147 ===
1. Tank shaped like an inverted U to store water gradually.  
2. Pipe leading to a narrow outlet to build up pressure.  
3. Outlet valve that opens suddenly when water level rises.  
4. Daily reset mechanism to restart the flow cycle.

=== Q1148 ===
1. Inclined tank to collect water and create a steady flow.  
2. Overflow pipe to direct excess water into a holding basin.  
3. Holding basin to accumulate 100 liters before release.  
4. Gravity-fed outlet to release the 100 liters at once.

=== Q1149 ===
1. Tank with a narrow, sloped bottom to collect and concentrate water.  
2. Pipes angled to direct water into the tank at varying rates.  
3. A valve that opens and closes periodically to control flow.  
4. A mechanism to trigger the valve at intervals matching the water's natural rhythm.

=== Q1150 ===
1. Inclined bottom to collect and concentrate water flow.  
2. Narrow outlet pipe to control flow rate and create backpressure.  
3. Overflow rim at 100 liters to trigger sudden release.  
4. Rigid pipe system to maintain steady, directed flow.

=== Q1151 ===
1. Tank with a sloping bottom to collect and concentrate water.  
2. Pipes angled to direct water into the tank at varying rates.  
3. A valve that opens and closes to regulate water flow periodically.  
4. A mechanism to trigger the valve at intervals matching the natural flow pattern.

=== Q1152 ===
1. Tank with a narrow inlet and wide outlet to control flow rate.  
2. Sloped bottom to direct water toward the gutter.  
3. Overflow pipe to release water when it reaches the gutter.  
4. Gradual slope leading to the gutter to build up flow before release.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1153 ===
A hollow in a mountain fills slowly with water, then rushes out suddenly as the water level rises, dragging more water behind it. This creates a periodic flow by gravity and the shape of the hollow.

=== Q1154 ===
A hollow underground source feeds water upward, then drains it rapidly, creating a surge. The water rises to a point, then flows quickly downward, carrying excess water, ensuring periodic large flows.

=== Q1155 ===
A system uses a natural flow cycle to build up water pressure. When water accumulates, it suddenly releases in a surge, cleaning the gutter. This happens because the water rises to a point, then flows rapidly, carrying all the stored water downstream.


---
# U33
SOURCE TEXT
The whale that broke the rules. Scientists like smooth front edges. A humpback, thirty tons, turns in circles so tight that it catches its own bubbles, and the front edges of its flippers are lumpy, with knobs as big as fists in a row. A mistake of nature? In the test basin the lumpy model was tilted more and more. Between the knobs the water was squeezed into fast little streams that clung to the back for longer. The smooth one had long given up.

PROBLEM
The rudder of a ferry works well at small angles. In tight curves, however, it must be turned so steeply that the water suddenly no longer follows its rear side: the flow breaks away along its entire length at once, and the steering force collapses. The rudder may not become larger, there is no room for a second one, and pumps, moving flaps and higher speed are ruled out. Making the front edge evenly rounder, thicker or sharper has been tried and did not help. Other changes to the front edge are allowed.

PASS CRITERIA FOR A FULL SOLUTION
Required: put a row of rounded bumps, waves, teeth or notches on the front edge; between them, faster streams/vortices are formed that keep the flow attached to the rear side at steeper angles; so the breakaway occurs later and not everywhere at once.

FAILS IF
Larger or second rudder, pumps, flaps, higher speed; bumps on the rear edge only; roughening without effect on flow; a front edge that is only smoother, rounder, thicker or sharper but still straight.

KEY ELEMENTS
1. bumps on the front edge
2. flow that stays attached to the rear side longer

--- LISTS ---

=== Q1156 ===
1. Adjust front edge shape to guide water flow.  
2. Use rounded, thickened front edge design.  
3. Ensure even curvature to prevent flow separation.  
4. Maintain smooth surface to enhance water adherence.

=== Q1157 ===
1. Add a curved leading edge to the rudder surface.  
2. Use a high-strength, corrosion-resistant alloy for the front edge.  
3. Install a vortex generator on the rudder's front edge.  
4. Implement a regular maintenance schedule for rudder inspections.

=== Q1158 ===
1. Add small rounded protrusions to the rudder front edge.  
2. Space protrusions evenly to guide water smoothly.  
3. Adjust protrusion size to control flow separation.  
4. Test and refine protrusion arrangement in a water tunnel.

=== Q1159 ===
1. Add small bumps to the rudder's front edge to disrupt flow.  
2. Position bumps evenly to guide water along the rear side.  
3. Use high-density material for bumps to maintain structure.  
4. Test and adjust bump placement for optimal flow control.

=== Q1160 ===
1. Add micro-riblets to the rudder front edge to reduce turbulence.  
2. Use a high-precision coating to maintain smooth water flow.  
3. Adjust the angle of the rudder based on real-time water flow data.  
4. Install a feedback system to correct steering deviations instantly.

=== Q1161 ===
1. Add a small, curved bump on the rudder front edge.  
2. Use a high-strength, corrosion-resistant alloy for the bump.  
3. Position the bump to create a smooth flow separation point.  
4. Test and adjust bump curvature for optimal performance.

=== Q1162 ===
1. Add small protrusions along the rudder's front edge.  
2. Position protrusions to disrupt water flow separation.  
3. Use durable material for protrusions to withstand stress.  
4. Test and adjust protrusion spacing for optimal performance.

=== Q1163 ===
1. Adjust front edge curvature to guide water flow smoothly.  
2. Use rounded, thickened edges to prevent flow separation.  
3. Modify flipper shape to maintain rear side water attachment.  
4. Ensure steady, controlled movement in tight turning conditions.

=== Q1164 ===
1. Add a curved leading edge to the rudder surface.  
2. Use a high-strength, corrosion-resistant alloy for the front edge.  
3. Install a vortex generator on the rudder's front edge.  
4. Implement a regular maintenance schedule for rudder inspections.

=== Q1165 ===
1. Add micro-grooves to the rudder's front edge to disrupt flow separation.  
2. Use high-impact polymer for a smoother, more durable surface.  
3. Angle the front edge at 15 degrees to optimize water interaction.  
4. Test in a wind tunnel to refine the groove and angle configuration.

=== Q1166 ===
1. Curved front edge with gradual radius  
2. Micro-textured surface to delay flow separation  
3. Adjustable angle mechanism for tight turns  
4. Real-time flow monitoring system for feedback

=== Q1167 ===
1. Adjust front edge curvature to guide water flow smoothly.  
2. Use rounded, thickened edges to prevent flow separation.  
3. Modify flipper shape to maintain rear-side water attachment.  
4. Ensure continuous flow by reducing turbulence at the front.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1168 ===
The key mechanism involves modifying the front edge to control fluid flow. By adjusting the edge's shape, the flow remains attached, preventing separation and maintaining steering effectiveness, especially in tight turns.

=== Q1169 ===
The key mechanism involves modifying the front edge to control fluid flow. By adjusting the edge's shape, the flow remains attached, preventing separation and maintaining steering effectiveness, especially in tight turns.

=== Q1170 ===
The key mechanism involves modifying a front edge to control fluid flow. By adjusting the edge to prevent flow separation, the system maintains effective steering. Smooth edges fail, but shaped edges guide water properly, ensuring force and control.


---
# U74
SOURCE TEXT
Ship's log, 48 degrees south. The albatross has been with us for the ninth day, and I have not seen one beat of its wings. I have been watching for a pattern. It drops down to leeward until its wing tip almost scratches the water. Down there, where it is almost calm, it wheels around. Then it climbs, always straight into the wind, and the higher it gets, the harder the wind blows against it. At the top it wheels around once more.

PROBLEM
An unpowered glider is to remain in the air over the open sea for days. There are no rising air currents, the waves are flat, and motors, propellers, solar cells and balloons are ruled out. The wind blows steadily, but close to the water it is slow because of friction, and twenty meters higher it is fast. The glider can steer and bank precisely. If it only flies straight, it loses height and lands after two minutes.

PASS CRITERIA FOR A FULL SOLUTION
Required: repeated loop: climb facing the wind through the boundary from slow to fast air, so airspeed rises/is maintained despite climbing; turn at the top; dive downwind back into slow air, again gaining airspeed relative to the air; turn close to the water and repeat; energy comes from the difference in wind speed between heights.

FAILS IF
Motor, rising air, balloon; straight flight; constantly remaining in the upper wind or gliding with the wind (no energy gain); climbing with the wind and diving against it.

KEY ELEMENTS
1. turn in the fast air followed by the dive downwind
2. energy coming only from the difference in wind
3. ascent through increasing wind that keeps up the airspeed

--- LISTS ---

=== Q1171 ===
1. Use a long, narrow wing for efficient lift and minimal drag.  
2. Install a variably pitched propeller for adjustable thrust.  
3. Implement a gyroscopic stabilizer for precise heading control.  
4. Follow a spiral path to maintain altitude over time.

=== Q1172 ===
1. Use a wing designed to generate lift from wind shear between low and high altitudes.  
2. Adjust altitude to exploit faster wind speeds at 20 meters above the water.  
3. Bank and steer to create a gliding path that gains energy from wind differences.  
4. Maintain a balance between altitude and speed to prevent loss of height over time.

=== Q1173 ===
1. Adjust altitude to use faster wind at twenty meters.  
2. Bank glider to gain speed from lower-altitude wind.  
3. Steer into wind to maintain lift and delay descent.  
4. Repeat maneuvers to sustain flight over days.

=== Q1174 ===
1. Use a long, narrow wing for efficient lift and reduced drag.  
2. Install a variable incidence tail for precise pitch control.  
3. Deploy a high aspect ratio wing to maximize lift-to-drag ratio.  
4. Follow a continuous, optimized glide path to conserve energy.

=== Q1175 ===
1. Fly low to exploit slow, friction-affected wind near the water.  
2. Rise to twenty meters to access faster, less-friction wind.  
3. Use precise steering to maintain a balance between descending and ascending.  
4. Repeat the cycle to sustain flight over days without energy loss.

=== Q1176 ===
1. Fly low to harness slow, friction-affected wind near the water.  
2. Rise to twenty meters to capture faster, less-friction wind.  
3. Use precise steering to loop between wind layers efficiently.  
4. Repeat the cycle to maintain altitude over days without energy loss.

=== Q1177 ===
1. Glider with adjustable wingtips to optimize lift at different altitudes.  
2. System to climb to twenty meters to access faster wind currents.  
3. Mechanism to bank and turn precisely to harness wind patterns.  
4. Rule to cycle between low and high altitudes to maintain altitude.

=== Q1178 ===
1. Use a wing design that allows efficient gliding at low altitudes.  
2. Install a system to climb to higher altitudes where wind is stronger.  
3. Implement precise steering to maintain wind gradient advantage.  
4. Follow a looping flight pattern to sustain altitude over time.

=== Q1179 ===
1. Fly low to take advantage of slower, friction-affected wind near the water.  
2. Climb to higher altitudes where wind is faster and less frictional.  
3. Use precise steering to maintain a balance between descending and ascending.  
4. Repeat the cycle of descending and climbing to sustain flight over days.

=== Q1180 ===
1. Glider with adjustable wing aspect ratio for optimal lift.  
2. System to detect and follow wind shear layers.  
3. Mechanism to transition between low and high-altitude flight.  
4. Routine to cycle between descending and ascending to maintain altitude.

=== Q1181 ===
1. Adjustable wing surface for precise glide angle control  
2. Gyroscopic stabilization system for maintaining orientation  
3. Wind-sensing system to adjust flight path in real time  
4. Fuel-efficient flight path planning algorithm for long-duration flight

=== Q1182 ===
1. A wingtip that can scrape the water to gain altitude.  
2. A mechanism to detect and respond to wind speed changes.  
3. A system to adjust bank angle for optimal lift.  
4. A rule to cycle between low and high altitude flights.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1183 ===
The key mechanism involves using wind differences at different heights. By flying low where the wind is slow and rising to where it is fast, the glider can gain energy, allowing it to stay aloft for days by exploiting wind speed changes with height.

=== Q1184 ===
The key mechanism involves using wind differences at different heights. By flying low where the wind is slow and climbing to where it is faster, the glider can gain energy, allowing it to stay aloft for days by harnessing wind speed variations.

=== Q1185 ===
The key mechanism involves using wind differences at different heights. By flying low where the wind is slow and rising to where it is fast, the glider can gain energy, allowing it to stay aloft for days by exploiting wind speed changes with height.


---
# U49
SOURCE TEXT
The surgeon's explanation with two fingers. Imagine a doorway with a curtain made of thin skin, hung so that it can swing only toward the street. If the crowd pushes from inside, it opens, and everyone gets out. If the crowd on the street pushes back, it is pressed against the frame and is shut, all the more firmly the harder they push. No doorman, no nerve, no muscle. That happens in the veins of your leg with every step, a hundred thousand times a day.

PROBLEM
Meadows behind a dike collect rain water every winter. They lie higher than the sea at low tide, but lower than the sea at high tide. A simple open pipe through the dike lets sea water in twice a day. Pumps, electricity, windmills, and people who open and close something are ruled out. The solution should also work at night and during storms, for decades, with as little as possible that can wear out.

PASS CRITERIA FOR A FULL SOLUTION
Required: put a flap/one-way valve on the pipe through the dike (sea side) that opens by the pressure of water from inside at low tide and is pushed shut by the higher sea water at high tide; no drive needed.

FAILS IF
Pumps, electricity, people; open pipe; gate opened by a motor or time switch; flap that opens in the wrong direction.

KEY ELEMENTS
1. high tide pressing the flap shut
2. hinged flap on the sea side

--- LISTS ---

=== Q1186 ===
1. Open pipe aligned with dike's lowest point to allow water flow.  
2. Pipe extends into the sea to capture tidal movement.  
3. Pipe is positioned to open with high tide and close with low tide.  
4. Pipe remains unobstructed and maintenance-free over time.

=== Q1187 ===
1. Tide gate that opens and closes with the tide.  
2. Dike with a narrow opening to control water flow.  
3. Mechanism to automatically open and close the gate.  
4. Regular maintenance to ensure the gate functions properly.

=== Q1188 ===
1. Tide gate that opens and closes with the tide.  
2. Dike with a narrow opening to control water flow.  
3. Natural slope to direct water away from the land.  
4. Regular maintenance to ensure gate function.

=== Q1189 ===
1. Open channel aligned with tidal rhythms to let water in and out.  
2. Dike with a sloped entrance to control water level changes.  
3. Natural silt buildup to form a barrier against high tides.  
4. Regular maintenance to clear sediment and ensure flow.

=== Q1190 ===
1. Open pipe through dike allows seawater to flow in and out.  
2. Water level differences create natural pressure for flow.  
3. Dike acts as a barrier that opens with pressure from sea.  
4. Pipe remains functional without mechanical or electrical parts.

=== Q1191 ===
1. Open pipe through the dike allows seawater to flow in and out.  
2. Rising tide pushes water through the pipe when pressure is greater.  
3. Falling tide creates lower pressure, drawing water back.  
4. Pipe remains unobstructed and functional without mechanical parts.

=== Q1192 ===
1. Open pipe through the dike to allow water flow  
2. Natural tidal cycle to control water entry  
3. Sloped ground to direct water away from the meadow  
4. No moving parts to ensure long-term durability

=== Q1193 ===
1. Open pipe through the dike to allow water flow  
2. Natural tide cycles to control water entry  
3. Flexible dike structure to accommodate water levels  
4. No mechanical systems required for operation

=== Q1194 ===
1. Open pipe through the dike to allow seawater in and out  
2. Natural tide cycles to regulate water level  
3. Flexible dike structure to accommodate water movement  
4. No mechanical components to ensure long-term durability

=== Q1195 ===
1. Open channel aligned with tidal flow direction.  
2. Sluice gate controlled by tidal pressure difference.  
3. Worn-resistant material for gate and channel.  
4. Regular maintenance to prevent clogging.

=== Q1196 ===
1. Open sluice gate at high tide to let seawater in.  
2. Close gate at low tide to prevent water from flowing back.  
3. Use tidal cycles to naturally control water level.  
4. Maintain gate mechanism to ensure reliable operation.

=== Q1197 ===
1. Tide gate that opens and closes with the tide.  
2. Dike with a narrow opening to control water flow.  
3. Mechanism to automatically open and close the gate.  
4. Regular maintenance to ensure the gate functions properly.

--- STATEMENTS OF THE SOURCE MECHANISM ---

=== Q1198 ===
A barrier allows controlled movement based on pressure differences. When pressure is applied on one side, it pushes through the barrier, while pressure on the other side resists, creating a natural, continuous flow without external power. This works because the barrier opens with force from one side and closes with force from the other.

=== Q1199 ===
A barrier allows controlled movement based on pressure differences. When pressure is applied on one side, it pushes through the barrier, while pressure on the other side resists, creating a natural, self-regulating system that works continuously with minimal maintenance.

=== Q1200 ===
A barrier allows controlled movement based on pressure differences. When pressure is applied on one side, it opens the barrier, letting fluid through. The force of the fluid itself drives the process, requiring no external power or mechanical parts. This natural mechanism works continuously and reliably over time.
