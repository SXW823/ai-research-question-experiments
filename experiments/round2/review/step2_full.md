# 第二步：题目、来源、无关来源、评分要点

## A01
**题目** Forty battery-powered warning beacons stand along a mountain road. Drivers are confused because each beacon blinks at its own moment. All beacons should end up blinking in unison. There is no cable, radio, satellite signal or master beacon, and beacons may be replaced at any time. Every beacon has its own slightly inaccurate timer and a light sensor that can see the flashes of nearby beacons.

**正确来源** Field note, mangrove river, second night. The male beetles in one tree start the evening flashing in disorder. Each has an inner rhythm that builds up and ends in a flash. When a beetle sees a neighbor flash, its own build-up jumps ahead a little, so its next flash comes sooner. Those that were nearly ready flash at once. No beetle leads, and newcomers fall in the same way. After about half an hour, the whole tree pulses as one.

**无关来源** Research digest. Certain fish find prey by sensing weak electric fields, but their own breathing and discharges disturb these sensors heavily. Their brain solves this in a curious way. Whenever it sends a command to the body, a copy goes to the sensing area. There, the usual result of this command has been learned over time, and exactly this expected pattern is subtracted. What the fish causes itself disappears. What remains is the outside world. If its body changes, the expected pattern is slowly relearned.

**达标要点** Each beacon must adjust its own timing in response to neighbor flashes seen by its light sensor (e.g. advance or shift its phase a little), repeatedly, so that the group converges on simultaneous flashing.

**不达标情形** Uses a master, a shared clock, radio or cable; only sets identical timers once; or merely says "synchronize using the sensors" without saying how a beacon changes its timing.

**角色对应** beetle=beacon; inner build-up=beacon's timer; seeing a neighbor flash=light sensor detecting a nearby flash; jump ahead=advancing the timer

## A02
**题目** Delivery robots travel between two halls that are connected by several corridors of different length. Corridors are sometimes blocked for days and later reopened. The robots should come to use the shortest open corridor on their own. They have no map, no clock, no communication and no memory of earlier trips. Each can spray a faint ink that fades within minutes, and can sense how strong the ink is at a corridor entrance.

**正确来源** From a letter by a naturalist: "You ask how such simple ants pick the better branch. Each one, going and returning, leaves a little scent, and each prefers the branch that smells stronger. On the short branch they are back sooner, so scent is renewed more often there. The scent also vanishes quickly, and this is the secret: a branch that is no longer walked is soon forgotten. A few ants always stray, and so new ways are found."

**无关来源** Museum label. The paddlefish hunts plankton in muddy rivers. The electric signals of its prey are often too weak to trigger its sense cells. Surprisingly, it catches more when the water is filled with a moderate amount of random electrical noise. The noise lifts the weak signal over the trigger level now and then, and it does so most often when the signal is at its peak. The cells therefore fire in the rhythm of the prey. With too much noise, the rhythm is drowned again.

**达标要点** Robots mark the corridor they use, choose corridors with probability increasing with ink strength, and fading ink makes shorter/open corridors dominate while blocked ones are forgotten; some random choice (or equivalent) must allow reopened corridors to be found again.

**不达标情形** Requires a map, timing of trips, memory or communication; or has no way to rediscover a reopened corridor or forget a blocked one.

**角色对应** ant=robot; scent=fading ink; branch=corridor; straying ants=occasional random corridor choice

## A03
**题目** A factory distributes coolant through a dense mesh of 200 small channels, each with its own motorized throttle. Which machines need coolant changes from month to month. Pumping costs are too high because all throttles stand half open. Engineers want the mesh to turn by itself into a few wide routes to the machines in use. There is no central computer and no list of active machines. Each throttle can only sense the flow through its own channel.

**正确来源** Encyclopedia entry. In a growing embryo, blood first runs through a fine, even net of tiny vessels. The wall of each vessel feels the drag of the blood passing it. Where the flow is strong, the vessel widens, and it then carries still more. Where the flow is weak, the vessel narrows and finally closes. Without any plan of the body, the net turns into a few large vessels with branches. If demand moves, flow changes, and the vessels are remodelled again.

**无关来源** Diary of a desert botanist. Rain at last, and yet only some of the seeds have sprouted. I dug up the others: healthy, alive, asleep. All come from the same plant. If all sprouted with the first rain and drought followed, the family would end here. If none did, it would miss a good year. So each seed seems to throw its own dice about when to wake. In any single year this is not the best result. Over many years, nothing else survives.

**达标要点** Each throttle opens further when its own flow is high and closes when its own flow is low (local rule), so that main routes emerge; should keep some minimum opening, slow change or periodic reopening OR otherwise plausibly adapt when demand moves.

