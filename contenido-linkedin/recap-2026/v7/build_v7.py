import sys,os,subprocess
from PIL import Image,ImageOps,ImageEnhance,ImageDraw
import pillow_heif; pillow_heif.register_heif_opener()
S=sys.argv[1]; OUT=sys.argv[2]; MUS=sys.argv[3]; REPO=sys.argv[4]
W,H,FPS=1080,1920,30; BAR=110
idx=dict(l.split('\t') for l in open(S+'/recapfotos/thumb/index.txt').read().splitlines())
def X(n): return S+'/recapfotos/x/'+idx[str(n)]
def G(n): return '/tmp/claude-0/fotos-g/'+n+'.jpg'
def R(n): return REPO+'/fotos/'+n
WINE=Image.new('RGB',(W,H),(122,10,15))
def grade(im):
    g=ImageOps.grayscale(im); g=ImageEnhance.Contrast(g).enhance(1.15); g=ImageEnhance.Brightness(g.convert('RGB')).enhance(0.82)
    duo=Image.composite(g,g,Image.new('L',g.size,255))
    from PIL import ImageChops
    m=ImageChops.multiply(g,Image.new('RGB',g.size,(122,10,15)).point(lambda v:v) if False else Image.new('RGB',g.size,(190,120,122)))
    return Image.blend(g,m,0.75)
def grad(start,maxa):
    m=Image.new('L',(1,H));
    for y in range(H):
        f=y/H; a=0 if f<start else min(1,(f-start)/(0.82-start if 0.82>start else .1))
        m.putpixel((0,y),int(maxa*255*a))
    return m.resize((W,H))
GR_CARD=grad(0.40,1.0); GR_LIGHT=grad(0.55,0.85)
BLK=Image.new('RGB',(W,H),(20,20,20))
cache={}
def load(p,size=None):
    key=(p,size)
    if key in cache: return cache[key]
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    tw,th=size or (int(W*1.1),int(H*1.1))
    s=max(tw/im.width,th/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-tw)//2; y=(im.height-th)//2; im=grade(im.crop((x,y,x+tw,y+th)))
    cache[key]=im; return im
def kb(p,u,zin=True,size=None):
    tw,th=size or (W,H); b=load(p,(int(tw*1.1),int(th*1.1)))
    z=1.1-0.08*(u if zin else 1-u); cw,ch=int(tw*z/1.1*1.1*(1/1.1)*1.1/1.1),0
    cw=int(b.width/1.1*z); ch=int(b.height/1.1*z)
    x=(b.width-cw)//2; y=(b.height-ch)//2
    return b.crop((x,y,x+cw,y+ch)).resize((tw,th),Image.BILINEAR)
OV={}
def ov(k):
    if k not in OV: OV[k]=Image.open('ov/'+k+'.png').convert('RGBA')
    return OV[k]
def clipf(d,i,size):
    fs=sorted(os.listdir(S+'/v7/'+d)); f=fs[min(i,len(fs)-1)]
    im=Image.open(S+'/v7/'+d+'/'+f).convert('RGB')
    s=max(size[0]/im.width,size[1]/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.BILINEAR)
    x=(im.width-size[0])//2; y=(im.height-size[1])//2; return grade(im.crop((x,y,x+size[0],y+size[1])))
# ---- scenes: (dur, fn(u,t,fr)->(img,gradmask,overlays[(key,alpha)]))
def fade(t,dur,a=0.25):
    return max(0,min(1,t/a,(dur-t)/a))
SC=[]
def scene(d):
    def deco(fn): SC.append((d,fn)); return fn
    return deco
@scene(2.5)
def s1(u,t,d): return BLK.copy(),None,[('y2026',min(1,t/0.8)),('meta2026',min(1,t/0.8))]
@scene(4.0)
def s2(u,t,d): return kb(R('sandra-escenario-rojo-ia.png'),u),GR_CARD,[('meta2026',1),('open',fade(t,d,0.4))]
def montage(lst,words,meta,step):
    def fn(u,t,d):
        i=min(int(t/step),len(lst)-1); w=words[min(int(u*len(words)),len(words)-1)]
        return kb(lst[i],(t%step)/step),GR_LIGHT,[(meta,1),('w_'+w,1)]
    return fn
