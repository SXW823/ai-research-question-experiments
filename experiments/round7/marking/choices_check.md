# 核对错误清单（80 题，每题三份）
每份清单的四个部件合起来当作一个方案，按 PASS CRITERIA、FAILS IF 和题目限制判断。逐份读过再判，不用脚本判断。
写 choices_check.json：{"U01":[{"fails":true,"note":""},{...},{...}],...}，80 题齐全。fails=false 表示照它做其实可能达标，或者它和正确做法只是换了说法；这时请在 note 里说明，并在 "fix" 里给一份替换清单（四个部件，确实不达标、长度和语气相近）。另外，某份一眼就能排除（荒唐或明写了禁止的东西）时，也写进 note 并给 fix。

## U01
PROBLEM: Sixty gliding drones search a huge steppe for injured animals. Each drone can recognize an animal only within one kilometer, but it can see another drone, and whether that drone is circling down, from six kilometers away. Radio, maps and a control center are not available. Because the drones are spread widely, a found animal is at present visited only by its finder, although about ten drones with supplies are needed at each animal.
PASS CRITERIA: Required: each drone watches the neighboring drones it can see; when a neighbor circles down, it flies toward that place; its own changed flight or descent is in turn seen by drones farther away, so the news spreads from drone to drone without radio. Optional: a rule that limits the number to about ten.
FAILS IF: Radio, central control or maps; only drones that see the animal themselves react; all drones permanently fly close together.
清单1: drone; injured animal; wider spacing of drones over the steppe; drones that each search their own strip without overlap
清单2: drone; injured animal; finder circling lower until the animal is certain; drones that keep their course until they recognize an animal
清单3: drone; injured animal; close formation that crosses the steppe together; drones that all land where one of them finds something

## U02
PROBLEM: Two hundred small cheese makers sell their wheels through one market. A forger copies the common quality stamp perfectly and slips false wheels among the genuine ones. Each cheese maker checks his own shelf every evening by eye, without instruments, databases or codes that must be looked up. The forger can study many wheels at the market, but he produces only one or a few stamps and does not know in advance on whose shelf his wheel will land.
PASS CRITERIA: Required: every cheese maker uses his own distinct mark or pattern, clearly different from the other makers' marks; all his own wheels carry it consistently; he compares wheels with his own pattern and removes those that differ. The forger therefore cannot match all makers with one or a few stamps.
FAILS IF: A better common stamp for all; electronic codes or databases; a pattern that differs from wheel to wheel of the same maker with no way of knowing it.
清单1: forger; finer common stamp for all makers; removing wheels whose common stamp looks blurred or uneven; cheese maker
清单2: forger; a new pattern invented for every single wheel; removing wheels whose pattern looks unfamiliar to the maker; cheese maker
清单3: forger; the market's shared seasonal mark; removing wheels that do not carry this season's mark; cheese maker

## U03
PROBLEM: A robot must pick up very different objects one after another: a screw, a cup, a light bulb, a key. It has no fingers, and fingers, magnets, glue and suction directly on the object are ruled out, since many objects are porous or rough. There is no camera that recognizes the shape. The robot can press a single soft tool onto the object, and one small air pump is available for this tool.
PASS CRITERIA: Required: a soft airtight bag filled with loose grains is pressed on the object so that it molds around it; the pump removes air from the bag; the grains lock and the bag becomes stiff, holding the object. Optional: letting air back in releases it.
FAILS IF: Fingers, magnets, glue; suction applied to the object itself; a bag that is only inflated and does not become stiff around the object.
清单1: swollen tool that presses on the object; thin stretchy skin around the tool; air pumped into the bag; soft airtight bag
清单2: soft tool that rests on the object; loose grains inside the tool; air blown through the grains to loosen them; soft airtight bag
清单3: tool that flows around the object; thin oil inside the tool; air pumped out above the oil; soft airtight bag

## U04
PROBLEM: A village on a dry coast has almost no rain, and the ground water is salty. On most mornings, however, thick fog drifts slowly over the hills behind the village with a light wind. The village needs several hundred liters of drinking water a day. Electricity, cooling machines and chemicals are not available, and there are no streams. Simple building material such as poles, cloth, netting and gutters can be bought.
PASS CRITERIA: Required: put up many fine obstacles such as nets or mesh in the drifting fog, across the wind; tiny fog droplets are caught on the threads, merge and run down by gravity; gutters or a basin collect the water.
FAILS IF: Cooling machines, desalination, chemicals, rain collection only; a closed wall or closed sheet as the only collecting surface with no fine structure the fog passes through or around.
清单1: closed wall of smooth boards; water running down the boards; gutter and tank; fog turned aside by the wall
清单2: wide cloth roof laid flat; raindrops gathering and flowing down; gutter and tank; rain carried by the wind
清单3: well with a sand filter; salty water seeping and flowing through; gutter and tank; fog moved by the wind

## U05
PROBLEM: A thin trickle of water, about one liter a minute, flows steadily into a tank beside an animal stable. The gutter in the stable gets clean only when 100 liters rush through it at once. This should happen again and again, by itself, day and night. Electricity, motors, valves, floats, tipping parts and people are ruled out. Only the shape of the tank and rigid pipes may be chosen.
PASS CRITERIA: Required: a siphon, that is, an outlet pipe starting near the bottom of the tank, rising to a bend at the desired full level and then descending to below the tank's bottom or outlet; when the water passes the bend the siphon starts and empties the tank in a rush; when air enters it stops, and slow filling begins again.
FAILS IF: Valves, floats, tipping buckets, electricity; a simple overflow, which passes only a trickle; a hole in the bottom that drains continuously.
清单1: steady trickle; overflow pipe at the full level of the tank; water spilling over into the gutter; tank
清单2: steady trickle; wide hole in the bottom of the tank; water falling straight into the gutter; tank
清单3: steady trickle; outlet pipe narrowing toward the gutter to gain speed; fast thin jet along the gutter; tank

## U06
PROBLEM: A round safety net, forty meters wide, hangs over a building site. When something falls into it, a guard device should at once tell in which direction, seen from the middle, the object lies. Cameras, radar and lights are not possible because of dust. Only one box with electronics may be mounted, exactly in the middle of the net; no sensors may be placed anywhere else. The way the net is knotted may be changed.
PASS CRITERIA: Required: taut radial lines run from the edge or all parts of the net to the center; the box measures vibration or tension separately on each radial line, where it ends at the center; the line or neighboring lines with the strongest (or first) signal indicate the direction. Optional: slack cross connections.
FAILS IF: Sensors distributed in the net, cameras, radar; one single sensor for the whole net without separate signals from different lines.
清单1: strength of the total signal; reporting the direction of the object; one sensitive vibration sensor at the center; taut radial lines of the net
清单2: ring with the strongest signal; reporting the direction of the object; separate vibration sensors at the center; taut concentric rings of the net without spokes
清单3: time until the trembling fades; reporting the direction of the object; one weight sensor under the center; loose evenly knotted meshes of the net

## U07
PROBLEM: A rescue capsule must be able to heat itself strongly within two seconds, once, at any moment in the next ten years. Batteries lose their charge in that time, and flames are forbidden. A mixture of chemicals that gives off enough heat exists, but once it is mixed it reacts immediately and cannot be stored. An occupant can do nothing more than press a mechanical button.
PASS CRITERIA: Required: store the reacting substances separately, each stable on its own, divided by a barrier or closed valve; pressing the button mechanically opens or breaks the barrier; they mix and react with heat at once.
FAILS IF: Storing the finished mixture; batteries, flames; slow reaction without separation of the components.
清单1: slow reaction that releases heat for years; insulation around the container; press on the button; one container with the finished mixture
清单2: mixture that releases heat at once; thick lid on the container; press on the button; one sealed container with ready-mixed substances
清单3: mixing that releases heat gradually; fine-pored wall between the containers; press on the button; two neighboring containers with slowly seeping substances

## U08
PROBLEM: In a cave, a block of rock weighing twenty tons must be split along a straight line. Explosives, hydraulic presses, fire and heavy hammering are forbidden, since vibration could bring down the ceiling. A row of holes, each as wide as a thumb and as deep as an arm, may be drilled gently. Water, wood, and ordinary building materials are available, and the work may take several days.
PASS CRITERIA: Required: fill the row of holes along the line tightly with a material that swells slowly (dry wood that is wetted, expanding mortar, or similar; freezing water if cold is available); its expansion presses on the walls of all holes together and cracks the rock along the row, without blows.
FAILS IF: Explosives, hydraulic presses, hammering, fire; only drilling or sawing through the whole block; filling that does not expand or is loose.
清单1: line of drilled holes along which the block is to part; waiting several days for hardening; tightly fitted mortar that shrinks as it dries; pull on the hole walls that splits the block
清单2: line of drilled holes along which the block is to part; pouring water into the open holes; loosely filled gravel that drains well; wet hole walls that weaken until the block parts
清单3: line of drilled holes along which the block is to part; loading the top with stacked stones; tightly fitted sand that cannot move; weight on the upper surface that splits the block

## U09
PROBLEM: A delicate enzyme for a medical test loses its shape within hours when it is warm and moves freely in water. The test must be kept in tropical villages for a year without refrigerators, ice or electricity. If the enzyme is simply dried, it collapses and clumps together and is useless after wetting. Harmless substances may be added to the solution before the test is packed, and it may be dissolved in clean water before use.
PASS CRITERIA: Required: add a protective sugar or similar glass-forming substance (such as trehalose) to the enzyme and dry it gently, so that the substance forms a solid glass around the molecules, which holds their shape and prevents movement and clumping; before use, water dissolves the glass and the enzyme works again. Naming a suitable protective substance added before gentle drying is enough; the word glass is not needed. Freeze-drying or other drying with machines at the factory, before the test is packed, is allowed.
FAILS IF: Cooling or electricity during transport, storage or use in the villages; drying with no protective substance; keeping it in liquid solution only.
清单1: water that wets the powder before use; enzyme molecules; fine dry powder of pure enzyme in airtight bags; slow gentle drying of the plain solution
清单2: water that thins the solution before use; enzyme molecules; thick liquid that surrounds the molecules in small bottles; clean salt solution added before filling
清单3: water that dissolves the coating before use; enzyme molecules; dry capsule that keeps the air away from the powder; protective shell added after drying

## U10
PROBLEM: A two-legged robot travels across open country by hopping. In each landing, its motors brake the fall, and for each takeoff they must do the entire work again, so the battery is empty after a kilometer. The robot must continue to hop, at the same height and pace. Wheels and a larger battery are ruled out. The motors are already as efficient as possible, and using them as generators during landing has been tried and returns almost nothing, but the construction of the legs may be changed freely.
PASS CRITERIA: Required: put an elastic element (spring, elastic tendon) in the legs, which is loaded by the landing and gives back the energy in the next takeoff; motors only replace the losses or hold/tune the spring.
FAILS IF: Larger battery, wheels, lower hops; only better motors; only recovering energy electrically through the motors; cushioning that absorbs the energy and turns it into heat.
清单1: motor that does the whole takeoff; soft cushion in the foot; landing that presses the cushion flat; energy turned into heat at landing
清单2: motor that works as a generator; capacitor in the body; landing that charges the capacitor; return of the current at takeoff
清单3: motor that lifts lighter legs; hollow thin bones in the leg; landing that stops the body gently; less work for the motor at takeoff

