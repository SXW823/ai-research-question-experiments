N={ # new options for the two relations whose correct option was recognisable without the stem
'RD01':("Add an electric pitch drive with its own battery that can feather all three blades by itself.","Add a second hydraulic cylinder on the same oil supply that can feather all three blades by itself."),
'RD02':("Give one encoder its own board and regulator, so that either encoder alone can report the angle.","Give both encoders finer resolution and shielding, so that either encoder alone can report the angle."),
'RD03':("Add a fifth pump of the same size, so that any four of the five supply the full flow.","Add a standby pump of half that size, so that it starts when any of the four stops."),
'RD04':("Add coded marks in the shaft with their own sensor, so that position can be read at any time.","Add a second counter in the same electronics, so that position can be read from either of them."),
'RD05':("Add a second brake that grips the cable itself and is strong enough to stop the cabin alone.","Add a second brake that grips the drive wheel and is strong enough to stop the cabin alone."),
'RD06':("Mount the extra wheel at an angle to all three axes, so that it can replace a stopped wheel.","Mount the extra wheel parallel to the busiest axis, so that it can replace a stopped wheel."),
'RD07':("Add a battery large enough to raise and lower the barrier through several hours of operation.","Add a second motor strong enough to raise and lower the barrier through several hours of operation."),
'RD08':("Add a hard-wired trip with its own temperature sensor that can shut down the reactor by itself.","Add a second shutdown routine with its own temperature sensor that can shut down the reactor by itself."),
'RD09':("Add a corroding link that drops the ballast by itself after a fixed number of hours under water.","Add a second battery that powers the ballast magnet by itself for a fixed number of hours under water."),
'RD10':("Link neighboring zones by belt and choose motors that can each move the rollers of two zones.","Link neighboring zones by belt and choose motors that can each move the rollers of one zone."),
'RD11':("Move one of the fans to the far portal and keep it able to clear the smoke alone.","Add one more fan at the present portal and keep it able to clear the smoke alone."),
'RD12':("Run a second lead to the other port, so that the pulses can also be read from there.","Run a thicker lead to the present port, so that the pulses can always be read from there."),
'RD13':("Add wheel encoders and rail markers, from which the crane can work out its position at any time.","Add a third receiver and a taller mast, from which the crane can work out its position at any time."),
'RD14':("Fit a locking pawl on the ladle frame that is strong enough to carry the full ladle.","Fit a second cylinder on the supply hose that is strong enough to carry the full ladle."),
'RD15':("Replace two of the sensors by models from other makers and keep using the median of three.","Replace two of the sensors by new units of this model and keep using the median of three."),
'RD16':("Add a clutch that releases the shutter from the motor and lets it slide shut by itself.","Add a second rain sensor that signals the motor early and lets it close the shutter by itself."),
'HC01':("Let the center send each robot its route and deadline, and let the robot work out its wheel motion.","Let the center send each robot its speed limit, and let the robot work out its route and wheel motion."),
'HC02':("Let the planner issue joint position targets, and let fast joint units adjust the currents to meet them.","Let the planner issue joint current targets, and let fast joint units adjust the voltages to meet them."),
'HC03':("Add a city scheduler that sets each tower's level target by the hour and leaves pumping to the tower.","Add a city scheduler that sets one constant level target for all and leaves pumping to the tower."),
'HC04':("Let the assistant request a total acceleration, and let a fast unit at each wheel find a torque without spin.","Let the assistant request a torque for each wheel, and let a fast unit at each wheel deliver it exactly."),
'HC05':("Have staff send the desired formation once per orbit, and let each satellite fire its thrusters to hold its place.","Have staff send a fuel limit once per orbit, and let each satellite fire its thrusters to choose its place."),
'HC06':("Add a coordinator that gives each stand a gap target for the grade and leaves gap control to the stand.","Add a coordinator that gives each stand a speed limit for the grade and leaves gap targets to the stand."),
'HC07':("Let the software set each room's temperature target, and let the valve chip hold the room at that target.","Let the software set each valve's opening target, and let the valve chip hold the valve at that target."),
'HC08':("Let the brain set direction and step rhythm, and let each leg adapt its joint angles to the ground.","Let the brain set all the joint angles, and let each leg adapt its motor currents to reach them."),
'HC09':("Let the optimizer set pressure and flow targets, and let the fast controllers move the valves to hold them.","Let the optimizer set valve position targets, and let the fast controllers move the valves to hold them."),
'HC10':("Let the dispatcher assign parts and destinations, and let each cart find its own turns and stops.","Let the dispatcher assign turns and stops, and let each cart find its own speed between them."),
'HC11':("Let the comfort model set how soft each wheel should be, and let damper chips vary the force accordingly.","Let the comfort model set how much force each wheel should get, and let damper chips hold that force."),
'HC12':("Let the office give each crane its next container and deadline, and let the crane control its own motion.","Let the office give each crane its number of moves per hour, and let the crane choose its next container."),
'HC13':("Let the user choose the grasp and firmness, and let finger circuits adjust each force to realize it.","Let the user choose the force of each finger, and let finger circuits adjust each motor to realize it."),
'HC14':("Let the operator set each unit's base output, and let the unit react to frequency around that value.","Let the operator set each unit's exact output, and let the unit hold that value against every change."),
'HC15':("Let the assistant set goals for loss and quality, and let each unit adjust its height or speed to meet them.","Let the assistant set the height and speed for each field, and let each unit adjust its motor to hold them."),
'HC16':("Let the master send density targets when a job changes, and let each unit operate its own ink valve.","Let the master send valve positions at every moment, and let each unit operate its own ink motor."),
}
import re
p='bank/rd_hc.txt'; L=open(p).read().split('\n'); cur=None; n=0
for i,l in enumerate(L):
    if l.startswith('#'): cur=l[1:5]
    if cur in N and l.startswith('C: '): L[i]='C: '+N[cur][0]; n+=1
    if cur in N and l.startswith('M: '): L[i]='M: '+N[cur][1]; n+=1
assert n==64; open(p,'w').write('\n'.join(L))
