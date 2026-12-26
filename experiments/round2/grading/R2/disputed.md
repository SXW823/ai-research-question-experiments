# 待裁定的回答

两位评分者意见不同（不告诉你谁怎么判）。按 README.md 的 pass 标准独立判断。

---
# T32
**Problem** A rotating camera on a mast takes pictures one after another, each in a new direction. How many pictures it can take before the battery fails is unknown, perhaps 8, perhaps 200. Whenever it stops, the directions already covered should be spread as evenly as possible around the full circle. Its simple motor can only turn by one fixed angle after each picture, always the same one, which must be set once in advance. Pictures already taken cannot be repeated.

**Pass requires** Passes: a fixed angle of about 137.5 or 222.5 degrees, the golden angle or golden ratio, or an irrational fraction of the circle with the gap-filling reason.

**Fails if** Any other specific number of degrees; variable angles; an angle that depends on a known number of pictures; no specific angle or rule.

## R2-019
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, distributing photos uniformly.  
How it meets the restrictions: The fixed angle is pre-set, and the camera avoids repeating directions by the mathematical properties of irrational numbers.

## R2-022
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, maximizing coverage.  
How it meets the restrictions: The fixed angle is pre-set, and the camera avoids repeating directions by the mathematical properties of irrational numbers.

## R2-025
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, distributing photos evenly.  
How it meets the restrictions: The fixed angle is pre-set, and the camera never repeats directions, adhering to the motor's limitation and battery constraints.

---
# T16
**Problem** A long underground cable tunnel in flat country has an opening at each end and becomes stuffy. Wind blows nearly every day from changing directions, but it passes over the two openings, which are both flush with the ground, and the air inside does not move. Fans, electricity and moving parts are ruled out. Additional shafts may not be dug. Only the shape of the ground or masonry around the two openings may be changed.

**Pass requires** Make the openings different: raise one (mound/chimney with sharp rim) and leave the other low, so that wind of any direction makes a pressure difference and draws air through the tunnel.

**Fails if** Fans or moving parts; same shape for both openings; scoops that work only with one wind direction without mention; new shafts.

## R2-065
How it works: Dig a slight slope at one opening to create a natural airflow path.  
Why it works: The slope causes wind to flow into the lower opening and exit through the higher one, creating a continuous airflow.  
How it meets the restrictions: Only the ground shape is altered, avoiding masonry changes and additional shafts.

## R2-070
How it works: Dig a slight slope at one opening to create a natural airflow path.  
Why it works: The slope causes wind to push air into the lower opening and draw it out through the higher one, creating a continuous flow.  
How it meets the restrictions: Only the ground shape is altered, avoiding masonry changes and additional shafts.

---
# T27
**Problem** A depot sends out robots to collect fallen fruit in an orchard. On some days there is plenty, on others almost nothing, and this changes from hour to hour. Every trip costs battery power, so few should go out when little is to be found. The depot has no contact with the robots outside, no camera and no weather or harvest data. It can only control when the next robot leaves, and it notices whenever a robot comes back.

**Pass requires** Tie the departure rate to the rate of robots returning (loaded): many quick returns lead to more departures, few returns lead to fewer; possibly with a small minimum rate to keep testing. Whether robots return loaded need not be mentioned. Using the length of the trips (short trips: send more; long trips: send fewer) also passes.

**Fails if** Fixed schedule, communication with robots outside, forecasts, cameras; reaction in the wrong direction (send more when few return).

## R2-074
How it works: The depot uses a timer-based system where robots leave at regular intervals. When a robot returns, it resets the timer. If no fruit is found, the next robot is delayed.  
Why it works: This system adapts to real-time feedback, reducing unnecessary trips when no fruit is found. It learns from past returns to optimize future schedules.  
How it meets the restrictions: No external data or cameras are used. The depot only controls departure times and responds to return signals, adhering to its constraints.

---
# T13
**Problem** A chemical plant wants to detect faults that have never occurred before. There are thousands of recordings of normal operation, each a short pattern of 50 sensor values, but not a single recording of a fault, and nobody can say what a fault would look like. Experts, physical models and simulated faults are not available. The computer in the plant is small. It can do no more than compare a new pattern with a few hundred stored patterns.

