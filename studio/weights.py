# Turns the official GFPGAN 1.4 file into a plain set of numbers. The reader only accepts tensors, nothing that could run.
import pickle,sys,types,collections,torch
OK={('collections','OrderedDict'):collections.OrderedDict,('torch._utils','_rebuild_tensor_v2'):torch._utils._rebuild_tensor_v2,('torch','FloatStorage'):torch.FloatStorage,('torch','LongStorage'):torch.LongStorage,('torch._utils','_rebuild_parameter'):torch._utils._rebuild_parameter}
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if (m,n) in OK: return OK[(m,n)]
        raise pickle.UnpicklingError(f'not allowed: {m}.{n}')
mod=types.ModuleType('safe');mod.Unpickler=U;mod.load=lambda f,**k:U(f,**k).load();mod.loads=lambda b,**k:U(__import__('io').BytesIO(b),**k).load();mod.UnpicklingError=pickle.UnpicklingError;mod.__name__='pickle'
d=torch.load(sys.argv[1],map_location='cpu',weights_only=False,pickle_module=mod);torch.save({k:v.detach().clone() for k,v in d['params_ema'].items()},sys.argv[2]);print(len(d['params_ema']),'arrays')
