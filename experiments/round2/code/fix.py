from parse import load
O={o['id']:o for o in load('dev_reviewed.txt')}
def r(i,k,a,b): assert a in O[i][k],(i,k,a); O[i][k]=O[i][k].replace(a,b)
def add(i,k,s): O[i][k]+=' '+s
add('A01','G','A full reset on seeing a flash, with a short refractory time, also passes.')
add('A02','P','A robot that meets a blockage turns back and can switch off its spray.')
add('A02','G','(Whether the answer mentions switching the spray off at a blockage is optional.)')
add('A03','P','Machines that are switched off take no coolant.')
O['A03']['G']="Required: each throttle opens further when its own flow is high and closes when its own flow is low (local rule), so that main routes emerge. Optional: minimum opening or periodic reopening."
add('A04','P','The concentration rises smoothly toward the leak.')
add('A05','P','The water in the tank mixes well.')
r('A07','G','(or another added vibration such as a known bias/dither)','(or a known sinusoidal vibration whose beat pattern with the sway is evaluated)')
add('A08','P','A brief return lasts from seconds to a few minutes.')
add('A08','G','Required: the spread clearly exceeds the length of a brief return, or some pumps wait far longer. A random delay of only seconds fails.')
r('A08','F','fixed delays set individually by a central plan MAY pass only if compatible with identical programs (e.g. derived from serial number).','delays set individually per pump although all run the same program (a delay derived from a serial number passes).')
r('A09','P','The number of coincidences should be as low as possible, whichever systems are active.','The start times of the other systems are unknown. Even for the worst start times, and whichever systems are active, there should be as few coincidences as possible.')
add('A10','G','(Replacing parts later is optional.)')
r('A12','P','They cannot exchange messages, were not agreed on in advance, and neither may stop transmitting.','They cannot exchange messages, nothing was agreed on in advance, and neither may stop transmitting.')
add('C01','P','Before marking a tile, a robot wipes off all older ink. All tiles have been marked at least once.')
r('C02','P','Over the weeks both should have to reverse equally often.','They should take strict turns: whoever reversed last time must not reverse this time.')
O['C02']['S']="Autumn feast in the twin villages of Morva. Each year one village must cook for both, which is a heavy burden, and no one keeps written records. After the meal the hosts take the great drum home with them, and there it hangs until the next autumn. Whoever has the drum in his barn is a guest at the coming feast. He brings the drum along and leaves it with those who cook. There is only this one drum. So nobody has to remember anything, and even the most forgetful village cannot cook twice in a row."
O['C02']['R']="village=robot; drum=object passed between the grippers; cooking for both=reversing; barn=gripper or storage place on the robot"
r('C03','P','No electronics, power, load recording or test equipment are available. Small extra parts may be attached to the hook.','No electronics, power, load recording or test equipment are available at the mine. Small extra parts may be attached to the hook and may be tested in a laboratory beforehand.')
O['C04']['G']="Weigh in the symmetric order A, B, B, A at equal spacing and compare the mean A reading with the mean B reading so that steady creep cancels. Any other order passes if the answer states how the linear creep is estimated or cancelled (e.g. A, A, B with the rate taken from the two A readings, or A, B, A with the mean of the A readings)."
O['C04']['F']="Simple A then B; plain repetition or averaging without cancelling or estimating the creep; resetting or a reference weight."
r('C05','P','No robot has a clock or knows the time, and robots cannot tell who the other one is.','Robots have no common clock and do not know the time; each can only count its own program cycles. Robots cannot tell who the other one is.')
O['C05']['G']="Required: (1) each value carries a freshness number and the river robot always gives the maximum; (2) the holder's own number also falls while it is carried (per program cycle, distance or meeting); (3) on meeting, the value with the higher number is adopted; (4) at zero, or below a limit, it is discarded. An age counter that rises instead of falling is equivalent."
O['C05']['F']="Time stamps from a common clock, averaging values, majority vote, identification of robots; numbers that fall only when passing on; no way for old values to expire."
r('C06','P','No robot may stay','All robots know that the spares wait in the east, and at the western end the sensor detects the shore like a neighbor. No robot may stay')
O['C07']['S']="Travel tip from the Ket desert. Do not buy the feather pillow, it gives way all night. The caravan people sleep on a leather bag that is loosely filled with barley. When you lay your head on it, the grains flow aside and gather around the skull, whatever its shape. Then you pull the cord, the leather tightens, and the grains are pressed together until none can slip past another. The hollow is now as firm as carved wood and holds the head all night. In the morning you loosen the cord, and everything flows again."
O['C07']['R']="leather bag of barley=flexible bag of grains on the arm; head=part; tightening the cord=pumping the air out of the bag; loosening the cord=letting air in to release"
r('C08','P',"The main computer cannot judge the content, and the teams' modules cannot be reprogrammed to be honest by order.","The main computer cannot judge the content. The teams cannot be ordered to be honest, but they will adapt to whatever rules the chip applies.")
O['C08']['G']="The access chip gives each module a limited budget of high-priority use that is spent by high-priority messages and refills over time; when it is spent, messages go at low priority, so modules save it for real urgency. Graded cost is optional. Rescaling priorities by each module's own past use (always 10 counts as nothing special) also passes."
add('C09','P','The daily and tidal swing is several degrees.')
O['C09']['F']="Periodic sending, averages, compression only, sending on change without a shared prediction on both sides, or storing for later."
O['C10']['S']="An old shepherd explains why he needs no gatekeeper. Driven toward the gap in the wall, sheep used to squeeze flank against flank until not a single one could get through. Shouting made it worse. Then he noticed that it went smoothly on the days when his lazy dog lay sleeping in the grass, two steps before the gap, right in everybody's way. The flock pushed against the dog and not against the gap. Behind his back there was room, and the animals trotted out past him left and right, one after another."
O['C10']['R']="flock=plastic parts; gap in the wall=outlet; sleeping dog=fixed obstacle in the chute; squeezing flanks=pressure between the parts"
add('C10','G','A fixed roof, wedge or insert just upstream of the outlet that carries the load also passes.')
r('C11','P','and reports cracks.','and reports the position of each crack.')
O['C12']['S']="From a beekeeper's notebook in Oum. The bark sleeper lies in its shell all spring, and nobody tells it the date. In cold weeks it does not grow at all. On a mild day it grows by a hair, on a hot day by a finger, and it never shrinks again. In warm years it comes out in April, in cool ones in June. It cannot say how hot the best day was, nor how many days there were. It has added up everything, and when its body fills the shell, the time has come."
O['C12']['R']="growing body of the sleeper=substance that creeps or reacts faster in warmth; size reached=accumulated warmth; full shell=limit mark at which the glue is ruined"
with open('dev.txt','w') as f:
    for o in O.values(): f.write(f"#{o['id']}|{o['mech']}\n"+''.join(f"{k}: {o[k]}\n" for k in 'PSGFR'))
