import json
X=json.load(open('./test_A.json')); O={o['id']:o for o in X}; old=json.loads(json.dumps(O))
def P(i,a,b): assert O[i]['P'].count(a)==1,(i,a); O[i]['P']=O[i]['P'].replace(a,b)
P('T05','The vehicle may not slow down.','The vehicle may not slow down, and its speed changes all the time. The echo must be heard at every speed.')
O['T05']['G']="Required: the transmitted pitch is lowered, and the amount depends on the current speed or is continuously corrected from the pitch of the echo, so that the echo stays at 80 kilohertz."
O['T05']['F']="A single fixed lower pitch without any adjustment to speed or echo; retuning or replacing the receiver; slowing down; raising the pitch; only processing the signal after reception."
P('T22','The electronics are extremely simple, and cameras or other sensors are not allowed.','The mat as a whole is one single contact switch: it only reports that it has just been touched, not where or how hard. Its electronics can store a few values and measure time. No other sensors may be added, and the mat may not be divided into zones.')
O['T22']['G']="Required: the alarm is triggered only when at least two (or several) contacts occur within a time window of roughly 2 to 30 seconds; a single contact does not trigger it."
O['T22']['F']="Alarm at a single contact; use of strength, weight, position or zones; a count of contacts without any time limit; additional sensors."
P('T27','It can only control when the next robot leaves, and it notices whenever a robot comes back.','It can only control when the next robot leaves, and it notices whenever a robot comes back. A robot comes back as soon as it is full, or after two hours at the latest.')
O['T27']['G']="Required: the rate of departures follows the returns: frequent or quick returns lead to more departures, rare or slow returns lead to fewer. Sending one robot for each robot that returns passes. A minimum rate for testing is optional and its absence is not a fault. Whether robots return loaded need not be mentioned."
P('T29','Heating, emptying, insulating and additives in the water are ruled out.','Heating, emptying, insulating and substances that dissolve or float in the water are ruled out.')
P('T29','Small objects may be placed in the columns.','Small solid objects may be fixed in the columns.')
O['T29']['G']="Required: an object or surface in the column on which ice forms early (e.g. rough mineral, a piece coated with silver iodide, a rod reaching into the cold air), AND the statement that freezing therefore starts early, near zero, instead of suddenly after deep cooling."
O['T29']['F']="Objects placed for another purpose (dividing the water, absorbing expansion, slowing cooling); heating, insulation, antifreeze, emptying; preventing ice; loose particles in the water."
O['T02']['G']="Required: a named part of the flap, strip or hinge swells, shrinks or bends with humidity (not temperature), and this movement itself closes the flap in damp air and opens it in dry air. Two bonded layers are one example. Details of the mechanical linkage are not required."
O['T09']['G']="Required: a rule that thrust is controlled so that the image motion or expansion rate stays constant (or at a set value) during the descent. An explanation why speed then falls with height is NOT required. A final touchdown step is optional."
O['T10']['G']="Required: the pattern speeds of the left and right camera are compared and the drone moves sideways until both are equal. The direction (away from the faster side) need not be stated, but if it is stated it must be right."
O['T10']['F']="Direct distance sensors, maps, markings; a stated wrong direction (toward the faster side); no equalizing of both speeds."
O['T15']['G']="Required: a treated or shaped surface on which drops stay as beads and roll off the slanted cover. Naming microscopic roughness is optional. It must be stated or clearly implied that rolling drops remove or carry off dust. Alternatively, a surface on which water runs off as an even sheet carrying dust with it."
O['T15']['F']="Wipers, energy, detergents; a coating that only repels dust or water without drops rolling off; merely steeper mounting."
O['T25']['G']="Required: one rigid shape that makes a slow, stable fall plausible: either a wing or blades with offset weight that spins by itself, or a high-drag or gliding shape with the electronics placed for stability. Drifting with the wind need not be mentioned."
O['T25']['F']="Parachute, motors, moving or folding parts, balloons; only padding; a shape with no reason why it falls slowly."
O['T32']['G']="Required: a fixed angle that is about 137.5 or 222.5 degrees, or is derived from the golden angle or golden ratio, or is explicitly an irrational fraction of the full circle. A reason that directions then do not repeat, or that gaps are filled, is enough."
O['T33']['G']="Required: (1) the device at the front releases a substance (or creates another water property) whose level falls along the row toward the rear; (2) each robot chooses red, white or blue from the high, middle or low level it measures. Exact limits and the cause of the decrease need not be stated."
O['T37']['G']="Required: the two cables pull the joint in opposite directions through the springs, and pulling both more strongly at the same time makes the joint stiff without changing the angle, while relaxing both makes it soft. How the angle itself is set need not be mentioned."
ch=[i for i in O if O[i]!=old[i]]; pc=[i for i in O if O[i]['P']!=old[i]['P']]; print(len(ch),ch,'problem text changed:',pc)
json.dump(X,open('bank3.json','w'),indent=1); json.dump(pc,open('regen.json','w'))
t='# 改写后的 12 题\n\n'
for i in ch: t+=f"## {i}\n**Problem** {O[i]['P']}\n\n**Pass requires** {O[i]['G']}\n\n**Fails if** {O[i]['F']}\n\n**Source text** {O[i]['S']}\n\n**Role correspondence (given to the model in one condition)** {O[i]['R']}\n\n"
open('../../round3/review/items.md','w').write(t)
open('../../round3/review/README.md','w').write('''# 复查说明
12 道题因表述有歧义而改写。只读本文件夹的 items.md。请检查每题：
- 两位称职的评分者按现在的要点还会不会判得不同？哪类回答会引起分歧？
- 题目、要点、角色对应是否互相矛盾，有没有物理或逻辑错误？题目有没有直接泄露答案？
- 要点有没有漏掉可行的方案，或放过行不通的方案？
写 review.json：{"T02":{"ok":true/false,"problem":"","fix":"可直接替换的英文"},...}。只报会改变判定的问题，不挑文字风格。
评分时统一使用这条规则：Pass requires 中标为 Required 的每一项都必须在回答中写明或能从所写内容直接推出；标为 optional 或 not required 的缺了不扣分；写出的关键步骤若错误或互相矛盾则不通过。这条规则若有问题也请指出。
''')
# ---- after independent re-check: rubric wording only, problem texts unchanged ----
def G(i,a,b): assert O[i]['G'].count(a)==1,(i,a); O[i]['G']=O[i]['G'].replace(a,b)
G('T02','swells, shrinks or bends with humidity (not temperature), and this movement itself closes','swells, shrinks, bends or becomes heavier because it takes up moisture from the air (not because of temperature or rain), and this change itself closes')
O['T05']['G']="Required: the transmitted pitch is adjusted according to the current speed, or continuously corrected from the pitch of the echo, so that the echo stays at 80 kilohertz. The direction (lower) need not be stated, but if it is stated it must be right. How the echo is first found need not be mentioned."
O['T09']['G']+=" Keeping the rate at or below a fixed limit during the whole descent passes, and so does thrust that is continuously set in proportion to the image rate. A general statement such as \"more thrust when the pattern grows faster\", with no target, limit or proportional rule, fails."
O['T10']['G']+=" Continuously steering away from the faster side passes even if equal speeds are not mentioned."
O['T15']['G']+=" A water-repellent coating without mention of roughness, or even described as smooth, passes if the answer says that drops roll or run off and take the dust with them."
G('T22','within a time window of roughly 2 to 30 seconds','within a limited time window (words such as "within a short time" or "within a few seconds" are enough; a stated number must lie between 1 and 60 seconds)')
O['T25']['G']="Required: one rigid shape and a reason why it falls slowly: either it spins by itself like a maple seed or rotor, or it has a large area, high drag or lift. For a high-drag or gliding shape the position of the electronics must be stated (e.g. bottom, centre or nose), but stability need not be discussed. Naming a maple-seed shape that spins implies the offset weight. Drifting with the wind need not be mentioned."
O['T29']['G']+=" For the second part, \"prevents supercooling\", \"freezing starts before the water is deeply cooled\" or \"ice grows gradually from the object instead of suddenly everywhere\" is enough; a temperature need not be given."
O['T32']['G']="Required: a fixed angle of about 137.5 or 222.5 degrees, or one derived from the golden angle or golden ratio; no reason is needed. Also passes, by convention: an unspecified angle that is an irrational fraction of the circle, or that never fits evenly into the circle however many turns are made, if the answer says that directions never repeat or that gaps are filled."
O['T32']['F']="Any other specific angle, even if it is irrational (e.g. 1 radian); an angle that merely does not divide 360 (e.g. 7 or 37 degrees); variable angles; an angle that depends on a known number of pictures; no specific angle or rule."
O['T37']['G']="Required: the two cables pull the joint in opposite directions, and pulling both more strongly at the same time makes the joint stiff without changing the angle. The springs need not be mentioned, since the problem provides them. That less pull makes the joint soft may be implied. How the angle itself is set need not be mentioned."
json.dump(X,open('bank3.json','w'),indent=1)
