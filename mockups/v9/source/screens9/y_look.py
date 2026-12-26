import sys
from PIL import Image
D='/mnt/project-files/mockups/v7/pull-a-pin/'; F=sys.argv[2:]
o=Image.new('RGB',(610*len(F),1304))
for i,f in enumerate(F): o.paste(Image.open(D+f+'.png').convert('RGB').resize((600,1304),3),(i*610,0))
o.save('/home/user/v2/out/v7/pull-a-pin/'+sys.argv[1]+'.png')