**不达标情形** Uses central control or knowledge of active machines; or closes throttles with high flow / equalizes flow.

**角色对应** vessel=channel; vessel wall sensing drag=throttle sensing its own flow; widening=opening the throttle; narrowing=closing the throttle

## A04
**题目** A small crawler must find the source of a gas leak in a dark, empty hall. It has one gas sensor, whose reading is steady but tells nothing about direction. The crawler can drive straight ahead or turn by a random angle that it cannot control or measure. It has no map, compass or position, and it can remember only the reading of a few seconds ago.

**正确来源** Interview with a microbiologist. "The cell is too small to sense which side is sweeter. So it swims straight for a while, then tumbles and heads off in some random direction." And how does it find the sugar? "It compares now with a few seconds ago. If things are getting better, it puts off the next tumble. If they get worse, it tumbles soon. Good directions simply last longer than bad ones, and this is enough."

**无关来源** Radio feature, transcript. "They stay under the ground for thirteen or seventeen years, and then millions come out at once." Why not twelve or sixteen? "Think of enemies whose numbers peak every two, three, four or six years. A cicada with a twelve-year cycle would meet all of them, again and again. Thirteen and seventeen cannot be divided by any smaller number. So an enemy with a three-year cycle meets the seventeen-year cicada only once in fifty-one years."

**达标要点** Compare current reading with the one a few seconds ago; if rising, keep going straight (longer); if falling or not rising, make a random turn sooner; repeat.

**不达标情形** Needs direction measurement, controlled turns, a map, several sensors, or a memory of many readings.

**角色对应** cell=crawler; sweetness=gas reading; tumble=random turn; swimming straight=driving straight

## A05
**题目** Cleaning robots enter a large tank one by one through a pipe. A heavy cover inside can be lifted only if at least about thirty robots push at the same moment. Pushing with fewer damages them. The robots cannot see, count or identify one another and have no radio. Each can release a harmless dye that slowly breaks down in the water, and can measure the dye concentration around it.

**正确来源** Lecture script, page 4. A single glowing bacterium in the open sea stays dark, because its light would be wasted. Every cell constantly gives off a small amount of a signal substance, which decays with time. When few cells are present, the substance stays thin. When many are crowded together, it builds up. Once the concentration passes a certain level, every cell switches on its light, practically at the same time. The cells never count each other. The substance does it for them.

**无关来源** Children's science book. Grab a lizard by the tail and you may be left holding only the tail! In some of its tail bones there is a ready-made crack, a weak place where the tail can break cleanly. When something pulls hard, the tail snaps off right there, hardly bleeds, and the lizard runs away. The tail is a loss, but a small one. Later, a new one grows. The lizard gives up a part in order to save the whole.

**达标要点** Every robot continuously releases dye at a fixed rate; since dye decays, concentration reflects number present; each starts pushing when concentration passes a threshold calibrated to about thirty robots.

**不达标情形** Requires counting, radio, identification; robots push on a fixed timer; or no link between concentration and number.

**角色对应** cell=robot; signal substance=dye; concentration level=dye threshold; switching on light=starting to push

## A06
**题目** A microphone in a machine tool should pick up the faint crackle of a tool that is about to break. The machine's own axis movements produce noise that is far louder. This noise is nearly the same each time the same movement command is given, but it changes slowly over the weeks. No second microphone can be fitted, the machine cannot be made quieter, and the crackle covers the same frequencies as the noise. The control signals of the axes are available.

**正确来源** Research digest. Certain fish find prey by sensing weak electric fields, but their own breathing and discharges disturb these sensors heavily. Their brain solves this in a curious way. Whenever it sends a command to the body, a copy goes to the sensing area. There, the usual result of this command has been learned over time, and exactly this expected pattern is subtracted. What the fish causes itself disappears. What remains is the outside world. If its body changes, the expected pattern is slowly relearned.

**无关来源** Logbook, Antarctic station. The birds stand packed against each other through the storm. I first pitied those on the windy side. After hours of watching I saw that they do not remain there. A bird that feels the wind on its back shuffles slowly along the flank to the sheltered side and presses itself in again. This exposes the next one, which soon does the same. Thus the whole group creeps, and everyone spends some time in the warm middle and some at the edge.

**达标要点** Learn the typical noise waveform for each movement command, use the command signal to predict it, subtract it from the microphone signal, examine the remainder, and keep updating the learned noise slowly.

**不达标情形** Relies on frequency filtering, a second microphone, quieter machine, or simple loudness threshold; no use of commands to predict noise.

**角色对应** fish's command copy=axis control signal; expected pattern=learned noise for that command; subtraction=removing predicted noise from microphone signal; outside world=crackle of the tool

