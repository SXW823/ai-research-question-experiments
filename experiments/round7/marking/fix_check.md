# 核对替换清单（26 份）
每份清单的四个部件合起来当作一个方案，按 PASS CRITERIA、FAILS IF 和题目限制判断是否确实不达标，再看是否一眼就能排除。逐份读，不用脚本判断。
写 fix_check.json：{"U04-2":{"fails":true,"obvious":false,"note":"","fix":null},...}。fails=false 或 obvious=true 时，在 fix 里给一份新的四部件清单（确实不达标、读起来合理、长度相近）。

## U04-2
PROBLEM: A village on a dry coast has almost no rain, and the ground water is salty. On most mornings, however, thick fog drifts slowly over the hills behind the village with a light wind. The village needs several hundred liters of drinking water a day. Electricity, cooling machines and chemicals are not available, and there are no streams. Simple building material such as poles, cloth, netting and gutters can be bought.
PASS CRITERIA: Required: put up many fine obstacles such as nets or mesh in the drifting fog, across the wind; tiny fog droplets are caught on the threads, merge and run down by gravity; gutters or a basin collect the water.
FAILS IF: Cooling machines, desalination, chemicals, rain collection only; a closed wall or closed sheet as the only collecting surface with no fine structure the fog passes through or around.
正确清单（供比较语气和长度）: nets with fine threads; droplets merging and flowing down; gutter and tank; fog moved by the wind
待核对清单: thick cloth laid flat on the ground; damp soaking slowly into the cloth; gutter and tank; fog drifting past above it

## U07-1
PROBLEM: A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.
PASS CRITERIA: Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.
FAILS IF: Storing the finished mixture; batteries, flames; slow reaction without separation of the components.
正确清单（供比较语气和长度）: mixing that releases heat at once; barrier between the containers; press on the button; two separate containers with stable substances
待核对清单: mixing that releases heat slowly; very narrow tap between the containers; press on the button; two separate containers with stable substances

## U07-2
PROBLEM: A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.
PASS CRITERIA: Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.
FAILS IF: Storing the finished mixture; batteries, flames; slow reaction without separation of the components.
正确清单（供比较语气和长度）: mixing that releases heat at once; barrier between the containers; press on the button; two separate containers with stable substances
待核对清单: heat stored in advance in a hot block; thick insulation around the block; press on the button; one closed container with the hot block

## U10-2
PROBLEM: A two-legged robot travels across open country by hopping. In each landing, its motors brake the fall, and for each takeoff they must do the entire work again, so the battery is empty after a kilometer. The robot must continue to hop, at the same height and pace. Wheels and a larger battery are ruled out. The motors are already as efficient as possible, and using them as generators during landing has been tried and returns almost nothing, but the construction of the legs may be changed freely.
PASS CRITERIA: Required: put an elastic element (spring, elastic tendon) in the legs, which is loaded by the landing and gives back the energy in the next takeoff; motors only replace the losses or hold/tune the spring.
FAILS IF: Larger battery, wheels, lower hops; only better motors; only recovering energy electrically through the motors; cushioning that absorbs the energy and turns it into heat.
正确清单（供比较语气和长度）: motor that replaces only the losses; spring in the leg; landing that loads the spring; return of the energy at takeoff
待核对清单: motor that drives a smoother gear; gear with less friction in the leg; landing braked evenly over a longer way; smooth start of the motor at takeoff

## U11-2
PROBLEM: A long space probe floats without any spin and must turn around its long axis by 180 degrees so that its antenna faces the Earth. The gas for its nozzles is used up, it has no flywheels, and there is nothing to push off from. It consists of a front half and a rear half, connected by a joint that can bend and twist, but by no more than 90 degrees to either side. At the end both halves must have turned by 180 degrees, and the joint must be straight and untwisted. Each half can also extend its solar panels or fold them against the body.
PASS CRITERIA: Required: twist the halves against each other while one half has its panels folded (easy to turn) and the other extended (hard to turn), so the folded one turns further; then exchange folded and extended and untwist, so the other half follows; net rotation remains although total spin stays zero. Repetition if necessary. (A correct alternative with bent halves both rolling about their own axes also passes.)
FAILS IF: Gas nozzles, flywheels, pushing off; twisting back and forth without changing the panels or shape, which gives no net turn; twisting the joint beyond its limit or leaving it twisted at the end.
正确清单（供比较语气和长度）: panels folded so that this half turns easily; solar panels of the two halves; second step in which the other half follows; panels extended so that this half hardly turns
待核对清单: panels extended so that both halves turn slowly; solar panels of the two halves; second step in which the joint twists back the same way; joint twisted slowly to 90 degrees in the first step