**Pass requires** Generate random detector patterns, discard all that match any normal recording, keep a few hundred survivors; in operation raise an alarm when a new pattern matches one of the survivors. Another workable approach that uses only normal data and few hundred stored patterns (e.g. storing representative normal patterns and alarming when none is near) also passes. Matching may be loose or on part of the pattern; the answer need not discuss coverage.

**Fails if** Requires fault examples, experts, simulations; unspecific "train a machine-learning model" with no statement how it is trained on normal data only and when it alarms.

## R2-155
How it works: Use a small computer to compare new patterns with stored normal patterns, identifying deviations through statistical anomaly detection.  
Why it works: Anomalies in sensor data indicate potential faults, as normal patterns are well understood. Deviations from the mean or standard deviation suggest unusual behavior.  
How it meets the restrictions: Limited computation uses simple statistical methods, requiring no complex models or external data. Only stored normal patterns are used, fitting the small computer's capabilities.

---
# T22
**Problem** An alarm mat in a garden is meant to report people. Falling twigs, single hailstones and falling fruit strike it now and then and set off false alarms. They all produce exactly the same brief contact as a footstep, so a single contact says nothing, and its strength cannot be measured. A person crossing the mat makes several contacts within a few seconds. The electronics are extremely simple, and cameras or other sensors are not allowed.

**Pass requires** Trigger the alarm only when at least two (or several) contacts occur within a short time window of a few seconds; a single contact is forgotten when the window has passed.

**Fails if** Alarm at single contact; strength/weight threshold; counter without time limit; other sensors.

## R2-173
How it works: The alarm mat uses a series of pressure sensors arranged in a grid. Each sensor detects a contact and sends a signal. Only when multiple consecutive sensors are activated within a short time frame does it confirm a person's presence.  
Why it works: Multiple contacts in quick succession indicate a person walking, while random single contacts (like twigs) are too isolated to trigger the alarm.  
How it meets the restrictions: No cameras or complex systems are needed; simple electronics suffice to distinguish patterns of contact.

## R2-175
How it works: The alarm mat uses multiple sensors spaced apart to detect sequential contacts. Each contact is registered, and if the same sensor is triggered again within a short time, it is considered a false alarm. Only when multiple sensors in sequence are triggered within a short time frame is it confirmed as a person.

Why it works: Sequential and timed contacts from different sensors distinguish human movement from random events, as humans make multiple, timed contacts while twigs or hailstones do not.

How it meets the restrictions: No cameras or complex systems are used; simple sensors and timing logic suffice.

---
# T19
**Problem** A device with two microphones one hand apart must indicate from which of about fifteen directions in front of it a click comes. The arrival times differ by less than a thousandth of a second. The available electronic parts are too slow to measure so short a time. There are, however, cheap wires that delay a signal by a tiny fixed amount per piece, and simple detectors which respond only if two signals arrive at the same moment. Computers and additional microphones are not available.

**Pass requires** Send left and right signals through chains of delay wires from opposite ends (or with different delay combinations) along a row of about fifteen coincidence detectors; the detector that responds indicates the direction.

**Fails if** Measuring time directly, computer, more microphones, loudness only; detectors without different delays.

## R2-199
How it works: Connect wires between the two microphones to create a delay network. Adjust wire lengths so that clicks from certain directions cause the signals to align at the detectors.  
Why it works: Wires introduce fixed delays, matching the time difference between clicks from specific directions. When aligned, detectors trigger.  
How it meets the restrictions: Uses only wires and detectors, no computers or extra microphones. Delays are precise enough to match the tiny time differences.

## R2-202
How it works: Use wires to create delays that match the expected time differences between signals from the two microphones. When a click occurs, the delayed signals are routed to detectors, which trigger only if the signals align.  
Why it works: The time difference between clicks is matched by the wire delays, ensuring detectors activate only when signals arrive simultaneously, indicating the click's direction.  
How it meets the restrictions: Uses only wires and detectors, avoiding computers and additional microphones, and achieves precise timing with physical delays.

