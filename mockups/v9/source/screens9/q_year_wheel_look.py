"""Side by side at 2x, for looking only."""
import sys, glob
from PIL import Image
F = [sorted(glob.glob(f"/mnt/project-files/mockups/v9/year-wheel/{n}-*.png"))[0] for n in sys.argv[1:]]
b = Image.new('RGB', (680 * len(F) - 10, 1457), '#444')
for i, f in enumerate(F): b.paste(Image.open(f).convert('RGB').resize((670, 1457), Image.LANCZOS), (i * 680, 0))
b.save('/home/user/v2/out/v9/year-wheel/look.png')