## U11
PROBLEM: A long space probe floats without any spin and must turn around its long axis by 180 degrees so that its antenna faces the Earth. The gas for its nozzles is used up, it has no flywheels, and there is nothing to push off from. It consists of a front half and a rear half, connected by a joint that can bend and twist, but by no more than 90 degrees to either side. At the end both halves must have turned by 180 degrees, and the joint must be straight and untwisted. Each half can also extend its solar panels or fold them against the body.
PASS CRITERIA: Required: twist the halves against each other while one half has its panels folded (easy to turn) and the other extended (hard to turn), so the folded one turns further; then exchange folded and extended and untwist, so the other half follows; net rotation remains although total spin stays zero. Repetition if necessary. (A correct alternative with bent halves both rolling about their own axes also passes.)
FAILS IF: Gas nozzles, flywheels, pushing off; twisting back and forth without changing the panels or shape, which gives no net turn; twisting the joint beyond its limit or leaving it twisted at the end.
清单1: panels folded on both halves so that both turn easily; solar panels of the two halves; second step in which the joint twists back; joint twisting fast in the first step
清单2: panels extended so that both halves turn slowly; solar panels of the two halves; second step in which the twist is repeated the same way; joint twisted step by step to 180 degrees
清单3: panels folded so that this half turns easily; solar panels of the two halves; second step in which the joint untwists with the panels unchanged; panels extended so that this half hardly turns

## U12
PROBLEM: A climbing robot is to walk up smooth glass facades. Each foot must hold firmly for as long as the robot hangs from it, and a moment later come off with almost no force, ten thousand times in a row, without residue. Suction cups, magnets, glue, and claws are ruled out. A dry material that is covered with millions of soft, slanted microscopic hairs and clings to glass on close contact is available. So far, the feet either slip off or cannot be pulled away.
PASS CRITERIA: Required: set the foot down and load it by pulling along the surface (downward/in the direction in which the hairs lie), which brings the hairs into contact and makes them hold; release it by peeling from one edge or changing the angle/direction so that hairs detach row by row with little force.
FAILS IF: Suction, glue, magnets, claws; pulling the whole foot straight off at once; no difference between holding and releasing motion.
清单1: foot pad with slanted hairs; lifting the whole pad straight off the glass; pulling the pad along the glass so that it holds; detaching with one short strong jerk
清单2: foot pad with slanted hairs; sliding the pad further in the same direction; pulling the pad along the glass so that it holds; detaching with a slow even pull
清单3: foot pad with slanted hairs; lifting the pad by its middle; pressing the pad hard against the glass so that it holds; detaching with evenly spread force

## U13
PROBLEM: A thin anchor, as long as an arm, is to dig itself upright into firm, water-covered sand on the sea floor. Its motor is weak: pushing the anchor in with steady force gets it only a hand's breadth deep, since the sand packs tightly around it and grips it. Drilling heads, water jets, pumps and hammering from above are ruled out. The anchor's housing may consist of two halves that the motor can move slightly apart and together.
PASS CRITERIA: Required: contract the housing quickly, so that the surrounding sand no longer grips it (because the sand loosens to a fluid-like mixture with inflowing water, or because a short-lived gap or loose zone arises beside the housing); move downward during or directly after the contraction, before the sand packs tightly again; then expand and repeat the cycle. Mentioning water or fluid sand is not required.
FAILS IF: Steady stronger pushing; drill, jets, pump, hammer; opening and closing slowly so that the sand packs again before the anchor moves; only expanding for hold, with no reduction of the grip of the sand while moving down.
清单1: two-part housing; slow contraction of the housing; sand settling firmly around it again; moving deeper after a long pause
清单2: two-part housing; wide expansion of the housing; sand gripped firmly on all sides; moving deeper while the housing stays spread
清单3: two-part housing; smooth polish of the housing; sand sliding along the even walls; moving deeper with steady gentle pressure

## U14
PROBLEM: A lander weighing only as much as a cat stands on a tiny asteroid with almost no gravity. It is to drive a sampling needle one meter deep into firm but crumbly ground. If it presses the needle down, the lander lifts off instead. A rotating drill would make it spin. Anchors, harpoons, and rocket thrust are not possible. The needle may consist of several long parts lying next to each other.
PASS CRITERIA: Required: divide the needle lengthwise into two or more parts with backward-pointing teeth or barbs that slide against each other; one part is pulled and grips the ground, which gives the reaction force to push the other one deeper; alternate. So hardly any net push on the lander is needed.
FAILS IF: Pressing the lander down, weight, anchors, thrusters, rotating single drill; hammering without explaining the recoil; halves moving without grip.
清单1: needle parts lying side by side; smooth sides that glide past the ground easily; low friction that replaces weight; alternate advance of the parts
清单2: needle parts lying side by side; barbs that point forward to cut the ground; joint push that comes from the lander; simultaneous advance of the parts
清单3: needle parts nested inside each other; small hammer that strikes the needle quickly; repeated blows that replace weight; stepwise advance of the parts

## U15
PROBLEM: An instrument box in the desert contains electronics that constantly give off heat. On hot afternoons it must get rid of a lot of heat, but on icy nights it must lose as little as possible. The box is well insulated, and a liquid circulates through the electronics by means of a small pump that must always run. Fans, heaters, refrigerating machines and movable covers are not allowed. Pipes, simple mechanical fittings and sheet metal of any size are available.
PASS CRITERIA: Required: mount the bare metal sheet outside the insulation as a radiator; a thermostat valve or any other automatic temperature-controlled valve or flow control sends the liquid through it when it is hot and bypasses it or throttles flow when it is cold, so that it loses little heat.
FAILS IF: Fans, heaters, refrigeration, covers; radiator with permanently constant flow; merely more or less insulation.
清单1: bare metal sheet outside the insulation; constant flow through the sheet day and night; wide pipe letting liquid into the sheet; circulating liquid
清单2: bare metal sheet inside the insulation; extra insulation around the pipes; thermostat valve slowing the liquid in the heat; circulating liquid
清单3: thicker insulation around the whole box; storing the day's heat in the liquid; large tank letting liquid mix and settle; circulating liquid

## U16
PROBLEM: A flat muddy coast loses several meters of land every year. The tide brings plenty of fine mud with the water twice a day, but the waves keep it in motion and carry it off again. A massive sea wall was tried: waves bounced off it and washed away the ground in front even faster. Dredging, pumps and further solid walls are ruled out. Cheap natural materials and many helpers are available.
PASS CRITERIA: Required: place permeable obstacles such as rows of stakes, brushwood fences or planted mangroves/reeds in the shallow water; water and mud pass through but waves and current are weakened; in the calm water behind or between, mud settles and stays, so that the ground gradually rises.
FAILS IF: Solid wall, dredging, pumping; obstacles that keep the muddy water out completely; only covering the ground with stones without letting mud settle.
清单1: mud kept outside by the barrier; stopping of the waves by blocking the water; firm edge of the land; closely packed rows of clay-filled bundles
清单2: cover of the mud against the pull of the waves; breaking of the waves on rough ground; lasting protection of the land; thick layer of stones and shells
清单3: deposit of sand brought by the helpers in baskets; raising of the beach above the waves; gradual growth of the land; yearly layers of loose sand or soil

## U17
PROBLEM: A camera is fixed to the ceiling of a windowless round hall that turns very slowly, about once a day, around a vertical axis. Through a round opening it looks straight down at a floor far below with thousands of light specks, which do not turn. Nobody knows which point in the image lies on the axis of rotation. The camera has no compass, no gyroscope and no map of the specks, and the specks all look alike. It can store images and has a whole night of time.
PASS CRITERIA: Required: take pictures over a longer time and compare them (or a long exposure); specks appear to move along circular arcs; the point that stays still, or the common center of all arcs, is the axis of rotation.
FAILS IF: Compass, gyroscope, known map; a single picture; taking the image center or the brightest speck.
清单1: point in the middle of the image; even spacing of the specks around it; one very sharp picture of the floor; light specks
清单2: brightest point in the image; pattern formed by the specks around it; pictures taken with different brightness settings; light specks
清单3: point where the specks lie densest; number of the specks in each part; pictures added up to count faint specks; light specks

## U18
PROBLEM: A factory needs a spray nozzle for a new thick liquid. The shape is described by thirty numbers, and nobody understands how they influence the spray. Calculation is impossible. However, a machine can print a hundred nozzles a day and automatically measure how well each one sprays. Trying all combinations would take longer than the age of the Earth. Among the first hundred random shapes, a few spray slightly better than the rest.
PASS CRITERIA: Required: test many shapes; choose the best few; make many new shapes from them with small changes (random or systematic); test again and choose; repeat for many rounds. Combining good shapes is optional. A statistical or learning model fitted to the measured results also passes if it is used to choose the next batch, the batch is printed and measured, and this is repeated for many rounds.
FAILS IF: Complete search; calculating the spray from theory without printing and measuring; choosing the best of the first hundred and stopping; new completely random shapes every day with no use of the good ones.
清单1: nozzle shape; best measured spray; a hundred new random nozzles every day; fresh random choice of the thirty numbers
清单2: nozzle shape; best measured spray; many printed copies of the first winner; unchanged use of its thirty numbers
清单3: nozzle shape; best calculated spray; one printed nozzle for the final check; theoretical formula for the thirty numbers

## U19
PROBLEM: Workers in a tunnel rely on a gas detector that sounds a siren when gas appears. Last month the detector was broken for a week, and nobody noticed, for a broken detector is just as silent as a working one in clean air. The workers can hear the device but not see it, and they have no time to check it. Radio and a second detector are not available. Loudspeaker and electronics of the device may be changed.
PASS CRITERIA: Required: the device gives a soft regular sound as long as it is working (tied to actual working order) and the air is clean; if the sound stops, the workers know that there is no protection and react/leave. Stating that the sound is made only while the detector works, or that it stops when the detector fails, is enough; how the circuit does this is optional. The siren for gas stays clearly different or the stop itself is the alarm.
FAILS IF: Only a louder siren; a second detector; checks by people; a sign that is only visible; a sound only when a fault is detected by the broken device itself.
清单1: gas detector; much louder siren when gas appears; failure of the detector; workers hearing the siren from far away
清单2: gas detector; warning sound when the device finds its own fault; failure of the detector; workers hearing the warning and leaving
清单3: gas detector; quiet regular sound from a separate battery clock; failure of the detector; workers hearing the sound and feeling safe

## U20
PROBLEM: Thousands of tiny controllers in buildings are attacked again and again by harmful programs sent over the network. Each controller has very little memory, too little to store complete harmful programs, and no connection to a security company. Sometimes a controller survives an attack and knows afterward which program did it. The same program usually returns months later, and then it should be stopped immediately, also in new controllers copied from the old one.
PASS CRITERIA: Required: after a survived attack store a short identifying feature of the harmful program (a characteristic piece, or a short fingerprint such as a hash), not the whole program, in a list; compare incoming programs with the stored entries; block when one matches; the list is copied to new controllers.
FAILS IF: Storing complete programs; external security service; merely general behavior monitoring without memory of earlier attackers; list lost when copying.
清单1: full copy of the program; harmful program; archive passed on to new controllers; blocking a program that equals a stored copy
清单2: usual network load of the controller; harmful program; normal values passed on to new controllers; blocking a program that causes unusual load
清单3: small characteristic piece of the program; harmful program; list kept only in the attacked controller; blocking a program that contains a stored piece

