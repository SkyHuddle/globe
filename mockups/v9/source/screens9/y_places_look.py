import sys; from PIL import Image
D='/mnt/project-files/mockups/v7/places-tab/'; F=[Image.open(D+f).convert('RGB').resize((900,1957),Image.LANCZOS) for f in sys.argv[2:]]
B=Image.new('RGB',(910*len(F),1957)); [B.paste(f,(i*910,0)) for i,f in enumerate(F)]; B.save('/home/user/v2/out/v7/look-y-places-%s.png'%sys.argv[1])
