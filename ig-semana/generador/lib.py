from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/nutrifitpractico-web/img/'
F='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
BG=(20,20,20);W_=(255,255,255);L=(188,252,20);A=(255,176,32);C=(255,107,94);G=(38,38,38);M=(170,170,170)
def font(s,w='Bold'): return ImageFont.truetype(F%w,s)
EF=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
def emoji(ch,size):
    im=Image.new('RGBA',(160,150),(0,0,0,0));ImageDraw.Draw(im).text((10,10),ch,font=EF,embedded_color=True)
    im=im.crop(im.getbbox());k=size/max(im.size);return im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
def text_w(t,f): return f.getlength(t)
def lines(d,y,ls,size,colors,w=1080,x0=0,gap=1.16,maxw=940,weight='Bold'):
    s=size
    while max(text_w(t,font(s,weight)) for t in ls)>maxw: s-=2
    f=font(s,weight)
    for i,t in enumerate(ls):
        c=colors[i] if isinstance(colors,list) else colors
        d.text((x0+(w-text_w(t,f))/2,y),t,font=f,fill=c); y+=int(s*gap)
    return y
def pill(d,cx,y,t,size,bg,fg,pad=36):
    f=font(size);w=text_w(t,f)+2*pad;h=int(size*1.9)
    d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),h//2,fill=bg);d.text((cx-w/2+pad,y+h/2),t,font=f,fill=fg,anchor='lm');return y+h
def logo(width):
    im=Image.open(R+'logo.webp').convert('RGB')
    # logo sobre fondo casi negro: máscara por luminosidad
    m=im.convert('L').point(lambda v:0 if v<45 else min(255,(v-45)*4))
    g=im.getchannel('G').point(lambda v:0 if v<55 else min(255,(v-55)*4))
    im=im.convert('RGBA');im.putalpha(Image.composite(m,g,m.point(lambda v:255 if v else 0)))
    im=im.crop(im.getbbox());return im.resize((width,int(im.height*width/im.width)),Image.LANCZOS)
def bg(w,h,glow=L,gy=0.55):
    s=Image.new('L',(w//8,h//8),0);ImageDraw.Draw(s).ellipse((-20,h//8*gy-60,w//8+20,h//8*gy+60),fill=46)
    s=s.filter(ImageFilter.GaussianBlur(28)).resize((w,h))
    return Image.composite(Image.new('RGB',(w,h),glow),Image.new('RGB',(w,h),BG),s).convert('RGBA')
# visuales: devuelven capa RGBA 1000 x alto
def v_emoji(chs,h=380,caps=None,col=W_):
    im=Image.new('RGBA',(1000,h),(0,0,0,0));d=ImageDraw.Draw(im);n=len(chs);cw=1000//n;sz=min(cw-40,(h-90)/1.2)
    for i,ch in enumerate(chs):
        cx=cw*i+cw//2
        d.ellipse((cx-sz*0.6,h/2-sz*0.6-30,cx+sz*0.6,h/2+sz*0.6-30),fill=G,outline=[L,A,C][i%3],width=7)
        e=emoji(ch,int(sz*0.8));im.alpha_composite(e,(cx-e.width//2,int(h/2-30-e.height/2)))
        if caps: d.text((cx,h-24),caps[i],font=font(34),fill=col,anchor='mm')
    return im
def v_list(items,h=None,mark='✓',mc=L,w=940,strike=False):
    rh=92;h=h or rh*len(items)+10;im=Image.new('RGBA',(1000,h),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,(ic,t) in enumerate(items):
        y=i*rh;d.rounded_rectangle((30,y,970,y+80),26,fill=G,outline=(70,70,70),width=2)
        e=emoji(ic,52);im.alpha_composite(e,(58,y+40-e.height//2))
        s=38
        while text_w(t,font(s,'Medium'))>780: s-=1
        d.text((140,y+40),t,font=font(s,'Medium'),fill=W_,anchor='lm')
    return im
def v_ticket(title,rows,total,h=None):
    h=h or 150+62*len(rows)+110
    im=Image.new('RGBA',(1000,h),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rectangle((150,0,850,h-20),fill=(246,244,236))
    for x in range(150,850,40): d.polygon([(x,h-20),(x+20,h),(x+40,h-20)],fill=(246,244,236))
    d.text((500,56),title,font=font(40),fill=BG,anchor='mm');d.line((190,100,810,100),fill=(150,150,150),width=3)
    y=135
    for t,bad in rows:
        d.text((190,y),t,font=font(34,'Medium'),fill=(40,40,40),anchor='lm')
        if bad:
            d.text((165,y),'✗',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32),fill=(220,40,30),anchor='mm')
        y+=62
    d.line((190,y,810,y),fill=(150,150,150),width=3)
    d.text((500,y+50),total,font=font(40),fill=(200,30,25),anchor='mm')
    return im
def v_compare(a_t,a,b_t,b,h=430):
    im=Image.new('RGBA',(1000,h),(0,0,0,0));d=ImageDraw.Draw(im)
    for x,t,items,col in ((20,a_t,a,C),(515,b_t,b,L)):
        d.rounded_rectangle((x,0,x+465,h-6),34,fill=G,outline=col,width=6)
        d.text((x+232,52),t,font=font(36),fill=col,anchor='mm')
        for i,(ic,cap) in enumerate(items):
            y=130+i*96;e=emoji(ic,66);im.alpha_composite(e,(x+34,y-e.height//2))
            d.text((x+125,y),cap,font=font(32,'Medium'),fill=W_,anchor='lm')
    return im
def v_phone(src,h=520,tag=None):
    s=Image.open(R+src).convert('RGB')
    if s.width<s.height: s=s.crop((0,290,s.width,290+int(s.width*0.95)))
    k=(h-24)/s.height;s=s.resize((int(s.width*k),h-24),Image.LANCZOS)
    im=Image.new('RGBA',(1000,h),(0,0,0,0));d=ImageDraw.Draw(im);x=(1000-s.width)//2
    d.rounded_rectangle((x-12,0,x+s.width+12,h),38,fill=(8,8,8),outline=L,width=5)
    m=Image.new('L',s.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,s.width,s.height),28,fill=255)
    im.paste(s,(x,12),m)
    if tag:
        tw=font(26).getlength(tag)+36;pill(d,min(x+s.width+tw/2+22,1000-tw/2),h//2-24,tag,26,A,BG,18)
    return im
