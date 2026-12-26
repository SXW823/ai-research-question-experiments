# 改写后的 12 题

## T02
**Problem** A grain store has 400 small air vents in its roof. They should be open in dry weather and closed in damp weather. There is no electricity on the roof, nobody can climb up there, and wires, motors, batteries and electronic sensors are ruled out. The change may take an hour. Each vent flap weighs only a few grams and must work for years without any supply of energy or material other than the surrounding air.

**Pass requires** Required: a named part of the flap, strip or hinge swells, shrinks or bends with humidity (not temperature), and this movement itself closes the flap in damp air and opens it in dry air. Two bonded layers are one example. Details of the mechanical linkage are not required.

**Fails if** Electric parts; temperature- or rain-weight-driven motion with no link to humidity; wrong direction without correction.

**Source text** Lesson for a forest school. Put an old, dead pine cone in a bowl of water and it closes. Lay it in the sun and it opens again, a hundred times if you like. There is no life in it and no muscle. Each scale has two layers glued together. The outer layer swells in length when it takes up moisture, the inner one hardly changes. So the scale has no choice but to bend, inward when damp and outward when dry. The seeds fly out only in dry weather.

**Role correspondence (given to the model in one condition)** scale=vent flap; outer swelling layer=material that swells in moisture; inner layer=material that hardly changes; bending=opening and closing of the vent

## T05
**Problem** A rail vehicle sends a pure tone forward and analyzes the echo from obstacles. Its receiver is extremely sensitive, but only in a very narrow band around 80 kilohertz, and it cannot be retuned or replaced. The faster the vehicle drives toward an obstacle, the higher the returning echo becomes, so at normal speed it falls outside the band and nothing is heard. The vehicle may not slow down, and its speed changes all the time. The echo must be heard at every speed. The pitch of the transmitter can be freely adjusted.

**Pass requires** Required: the transmitted pitch is lowered, and the amount depends on the current speed or is continuously corrected from the pitch of the echo, so that the echo stays at 80 kilohertz.

**Fails if** A single fixed lower pitch without any adjustment to speed or echo; retuning or replacing the receiver; slowing down; raising the pitch; only processing the signal after reception.

**Source text** From a talk on horseshoe bats. "Their ear has a sort of acoustic magnifying glass, but only for one single pitch. Now the animal flies, and because of its own motion the echo comes back higher. What does the bat do? It does not change its ear. It calls lower! The faster it flies, the lower it calls, always by just so much that the echo ends up exactly at its favorite pitch. If you put it on a swing, its voice goes up and down with the swinging."

**Role correspondence (given to the model in one condition)** bat's ear=narrow-band receiver; call=transmitted tone; flight speed=vehicle speed; favorite pitch=80 kilohertz

## T09
**Problem** A light drone must land gently on unknown ground. Its only sensor is a simple camera that looks downward and reports how fast the ground pattern moves or grows in the image. It cannot measure height or speed, it does not know the size of anything on the ground, and additional sensors, radio aids and maps are impossible. The drone can change its thrust. At touchdown its speed must be almost zero.

**Pass requires** Required: a rule that thrust is controlled so that the image motion or expansion rate stays constant (or at a set value) during the descent. An explanation why speed then falls with height is NOT required. A final touchdown step is optional.

**Fails if** Requires estimated height or speed, known object sizes, extra sensors; simply "slow down when the ground seems near" without a rule based on image rate.

**Source text** Radio essay on insects. A bee has no altimeter, and her eyes are too close together to judge distance. Yet she lands on a petal as softly as a feather. Researchers filmed hundreds of landings. They found just one simple habit: she flies so that the ground always seems to stream past at the same rate. The nearer she comes, the faster it would stream, so she has to fly slower and slower. When she arrives, there is no speed left. At no time does she know how high she was.

**Role correspondence (given to the model in one condition)** bee=drone; streaming of the ground=image motion or growth rate; same rate=constant set value for thrust control; no speed left on arrival=near-zero touchdown speed

