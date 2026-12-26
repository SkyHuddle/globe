"""Contact strip for checking. q_share_look.py out.png height file..."""
import sys; from PIL import Image
o, h, fs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; I = [Image.open(f).convert('RGB') for f in fs]; I = [a.resize((round(a.width * h / a.height), h), Image.LANCZOS) for a in I]
W = Image.new('RGB', (sum(a.width + 16 for a in I), h), (60, 60, 60)); x = 0
for a in I: W.paste(a, (x, 0)); x += a.width + 16
W.save(o)
