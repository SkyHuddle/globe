from PIL import Image, ImageDraw, ImageFont
D='/mnt/project-files/mockups/v4/add/'; F='/usr/share/fonts/opentype/inter/'
S=[('01-where-have-you-been','1  Where have you been?','First launch: tap names, the globe fills in'),('02-pull-a-pin','2  Pull a pin','Drag the plus onto the globe; a loupe names the city'),
   ('02b-let-go','2b  Let go','Colour spreads from the pin; the sticker goes to Passport'),('03-write-a-list','3  Write a list','Type or paste many places; each lights up as it is found')]
W,H=804,1748; G=72; T=80; b=Image.new('RGB',(G+len(S)*(W+G),T+H+190),'#1C1C1E'); d=ImageDraw.Draw(b)
f=ImageFont.truetype(F+'Inter-SemiBold.otf',42); q=ImageFont.truetype(F+'Inter-Regular.otf',29); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),220,fill=255); m=m.resize((W,H),Image.LANCZOS)
for i,(n,a,c) in enumerate(S):
    x=G+i*(W+G); b.paste(Image.open(D+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,T),m)
    d.text((x+8,T+H+36),a,font=f,fill='#F5F5F7'); d.text((x+8,T+H+96),c,font=q,fill='#A6A6AD'); assert d.textlength(c,font=q)<W-8,(c,d.textlength(c,font=q))
b.save(D+'00-add-board.png')
