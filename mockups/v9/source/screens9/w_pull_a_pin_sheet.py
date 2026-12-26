"""Working contact sheet: python3 w_pull_a_pin_sheet.py out.png a.png b.png ..."""
import sys; from PIL import Image
I = [Image.open(p).convert('RGB').resize((603, 1311), Image.LANCZOS) for p in sys.argv[2:]]; b = Image.new('RGB', (623 * len(I), 1311), '#444')
for i, a in enumerate(I): b.paste(a, (i * 623, 0))
b.save(sys.argv[1])