## T10
**Problem** A courier drone flies through long, straight tunnels whose width changes and is unknown. It should always stay about halfway between the two walls. It has one simple low-resolution camera on the left and one on the right. They report only how fast the wall pattern passes by. They cannot measure distance, and lasers, ultrasound, markings and maps are not available. The drone can move sideways while flying forward at a constant speed.

**Pass requires** Required: the pattern speeds of the left and right camera are compared and the drone moves sideways until both are equal. The direction (away from the faster side) need not be stated, but if it is stated it must be right.

**Fails if** Direct distance sensors, maps, markings; a stated wrong direction (toward the faster side); no equalizing of both speeds.

**Source text** Lab anecdote. We trained bees to fly through a corridor with striped walls to get sugar. They always flew exactly in the middle. Then someone had the idea of moving the left wall along with them, in the direction of flight. At once the bees flew closer to the left wall! From their view its stripes now went by more slowly, just as those of a distant wall do. They shifted until the stripes on both sides ran past at equal speed. That is all they mean by "middle."

**Role correspondence (given to the model in one condition)** stripes=wall pattern; speed of stripes on each side=reading of left and right camera; shifting sideways=lateral steering; equal speed=middle of the tunnel

## T15
**Problem** Glass covers of measuring instruments in a dusty region become dirty within days. It drizzles about once a week, but on the smooth glass the drops spread into a film, dry up and leave the dust behind as stains. Nobody can visit the instruments. Wipers, compressed air, electricity, detergents and additional water are ruled out. The covers may be treated or shaped once before installation and are mounted at a slant.

**Pass requires** Required: a treated or shaped surface on which drops stay as beads and roll off the slanted cover. Naming microscopic roughness is optional. It must be stated or clearly implied that rolling drops remove or carry off dust. Alternatively, a surface on which water runs off as an even sheet carrying dust with it.

**Fails if** Wipers, energy, detergents; a coating that only repels dust or water without drops rolling off; merely steeper mounting.

**Source text** Garden talk, July. "In my pond all things get dirty, just not this leaf. Under a lens it is not smooth at all. It is covered with tiny bumps, and on the bumps there is wax. The drop cannot settle down between them. It sits on the tips as a ball, touching almost nothing. The dirt also lies on the tips only, and holds badly. If the ball rolls down, it takes the dirt with it. On my smooth waxed table, the drop just slides over the dust."

**Role correspondence (given to the model in one condition)** leaf=glass cover; bumps with wax=rough water-repellent coating; ball of water=drizzle drop; rolling down=drops rolling off the slanted cover with the dust

## T22
**Problem** An alarm mat in a garden is meant to report people. Falling twigs, single hailstones and falling fruit strike it now and then and set off false alarms. They all produce exactly the same brief contact as a footstep, so a single contact says nothing, and its strength cannot be measured. A person crossing the mat makes several contacts within a few seconds. The mat as a whole is one single contact switch: it only reports that it has just been touched, not where or how hard. Its electronics can store a few values and measure time. No other sensors may be added, and the mat may not be divided into zones.

**Pass requires** Required: the alarm is triggered only when at least two (or several) contacts occur within a time window of roughly 2 to 30 seconds; a single contact does not trigger it.

**Fails if** Alarm at a single contact; use of strength, weight, position or zones; a count of contacts without any time limit; additional sensors.

**Source text** Letter from a carnivorous plant lover. My flytrap costs me patience. I touched one of the little hairs inside with a needle, and nothing happened. I waited a minute and touched it again. Nothing. Then I touched it twice in quick succession, and it snapped shut at once! Closing is expensive for the plant, and a raindrop or a grain of sand should not cause it. A drop touches once. A fly that crawls around touches again within a few seconds. After about twenty seconds the plant has forgotten the first touch.

**Role correspondence (given to the model in one condition)** hair touch=contact of the mat; raindrop=twig, hailstone or fruit; crawling fly=walking person; forgetting after twenty seconds=time window that expires

