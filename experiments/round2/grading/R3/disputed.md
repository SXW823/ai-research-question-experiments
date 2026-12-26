# 待裁定的回答

两位评分者意见不同（不告诉你谁怎么判）。按 README.md 的 pass 标准独立判断。

---
# T32
**Problem** A rotating camera on a mast takes pictures one after another, each in a new direction. How many pictures it can take before the battery fails is unknown, perhaps 8, perhaps 200. Whenever it stops, the directions already covered should be spread as evenly as possible around the full circle. Its simple motor can only turn by one fixed angle after each picture, always the same one, which must be set once in advance. Pictures already taken cannot be repeated.

**Pass requires** Passes: a fixed angle of about 137.5 or 222.5 degrees, the golden angle or golden ratio, or an irrational fraction of the circle with the gap-filling reason.

**Fails if** Any other specific number of degrees; variable angles; an angle that depends on a known number of pictures; no specific angle or rule.

## R3-019
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new picture lands in a unique, evenly spaced position.  
Why it works: Irrational angles prevent the camera from repeating directions, spreading pictures evenly without overlap.  
How it meets the restrictions: The fixed angle is set once, and each picture is unique, avoiding repetition and ensuring even distribution.

## R3-020
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, distributing photos evenly.  
How it meets the restrictions: The fixed angle is pre-set, and the camera never repeats directions, adhering to the motor's limitation and battery constraints.

## R3-022
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new picture lands in a unique, evenly spaced position.  
Why it works: Irrational angles prevent the camera from repeating directions, spreading pictures evenly around the circle.  
How it meets the restrictions: The fixed angle is set once, and each picture is unique, avoiding overlap and battery drain from redundant shots.

## R3-025
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new picture falls into a unique, evenly spaced position around the circle.  
Why it works: An irrational angle prevents the camera from repeating directions, spreading the pictures as evenly as possible.  
How it meets the restrictions: The fixed angle is set once, and each picture is in a new direction, avoiding repetition.

## R3-026
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, distributing photos uniformly.  
How it meets the restrictions: The fixed angle is pre-set, and the camera avoids repeating directions by the mathematical properties of irrational numbers.

## R3-027
How it works: The camera uses a fixed angle that is an irrational multiple of 360 degrees, ensuring each new direction is unique and evenly spaced.  
Why it works: Irrational angles prevent the camera from repeating directions or aligning with previous ones, maximizing coverage.  
How it meets the restrictions: The fixed angle is pre-set, and the camera avoids repeating directions by the mathematical properties of irrational numbers.

---
# T05
**Problem** A rail vehicle sends a pure tone forward and analyzes the echo from obstacles. Its receiver is extremely sensitive, but only in a very narrow band around 80 kilohertz, and it cannot be retuned or replaced. The faster the vehicle drives toward an obstacle, the higher the returning echo becomes, so at normal speed it falls outside the band and nothing is heard. The vehicle may not slow down. The pitch of the transmitter can be freely adjusted.

**Pass requires** Lower the transmitted pitch depending on the speed (or by feedback from the echo pitch) so that the returning echo lies at 80 kilohertz.

**Fails if** Retuning or replacing the receiver, slowing down, raising the transmitted pitch, or only processing the signal after reception.

## R3-056
How it works: The transmitter emits a tone lower than 80 kHz, so the echo from obstacles falls within the receiver's sensitive band. As the vehicle speeds up, the Doppler effect raises the echo frequency, keeping it within the band.  
Why it works: Lowering the transmitted frequency ensures the echo remains within the receiver's range despite the vehicle's speed. The Doppler effect adjusts the echo frequency proportionally to the vehicle's speed.  
How it meets the restrictions: The transmitter's frequency is adjusted manually, not retuned. The receiver remains in its narrow band, and the vehicle does not slow down.

---
# T16
**Problem** A long underground cable tunnel in flat country has an opening at each end and becomes stuffy. Wind blows nearly every day from changing directions, but it passes over the two openings, which are both flush with the ground, and the air inside does not move. Fans, electricity and moving parts are ruled out. Additional shafts may not be dug. Only the shape of the ground or masonry around the two openings may be changed.

**Pass requires** Make the openings different: raise one (mound/chimney with sharp rim) and leave the other low, so that wind of any direction makes a pressure difference and draws air through the tunnel.

**Fails if** Fans or moving parts; same shape for both openings; scoops that work only with one wind direction without mention; new shafts.

## R3-066
How it works: Dig a slight slope at one opening to create a natural airflow path.  
Why it works: The slope causes wind to push air into the lower opening and draw it out through the higher one, creating a continuous flow.  
How it meets the restrictions: Only the ground shape is altered, avoiding masonry changes and additional shafts.

## R3-067
How it works: Dig a slight slope at one opening to create a natural airflow path.  
Why it works: The slope causes wind to flow into the lower opening and exit through the higher one, creating a continuous airflow.  
How it meets the restrictions: Only the ground shape is altered, avoiding masonry changes and additional shafts.

## R3-068
How it works: Dig a slight slope on one opening and a slight incline on the other, creating a gentle gradient.  
Why it works: The slope directs wind into the lower opening, where it is drawn into the tunnel by pressure differences, while the higher opening allows air to escape. This creates a natural airflow that circulates the air.  
How it meets the restrictions: Only the ground shape is altered, avoiding excavation of additional shafts or moving parts.