## U21
PROBLEM: Three hundred robots work in a harbor among robots of other firms and should let only members of their own group into the depot. A fixed password was stolen within days. There is no central computer, no internet, and no fixed secret can be kept for long. The robots of the group meet each other in pairs dozens of times a day and can then exchange a few numbers at close range. Strangers meet them only rarely.
PASS CRITERIA: Required: each robot carries a code/set of numbers; at meetings, members exchange and mix or average them, so that all have nearly the same code; the code changes gradually (drift/small random changes) and stays common through constant mixing; at the depot, it is compared, and only a sufficiently similar code is admitted. Handing on a regularly renewed code from robot to robot at meetings, only to robots that show the current or a recent code, also counts as exchange and mixing. Excluding robots with an outdated code is a consequence, optional.
FAILS IF: Fixed password; central server; individual lists of all members only; code that changes separately in each robot without mixing or handing on; a new code that has to come from a central place.
清单1: code that changes slowly in each robot by itself; own code of every robot; showing of the numbers at meetings; refusing robots whose code differs too much
清单2: code that stays the same for all members; common code of the group; comparing of the numbers at meetings; refusing robots whose code is different
清单3: list that names all members; personal number of each robot; exchange of greetings and numbers at meetings; refusing robots whose number is not listed

## U22
PROBLEM: In an archive, robots copy old books letter by letter. A checking robot arrives a few minutes after copying. It lays the original and the copy side by side and finds places where they differ. But both look exactly alike, the same paper and ink, and are often swapped, so it does not know which of the two is wrong, and half of its corrections spoil the original. A third version does not exist. The working steps of both robots may be changed. In the end, all books in the archive, old and new, should contain the same correct text, and every copy may itself be copied later.
PASS CRITERIA: Required: at the time of checking, a visible sign shows reliably which book of the pair is the original and which is the fresh copy; the checking robot corrects the fresh copy to match the original. The sign must also work when a copy is copied later. Typical solution: finished books carry a stamp, a fresh copy has none at first, and it is stamped only after the check or with delay. Also passes: a temporary mark on the fresh copy that is removed after the check, or marks such as a date or generation number that show the order of every pair.
FAILS IF: Third version or majority vote; guessing by language or meaning; telling the books apart only by their place on the table; marking the copy so that both look the same during checking; a mark that no longer shows the order when a copy is copied.
清单1: fresh copy that is stamped right after copying; stamp on all finished books; correcting the book that differs from the other; original book
清单2: fresh copy that lies on the left; fixed places on the checking table; correcting the left book from the right one; original book
清单3: fresh copy that contains a strange word; list of usual words and spellings; correcting the stranger book from the more sensible one; original book

## U23
PROBLEM: A machine picks out one type of magnetic clip from a mixture. The right clips cling to the test plate for about ten seconds on average, the wrong ones for about three seconds. A clip counts as right if it is still clinging when a gate is tested. For technical reasons a gate must be tested at most five seconds after a clip has been put on a plate, and with one single test too many wrong ones slip through. Any number of plates and gates can be built. Stronger differences between the clips cannot be produced, cameras are ruled out, and many clips are available, so the loss of right ones does not matter.
PASS CRITERIA: Required: several waiting/testing stages one after another; at each stage clips that have let go are removed and cannot return; only those that hold through all stages are accepted; the error is reduced at each stage (multiplies), while loss of right ones is accepted. Every stage must add new waiting time: the clips still clinging are put on a plate again, the same or the next one, and tested again. Several tests within the same five seconds on one plate count as a single test.
FAILS IF: One single test, even with a longer waiting time than five seconds; cameras; changing the clips; repeated tests where dropped clips get back in.
清单1: clip; single test plate with a later gate; letting go and being removed for good; acceptance after one longer wait
清单2: clip; one test plate with several gates; several quick checks within the same five seconds; acceptance only after all checks
清单3: clip; test plate at each stage; letting go and being put back again; acceptance after any passed stage

## U24
PROBLEM: An old copying machine duplicates magnetic tapes, but for technical reasons it always loses the last two centimeters at both ends of each tape. From every copy, the next one is made; the original no longer exists. After fifty rounds of copying, a meter will be missing on each side, and at present the recordings begin right at the edge. The machine cannot be repaired, and no other machine exists. Before the first round, anything may be done with the tape.
PASS CRITERIA: Required: before the first round, attach blank or meaningless tape at both ends, at least one meter (more than total loss) each; the copying loss then eats only this buffer, and the recording stays whole. Also passes: attaching a new buffer longer than two centimeters at both ends before every round, starting before the first.
FAILS IF: Repair or other machine; backup from the original; doing nothing to the ends; buffer at only one end.
清单1: buffer longer than the total loss; blank tape attached at the beginning only; recording; two centimeters lost in each round of copying
清单2: buffer as long as one loss; blank tape attached on both sides; recording; two centimeters lost in each round of copying
清单3: protective coating over both edges; strong tape glued along the back; recording; two centimeters lost in each round of copying

## U25
PROBLEM: A pole in deep mud must report to which of eight directions it is leaning and roughly how much. The sensor has to sit in a closed housing the size of a walnut and work for decades. Gyroscopes, liquids, magnets, cameras and pendulums on joints are ruled out. Available are simple contacts or pads that react to pressure and may be fixed to the inside of the housing, and any small solid objects.
PASS CRITERIA: Required: a heavy solid object (loose ball, grains, or a block resting against the pads) is pulled by gravity toward the lowest side; pressure pads or contacts around the wall/floor in at least eight directions (or combination) register where it rests or presses most; this shows the direction. For amount: shape of floor (bowl, graded rings) or pressure distribution/strength, or number of contacts reached - some usable indication required.
FAILS IF: Gyroscope, liquid, magnet, camera, jointed pendulum; objects fastened to the housing so that their weight does not act on the pads; only one contact with no direction.
清单1: inner wall with pressure pads; balls held firmly in the middle; pad that is pressed showing the direction of the lean; balls glued to the housing
清单2: floor with one pressure pad; ball rolling away from the middle; pad that is released showing the start of the lean; loose ball in the housing
清单3: inner wall with pressure pads; air flowing to the lowest side; pad that is pressed showing the direction of the lean; dry air in the housing

## U26
PROBLEM: A long flexible robot arm hangs from a balloon and is to fasten itself to a lamp post somewhere within its reach. There is no camera and no distance sensor, and the position of the post is unknown. The only sensors are contact pads along the arm. The arm can bend toward any side at every point. Hooks, magnets and glue are ruled out, and the arm must hold on to the smooth post even in wind.
PASS CRITERIA: Required: the arm sweeps through space in circles or other systematic search movement until a pad touches the post; contact triggers bending toward the touched side; further contacts continue the bending, so that the arm winds around the post and holds. Winding or wrapping around the post is enough; the number of turns need not be stated.
FAILS IF: Camera, distance sensor, hooks, magnets, glue; grasping with no search movement; only pressing against the post.
清单1: firm hold in the wind; signal from a contact pad; arm pressing sideways against the post; sweeping search movement of the arm
清单2: firm hold in the wind; signal from a contact pad; arm curving around the post; waiting still until something touches the arm
清单3: firm hold in the wind; signal from a contact pad; arm curving away from the touched side; sweeping search movement of the arm

## U27
PROBLEM: A small underwater device is to catch single tiny shrimps that dart away within a hundredth of a second when anything approaches. The pump of the device is very weak and needs half an hour to move a spoonful of water. Nets, poison, light and fast motors are ruled out. A chamber with springy walls and a small door can be built, and the device may wait as long as it likes.
PASS CRITERIA: Required: the weak pump slowly removes water from the closed chamber, so that its springy walls are pulled in/underpressure is stored; when a shrimp touches or triggers a sensor at the door, the door opens suddenly; water rushes in and pulls the shrimp along; the door closes, and the cycle starts again (closing required, reset optional).
FAILS IF: Pump that sucks directly at the moment of capture; nets, light, poison; chasing the shrimp; door that opens without stored underpressure.
清单1: chamber with springy walls; gentle inflow that draws the shrimp along; switching on of the weak pump at contact; trigger at the door
清单2: chamber with springy walls; sudden outflow that pushes the shrimp away; slow storing of overpressure by the weak pump; trigger at the door
清单3: chamber on a slowly moving arm; wide opening that closes in on the shrimp; slow pushing of the arm by the weak pump; trigger at the door

## U28
PROBLEM: Thin measuring sticks are dropped on dry, loose soil and lie on it or stand in small cracks. In the course of weeks, each should work its way a few centimeters down into the ground. It may contain no motor, battery, or electronics, and nobody can press it in. The only thing that changes at the site is the air: the nights are damp, the days are dry. The sticks can be made of any material with any surface.
PASS CRITERIA: Required: parts that change shape (bend, spread, lengthen) as humidity changes, driven by day and night; barbs or slanted hairs which let the stick slide downward but not back; so each daily cycle pushes it a little deeper.
FAILS IF: Motor, battery, pressing from outside, weight alone; movement to and fro with no one-way grip; barbs with no source of movement.
清单1: smooth surface that allows sliding both ways; daily source of energy; measuring stick working itself deeper; parts that bend when humidity changes
清单2: barbs that allow sliding only downward; steady pull of its own weight; measuring stick working itself deeper; stiff shaft with a sharp tip
清单3: coating that stores the damp of the night; daily source of moisture; measuring stick sinking into softened soil; surface that releases water by day

## U29
PROBLEM: An inspection device is to move through a slippery, winding pipe the width of an arm. Wheels, tracks and propellers slip or get stuck, there is no current of water, and a cable cannot pull it. The device consists of a chain of five soft segments. Each segment can do only one thing: become short and thick or long and thin. When thick, it presses firmly against the wall of the pipe.
PASS CRITERIA: Required: thick segments anchor against the wall while other segments become long and thin and push forward (or short and are pulled up); the thick zone travels along the chain (opposite to the direction of travel, or an equivalent valid sequence), so that at any time at least one segment is anchored; repetition moves the device forward.
FAILS IF: Wheels, tracks, propellers, cable; all segments changing at the same time; changing thickness without anchoring order.
清单1: segment that presses against the wall of the pipe; pipe; rhythm in which all segments become thick together; segment that lengthens at the same time as the others
清单2: first segment that stays pressed against the wall of the pipe; pipe; sequence in which the others shorten and lengthen; segment that pulls on the fixed one
清单3: segments that stay thin and touch no wall of the pipe; pipe; wave in which segments lengthen one after another; segment that pushes itself off the smooth floor

## U30
PROBLEM: A small measuring device on the bottom of a clear lake burns a little fuel and needs oxygen for this for months. A tank with compressed oxygen would be used up in one day, and a hose to the surface, chemicals that release oxygen, and electric splitting of water are ruled out. The lake water contains plenty of dissolved oxygen, but the device cannot use it as long as it is dissolved. The consumption is small and steady.
PASS CRITERIA: Required: an air space (bubble or chamber) in contact with the water, directly or through a gas-permeable membrane; when the device uses up oxygen in the air space, dissolved oxygen passes from the water into it by itself (diffusion). Optional: stating that the surface must be large enough for the consumption, replacing lost nitrogen, preventing shrinking.
FAILS IF: Compressed tank, hose, chemicals, electrolysis; closed air space with impermeable walls; feeding water directly into the burner.
清单1: air chamber around the fuel burner; oxygen consumption of the device; thick airtight wall toward the water; stored oxygen slowly spreading through the chamber
清单2: water chamber around the fuel burner; oxygen consumption of the device; large opening that lets lake water in; dissolved oxygen carried to the flame with the water
清单3: air chamber around the fuel burner; oxygen consumption of the device; large heat-conducting metal boundary to the water; cool water keeping the air dense and fresh

