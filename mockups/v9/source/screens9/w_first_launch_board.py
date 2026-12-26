"""Board of the first launch, v7.  python3 w_first_launch_board.py"""
from PIL import Image, ImageDraw, ImageFont
D='/mnt/project-files/mockups/v7/first-launch/'; F='/usr/share/fonts/opentype/inter/'
S=[('01-wheres-home','1  Where’s home?','One question, no sign-up, and why it is asked'),('02-home-lands','2  Home lands','Home’s state fills in: 1 country, 1 state, 1 city'),
   ('03-the-wall','3  The wall','Tap a name, the globe colors in, the count climbs'),('03b-three-is-enough','3b  Three is enough','Stop any time; the rest is a plain list, A to Z'),
   ('04-us-states','4  US states','Fifty and DC on one screen, or as a list'),('05-ready','5  Ready','The tabs arrive; the tail shows where the passport is'),
   ('06-places-first-minute','6  The first minute after','Only the first two bars ask for a city'),('07-search','7  Search on the wall','A tap on a match ticks it; the globe follows'),
   ('08-photos-later','8  Some days later','The photo offer: once, in Places, easy to refuse')]
W,H=804,1748; G=72; T=80; b=Image.new('RGB',(G+len(S)*(W+G),T+H+190),'#1C1C1E'); d=ImageDraw.Draw(b)
f=ImageFont.truetype(F+'Inter-SemiBold.otf',42); q=ImageFont.truetype(F+'Inter-Regular.otf',30); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),220,fill=255); m=m.resize((W,H),Image.LANCZOS)
for i,(n,a,c) in enumerate(S):
    x=G+i*(W+G); b.paste(Image.open(D+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,T),m)
    d.text((x+8,T+H+36),a,font=f,fill='#F5F5F7'); d.text((x+8,T+H+96),c,font=q,fill='#A6A6AD'); assert d.textlength(c,font=q)<W-8,(c,d.textlength(c,font=q))
b.save(D+'00-first-launch-board.png')
