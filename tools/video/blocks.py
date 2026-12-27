"""Software renderer for Minecraft blocks: {(x, y, z): (id, data)} to an image. It reads the textures from the 1.12.2 client jar."""
import zipfile,io,math,os
import numpy as np
from PIL import Image
Z=zipfile.ZipFile(os.environ['MC_JAR'])
T={}
SHULKER=219
def tex(n):
    if n.startswith('shulker') and n not in T:  # lid over base, from the entity texture
        e=np.asarray(Image.open(io.BytesIO(Z.read('assets/minecraft/textures/entity/shulker/shulker_purple.png'))).convert('RGBA')).astype(float)/255
        T[n]=np.concatenate([e[16:28,:16],e[48:52,:16]]);T['shulker_top']=e[:16,16:32]
    if n not in T:T[n]=np.asarray(Image.open(io.BytesIO(Z.read(f'assets/minecraft/textures/blocks/{n}.png'))).convert('RGBA')).astype(float)/255
    return T[n]
SH={'u':1,'d':.5,'n':.8,'s':.8,'e':.6,'w':.6}
def box(q,x0,y0,z0,x1,y1,z1,top,side,skip='',uv=None,tint=(1,1,1)):
    # each quad: origin, u vector, v vector (v goes down the texture), texture, uv rect in pixels, shade
    a=lambda f,o,u,v,t,r:q.append((o,u,v,t,r,SH[f],tint)) if f not in skip else None
    dx,dy,dz=x1-x0,y1-y0,z1-z0;b=lambda v:v-math.floor(v) if v%1 else 0.
    U=lambda c,l:(16*b(c),16*l);bx,by,bz=math.floor(x0),math.floor(y0),math.floor(z0)
    hx,hz=16*(x0-bx),16*(z0-bz);vt=16*(1-(y1-by));full=uv
    R=lambda f,r:(full or{}).get(f,r)
    a('u',(x0,y1,z0),(dx,0,0),(0,0,dz),top,R('u',(hx,hz,16*dx,16*dz)));a('d',(x0,y0,z0),(dx,0,0),(0,0,dz),top,R('d',(hx,hz,16*dx,16*dz)))
    a('s',(x0,y1,z1),(dx,0,0),(0,-dy,0),side,R('s',(hx,vt,16*dx,16*dy)));a('n',(x1,y1,z0),(-dx,0,0),(0,-dy,0),side,R('n',(hx,vt,16*dx,16*dy)))
    a('e',(x1,y1,z1),(0,0,-dz),(0,-dy,0),side,R('e',(hz,vt,16*dz,16*dy)));a('w',(x0,y1,z0),(0,0,dz),(0,-dy,0),side,R('w',(hz,vt,16*dz,16*dy)))
