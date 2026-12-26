import json; from zh20 import Z; from stats import acc
from openpyxl import Workbook; from openpyxl.styles import *; from openpyxl.worksheet.datavalidation import DataValidation
I={o['id']:o for o in json.load(open('bank/items.json'))}; ids=json.load(open('bank/review20.json')); RN=dict(NF='负反馈',PF='正反馈',RD='冗余',HC='分层控制',CI='竞争抑制',RA='有限资源分配')
S={(r['id'],r['wording'],r['cond']):acc(r['z']) for s in('dev','test') for r in map(json.loads,open(f'logs/s1_{s}.jsonl'))}
wb=Workbook(); w=wb.active; w.title='20题审阅'
H=['题号','集合','关系','你的判断','你的备注','题干（中文说明）','正确答案（关系对，用法对）','干扰项1（关系对，用错地方）','干扰项2（其他关系）','干扰项3（其他关系）','为什么选它','编题者的疑虑','模型无提示正确率（甲/乙措辞）','英文题干（甲版）','英文选项']
w.append(H)
for i in ids:
    o=I[i]; s,op,why,q=Z[i]; x=o['others']; w.append([i,'开发' if o['split']=='dev' else '测试',RN[o['rel']],None,None,s,op[0],op[1],f'【{RN[x[0]]}】{op[2]}',f'【{RN[x[1]]}】{op[3]}',why,q or '无',f"{S[i,'A','none']:.0%} / {S[i,'B','none']:.0%}",o['stemA'],'\n'.join(f'{n}：{o["opt"][k]}' for n,k in zip(['正确','干扰1','干扰2','干扰3'],['C','M',*x]))])
for c,wd in zip('ABCDEFGHIJKLMNO',[8,7,13,11,24,46,32,32,32,32,32,32,16,50,60]): w.column_dimensions[c].width=wd
F='Arial'
for r in w.iter_rows():
    for c in r: c.alignment=Alignment(wrap_text=True,vertical='top'); c.font=Font(name=F,size=10)
for c in w[1]: c.font=Font(name=F,size=10,bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3A5F'); c.alignment=Alignment(wrap_text=True,vertical='center')
for r in range(2,22):
    for c in 'DE': w[f'{c}{r}'].fill=PatternFill('solid',fgColor='FFF7D6')
    w.row_dimensions[r].height=150
dv=DataValidation(type='list',formula1='"接受,修改,剔除"',allow_blank=True); w.add_data_validation(dv); dv.add('D2:D21'); w.freeze_panes='D2'
wb.save('../../night1/report/20道审阅题.xlsx'); print('ok')
