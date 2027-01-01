# Reel de presentación y año nuevo. Uso: python3 ano_nuevo.py salida.mp4 | t
import sys,random
arg=sys.argv[1]; sys.argv=['x','__lib__']
src=open('reel_capturas.py').read(); i=src.index("V={'lunes'"); exec(src[:i])
for n in ['c_board','live2','pstats','conv']: SH[n]=Image.open(f'../capturas/{n}.jpg').convert('RGB')
random.seed(7); C=[(random.randint(0,W),random.uniform(-1900,0),random.uniform(500,950),random.choice([G,WH,(239,62,54),(63,143,95)]),random.randint(16,34),random.uniform(0,6)) for _ in range(130)]
def confeti(im,t):
    d=ImageDraw.Draw(im)
    for x,y0,v,c,s,f in C:
        y=(y0+1900+v*t)%2100-90; w=abs(np.cos(f+t*5))*s+4; X=x+30*np.sin(f+t*2)
        d.rectangle([X-w/2,y,X+w/2,y+s*1.3],fill=c)
def punch(t,n=0): u=(t-n)/.3; return 1+.1*np.sin(np.pi*u) if 0<u<1 else 1
ESC=[('conv','CONVOCATORIAS','SIN LÍOS','Squad lists made easy',(1.2,390,470,1000)),('live2','PARTIDOS','EN DIRECTO','Live matches',(1.2,390,430,1085)),
     ('c_board','PIZARRA','TÁCTICA','Tactics board',(1.2,390,960,1180)),('pstats','ESTADÍSTICAS','DE CADA JUGADOR','Stats for every player',(1.2,390,800,1080))]
S0,S1,SE,D=2.2,4.6,1.55,0; E0=S1+SE*len(ESC); D=E0+3.2
def fr(t):
    if t<S0:
        im=Image.new('RGB',(W,H),Y); confeti(im,t); d=ImageDraw.Draw(im)
        d.rounded_rectangle([70,560,1010,1230],60,fill=Y)
        ctr(d,720,'¡FELIZ',A(int(250*punch(t))),G); ctr(d,1010,'2027!',A(int(290*punch(t,.18))),G); ctr(d,1185,'Happy New Year!',R(52,700),(70,70,20)); return im
    im=Image.new('RGB',(W,H),G); d=ImageDraw.Draw(im)
    if t<S1:
        u=t-S0; z=int(60*(1-ease(u/.3))); im.paste(LOGO,(W//2-150,390+z))
        ctr(d,810+z,'ACABAMOS',A(170),WH); ctr(d,1000+z,'DE NACER',A(int(170*punch(u,.25))),Y); ctr(d,1130,'We were just born',R(50),S)
        if u>.9: ctr(d,1290,'Somos edugrama-Match',R(66,700),WH); ctr(d,1375,'la app de tu equipo de fútbol',R(54),WH)
    elif t<E0:
        k=int((t-S1)/SE);u=t-S1-k*SE;c,a,b,e,z=ESC[k]; z0=(z[0]*.93,)+z[1:]
        phone(im,c,u,True,z0,z,(0,SE)); head(im,a,b,e)
        d=ImageDraw.Draw(im)
        for j in range(4): d.ellipse([W/2-75+j*50-9,236,W/2-75+j*50+9,254],fill=Y if j<=k else (50,90,72))
    else:
        u=t-E0; p=int(8*np.sin(u*7)); z=int(50*(1-ease(u/.35)))
        ctr(d,520+z,'ESTE AÑO,',A(150),WH); ctr(d,695+z,'JUGAMOS JUNTOS',A(138),Y); ctr(d,810,'This year, we play together',R(48),S)
        ctr(d,980,'Entrenadores · Jugadores',R(56,700),WH); ctr(d,1060,'Familias · Clubes',R(56,700),WH)
        d.rounded_rectangle([190-p,1190-p,890+p,1320+p],65,fill=Y); ctr(d,1255,'SÍGUENOS',A(70),G); ctr(d,1390,'Pruébala: enlace en la bio',R(46),S)
    return im
if arg=='t':
    s=Image.new('RGB',(W*2,H))
    for i,t in enumerate([0,1.2,4,S1+1.2,S1+SE+1.2,S1+2*SE+1.2,S1+3*SE+1.2,D-.5]): s.paste(fr(t).resize((W//2,H//2)),((i%4)*W//2,(i//4)*H//2))
    s.save('/home/claude/reel/t.png');sys.exit()
sr=44100;a=np.zeros(int(sr*D))
def tone(s,fs,l,v):
    x=np.arange(int(sr*l))/sr;b=sum(np.sin(2*np.pi*q*x) for q in fs)/len(fs)*np.exp(-x*5/l)*np.minimum(1,x*300)*v
    i=int(s*sr);e=min(len(a),i+len(b));a[i:e]+=b[:e-i]
for j,q in enumerate([523,659,784,1047,1319]): tone(.05+j*.12,[q,q*2],.9,.35)
tone(S0,[392,523,659],.8,.35)
for k in range(4): tone(S1+k*SE,[523*[1,1.122,1.26,1.335][k],784*[1,1.122,1.26,1.335][k]],.5,.32)
for j,q in enumerate([523,659,784,1047]): tone(E0+j*.1,[q,q*1.5],1.3,.3)
w=wave.open('/tmp/a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','/tmp/a.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','-shortest',arg],stdin=subprocess.PIPE)
for i in range(int(D*30)): p.stdin.write(fr(i/30).tobytes())
p.stdin.close();sys.exit(p.wait())
