# The picture studio: scanned models and materials, captured light, a real camera. Metres; x right, y up, z towards the camera.
import bpy,sys,os,json,math,subprocess,functools,glob,time
import numpy as np
from mathutils import Vector,Matrix
sys.path.insert(0,'/home/claude/render5')
from mh import *
PH='/home/claude/ext/ph/';IDX=json.load(open(PH+'idx.json'));PHT=os.path.realpath(PH)
def fetch(name,pat=None):
    """gets one asset out of the library and returns its files"""
    e=IDX[name];f=[x for x in e['f'] if pat is None or pat(x)];need=[x for x in f if not os.path.exists(f"{PH}{e['r']}/{x}")]
    if need:
        if not os.path.exists(PH+e['r']+'/.git'):   # first use of this library: take its file list, and only the files we ask for
            q=PH+e['r'];subprocess.run(['git','clone','-q','--filter=blob:none','--no-checkout','https://github.com/zuujis-cc0/'+e['r'],q+'.tmp%d'%os.getpid()],check=True);subprocess.run(['git','update-ref','--no-deref','HEAD',json.load(open(os.path.dirname(os.path.abspath(__file__))+'/pins.json'))[e['r']]],cwd=q+'.tmp%d'%os.getpid(),check=True)
            try: os.rename(q+'.tmp%d'%os.getpid(),q)
            except OSError: pass
        for t in range(30):
            r=subprocess.run(['git','checkout','-q','HEAD','--',*need],cwd=PH+e['r'],capture_output=True,text=True,env={**os.environ,'GIT_TERMINAL_PROMPT':'0'})
            if r.returncode==0: break
            time.sleep(1.5)
        else: raise Exception(name+': '+r.stderr[-300:])
    return [f"{PH}{e['r']}/{x}" for x in f]
def lin(c): c=np.asarray(c,float);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def hx(c): c=c.lstrip('#');c=''.join(q*2 for q in c) if len(c)==3 else c;return np.array([int(c[i:i+2],16)/255 for i in(0,2,4)])
def B(v): return (v[0],-v[2],v[1])          # studio axes to Blender axes
def BV(V): V=np.asarray(V,float);return np.stack([V[:,0],-V[:,2],V[:,1]],1)
def img(f,data=False):
    k=f+('#' if data else '')
    for i in bpy.data.images:
        if i.get('k')==k: return i
    i=bpy.data.images.load(f);i['k']=k
    if data: i.colorspace_settings.name='Non-Color'
    return i
