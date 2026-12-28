import sys,os;sys.path.insert(0,os.path.dirname(__file__));from lib import *
O='/home/claude/pack28/out/'
def base(h=1350,acc=L,logow=180,ly=60):
    b=bg(1080,h,acc,0.55);lg=logo(logow);b.alpha_composite(lg,(540-logow//2,ly));return b,ImageDraw.Draw(b),ly+lg.height
def save(b,n): b.convert('RGB').save(O+n,quality=94)
def paste(b,v,y): b.alpha_composite(v,((1080-v.width)//2,y))
# carrusel
b,d,y=base()
y=lines(d,y+50,['TU CUÑADO REPITE.','TÚ TAMBIÉN.'],130,[W_,L],maxw=980)
paste(b,v_emoji(['🦐','🍖','🍰'],460),y+40)
lines(d,1080,['Guía para salir vivo de tres comilonas'],40,W_,weight='Medium')
pill(d,540,1180,'Desliza',38,L,BG);save(b,'carrusel_2026-12-30_1900_1.jpg')
SL=[
(['NO LLEGUES','CON HAMBRE'],[('🍎','Una fruta a media mañana'),('🥛','Un yogur natural antes de salir'),('💧','Agua desde que te levantas')],'Con hambre gana el picoteo. Siempre.'),
(['EMPIEZA','POR LO VERDE'],[('🥗','Ensalada o verdura primero'),('🦐','Luego la proteína'),('🥖','Y después, lo demás')],'No prohíbes nada: cambias el orden.'),
(['ELIGE TU','CAPRICHO'],[('🍰','El que de verdad te gusta'),('🪑','Sentado y saboreando'),('🙅','El que te da igual, pasa')],'Mazapán por compromiso: no, gracias.'),
(['LA BANDEJA,','LEJOS'],[('🍬','Sírvete en tu plato'),('↔️','La fuente, al otro lado'),('🗣️','Sobremesa con café o infusión')],'Lo que tienes delante, te lo comes.'),
(['AL DÍA SIGUIENTE,','NORMAL'],[('🍳','Desayuno como siempre'),('🚶','Un paseo, sin penitencias'),('❌','Nada de ayunos de castigo')],'Una comida no decide tu mes.'),
]
for i,(t,it,r) in enumerate(SL,2):
    b,d,y=base()
    pill(d,540,y+28,f'{i-1} de 5',32,A,BG,28)
    y=lines(d,y+115,t,110,[W_,L],maxw=980)
    paste(b,v_list(it),y+150)
    lines(d,1120,[r],40,W_,weight='Medium',maxw=960);save(b,f'carrusel_2026-12-30_1900_{i}.jpg')
b,d,y=base()
y=lines(d,y+55,['¿Y EN ENERO,','QUÉ?'],130,[W_,L])
paste(b,v_phone('app-comidas.webp',340),y+20)
lines(d,990,['Menú de súper y rutina en tu móvil','28 días · pago único desde 39 €'],40,[W_,W_],weight='Medium')
pill(d,540,1115,'Escríbenos TEST por mensaje',40,L,BG)
lines(d,1225,['Guárdalo y mándaselo a quien repite turrón'],32,M,weight='Medium');save(b,'carrusel_2026-12-30_1900_7.jpg')
# post LISTA
b,d,y=base(acc=A)
y=lines(d,y+45,['COMPRASTE','LECHUGA.','VA A MORIR.'],128,[W_,W_,L])
paste(b,v_emoji(['🥚','🥦','🫘','🍎'],360),y+20)
pill(d,540,1120,'Comenta LISTA y te la enviamos',40,L,BG)
lines(d,1225,['7 días de compra ya decididos. Gratis.'],34,W_,weight='Medium');save(b,'post_2026-12-28_1900_lista.jpg')
# la lista (se envia por DM a quien escriba LISTA)
b,d,y=base(logow=140,ly=40)
y=lines(d,y+22,['TU COMPRA DE 7 DÍAS'],66,L)
S=[('🥚 Proteína',L,['Huevos · Pollo · Merluza congelada','Atún al natural · Yogur natural']),('🫘 Legumbre y base',A,['Lentejas y garbanzos de bote','Arroz · Avena · Patata · Pan']),('🥦 Verde y fruta',L,['Ensalada en bolsa · Brócoli congelado','Tomate · Pimiento · Cebolla','Manzana · Plátano · Naranja'])]
y+=16
for t,c,ls in S:
    h=78+44*len(ls);d.rounded_rectangle((60,y,1020,y+h),26,fill=G,outline=c,width=3)
    e=emoji(t[0],40);b.alpha_composite(e,(92,y+18));d.text((150,y+40),t[2:],font=font(36),fill=c,anchor='lm')
    for i,l in enumerate(ls): d.text((92,y+90+44*i),l,font=font(31,'Medium'),fill=W_,anchor='lm')
    y+=h+14
d.text((540,y+28),'7 CENAS CON ESO',font=font(40),fill=L,anchor='mm');y+=66
for i,l in enumerate(['Lun · Tortilla y ensalada','Mar · Lentejas con verdura','Mié · Pollo, arroz y pimiento','Jue · Merluza, patata y brócoli','Vie · Garbanzos con atún y tomate','Sáb · Tu capricho, sin culpa','Dom · Revuelto de lo que quede']):
    d.text((160,y+i*38),l,font=font(29,'Medium'),fill=W_,anchor='lm')
lines(d,1308,['Orientativa: no sustituye consejo médico'],22,M,weight='Regular');save(b,'lista_compra_7_dias.jpg')
# tarjetas 1080x1920
def card(n,tag,head,cols,vis,sub,cta,acc):
    b,d,y=base(1920,acc,230,240)
    y=pill(d,540,y+20,tag,32,acc,BG,28)
    y=lines(d,y+25,head,92,cols,maxw=960)
    if y+30+vis.height>1270: vis=vis.resize((int(vis.width*(1270-y-30)/vis.height),1270-y-30))
    paste(b,vis,y+30);lines(d,1285,[sub],36,W_,weight='Medium');pill(d,540,1350,cta,40,L,BG);save(b,n)
card('tarjeta_A_turron.jpg','LUNES',['EL TURRÓN','ES INOCENTE'],[W_,L],v_emoji(['🍬','🗓️','🤷'],320),'El culpable: el lunes sin nada pensado','Haz el test gratis',L)
card('tarjeta_B_valoracion.jpg','1 MINUTO',['¿QUÉ CENAS','HOY? NI IDEA.'],[W_,L],v_emoji(['⏱️','📋','📩'],320),'Valoración nutricional gratis en 60 s','Empieza ahora',A)
card('tarjeta_C_yano7.jpg','SIN ESPERAR A REYES',['EL DÍA 7','HAY COLA'],[W_,C],v_phone('app-entreno.webp',430),'Empieza hoy · pago único desde 39 €','Haz el test gratis',L)