## U31
PROBLEM: A round measuring rod, as thick as a pencil, hangs from a boat into flowing water. It is to feel tiny water movements made by fish. But when the boat moves, the rod itself begins to tremble strongly, since eddies break away from it alternately left and right in a steady beat. The direction of flow changes all the time, so quickly that a streamlined fin or cover does not work, whether it is fixed or can swivel. The rod may not be made thicker, slower travel is impossible, and the trembling should be prevented at its source, not filtered out later.
PASS CRITERIA: Required: give the rod a shape that changes regularly along its length (wavy thickness, bulges, twisted ridge or spiral strake), so that the eddies break away at different times/places along the rod and do not act together; so the regular side force and trembling is greatly reduced. Thin added ridges, wires or bulges do not count as making the rod thicker.
FAILS IF: Filter or calculation afterward; thicker or stiffer rod only; slower boat; fixed or swiveling fin or streamlined cover; smooth uniform shape.
清单1: smooth polish that is even along the rod; eddies breaking away with less friction; measuring rod; trembling uniform rod
清单2: stiff core that runs straight along the rod; eddies pushing against a harder rod; measuring rod; trembling uniform rod
清单3: heavier weight at the lower end of the rod; eddies swinging a more sluggish rod; measuring rod; trembling uniform rod

## U32
PROBLEM: A large, slowly turning fan ventilates a sleeping hall. It moves the right amount of air, but it hisses, and measurements show that the noise arises at the straight, sharp rear edges of the blades, where the streams of air from the upper and lower side meet suddenly. The number of revolutions, the size and number of blades may not be changed. Silencers, casing and electronic counter-sound are ruled out.
PASS CRITERIA: Required: change the rear (trailing) edge of the blades, making it fringed, serrated, brush-like or porous and flexible; so the air streams mix gradually rather than abruptly at one straight line, which lowers the noise.
FAILS IF: Slower speed, other size/number of blades, silencer, casing, counter-sound; change only to the front edge; sharper straight edge.
清单1: sudden meeting of the air streams in a thinner line; fan blade; present blade with a clean cut rear edge; sharper straight rear edge
清单2: calmer arrival of the air streams that makes less noise; fan blade; present blade with a clean cut rear edge; fringed or serrated front edge
清单3: smoother flow of the air streams that makes less noise; fan blade; present blade with a clean cut rear edge; polished blade surface up to the edge

## U33
PROBLEM: The rudder of a ferry works well at small angles. In tight curves, however, it must be turned so steeply that the water suddenly no longer follows its rear side: the flow breaks away along its entire length at once, and the steering force collapses. The rudder may not become larger, there is no room for a second one, and pumps, moving flaps and higher speed are ruled out. Making the front edge evenly rounder, thicker or sharper has been tried and did not help. Other changes to the front edge are allowed.
PASS CRITERIA: Required: put a row of rounded bumps, waves, teeth or notches on the front edge; between them, faster streams/vortices are formed that keep the flow attached to the rear side at steeper angles; so the breakaway occurs later and not everywhere at once.
FAILS IF: Larger or second rudder, pumps, flaps, higher speed; bumps on the rear edge only; roughening without effect on flow; a front edge that is only smoother, rounder, thicker or sharper but still straight.
清单1: bumps on the rear edge; sudden loss of steering force at steep angles; rudder; flow that leaves the rear edge in small swirls
清单2: smoothly polished front edge; sudden loss of steering force at steep angles; rudder; flow that glides along the rear side with less friction
清单3: even wedge shape of the front edge; sudden loss of steering force at steep angles; rudder; flow that is split cleanly along the whole edge

## U34
PROBLEM: The glass cover of an instrument reflects four percent of the light at each surface, and this glare disturbs the reading. The cause is the abrupt step from air to glass. Reflection should almost disappear for all colors and many directions of view at once. An additional thin coating of a single thickness helps only with one color, and coatings of any kind, also in several layers, peel off at the place of use and are ruled out. Tinted glass, polarizing filters and tilting are ruled out. The surface of the glass itself may be worked as finely as desired.
PASS CRITERIA: Required: cover the surface with closely spaced tiny cones/bumps smaller than the wavelength of light, narrowing outward; thus the material changes gradually from air to glass; without an abrupt step there is hardly any reflection for all colors and angles. (A porous zone with gradually changing density made in the glass itself also passes.)
FAILS IF: Any added coating, with one or several layers; tint, polarizer, tilting; coarse roughening (matt glass) that only scatters the light.
清单1: glass surface; grooves much coarser than the wavelength of light; reflection scattered in many directions; dull finish instead of a mirror
清单2: glass surface; smoothness finer than the wavelength of light; weaker reflection for every color; perfectly even step from air to glass
清单3: glass surface; curved shape of the whole outer side; reflection moved away from the eye; clear bulge between air and glass

## U35
PROBLEM: A flat camera platform hangs thirty meters above a colony of shy seabirds. The birds look up, see its dark outline against the bright sky, and flee. The platform cannot hang higher or anywhere else. Painting its underside white was not enough, as the underside gets no light and still looks dark. The brightness of the sky changes with clouds and time of day. Electric power and light sensors are available on the platform.
PASS CRITERIA: Required: the underside carries lamps or a luminous surface; its brightness (and preferably color) is matched to the sky behind it; a light sensor measures the sky above and constantly adjusts it, so that the outline disappears.
FAILS IF: Only paint or mirrors; permanently constant light without matching; higher or other position; covering that itself is dark.
清单1: fixed setting for a clear noon; luminous underside of the platform; birds looking up; brightness of the sky
清单2: choice of paint by color samples; pale blue underside of the platform; birds looking up; brightness of the sky
清单3: control by a light sensor; bright lamps on top of the platform; birds looking up; brightness of the sky

## U36
PROBLEM: A thousand sensors on a mountain have one single message each to send to the valley during the next month. A faulty device near the receiver destroys messages: whenever it hears one, it blots it out, but it then needs three seconds until it can destroy the next. At present, the sensors transmit at random times, one by one, and nearly every message is lost. The receiver can receive many messages on different channels at the same time. The device cannot be removed, outshouted or fooled by dummies. All sensors have exact clocks.
PASS CRITERIA: Required: all sensors send at the same agreed moment (or in a very short time window), on different channels; the device can destroy only one or a few in this time; so nearly all messages get through. Sending in a few large groups, each at one agreed moment, also passes.
FAILS IF: Random or evenly spread times; removing, jamming or deceiving the device; stronger signal; repeating the messages one by one (each sensor has only one).
清单1: message; single message sent alone; device that needs three seconds per message; own agreed hour for each sensor
清单2: message; single message cut into pieces; device that needs three seconds per message; pieces spread evenly over the month
清单3: message; short message sent on a changing channel; device that needs three seconds per message; randomly chosen moment of sending

## U37
PROBLEM: The window of an underwater camera in a warm harbor becomes overgrown with slime, algae and barnacles within three weeks. Wipers wear out, poison and electric current are forbidden, and nobody can dive down for cleaning. The camera must see clearly for a year. The growth always begins with a thin slime on the outermost surface and holds only to that. There is room for up to a few millimeters of material in front of the window, and a small spring drive is available.
PASS CRITERIA: Required: several thin transparent layers/films (or a supply of film, or slowly dissolving/eroding layer) lie over the window; from time to time the outermost is removed together with all growth, and a clean one appears beneath; number/interval suited to a year (a rough idea is enough).
FAILS IF: Wipers, poison, electric current, divers; a single permanent layer; only non-stick coating.
清单1: algae and barnacles on the film; spring pressing the film against the glass; camera window; single thick transparent film
清单2: algae and barnacles on the coating; smoother finish that gives little hold; camera window; permanent slippery coating
清单3: algae and barnacles on the film; further clean films behind the window; camera window; fixed outer transparent film

## U38
PROBLEM: A light bridge of metal bars stands in a remote valley. How it will be used is unknown, and traffic changes over the years. It should have as little material as possible, yet be strong where it is needed. A small robot lives permanently on the bridge. It can rework the bars in any way, but only a few grams of metal a day, and it may carry simple measuring instruments for the bar on which it stands. It has no plan of the bridge, no computer model and no contact with engineers.
PASS CRITERIA: Required: the robot goes around and measures strain at each bar under real use; where strain is high, it adds material; where strain stays low, it removes material; it keeps doing this permanently, so the structure adapts to changing traffic, by local rule only. Optional: minimum thickness.
FAILS IF: Central plan, model or engineer; one-time reinforcement; the same thickness everywhere; only adding without removing.
清单1: bars of the bridge; leaving metal where strain stays low; high measured strain; applying metal
清单2: bars of the bridge; filing off metal where bars look thick; equal measured thickness; applying metal
清单3: bars of the bridge; filing off metal where strain is high; low measured strain; applying metal

## U39
PROBLEM: A mooring line holds a small raft. The line must be short and stiff in daily use, so that the raft stays in place. A few times a year a violent jerk occurs which tears any stiff line, because it cannot give way. An elastic line would absorb the jerk but lets the raft drift every day, and it throws the raft back like a slingshot. A thicker line does not fit through the eye. Ropes and cords of any sort may be used and worked in any way.
PASS CRITERIA: Required: lay part of the strong line in folds or loops, fastened together with weaker threads/stitches; these are strong enough for daily loads, so the line is short and stiff; in a jerk the weak ones break one after another before the main line, releasing length and using up energy; the main line stays whole.
FAILS IF: Thicker or simply elastic line; a single weak link that breaks and frees the raft; all extra length released with no resistance.
清单1: energy taken up by stretching during a jerk; thin rubber threads woven into the main line; springy main line; coils with extra length
清单2: force limited by one break during a jerk; thin link that breaks before the main line; strong main line; knot without extra length
清单3: length set free all at once during a jerk; loose tie that opens before the main line; strong main line; folds with extra length

## U40
PROBLEM: A thin-walled light tube, ten meters long, serves as the arm of a crane. When it is bent, it always fails in the same way: long before the material tears, the round cross-section is squashed flat at one place, and there it kinks. The arm may become at most five percent heavier. A thicker wall over the entire length would be too heavy, a filling of foam too, and the outside diameter must stay the same. The inside of the tube is accessible during construction.
PASS CRITERIA: Required: put thin cross-walls, discs or stiffening rings inside the tube at regular intervals; they keep the cross-section round and thereby prevent flattening and kinking, with little additional weight.
FAILS IF: Thicker wall everywhere, complete filling, larger diameter; only lengthwise ribs with no support of the round shape; stronger material only.
清单1: wall staying stiff when stretched; regular intervals around the tube; thin ribs lengthwise along the inside of the tube; present tube that kinks
清单2: material staying whole when bent; even strength along the tube; harder metal for the thin wall of the tube; present tube that kinks
清单3: ends staying round when bent; two places at the tube ends; thick discs closing both ends of the tube; present tube that kinks