## T25
**Problem** Thousands of paper-light sensors are to be dropped from an aircraft at a height of 500 meters. Without braking they fall too fast and break. They must also spread over a wide area. Parachutes tangle in the container and are ruled out, as are motors, balloons, folding mechanisms and any moving parts. Every sensor may have one rigid shape of cheap plastic, with the small heavy electronics placed wherever you want.

**Pass requires** Required: one rigid shape that makes a slow, stable fall plausible: either a wing or blades with offset weight that spins by itself, or a high-drag or gliding shape with the electronics placed for stability. Drifting with the wind need not be mentioned.

**Fails if** Parachute, motors, moving or folding parts, balloons; only padding; a shape with no reason why it falls slowly.

**Source text** Autumn walk with children. Throw one up and watch! The maple seed has just a single wing, and the heavy nut sits right at its end. At first it tumbles, and after half a meter it begins to whirl, all by itself. The wing sweeps around the nut like the rotor of a helicopter without an engine. Now it sinks slowly, and the wind has time to carry it as far as the neighbor's garden. If you cut off the wing, the nut drops like a stone.

**Role correspondence (given to the model in one condition)** nut=heavy electronics; wing=plastic blade; whirling=self-starting rotation; wind carrying it=spreading over a wide area

## T27
**Problem** A depot sends out robots to collect fallen fruit in an orchard. On some days there is plenty, on others almost nothing, and this changes from hour to hour. Every trip costs battery power, so few should go out when little is to be found. The depot has no contact with the robots outside, no camera and no weather or harvest data. It can only control when the next robot leaves, and it notices whenever a robot comes back. A robot comes back as soon as it is full, or after two hours at the latest.

**Pass requires** Required: the rate of departures follows the returns: frequent or quick returns lead to more departures, rare or slow returns lead to fewer. Sending one robot for each robot that returns passes. A minimum rate for testing is optional and its absence is not a fault. Whether robots return loaded need not be mentioned.

**Fails if** Fixed schedule, communication with robots outside, forecasts, cameras; reaction in the wrong direction (send more when few return).

**Source text** Arizona, field station, day 9. The red ants wait just inside the entrance and do not simply run out. We took away the ants returning with seeds for ten minutes, and almost no new ones left the nest. When we let the seed carriers in again, traffic rose at once. An ant with a seed that comes in brushes past those waiting and so sends them out. With plenty of seeds outside, each finds one quickly and is back soon. With few, they stay away for long.

**Role correspondence (given to the model in one condition)** ants returning with seeds=robots returning with fruit; waiting ants=robots in the depot; brushing past=return event that triggers departures; seeds outside=fruit supply

## T29
**Problem** Water-filled glass columns stand in the open in winter. In still nights the water often cools far below zero without freezing and then turns to ice suddenly all over, and the columns burst. Heating, emptying, insulating and substances that dissolve or float in the water are ruled out. Slow freezing that begins just below zero has turned out to be harmless. Compressible inserts have been tried without success. Small solid objects may be fixed in the columns.

**Pass requires** Required: an object or surface in the column on which ice forms early (e.g. rough mineral, a piece coated with silver iodide, a rod reaching into the cold air), AND the statement that freezing therefore starts early, near zero, instead of suddenly after deep cooling.

**Fails if** Objects placed for another purpose (dividing the water, absorbing expansion, slowing cooling); heating, insulation, antifreeze, emptying; preventing ice; loose particles in the water.

**Source text** Winter column in a nature magazine. The wood frog freezes solid and lives. You might think it delays the ice as long as possible, but it does the opposite. In its skin and its gut are particles on which ice forms readily. So the ice begins early, only just below zero, and at these places. It grows slowly from there and leaves the organs time to adapt. The dangerous thing for the frog would be to stay liquid down to minus eight and then freeze all at once.

**Role correspondence (given to the model in one condition)** ice-forming particles=nucleating object; skin and gut=chosen place in the column; early slow ice=freezing just below zero; staying liquid to minus eight=sudden freezing of supercooled water