## A07
**题目** A sealed vibration switch on a remote bridge closes only when shaking exceeds a fixed level. Engineers want to know the frequency of a very weak, regular sway that stays just below this level, so the switch never closes. The switch cannot be opened, replaced or adjusted, and no other sensor can be installed. The sway itself cannot be strengthened. A small shaker can be clamped to the outside of the switch housing. The closing times can be recorded for weeks.

**正确来源** Museum label. The paddlefish hunts plankton in muddy rivers. The electric signals of its prey are often too weak to trigger its sense cells. Surprisingly, it catches more when the water is filled with a moderate amount of random electrical noise. The noise lifts the weak signal over the trigger level now and then, and it does so most often when the signal is at its peak. The cells therefore fire in the rhythm of the prey. With too much noise, the rhythm is drowned again.

**无关来源** Conference abstract. Wave-type electric fish explore their surroundings with a constant electric hum. If two fish with similar hums meet, their sense is disturbed. Within seconds, both alter their hum. The fish whose hum is lower goes lower still, and the one whose hum is higher goes higher, until the gap is large enough. Neither fish knows the other's intention. Each merely determines on which side of its own hum the foreign one lies and moves away from it.

**达标要点** Use the shaker to add moderate random vibration (or another added vibration such as a known bias/dither) so that the total crosses the level mostly at sway peaks; then find the sway frequency from the statistics/timing of closings; amount of added vibration must be moderate/tuned.

**不达标情形** Replaces or adjusts the switch, adds another sensor, amplifies the sway, or shakes without explaining how the sway's frequency is recovered from closing times.

**角色对应** weak prey signal=weak sway; sense cell trigger level=switch closing level; random electrical noise=random shaking by the shaker; firing rhythm=timing of switch closings

## A08
**题目** After a power failure, 500 identical pumps in a region restart on their own. Often the power returns only briefly, and every pump that is starting during the second failure is destroyed. Sometimes the power returns for good, and then water is needed soon. Nobody can predict which case it is. Pumps cannot communicate, measure the grid or receive commands, and all run the same program. Losing all pumps at once would be a disaster, while losing some is acceptable.

**正确来源** Diary of a desert botanist. Rain at last, and yet only some of the seeds have sprouted. I dug up the others: healthy, alive, asleep. All come from the same plant. If all sprouted with the first rain and drought followed, the family would end here. If none did, it would miss a good year. So each seed seems to throw its own dice about when to wake. In any single year this is not the best result. Over many years, nothing else survives.

**无关来源** Field note, mangrove river, second night. The male beetles in one tree start the evening flashing in disorder. Each has an inner rhythm that builds up and ends in a flash. When a beetle sees a neighbor flash, its own build-up jumps ahead a little, so its next flash comes sooner. Those that were nearly ready flash at once. No beetle leads, and newcomers fall in the same way. After about half an hour, the whole tree pulses as one.

**达标要点** Each pump independently draws a random restart delay (or random decision to wait), spread so that some start soon and a sizable part stays off for much longer, so that no single second failure can destroy all.

**不达标情形** All pumps use the same delay; uses communication, grid measurement or prediction; fixed delays set individually by a central plan MAY pass only if compatible with identical programs (e.g. derived from serial number).

**角色对应** seed=pump; rain=return of power; drought=second failure; throwing dice about waking=random restart delay

## A09
**题目** A radar must pause for one second at regular intervals to test itself. In the area, several other systems interfere at regular intervals. Their periods are whole numbers of seconds between 2 and 12, but nobody knows which of them are active, and they cannot be detected. If the pause falls together with an interference, the test fails. The pause interval must be a constant whole number of seconds between 20 and 24. The number of coincidences should be as low as possible, whichever systems are active.

**正确来源** Radio feature, transcript. "They stay under the ground for thirteen or seventeen years, and then millions come out at once." Why not twelve or sixteen? "Think of enemies whose numbers peak every two, three, four or six years. A cicada with a twelve-year cycle would meet all of them, again and again. Thirteen and seventeen cannot be divided by any smaller number. So an enemy with a three-year cycle meets the seventeen-year cicada only once in fifty-one years."

**无关来源** From a letter by a naturalist: "You ask how such simple ants pick the better branch. Each one, going and returning, leaves a little scent, and each prefers the branch that smells stronger. On the short branch they are back sooner, so scent is renewed more often there. The scent also vanishes quickly, and this is the secret: a branch that is no longer walked is soon forgotten. A few ants always stray, and so new ways are found."

**达标要点** Choose 23 seconds, with the reason that it is prime / shares no divisor with any period from 2 to 12, so coincidences are as rare as possible.

**不达标情形** Any other interval, a random or varying interval, or no specific number.

**角色对应** cicada emergence cycle=pause interval; enemies' cycles=interference periods; years=seconds; meeting an enemy=pause coinciding with interference