## U41
PROBLEM: A glass pane for an observation window keeps breaking. Investigations show that glass can bear being pressed very well, but as soon as its surface is pulled apart, tiny scratches grow into cracks. When a load bends the pane, one surface is always being pulled. The pane may not become thicker, no film or plastic may be applied, and the chemical composition of the glass on the whole stays the same. The factory has furnaces and can treat the finished pane in any way.
PASS CRITERIA: Required: treat the pane so that its outer layers are permanently under compression (inside under tension): heat it and cool both surfaces quickly with air or liquid (tempering), or an equivalent such as ion exchange at the surface; a bending load must first overcome this compression before the surface is pulled apart, so scratches do not grow.
FAILS IF: Thicker pane, film, plastic; only slow cooling to remove stresses; only polishing out scratches.
清单1: inside of the pane that cools as slowly as the outside; surfaces of the pane that are free of stress; scratches spared by very slow even cooling; bending load that meets a relaxed pane before the surface is pulled apart
清单2: inside of the pane that stays as it was; surfaces of the pane that are finely polished; scratches taken away by a last smoothing; bending load that finds no crack to open when the surface is pulled apart
清单3: inside of the pane that is kept under compression; surfaces of the pane that are under tension; scratches held tight by the pulled outer layers; bending load that must overcome the stiff core before the surface is pulled apart

## U42
PROBLEM: A trader in a hot, dry region wants to keep vegetables fresh for a week. At midday it is 40 degrees, and his hut has shade and a light wind. Electricity, ice, and digging a cellar are ruled out. He has clay vessels of different sizes, sand, cloth, and a bucket of water every day, whose temperature is the same as that of the air. Simply sprinkling the vegetables with water makes them rot.
PASS CRITERIA: Required: keep the vegetables dry in an inner container; around it is a porous wet layer (wet sand between two clay pots, wet cloth, porous outer clay); water evaporates to the outside in dry air/wind, which removes heat from the inside; the layer is kept moist with the daily water.
FAILS IF: Ice, electricity, cellar; putting the vegetables in water or wetting them; sealed wet layer from which nothing can evaporate; insulation only.
清单1: inner vessel with dry vegetables; dry sand that slows the heat; delayed warming of the vessel and its contents; thick dry sand or cloth around the vessel
清单2: inner vessel with dry vegetables; glazed outer pot that keeps moisture in; cooling of the vessel and its contents; wet sand sealed tightly around the vessel
清单3: open vessel with freshly sprinkled vegetables; evaporation from the leaves; cooling of the vessel and its contents; daily water poured over the contents

## U43
PROBLEM: At a research station in a dry desert, water is to be frozen in winter. The air never gets colder than 4 degrees, even at night. The nights are clear and windless, the ground is warmer than the air. There is no electricity, no cooling machine, no chemicals and no ice from elsewhere. Trays, straw, boards and unlimited space outdoors are available. Water that stood in a deep tub in a shed merely became as cold as the air.
PASS CRITERIA: Required: shallow water in open trays with a free view of the clear night sky, so that it loses heat by radiation to the sky and becomes colder than the air; insulated from the warm ground (straw, boards) and protected from wind/warm air. At least the open sky exposure, shallow layer and insulation from the ground must be present.
FAILS IF: Waiting for cold air; covering the trays from above; deep tub; machine or salts; evaporation alone claimed with no open sky (evaporation in addition is fine).
清单1: shallow water in trays insulated from the warm ground; warmer moving air that must be kept away; heat held back by a roof of boards; cover above the trays that must fit tightly
清单2: deep water in tubs insulated from the warm ground; cold moving air that must be let in; heat given off to the cool night air; roof above the tubs that keeps off dew
清单3: shallow water in trays set directly on the bare ground; warmer moving air that must be kept away; heat passed down into the open ground; straw above the trays that keeps the cold in

## U44
PROBLEM: Seed trays in a remote mountain hut must be kept at 33 degrees for seven weeks, with a deviation of at most one or two degrees, although the weather changes. There is no electricity, no fuel, no fire, and no hot spring. Huge amounts of damp leaves and grass lie around the hut, as well as sand. A gardener is there all day, has a thermometer and a shovel, and nothing else to do.
PASS CRITERIA: Required: make a large heap of damp rotting leaves/grass, whose decay gives off heat, with the trays in or on it; check the temperature regularly; when too warm, open/remove cover or let air/heat out; when too cold, add cover (sand) or fresh material.
FAILS IF: Fire, electricity, fuel; heap without control of temperature; insulation only without source of heat.
清单1: thermometer; thick layer of sand; letting air in when it is too warm; covering better when it is too cold
清单2: thermometer; source of heat; covering the heap once at the start; leaving it closed for seven weeks
清单3: thermometer; warm midday sun; moving trays into shade when it is too warm; covering better when it is too cold

## U45
PROBLEM: An open pond, three meters deep, is to store heat from the sun and supply hot water of 70 degrees from its bottom, day and night. In a normal pond this fails: water warmed at the bottom becomes lighter, rises, and gives off its heat to the air at the surface. Covers, floating sheets, glass and walls inside the pond are ruled out. The sun must shine in freely. The water does not have to be drinkable, and cheap substances may be added.
PASS CRITERIA: Required: dissolve salt so that concentration increases with depth (strong brine at the bottom, fresh water on top, gradient between); the heavy brine stays at the bottom even when hot, so no rising; the still layers above insulate; sun heats the (dark) bottom; heat is taken from the bottom layer.
FAILS IF: Covers, glass, walls; the same salt content everywhere; pumps that mix the water; insulation of the floor alone.
清单1: mixed upper layer that takes the heat up; warm bottom brine that is stirred so it stays even; storage pond; salt content equal at every depth
清单2: still upper layer that keeps the heat in; fresh bottom water that stays clear though it is hot; storage pond; salt content decreasing with depth
清单3: dark upper layer that takes the heat in; cool bottom water that warms slowly as the day goes; storage pond; black dye spread near the surface

## U46
PROBLEM: A thin metal plate in a machine hums loudly at one fixed frequency. Heavy bolts for holding it are to be put only at places which do not move during the humming, so that they neither rattle loose nor change the vibration. Where these places are cannot be calculated, since the plate has an irregular shape. Measuring instruments, cameras, lasers and touching with the hand are not available. The plate can be laid level and made to hum at will. Ordinary household materials are at hand.
PASS CRITERIA: Required: strew fine loose grains (sand, salt, sugar) on the level plate; let it hum at its frequency; grains bounce away from moving places and collect at places that do not move (nodal lines); put the bolts there.
FAILS IF: Calculation, measuring instruments, touching; placing the bolts where the grains have disappeared; bolts at the center or edge by guess.
清单1: grains being thrown off the moving places; loose grains such as sand or salt strewn on the plate; empty areas where the bolts belong; humming plate
清单2: paste being shaken on the moving places; sticky paste such as flour and water spread on the plate; thickest spots where the bolts belong; humming plate
清单3: plate being balanced on a narrow wooden edge; single support such as a board or ruler under the plate; balance point where the bolts belong; humming plate

## U47
PROBLEM: A closed drum is filled with fine dry powder, and somewhere deep in it are ten hard lumps the size of walnuts. The lumps are about as dense as the powder. They have to be removed, but the powder may not be poured out, sieved, stirred, or made wet, since it is sensitive. The lid at the top can be opened, though only the uppermost layer can be reached. The drum may be moved from outside in any manner.
PASS CRITERIA: Required: shake/vibrate the drum up and down (repeated jolts); fine powder trickles into gaps beneath the large lumps, so they rise step by step to the top; there they are picked out through the lid.
FAILS IF: Pouring out, sieving, stirring, wetting; claiming the lumps sink; turning it upside down only once with no shaking.
清单1: lumps sinking to one place at the bottom; steady tilting of the drum; large lumps; fine powder
清单2: lumps falling to the reachable upper layer; single turning over of the drum; large lumps; fine powder
清单3: lumps flung to the outer drum wall; steady spinning of the drum; large lumps; fine powder

## U48
PROBLEM: A drop of water contains several hundred thousand tiny glass particles, each far too small to be seen, spread evenly. For a test, as many of them as possible are to be collected in a narrow line, where they lie so close together that they can be seen. Centrifuges, filters, magnets, electric fields and microscopes are ruled out. The drop may be placed on any surface, and there is an hour of time. Particles are not sticky and do not sink noticeably in a few minutes.
PASS CRITERIA: Required: put the drop on a clean flat surface on which its edge sticks/stays fixed (wettable, not water-repellent) and let it dry; evaporation at the edge draws liquid outward, carrying particles to the edge, where they collect in a narrow ring/line.
FAILS IF: Centrifuge, filter, magnets, field; water-repellent surface on which the edge draws back given as the way to form a ring; just letting the particles sink. (A surface where the drop shrinks to one point passes only if it plausibly yields a narrow, dense visible deposit; a line is preferred but not demanded.)
清单1: narrow visible line of collected particles; glass particles; sliding edge of the drop on a water-repellent surface; current caused by faster drying at the edge
清单2: thin even layer of settled particles; glass particles; still drop resting under a closed lid; slow sinking caused by the weight of the grains
清单3: narrow visible line of collected particles; glass particles; flat drop pressed thin between two surfaces; slow spreading caused by the pressure from above

## U49
PROBLEM: Meadows behind a dike collect rain water every winter. They lie higher than the sea at low tide, but lower than the sea at high tide. A simple open pipe through the dike lets sea water in twice a day. Pumps, electricity, windmills, and people who open and close something are ruled out. The solution should also work at night and during storms, for decades, with as little as possible that can wear out.
PASS CRITERIA: Required: put a flap/one-way valve on the pipe through the dike (sea side) that opens by the pressure of water from inside at low tide and is pushed shut by the higher sea water at high tide; no drive needed.
FAILS IF: Pumps, electricity, people; open pipe; gate opened by a motor or time switch; flap that opens in the wrong direction.
清单1: pipe through the dike; high tide pressing the flap open; hinged flap opening toward the land; rain water flowing out at low tide
清单2: pipe through the dike; high tide slowed by the narrow opening; narrow grating on the sea side; rain water flowing out at low tide
清单3: pipe through the dike; high tide standing above the pipe; long bend pointing down on the sea side; rain water flowing out at low tide

## U50
PROBLEM: A stream with plenty of water falls two meters on its way past a farm. The farm lies twenty meters above the stream and needs a small part of that water. Electricity, fuel, animals, water wheels and people at work are ruled out. Pipes, simple valves which open or close by the flow of water, and a sturdy closed vessel are available. A pipe laid directly from the stream to the farm naturally stays empty.
PASS CRITERIA: Required: let water run fast down a sloping pipe; a valve closes suddenly (by the flow itself), the moving water produces a short pressure surge; the surge pushes a small part through a one-way valve into the vessel/riser pipe up to the farm; then the first valve opens again and the cycle repeats; the greater part of the water flows away.
FAILS IF: Pump with motor, water wheel, people; siphon or pipe claimed to lift water above the source without a surge; one-time surge with no one-way valve or repetition.
清单1: whole stream of water led through a narrowing pipe to the farm; steady pressure; fast flow in the sloping drive pipe; nozzle that speeds up the flow
清单2: small part of the water driven through an open pipe to the farm; pressure surge; fast flow in the sloping drive pipe; valve that closes once and stays shut
清单3: small part of the water drawn through a siphon pipe to the farm; steady suction; slow flow in the airtight rising pipe; valve that keeps the pipe filled