class Mat:
    def __init__(s,name='m'):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.nt=s.m.node_tree;s.b=s.nt.nodes['Principled BSDF'];s.I=s.b.inputs;s.L=s.nt.links.new
    def N(s,t,**k):
        n=s.nt.nodes.new(t)
        for a,v in k.items(): setattr(n,a,v)
        return n
    def tex(s,f,data=False,vec=None,box=False,ext='REPEAT',cubic=False):
        t=s.N('ShaderNodeTexImage');t.image=img(f,data);t.extension=ext;t.interpolation='Cubic' if cubic else 'Linear'
        if box: t.projection='BOX';t.projection_blend=.25
        if vec is not None: s.L(vec,t.inputs[0])
        return t
    def put(s,a,i):
        if isinstance(a,bpy.types.NodeSocket): s.L(a,i)
        else: i.default_value=(*a,1) if len(a)==3 else a
    def mix(s,a,c,f=1.,kind='MULTIPLY'):
        x=s.N('ShaderNodeMix',data_type='RGBA',blend_type=kind)
        if isinstance(f,bpy.types.NodeSocket): s.L(f,x.inputs[0])
        else: x.inputs[0].default_value=f
        s.put(a,x.inputs[6]);s.put(c,x.inputs[7]);return x.outputs[2]
    def co(s,kind='UV',scale=1.,rot=0):
        t=s.N('ShaderNodeTexCoord');m=s.N('ShaderNodeMapping');m.inputs['Scale'].default_value=(scale,)*3 if np.isscalar(scale) else scale;m.inputs['Rotation'].default_value=(0,0,math.radians(rot));s.L(t.outputs[kind],m.inputs[0]);return m.outputs[0]
    def noise(s,sc,det=3,ro=.5,vec=None): n=s.N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=ro;s.L(vec if vec is not None else s.co('Object'),n.inputs[0]);return n.outputs[0]
    def bump(s,h,st,dist,nr=None):
        b=s.N('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist;s.L(h,b.inputs['Height'])
        if nr is not None: s.L(nr,b.inputs['Normal'])
        return b.outputs[0]
    def nmap(s,f,vec=None,st=1.,box=False): x=s.tex(f,True,vec,box);n=s.N('ShaderNodeNormalMap');n.inputs[0].default_value=st;s.L(x.outputs[0],n.inputs[1]);return n.outputs[0]
    def rng(s,h,a,b,c,d,clamp=True): r=s.N('ShaderNodeMapRange');r.clamp=clamp;[r.inputs[i+1].default_value.__class__ and r.inputs[i+1].__setattr__('default_value',v) for i,v in enumerate((a,b,c,d))];s.L(h,r.inputs[0]);return r.outputs[0]
def texset(name,res='1k'):
    """files of a scanned material: colour, normal, roughness, displacement"""
    f=IDX[name]['f'];ph='/' + res + '/'
    if any(ph in x for x in f):
        g=lambda k:next((x for x in f if ph in x and k in x and x.endswith(('.jpg','.png'))),None);r={'c':g('_diff_') or g('_col_') or g('_col1_') or g('diff'),'n':g('nor_gl'),'r':g('_rough_'),'arm':g('_arm_'),'d':g('_disp_')}
    else:
        R=res.upper();g=lambda k:next((x for x in f if f'/{R}-JPG/' in x and x.endswith(k)),None);r={'c':g('_Color.jpg'),'n':g('_NormalGL.jpg'),'r':g('_Roughness.jpg'),'d':g('_Displacement.jpg'),'arm':None}
    w=[v for k,v in r.items() if v and not(k=='arm' and r['r'])];p={x[len(PH)+len(IDX[name]['r'])+1:]:x for x in fetch(name,lambda x:x in w)};return {k:p.get(v) for k,v in r.items() if v in p}
def scanned(name,size=1.,res='1k',tint=None,vec='Object',box=True,rough=None,nst=1.,rot=0,tf=1.,sat=None,bright=None,uvs=None):
    """a scanned material laid out at its real size. size: metres one tile covers"""
    t=texset(name,res);m=Mat(name);v=m.co(vec,1/size if uvs is None else uvs,rot);c=m.tex(t['c'],vec=v,box=box).outputs[0]
    if sat is not None or bright is not None: h=m.N('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=1 if sat is None else sat;h.inputs['Value'].default_value=1 if bright is None else bright;m.L(c,h.inputs['Color']);c=h.outputs[0]
    if tint is not None:
        bw=m.N('ShaderNodeRGBToBW');m.L(c,bw.inputs[0]);im=img(t['c']);mean=avg(t['c']);k=m.rng(bw.outputs[0],0,mean*2,0,2,False);c=m.mix(c,m.mix(k,tuple(lin(hx(tint)))),tf,'MIX')
    m.L(c,m.I['Base Color'])
    if t.get('r'): r=m.tex(t['r'],True,v,box).outputs[0];m.L(r,m.I['Roughness'])
    elif t.get('arm'): sp=m.N('ShaderNodeSeparateColor');m.L(m.tex(t['arm'],True,v,box).outputs[0],sp.inputs[0]);m.L(sp.outputs[1],m.I['Roughness'])
    if rough is not None:
        for l in list(m.I['Roughness'].links): m.nt.links.remove(l)
        m.I['Roughness'].default_value=rough
    if t.get('n'):
        if box: m.L(m.bump(m.tex(t['d'],True,v,box).outputs[0],.6*nst,.012*size) if t.get('d') else m.nmap(t['n'],v,nst,box),m.I['Normal'])
        else: m.L(m.nmap(t['n'],v,nst),m.I['Normal'])
    return m.m
@functools.lru_cache(None)
def avg(f): from PIL import Image;a=np.asarray(Image.open(f).convert('RGB').resize((64,64)),float)/255;return float((lin(a)@[.2126,.7152,.0722]).mean())
def flat(c,rough=.5,metal=0,coat=0,emit=0,trans=0,ior=1.45,alpha=1,sheen=0,sss=0):
    m=Mat();cc=tuple(lin(hx(c)));m.I['Base Color'].default_value=(*cc,1);m.I['Roughness'].default_value=rough;m.I['Metallic'].default_value=metal;m.I['Coat Weight'].default_value=coat;m.I['Transmission Weight'].default_value=trans;m.I['IOR'].default_value=ior;m.I['Alpha'].default_value=alpha;m.I['Sheen Weight'].default_value=sheen
    if sss: m.I['Subsurface Weight'].default_value=sss;m.I['Subsurface Radius'].default_value=(.01,.006,.004)
    if emit: m.I['Emission Color'].default_value=(*cc,1);m.I['Emission Strength'].default_value=emit
    return m.m
class Shot:
    def __init__(s,w=1200,h=840):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        s.S=bpy.context.scene;s.w,s.h=w,h;s.labels=[];s.t0=time.time();s.cam((0,1.3,3.2),(0,.7,0),40);s.expo=-.12;s.people=[]
    def cam(s,pos,to,lens=40,dof=None,fstop=4,roll=0):
        if not hasattr(s,'co'): c=bpy.data.cameras.new('c');s.co=bpy.data.objects.new('c',c);s.S.collection.objects.link(s.co);s.S.camera=s.co
        c=s.co.data;c.sensor_width=36;c.lens=lens;c.clip_start=.02;c.clip_end=2000;s.co.location=B(pos);d=Vector(B(to))-Vector(B(pos));q=d.to_track_quat('-Z','Y');s.co.rotation_euler=q.to_euler()
        if roll: s.co.rotation_euler.rotate_axis('Z',math.radians(roll))
        s.cpos,s.cto=np.array(pos,float),np.array(to,float)
        if dof is not None: c.dof.use_dof=True;c.dof.focus_distance=float(np.linalg.norm(np.array(dof)-np.array(pos)) if not np.isscalar(dof) else dof);c.dof.aperture_fstop=fstop
    def sky(s,name,strength=1.,rot=0,res='1k',show=True,back=None,tint=None):
        f=fetch(name,lambda x:x.endswith(res+'.hdr'))[0];w=bpy.data.worlds.new('w');s.S.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];t=nt.nodes.new('ShaderNodeTexEnvironment');t.image=bpy.data.images.load(f);c=nt.nodes.new('ShaderNodeTexCoord');m=nt.nodes.new('ShaderNodeMapping');m.inputs['Rotation'].default_value=(0,0,math.radians(rot));L=nt.links.new;L(c.outputs['Generated'],m.inputs[0]);L(m.outputs[0],t.inputs[0]);L(t.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=strength
        if back: # plain backdrop to the camera, captured light on everything else
            b2=nt.nodes.new('ShaderNodeBackground');b2.inputs[0].default_value=(*lin(hx(back)),1);lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMixShader');L(lp.outputs['Is Camera Ray'],mx.inputs[0]);L(bg.outputs[0],mx.inputs[1]);L(b2.outputs[0],mx.inputs[2]);L(mx.outputs[0],nt.nodes['World Output'].inputs[0])
    def area(s,pos,to,power,size=1.,c=(1,1,1),sy=None,spread=180):
        l=bpy.data.lights.new('l','AREA');l.energy=power;l.size=size;l.color=c;l.spread=math.radians(spread)
        if sy: l.shape='RECTANGLE';l.size_y=sy
        o=bpy.data.objects.new('l',l);o.location=B(pos);o.rotation_euler=(Vector(B(to))-Vector(B(pos))).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;s.S.collection.objects.link(o);return o
    def sun(s,frm,power=3,c=(1,.95,.86),ang=1.2):
        l=bpy.data.lights.new('s','SUN');l.energy=power;l.color=c;l.angle=math.radians(ang);o=bpy.data.objects.new('s',l);o.rotation_euler=(-Vector(B(frm))).to_track_quat('-Z','Y').to_euler();s.S.collection.objects.link(o)
    def point(s,pos,power,c=(1,.8,.55),r=.04): l=bpy.data.lights.new('p','POINT');l.energy=power;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=B(pos);s.S.collection.objects.link(o)
    def mesh(s,V,F,mat,uv=None,T=None,smooth=True,sub=0,solid=0,name='o',bevel=0):
        V=np.asarray(V,float);F=np.asarray(F);u=np.unique(F);ix=np.full(len(V),-1);ix[u]=np.arange(len(u));V=V[u];F=ix[F];tri=F[:,2]==F[:,3] if F.shape[1]==4 else np.zeros(len(F),bool);n=np.where(tri,3,F.shape[1]);st=np.concatenate([[0],np.cumsum(n)[:-1]]);keep=np.ones(F.shape,bool)
        if F.shape[1]==4: keep[tri,3]=False
        L=F[keep];me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',BV(V).astype(np.float32).ravel());me.loops.add(len(L));me.loops.foreach_set('vertex_index',L.astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',st.astype(np.int32))
        if uv is not None: l=me.uv_layers.new(name='u');l.data.foreach_set('uv',np.asarray(uv)[np.asarray(T)[keep]].astype(np.float32).ravel())
        me.update(calc_edges=True);me.validate()
        if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
        o=bpy.data.objects.new(name,me);me.materials.append(mat);s.S.collection.objects.link(o);o['ix']=0
        if solid: q=o.modifiers.new('s','SOLIDIFY');q.thickness=solid;q.offset=0
        if bevel: q=o.modifiers.new('b','BEVEL');q.width=bevel;q.segments=3
        if sub: q=o.modifiers.new('d','SUBSURF');q.levels=q.render_levels=sub
        return o
    def box(s,c,size,mat,rot=0,bevel=.004):
        x,y,z=np.array(size)/2;V=np.array([[a*x,b*y,d*z] for a in(-1,1) for b in(-1,1) for d in(-1,1)])@RY(rot).T+np.array(c);return s.mesh(V,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],mat,smooth=False,bevel=bevel)
    def floor(s,mat,y=0,size=12,c=(0,0),cut=None):
        x,z=c;return s.mesh([[x-size,y,z-size],[x+size,y,z-size],[x+size,y,z+size],[x-size,y,z+size]],[[3,2,1,0]],mat,smooth=False)
    def wall(s,mat,x0,x1,z,h=2.6,hole=None,y0=0,axis='z',th=.12):
        """a wall facing the camera at depth z, with an optional window hole (x0,x1,y0,y1)"""
        R=[(x0,x1,y0,h)] if not hole else [(x0,hole[0],y0,h),(hole[1],x1,y0,h),(hole[0],hole[1],y0,hole[2]),(hole[0],hole[1],hole[3],h)]
        for a,b,c,d in R:
            if b-a<1e-4 or d-c<1e-4: continue
            p=((a+b)/2,(c+d)/2);s.box((p[0],p[1],z-th/2) if axis=='z' else (z-th/2 if th>0 else z+abs(th)/2,p[1],p[0]),(b-a,d-c,th) if axis=='z' else (abs(th),d-c,b-a),mat,bevel=0)
    def model(s,name,pos=(0,0,0),rot=0,scale=1.,size=None,res='1k',tilt=0,roll=0,tint=None,on=True,only=None,hide=None,origin='foot',name2=None):
        """puts a scanned model in the shot. size: make its longest side this many metres. Stands on pos."""
        fs=fetch(name,lambda x:f'/{res}/' in x or f'-{res.upper()}-' in x and x.endswith(('.obj','.mtl','.jpg','.png')));g=next((f for f in fs if f.endswith('.gltf')),None);b4=set(bpy.data.objects)
        if g: bpy.ops.import_scene.gltf(filepath=g)
        else: bpy.ops.wm.obj_import(filepath=next(f for f in fs if f.endswith('.obj')))
        new=[o for o in bpy.data.objects if o not in b4];ms=[o for o in new if o.type=='MESH']
        if only is not None: 
            for o in ms:
                if not only(o.name): bpy.data.objects.remove(o)
            new=[o for o in bpy.data.objects if o not in b4];ms=[o for o in new if o.type=='MESH']
        bpy.context.view_layer.update();P=np.array([list(o.matrix_world@Vector(c)) for o in ms for c in o.bound_box]);lo,hi=P.min(0),P.max(0)
        if size: scale=size/max(hi-lo)
        ctr=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2] if origin=='foot' else (lo[2]+hi[2])/2));M=Matrix.Translation(B(pos))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Scale(scale,4)@Matrix.Translation(-ctr)
        for o in new:
            if o.parent is None: o.matrix_world=M@o.matrix_world
        bpy.context.view_layer.update();s.last=ms;s.dim=(hi-lo)*scale;return ms
    def dims(s,name,res='1k'):
        ms=s.model(name,res=res);d=s.dim
        for o in list(ms): bpy.data.objects.remove(o)
        return d
    def render(s,out,spp=48,w=None,look='AgX - Medium High Contrast',noise=.055,threads=0,bounces=12):
        R=s.S.render;R.engine='CYCLES';C=s.S.cycles;C.device='CPU';C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=noise;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_quality='HIGH';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.max_bounces=bounces;C.diffuse_bounces=3;C.glossy_bounces=3;C.transmission_bounces=12;C.transparent_max_bounces=32;C.sample_clamp_indirect=6;C.caustics_reflective=False;C.caustics_refractive=False;C.blur_glossy=.6;C.use_light_tree=True
        k=(w or s.w)/s.w;R.resolution_x,R.resolution_y=int(s.w*k),int(s.h*k);R.resolution_percentage=100;R.threads_mode='FIXED' if threads else 'AUTO';R.threads=threads or int(os.environ.get('THREADS','2'));v=s.S.view_settings;v.view_transform='AgX';v.look=look;v.exposure=s.expo;R.image_settings.file_format='PNG';R.filepath=out;R.use_persistent_data=False
        b=time.time();bpy.ops.render.render(write_still=True);print('SHOT',os.path.basename(out),'build',round(b-s.t0,1),'render',round(time.time()-b,1),flush=True)
    def px(s,p):   # where a point lands in the 200 x 140 drawing space, for labels
        from bpy_extras.object_utils import world_to_camera_view as f
        q=f(s.S,s.co,Vector(B(p)));return q.x*200,(1-q.y)*140