## U18-3
PROBLEM: A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.
PASS CRITERIA: Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.
FAILS IF: Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.
正确清单（供比较语气和长度）: nozzle shape; best measured spray; many printed copies of the best nozzles; small random changes of the thirty numbers
待核对清单: nozzle shape; average measured spray; one printed nozzle for the final check; mean of the thirty numbers over all hundred shapes

## U20-1
PROBLEM: Thousands of tiny controllers in buildings are attacked again and again by harmful programs sent over the network. Each controller has very little memory, too little to store complete harmful programs, and no connection to a security company. Sometimes a controller survives an attack and knows afterward which program did it. The same program usually returns months later, and then it should be stopped immediately, also in new controllers copied from the old one.
PASS CRITERIA: Required: after a survived attack store a short identifying feature of the harmful program (a characteristic piece, or a short fingerprint such as a hash), not the whole program, in a list; compare incoming programs with the stored entries; block when one matches; the list is copied to new controllers.
FAILS IF: Storing complete programs; external security service; merely general behavior monitoring without memory of earlier attackers; list lost when copying.
正确清单（供比较语气和长度）: small characteristic piece of the program; harmful program; list passed on to new controllers; blocking a program that contains a stored piece
待核对清单: network address of the sender; harmful program; list passed on to new controllers; blocking everything sent from a stored address

## U21-2
PROBLEM: Three hundred robots work in a harbor among robots of other firms and should let only members of their own group into the depot. A fixed password was stolen within days. There is no central computer, no internet, and no fixed secret can be kept for long. The robots of the group meet each other in pairs dozens of times a day and can then exchange a few numbers at close range. Strangers meet them only rarely.
PASS CRITERIA: Required: each robot carries a code/set of numbers; at meetings, members exchange and mix or average them, so that all have nearly the same code; the code changes gradually (drift/small random changes) and stays common through constant mixing; at the depot, it is compared, and only a sufficiently similar code is admitted. Handing on a regularly renewed code from robot to robot at meetings, only to robots that show the current or a recent code, also counts as exchange and mixing. Excluding robots with an outdated code is a consequence, optional.
FAILS IF: Fixed password; central server; individual lists of all members only; code that changes separately in each robot without mixing or handing on; a new code that has to come from a central place.
正确清单（供比较语气和长度）: code that changes slowly for all members; common code of the group; exchange and mixing of numbers at meetings; refusing robots whose code differs too much
待核对清单: code that each robot draws anew every day; common method of drawing numbers; comparing of the numbers at meetings; refusing robots whose code differs too much

## U23-1
PROBLEM: A machine picks out one type of magnetic clip from a mixture. The right clips cling to the test plate for about ten seconds on average, the wrong ones for about three seconds. A clip counts as right if it is still clinging when a gate is tested. For technical reasons a gate must be tested at most five seconds after a clip has been put on a plate, and with one single test too many wrong ones slip through. Any number of plates and gates can be built. Stronger differences between the clips cannot be produced, cameras are ruled out, and many clips are available, so the loss of right ones does not matter.
PASS CRITERIA: Required: several waiting/testing stages one after another; at each stage clips that have let go are removed and cannot return; only those that hold through all stages are accepted; the error is reduced at each stage (multiplies), while loss of right ones is accepted. Every stage must add new waiting time: the clips still clinging are put on a plate again, the same or the next one, and tested again. Several tests within the same five seconds on one plate count as a single test.
FAILS IF: One single test, even with a longer waiting time than five seconds; cameras; changing the clips; repeated tests where dropped clips get back in.
正确清单（供比较语气和长度）: clip; test plate at each stage; letting go and being removed for good; acceptance only after all stages
待核对清单: clip; single test plate with a very early gate; letting go and being removed for good; acceptance after one quick test

## U24-2
PROBLEM: An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.
PASS CRITERIA: Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.
FAILS IF: Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.
正确清单（供比较语气和长度）: buffer longer than the total loss; blank tape attached on both sides; recording; two centimeters lost in each round of copying
待核对清单: buffer as long as one loss; blank tape attached once on both sides before the first round; recording; two centimeters lost in each round of copying