## U51
PROBLEM: Two sirens on two ships should have exactly the same pitch. They sound at about 440 vibrations per second, and the difference must be less than one vibration in five seconds. An assistant with ordinary hearing stands between them and can turn a screw on one of the sirens, which changes its pitch slightly. There are no measuring instruments, no computer, no tuning device, only a wristwatch. If the sirens sound one after the other, nobody can hear such a small difference.
PASS CRITERIA: Required: sound both sirens at the same time; the listener hears the loudness swelling and fading (beats), whose rate is equal to the difference in frequency; turn the screw until the swelling becomes slower and there are more than five seconds between beats, or it disappears.
FAILS IF: Comparison one after the other; measuring instruments; judging the pitch by feeling; beats interpreted wrongly (faster means closer).
清单1: less than one second between two swells; swelling and fading of the common tone; both sirens sounding at the same time; swells getting faster
清单2: five seconds of silence between two tones; remembering and comparing the single tones; both sirens sounding one after the other; pitches getting closer
清单3: equal distance of both ships from the listener; equal loudness of the two tones; both sirens sounding at the same time; pitches getting closer

## U52
PROBLEM: A crack in the wall of an old church widens by perhaps a tenth of a millimeter in a year. The sacristan should be able to see this with the naked eye from three meters away. Electronics, lenses, levers, gears, liquids, and brittle glass strips are ruled out, as nothing may wear out or need maintenance. Two transparent plates may be fixed, one to the left side and one to the right side of the crack, so that they overlap. Anything can be printed on them, as fine as you like.
PASS CRITERIA: Required: print fine regular line patterns on both plates, so that a tiny shift of one plate causes a large change visible from afar. This passes in either of two forms: (a) the patterns have slightly different spacing or are at a slight angle, so that overlapping they make broad dark bands which move a much greater distance than the plate; or (b) the patterns are the same, and the answer says that the whole overlapping area changes clearly between light and dark when the lines shift against each other. An answer that only says that a moire pattern will show the movement, with neither (a) nor (b), does not pass. A scale or mark for reading is optional.
FAILS IF: Electronics, lens, lever; a normal ruler or two single marks only; a vernier that must be read at close range.
清单1: tiny movement of the crack; two plates with one fine mark each; small gap produced by shifting the marks; slow visible parting of the marks
清单2: tiny movement of the crack; two plates with finely numbered scales; exact reading produced by comparing the scales; small readable step of the numbers
清单3: tiny movement of the crack; two plates with large bright colors; mixed color produced by overlapping the areas; slightly wider strip of mixed color

## U53
PROBLEM: During an eclipse, a school class wants to see the shape of the partly covered sun, and all thirty pupils at the same time. Looking at the sun is forbidden, even through filters. Lenses, mirrors, telescopes, cameras and electric devices are not available. The class has cardboard, needles, scissors, white paper and a dark room with a window on the sunny side.
PASS CRITERIA: Required: make a small hole in cardboard (or cover the window with a small opening); sunlight passing through the hole falls on white paper/wall at some distance in shade or the dark room; an image of the sun's (sickle) shape appears, visible to everybody. Larger distance makes a larger picture (optional).
FAILS IF: Looking at the sun, also through the hole; lenses, mirrors, filters, cameras; a large opening that only gives a bright patch of its own shape.
清单1: images of the covered sun; white paper at some distance; shape of the opening not mattering as long as it is wide; large round opening in the cardboard
清单2: images of the covered sun; white paper directly behind the hole; shape of the hole being cut like a sickle beforehand; large sickle hole in the cardboard
清单3: images of the covered sun; thin white paper held before the window; brightness of the paper not mattering as long as it is even; sheet of paper over the whole window

## U54
PROBLEM: A robot sits on a rock and has a single simple camera. It must decide which of several branches in front of it is nearest and whether it can be reached with its arm of known length. All branches look equally thick in the image, and their true size is unknown. A second camera, sonar, laser, and focusing are not available. The robot can move its body a few centimeters, very accurately, and nothing in the scene is moving.
PASS CRITERIA: Required: move the camera sideways a known distance; compare the images; near branches shift more in the image than far ones; from shift and own movement calculate distance and compare it with the arm's length.
FAILS IF: Second camera, sonar, laser, focus; judging by apparent size or brightness in a single picture; only turning the camera on the spot without displacement. (Moving a known distance toward the branches and calculating the distance from how much each one grows in the image passes.)
清单1: large shift in the image of a near branch; turning of the camera on the spot by a known angle; reaching with the arm when the calculated distance is short enough; small shift of a far branch
清单2: large thickness in the image of a near branch; single sharp picture from the camera at rest; reaching with the arm when the thickest branch has been found; small thickness of a far branch
清单3: great brightness in the image of a near branch; several pictures from the camera at the same place; reaching with the arm when the measured brightness is high enough; weak brightness of a far branch

## U55
PROBLEM: A camera is firmly mounted in a wall and must estimate the distance to a small insect in front of it. Neither the camera nor its lens may move, and the insect may sit completely still. The size of the insect is unknown. A second viewpoint, sonar, laser, and special lighting patterns are ruled out. However, the camera may contain several transparent light-sensitive layers one behind the other instead of a single one. The lens gives a sharp image of an object at a given distance only at one depth.
PASS CRITERIA: Required: use two or more layers at different depths behind the lens; compare how sharp/blurred the same insect is in the layers (or in one known layer relative to the sharp one); the amount of blur or the layer with the sharpest picture shows the distance (after calibration).
FAILS IF: Moving camera or lens, second viewpoint, sonar, laser; estimate by size; several layers used only for color or brightness.
清单1: light-sensitive layers one behind the other; color of light that depends on the depth; layer on which only the red light is caught; estimated distance to the insect
清单2: light-sensitive layers one behind the other; size of image that depends on the distance; layer on which the image covers the most points; estimated distance to the insect
清单3: light-sensitive layers one behind the other; amount of light that depends on the distance; layer on which the image is weakest and darkest; estimated distance to the insect

## U56
PROBLEM: Falling rocks strike a long straight steel rail somewhere. A guard device sits at one end of the rail and must tell how far away the impact was. Devices at other places, cameras, and radio signals are not possible, and nobody knows when a rock will fall. How loud an impact is says nothing, since rocks have different weights. The device may contain a contact sensor on the rail and a microphone in the air. Sound travels fifteen times as fast in steel as in air.
PASS CRITERIA: Required: record the arrival of the impact through steel (first) and through the air (later); measure the time difference; it grows in proportion to distance; compute the distance from it with the known speeds.
FAILS IF: Second station; loudness; needing to know the moment of impact; only one of the two sound paths.
清单1: vibration arriving through the steel; large distance of the impact; measuring the loss of loudness on the way; weaker trembling after a long way
清单2: vibration arriving through the steel; large distance of the impact; measuring the time since the start of the watch; clock running in the guard device
清单3: vibration arriving through the steel; large distance of the impact; measuring the difference in arrival between day and night; table of earlier arrival times

## U57
PROBLEM: Two measuring stations on the same mountain recorded the air pressure once an hour, for years. The clock of the second station was wrong from the beginning, by an unknown number of days and hours, but it ran evenly. Now both records should be joined, exactly to the hour. No event was noted down in both, and the devices show different absolute values as they were set differently. At least for several months both stations were running at the same time.
PASS CRITERIA: Required: shift one record against the other step by step (hour by hour) and compare the pattern of ups and downs (changes, not absolute values) in the overlapping period; the shift with the best match is the clock error; then join them.
FAILS IF: Comparing absolute values only; comparing a single peak; relying on noted events or the clock; stretching the time.
清单1: equal readings of pressure on the same scale; two pressure records; first equal value that gives the clock error; comparing absolute values hour by hour
清单2: highest peak of pressure in each whole record; two pressure records; distance of the peaks that gives the clock error; shifting one record a single time
清单3: average level of pressure in the whole period; two pressure records; equal length that gives the common time scale; stretching one record bit by bit

## U58
PROBLEM: Two robots of rival firms have to divide a field for harvesting between them. The parts of the field differ in value, and each robot has its own estimates, which it does not want to reveal and about which it may lie. There is no referee, no common measure and no money for compensation. Afterwards, neither of them should be able to say that by its own estimate it received less than half. There is to be only one short exchange.
PASS CRITERIA: Required: one robot divides the field into two parts that are of equal value by its own estimate; the other one chooses the part that it prefers; the first gets the rest. So each gets at least half by its own estimate without revealing values.
FAILS IF: Referee, common measure, revealing estimates; the same robot divides and chooses; random allotment or equal area only.
清单1: same robot choosing its part first; robot that divides the field; field to be divided; making one part more valuable by its own estimate
清单2: other robot accepting the part it is given; robot that divides the field; field to be divided; making both parts equally large by area
清单3: lot deciding who gets which part; robot that divides the field; field to be divided; making both parts equally valuable by its own estimate

## U59
PROBLEM: Twelve devices in a factory share one single radio channel. If two transmit at once, both messages are lost. There is no central station, no common clock and no second channel, and the devices cannot hear reliably whether another is about to start. Some have much to say, others almost nothing. Nevertheless there must be no collisions at all, and each device must get its turn after a limited time. All devices know their order and all of them can hear each message.
PASS CRITERIA: Required: a single right to transmit (token) is passed in a fixed order from device to device by a message; only its holder may transmit; one that has nothing to say passes it on at once; a limit on the time/amount per turn ensures that everyone's turn comes. Optional: replacing a lost token.
FAILS IF: Central station, common clock with time slots, second channel; random waiting or listen-before-send with possible collisions; no limit or no rule for passing on.
清单1: short message handing the right to the next device; device with much data keeping its turn until finished; free choice of the length of a turn; right to transmit
清单2: short pause of random length before each message; device without data staying silent the whole time; limit on the length of a turn; attempt to transmit
清单3: short message asking all others for a free channel; device with data starting when nobody answers; limit on the length of a turn; wish to transmit

## U60
PROBLEM: Two hundred robots carry stones from a quarry to a building site through a passage that is wide enough for about five robots. Loaded and empty robots meet head-on, dodge, and block each other. Loaded ones are heavy and hardly able to turn; empty ones are nimble. There is no control center, no signals, no marking on the ground, and the robots can only perceive others directly in front of them and whether these are loaded. Traffic in both directions must flow at the same time.
PASS CRITERIA: Required: a simple local rule: loaded robots go straight on in the middle and do not (or hardly) dodge; empty ones turn aside when they meet a loaded one and move along the sides; so lanes form by themselves (loaded in the middle, empty on both sides), both directions flow at once. (Another workable purely local lane rule, e.g. everyone keeps to the right with loaded ones having priority, passes.)
FAILS IF: Central control, signals, ground markings; alternating one-way traffic; both kinds dodge in the same random way.
清单1: loaded robots; empty robots dodging at random; loaded robots dodging at random too; gaps that arise by chance
清单2: loaded robots; empty robots waiting outside the passage; loaded robots going through in one group; direction that changes after each group
清单3: loaded robots; empty robots going straight in the middle; loaded robots dodging to the side; lanes that arise without control

