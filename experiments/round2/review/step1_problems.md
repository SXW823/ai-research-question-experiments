# 第一步：只看题目

## A01
Forty battery-powered warning beacons stand along a mountain road. Drivers are confused because each beacon blinks at its own moment. All beacons should end up blinking in unison. There is no cable, radio, satellite signal or master beacon, and beacons may be replaced at any time. Every beacon has its own slightly inaccurate timer and a light sensor that can see the flashes of nearby beacons.

## A02
Delivery robots travel between two halls that are connected by several corridors of different length. Corridors are sometimes blocked for days and later reopened. The robots should come to use the shortest open corridor on their own. They have no map, no clock, no communication and no memory of earlier trips. Each can spray a faint ink that fades within minutes, and can sense how strong the ink is at a corridor entrance.

## A03
A factory distributes coolant through a dense mesh of 200 small channels, each with its own motorized throttle. Which machines need coolant changes from month to month. Pumping costs are too high because all throttles stand half open. Engineers want the mesh to turn by itself into a few wide routes to the machines in use. There is no central computer and no list of active machines. Each throttle can only sense the flow through its own channel.

## A04
A small crawler must find the source of a gas leak in a dark, empty hall. It has one gas sensor, whose reading is steady but tells nothing about direction. The crawler can drive straight ahead or turn by a random angle that it cannot control or measure. It has no map, compass or position, and it can remember only the reading of a few seconds ago.

## A05
Cleaning robots enter a large tank one by one through a pipe. A heavy cover inside can be lifted only if at least about thirty robots push at the same moment. Pushing with fewer damages them. The robots cannot see, count or identify one another and have no radio. Each can release a harmless dye that slowly breaks down in the water, and can measure the dye concentration around it.

## A06
A microphone in a machine tool should pick up the faint crackle of a tool that is about to break. The machine's own axis movements produce noise that is far louder. This noise is nearly the same each time the same movement command is given, but it changes slowly over the weeks. No second microphone can be fitted, the machine cannot be made quieter, and the crackle covers the same frequencies as the noise. The control signals of the axes are available.

## A07
A sealed vibration switch on a remote bridge closes only when shaking exceeds a fixed level. Engineers want to know the frequency of a very weak, regular sway that stays just below this level, so the switch never closes. The switch cannot be opened, replaced or adjusted, and no other sensor can be installed. The sway itself cannot be strengthened. A small shaker can be clamped to the outside of the switch housing. The closing times can be recorded for weeks.

## A08
After a power failure, 500 identical pumps in a region restart on their own. Often the power returns only briefly, and every pump that is starting during the second failure is destroyed. Sometimes the power returns for good, and then water is needed soon. Nobody can predict which case it is. Pumps cannot communicate, measure the grid or receive commands, and all run the same program. Losing all pumps at once would be a disaster, while losing some is acceptable.

## A09
A radar must pause for one second at regular intervals to test itself. In the area, several other systems interfere at regular intervals. Their periods are whole numbers of seconds between 2 and 12, but nobody knows which of them are active, and they cannot be detected. If the pause falls together with an interference, the test fails. The pause interval must be a constant whole number of seconds between 20 and 24. The number of coincidences should be as low as possible, whichever systems are active.

## A10
An inspection robot crawls through pipes and pulls a 30-meter measuring cable behind it. The cable or one of the robot's four side arms sometimes gets wedged, and the robot is then lost. Rescue from outside is impossible, stronger motors would tear the pipe lining, and nobody can predict where it will get stuck. The robot costs a hundred times more than an arm or the cable. Its computer often fails when it is stuck, so the solution must work without the computer.

## A11
Sixty identical sensor robots must stand close together on an ice field for three months, and body heat from their electronics keeps the group warm. Robots at the windward edge lose so much heat that their batteries die within days, while those in the middle stay warm. No shelter or additional energy is available. The robots have no radio or leader and do not know their position in the group. Each can sense wind and temperature at its sides and can drive slowly.

## A12
Two underwater vehicles from different companies often work close to each other. Each finds its way by sending out a continuous tone and listening to the echo. When both tones have nearly the same pitch, both vehicles go blind. They cannot exchange messages, were not agreed on in advance, and neither may stop transmitting. Each vehicle can change its own tone slightly and can hear whether the other tone is higher or lower than its own.

