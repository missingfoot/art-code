import sys,json,base64,io;sys.path.insert(0,'.');from falrun import *
from PIL import Image,ImageFilter,ImageChops
import numpy as np
OUT='/home/user/art-code/painted-in-code/art/';os.makedirs(OUT,exist_ok=True)
names=sys.argv[1:] or ['harbour','peak','storm','abbey','madonna']
meta={}
for k in names:
    O=Image.open(f'fal2/{k}.png').convert('RGB');W,H=O.size
    import glob;Ls=[Image.open(f).convert('RGBA') for f in sorted(glob.glob(f'fal2/{k}_L*.png'))]
    B=Ls[0].convert('RGB').resize((W,H),Image.LANCZOS)
    On=np.asarray(O).astype(float);Bn=np.asarray(B).astype(float)
    sprites=[];M=np.zeros((H,W))
    for i,L in enumerate(Ls[1:],1):
        a=L.split()[3].point(lambda v:0 if v<40 else v).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v:0 if v<10 else v)
        an=np.asarray(a).astype(float)/255
        if (an>.5).sum()<W*H*.0005: continue
        diff=np.abs(On-Bn).mean(2)[an>.5].mean()
        if diff<14: print(k,i,'not removed from bg, skip',round(diff,1));continue
        bb=a.point(lambda v:255 if v>60 else 0).getbbox();pad=4
        x0,y0,x1,y1=max(0,bb[0]-pad),max(0,bb[1]-pad),min(W,bb[2]+pad),min(H,bb[3]+pad)
        sp=O.copy();sp.putalpha(a);sp=sp.crop((x0,y0,x1,y1));fn=f'{k}_s{i}.webp';sp.save(OUT+fn,quality=88,method=6)
        sprites.append({'f':fn,'x':x0/W,'y':y0/H,'w':(x1-x0)/W,'h':(y1-y0)/H,'cy':(y0+y1)/2/H,'cx':(x0+x1)/2/W,'bot':y1/H})
        M=np.maximum(M,an)
    Mi=Image.fromarray((M*255).astype('uint8')).filter(ImageFilter.MaxFilter(int(W*.012)//2*2+1)).filter(ImageFilter.GaussianBlur(W*.006))
    Mn=np.asarray(Mi).astype(float)[...,None]/255
    Bp=Image.fromarray((On*(1-Mn)+Bn*Mn).clip(0,255).astype('uint8'))
    Bp.save(OUT+f'{k}_bg.jpg',quality=84,optimize=True)
    buf=io.BytesIO();Bp.resize((W//2,H//2)).save(buf,'JPEG',quality=85)
    d=call('fal-ai/image-preprocessors/depth-anything/v2',{'image_url':'data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()})
    get(d['image']['url'],f'fal2/{k}_depth.png')
    D=Image.open(f'fal2/{k}_depth.png').convert('L').resize((W//2,H//2)).filter(ImageFilter.GaussianBlur(3))
    D.save(OUT+f'{k}_depth.jpg',quality=88)
    Dn=np.asarray(D.resize((W,H))).astype(float)/255
    for s in sprites:
        x0,y0=int(s['x']*W),int(s['y']*H);x1,y1=x0+int(s['w']*W),y0+int(s['h']*H)
        sa=np.asarray(Image.open(OUT+s['f']).split()[3]).astype(float)/255
        reg=Dn[y0:y0+sa.shape[0],x0:x0+sa.shape[1]];s['d']=round(float((reg*sa[:reg.shape[0],:reg.shape[1]]).sum()/max(1,sa.sum())),3)
    meta[k]={'w':W,'h':H,'sprites':sprites}
    print(k,W,H,[(s['f'],s['d']) for s in sprites],flush=True)
mp=OUT+'meta.json';old=json.load(open(mp)) if os.path.exists(mp) else {};old.update(meta);json.dump(old,open(mp,'w'),indent=1)
