from PIL import Image, ImageDraw, ImageFont
D='/mnt/project-files/mockups/v4/passport/'; W,H=804,1748; G,M=56,72; I='/usr/share/fonts/opentype/inter/Inter-%s.otf'
S=[('01-stick-it-in.png','1  Stick it in yourself','A new country gives you a sticker. You place it.'),('01b-stuck.png','1  Then','Down it goes, a bit crooked. 18 becomes 19.'),
   ('02-made-of-stickers.png','2  The number made of stickers','Your 19 stickers spell 19, ready to post.'),('03-turn-it-over.png','3  Turn it over','Tap a sticker to read its back: visits and one line.')]
B=Image.new('RGB',(M*2+W*4+G*3,M+H+190),'#1C1C1E'); d=ImageDraw.Draw(B)
for i,(f,a,b) in enumerate(S):
    x=M+i*(W+G); im=Image.open(D+f).convert('RGB').resize((W,H),Image.LANCZOS); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),220,fill=255); B.paste(im,(x,M),m.resize((W,H),Image.LANCZOS))
    for t,y,s,w,c in ((a,M+H+34,42,'SemiBold','#F2F2F5'),(b,M+H+96,31,'Regular','#A6A6AE')):
        ft=ImageFont.truetype(I%w,s); assert d.textlength(t,font=ft)<=W,(t,d.textlength(t,font=ft)); d.text((x+W/2,y),t,font=ft,fill=c,anchor='ma')
B.save(D+'00-passport-board.png'); print(B.size)
