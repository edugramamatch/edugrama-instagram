import sys,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont
src=open('base.py').read().split("def frame(t):")[0]; exec(src)
SH={n:Image.open(f'../capturas/{n}.jpg').convert('RGB') for n in ['conv','home','resp1','resp3','live1','live2','pstats']}
LOGO=Image.open('../capturas/logo.png').convert('RGB').resize((300,300),Image.LANCZOS)
TOP=560
def sm(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def phone(im,n,u,enter,z0,z1,zt,tap=None):
    """z=(escala, x_foco, y_foco en la captura, y_destino en pantalla); zt=(inicio,fin) del zoom"""
    q=sm((u-zt[0])/(zt[1]-zt[0])); s,fx,fy,ty=[a+(b-a)*q for a,b in zip(z0,z1)]
    off=int(500*(1-ease(u/.4))) if enter else 0
    A_=H-TOP; x0=fx-(W/2)/s; y0=fy-(ty-TOP)/s
    lay=SH[n].transform((W,A_),Image.AFFINE,(1/s,0,x0,0,1/s,y0),Image.BICUBIC,fillcolor=G)
    m=Image.new('L',(W,A_),0);md=ImageDraw.Draw(m)
    b=[(0-x0)*s,(0-y0)*s,(780-x0)*s,(1688-y0)*s]; md.rounded_rectangle(b,int(56*s),fill=255)
    fr=Image.new('RGB',(W,A_),G);fd=ImageDraw.Draw(fr)
    fd.rounded_rectangle([b[0]-12,b[1]-12,b[2]+12,b[3]+12],int(56*s)+12,fill=(4,20,14),outline=(70,120,98),width=3)
    fr.paste(lay,(0,0),m)
    if tap:
        k=(u-tap[2])/.5
        if 0<=k<1.6:
            X=(tap[0]-x0)*s;Yy=(tap[1]-y0)*s;d=ImageDraw.Draw(fr,'RGBA');r=34+70*min(1,k)
            d.ellipse([X-r,Yy-r,X+r,Yy+r],outline=(255,210,63,int(255*max(0,1-k/1.6))),width=10)
            d.ellipse([X-32,Yy-32,X+32,Yy+32],fill=(255,255,255,150))
    im.paste(fr,(0,TOP+off))
def head(im,a,b,en,tag=None):
    d=ImageDraw.Draw(im)
    if tag:
        w=A(44).getlength(tag); d.rounded_rectangle([W/2-w/2-30,212,W/2+w/2+30,278],33,fill=Y); ctr(d,245,tag,A(44),G)
    ctr(d,345,a,A(92),WH); ctr(d,455,b,A(92),Y); ctr(d,533,en,R(38),S)
def end(im,u,a,b):
    d=ImageDraw.Draw(im);z=int(50*(1-ease(u/.35)))
    im.paste(LOGO,(W//2-150,450+z)); ctr(d,850+z,'edugrama-Match',A(124),WH)
    ctr(d,1000,a,A(74),Y); ctr(d,1095,b,R(46),S); ctr(d,1290,'Enlace en la bio  ·  Link in bio',R(50,700),WH)
ns={};exec(open('base.py').read().split("if sys.argv[1]=='t'")[0],ns)
def lunes(t):
    if t<7: return ns['frame'](t)
    im=Image.new('RGB',(W,H),G);u=t-7
    if t<11:
        phone(im,'live2' if u>=1.9 else 'live1',u,True,(.84,390,844,1290),(1.28,390,400,1085),(.7,1.6))
        head(im,*(('¡GOL!','TE AVISA AL MOMENTO','Goal alerts, instantly') if u>=1.9 else ('MÍRALO','EN DIRECTO','Just follow it live')))
    else: end(im,t-11,'TU PARTIDO, EN DIRECTO','Your match, live')
    return im
def conv(t):
    im=Image.new('RGB',(W,H),G)
    if t<4.4:
        phone(im,'conv',t,False,(.84,390,844,1290),(1.3,390,430,900),(1.1,2.1),(664,440,2.5)); head(im,'PUBLICA','LA CONVOCATORIA','Publish your squad list','SI ERES ENTRENADOR')
    elif t<7.2:
        phone(im,'home',t-4.4,True,(.84,390,844,1290),(1.3,390,440,930),(.6,1.4),(254,555,1.8)); head(im,'TE LLEGA','AL MÓVIL','Right on your phone','SI ERES JUGADOR')
    elif t<11.4:
        u=t-7.2; phone(im,'resp3' if u>=2.1 else 'resp1',u,True,(.84,390,844,1290),(1.3,390,950,1010),(.5,1.3),(390,1097,1.8)); head(im,'CONFIRMA','EN SEGUNDOS','Confirm in seconds','SI ERES JUGADOR')
    else: end(im,t-11.4,'SABES QUIÉN VIENE','Know who is coming')
    return im
def stats(t):
    im=Image.new('RGB',(W,H),G)
    if t<3.8:
        phone(im,'pstats',t,False,(.84,390,844,1290),(1.25,390,700,1000),(1.0,2.0)); head(im,'MIRA','TUS ESTADÍSTICAS','Check your stats','SI ERES JUGADOR')
    elif t<7.6:
        phone(im,'pstats',t-3.8,False,(1.25,390,700,1000),(1.3,390,1330,1180),(0,.9)); head(im,'GOLES, MINUTOS','Y TARJETAS','Goals, minutes and cards','SI ERES JUGADOR')
    else: end(im,t-7.6,'TU TEMPORADA, AL DÍA','Your season, up to date')
    return im
V={'lunes':(lunes,13.0,[11],[8.9]),'conv':(conv,13.6,[4.4,7.2,11.4],[2.5,6.2,9.0]),'stats':(stats,9.8,[3.8,7.6],[])}
if sys.argv[1]=='t':
    fs=[(lunes,8.5),(lunes,10),(conv,.5),(conv,6.3),(conv,8.8),(conv,10.5),(stats,2.8),(stats,6)]
    s=Image.new('RGB',(W*4//2,H))
    for i,(f,t) in enumerate(fs): s.paste(f(t).resize((W//2,H//2)),((i%4)*W//2,(i//4)*H//2))
    s.save('t.png');sys.exit()
f,D,cuts,taps=V[sys.argv[1]];out=sys.argv[2];sr=44100;a=np.zeros(int(sr*D))
def tone(s,fs,l,v):
    x=np.arange(int(sr*l))/sr;b=sum(np.sin(2*np.pi*q*x) for q in fs)/len(fs)*np.exp(-x*5/l)*np.minimum(1,x*300)*v
    i=int(s*sr);e=min(len(a),i+len(b));a[i:e]+=b[:e-i]
if sys.argv[1]=='lunes':
    for i,m in enumerate(M): tone(m[0],[880+40*i,1320+60*i],.14,.35)
for c in cuts: tone(c,[392,523,659],.6,.3)
for c in taps: tone(c,[1046,1568],.2,.35)
w=wave.open('a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','a.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','-shortest','tmp.mp4'],stdin=subprocess.PIPE)
for i in range(int(D*30)): p.stdin.write(f(i/30).tobytes())
p.stdin.close()
if p.wait()==0:
    import os;os.replace('tmp.mp4',out)
else: sys.exit(1)
