import sys,os,subprocess
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageFilter
import pillow_heif; pillow_heif.register_heif_opener()
D=sys.argv[1]; OUT=sys.argv[2]; MUS=sys.argv[3]; R=sys.argv[4]
W,H,FPS=1080,1920,30
F='/usr/share/fonts/opentype/inter/'
def font(n,s): return ImageFont.truetype(F+n,s)
idx=dict(l.split('\t') for l in open(D+'/recapfotos/thumb/index.txt').read().splitlines())
lg=sorted(os.listdir(D+'/recapfotos/logis'))
def P(n): return D+'/recapfotos/x/'+idx[str(n)]
def L(n): return D+'/recapfotos/logis/'+lg[n]
def C(t): return D+'/comf/c_%s.jpg'%t
RED=(212,20,28)
cache={}
def cover(p):
    if p in cache: return cache[p]
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    if im.width>im.height*0.8:
        # horizontal: blurred background + full photo fitted
        s=max(W*1.1/im.width,H*1.1/im.height); bg=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.BILINEAR)
        x=(bg.width-int(W*1.1))//2; y=(bg.height-int(H*1.1))//2
        bg=bg.crop((x,y,x+int(W*1.1),y+int(H*1.1))).filter(ImageFilter.GaussianBlur(40))
        from PIL import ImageEnhance; bg=ImageEnhance.Brightness(bg).enhance(0.55)
        fw=int(W*1.1); fh=int(im.height*fw/im.width)
        if fh>int(H*1.1)*0.62: fh=int(H*1.1*0.62); fw=int(im.width*fh/im.height)
        fg=im.resize((fw,fh),Image.LANCZOS)
        bg.paste(fg,((bg.width-fw)//2,(bg.height-fh)//2-60))
        out=bg
    else:
        s=max(W*1.1/im.width,H*1.1/im.height); out=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
        x=(out.width-int(W*1.1))//2; y=(out.height-int(H*1.1))//2
        out=out.crop((x,y,x+int(W*1.1),y+int(H*1.1)))
    cache[p]=out; return out
def label_layer(t1,t2):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for y in range(H-620,H):
        a=int(235*((y-(H-620))/620)**1.3); d.line([(0,y),(W,y)],fill=(0,0,0,a))
    f1=font('Inter-Black.otf',96); f2=font('Inter-SemiBold.otf',44)
    d.rectangle([70,H-370,190,H-360],fill=RED)
    if t1: d.text((70,H-340),t1,font=f1,fill=(255,255,255))
    if t2:
        y=H-220
        for line in t2.split('\n'):
            d.text((72,y),line,font=f2,fill=(255,90,90)); y+=56
    return lay
def card(lines,bg=(10,10,10)):
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    for x in range(0,W,60): d.line([(x,0),(x,H)],fill=(40,8,10))
    for y in range(0,H,60): d.line([(0,y),(W,y)],fill=(40,8,10))
    hs=[]; 
    for txt,fn,sz,col in lines:
        f=font(fn,sz); bb=d.multiline_textbbox((0,0),txt,font=f,spacing=int(sz*.15),align='center'); hs.append((txt,f,col,bb[2]-bb[0],bb[3]-bb[1],sz,bb[1]))
    tot=sum(h[4] for h in hs)+40*(len(hs)-1); y=(H-tot)//2
    for txt,f,col,w,h,sz,top in hs:
        d.multiline_text(((W-w)//2,y-top),txt,font=f,fill=col,spacing=int(sz*.15),align='center'); y+=h+40
    return im
segs=[]
def photo(p,dur,lab=None): segs.append(('p',p,dur,lab))
def cardseg(lines,dur): segs.append(('c',card(lines),dur,None))
# --- story
cardseg([('2026','Inter-Black.otf',260,RED),('UN AÑO DE IA\nQUE SE MIDE','Inter-Black.otf',84,(255,255,255))],2.2)
cardseg([('12','Inter-Black.otf',420,(255,255,255)),('meses','Inter-SemiBold.otf',70,RED)],0.8)
cardseg([('8','Inter-Black.otf',420,(255,255,255)),('clientes y proyectos','Inter-SemiBold.otf',70,RED)],0.8)
cardseg([('1','Inter-Black.otf',420,(255,255,255)),('propósito: que la IA\nse note en los resultados','Inter-SemiBold.otf',62,RED)],1.3)
photo(L(0),1.5,('ENERO','Así arrancamos 2026\ncon Grupo Logis')); photo(L(6),0.8); photo(L(1),0.8)
photo(P(23),1.3,('FEBRERO','En ruta')); photo(P(49),0.8)
photo(P(27),1.5,('MARZO','Mujeres Radiantes')); photo(P(26),0.8); photo(P(29),0.8); photo(P(52),0.8); photo(P(25),0.8)
photo(P(3),1.4,('ABRIL','Diplomado de Gerencia\nUniversidad Popular del Cesar')); photo(P(2),0.8)
photo(P(35),1.4,(None,None)) if False else photo(P(35),1.5,('ÁREA ANDINA','Liderazgo y gobernanza')); photo(P(34),0.8); photo(P(36),0.8); photo(P(37),0.8)
photo(P(14),1.5,('MAYO','Mujeres, Tecnología e IA')); photo(P(10),0.7); photo(P(9),0.7); photo(P(44),0.7); photo(P(43),0.8)
photo(P(19),1.3,(None,'Universidad Autónoma del Caribe')); photo(P(40),0.7)
photo(P(16),1.5,('JUNIO','Cesar Compite y Transforma\nCompetitividad territorial')); photo(P(46),0.7); photo(P(45),0.7); photo(P(51),0.7); photo(P(50),0.7)
photo(P(21),1.5,('JULIO','Firmamos con Comfacesar')); photo(P(20),0.8)
photo(C('28.5'),1.5,('AGO → NOV','IAM™ Intelligence y\nIAM™ Ambassadors en Comfacesar')); photo(C('30.5'),0.6); photo(C('36.5'),0.6); photo(C('42.5'),0.6)
# climax fast
for p in [P(27),L(0),P(35),P(14),P(16),C('36.5'),P(29),P(43)]: photo(p,0.35)
cardseg([('18','Inter-Black.otf',380,(255,255,255)),('áreas trabajando con IA','Inter-SemiBold.otf',64,RED)],1.2)
for p in [P(26),P(46),P(10),L(6)]: photo(p,0.35)
cardseg([('casi','Inter-SemiBold.otf',70,RED),('1.100','Inter-Black.otf',300,(255,255,255)),('horas al mes recuperadas','Inter-SemiBold.otf',64,RED)],1.5)
photo(C('44.5'),2.0,('NOVIEMBRE','Cierre con Comfacesar'))
cardseg([('GRACIAS','Inter-Black.otf',150,(255,255,255)),('Grupo Logis · Grupo Abstract\nEscandón Abogados · Comfacesar\nKlaren\'s · Novasoft\nÁrea Andina · Competitividad territorial','Inter-SemiBold.otf',48,(235,235,235)),('y a Gelca Gutiérrez Barranco,\npor confiar en la IA','Inter-SemiBold.otf',46,RED)],3.4)
cardseg([('3','Inter-Black.otf',420,RED)],0.55); cardseg([('2','Inter-Black.otf',420,RED)],0.55); cardseg([('1','Inter-Black.otf',420,RED)],0.55)
cardseg([('VAMOS POR','Inter-Black.otf',110,(255,255,255)),('2027','Inter-Black.otf',260,RED),('Sandra Curvelo · IAM™','Inter-SemiBold.otf',54,(255,255,255))],3.0)
total=sum(s[2] for s in segs); print('total',round(total,1),'segs',len(segs))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss','0','-i',MUS,
 '-filter_complex',f'[1:a]afade=t=in:d=0.8,afade=t=out:st={total-2.5}:d=2.5[a]','-map','0:v','-map','[a]','-t',str(total),
 '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
white=Image.new('RGB',(W,H),'white')
for kind,src,dur,lab in segs:
    n=max(1,round(dur*FPS))
    lay=label_layer(*lab) if (kind=='p' and lab) else None
    if kind=='p': base=cover(src)
    for i in range(n):
        if kind=='p':
            z=1.0+0.05*i/n; bw,bh=base.size; cw,ch=int(bw/z),int(bh/z)
            x0=(bw-cw)//2; y0=(bh-ch)//2
            fr=base.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)
            if lay: fr=Image.alpha_composite(fr.convert('RGBA'),lay).convert('RGB')
        else: fr=src
        if i<3: fr=Image.blend(fr,white,[0.85,0.5,0.2][i])
        ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait(); print('ok',OUT)
