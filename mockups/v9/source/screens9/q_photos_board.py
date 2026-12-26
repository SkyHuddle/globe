from PIL import Image, ImageDraw, ImageFont
D='/mnt/project-files/mockups/v9/photos/'; F='/usr/share/fonts/opentype/inter/'
S=[('01-offer','1  The offer','Photos turn into our markers'),('02-before-asking','2  Before the system asks','What we read, what we never do'),('03-looking','3  Looking','You can leave; nothing is added yet'),('04-found','4  Found','All ticked, one button adds them'),('05-were-you-here','5  Were you here?','Doubtful ones arrive unticked, with why'),
   ('06-nothing-found','6  Nothing found','Says why, and the way on'),('07-added','7  Added','6 cities became 44; Undo is there'),('08-add-sheet-row','8  The lasting way in','One row under the search field'),('09a-wall-before','9a  Choice: on the first wall','First launch 03 plus one quiet line'),('09-wall-with-photos','9  Choice: ticked by photos','Countries and years at once')]
W,H=540,1174; G=48; b=Image.new('RGB',(G+5*(W+G),2*(H+150)+G),'#1C1C1E'); d=ImageDraw.Draw(b); f=ImageFont.truetype(F+'Inter-SemiBold.otf',30); q=ImageFont.truetype(F+'Inter-Regular.otf',24)
m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),150,fill=255); m=m.resize((W,H),Image.LANCZOS)
for i,(n,a,c) in enumerate(S):
    x=G+i%5*(W+G); y=G+i//5*(H+150); b.paste(Image.open(D+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS),(x,y),m); d.text((x+6,y+H+22),a,font=f,fill='#F5F5F7'); d.text((x+6,y+H+64),c,font=q,fill='#A6A6AD'); assert d.textlength(c,font=q)<W and d.textlength(a,font=f)<W
b.save(D+'00-photos-board.png'); print(b.size); b.resize((2000,int(b.height*2000/b.width)),3).save('/home/user/v2/out/v9/photos/l.png')