## A10
**题目** An inspection robot crawls through pipes and pulls a 30-meter measuring cable behind it. The cable or one of the robot's four side arms sometimes gets wedged, and the robot is then lost. Rescue from outside is impossible, stronger motors would tear the pipe lining, and nobody can predict where it will get stuck. The robot costs a hundred times more than an arm or the cable. Its computer often fails when it is stuck, so the solution must work without the computer.

**正确来源** Children's science book. Grab a lizard by the tail and you may be left holding only the tail! In some of its tail bones there is a ready-made crack, a weak place where the tail can break cleanly. When something pulls hard, the tail snaps off right there, hardly bleeds, and the lizard runs away. The tail is a loss, but a small one. Later, a new one grows. The lizard gives up a part in order to save the whole.

**无关来源** Encyclopedia entry. In a growing embryo, blood first runs through a fine, even net of tiny vessels. The wall of each vessel feels the drag of the blood passing it. Where the flow is strong, the vessel widens, and it then carries still more. Where the flow is weak, the vessel narrows and finally closes. Without any plan of the body, the net turns into a few large vessels with branches. If demand moves, flow changes, and the vessels are remodelled again.

**达标要点** Build a deliberate weak point / passive breakaway joint at the base of each arm and of the cable that separates under a pull lower than what harms the robot or lining, so that the robot leaves with the wedged part lost; passive, no computer; parts replaced later.

**不达标情形** Needs the computer or remote command; relies on stronger pulling, or only on avoiding getting stuck.

**角色对应** tail=arm or cable; ready-made crack=breakaway joint; pull by an attacker=pull when wedged; lizard's body=robot

## A11
**题目** Sixty identical sensor robots must stand close together on an ice field for three months, and body heat from their electronics keeps the group warm. Robots at the windward edge lose so much heat that their batteries die within days, while those in the middle stay warm. No shelter or additional energy is available. The robots have no radio or leader and do not know their position in the group. Each can sense wind and temperature at its sides and can drive slowly.

**正确来源** Logbook, Antarctic station. The birds stand packed against each other through the storm. I first pitied those on the windy side. After hours of watching I saw that they do not remain there. A bird that feels the wind on its back shuffles slowly along the flank to the sheltered side and presses itself in again. This exposes the next one, which soon does the same. Thus the whole group creeps, and everyone spends some time in the warm middle and some at the edge.

**无关来源** Interview with a microbiologist. "The cell is too small to sense which side is sweeter. So it swims straight for a while, then tumbles and heads off in some random direction." And how does it find the sugar? "It compares now with a few seconds ago. If things are getting better, it puts off the next tumble. If they get worse, it tumbles soon. Good directions simply last longer than bad ones, and this is enough."

**达标要点** Robots feeling strong wind/cold at a side leave the windward edge and move along the outside to the sheltered (lee) side and rejoin, repeatedly, so that exposure rotates among all; local sensing only.

**不达标情形** Needs leader, radio, positions or a schedule; robots all push to the middle without rotation; adds shelter or energy.

**角色对应** bird=robot; wind on the back=wind sensed at a side; sheltered side=leeward side of the group; warm middle=middle of the robot group

## A12
**题目** Two underwater vehicles from different companies often work close to each other. Each finds its way by sending out a continuous tone and listening to the echo. When both tones have nearly the same pitch, both vehicles go blind. They cannot exchange messages, were not agreed on in advance, and neither may stop transmitting. Each vehicle can change its own tone slightly and can hear whether the other tone is higher or lower than its own.

**正确来源** Conference abstract. Wave-type electric fish explore their surroundings with a constant electric hum. If two fish with similar hums meet, their sense is disturbed. Within seconds, both alter their hum. The fish whose hum is lower goes lower still, and the one whose hum is higher goes higher, until the gap is large enough. Neither fish knows the other's intention. Each merely determines on which side of its own hum the foreign one lies and moves away from it.

**无关来源** Lecture script, page 4. A single glowing bacterium in the open sea stays dark, because its light would be wasted. Every cell constantly gives off a small amount of a signal substance, which decays with time. When few cells are present, the substance stays thin. When many are crowded together, it builds up. Once the concentration passes a certain level, every cell switches on its light, practically at the same time. The cells never count each other. The substance does it for them.

**达标要点** Each vehicle checks whether the other tone is higher or lower and shifts its own tone away (lower if the other is higher, higher if the other is lower) until the gap is sufficient.

**不达标情形** Requires agreement, messages, pauses/time sharing, preassigned tones; or both shift in the same/random direction without using higher/lower information.

**角色对应** fish=vehicle; electric hum=tone; foreign hum=other vehicle's tone; moving away=shifting pitch away

