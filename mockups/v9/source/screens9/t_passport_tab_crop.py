"""scratch: file x0 y0 x1 y1 (pt) -> 3x crop"""
import sys; from PIL import Image
f,*b=sys.argv[1:]; Image.open('/mnt/project-files/mockups/v6/passport-tab/'+f).crop([int(float(v)*3) for v in b]).save('/home/user/v2/out/v6/passport-tab/_c.png')