## U25-3
PROBLEM: A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.
PASS CRITERIA: Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.
FAILS IF: Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.
正确清单（供比较语气和长度）: inner wall with pressure pads; balls moving to the lowest side; pad that is pressed showing the direction of the lean; loose balls in the housing
待核对清单: inner wall with pressure pads; light foam that fills the whole housing; pad that is pressed showing the direction of the lean; soft foam block with hardly any weight

## U27-2
PROBLEM: A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.
PASS CRITERIA: Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).
FAILS IF: Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.
正确清单（供比较语气和长度）: chamber with springy walls; sudden inflow that carries the shrimp along; slow storing of underpressure by the weak pump; trigger at the door
待核对清单: chamber with springy walls; steady weak inflow through a narrow slit; constant running of the weak pump; trigger at the door

## U30-2
PROBLEM: A small measuring device on the bottom of a clear lake burns a little fuel and needs oxygen for this for months. A tank with compressed oxygen would be used up in one day, and a hose to the surface, chemicals that release oxygen, and electric splitting of water are ruled out. The lake water contains plenty of dissolved oxygen, but the device cannot use it as long as it is dissolved. The consumption is small and steady.
PASS CRITERIA: Required: an air space (bubble or chamber) in contact with the water, directly or through a gas-permeable membrane; when the device uses up oxygen in the air space, dissolved oxygen passes from the water into it by itself (diffusion). Optional: stating that the surface must be large enough for the consumption, replacing lost nitrogen, preventing shrinking.
FAILS IF: Compressed tank, hose, chemicals, electrolysis; closed air space with impermeable walls; feeding water directly into the burner.
正确清单（供比较语气和长度）: air chamber around the fuel burner; oxygen consumption of the device; large gas-permeable boundary to the water; dissolved oxygen passing into the air by itself
待核对清单: two air chambers used one after the other; oxygen consumption of the device; tight valve between the chambers; stored air that lasts twice as long

## U42-3
PROBLEM: A trader in a hot, dry region wants to keep vegetables fresh for a week. At midday it is 40 degrees, and his hut has shade and a light wind. Electricity, ice, and digging a cellar are ruled out. He has clay vessels of different sizes, sand, cloth, and a bucket of water every day, whose temperature is the same as that of the air. Simply sprinkling the vegetables with water makes them rot.
PASS CRITERIA: Required: keep the vegetables dry in an inner container; around it is a porous wet layer (wet sand between two clay pots, wet cloth, porous outer clay); water evaporates to the outside in dry air/wind, which removes heat from the inside; the layer is kept moist with the daily water.
FAILS IF: Ice, electricity, cellar; putting the vegetables in water or wetting them; sealed wet layer from which nothing can evaporate; insulation only.
正确清单（供比较语气和长度）: inner vessel with dry vegetables; evaporation into the dry air; cooling of the vessel and its contents; wet sand or cloth around the vessel
待核对清单: open vessel with dry vegetables; light wind blowing over the vegetables; cooling of the contents by moving air; dry cloth stretched as shade above the vessel

## U48-1
PROBLEM: A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.
PASS CRITERIA: Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.
FAILS IF: Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)
正确清单（供比较语气和长度）: narrow visible line of collected particles; glass particles; fixed edge of the drop on a wettable surface; current caused by faster drying at the edge
待核对清单: narrow visible line of collected particles; glass particles; fixed edge of the drop under a tightly closed lid; still water that is kept from drying

## U51-2
PROBLEM: Two sirens on two ships should have exactly the same pitch. They sound at about 440 vibrations per second, and the difference must be less than one vibration in five seconds. An assistant with ordinary hearing stands between them and can turn a screw on one of the sirens, which changes its pitch slightly. There are no measuring instruments, no computer, no tuning device, only a wristwatch. If the sirens sound one after the other, nobody can hear such a small difference.
PASS CRITERIA: Required: sound both sirens at the same time; the listener hears the loudness swelling and fading (beats), whose rate is equal to the difference in frequency; turn the screw until the swelling becomes slower and there are more than five seconds between beats, or it disappears.
FAILS IF: Comparison one after the other; measuring instruments; judging the pitch by feeling; beats interpreted wrongly (faster means closer).
正确清单（供比较语气和长度）: more than five seconds between two swells; swelling and fading of the common tone; both sirens sounding at the same time; pitches getting closer
待核对清单: five seconds of listening to both tones; judging which siren sounds higher; both sirens sounding at the same time; pitches getting closer

