"""Board of the first launch, final pass. One picture per screen, in the order a person meets them.  python3 y_first_launch_board.py"""
from PIL import Image, ImageDraw, ImageFont
D='/mnt/project-files/mockups/v7/first-launch/'; F='/usr/share/fonts/opentype/inter/'
S=[('01-wheres-home','1  Where’s home?','One question, no sign-up, and why it is asked'),('02-home-lands','2  Home lands','Home’s state fills in: 1 country, 1 state, 1 city'),
   ('03-the-wall','3  The wall','Tap a name, the globe colours in, the count climbs'),('03b-three-is-enough','3b  Three is enough','Stop any time; the A to Z list ticks like the wall'),
   ('07-search','7  Search on the wall','A tap on a match ticks it; Done goes back'),
   ('04-us-states','4  US states','The list button has its own place beside Done'),('04b-states-as-a-list','4b  The same as a list','Full names; DC is yours but is not counted'),
   ('05-ready','5  Ready','One sticker is left: home’s. The dot says so'),('05b-then-the-plus','5b  Next time on the Map','Sticker is in, dot is off; now the plus is pointed out'),
   ('06-places-first-minute','6  The first minute after','Dot on: assumes home’s sticker is not stuck in yet'),('09-country-with-no-cities','9  A country with no cities','Bahamas opened: one thing to do, and a year if you like'),
   ('08-photos-later','8  Some days later','The photo offer: smaller, both answers on one row')]
W,H=804,1748; G=72; T=80; b=Image.new('RGB',(G+len(S)*(W+G),T+H+190),'#1C1C1E'); d=ImageDraw.Draw(b)
f=ImageFont.truetype(F+'Inter-SemiBold.otf',42); q=ImageFont.truetype(F+'Inter-Regular.otf',30); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),220,fill=255); m=m.resize((W,H),Image.LANCZOS)
for i,(n,a,c) in enumerate(S):
    x=G+i*(W+G); b.paste(Image.open(D+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,T),m)
    d.text((x+8,T+H+36),a,font=f,fill='#F5F5F7'); d.text((x+8,T+H+96),c,font=q,fill='#A6A6AD'); assert d.textlength(c,font=q)<W-8,(c,d.textlength(c,font=q))
b.save(D+'00-first-launch-board.png')