## C01
**题目** Robots patrol a hall of 300 floor tiles. Each robot marks every tile it crosses with fluorescent ink, but nozzles are worn, so the amount of ink varies greatly and unpredictably. A robot arriving at a junction should turn to the tile that was visited longest ago. Robots have no clock, radio or memory of other robots, and tiles contain no electronics. Any inks may be used, and robots carry a color sensor.

**正确来源** From "Animals of the Tessaly Shore". The veil snail returns each night to the freshest track of its kind. Tracks can be thick or thin, so strength says nothing about age. The snail therefore lays down two scents at once, always in the same proportion. One vanishes within hours, the other lasts for days. A snail that finds a track pays no attention to how strong it smells. It attends only to how much of the short-lived scent is left compared with the lasting one.

**无关来源** Dance description, isle of Fenwara. The long row faces the sea. The young ones who may not dance yet crouch at the left end. If a dancer falls, no one runs along the row, for this would be ugly. Whoever finds the place on the right empty takes one step to the right. Now the place that this dancer has left is empty, and the next one steps over. You see the hole wander along the row to the left like a wave, and at the end a young one steps in.

**达标要点** Mark with two inks in a fixed proportion that fade at different speeds and compare the ratio (not the brightness); the tile with the least fast-fading ink relative to the slow one was visited longest ago.

**不达标情形** Uses brightness of one ink, timestamps, clocks, communication, or repairs the nozzles.

**角色对应** two scents=two inks fading at different speeds; track thickness=amount of ink from worn nozzles; proportion=ratio of the two ink signals; age of the track=time since the tile was visited

## C02
**题目** Two transport robots serve a narrow gallery from opposite ends and often meet in the middle. One of them must then reverse all the way, which costs much time. Over the weeks both should have to reverse equally often. They have no radio, cannot recognize or remember earlier meetings since their memory is erased at every loading stop, and there is no counter or sign in the gallery. When they stand face to face, their grippers can touch.

**正确来源** Custom on the cliff paths of Morva. When two goat drivers meet where only one can pass, nobody argues. One of them has a grey pebble in his pocket. The one who has it walks on, and he hands the pebble to the other, who climbs back. There is just one such pebble for the pair. A driver who had to climb back today therefore carries the proof in his own pocket, and next time he will walk on. Even the most forgetful man cannot cheat or be cheated.

**无关来源** Bestiary of the Low Sea, folio 12. The mortarfish has neither teeth nor arms. Its mouth is a soft bag filled with coarse sand. It lowers this bag upon a snail, and the sand, being loose, flows down around the shell on all sides. Then the fish sucks the water out from between the grains. At once they are pressed together, and the bag becomes as hard as stone in exactly the shape of the prey. When it lets the water back in, the sand flows again and the snail is free.

**达标要点** Use one physical object (token) for the pair: whoever carries it has the right of way and hands it to the other, who reverses; so the turns alternate without memory. (Or the equivalent reversed rule, with consistent hand-over.)

**不达标情形** Relies on memory, radio, counters, fixed priority or random choice; an object that is not handed over so that turns do not alternate.

**角色对应** goat driver=robot; pebble=object passed between grippers; climbing back=reversing; pocket=gripper or storage place on the robot

## C03
**题目** A steel hook in a remote mine carries changing loads that nobody records. After an unknown number of load cycles it will crack without warning. A visitor comes once a year and may only look at it. The visitor should be able to tell roughly how much of the hook's life is used up, for example a quarter, half or three quarters. No electronics, power, load recording or test equipment are available. Small extra parts may be attached to the hook.

**正确来源** From the memoirs of a bridge warden in Tolm. My grandmother never trusted the great rope, for it looks healthy until the hour it parts. Beside it she tied five threads that swing and strain along with it. The first was spun very thin, the second a little thicker, and so on, yet even the fifth was weaker than the rope. In the spring she counted. One torn thread meant a young rope. With three torn she ordered hemp. She never saw the fifth one go.

**无关来源** On the manners of the Sorrel court. Anyone may call out "Hear me first!" and he will be heard first. Yet whoever calls must put one of his seven silver rings in the bowl, and the rings are returned only at the new moon. Those who shout over trifles soon stand there with bare fingers and must wait behind everyone else, even when their house is on fire. No one checks whether a matter is truly pressing. Since the rings were introduced, the calls have become rare and serious.

**达标要点** Attach several small strips/links that undergo the same loading and are graded so they crack one after another, all before the hook (e.g. at 25, 50, 75 percent of its life); the number broken shows life used.

**不达标情形** Only one warning part or simple visual inspection; electronics or load recording; parts that do not share the loading.

