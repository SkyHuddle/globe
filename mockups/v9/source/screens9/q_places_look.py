import sys; from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); F=[Image.open(f).convert('RGB') for f in sys.argv[3:]]; F=[f.resize((round(f.width*h/f.height),h),Image.LANCZOS) for f in F]
B=Image.new('RGB',(sum(f.width+10 for f in F),h)); x=0
for f in F: B.paste(f,(x,0)); x+=f.width+10
B.save('/home/user/v2/out/v9/places-tab/look-%s.png'%o); print(B.size)
