import sys,subprocess,numpy as np,cv2
sys.path.insert(0,'/home/claude/pack28/gen')
from lib import *
U='/mnt/user-data/uploads/';M_='/home/claude/valenciacode-system/musica/';O='/home/claude/reels/out/';FPS=30
def rgba(w=1080,h=1920): return Image.new('RGBA',(w,h),(0,0,0,0))
def textlayer(ls,size,cols,y,box=False,stroke=10):
    im=rgba();d=ImageDraw.Draw(im);s=size
    while max(font(s).getlength(t) for t in ls)>940: s-=2
    f=font(s);yy=y
    for i,t in enumerate(ls):
        x=(1080-f.getlength(t))/2;c=cols[i] if isinstance(cols,list) else cols
        if box:
            d.rounded_rectangle((x-30,yy+2,x+f.getlength(t)+30,yy+int(s*1.28)),22,fill=c)
            d.text((x,yy),t,font=f,fill=BG)
        else: d.text((x,yy),t,font=f,fill=c,stroke_width=stroke,stroke_fill=(0,0,0))
        yy+=int(s*1.38)
    return im
def sub_layer(words,hi,y=1290):
    im=rgba();d=ImageDraw.Draw(im);s=74
    while font(s).getlength(' '.join(words))>920: s-=2
    f=font(s);x=(1080-f.getlength(' '.join(words)))/2
    for i,w in enumerate(words):
        d.text((x,y),w,font=f,fill=L if i==hi else W_,stroke_width=9,stroke_fill=(0,0,0));x+=f.getlength(w+' ')
    return im