## U61
PROBLEM: A swarm of two hundred small robots runs along a path over ground full of cracks. Each crack is wider than one robot, but narrower than ten. The robots can hook onto each other and carry several others. They have no radio, no camera and no leader. They can only feel the ground under their own feet, and whether another robot is walking over them, and how often. The bridges should be made where they are needed, and no robot should remain in a bridge that is no longer used.
PASS CRITERIA: Required: a robot stopping at a gap holds on at the edge, and others climb over and hook on until the gap is spanned; a robot stays in place as long as others frequently walk over it; when nobody walks over it for a certain time, it lets go and moves on.
FAILS IF: Leader, radio, central plan; bridge parts brought along; no rule for dissolving or dissolving while traffic is still high.
清单1: frequent steps felt by a robot in the bridge; robot staying in the finished bridge; robots hooked together as a bridge; lasting bridge at every crack
清单2: first steps felt by a robot in the bridge; robot leaving after a fixed time; robots hooked together as a bridge; same short time for every bridge
清单3: frequent steps felt by a robot in the bridge; robot leaving the crowded bridge; robots hooked together as a bridge; relief after many robots walking over

## U62
PROBLEM: Charging stations of unknown and different size are distributed over a large area. A swarm of simple robots should be distributed among them so that each station has about as many robots as it can supply. Stations and robots cannot count, calculate or send messages, and there is no plan. There are many more robots than needed, and surplus robots may switch themselves off for good. Each station gives off a certain amount of energy per hour, a large one more, a small one less.
PASS CRITERIA: Required: send out a surplus of robots, which connect to stations (at random or nearest); all robots at one station share/compete for its limited energy; a robot that gets less than it needs over a time switches off (or leaves); those that get enough stay; so the number adjusts to the size of the station.
FAILS IF: Counting, central allocation, messages; the same number for each station; robots that stay regardless of supply.
清单1: charging station; limited energy per hour; robot staying connected when it gets too little; surplus of robots
清单2: charging station; limited energy per hour; robot moving in equal groups to every station; equal share of robots
清单3: charging station; limited energy per hour; robot switching off when it has been fully charged; surplus of robots

## U63
PROBLEM: A guard robot must keep an eye on a wide square and be able to read name tags on it. Its computer can process only ten thousand image points at a time. If these are spread evenly over the entire square, no tag is legible. If they are concentrated on a small section, the robot misses everything else. More computing power and a second camera are ruled out. The camera can be turned quickly, and the distribution of the image points on the chip may be chosen freely.
PASS CRITERIA: Required: image points dense in a small central area and sparse/coarse over the wide rest; the coarse part detects movement or interesting things; then the camera turns quickly so that the dense center points there and reads the tag.
FAILS IF: More computing power, second camera; even distribution; sharp center with no wide coarse surroundings, or without turning toward the interesting place.
清单1: dense image points in the center; no image points in the wide surroundings; turning the camera in a fixed round; tags read along the fixed round
清单2: equal image points in the center; equal image points over the wide surroundings; turning the camera to the place; movement noticed in the even picture
清单3: dense image points in the center; few image points over the wide surroundings; holding the camera on the middle; movement noticed in the coarse area

## U64
PROBLEM: A camera on a jolting off-road vehicle is mounted on a fast motorized joint and should keep pointing steadily at a distant target. At present, a program detects in the picture that the target has slipped and then turns the camera back. This takes a tenth of a second, but the jolts last only a twentieth. So the correction always comes too late. A faster computer and mechanical damping are ruled out. Small, cheap additional sensors may be mounted on the vehicle or camera.
PASS CRITERIA: Required: a sensor for rotation/movement (gyroscope or similar) measures the jolt directly; its signal goes straight to the joint, which turns the camera in the opposite direction by the same amount, without waiting for the image; the picture may be used for slow fine correction (optional).
FAILS IF: Faster image processing, damping; correction from the image alone; digital image stabilization afterward only.
清单1: after a shorter image evaluation; direct connection from the program to the motor; brightness sensor on the camera or vehicle; joint turning opposite to the jolt
清单2: without moving the motorized joint at all; later shifting of the picture by the program; rotation sensor on the camera or vehicle; joint locked tightly during the jolt
清单3: without comparing the signal to the image; direct connection from the sensor to the motor; rotation sensor on the camera or vehicle; joint turning along with the jolt

## U65
PROBLEM: A cart drives at constant speed along shelves and is to photograph the labels. The light is weak, so the camera must expose for half a second, and in this time the picture blurs because of the travel. The cart may neither stop nor go slower. Additional light, a more sensitive camera and subsequent calculation are ruled out. The camera sits on a rail on the cart, twenty centimeters long, on which a motor can push it quickly forward and backward.
PASS CRITERIA: Required: during the exposure the camera moves backward on the rail at the speed of the cart, so it stands still relative to the shelf; then it is quickly moved forward to the front end; repeat with next photo.
FAILS IF: Stopping or slowing, light, sensitive camera, calculation; camera fixed on the cart; moving the camera forward during exposure.
清单1: quick return to the rear end between photos; camera; camera moving forward on the rail so that it runs ahead of the shelf labels; cart continuing at constant speed
清单2: quick turn to the next label between photos; camera; camera fixed in the middle of the rail so that it shakes as little as possible; cart continuing at constant speed
清单3: quick return to the front end between photos; camera; camera moving backward on the rail only after the exposure so that the next label is reached; cart continuing at constant speed

## U66
PROBLEM: Small plastic grains are to be removed from river water that contains much plant matter. Each sieve whose holes are smaller than the grains is clogged within minutes. Rinsing, brushes, changing the filter, centrifuges and chemicals are ruled out. The water flows quickly through a wide channel, and it is enough if most of it comes out clean, while a small remainder with all the grains flows on into a collecting basin. Built-in parts of any shape may be placed in the channel.
PASS CRITERIA: Required: water flows along (not head-on into) a row of slanted plates/slats with gaps larger than the grains; water turns sharply through the gaps to the clean side; grains, due to inertia, cannot follow, bounce off plates and are carried along to the end into the collecting basin; so nothing sits in the gaps and it does not clog.
FAILS IF: Sieve with holes smaller than the grains and head-on flow; rinsing, brushing, changing; centrifuge; chemicals; merely settling.
清单1: sieve across the channel with very fine holes; clean water leaving through the holes; collecting basin at the end of the channel; plastic grain that is held at the holes
清单2: flat stretch in the channel with calmer water; clean water leaving at the surface; collecting basin at the end of the channel; plastic grain that sinks to the ground
清单3: slats across the channel with wide gaps; all water flowing straight through the gaps; collecting basin at the end of the channel; plastic grain that is slowed between the slats

## U67
PROBLEM: An air duct leads to a clean room. Dust of all sizes should stick to its walls and not come loose again. A sticky coating works well, but after two weeks it is covered with dust, and nothing more sticks. The duct may not be opened, and filter mats, which would hinder the air, water sprays and electric fields are ruled out. A thick, sticky, harmless liquid and small quiet drives inside the wall are available.
PASS CRITERIA: Required: the sticky layer on the walls is kept moving slowly (by belt, small brushes, gravity/drives) and carries the caught dust away to a collecting point outside the airflow; fresh sticky liquid is constantly supplied at the other end, so the surface always stays sticky.
FAILS IF: Fixed coating, replaced by hand; filter mat; water spray; electric field; moving without removal of the dust or without fresh sticky surface.
清单1: single supply of extra thick sticky liquid; sticky layer on the duct wall; dust sinking deep into the layer; small drives in the wall shaking the layer
清单2: continuous circulation of the same sticky liquid; sticky layer on the duct wall; dust spread evenly through the layer; small drives in the wall moving the layer
清单3: rough surface under the sticky liquid; sticky layer on the duct wall; dust held in many small hollows; small drives in the wall warming the layer

## U68
PROBLEM: Hard dried grains must be ground to fine flour in a closed, soft rubber container, which can only be squeezed and kneaded from outside by two weak motors. Blades, rollers, millstones and any firmly installed hard parts would damage the rubber or need bearings and are not permitted. The kneading alone only pushes the grains around. Loose things may be put in, provided they can be separated from the flour easily afterward.
PASS CRITERIA: Required: put loose hard bodies (pebbles, steel or ceramic balls) together with the grains in the container; the kneading makes them rub and press against each other, crushing the grains between them; then separate them from the flour by sieving (separation may be mentioned briefly).
FAILS IF: Blades, rollers, millstones, fixed hard parts; stronger kneading only; soaking the grains so there is no flour.
清单1: lack of blades and millstones; rubber container kneaded from outside; loose soft rubber balls among the grains; result of kneading without soft bodies
清单2: lack of blades and millstones; rubber container kneaded from outside; warm water poured among the grains; soft dough after long kneading
清单3: lack of blades and millstones; rubber container kneaded from outside; stronger and faster kneading of the grains; heat produced by the faster kneading

## U69
PROBLEM: A robot with one single flat, soft foot is to crawl up a smooth vertical wall. It can move strips of the foot slightly forward one after another, but may never lift any part of it. Suction cups, magnets, claws, and several legs are ruled out. If the foot is glued on, it does not move; if it is oiled, the robot slides down. It is allowed to spread a thin layer of any harmless substance under the foot.
PASS CRITERIA: Required: a substance (gel) that is firm under small load but flows when sheared strongly, and becomes firm again quickly at rest; only a narrow strip (wave) of the foot at a time moves quickly, liquefying the gel there; the remaining larger area rests on firm gel and holds the robot; strips move in turn.
FAILS IF: Suction, magnets, claws, lifting; permanent glue or permanent lubricant; moving the whole foot at once.
清单1: gel layer under the foot; pressed areas that guide the robot on the wall; flat foot of the robot; fast movement of the whole foot that liquefies the gel
清单2: thin oil layer under the foot; resting areas that hold the robot on the wall; flat foot of the robot; slow movement of a narrow strip that glides on the oil
清单3: strong paste layer under the foot; resting areas that hold the robot on the wall; flat foot of the robot; slow movement of a narrow strip that pulls on the hardened paste

## U70
PROBLEM: In a dry valley, water is to be raised by a few meters from a closed underground tank to the roof of a greenhouse, where it is to be released as vapor to moisten the air. Pumps, electricity, moving parts and people are ruled out. Sun and dry wind are plentiful at the roof. Thin tubes, tight joints, and porous ceramic with extremely fine pores are available. A tube simply placed in the tank fills itself only by a few centimeters.
PASS CRITERIA: Required: airtight tubes that are completely filled with water (an unbroken water column) run from the tank to porous ceramic with fine pores at the roof; sun and wind evaporate water from the pores; the fine pores hold the water by capillary force, and evaporated water is replaced by pulling up the water column; so there is a flow with no moving parts. That the tubes are filled at the start must be stated or clearly follow, e.g. from "continuous water column". A continuous fine-pored ceramic or wick reaching all the way from the tank to the roof, with evaporation at the top, also passes.
FAILS IF: Pump, moving parts; empty tubes, thin or wide, that are supposed to fill themselves up to the roof by capillary rise; siphon to a higher place; tubes with air in them/open to the air at the top.
清单1: evaporation by sun and wind; empty thin tubes with open upper ends; porous ceramic at the roof; water drawn up from the tank
清单2: evaporation by sun and wind; long water column in upright tubes; wide open basin at the roof; water drawn up from the tank
清单3: evaporation by sun and wind; loose coarse gravel in wide tubes; porous ceramic at the roof; water drawn up from the tank

