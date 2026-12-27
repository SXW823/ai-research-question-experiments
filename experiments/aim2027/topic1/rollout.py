"""导出公开 ACT 策略的动作块。
用法: python rollout.py <权重目录> <lerobot源码目录> transfer_cube|insertion <重规划间隔h> <起始种子> <个数> <输出.npz>
需要 torch, torchvision, mujoco 3.3.3, dm_control 1.0.31, gym-aloha 0.1.5, safetensors, einops；MUJOCO_GL=osmesa"""
import sys, types, time, numpy as np, torch
from pathlib import Path
from safetensors.torch import load_file
W,SRC,TASK,h,s0,n,out=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
torch.set_num_threads(1)
# 只取 ACT 网络本体, 用占位模块代替 lerobot 其余依赖
def mod(name,**k):
    m=types.ModuleType(name); m.__path__=[]; m.__dict__.update(k); sys.modules[name]=m
for p in ('lerobot','lerobot.policies','lerobot.policies.act','lerobot.utils'): mod(p)
mod('lerobot.utils.constants',ACTION='action',OBS_ENV_STATE='observation.environment_state',OBS_IMAGES='observation.images',OBS_STATE='observation.state')
mod('lerobot.policies.pretrained',PreTrainedPolicy=torch.nn.Module); mod('lerobot.policies.act.configuration_act',ACTConfig=object)
code=(Path(SRC)/'lerobot/policies/act/modeling_act.py').read_text(); M=types.ModuleType('lerobot.policies.act.modeling_act'); M.__package__='lerobot.policies.act'; sys.modules[M.__name__]=M
exec(compile(code,'modeling_act.py','exec'),M.__dict__)
import json
c=json.load(open(f'{W}/{TASK}/config.json')); c['pretrained_backbone_weights']=None
cfg=types.SimpleNamespace(**c); F=lambda *s:types.SimpleNamespace(shape=s)
cfg.robot_state_feature=F(14);cfg.env_state_feature=None;cfg.action_feature=F(14);cfg.image_features={'observation.images.top':F(3,480,640)}
net=M.ACT(cfg); sd={k[6:]:v for k,v in load_file(f'{W}/{TASK}/model.safetensors').items() if k.startswith('model.')}
print('权重',net.load_state_dict(sd,strict=True)); net.eval()
st=load_file(f'{W}/{TASK}/policy_preprocessor_step_3_normalizer_processor.safetensors')
def policy(img,q):
    x=(torch.from_numpy(img.copy()).permute(2,0,1).float()/255-st['observation.images.top.mean'])/st['observation.images.top.std']
    s=(torch.from_numpy(q).float()-st['observation.state.mean'])/st['observation.state.std']
    with torch.inference_mode(): a=net({'observation.images':[x[None]],'observation.state':s[None]})[0][0]
    return (a*st['action.std']+st['action.mean']).numpy()
import gym_aloha.tasks.sim as S, gymnasium as gym, collections
def obs(self,ph): return collections.OrderedDict(qpos=self.get_qpos(ph),images={'top':np.zeros((1,1,3),np.uint8)})   # 只在重规划时渲染
S.BimanualViperXTask.get_observation=obs
env=gym.make({'transfer_cube':'gym_aloha/AlohaTransferCube-v0','insertion':'gym_aloha/AlohaInsertion-v0'}[TASK],obs_type='pixels_agent_pos',max_episode_steps=10**6,disable_env_checker=True).unwrapped
NS=400; C=[];Q=[];A=[];R=[];t0=time.time()
for sd_ in range(s0,s0+n):
    o,_=env.reset(seed=sd_); ch=[];qs=[];ac=[];rw=[]
    for t in range(NS):
        if t%h==0: ch.append(policy(env._env.physics.render(height=480,width=640,camera_id='top'),o['agent_pos']))
        a=ch[-1][t%h]; o,r,*_=env.step(a); qs.append(o['agent_pos']);ac.append(a);rw.append(r)
    C.append(ch);Q.append(qs);A.append(ac);R.append(rw)
    np.savez_compressed(out,chunks=np.array(C,np.float32),qpos=np.array(Q,np.float32),action=np.array(A,np.float32),reward=np.array(R),h=h,seed0=s0)
print(TASK,'h',h,'回合',n,'成功率 %.2f'%(np.array(R).max(1)==4).mean(),'每回合 %.1f s'%((time.time()-t0)/n))