def blend(base,layer,dy=0,sc=1.0):
    a=np.asarray(layer)
    if sc!=1.0 or dy:
        Mx=np.float32([[sc,0,540*(1-sc)],[0,sc,1200*(1-sc)+dy]]);a=cv2.warpAffine(a,Mx,(1080,1920))
    al=a[:,:,3:4].astype(np.uint16);ys=np.where(al.any(axis=(1,2)))[0]
    if len(ys)==0: return base
    y0,y1=ys[0],ys[-1]+1
    base[y0:y1]=((a[y0:y1,:,:3]*al[y0:y1]+base[y0:y1]*(255-al[y0:y1]))//255).astype(np.uint8)
    return base
def chunks(spec):
    # spec: [(inicio,fin,[(palabra,t)...])]
    out=[]
    for ws,end in spec:
        for i,(w,t) in enumerate(ws):
            nx=ws[i+1][1] if i+1<len(ws) else end
            out.append((t,nx,[a for a,_ in ws],i))
    return out
def read_clip(path,segs):
    cap=cv2.VideoCapture(path);frs=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        frs.append(cv2.cvtColor(cv2.resize(f,(1080,1920),interpolation=cv2.INTER_CUBIC),cv2.COLOR_BGR2RGB))
    r=cap.get(cv2.CAP_PROP_FPS);out=[];
    for a,b in segs:
        n=int(round((b-a)*FPS))
        for k in range(n): out.append(frs[min(len(frs)-1,int((a+k/FPS)*r))])
    return out
def remap(t,segs):
    acc=0
    for a,b in segs:
        if t<=b: return acc+max(0,t-a)
        acc+=b-a
    return acc
def zoom(f,s,dx=0,cy=620):
    if s==1 and dx==0: return f.copy()
    Mx=np.float32([[s,0,540*(1-s)+dx],[0,s,cy*(1-s)]]);return cv2.warpAffine(f,Mx,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
def build(name,clip,segs,hook,hcols,subsA,mp3,subsB,shots,ctaT,track):
    A=read_clip(U+clip,segs);nA=len(A);dA=nA/FPS
    hk=textlayer(hook,108,hcols,1080)
    ca=[(remap(a,segs),remap(b,segs),ws,i) for a,b,ws,i in chunks(subsA)]
    hend=1.9
    dv=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',U+mp3]));dB=dv+1.4;nB=int(dB*FPS)
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',O+name+'_v.mp4'],stdin=subprocess.PIPE)
    cache={}
    def sl(ws,i):
        k=(tuple(ws),i)
        if k not in cache: cache[k]=sub_layer(ws,i)
        return cache[k]
    cuts=[0]
    while cuts[-1]+1.45<dA-0.9: cuts.append(round(cuts[-1]+(1.9 if len(cuts)==1 else 1.45),2))
    cuts.append(99)
    SC=[1.07,1.22,1.05,1.18,1.10,1.26];PX=[0,-34,30,-22,36,0]
    for n in range(nA):
        t=n/FPS;k=next(j for j in range(len(cuts)-1) if cuts[j]<=t<cuts[j+1])
        u=t-cuts[k];pr=min(1,u/1.45)
        s_=SC[k%6]+(0.07*pr if k%2==0 else 0.07*(1-pr))
        pu=max(0,1-u/0.25)**2
        s_+=(0.28 if k==0 else 0.12)*pu
        dx=PX[k%6]*(1-2*pr)*0.8+26*np.sin(60*t)*max(0,1-u/0.3)*(1 if k%3==0 else 0.4)
        ang=(1.3 if k%2 else -1.3)*(0.35+pu)*(1-0.5*pr)
        s_=max(s_,1.07)
        Mx=cv2.getRotationMatrix2D((540,700),ang,s_);Mx[0,2]+=dx;Mx[1,2]+=7*np.sin(3.1*t)
        f=cv2.warpAffine(A[n],Mx,(1080,1920),borderMode=cv2.BORDER_REPLICATE)
        if t<hend:
            f=blend(f,hk,sc=1-0.14*max(0,1-t/0.18))
        else:
            for a,b,ws,i in ca:
                if a<=t<b: f=blend(f,sl(ws,i));break
        p.stdin.write(f.tobytes())
    base=bg(1080,1920,L).convert('RGB');lg=logo(170)
    st=Image.new('RGBA',(1080,2400),(0,0,0,0));sd=ImageDraw.Draw(st)
    for k in range(-1080,2400,240): sd.polygon([(0,k),(1080,k+540),(1080,k+600),(0,k+60)],fill=L+(22,))
    stn=np.asarray(st);bn=np.asarray(base)
    cta=rgba();cd=ImageDraw.Draw(cta);cta.alpha_composite(lg,(455,250))
    cta.alpha_composite(textlayer(['COMENTA','PRUEBO'],180,[W_,L],520,stroke=0))
    e=emoji('👇',200);cta.alpha_composite(e,(440,1010))
    lines(ImageDraw.Draw(cta),1260,['1 día de app de ejemplo, gratis'],52,W_,weight='Medium')
    cb=chunks(subsB)
    for n in range(nB):
        t=n/FPS
        f=bn.copy();off=int(t*240)%240;s_=stn[off:off+1920];al=s_[:,:,3:4].astype(np.uint16)
        f=((s_[:,:,:3]*al+f*(255-al))//255).astype(np.uint8)
        if t>=ctaT:
            u=t-ctaT;f=blend(f,cta,sc=1-0.2*max(0,1-u/0.2)+0.012*np.sin(7*u))
        else:
            for a,b,layer in shots:
                if a<=t<b:
                    u=t-a;i_=shots.index((a,b,layer));pu=max(0,1-u/0.25)**2
                    sc=1-0.16*pu+0.035*min(1,u/(b-a))
                    ang=(2.2 if i_%2==0 else -2.2)*pu+0.9*np.sin(2.4*u)
                    Mx=cv2.getRotationMatrix2D((540,1000),ang,sc)
                    Mx[0,2]+=(1 if i_%2==0 else -1)*260*pu+12*np.sin(1.9*u);Mx[1,2]+=9*np.sin(2.7*u)
                    f=blend(f,Image.fromarray(cv2.warpAffine(np.asarray(layer),Mx,(1080,1920))));break
            for a,b,ws,i in cb:
                if a<=t<b: f=blend(f,sl(ws,i));break
        hit=max(0,1-abs(t-ctaT-0.12)/0.2)
        z=1.0+0.02*min(1,t/(nB/FPS))+0.03*hit
        Mx=cv2.getRotationMatrix2D((540,900),0,z);Mx[0,2]+=18*np.sin(70*t)*hit
        p.stdin.write(cv2.warpAffine(f,Mx,(1080,1920),borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close();p.wait()
    fa=''.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];" for i,(a,b) in enumerate(segs))
    fa+=''.join(f'[s{i}]' for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{dA}[va];"
    fa+=f"[1:a]loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad,atrim=0:{nB/FPS}[vb];[va][vb]concat=n=2:v=0:a=1[v];"
    tot=(nA+nB)/FPS
    fa+=f"[2:a]atrim=8:{8+tot},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,volume=0.10,afade=t=out:st={tot-0.8}:d=0.8[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',U+clip,'-i',U+mp3,'-i',M_+track,'-i',O+name+'_v.mp4','-filter_complex',fa,'-map','3:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-t',str(tot),'-movflags','+faststart',O+name+'.mp4'],check=True)
    os.remove(O+name+'_v.mp4');print(name,round(tot,1),'A',round(dA,1))
import os
def phone(src,tag=None):
    im=rgba();v=v_phone(src,900,tag);im.alpha_composite(v,(40,330));return im
def big(ls,cols,emo):
    im=textlayer(ls,120,cols,420,stroke=0);e=emoji(emo,360);im.alpha_composite(e,(540-e.width//2,780));return im
def homelist():
    im=rgba();im.alpha_composite(textlayer(['10 MINUTOS','EN TU SALÓN'],110,[W_,L],400,stroke=0))
    d=ImageDraw.Draw(im)
    for i,(ic,t) in enumerate([('🪑','Sentadilla a una silla'),('🧱','Flexiones en la pared'),('🌉','Puente de glúteo')]):
        y=780+i*140;d.rounded_rectangle((60,y,1020,y+118),34,fill=G,outline=L,width=3)
        e=emoji(ic,80);im.alpha_composite(e,(96,y+59-e.height//2));d.text((212,y+59),t,font=font(56),fill=W_,anchor='lm')
    return im
def W(pairs): return pairs
ES='3415bbca-ElevenLabs_2026-12-28T16_36_38_Gabriel_Blanco_-_Measured_and_Relatable_pvc_s50_sim75_v4.mp3'
EC='75941fa1-ElevenLabs_2026-12-28T16_35_50_Gabriel_Blanco_-_Measured_and_Relatable_pvc_s50_sim75_v4.mp3'
EL='8853989f-ElevenLabs_2026-12-28T16_36_20_Gabriel_Blanco_-_Measured_and_Relatable_pvc_s50_sim75_v4.mp3'
only=sys.argv[1:]
def S(ws,end): return (ws,end)
R={
'super':lambda:build('reel_super','9ff7833a-1000236612.mp4',[(0.45,8.3)],['FUI A POR PAN.'],[L],
 [S([('Entro',.7),('al',1.2),('súper',1.3)],1.6),S([('a',1.6),('por',1.7),('pan.',1.9)],2.6),S([('Salgo',2.7),('con',3.2),('60',3.4),('euros,',3.9)],4.7),S([('una',4.8),('freidora',5.0),('de',5.5),('aire...',5.7)],6.9),S([('y',6.9),('sin',7.4),('pan.',7.5)],8.3)],
 ES,[S([('Eso',0),('se',.2),('llama',.4)],.7),S([('ir',.7),('sin',1.1),('lista.',1.3)],1.9),S([('Te',2.0),('la',2.1),('damos',2.2),('hecha,',2.4)],3.0),S([('con',3.1),('tus',3.2),('cenas.',3.3)],3.9),S([('Un',4.0),('día',4.2),('gratis.',4.4)],5.2)],
 [(0,2.0,phone('app-compra.webp')),(2.0,5.2,phone('app-comidas.webp'))],5.2,'kulakovka-party-pop-624646.mp3'),
'cena':lambda:build('reel_cena','b053d987-1000236610.mp4',[(0.0,5.8),(6.9,9.9)],['¿QUÉ CENAMOS?','GUERRA CIVIL.'],[W_,L],
 [S([('¿Qué',0),('cenamos?',1.2)],2.3),S([('La',2.4),('pregunta',2.5),('que',2.9)],3.3),S([('ha',3.3),('roto',3.35),('más',3.7)],4.0),S([('parejas',4.0),('que',4.6),('los',4.9),('suegros.',5.0)],5.8),S([('Y',7.1),('yo,',7.8),('mirando',7.9),('un',9.0),('huevo.',9.1)],9.9)],
 EC,[S([('El',0),('huevo',.2),('tampoco',.5)],.9),S([('lo',.9),('sabe.',1.3)],1.9),S([('Aquí',2.0),('la',2.2),('cena',2.3)],2.6),S([('ya',2.6),('viene',2.9),('decidida.',3.2)],4.0),S([('Un',4.1),('día',4.3),('gratis.',4.6)],5.3)],
 [(0,2.0,big(['EL HUEVO','NI IDEA'],[W_,L],'🥚')),(2.0,5.3,phone('app-comidas.webp'))],5.3,'miromaxmusic-stylish-funk-smooth-party-no-copyright-620664.mp3'),
'lunes':lambda:build('reel_lunes','6aaf0267-1000236611.mp4',[(0.45,5.8),(6.1,9.8)],['TU LUNES','SE RÍE DE TI.'],[W_,L],
 [S([('El',.8),('lunes',1.5),('empiezo.',1.7)],2.9),S([('Llevo',3.0),('tantos',3.2),('lunes',3.6)],3.9),S([('empezando',3.9),('que',4.5),('ya',4.7)],4.8),S([('me',4.8),('conocen.',5.0)],5.8),S([('El',6.2),('lunes',6.8),('me',7.1),('ve',7.2)],7.4),S([('y',7.4),('se',8.0),('ríe',8.2),('y',8.5),('se',8.9),('ríe.',9.0)],9.8)],
 EL,[S([('Pues',0),('no',.2),('esperes',.4),('al',.9),('lunes.',1.0)],1.6),S([('Diez',1.7),('minutos',1.9)],2.2),S([('en',2.2),('tu',2.4),('salón,',2.5),('hoy.',2.9)],3.6),S([('Un',3.7),('día',4.0),('gratis.',4.2)],5.0)],
 [(0,3.6,homelist()),(3.6,5.0,phone('app-entreno-postura.jpg','SIMULACIÓN'))],5.0,'kulakovka-dance-upbeat-pop-611603.mp3'),
}
for k,f in R.items():
    if not only or k in only: f()