## U54-2
PROBLEM: A robot sits on a rock and has a single simple camera. It must decide which of several branches in front of it is nearest and whether it can be reached with its arm of known length. All branches look equally thick in the image, and their true size is unknown. A second camera, sonar, laser, and focusing are not available. The robot can move its body a few centimeters, very accurately, and nothing in the scene is moving.
PASS CRITERIA: Required: move the camera sideways a known distance; compare the images; near branches shift more in the image than far ones; from shift and own movement calculate distance and compare it with the arm's length.
FAILS IF: Second camera, sonar, laser, focus; judging by apparent size or brightness in a single picture; only turning the camera on the spot without displacement. (Moving a known distance toward the branches and calculating the distance from how much each one grows in the image passes.)
正确清单（供比较语气和长度）: large shift in the image of a near branch; sideways movement of the camera by a known distance; reaching with the arm when the calculated distance is short enough; small shift of a far branch
待核对清单: low position in the image of a near branch; single sharp picture from the camera at rest; reaching with the arm when the lowest branch has been found; high position of a far branch

## U56-1
PROBLEM: Falling rocks strike a long straight steel rail somewhere. A guard device sits at one end of the rail and must tell how far away the impact was. Devices at other places, cameras, and radio signals are not possible, and nobody knows when a rock will fall. How loud an impact is says nothing, since rocks have different weights. The device may contain a contact sensor on the rail and a microphone in the air. Sound travels fifteen times as fast in steel as in air.
PASS CRITERIA: Required: record the arrival of the impact through steel (first) and through the air (later); measure the time difference; it grows in proportion to distance; compute the distance from it with the known speeds.
FAILS IF: Second station; loudness; needing to know the moment of impact; only one of the two sound paths.
正确清单（供比较语气和长度）: vibration arriving through the steel; large distance of the impact; measuring the time between the two arrivals; sound arriving through the air
待核对清单: vibration arriving through the steel; large distance of the impact; measuring how long the trembling lasts; slower fading after a long way

## U60-2
PROBLEM: Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.
PASS CRITERIA: Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)
FAILS IF: Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.
正确清单（供比较语气和长度）: loaded robots; empty robots dodging to the side; loaded robots going straight in the middle; lanes that arise without control
待核对清单: loaded robots; empty robots stopping in front of every loaded one; loaded robots going straight wherever they entered; gaps that arise when someone passes

## U60-3
PROBLEM: Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.
PASS CRITERIA: Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)
FAILS IF: Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.
正确清单（供比较语气和长度）: loaded robots; empty robots dodging to the side; loaded robots going straight in the middle; lanes that arise without control
待核对清单: loaded robots; empty robots stepping toward the middle; loaded robots stepping toward the middle too; crowd that thins out by itself

## U66-1
PROBLEM: Small plastic grains are to be removed from river water that contains much plant matter. Each sieve whose holes are smaller than the grains is clogged within minutes. Rinsing, brushes, changing the filter, centrifuges and chemicals are ruled out. The water flows quickly through a wide channel, and it is enough if most of it comes out clean, while a small remainder with all the grains flows on into a collecting basin. Built-in parts of any shape may be placed in the channel.
PASS CRITERIA: Required: water flows along (not head-on into) a row of slanted plates/slats with gaps larger than the grains; water turns sharply through the gaps to the clean side; grains, due to inertia, cannot follow, bounce off plates and are carried along to the end into the collecting basin; so nothing sits in the gaps and it does not clog.
FAILS IF: Sieve with holes smaller than the grains and head-on flow; rinsing, brushing, changing; centrifuge; chemicals; merely settling.
正确清单（供比较语气和长度）: slats along the channel with wide gaps; clean water leaving through the gaps; collecting basin at the end of the channel; plastic grain that cannot follow the turn
待核对清单: floating beam across the channel; clean water leaving beneath the beam; collecting basin at the end of the channel; plastic grain that is held back at the surface