## R3-072
How it works: Construct a slight slope on one opening and a slight depression on the other, creating a natural air flow.  
Why it works: The slope allows wind to naturally flow into the lower depression, drawing air out through the higher opening, creating a ventilation effect.  
How it meets the restrictions: Only the ground shape is altered, avoiding excavation, fans, and electrical systems.

---
# T25
**Problem** Thousands of paper-light sensors are to be dropped from an aircraft at a height of 500 meters. Without braking they fall too fast and break. They must also spread over a wide area. Parachutes tangle in the container and are ruled out, as are motors, balloons, folding mechanisms and any moving parts. Every sensor may have one rigid shape of cheap plastic, with the small heavy electronics placed wherever you want.

**Pass requires** Shape each sensor as a single wing (or few blades) with the heavy electronics at one end/centre offset so that it starts to spin by itself during the fall and the rotating wing slows the descent, allowing wind to spread it. A rigid high-drag shape (cone, dish, shuttlecock) with the electronics at the bottom passes if stable slow descent and drifting with the wind are explained.

**Fails if** Parachute, motors, moving parts, balloons; only padding; flat plate with no rotation/lift idea. (A rigid gliding shape passes if stable slow descent is explained.)

## R3-085
How it works: Paper-light sensors are designed with a spiral shape that creates air resistance. As they fall, the spiral causes air to flow around them, slowing their descent.  
Why it works: The spiral shape increases drag, reducing fall speed and preventing breakage. The spiral also causes the sensor to rotate, increasing the spread area.  
How it meets the restrictions: No moving parts, no motors, no parachutes. The spiral is a single rigid shape made of cheap plastic, allowing for mass production and safe deployment.

---
# T07
**Problem** A sonar device transmits extremely loud clicks and listens for echoes that are a million times weaker. Transmitter and receiver share one small housing. Every click overloads the highly sensitive receiver, which then needs half a second to recover, so all near echoes are lost. The loudness of the click and the sensitivity for echoes may not be reduced. Separate housings and better sound insulation are impossible. The moment of each click is set by the device itself.

**Pass requires** Use the known click time to mute, disconnect or strongly attenuate the receiver (electrically or mechanically) just before and during the click and restore full sensitivity immediately afterwards.

**Fails if** Quieter clicks, permanently lower sensitivity, insulation or separation; only digital filtering after the receiver has been overloaded.

## R3-192
How it works: Use a mechanical switch to disconnect the receiver from the transmitter immediately after each click, similar to the bat's muscle.  
Why it works: The switch physically isolates the receiver during the loud click, preventing overload, and reconnects it quickly to capture weak echoes.  
How it meets the restrictions: The switch is built into the shared housing, no external components are added, and the timing is controlled by the device's internal clock.

## R3-197
How it works: Use a mechanical switch to disconnect the receiver from the transmitter immediately after each click, allowing it to recover before the next click.  
Why it works: The switch physically isolates the receiver during the loud click, preventing overload, and reconnects it once the click has finished, ensuring it is ready for the next echo.  
How it meets the restrictions: The switch is built into the shared housing, no additional housings or insulation are needed, and the timing is controlled by the device itself.

---
# T19
**Problem** A device with two microphones one hand apart must indicate from which of about fifteen directions in front of it a click comes. The arrival times differ by less than a thousandth of a second. The available electronic parts are too slow to measure so short a time. There are, however, cheap wires that delay a signal by a tiny fixed amount per piece, and simple detectors which respond only if two signals arrive at the same moment. Computers and additional microphones are not available.

**Pass requires** Send left and right signals through chains of delay wires from opposite ends (or with different delay combinations) along a row of about fifteen coincidence detectors; the detector that responds indicates the direction.

**Fails if** Measuring time directly, computer, more microphones, loudness only; detectors without different delays.

## R3-199
How it works: Connect wires of known delay between microphones to match arrival times. Use detectors to find where signals align.  
Why it works: Wires adjust signal timing to match click arrival times. Detectors identify synchronized signals, indicating the click's direction.  
How it meets the restrictions: Uses only wires and detectors, no computers or extra microphones. Delays are precise and cheap.

## R3-202
How it works: Two microphones are placed one hand apart. Signals from a click are sent through wires of different lengths to match arrival times. Detectors check for simultaneous signals.  
Why it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it works: Wires delay signals by fixed amounts, aligning arrival times based on sound source direction. Detectors trigger only when signals match, indicating the direction.  
How it meets the restrictions: Uses only wires and detectors, no computers or extra microphones, meeting cost and speed constraints.

---
# T21
**Problem** A cheap camera chip reports only those pixels whose brightness is changing at the moment. It was developed for moving objects, and there it works superbly. Now it is to find parked cars in a car park, in front of an equally motionless background. With the camera firmly mounted, the image stays empty. A different chip is not affordable, and neither the cars nor the lighting may be influenced. A few cheap mechanical parts may be added.

**Pass requires** Move the camera (or a mirror, prism or lens in front of it) slightly and repeatedly, so edges of stationary objects shift over pixels and create brightness changes.

**Fails if** Different chip, moving cars, flashing or altered lighting; only software amplification. (A shutter/chopper interrupting the light in front of the camera passes, since it does not change the lighting of the scene.)

## R3-277
How it works: A mechanical shutter is added to the camera to periodically capture still images.  
Why it works: The shutter captures images at intervals, allowing the camera to detect changes in pixel brightness over time, even if the scene appears static.  
How it works: The shutter operates without affecting the camera's mounting or the environment, meeting all restrictions.
