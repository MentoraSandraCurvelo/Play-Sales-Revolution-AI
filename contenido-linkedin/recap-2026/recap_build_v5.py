import sys,os,subprocess,random
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
import pillow_heif; pillow_heif.register_heif_opener()
D=sys.argv[1]; OUT=sys.argv[2]; MUS=sys.argv[3]
W,H,FPS=1080,1920,30
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+'Inter-'+n+'.otf',s)
idx=dict(l.split('\t') for l in open(D+'/recapfotos/thumb/index.txt').read().splitlines())
lg=sorted(os.listdir(D+'/recapfotos/logis'))
def P(n): return D+'/recapfotos/x/'+idx[str(n)]
def L(n): return D+'/recapfotos/logis/'+lg[n]
def C(t): return D+'/comf/c_%s.jpg'%t
def V(n): return D+'/virt/pick/%s.jpg'%n
BLACK=(10,10,10); WHITE=(245,245,245); RED=(212,20,28)

# vignette + grain (precomputed)
vig=Image.radial_gradient('L').resize((int(W*1.4),int(H*1.4))).crop((int(W*.2),int(H*.2),int(W*.2)+W,int(H*.2)+H))
vig=vig.point(lambda v:int(max(0,(v-110))/145*255*0.35))  # 0 center -> 35% edges
random.seed(7)
grain=Image.effect_noise((W//2,H//2),40).resize((W,H)).convert('RGB')

def grade(im):
    im=ImageEnhance.Color(im).enhance(0.80); im=ImageEnhance.Contrast(im).enhance(1.10); return ImageEnhance.Brightness(im).enhance(0.95)
def finish(fr):
    fr=Image.composite(Image.new('RGB',(W,H),(0,0,0)),fr,vig)
    return Image.blend(fr,ImageChops.overlay(fr,grain),0.06)

S=1.06
cache={}
def base(p):
    if p in cache: return cache[p]
    im=grade(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))
    bw,bh=int(W*S),int(H*S)
    if im.width>im.height*0.8:  # horizontal: black bg, full width, centred y=560
        out=Image.new('RGB',(bw,bh),BLACK)
        fw=bw; fh=int(im.height*fw/im.width)
        out.paste(im.resize((fw,fh),Image.LANCZOS),(0,int(560*S)-fh//2))
    else:
        s=max(bw/im.width,bh/im.height); out=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
        x=(out.width-bw)//2; y=(out.height-bh)//2; out=out.crop((x,y,x+bw,y+bh))
    cache[p]=out; return out

def tracked(d,xy,txt,f,fill,track):
    x,y=xy
    for ch in txt:
        d.text((x,y),ch,font=f,fill=fill); x+=d.textlength(ch,font=f)+f.size*track
    return x
def twidth(d,txt,f,track): return sum(d.textlength(c,font=f)+f.size*track for c in txt)-f.size*track

def lower(pre,title,sub,month,dy=0,alpha=255):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for y in range(1180,H):
        t=(y-1180)/(H-1180); d.line([(0,y),(W,y)],fill=(0,0,0,int(200*t**1.6)))
    tx=Image.new('RGBA',(W,H),(0,0,0,0)); e=ImageDraw.Draw(tx)
    e.rectangle([96,1388+dy,144,1392+dy],fill=RED)
    tracked(e,(96,1408+dy),pre,font('SemiBold',26),RED,0.20)
    yy=1446+dy
    for line in title.split('\n'):
        tracked(e,(96,yy),line,font('Bold',72),WHITE,-0.02); yy+=84
    if sub: e.text((96,yy+6),sub,font=font('Regular',34),fill=(245,245,245,191))
    ty=max(1580,yy+70)+dy
    if month:
        for i in range(12):
            x=96+i*(984-96)/11; e.rectangle([x-1,ty,x+1,ty+16],fill=RED if i+1 in month else (245,245,245,64))
    if alpha<255: tx.putalpha(tx.getchannel('A').point(lambda v:v*alpha//255))
    return Image.alpha_composite(lay,tx)

def card_number(num,label,pre='IAM™ · RECAP 2026',small=None):
    im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
    tracked(d,(96,160),pre,font('Medium',24),(128,128,128),0.20)
    f=font('SemiBold',340 if len(num)<4 else 260)
    bb=d.textbbox((0,0),num,font=f); h=bb[3]-bb[1]
    y0=860-h//2
    if small: d.text((96,y0-90),small,font=font('Regular',48),fill=(204,204,204))
    tracked(d,(96,y0-bb[1]),num,f,WHITE,-0.05)
    d.rectangle([96,y0+h+40,192,y0+h+46],fill=RED)
    yy=y0+h+86
    for line in label.split('\n'):
        d.text((96,yy),line,font=font('Regular',48),fill=(204,204,204)); yy+=62
    tracked(d,(96,1760),'Sandra Curvelo · IAM™',font('Medium',24),(128,128,128),0.10)
    return im

segs=[]
def photo(p,dur,pre=None,title=None,sub=None,month=None,fade=True,hook=None): segs.append(dict(k='p',p=p,dur=dur,pre=pre,title=title,sub=sub,month=month,fade=fade,hook=hook))
def still(im,dur,fade=False): segs.append(dict(k='c',im=im,dur=dur,fade=fade))
def counter(target,label,small,dur): segs.append(dict(k='n',target=target,label=label,small=small,dur=dur,fade=False))

# --- HOOK (visible from frame 0)
photo(P(27),3.0,fade=False,hook=True)
# --- title cards
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
tracked(d,(96,160),'IAM™ · SANDRA CURVELO',font('Medium',24),(128,128,128),0.20)
tracked(d,(96,700),'RECAP',font('SemiBold',200),WHITE,-0.04)
tracked(d,(96,920),'2026',font('SemiBold',200),RED,-0.04)
d.rectangle([96,1180,192,1186],fill=RED)
d.text((96,1226),'Un año de IA que se mide',font=font('Regular',48),fill=(204,204,204))
still(im,2.5)
still(card_number('12','meses, 8 clientes y proyectos'),2.0)
# --- months (full year)
def chap(p,pre,t,s,m,extra):
    photo(p,2.3,pre,t,s,m)
    for q in extra: photo(q,1.0)
chap(L(0),'01 · ENERO','Grupo Logis','Así arrancamos 2026',[1],[])
chap(P(23),'02 · FEBRERO','ANATO 2026','Corferias, Bogotá',[2],[P(49)])
chap(P(26),'03 · MARZO','Mujeres Radiantes',None,[3],[P(29),P(52),P(25)])
chap(P(3),'04 · ABRIL','Diplomado de Gerencia','Universidad Popular del Cesar',[4],[P(2)])
chap(P(35),'04 · ABRIL','Área Andina','Liderazgo y gobernanza',[4],[P(34),P(36),P(37)])
chap(P(14),'05 · MAYO','Mujeres, Tecnología e IA',None,[5],[P(10),P(9),P(44),P(43)])
chap(P(19),'05 · MAYO','Universidad Autónoma\ndel Caribe',None,[5],[P(40)])
chap(P(16),'06 · JUNIO','Cesar Compite\ny Transforma','Competitividad territorial',[6],[P(46),P(45),P(51),P(50)])
chap(P(21),'07 · JULIO','Firmamos con Comfacesar',None,[7],[P(20)])
chap(V('red1_47'),'07 · JULIO A SEPTIEMBRE','Sesiones virtuales','IAM™ Ambassadors e IAM™ Intelligence',[7,8,9],[V('red1_4'),V('red2_003'),V('red2_027'),V('viv_020'),V('red2_033'),V('viv_036')])
chap(C('28.5'),'08 · AGOSTO A NOVIEMBRE','Comfacesar','IAM™ Intelligence en 18 áreas',[8,9,10,11],[C('30.5'),C('36.5'),C('42.5')])
# --- montage
for q in [P(27),P(23),P(35),V('red2_001'),P(14),P(16),V('red2_009'),C('36.5'),P(29),P(46)]: photo(q,0.45,fade=False)
# --- figures
counter(18,'áreas trabajando con IA',None,3.0)
counter(1100,'horas al mes recuperadas','casi',3.0)
photo(C('44.5'),2.3,'11 · NOVIEMBRE','Cierre con Comfacesar',None,[11])
# --- thanks
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
tracked(d,(96,160),'IAM™ · RECAP 2026',font('Medium',24),(128,128,128),0.20)
tracked(d,(96,420),'Gracias',font('SemiBold',150),WHITE,-0.04)
d.rectangle([96,630,192,636],fill=RED)
cl=['Grupo Logis','Grupo Abstract','Escandón Abogados','Comfacesar','Klaren\'s','Novasoft','Área Andina','Competitividad\nterritorial']
for i,c in enumerate(cl):
    x=96+(i%2)*470; y=700+(i//2)*110
    d.multiline_text((x,y),c,font=font('Medium',42),fill=(230,230,230),spacing=6)
d.text((96,1200),'Y a Gelca Gutiérrez Barranco,',font=font('Regular',44),fill=(204,204,204))
d.text((96,1260),'por confiar en la IA.',font=font('Regular',44),fill=(204,204,204))
tracked(d,(96,1760),'Sandra Curvelo · IAM™',font('Medium',24),(128,128,128),0.10)
still(im,4.0)
# --- 2027
im=Image.new('RGB',(W,H),BLACK); d=ImageDraw.Draw(im)
tracked(d,(96,560),'Vamos por',font('Regular',64),WHITE,-0.01)
tracked(d,(80,640),'2027',font('Bold',300),RED,-0.04)
d.rectangle([96,1040,192,1046],fill=RED)
tracked(d,(96,1090),'Sandra Curvelo · IAM™',font('Medium',40),WHITE,0.04)
still(im,3.0,fade=True)
still(Image.new('RGB',(W,H),BLACK),0.8,fade=True)

total=sum(s['dur'] for s in segs); print('total',round(total,1),'segs',len(segs))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',MUS,
 '-filter_complex',f'[1:a]afade=t=in:d=0.3,afade=t=out:st={total-2.5}:d=2.5[a]','-map','0:v','-map','[a]','-t',str(total),
 '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
ease=lambda t:t*t*(3-2*t)
prev=None; hookf=None
for s in segs:
    n=max(1,round(s['dur']*FPS))
    if s['k']=='p':
        b=base(s['p'])
        lay=None
        if s.get('hook'):
            hk=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(hk)
            for y in range(1000,H): t=(y-1000)/(H-1000); d.line([(0,y),(W,y)],fill=(0,0,0,int(215*t**1.3)))
            d.rectangle([96,1250,144,1254],fill=RED)
            tracked(d,(96,1272),'RECAP 2026',font('SemiBold',26),RED,0.20)
            tracked(d,(96,1310),'Casi 1.100 horas',font('Bold',88),WHITE,-0.02)
            tracked(d,(96,1410),'al mes recuperadas',font('Bold',88),WHITE,-0.02)
            tracked(d,(96,1510),'con IA.',font('Bold',88),WHITE,-0.02)
    for i in range(n):
        if s['k']=='p':
            z=1.0+0.03*ease(i/n); bw,bh=b.size
            cw,ch=int(W/z),int(H/z)
            x0=(bw-cw)//2; y0=(bh-ch)//2
            fr=finish(b.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)).convert('RGBA')
            if s.get('hook'): fr=Image.alpha_composite(fr,hk)
            elif s['title']:
                t=i/FPS; a=min(1,max(0,(t-0.15)/0.3)); a=ease(a)
                fr=Image.alpha_composite(fr,lower(s['pre'],s['title'],s['sub'],s['month'],int(24*(1-a)),int(255*a)))
            fr=fr.convert('RGB')
        elif s['k']=='n':
            t=min(1,(i/FPS)/0.8); v=int(round(s['target']*(1-(1-t)**3)))
            fr=card_number(f'{v:,}'.replace(',','.'),s['label'],small=s['small'])
        else: fr=s['im']
        if s['fade'] and prev is not None and i<12: fr=Image.blend(prev,fr,(i+1)/12)
        ff.stdin.write(fr.tobytes()); last=fr
    prev=last
ff.stdin.close(); ff.wait(); print('ok',OUT)