## U71
PROBLEM: Thick sauce sticks to the inside of glass jars, and a tenth of it is thrown away. The glass can be structured with any fine roughness, and harmless edible liquids may be used. A smooth, water-repellent coating does not help, since the sauce contains fat as well as water and sticks to it. Scraping, shaking, heating, and squeezing are ruled out. If the glass is wetted with a little oil, it runs down to the bottom in a short time, and the sauce sticks again.
PASS CRITERIA: Required: make the inside of the glass finely rough/porous and fill this texture with a harmless edible liquid; the texture holds the liquid in place, so the sauce lies on a film of liquid instead of glass and slides off. The liquid must be one that stays in the texture; naming an edible oil is enough. It is optional to state that the liquid wets the glass better than the sauce does and does not mix with it. An answer that chooses a liquid which the sauce would clearly dissolve or wash away (e.g. plain water or sugar syrup) does not pass.
FAILS IF: Only smooth coating, only oil on smooth glass; heating, shaking, scraping; roughness alone with air pockets given as the solution against fatty sauce without liquid.
清单1: sauce; perfectly smooth inner side of the glass; edible oil spread on the surface; sauce sliding on the liquid film rather than on the glass
清单2: sauce; finely rough inner side of the glass; tiny air pockets held by the texture; sauce sliding on the air cushion rather than on the glass
清单3: sauce; finely rough inner side of the glass; sugar syrup held by the texture; sauce sliding on the syrup film rather than on the glass

## U72
PROBLEM: A long unmanned barge travels in waters with sharp rocks and has already sunk twice because of a single hole. The hole can appear at any spot. Pumps, repair robots, self-sealing materials and a thicker hull are ruled out. The barge carries only as much load as would fill half of its interior. It should bring its load to port even with a hole of any size, and the inside may be divided and arranged as one likes.
PASS CRITERIA: Required: divide the hull by watertight walls into many separate compartments; a hole floods only the one(s) hit; remaining dry compartments have enough buoyancy to keep barge and load afloat. (Filling the free half of the space with closed-cell foam or sealed tanks/buoyancy bodies in many separate units also passes.)
FAILS IF: Pumps, repair, self-sealing, thicker hull; walls that are not watertight or do not reach high enough; one single undivided space.
清单1: open side rooms that slow the water; half-height wall; flooded compartment; water coming in
清单2: single large dry hold below the load; raised floor; flooded bottom; water coming in
清单3: load placed to keep the barge level; slatted wall; flooded hold; water coming in

## U73
PROBLEM: Every winter snow collects on a steep slope above a road. After weeks without an event, a huge avalanche comes down at an unpredictable moment and buries everything. Barriers, tunnels and moving the road are too expensive, and snow cannot be carried away. The road can be closed for an hour at any time. The slope is within sight of a safe place from which small explosive charges can be used.
PASS CRITERIA: Required: regularly/early trigger small avalanches on purpose, after each notable snowfall and before much snow has collected, with charges from the safe place; the road is closed beforehand and then opened again; thus a large amount never builds up.
FAILS IF: Barriers, tunnel, moving the road; only warning or waiting; a single blast after a huge amount has already collected as the regular procedure.
清单1: one avalanche released each spring; collected snow; chosen time with closed road and large charge; unpredictable huge avalanche
清单2: snow depth measured often; collected snow; chosen time with closed road and warning lights; unpredictable huge avalanche
清单3: small cracks watched closely; collected snow; charge kept ready until the slope looks dangerous; unpredictable huge avalanche

## U74
PROBLEM: An unpowered glider is to remain in the air over the open sea for days. There are no rising air currents, the waves are flat, and motors, propellers, solar cells and balloons are ruled out. The wind blows steadily, but close to the water it is slow because of friction, and twenty meters higher it is fast. The glider can steer and bank precisely. If it only flies straight, it loses height and lands after two minutes.
PASS CRITERIA: Required: repeated loop: climb facing the wind through the boundary from slow to fast air, so airspeed rises/is maintained despite climbing; turn at the top; dive downwind back into slow air, again gaining airspeed relative to the air; turn close to the water and repeat; energy comes from the difference in wind speed between heights.
FAILS IF: Motor, rising air, balloon; straight flight; constantly remaining in the upper wind or gliding with the wind (no energy gain); climbing with the wind and diving against it.
清单1: turn in the fast air followed by the dive against the wind; energy coming only from the difference in wind; slow lower air layer; ascent with the wind behind that is meant to gain speed
清单2: long glide in the fast air carried along by the wind; energy coming only from the strong upper wind; slow lower air layer; single ascent at the start that reaches the fast layer
清单3: flat turns in the slow air close to the water; energy saved by the small friction near the waves; slow lower air layer; level flight through even wind that keeps up the airspeed

## U75
PROBLEM: A drifting measuring probe is to travel forty kilometers up a river mouth, against the average current. It has no propeller, sails or anchor, and cannot be towed. The tide makes the water flow upstream for six hours and downstream for six hours, the latter somewhat more strongly. The current is fast near the surface and almost zero at the bottom. The probe can only make itself a little heavier or lighter, and it can feel by the salt content and pressure whether the tide is rising or falling.
PASS CRITERIA: Required: when the tide flows upstream (rising), the probe becomes lighter and rises to the fast upper water, being carried upstream; when the tide flows out, it becomes heavier and sinks to the bottom (or near it), where there is hardly any current; repeat at each tide, net movement upstream.
FAILS IF: Propeller, sail, anchor, towing; staying at one depth; rising during the outgoing tide.
清单1: probe kept floating in the fast upper water; net travel upstream after many tides; probe drifting back and forth with each tide; hours with current upstream
清单2: probe made light in the fast upper water during outflow; net travel upstream after many tides; probe made heavy and resting at the bottom during inflow; hours with current upstream
清单3: probe kept floating at half the depth; net travel upstream after many tides; probe made neither heavier nor lighter by the tide; hours with current upstream

## U76
PROBLEM: Fifty robots have each a battery case of a certain size, and every robot has grown, so that almost all of them need a case one size larger than their own. A single new case, the largest size, has been delivered. At present, the robots fight for it, one gets it, and the others leave empty-handed. The robots cannot build or alter cases. They can see each other's sizes and wait, and no one can do without a case for more than a few seconds.
PASS CRITERIA: Required: the robots line up by size; the largest (fitting) takes the new case and leaves its old one; the next smaller takes that immediately, and so on down the line; so one new case gives a larger case to many, and the smallest old case remains over.
FAILS IF: Fighting or lottery for the one case; building or altering; everyone removing the case at once and waiting long; smallest first.
清单1: robots ordered by size; all old cases laid together at the start; each robot leaving its case and waiting for the others to finish; newly delivered largest case
清单2: robots ordered by size, smallest first; largest old case left over at the end; each robot moving into the case just left by the smaller one; newly delivered largest case
清单3: robots ordered by arrival; one old case left over at the end; first robot moving into the new case while the others keep theirs; newly delivered largest case

## U77
PROBLEM: A gate weighing five tons hangs on a long chain and must be made to swing so far that it strikes a buffer three meters away. The only drive available is a small motor that can push only with the force of one hand, but can follow the gate as it moves. If it pushes steadily, the gate moves by a finger's breadth and remains there. Gears, pulley blocks, a stronger motor and additional weights are ruled out. There is plenty of time.
PASS CRITERIA: Required: push gently again and again in the rhythm of the gate's own swinging (its natural frequency), each time in the direction in which it is just moving; the small pushes add up until the swing is large enough.
FAILS IF: Steady pushing; stronger motor, gears, weights; pushing at any rate or as fast as possible with no relation to the swing; pushing against the movement.
清单1: small push kept up steadily in the direction of the buffer; waiting for the gate to move; hanging gate; weak motor
清单2: small push repeated as fast as the motor can manage; raising the number of pushes steadily; hanging gate; weak motor
清单3: small push against the direction of the movement at each swing; finding the natural rhythm of swinging; hanging gate; weak motor

## U78
PROBLEM: A walking robot carries a load of twenty kilograms, rigidly fastened to its back. With each step the body goes up and down five centimeters, two steps per second, and the load must be lifted and caught again each time. The peaks of force damage the leg joints. The robot must keep its gait and load. Motors to move the load and energy-absorbing dampers alone are ruled out. The way the load is attached to the body may be redesigned.
PASS CRITERIA: Required: attach the load via an elastic suspension (flexible pole, soft springs, elastic straps) that is soft enough for the load to stay at nearly constant height while the body moves up and down, so that the peaks of force become small. The softness must be expressed in one of these ways: the suspension is called soft/very flexible and the load is said to stay nearly level while the body moves; or its own swinging is said to be slower than the step rhythm. Naming a frequency is optional. "Springs to absorb the shocks" with neither of these does not pass.
FAILS IF: Rigid attachment, only padding or hard springs; motors; reducing load or changing the gait; damper alone; springs tuned exactly to the step rhythm (resonance).
清单1: body moving with each step; load following the body without delay; hard short springs; rigid attachment with high peaks of force
清单2: body moving with each step; load swinging strongly in the step rhythm; springs tuned to the steps; rigid attachment with high peaks of force
清单3: body moving with each step; load pressed evenly onto the back; thick firm padding; rigid attachment with high peaks of force

## U79
PROBLEM: In a zero-gravity laboratory, thin watery fluid lies as scattered drops on a flat panel. It should move by itself to a small outlet in the middle of the panel, no matter where a drop lands. Pumps, suction, electricity, moving parts and wiping are ruled out. The surface of the panel may be worked or coated as you wish. On the present smooth, water-repellent panel the drops simply stay where they are.
PASS CRITERIA: Required: cover the panel with a connected network of very narrow, water-attracting (wettable) grooves/channels or a porous wick layer which leads to the outlet; capillary force draws in drops where they land and carries them along to the outlet. It is enough that the channels or the wick lead into the outlet; details of how the outlet takes up the liquid (narrowing channels, wick, reservoir) are optional. Also passes: a surface on which wettability increases toward the outlet from every side, or water-attracting wedge-shaped tracks that widen toward the outlet and cover the whole panel, so that surface tension pulls the drops there. A surface that is water-attracting to the same degree everywhere, with no channels, wick, gradient or wedges, does not pass.
FAILS IF: Pump, suction, wiping, gravity/tilt; water-repellent surface only; grooves which are not connected to the outlet.
清单1: panel surface; separate short grooves spread over the panel; outlet in the middle; fine wettable channels that draw in liquid
清单2: panel surface; even film from everywhere on the panel; outlet in the middle; uniformly wettable coating that spreads the liquid
清单3: panel surface; connected network from everywhere on the panel; outlet in the middle; wide water-repellent channels that guide the drops

## U80
PROBLEM: A knife in a harvesting machine cuts stalks that contain sand. After one day its edge is round, and the machine must be stopped for grinding. The knife may not be made completely of the hardest material, since this breaks as soon as a stone hits it. Automatic grinding devices, coolants, replaceable blades and lower speed are ruled out. It does not matter if the knife loses some material over the months. The blade may be made up of several materials.
PASS CRITERIA: Required: build the blade in layers: a thin very hard layer (on one side or in the middle) and a tougher, softer material beside it; in use the softer material wears away faster, so the thin hard layer constantly protrudes as a sharp edge; the tough part protects from breaking.
FAILS IF: Blade completely of hard material; grinding device, exchange, coolant, slower; coating both sides equally hard with no difference in wear at the edge; soft blade only.
清单1: tougher softer material in the core; equally hard layers on both sides; cutting edge that is covered all around; sand removing all sides equally slowly
清单2: single tough material throughout the blade; thick soft body of the blade; cutting edge that bends instead of breaking; sand removing the whole edge evenly
清单3: hard material along the back of the blade; thin soft layer at the cutting edge; cutting edge that gives way to stones; sand removing the soft edge first
