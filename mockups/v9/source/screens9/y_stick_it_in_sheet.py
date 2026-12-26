"""scratch: `sheet files...` side by side, or `crop file x0 y0 x1 y1` in points"""
import sys; from PIL import Image
D = '/mnt/project-files/mockups/v7/stick-it-in/'; O = '/home/user/v2/out/v7/stick-it-in/'; m, *F = sys.argv[1:]
if m == 'crop': Image.open(D + F[0]).crop([int(float(v) * 3) for v in F[1:5]]).save(O + '_c.png')
else:
    B = Image.new('RGB', (len(F) * 640, 1370), '#444')
    for i, f in enumerate(F): B.paste(Image.open(D + f).convert('RGB').resize((630, 1370), Image.LANCZOS), (i * 640, 0))
    B.save(O + '_sheet.png')
