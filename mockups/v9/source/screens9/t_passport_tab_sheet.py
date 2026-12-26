"""Quick side-by-side for review (scratch). usage: files..."""
import sys; from PIL import Image
D='/mnt/project-files/mockups/v6/passport-tab/'; F=sys.argv[1:]; B=Image.new('RGB',(len(F)*640,1370),'#444')
for i,f in enumerate(F): B.paste(Image.open(D+f).convert('RGB').resize((630,1370),Image.LANCZOS),(i*640,0))
B.save('/home/user/v2/out/v6/passport-tab/_sheet.png')