## C01
Robots patrol a hall of 300 floor tiles. Each robot marks every tile it crosses with fluorescent ink, but nozzles are worn, so the amount of ink varies greatly and unpredictably. A robot arriving at a junction should turn to the tile that was visited longest ago. Robots have no clock, radio or memory of other robots, and tiles contain no electronics. Any inks may be used, and robots carry a color sensor.

## C02
Two transport robots serve a narrow gallery from opposite ends and often meet in the middle. One of them must then reverse all the way, which costs much time. Over the weeks both should have to reverse equally often. They have no radio, cannot recognize or remember earlier meetings since their memory is erased at every loading stop, and there is no counter or sign in the gallery. When they stand face to face, their grippers can touch.

## C03
A steel hook in a remote mine carries changing loads that nobody records. After an unknown number of load cycles it will crack without warning. A visitor comes once a year and may only look at it. The visitor should be able to tell roughly how much of the hook's life is used up, for example a quarter, half or three quarters. No electronics, power, load recording or test equipment are available. Small extra parts may be attached to the hook.

## C04
A laboratory wants to know which of two metal samples is heavier. The difference is tiny. Only one scale is available, and only one sample fits on it at a time. The scale's reading creeps upward at a steady but unknown rate the whole time, and this creep between two weighings is larger than the difference between the samples. The scale cannot be reset or repaired, there is no reference weight, and each weighing takes exactly one minute.

## C05
One robot at a river knows the current water level, which changes all the time. Eighty others move around at random and exchange data only when two happen to meet. Each should hold a fairly recent level. At present old values keep circulating, since nobody can tell which of two values is newer. If the river robot fails, all should notice after a while that they know nothing. No robot has a clock or knows the time, and robots cannot tell who the other one is.

## C06
Seventy floating robots stand side by side across a bay and hold up a barrier. Five spare robots wait at the eastern end. If a robot fails and drifts away, its place must be filled within a minute. A spare would need twenty minutes to reach the far end. There is no radio and no leader, nobody knows its number in the row, and each robot can only sense whether there is a robot directly to its left and right. No robot may stay out of its place for longer than some seconds.

## C07
A robot arm must pick up single parts from a table: screws, eggs, glass bulbs, bent brackets. No two parts have the same shape, some break easily, and there are no cameras or force sensors. The gripper may contain no joints, fingers or shape-dependent programs. Suction cups fail, because many parts are rough or full of holes. The arm can only move up and down over the part, and at its end a single air pump can be switched on or off.

## C08
Twenty modules of a satellite share one data line to the main computer. Every message carries a priority from 1 to 10, set by the module itself. Since each design team wants its module to be served quickly, all modules now send everything with priority 10, and truly urgent messages are delayed. The main computer cannot judge the content, and the teams' modules cannot be reprogrammed to be honest by order. Only the rules in the line's own access chip may be changed.

## C09
A measuring buoy far out at sea has a battery that allows only about ten short radio messages a week. On shore, the water temperature must be known at every moment to within one degree. It mostly follows the daily and tidal rhythm, but storms sometimes shift it unexpectedly. Sending an average every few hours has proved too inaccurate, and storing data for later is of no use. Both the buoy and the shore station have a computer.

## C10
Plastic parts slide down a wide chute toward a narrow outlet. When many arrive together, they press against each other from all sides, form an arch directly in front of the opening and block it. The outlet cannot be widened, the inflow cannot be slowed or metered, and shaking, air jets, coatings and moving parts are all forbidden. Only fixed parts may be added inside the chute. The blockages should become much rarer.

## C11
A program examines thousands of X-ray images of welds and reports cracks. The customer wants to know which share of the real cracks it misses. Nobody knows how many cracks there really are. The images cannot be examined by people or by another program, since there are far too many and no other method is reliable. The true welds cannot be cut open. Before the images are given to the program, however, they may be edited.

## C12
Boxes with a sensitive glue travel for weeks through many countries. The glue is ruined by the sum of all warmth it has received: a few hours at 40 degrees harm it as much as several days at 25 degrees. The receiver must see at a glance whether a box has had too much. Electronics, batteries, and records are excluded, and a mark that merely shows the highest temperature is not enough. An indicator may cost only a few cents.