**角色对应** great rope=hook; graded threads=attached strips of graded strength; torn threads counted=broken strips counted; spring visit=yearly visit

## C04
**题目** A laboratory wants to know which of two metal samples is heavier. The difference is tiny. Only one scale is available, and only one sample fits on it at a time. The scale's reading creeps upward at a steady but unknown rate the whole time, and this creep between two weighings is larger than the difference between the samples. The scale cannot be reset or repaired, there is no reference weight, and each weighing takes exactly one minute.

**正确来源** Rule of the Quillan cheese judges. As the evening goes on, every judge grows milder, and each slice seems a little better than the last. So it would be unjust to taste the northern cheese first and the southern one after it. We taste north, then south, then south again, and north at the very end. The first and last marks belong to the north, the two in the middle to the south. Thus the growing mildness has favored both equally, and what still separates them is the cheese.

**无关来源** Letters of the sisters Aune. "Before you sailed we each copied the same almanac: what the garden will do on every day of the year. I shall write only when the garden disobeys the book. So if no pigeon comes, do not think that I am lazy. It means that everything stands just as your page for today says. And if one does come, correct your page and all that follow, as I shall correct mine, so that our two books always remain the same."

**达标要点** Weigh in the symmetric order A, B, B, A at equal time spacing and compare the sum/average of the A readings with that of the B readings, so steady creep cancels. Equivalent symmetric designs (A, B, A with mean of the A's compared to B) pass.

**不达标情形** Simple A then B, plain repetition A,B,A,B with averages without correction, resetting or reference weight.

**角色对应** growing mildness=upward creep of the scale; northern and southern cheese=the two samples; order of tasting=order of weighing; marks=readings

## C05
**题目** One robot at a river knows the current water level, which changes all the time. Eighty others move around at random and exchange data only when two happen to meet. Each should hold a fairly recent level. At present old values keep circulating, since nobody can tell which of two values is newer. If the river robot fails, all should notice after a while that they know nothing. No robot has a clock or knows the time, and robots cannot tell who the other one is.

**正确来源** How news travels among the salt nomads of Ghar. He who has seen the well himself tells of it and hands over a string of twenty beads. Whoever passes the news on gives a string with one bead less than his own, and each morning everyone takes a bead off his own string too. If two people with different news meet, the longer string is believed. News without beads is no longer told. So old tales die out by themselves, though no one ever asks when they began.

**无关来源** Building notes from the temple of Ushmal. After the feast, all crowded to the small gate, and shoulder wedged against shoulder until nobody could move. The young builder asked for a thick pillar, to be set two steps before the gate, right in the way. The elders laughed: he wants to cure the crowding with an obstacle! But the pillar took the pressure of the crowd upon itself. Between it and the gate, people had room again, and they slipped out left and right, one after another.

**达标要点** Each value carries a freshness number; the river robot always gives the maximum; the number falls at each passing on and/or steadily while carried (e.g. per distance driven or program step); on meeting, the value with the higher number is adopted; at zero it is discarded.

**不达标情形** Time stamps or clocks, averaging values, majority vote, identification of robots; no way for old values to expire.

**角色对应** person at the well=river robot; news=water level value; beads=freshness number; longer string=higher number wins; news without beads=value discarded at zero

## C06
**题目** Seventy floating robots stand side by side across a bay and hold up a barrier. Five spare robots wait at the eastern end. If a robot fails and drifts away, its place must be filled within a minute. A spare would need twenty minutes to reach the far end. There is no radio and no leader, nobody knows its number in the row, and each robot can only sense whether there is a robot directly to its left and right. No robot may stay out of its place for longer than some seconds.

**正确来源** Dance description, isle of Fenwara. The long row faces the sea. The young ones who may not dance yet crouch at the left end. If a dancer falls, no one runs along the row, for this would be ugly. Whoever finds the place on the right empty takes one step to the right. Now the place that this dancer has left is empty, and the next one steps over. You see the hole wander along the row to the left like a wave, and at the end a young one steps in.

**无关来源** Household book of the convent at Lys. The novices pick the stones out of the lentils. How should the abbess know how many they overlook, when she does not know how many there were? Before the work begins, she secretly mixes in twenty stones, each with a tiny scratch underneath. In the evening she turns over the stones that were picked out. If fifteen are scratched, she knows: of every four stones, one stays in the soup, and this holds for the other stones just as well.

**达标要点** The robot next to the gap on the side of the spares (east) moves one place into the gap, leaving a new gap which its eastern neighbor fills, and so on; the gap travels to the eastern end where a spare enters.

**不达标情形** Spare travels to the gap; radio, leader or numbers; all robots only spread out permanently without the spare entering; both neighbors move in.

**角色对应** dancer=robot in the row; young ones=spare robots; empty place=gap in the barrier; step to the right=moving one place away from the spares into the gap

## C07
**题目** A robot arm must pick up single parts from a table: screws, eggs, glass bulbs, bent brackets. No two parts have the same shape, some break easily, and there are no cameras or force sensors. The gripper may contain no joints, fingers or shape-dependent programs. Suction cups fail, because many parts are rough or full of holes. The arm can only move up and down over the part, and at its end a single air pump can be switched on or off.

**正确来源** Bestiary of the Low Sea, folio 12. The mortarfish has neither teeth nor arms. Its mouth is a soft bag filled with coarse sand. It lowers this bag upon a snail, and the sand, being loose, flows down around the shell on all sides. Then the fish sucks the water out from between the grains. At once they are pressed together, and the bag becomes as hard as stone in exactly the shape of the prey. When it lets the water back in, the sand flows again and the snail is free.

**无关来源** Trade secret of the wax sellers of Oum. In the lid of each chest is a narrow groove with a bead of brown resin at its upper end. In the cold the resin stands still. On a mild day it creeps by a hair, on a hot day by a finger, and it never creeps back. It does not tell the buyer how hot the worst day was, nor how long the road. It adds up everything. If the resin has passed the notch, the buyer leaves the chest where it is.

**达标要点** A flexible airtight bag filled with grains is pressed onto the part, molds around it, then the pump evacuates the air so the grains lock and hold it; letting air in releases it.

**不达标情形** Direct suction on the part, fingers, inflatable bag only without locking grains, or cameras/sensors.

**角色对应** bag of sand=flexible bag with grains on the arm; sucking out water=pumping out air; snail=part; letting water in=letting air in to release

## C08
**题目** Twenty modules of a satellite share one data line to the main computer. Every message carries a priority from 1 to 10, set by the module itself. Since each design team wants its module to be served quickly, all modules now send everything with priority 10, and truly urgent messages are delayed. The main computer cannot judge the content, and the teams' modules cannot be reprogrammed to be honest by order. Only the rules in the line's own access chip may be changed.

**正确来源** On the manners of the Sorrel court. Anyone may call out "Hear me first!" and he will be heard first. Yet whoever calls must put one of his seven silver rings in the bowl, and the rings are returned only at the new moon. Those who shout over trifles soon stand there with bare fingers and must wait behind everyone else, even when their house is on fire. No one checks whether a matter is truly pressing. Since the rings were introduced, the calls have become rare and serious.

**无关来源** From "Animals of the Tessaly Shore". The veil snail returns each night to the freshest track of its kind. Tracks can be thick or thin, so strength says nothing about age. The snail therefore lays down two scents at once, always in the same proportion. One vanishes within hours, the other lasts for days. A snail that finds a track pays no attention to how strong it smells. It attends only to how much of the short-lived scent is left compared with the lasting one.

**达标要点** The access chip gives each module a limited budget of high-priority use that is spent by each high-priority message (higher priority costs more) and refills slowly; when it is spent, messages go at low priority, so modules save it for real urgency.

**不达标情形** Relies on honesty, content checks, central judgment of urgency, or fixed priorities by module only.

**角色对应** courtier=module; calling "Hear me first"=sending with high priority; silver rings=limited priority budget; new moon=periodic refill of the budget

## C09
**题目** A measuring buoy far out at sea has a battery that allows only about ten short radio messages a week. On shore, the water temperature must be known at every moment to within one degree. It mostly follows the daily and tidal rhythm, but storms sometimes shift it unexpectedly. Sending an average every few hours has proved too inaccurate, and storing data for later is of no use. Both the buoy and the shore station have a computer.

**正确来源** Letters of the sisters Aune. "Before you sailed we each copied the same almanac: what the garden will do on every day of the year. I shall write only when the garden disobeys the book. So if no pigeon comes, do not think that I am lazy. It means that everything stands just as your page for today says. And if one does come, correct your page and all that follow, as I shall correct mine, so that our two books always remain the same."

**无关来源** Custom on the cliff paths of Morva. When two goat drivers meet where only one can pass, nobody argues. One of them has a grey pebble in his pocket. The one who has it walks on, and he hands the pebble to the other, who climbs back. There is just one such pebble for the pair. A driver who had to climb back today therefore carries the proof in his own pocket, and next time he will walk on. Even the most forgetful man cannot cheat or be cheated.

**达标要点** Buoy and shore run the same prediction model; the buoy compares its measurement with the shared prediction and transmits only when the error approaches one degree; both then update the model identically; silence means the prediction holds.

**不达标情形** Periodic sending, averages, compression only, sending on change without shared prediction MAY pass only if it plausibly stays within ten messages a week; storing for later.

**角色对应** almanac=shared prediction model; garden=water temperature; pigeon=radio message; correcting both books=updating both models identically

## C10
**题目** Plastic parts slide down a wide chute toward a narrow outlet. When many arrive together, they press against each other from all sides, form an arch directly in front of the opening and block it. The outlet cannot be widened, the inflow cannot be slowed or metered, and shaking, air jets, coatings and moving parts are all forbidden. Only fixed parts may be added inside the chute. The blockages should become much rarer.

**正确来源** Building notes from the temple of Ushmal. After the feast, all crowded to the small gate, and shoulder wedged against shoulder until nobody could move. The young builder asked for a thick pillar, to be set two steps before the gate, right in the way. The elders laughed: he wants to cure the crowding with an obstacle! But the pillar took the pressure of the crowd upon itself. Between it and the gate, people had room again, and they slipped out left and right, one after another.

**无关来源** From the memoirs of a bridge warden in Tolm. My grandmother never trusted the great rope, for it looks healthy until the hour it parts. Beside it she tied five threads that swing and strain along with it. The first was spun very thin, the second a little thicker, and so on, yet even the fifth was weaker than the rope. In the spring she counted. One torn thread meant a young rope. With three torn she ordered hemp. She never saw the fifth one go.

**达标要点** Mount a fixed obstacle at a small distance upstream in front of the outlet (somewhat beyond part size), which carries the pressure of the crowd so that arches do not form at the opening and parts pass around it.

**不达标情形** Moving parts, vibration, widened outlet, metering of inflow; only funnels or guide walls that squeeze parts together without relieving pressure.

**角色对应** crowd=plastic parts; gate=outlet; pillar=fixed obstacle in the chute; pressure of shoulders=pressure between the parts

## C11
**题目** A program examines thousands of X-ray images of welds and reports cracks. The customer wants to know which share of the real cracks it misses. Nobody knows how many cracks there really are. The images cannot be examined by people or by another program, since there are far too many and no other method is reliable. The true welds cannot be cut open. Before the images are given to the program, however, they may be edited.

**正确来源** Household book of the convent at Lys. The novices pick the stones out of the lentils. How should the abbess know how many they overlook, when she does not know how many there were? Before the work begins, she secretly mixes in twenty stones, each with a tiny scratch underneath. In the evening she turns over the stones that were picked out. If fifteen are scratched, she knows: of every four stones, one stays in the soup, and this holds for the other stones just as well.

**无关来源** Rule of the Quillan cheese judges. As the evening goes on, every judge grows milder, and each slice seems a little better than the last. So it would be unjust to taste the northern cheese first and the southern one after it. We taste north, then south, then south again, and north at the very end. The first and last marks belong to the north, the two in the middle to the south. Thus the growing mildness has favored both equally, and what still separates them is the cheese.

**达标要点** Insert a known number of realistic artificial cracks into the images at recorded places, let the program run, and use the share of these it finds/misses as an estimate of the share of real cracks missed.

**不达标情形** Manual review, second program, cutting welds, confidence scores of the program only, or a separate test set of known welds unless it is realistically created by editing the images.

**角色对应** stones=cracks; scratched stones=artificial cracks added to images; novices=the program; abbess's count in the evening=share of the added cracks found

## C12
**题目** Boxes with a sensitive glue travel for weeks through many countries. The glue is ruined by the sum of all warmth it has received: a few hours at 40 degrees harm it as much as several days at 25 degrees. The receiver must see at a glance whether a box has had too much. Electronics, batteries, and records are excluded, and a mark that merely shows the highest temperature is not enough. An indicator may cost only a few cents.

**正确来源** Trade secret of the wax sellers of Oum. In the lid of each chest is a narrow groove with a bead of brown resin at its upper end. In the cold the resin stands still. On a mild day it creeps by a hair, on a hot day by a finger, and it never creeps back. It does not tell the buyer how hot the worst day was, nor how long the road. It adds up everything. If the resin has passed the notch, the buyer leaves the chest where it is.

**无关来源** How news travels among the salt nomads of Ghar. He who has seen the well himself tells of it and hands over a string of twenty beads. Whoever passes the news on gives a string with one bead less than his own, and each morning everyone takes a bead off his own string too. If two people with different news meet, the longer string is believed. News without beads is no longer told. So old tales die out by themselves, though no one ever asks when they began.

**达标要点** An indicator with a substance that moves/reacts/diffuses irreversibly, faster when warmer, so that its progress adds up warmth over time; a mark shows the limit, matched to the glue's sensitivity.

**不达标情形** Maximum temperature indicator, melting/threshold color change only, electronics, records.

**角色对应** chest=box; resin=substance that creeps or reacts faster in warmth; distance in the groove=accumulated warmth; notch=limit mark at which the glue is ruined

