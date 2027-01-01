# Carrusel del 6, reels del 11 y del 15 e historia del 15. Uso: python3 enero_s1_s2.py t | todo
import sys,os
arg=sys.argv[1]; sys.argv=['x','__lib__']
TPL=open('reel_capturas.py').read(); exec(TPL[:TPL.index("V={'lunes'")])
for n in ['clive','ccard','csub','live1','live2','conv','convlist','home']: SH[n]=Image.open(f'../capturas/{n}.jpg').convert('RGB')
Z0=(.84,390,844,1290)
def banda_(t):
    im=Image.new('RGB',(W,H),G); T='SI ERES ENTRENADOR'
    if t<3: phone(im,'clive',t,False,Z0,(1.3,390,1330,1210),(.4,1.2),(164,1420,1.7)); head(im,'GOL, TARJETA','O CAMBIO','Goal, card or sub',T)
    elif t<5.4: phone(im,'ccard',t-3,True,Z0,(1.3,390,1330,1210),(.4,1.1),(390,1365,1.4)); head(im,'AMARILLA','O ROJA','Yellow or red',T)
    elif t<8.2: phone(im,'csub',t-5.4,True,Z0,(1.3,390,1100,1080),(.4,1.1),(390,925,1.6)); head(im,'QUIÉN ENTRA','Y QUIÉN SALE','Who comes on, who goes off',T)
    else: fin(im,t-8.2)
    return im
def enlace_(t):
    im=Image.new('RGB',(W,H),G)
    if t<3: phone(im,'live1',t,False,Z0,(1.28,390,400,1085),(.4,1.2)); head(im,'SÍGUELO','EN DIRECTO','Follow it live','SI NO PUEDES IR')
    elif t<5.6: phone(im,'live1',t-3,False,(1.28,390,400,1085),(1.3,390,1000,1000),(0,.8),(209,1072,1.5)); head(im,'MÁNDASELO','A QUIEN QUIERAS','Share it with anyone','CON UN ENLACE')
    elif t<8.4: phone(im,'live2',t-5.6,True,(1.28,390,400,1085),(1.28,390,400,1085),(0,1)); head(im,'¡GOL!','Y TODOS LO VEN','Everyone sees it','AL MOMENTO')
    else: fin(im,t-8.4)
    return im
R_={'banda':(lambda t:conh(t,['¿QUIÉN APUNTA','LOS GOLES?'],'Who is keeping score?',banda_),12.9,[0,.18,1.7,4.7,7.1,9.9],[3.4,6.1,8.7]),
    'enlace':(lambda t:conh(t,['¿NO PUEDES','IR AL','PARTIDO?'],"Can't make it to the match?",enlace_),13.1,[0,.18,.36,1.7,10.1],[6.2,7.3])}
def lam(n):
    im=Image.new('RGB',(W,H),G); y0=170
    if n in (0,4):
        im=Image.new('RGB',(W,H),Y if n==0 else G); d=ImageDraw.Draw(im)
        if n==0:
            for y,l,q in ((510,'LA CONVOCATORIA,',140),(730,'SIN PERSEGUIR',176),(950,'A NADIE',176)): ctr(d,y,l,A(q),G)
            ctr(d,1100,'Squad lists without the chasing',R(48,700),(70,70,20)); ctr(d,1400,'Desliza  »',R(56,700),G)
        else:
            im.paste(LOGO,(W//2-150,300)); ctr(d,720,'GUÁRDALO PARA EL',A(116),WH); ctr(d,870,'PRÓXIMO PARTIDO',A(116),Y); ctr(d,985,'Save it for your next match',R(46),S)
            d.rounded_rectangle([190,1130,890,1260],65,fill=Y); ctr(d,1195,'ENLACE EN LA BIO',A(66),G); ctr(d,1340,'edugrama-Match',A(64),WH)
    else:
        c,a,b,e,z,tp=[('conv','PUBLÍCALA CON','UN INTERRUPTOR','One switch to publish it',(1.3,390,430,900),(664,440)),('convlist','MIRA QUIÉN','HA CONFIRMADO','See who has confirmed',(1.25,390,700,1030),None),
            ('home','Y AÑÁDELA','AL CALENDARIO','Add it to your calendar',(1.3,390,440,930),(600,555))][n-1]
        phone(im,c,9.2,False,z,z,(0,1),(tp+(9.0,)) if tp else None); head(im,a,b,e,f'PASO {n}')
    return im.crop((0,y0,W,y0+1350))
st=lambda: story('live1','ESTE FINDE,','TU PARTIDO EN DIRECTO','Your match, live this weekend','SÍGUELO EN LA APP',(1.25,390,500,980))
if arg=='t':
    s=Image.new('RGB',(W//2*6,H//2*2),(90,90,90))
    for i in range(5): s.paste(lam(i).resize((W//2,675)),(i*W//2,0))
    s.paste(st().resize((W//2,H//2)),(5*W//2,0))
    for i,(k,t) in enumerate([('banda',.1),('banda',3.5),('banda',6.2),('banda',8.8),('enlace',6.3),('enlace',8.5)]): s.paste(R_[k][0](t).resize((W//2,H//2)),(i*W//2,H//2))
    s.save('/home/claude/reel/t.png');sys.exit()
o='../2027-01/'
for i in range(5): lam(i).save(f'{o}2027-01-06-carrusel-{i+1}.jpg',quality=93)
st().save(o+'2027-01-15-historia-directo.jpg',quality=93)
for k,out in (('banda','2027-01-11-reel-banda.mp4'),('enlace','2027-01-15-reel-enlace.mp4')):
    f,D,cuts,taps=R_[k]; exec(TPL[TPL.index('sr=44100;a=np.zeros'):].split("if sys.argv[1]=='lunes'")[0])
    for c in cuts: tone(c,[392,523,659],.6,.3)
    for c in taps: tone(c,[1046,1568],.2,.35)
    w=wave.open('/tmp/a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(a,-1,1)*32000).astype('<i2').tobytes());w.close()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','/tmp/a.wav','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ar','44100','-movflags','+faststart','-shortest','/tmp/tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(int(D*30)): p.stdin.write(f(i/30).tobytes())
    p.stdin.close(); assert p.wait()==0; import shutil; shutil.move('/tmp/tmp.mp4',o+out)