def quads(B):
    q=[];tag=[];g=lambda p:B.get(p,(0,0))[0];full=lambda p:g(p) in(159,5,84,SHULKER)
    for(x,y,z),(i,m)in B.items():
        tag+=[tag_]*(len(q)-len(tag)) if q else [];tag_=(x,y,z)
        if i in(159,5,84,SHULKER):
            n={159:'hardened_clay_stained_cyan',5:'planks_oak',84:'jukebox_side',SHULKER:'shulker_side'}[i];t={84:'jukebox_top',SHULKER:'shulker_top'}.get(i,n)
            sk=''.join(f for f,d in dict(u=(0,1,0),d=(0,-1,0),n=(0,0,-1),s=(0,0,1),e=(1,0,0),w=(-1,0,0)).items() if full((x+d[0],y+d[1],z+d[2])))
            box(q,x,y,z,x+1,y+1,z+1,t,n,sk)
        elif i==44:box(q,x,y+.5,z,x+1,y+1,z+1,'stone_slab_top','stone_slab_side')
        elif i==55:
            f=m/15;c=(f*.6+(.4 if m else .3),max(0,f*f*.7-.5),max(0,f*f*.6-.7));h=y+1/64;con={}
            up=not full((x,y+1,z))
            for k,(a,b)in dict(e=(1,0),w=(-1,0),s=(0,1),n=(0,-1)).items():
                p=(x+a,y,z+b);w=g(p)
                side=w in(55,69) or(w in(149,150) and k in'ns') or(not full(p) and g((x+a,y-1,z+b))==55)
                top=up and(full(p) or w==44) and g((x+a,y+1,z+b))==55
                if side or top:con[k]=top
            E,W,S_,N=(k in con for k in'ewsn')
            O=lambda t,r,o,u,v,s=1:q.append((o,u,v,t,r,s,c))
            if not((E or W)and not(S_ or N)) and not((S_ or N)and not(E or W)):O('redstone_dust_dot',(0,0,16,16),(x,h,z),(1,0,0),(0,0,1))
            if E or W:
                a,b=(0,1) if not(S_ or N) else(0 if W else .5,1 if E else .5);O('redstone_dust_line1',(0,16*a,16,16*(b-a)),(x+a,h+.001,z),(0,0,1),(b-a,0,0))
            if S_ or N:
                a,b=(0,1) if not(E or W) else(0 if N else .5,1 if S_ else .5);O('redstone_dust_line0',(0,16*a,16,16*(b-a)),(x,h+.002,z+a),(1,0,0),(0,0,b-a))
            for k,t in con.items():
                if t:
                    e=.98 if k in'es' else .02
                    if k in'ew':O('redstone_dust_line0',(0,0,16,16),(x+e,y+1,z),(0,0,1),(0,-1,0),.8)
                    else:O('redstone_dust_line0',(0,0,16,16),(x,y+1,z+e),(1,0,0),(0,-1,0),.8)
        elif i in(149,150):
            on=m&8;f=m&3;n='comparator_on' if on else'comparator_off';o,u,v={0:((x,z),(1,0),(0,1)),2:((x+1,z+1),(-1,0),(0,-1)),1:((x+1,z),(0,1),(-1,0)),3:((x,z+1),(0,-1),(1,0))}[f]
            box(q,x,y,z,x+1,y+.125,z+1,'stone_slab_top','stone_slab_side','u');q.append(((o[0],y+.125,o[1]),(u[0],0,u[1]),(v[0],0,v[1]),n,(0,0,16,16),1,(1,1,1)))
            for a,b,l in((8,3,on),(5,12,on),(11,12,on)):
                px,pz=o[0]+(u[0]*a+v[0]*b)/16,o[1]+(u[1]*a+v[1]*b)/16;t='redstone_torch_on' if l else'redstone_torch_off'
                r={'u':(7,6,2,2)};r.update({k:(7,6,2,5) for k in'nsew'});box(q,px-1/16,y+.125,pz-1/16,px+1/16,y+7/16,pz+1/16,t,t,'d',r)
        elif i==69:
            k,on=m&7,m&8;P=1/16
            r={'u':(7,6,2,2)};r.update({f:(7,6,2,10) for f in'nsew'})
            def stick(o,d):  # thin rod from o along d
                d=np.array(d,float);o=np.array(o,float);L=np.linalg.norm(d);n=d/L;a=np.cross(n,(0,0,1) if abs(n[2])<.9 else(1,0,0));a/=np.linalg.norm(a);b=np.cross(n,a);w=P
                for s,p in((a,b),(-a,b),(b,a),(-b,a)):q.append((tuple(o+d+s*w-p*w),tuple(p*2*w),tuple(-d),'lever',(7,6,2,10),.65+.35*max(0,s[1]),(1,1,1)))
                q.append((tuple(o+d-a*w-b*w),tuple(a*2*w),tuple(b*2*w),'lever',(7,6,2,2),1,(1,1,1)))
            if k in(5,6):
                w,l=(3,4) if k==5 else(4,3);box(q,x+.5-l*P,y,z+.5-w*P,x+.5+l*P,y+3*P,z+.5+w*P,'cobblestone','cobblestone','d');s=.42 if on else -.42;stick((x+.5,y+.05,z+.5),(0,.5,s) if k==5 else(s,.5,0))
            elif k==1:box(q,x,y+.25,z+.5-3*P,x+3*P,y+.75,z+.5+3*P,'cobblestone','cobblestone','w');stick((x+.05,y+.5,z+.5),(.5,-.42 if on else .42,0))
    return q,tag+[tag_]*(len(q)-len(tag))
