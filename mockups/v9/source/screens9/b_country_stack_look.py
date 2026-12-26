"""Contact sheet for checking, scratch only."""
from PIL import Image
import sys
D='/mnt/project-files/mockups/v5/country-stack/'; N=['01-stack','02-country-open','03-united-states','04-search','05-by-continent']
im=Image.new('RGB',(5*640,1391))
for i,n in enumerate(N): im.paste(Image.open(D+n+'.png').convert('RGB').resize((630,1370),Image.LANCZOS),(i*640,0))
im.save('/home/user/v2/out/v5/country-stack/look.png')