## U68-2
PROBLEM: Hard dried grains must be ground to fine flour in a closed, soft rubber container, which can only be squeezed and kneaded from outside by two weak motors. Blades, rollers, millstones and any firmly installed hard parts would damage the rubber or need bearings and are not permitted. The kneading alone only pushes the grains around. Loose things may be put in, provided they can be separated from the flour easily afterward.
PASS CRITERIA: Required: put loose hard bodies (pebbles, steel or ceramic balls) together with the grains in the container; the kneading makes them rub and press against each other, crushing the grains between them; then separate them from the flour by sieving (separation may be mentioned briefly).
FAILS IF: Blades, rollers, millstones, fixed hard parts; stronger kneading only; soaking the grains so there is no flour.
正确清单（供比较语气和长度）: lack of blades and millstones; rubber container kneaded from outside; loose hard balls among the grains; result of kneading without hard bodies
待核对清单: lack of blades and millstones; rubber container kneaded from outside; smaller portions of grain at a time; longer kneading of each portion

## U69-2
PROBLEM: A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.
PASS CRITERIA: Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.
FAILS IF: Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.
正确清单（供比较语气和长度）: gel layer under the foot; resting areas that hold the robot on the wall; flat foot of the robot; fast movement of a narrow strip that liquefies the gel
待核对清单: gel layer under the foot; resting areas that hold the robot on the wall; flat foot of the robot; very slow movement of a narrow strip that leaves the gel firm

## U71-1
PROBLEM: Thick sauce sticks to the inside of glass jars, and a tenth of it is thrown away. The glass can be structured with any fine roughness, and harmless edible liquids may be used. A smooth, water-repellent coating does not help, since the sauce contains fat as well as water and sticks to it. Scraping, shaking, heating, and squeezing are ruled out. If the glass is wetted with a little oil, it runs down to the bottom in a short time, and the sauce sticks again.
PASS CRITERIA: Required: make the inside of the glass finely rough/porous and fill this texture with a harmless edible liquid; the texture holds the liquid in place, so the sauce lies on a film of liquid instead of glass and slides off. The liquid must be one that stays in the texture; naming an edible oil is enough. It is optional to state that the liquid wets the glass better than the sauce does and does not mix with it. An answer that chooses a liquid which the sauce would clearly dissolve or wash away (e.g. plain water or sugar syrup) does not pass.
FAILS IF: Only smooth coating, only oil on smooth glass; heating, shaking, scraping; roughness alone with air pockets given as the solution against fatty sauce without liquid.
正确清单（供比较语气和长度）: sauce; finely rough inner side of the glass; edible liquid held by the texture; sauce sliding on the liquid film rather than on the glass
待核对清单: sauce; finely rough inner side of the glass; dry water-repellent powder held by the texture; sauce sliding on the powder rather than on the glass

## U76-2
PROBLEM: Fifty robots have each a battery case of a certain size, and every robot has grown, so that almost all of them need a case one size larger than their own. A single new case, the largest size, has been delivered. At present, the robots fight for it, one gets it, and the others leave empty-handed. The robots cannot build or alter cases. They can see each other's sizes and wait, and no one can do without a case for more than a few seconds.
PASS CRITERIA: Required: the robots line up by size; the largest (fitting) takes the new case and leaves its old one; the next smaller takes that immediately, and so on down the line; so one new case gives a larger case to many, and the smallest old case remains over.
FAILS IF: Fighting or lottery for the one case; building or altering; everyone removing the case at once and waiting long; smallest first.
正确清单（供比较语气和长度）: robots ordered by size; smallest old case left over at the end; each robot moving into the case just left by the larger one; newly delivered largest case
待核对清单: robots ordered by size, smallest first; smallest old case left over at the end; first robot moving into the new case whatever its size; newly delivered largest case

## U77-1
PROBLEM: A gate weighing five tons hangs on a long chain and must be made to swing so far that it strikes a buffer three meters away. The only drive available is a small motor that can push only with the force of one hand, but can follow the gate as it moves. If it pushes steadily, the gate moves by a finger's breadth and remains there. Gears, pulley blocks, a stronger motor and additional weights are ruled out. There is plenty of time.
PASS CRITERIA: Required: push gently again and again in the rhythm of the gate's own swinging (its natural frequency), each time in the direction in which it is just moving; the small pushes add up until the swing is large enough.
FAILS IF: Steady pushing; stronger motor, gears, weights; pushing at any rate or as fast as possible with no relation to the swing; pushing against the movement.
正确清单（供比较语气和长度）: small push in the direction of the movement at each swing; finding the natural rhythm of swinging; hanging gate; weak motor
待核对清单: small push given once every few minutes; waiting for the gate to hang still; hanging gate; weak motor
