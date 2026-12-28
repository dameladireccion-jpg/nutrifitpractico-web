import sys,subprocess,os
sys.path.insert(0,os.path.dirname(__file__));from lib import *
M_='/home/claude/valenciacode-system/musica/'
tracks=['kulakovka-party-pop-624646.mp3','miromaxmusic-stylish-funk-smooth-party-no-copyright-620664.mp3','kulakovka-dance-upbeat-pop-611603.mp3','kulakovka-summer-party-620566.mp3']
T='Toca el enlace 👇'
# nombre, etiqueta, titular, colores, visual, remate, cta
S0=[
('2026-12-28_2030_lista','28 DIC · SIN BROMA',['TU COMPRA','DE 7 DÍAS,','YA PENSADA'],[W_,W_,L],v_emoji(['🥚','🥦','🍗'],360,['Proteína','Verde','Base']),'Escríbenos LISTA por mensaje','Test gratis · 1 minuto'),
('2026-12-28_2115_turron','LUNES SIN PLAN',['EL TURRÓN','NO FUE.','FUE EL LUNES.'],[W_,W_,L],v_compare('Sin plan',[('🍕','Pido algo'),('🥨','Pico de pie'),('🛒','Compro al azar')],'Con plan',[('🍳','Cena en 10 min'),('📝','Lista hecha'),('✅','Ya decidido')]),'28 días · pago único desde 39 €','Empieza por el test'),
('2026-12-29_1300_ticket','SPOILER DEL CARRO',['COMPRASTE','CON HAMBRE'],[W_,C],v_ticket('SÚPER · SIN LISTA',[('Patatas "para la visita"',True),('Galletas en oferta',True),('Lechuga que morirá sola',True),('Salsa nº 7',True)],'TOTAL: cena sin resolver'),'La lista va antes que el carro','Test gratis · 1 minuto'),
('2026-12-29_1900_sinbascula','LA APP, POR DENTRO',['COMER BIEN','SIN PESAR','NADA'],[W_,W_,L],v_phone('app-comidas.webp',520),'Menú con medidas de andar por casa','Pruébala 1 día gratis'),
('2026-12-30_1300_nochevieja','MAÑANA ES NOCHEVIEJA',['CENA.','DISFRUTA.','NO CASTIGUES.'],[W_,L,W_],v_list([('🥗','Primero algo verde en el plato'),('🥂','Un vaso de agua entre brindis'),('🍽️','El 1 comes normal. Sin ayunos raros')]),'Guárdala para mañana','¿Plan para enero? Test'),
('2026-12-30_1900_postura','¿TE MIRA ALGUIEN?',['TU SENTADILLA,','EN VERDE','O EN ROJO'],[W_,L,C],v_phone('app-entreno-postura.jpg',480,'SIMULACIÓN'),'Ayuda orientativa, no médica','Haz el test'),
('2026-12-31_1100_nochevieja','ÚLTIMO DÍA DEL AÑO',['NO EMPIECES','EL 7.','EMPIEZA YA.'],[W_,W_,L],v_emoji(['🍇','🔥','💪'],360,['Uvas','28 días','Tú']),'Los 10 primeros, hasta hoy: 1 cambio gratis','Test gratis · 1 minuto'),
('2026-12-31_1800_2027','FELIZ 2027',['SUBIR LA COMPRA','SIN AHOGARTE:','ESE PROPÓSITO'],[W_,W_,L],v_emoji(['🛍️','🧳','🪜'],360,['Bolsas','Maleta','Escaleras']),'Cuidarte es hacer tus cosas sin cansarte tanto','Cuando quieras: test'),
('2027-01-01_1300_dia1','1 DE ENERO · MODO SOFÁ',['HOY NADA','HEROICO.','HAZ LA LISTA.'],[W_,W_,L],v_list([('🥚','Huevos'),('🫘','Legumbre de bote'),('🥦','Verdura congelada'),('🥛','Yogur natural'),('🍎','Fruta')]),'Haz captura. De nada.','¿La semana entera? Test'),
('2027-01-01_1900_sorteo','SORTEO DE REYES',['MENÚ + RUTINA','PARA TI,','GRATIS'],[W_,W_,L],v_emoji(['🎁','🍲','🏋️'],360,['28 días','Menú','Rutina']),'Comenta en el post · cierra dom 3, 23:59 · +18, España','Ver bases'),
('2027-01-02_1300_cena','PREGUNTA INCÓMODA',['¿QUÉ CENAS','ESTA NOCHE?'],[W_,L],v_compare('Tú ahora',[('🤷','"Ya veré"'),('🚪','Nevera x4'),('🥣','Cereales')],'Con tu app',[('📱','Abres'),('🍳','Eliges opción'),('😌','Cenas')]),'Sin pensar con hambre','Pruébala 1 día gratis'),
('2027-01-02_1900_casa','SIN GIMNASIO TAMBIÉN',['EL PIJAMA','NO PUNTÚA.','EL RESTO, SÍ.'],[W_,W_,L],v_list([('🪑','Sentadilla a una silla'),('🧱','Flexiones contra la pared'),('🌉','Puente de glúteo en el suelo')]),'Tu rutina explicada en el móvil','Pruébala 1 día gratis'),
('2027-01-03_1200_sorteo','ÚLTIMAS HORAS',['EL SORTEO','CIERRA','HOY'],[W_,W_,C],v_list([('1️⃣','Sigue a @nutrifitpractico'),('2️⃣','Comenta COMIDA o ENTRENO en el post'),('🗓️','Hoy, 3 de enero, hasta las 23:59')]),'Gratis · +18, España · bases en el enlace','Ver bases'),
('2027-01-03_1900_lunes','MAÑANA ES LUNES',['LUNES DE','VERDAD. ¿CON','PLAN O SIN?'],[W_,W_,L],v_list([('🛒','Lista de la compra hecha'),('🍳','2 cenas decididas'),('⏱️','3 huecos para moverte')]),'Si te faltan las tres, empieza por aquí','Test gratis · 1 minuto'),
]
N=[('TU NEVERA HABLA', ['COMPRASTE LECHUGA.', 'VA A MORIR.'], 'Escribe LISTA y la compra va decidida', 'Test gratis · 1 minuto'), ('JUICIO AL TURRÓN', ['EL TURRÓN', 'ES INOCENTE'], 'El culpable: lunes sin nada pensado', 'Te damos el lunes hecho'), ('PRUEBA DEL DELITO', ['FUISTE A', 'POR PAN'], 'La lista va antes que el carro', 'Test gratis · 1 minuto'), ('BÁSCULA AL CAJÓN', ['DEJA DE PESAR', 'EL ARROZ'], 'Menú con medidas de andar por casa', 'Un día de app gratis'), ('MAÑANA, A CENAR', ['NO AYUNES', 'PARA LAS UVAS'], 'Llegas con hambre y arrasas el plato', 'Guárdalo. ¿Enero? Test'), ('SÍ, TE VEMOS', ['ESO NO ES', 'UNA SENTADILLA'], 'La app te orienta. No es consejo médico', 'Pruébala'), ('ÚLTIMO AVISO', ['EL DÍA 7', 'HAY COLA'], '10 primeros, hasta hoy: 1 cambio gratis', 'Empieza por el test'), ('BRINDIS SINCERO', ['TRES BOLSAS.', 'SIN AIRE.'], 'Que 2027 no te pille en el segundo piso', 'Cuando bajes la copa: test'), ('1 DE ENERO, 13:00', ['HOY NO VAS', 'A CORRER'], 'No pasa nada. Compra esto y ya', '¿La semana entera? Test'), ('SORTEO DE REYES', ['DEJA LOS', 'CALCETINES'], 'Comenta en el post · cierra dom 3, 23:59 · +18, España', 'Ver bases'), ('PREGUNTA CON MALICIA', ['21:30.', '¿CEREALES OTRA VEZ?'], 'Decidir con hambre sale regular', 'Un día de app gratis'), ('EN PIJAMA VALE', ['EL GIMNASIO', 'ESTÁ EN TU SALÓN'], 'Una silla, una pared y el suelo', 'Un día de app gratis'), ('SE ACABA HOY', ['LUEGO ES', 'TARDE'], 'Gratis · +18, España · bases en el enlace', 'Ver bases'), ('DOMINGO DE BAJÓN', ['MAÑANA TE TOCA.', 'LO SABES.'], 'Lista, dos cenas y tres ratos para moverte', 'Test gratis · 1 minuto')]
S=[(a[0],n[0],n[1],[W_,a[3][-1]] if len(n[1])==2 else a[3],a[4],n[2],n[3]) for a,n in zip(S0,N)]

