import sys,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,F,D=1080,1920,30,12.0
G=(11,46,34);G2=(20,72,54);Y=(255,210,63);WH=(255,255,255);S=(168,200,186)
P='/usr/share/fonts/truetype/google-fonts/ofl/'
_c={}
def A(s):
    return _c.setdefault(('a',s),ImageFont.truetype(P+'anton/Anton-Regular.ttf',s))
def R(s,w=600):
    k=('r',s,w)
    if k not in _c:
        f=ImageFont.truetype(P+'roboto/Roboto[wdth,wght].ttf',s)
        ax=[a['name'] for a in f.get_variation_axes()]
        f.set_variation_by_axes([w if b'eight' in (n if isinstance(n,bytes) else n.encode()) else 100 for n in ax]); _c[k]=f
    return _c[k]
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
M=[(0.9,'Vecina del 3º','¿Cómo van?'),(1.9,'Tío Paco','¿Ha empezado ya?'),(2.8,'Abuela','¿Quién ha marcado?'),(3.5,'Primo Luis','¿Cuánto queda?'),
(4.1,'Tío Paco','¿Pero cómo van?'),(4.6,'Vecina del 3º','¿Hola?'),(5.0,'Abuela','¿Ha sido gol o no?'),(5.35,'Primo Luis','???'),(5.65,'Tío Paco','¿CÓMO VAN?'),(5.9,'Abuela','¿CUÁNTO QUEDA?')]
CUT,GOAL,END=7.0,8.5,10.1
CC=[(255,158,128),(128,203,255),(255,210,63),(178,235,150)]
N=['Vecina del 3º','Tío Paco','Abuela','Primo Luis']
def ctr(d,y,t,f,c,x=W//2): d.text((x,y),t,font=f,fill=c,anchor='mm')
def frame(t):
    im=Image.new('RGB',(W,H),G);d=ImageDraw.Draw(im)
    if t<CUT:
        top,bot,bh,gap=660,1500,150,22
        y=bot
        vis=[m for m in M if m[0]<=t]
        for i,(s,n,x) in enumerate(reversed(vis)):
            e=ease((t-s)/.22); y-=(bh+gap)*e
            if y<top-bh: break
            w=max(R(50).getlength(x),R(34,700).getlength(n))+80
            ox=70-int(60*(1-e))
            d.rounded_rectangle([ox,y,ox+w,y+bh],34,fill=G2)
            d.text((ox+38,y+22),n,font=R(34,700),fill=CC[N.index(n)])
            d.text((ox+38,y+70),x,font=R(50),fill=WH)
        d.rectangle([0,0,W,top-20],fill=G)
        ctr(d,310,'EL GRUPO DEL EQUIPO',A(112),WH); ctr(d,450,'CADA DOMINGO',A(112),Y)
        ctr(d,565,'Every team chat on match day',R(46),S)
        k=len(vis)
        if k:
            n=str([0,1,3,7,12,24,38,57,76,88,99][k])+('+' if k==10 else '')
            d.ellipse([850,1270,1010,1430],fill=Y); ctr(d,1350,n,A(66),G,930)
    elif t<END:
        u=t-CUT; e=ease(u/.3); gol=t>=GOAL
        ctr(d,400,'MÍRALO EN DIRECTO',A(122),Y); ctr(d,520,'Just follow it live',R(50),S)
        z=int(40*(1-e))
        d.rounded_rectangle([80,690+z,1000,1260+z],50,fill=G2)
        ctr(d,770+z,"MIN 67" if not gol else "MIN 68",A(60),Y)
        ctr(d,890+z,'LOCAL',A(54),S,290); ctr(d,890+z,'VISITANTE',A(54),S,790)
        p=1+.35*max(0,1-(t-GOAL)/.35) if gol else 1
        ctr(d,1070+z,'2' if gol else '1',A(int(230*p)),Y if gol else WH,290)
        ctr(d,1070+z,'-',A(150),S); ctr(d,1070+z,'1',A(230),WH,790)
        if gol:
            q=ease((t-GOAL)/.25); h=int(75*q)
            d.rounded_rectangle([330,1390-h,750,1390+h],40,fill=Y)
            if q>.6: ctr(d,1390,'¡GOOOL!',A(96),G)
    else:
        e=ease((t-END)/.35);z=int(50*(1-e))
        ctr(d,760+z,'edugrama-Match',A(132),WH)
        d.rectangle([W//2-int(300*e),868,W//2+int(300*e),880],fill=Y)
        ctr(d,990,'TU PARTIDO, EN DIRECTO',A(76),Y)
        ctr(d,1090,'Your match, live',R(50),S)
        ctr(d,1290,'Enlace en la bio  ·  Link in bio',R(52,700),WH)
    return im
if sys.argv[1]=='t':
    s=Image.new('RGB',(W*4//2,H//2))
    for i,t in enumerate([1.4,6.6,9.2,11.5]): s.paste(frame(t).resize((W//2,H//2)),(i*W//2,0))
    s.save('t.png');sys.exit()
sr=44100;a=np.zeros(int(sr*D))
def tone(s,fs,l,v):
    x=np.arange(int(sr*l))/sr;b=sum(np.sin(2*np.pi*f*x) for f in fs)/len(fs)*np.exp(-x*5/l)*np.minimum(1,x*300)*v
    i=int(s*sr);a[i:i+len(b)]+=b[:len(a)-i]
for i,m in enumerate(M): tone(m[0],[880+40*i,1320+60*i],.14,.35)
for j,f in enumerate([523,659,784,1047]): tone(GOAL+j*.09,[f,f*2],.7,.4)
tone(END,[392,523],.9,.3)
w=wave.open('a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','a.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','-shortest','tmp.mp4'],stdin=subprocess.PIPE)
for i in range(int(D*F)): p.stdin.write(frame(i/F).tobytes())
p.stdin.close();sys.exit(p.wait())