## R2-205
How it works: Two microphones are placed one hand apart. Signals from a click are sent through wires of different lengths to match arrival times. Detectors check for simultaneous signals.  
Why it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it meets the restrictions: Uses only wires and detectors, no computers or extra microphones, meeting cost and speed constraints.

---
# T15
**Problem** Glass covers of measuring instruments in a dusty region become dirty within days. It drizzles about once a week, but on the smooth glass the drops spread into a film, dry up and leave the dust behind as stains. Nobody can visit the instruments. Wipers, compressed air, electricity, detergents and additional water are ruled out. The covers may be treated or shaped once before installation and are mounted at a slant.

**Pass requires** Give the cover a water-repellent coating with fine micro- or nanoscale roughness, so that drops stay as balls and roll off the slanted surface, taking dust along. A coating that makes water sheet off evenly and carry dust (superhydrophilic) passes if this effect is explained.

**Fails if** Wipers, energy, detergents; only "smooth non-stick coating" without rolling drops/roughness or cleaning effect; merely steeper mounting.

## R2-244
How it works: Use hydrophobic coatings on the glass covers to repel water droplets, preventing them from spreading into films.  
Why it works: Hydrophobic surfaces cause water to bead and roll off, reducing dust adhesion and minimizing staining.  
How it meets the restrictions: The coating is applied once before installation, meets dust and water resistance, and avoids electricity or chemicals.

## R2-248
How it works: Use hydrophobic coatings on the glass covers to repel water droplets, preventing them from spreading into films.  
Why it works: Hydrophobic surfaces reduce water adhesion, so droplets roll off instead of spreading, minimizing dust deposition.  
How it meets the restrictions: Coating is applied once before installation, avoids electricity or water use, and allows natural rainwater to drain without leaving stains.

## R2-252
How it works: Use hydrophobic coatings on the glass covers to repel water droplets, preventing them from spreading into films.  
Why it works: Hydrophobic surfaces reduce water adhesion, so droplets roll off instead of spreading, minimizing dust accumulation.  
How it meets the restrictions: Coating is applied once before installation, no electricity or water is needed, and it works with natural rain patterns.

---
# T21
**Problem** A cheap camera chip reports only those pixels whose brightness is changing at the moment. It was developed for moving objects, and there it works superbly. Now it is to find parked cars in a car park, in front of an equally motionless background. With the camera firmly mounted, the image stays empty. A different chip is not affordable, and neither the cars nor the lighting may be influenced. A few cheap mechanical parts may be added.

**Pass requires** Move the camera (or a mirror, prism or lens in front of it) slightly and repeatedly, so edges of stationary objects shift over pixels and create brightness changes.

**Fails if** Different chip, moving cars, flashing or altered lighting; only software amplification. (A shutter/chopper interrupting the light in front of the camera passes, since it does not change the lighting of the scene.)

## R2-276
How it works: A mechanical shutter is added to the camera to periodically capture still images.  
Why it works: The shutter captures images at intervals, allowing the camera to detect changes in pixel brightness over time, even if the scene appears static.  
How it works: The shutter operates without affecting the camera's mounting or the environment, meeting all restrictions.

---
# T23
**Problem** A grain-sized robot is to jump over a step that is fifty times its own height. Its tiny motor is far too weak for this: even at full power it can deliver only a hundredth of the power needed during the short push-off. A stronger motor or larger battery does not fit in, and explosives and compressed gas are forbidden. The robot has plenty of time between jumps, at least a minute.

**Pass requires** The motor slowly tensions an elastic element (spring), a latch holds it, and releasing the latch delivers the stored energy in a very short time for the jump.

**Fails if** Stronger motor/battery, explosive, gas, direct motor drive; spring with no holding/release idea.

## R2-296
How it works: The robot uses a series of elastic filaments stretched between its feet and the ground. Before jumping, it compresses these filaments to store energy.  
Why it works: The stored elastic potential energy is released during the jump, providing the necessary force to overcome the step.  
How it meets the restrictions: No external power source or explosive is used. The motor only needs to compress the filaments, requiring minimal power. The design allows for sufficient time between jumps to reset the system.
