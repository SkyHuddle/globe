"""python3 q_widgets_look.py out.png height file [file...]   several pictures side by side, scaled to one height (for checking only)."""
import sys
from PIL import Image
o, h, *fs = sys.argv[1:]; h = int(h); I = [Image.open(f).convert('RGB') for f in fs]; I = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in I]
B = Image.new('RGB', (sum(i.width for i in I) + 10 * (len(I) - 1), h), (120, 120, 120)); x = 0
for i in I: B.paste(i, (x, 0)); x += i.width + 10
B.save(o); print(B.size)