def render(B,s,yaw=-52,pitch=32,ss=2,only=None,box_=None,raw=False):
    """Return the image and a function from a block position to its pixel. only keeps some blocks, box_ fixes the frame, raw gives arrays for recolour."""
    S=s*ss;ya,pi=math.radians(yaw),math.radians(pitch)
    # camera looks from +x +z (south-east) and above
    r=np.array([math.cos(ya),0,-math.sin(ya)*-1]);r=np.array([-math.sin(ya)*0+math.cos(ya),0,math.sin(ya)]);f=np.array([math.sin(ya)*math.cos(pi),-math.sin(pi),-math.cos(ya)*math.cos(pi)]);u=np.cross(r,f)
    if u[1]<0:u=-u
    q,tag=quads(B);P=np.array([(p[0]+a,p[1]+b,p[2]+d) for p in box_ or B for a in(0,1) for b in(0,1) for d in(0,1)],float);X=P@r;Y=-(P@u);x0,y0=X.min(),Y.min();W=int((X.max()-x0)*S)+2;H=int((Y.max()-y0)*S)+2
    img=np.zeros((H,W,3));al=np.zeros((H,W));zb=np.full((H,W),1e9);ids=np.full((H,W),-1);keys={p:n for n,p in enumerate(B)}
    for(o,U,V,t,rc,sh,tn),tg in zip(q,tag):
        if only and not only(tg):continue
        if raw:tn=(1,1,1)
        U,V,o=np.array(U,float),np.array(V,float),np.array(o,float)
        A=np.array([[U@r,V@r],[-(U@u),-(V@u)]])*S;det=np.linalg.det(A)
        if abs(det)<1e-6:continue
        p=np.array([(o@r-x0)*S,(-(o@u)-y0)*S]);cs=np.array([p,p+A[:,0],p+A[:,1],p+A[:,0]+A[:,1]]);a,b=np.floor(cs.min(0)).astype(int),np.ceil(cs.max(0)).astype(int)+1
        a=np.maximum(a,0);b=np.minimum(b,(W,H))
        if (b<=a).any():continue
        gx,gy=np.meshgrid(np.arange(a[0],b[0])+.5-p[0],np.arange(a[1],b[1])+.5-p[1]);I=np.linalg.inv(A);uu=I[0,0]*gx+I[0,1]*gy;vv=I[1,0]*gx+I[1,1]*gy
        k=(uu>=0)&(uu<1)&(vv>=0)&(vv<1);tx=tex(t);h=tx.shape[1]/16;ix=np.clip(((rc[0]+uu*rc[2])*h).astype(int),0,tx.shape[1]-1);iy=np.clip(((rc[1]+vv*rc[3])*h).astype(int),0,tx.shape[1]-1)
        col=tx[iy,ix];z=o@f+uu*(U@f)+vv*(V@f);sl=(slice(a[1],b[1]),slice(a[0],b[0]));k&=(col[...,3]>.1)&(z<zb[sl])
        img[sl][k]=(col[...,:3]*np.array(tn)*sh)[k];zb[sl][k]=z[k];ids[sl][k]=keys[tg];al[sl][k]=1
    pt=lambda p:(((np.array(p,float)@r)-x0)*s,(-(np.array(p,float)@u)-y0)*s)
    if raw:return img,al,ids,pt
    e=np.zeros((H,W));w=max(1,ss//2)  # darken depth steps, so the layers can be told apart
    zz=np.where(al>0,zb,1e3)
    for ax in(0,1):
        for d in(w,-w):
            n=np.roll(zz,d,ax);e=np.maximum(e,((zz-n)>.6)&(al>0))
    img*=(1-.35*e)[...,None]
    im=np.dstack([img,al])*255;im=Image.fromarray(im.clip(0,255).astype('uint8'),'RGBA');return im.convert('RGBa').resize((W//ss,H//ss),Image.BOX).convert('RGBA'),pt