only=sys.argv[1:]
for i,(name,tag,head,cols,vis,rem,cta) in enumerate(S):
    D='/home/claude/pack28/layers/'+name;os.makedirs(D,exist_ok=True)
    acc=C if 'ticket' in name else (A if 'sorteo' in name else L)
    base=bg(1080,1920,acc);lg=logo(200);base.alpha_composite(lg,(440,240))
    pill(ImageDraw.Draw(base),540,240+lg.height+14,tag,30,acc,BG,26);st=Image.new('RGBA',(1080,2160),(0,0,0,0));sd=ImageDraw.Draw(st)
    for k in range(-1080,2160,240): sd.polygon([(0,k),(1080,k+540),(1080,k+600),(0,k+60)],fill=acc+(22,))
    st.save(D+'/stripes.png');base.convert('RGB').save(D+'/bg.png')
    y0=240+lg.height+90
    h=Image.new('RGBA',(1080,400),(0,0,0,0));size=84 if len(head)==3 else 108
    hb=lines(ImageDraw.Draw(h),0,head,size,cols);h=h.crop((0,0,1080,hb+10));h.save(D+'/head.png')
    vy=y0+h.height+22
    room=1215-vy
    if vis.height>room:
        k=room/vis.height;vis=vis.resize((int(vis.width*k),room),Image.LANCZOS)
    vis.save(D+'/vis.png')
    vy=vy+max(0,(1215-vy-vis.height)//2)
    c=Image.new('RGBA',(1080,170),(0,0,0,0));d=ImageDraw.Draw(c)
    lines(d,0,[rem],36,W_,maxw=920,weight='Medium')
    ct=cta.replace(' 👇','')
    y1=pill(d,540,62,ct,36,L,BG,40);d.polygon([(516,y1+12),(564,y1+12),(540,y1+40)],fill=L);c.save(D+'/cta.png')
    f=D+'/poster.png'
    p=Image.open(D+'/bg.png').convert('RGBA');p.alpha_composite(h,(0,y0));p.alpha_composite(vis,((1080-vis.width)//2,vy));p.alpha_composite(c,(0,1232));p.convert('RGB').save(f)
    ig=Image.open(D+'/bg.png').convert('RGBA');ig.alpha_composite(Image.open(D+'/stripes.png').crop((0,0,1080,1920)));ig.alpha_composite(h,(0,y0))
    py=y0+h.height+12;ig.alpha_composite(c.crop((0,60,1080,170)),(0,py))
    v=vis
    if v.height>360: v=v.resize((int(v.width*360/v.height),360),Image.LANCZOS)
    vy2=1025+(360-v.height)//2;ig.alpha_composite(v,((1080-v.width)//2,vy2))
    lines(ImageDraw.Draw(ig),1395,[rem],34,W_,maxw=940,weight='Medium');ig.convert('RGB').save(f'/home/claude/up/{name}.png')
    if py+110>885: print('OJO',name,py)
    if only and only[0]=='posters': continue
    tr=tracks[i%4];vx=(1080-vis.width)//2
    fc=(f"[0][5]overlay=x=0:y='-mod(t*240,240)'[s];"
        f"[s][1]overlay=x='36*sin(55*t)*max(0,1-t/0.6)':y='{y0}+22*sin(71*t)*max(0,1-t/0.6)'[a];"
        f"[a][2]overlay=x='{vx}+1100*pow(max(0,1-t/0.45),3)':y='{vy}+9*sin(3*t)'[b];"
        f"[b][3]overlay=x=0:y='1232+700*pow(max(0,1-(t-0.7)/0.4),3)+8*abs(sin(3.6*t))':format=auto,"
        f"scale=w='trunc(1080*(1+0.14*max(0,1-t/0.35))/2)*2':h=-2:eval=frame,crop=1080:1920,format=yuv420p[v]")
    cmd=['ffmpeg','-y','-loglevel','error','-framerate','30','-loop','1','-i',D+'/bg.png','-framerate','30','-loop','1','-i',D+'/head.png','-framerate','30','-loop','1','-i',D+'/vis.png','-framerate','30','-loop','1','-i',D+'/cta.png','-ss',str(8+7*(i//4)),'-i',M_+tr,'-framerate','30','-loop','1','-i',D+'/stripes.png',
      '-filter_complex',fc,'-map','[v]','-map','4:a','-t','9','-r','30','-c:v','libx264','-preset','veryfast','-crf','22','-c:a','aac','-b:a','128k','-af','afade=t=out:st=8.2:d=0.8','-movflags','+faststart',f'/home/claude/pack28/out/{name}.mp4']
    subprocess.run(cmd,check=True);print(name,tr.split('-')[1])