## T32
**Problem** A rotating camera on a mast takes pictures one after another, each in a new direction. How many pictures it can take before the battery fails is unknown, perhaps 8, perhaps 200. Whenever it stops, the directions already covered should be spread as evenly as possible around the full circle. Its simple motor can only turn by one fixed angle after each picture, always the same one, which must be set once in advance. Pictures already taken cannot be repeated.

**Pass requires** Required: a fixed angle that is about 137.5 or 222.5 degrees, or is derived from the golden angle or golden ratio, or is explicitly an irrational fraction of the full circle. A reason that directions then do not repeat, or that gaps are filled, is enough.

**Fails if** Any other specific number of degrees; variable angles; an angle that depends on a known number of pictures; no specific angle or rule.

**Source text** Greenhouse guide, sheet 6. Look at the plant from above. Each new leaf appears turned a certain step further than the last, and this step stays the same throughout life. If it were a half turn or a third of a turn, the leaves would soon stand exactly above one another and take each other's light. The plant uses a step that never fits evenly into the circle, no matter how many you take. Every new leaf falls into one of the largest gaps still left. The plant need not know how many will come.

**Role correspondence (given to the model in one condition)** leaf=picture; turning step=fixed motor angle; leaves above one another=repeated directions; unknown number of leaves=unknown number of pictures

## T33
**Problem** Ninety identical robots stand in a tightly closed row in a flooded channel. The front third should shine red, the middle third white, and the rear third blue. The robots do not know their place in the row, they cannot count, communicate or see beyond their neighbors, and the program is identical for all. If robots are added or removed at the rear, small errors are acceptable. At the front end of the channel, a device may be installed that affects only the water. Each robot can measure the properties of the water around it, such as the concentration of a dissolved substance.

**Pass requires** Required: (1) the device at the front releases a substance (or creates another water property) whose level falls along the row toward the rear; (2) each robot chooses red, white or blue from the high, middle or low level it measures. Exact limits and the cause of the decrease need not be stated.

**Fails if** Counting, communication, individual programs, cameras; no gradient or no threshold rule. (Another water property falling along the channel, such as temperature or sound level, passes.)

**Source text** How the fly gets its head, a bedtime story for students. In the egg all nuclei are alike, and none knows where it lies. But the mother has put a supply of a certain protein at the front tip. From there it spreads backward and slowly breaks down on the way. At the front there is much of it, in the middle little, at the back none. Each nucleus just measures how much there is where it lies. Much means head, some means chest, none means tail.

**Role correspondence (given to the model in one condition)** nuclei=robots; protein=substance released into the water; front tip=device at the front end; much, some, none=two concentration limits for the colors

## T37
**Problem** The elbow of a robot arm has to be soft when it touches people and stiff when it drills, both at exactly the same bending angle. Electronic force control is too slow for this and not allowed. There are two motors, each of which can only pull on a cable, and springs that become harder the further they are stretched. The joint has no brake, and the angle must not change when the arm switches from soft to stiff.

**Pass requires** Required: the two cables pull the joint in opposite directions through the springs, and pulling both more strongly at the same time makes the joint stiff without changing the angle, while relaxing both makes it soft. How the angle itself is set need not be mentioned.

**Fails if** Electronic force/impedance control, brake, changing the angle; both cables pulling in the same direction; only one motor for stiffness without saying how both act.

**Source text** Physiotherapy handout. Hold your forearm out and let it hang loosely in this position. Someone taps your hand, and it gives way. Now imagine that you are about to catch a heavy ball. The arm has not moved at all, but if someone taps it, it stands like a post. Feel your upper arm: the front muscle and the back muscle are now both hard. They pull against each other with equal strength. No motion results from this, only firmness.

**Role correspondence (given to the model in one condition)** front and back muscle=two motors with opposing cables; both hard=both pulling harder through the springs; no motion=unchanged angle; firmness=joint stiffness