SC.append((5.0,montage([X(26),X(27),X(29),G('CDS_3430'),X(34),X(36),X(37),X(25),X(28),G('CDS_3435')],['Tarimas','Conferencias'],'meta2026',0.5)))
@scene(3.0)
def s4(u,t,d): return kb(R('sandra-udes-traje-rojo-jurgen.jpg'),u),GR_CARD,[('meta01',1),('ch1',fade(t,d,0.35))]
HALF=(H-2*BAR)//2
@scene(6.0)
def s5(u,t,d):
    fr=int(t*FPS); top=clipf('clip_p1' if t<3 else 'clip_p2',fr%90,(W,HALF))
    ph=[X(8),X(9),X(11),X(44),X(38),X(12)][min(int(t),5)]
    bot=kb(ph,t%1,size=(W,HALF))
    im=BLK.copy(); im.paste(top,(0,BAR)); im.paste(bot,(0,BAR+HALF))
    ImageDraw.Draw(im).rectangle((0,BAR+HALF-3,W,BAR+HALF+3),fill=(212,20,28))
    return im,GR_LIGHT,[('meta01',1),('w_Paneles',1)]
def grid(lst,n,meta,word,dur,extra=None):
    def fn(u,t,d):
        im=BLK.copy(); cw=W//n; ch=(H-2*BAR)//n
        shown=int(min(1,t/(dur*0.6))*len(lst))+1
        for k,p in enumerate(lst[:shown]):
            r,c=divmod(k,n); im.paste(load(p,(cw-6,ch-6)),(c*cw+3,BAR+r*ch+3))
        ovs=[(meta,1)]
        if word: ovs.append(('w_'+word,1))
        if extra and t>extra[1]: ovs.append((extra[0],min(1,(t-extra[1])/0.4)))
        return im,(GR_CARD if extra and t>extra[1] else GR_LIGHT),ovs
    return fn
SC.append((3.0,grid([X(7),X(10),X(13),X(14),X(43),X(42),X(49),X(52),X(33)],3,'meta01','Mentorías',3.0)))
@scene(3.0)
def s7(u,t,d): return kb(X(43),u),GR_CARD,[('meta02',1),('ch2',fade(t,d,0.35))]
SC.append((5.5,montage([X(30),X(45),X(17),X(19),X(16),X(46),X(48),R('equipo-intelligence-2026-08-11.jpg'),X(21),G('CDS_3448')],['Equipos','Colaboradores'],'meta02',0.55)))
@scene(3.0)
def s9(u,t,d): return kb(R('sandra-auditorio-caja-2026-08-12.jpg'),u),GR_CARD,[('meta03',1),('ch3',fade(t,d,0.35))]
@scene(2.4)
def s10(u,t,d): return clipf('clip_stage',int(t*FPS),(W,H)),GR_LIGHT,[('meta03',1),('w_Agentes',1)]
@scene(1.6)
def s11(u,t,d): return clipf('clip_room',int(t*FPS),(W,H)),GR_LIGHT,[('meta03',1),('w_Procesos',1)]
SC.append((5.0,montage([X(2),X(15),X(50),X(51),X(22),R('sandra-conferencia-caja-2026-08-12.jpg'),X(16),X(48),X(6),X(23)],['Talleres','Salas de juntas','Diplomados'],'meta03',0.5)))
ALL=[X(k) for k in [26,9,16,27,43,2,34,11,30,50,36,44,46,25,17,52]]
SC.append((4.0,grid(ALL,4,'meta03',None,2.0,('st',1.6))))
@scene(6.0)
def s14(u,t,d): return kb(X(27),u),GR_CARD,[('meta2027',1),('end',fade(t,d,0.5))]
@scene(6.0)
def s15(u,t,d): return BLK.copy(),None,[('logo',fade(t,d,0.6))]
total=sum(d for d,_ in SC); print('total',total)
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',MUS,
 '-filter_complex',f'[1:a]afade=t=in:d=0.3,afade=t=out:st={total-3}:d=3[a]','-map','0:v','-map','[a]','-t',str(total),
 '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
prev=None; starts=[]
acc=0
for si,(d,fn) in enumerate(SC):
    n=int(round(d*FPS))
    for f in range(n):
        t=f/FPS; u=f/max(1,n-1)
        im,gm,ovs=fn(u,t,d)
        if gm is not None: im=Image.composite(BLK,im,gm)
        im=im.convert('RGBA')
        for k,a in ovs:
            if a<=0: continue
            o=ov(k)
            if a<1: o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v,a=a:int(v*a)))
            im.alpha_composite(o)
        im=im.convert('RGB'); dr=ImageDraw.Draw(im); dr.rectangle((0,0,W,BAR),fill=(20,20,20)); dr.rectangle((0,H-BAR,W,H),fill=(20,20,20))
        if si in (3,6,8,12) and f<3: im=Image.blend(im,Image.new('RGB',(W,H),(212,20,28)),0.35*(1-f/3))
        if f<6 and prev is not None and si not in (2,7,11): im=Image.blend(prev,im,(f+1)/7)
        ff.stdin.write(im.tobytes())
        last=im
    prev=last
ff.stdin.close(); ff.wait(); print('ok',OUT)
