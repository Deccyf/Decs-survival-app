# adds real skin, eye and hair detail to faces, lining them up from where the 3D scene says they are
import sys,types,math,importlib.util,numpy as np,torch,cv2
def stub():
    for n in ('basicsr','basicsr.archs','basicsr.archs.arch_util','basicsr.utils','basicsr.utils.registry'): sys.modules.setdefault(n,types.ModuleType(n))
    sys.modules['basicsr.archs.arch_util'].default_init_weights=lambda *a,**k:None
    class R:
        def register(s,*a): return (lambda c:c)
    sys.modules['basicsr.utils.registry'].ARCH_REGISTRY=R()
stub()
import importlib.metadata as md,os
B=str(md.distribution('gfpgan').locate_file('gfpgan/archs/'))
def load(name,f): s=importlib.util.spec_from_file_location(name,f);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
pk=types.ModuleType('ga');pk.__path__=[B];sys.modules['ga']=pk
load('ga.stylegan2_clean_arch',B+'/stylegan2_clean_arch.py');G=load('ga.gfpganv1_clean_arch',B+'/gfpganv1_clean_arch.py')
NET=None
def net():
    global NET
    if NET is None:
        NET=G.GFPGANv1Clean(out_size=512,num_style_feat=512,channel_multiplier=2,decoder_load_path=None,fix_decoder=False,num_mlp=8,input_is_latent=True,different_w=True,narrow=1,sft_half=True);NET.load_state_dict(torch.load('/home/claude/ext/fx/gfp.pt',map_location='cpu',weights_only=True),strict=True);NET.eval()
    return NET
TPL=np.array([[192.98138,239.94708],[318.90277,240.1936],[256.63416,314.01935],[201.26117,371.41043],[313.08905,371.15118]],np.float32)
def fix(img,pts,k=.85,weight=.5):
    """img: BGR uint8. pts: eyes (left in picture first), nose, mouth corners"""
    M,_=cv2.estimateAffinePartial2D(np.float32(pts),TPL,method=cv2.LMEDS);f=cv2.warpAffine(img,M,(512,512),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);x=torch.from_numpy(f[:,:,::-1].astype(np.float32).transpose(2,0,1).copy()/127.5-1)[None]
    with torch.no_grad(): y=net()(x,return_rgb=False,weight=weight)[0][0]
    y=((y.clamp(-1,1).numpy().transpose(1,2,0)[:,:,::-1]+1)*127.5).astype(np.float32);y+=cv2.GaussianBlur(f.astype(np.float32),(0,0),24)-cv2.GaussianBlur(y,(0,0),24)
    m=np.zeros((512,512),np.float32);cv2.ellipse(m,(256,300),(150,195),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),22)*k;I=cv2.invertAffineTransform(M);h,w=img.shape[:2];sc=math.hypot(M[0,0],M[0,1]);yy=cv2.GaussianBlur(y,(0,0),max(.01,sc*.35)) if sc>1.2 else y;b=cv2.warpAffine(yy,I,(w,h),flags=cv2.INTER_LINEAR);a=cv2.warpAffine(m,I,(w,h))[:,:,None];return np.clip(img*(1-a)+b*a,0,255).astype(np.uint8)
