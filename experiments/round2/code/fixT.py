from parse import load
O={o['id']:o for o in load('test_A_reviewed.txt')}
def r(i,k,a,b): assert O[i][k].count(a)>=1,(i,k,a); O[i][k]=O[i][k].replace(a,b)
def add(i,k,s): O[i][k]+=' '+s
r('T01','P','each can only make a sound and hear those standing nearby','each can only make sounds and hear those standing nearby. Every site has its own agreed pitch, and all robots know the way to every site')
add('T04','P','All sources lie straight ahead, somewhere above or below, never to the left or right.')
r('T06','P','25 milliseconds','18 milliseconds'); r('T06','P','or to one of the two before it','or to the one before it')
r('T06','G','(e.g. at least three different pitches or codes in rotation)','(e.g. at least two different pitches or codes in alternation)')
r('T06','F',' (Only two alternating pitches: pass if echo assignment is explained.)','')
add('T09','G','A final touchdown step (e.g. cutting thrust close to zero speed) is optional.')
add('T12','G','Stating that the drone must also be closing in is optional.')
add('T13','G','Matching may be loose or on part of the pattern; the answer need not discuss coverage.')
add('T14','F','Wall following without marking also fails, since the robot cannot know when to leave the wall.')
r('T17','P','A mountain hut has one small ventilation hole, and the fan in it can blow in or out.','A mountain hut has one small ventilation hole, and the fan in it can blow in or out. The hut has a soft roof that rises when air is blown in and sinks when air is blown out, so a good part of the air can be exchanged through this one hole. The hut is otherwise airtight.')
O['T18']['P']="Thirty small water gates in a row along a wall, spaced three meters apart, must open at exactly the same moment. The trigger is a pressure pulse that comes from one end and travels slowly along a thin hose, so that the near gates open long before the far ones. The speed of the pulse cannot be changed. Electronics, clocks and radio are forbidden. Hose is cheap and can be laid in any form."
O['T18']['G']="Give each gate its own hose from the starting point with the same total length (surplus hose for near gates laid in loops), or a symmetric branching with equal path lengths, so all pulses arrive simultaneously."
O['T18']['F']="Electronics, timers, radio, faster pulse; only triggering from the middle or both ends; a single serial hose."
O['T18']['R']="batteries=water gates; brain=trigger end; nerves=hoses; detours=loops of extra hose for near gates"
r('T19','P','from which of about fifteen directions a click comes','from which of about fifteen directions in front of it a click comes')
add('T20','P','Each cell gives its brightness on a logarithmic scale.')
r('T20','G','Each cell subtracts (or divides by) the average','Each cell subtracts the average'); add('T20','G','Dividing the raw (non-logarithmic) brightness by the neighbors\' average also passes.')
r('T22','P','jumping frogs','falling fruit'); r('T22','R','hailstone or frog','hailstone or fruit')
add('T24','G','A gripper held closed by springs and opened briefly by its motor at take-off also passes.')
add('T25','G','A rigid high-drag shape (cone, dish, shuttlecock) with the electronics at the bottom passes if stable slow descent and drifting with the wind are explained.')
add('T27','G','Whether robots return loaded need not be mentioned. Using the length of the trips (short trips: send more; long trips: send fewer) also passes.')
add('T28','G','Waiting a random time and then checking again whether the need still exists or the place is already occupied also passes.')
r('T29','P','The columns are open at the top and closed at the bottom, and slow freezing from top or bottom has turned out to be harmless as long as the water can expand upward.','Slow freezing that begins just below zero has turned out to be harmless. Compressible inserts have been tried without success.')
O['T29']['G']="Place an object or surface in the column that triggers ice formation (nucleus: rough mineral, a piece coated with silver iodide, a rod reaching into the cold air on which ice forms first) so that freezing starts just below zero and proceeds slowly from there."
O['T29']['F']="Heating, insulation, antifreeze, emptying, compressible inserts, preventing ice formation, stirring with power."
add('T30','G','Continuous thin ceramic layers with soft layers between them, or a mosaic of small tiles with soft joints, pass if it is explained that cracks stop or turn at the soft joints.')
O['T32']['G']="Passes: a fixed angle of about 137.5 or 222.5 degrees, the golden angle or golden ratio, or an irrational fraction of the circle with the gap-filling reason."
O['T32']['F']="Any other specific number of degrees; variable angles; an angle that depends on a known number of pictures; no specific angle or rule."
add('T33','P','Each robot can measure the properties of the water around it, such as the concentration of a dissolved substance.')
add('T36','P','Each lamp has a simple timer of its own.')
r('T39','P','one single value, "more" or "less", which all motors receive together','one single graded value between 0 and 100, which all motors receive together')
with open('test_A.txt','w') as f:
    for o in O.values(): f.write(f"#{o['id']}|{o['mech']}\n"+''.join(f"{k}: {o[k]}\n" for k in 'PSGFR'))
import json
X=list(O.values()); n=len(X)
for i,o in enumerate(X): o['fam']='A'; o['wrong_id']=X[(i+13)%n]['id']
a,b=O['T19'],O['T20']; a['wrong_id'],b['wrong_id']=b['wrong_id'],a['wrong_id']
for o in X: o['wrong']=O[o['wrong_id']]['S']; assert o['wrong_id']!=o['id']
json.dump(X,open('test_A.json','w'),indent=1)
old={o['id']:o for o in load('test_A_reviewed.txt')}; t='# 修改后的题，请复查\n\n'; ch=[]
for i,o in O.items():
    if any(o[k]!=old[i][k] for k in 'PSGFR') : ch.append(i); t+=f"## {i}\n**题目** {o['P']}\n\n**达标要点** {o['G']}\n\n**不达标情形** {o['F']}\n\n**角色对应** {o['R']}\n\n"
open('../../round2/review_test/recheck.md','w').write(t); print(len(ch),ch,a['wrong_id'],b['wrong_id'])
