# Compare un rendu à sa référence : l'une au-dessus de l'autre, et en superposition (fondu à 50 %, et les contours du rendu sur la référence).
# usage : python3.14 comparer.py <référence> <rendu> <sortie_sans_extension>
import sys
from PIL import Image, ImageChops, ImageFilter, ImageOps
ref, ren, out = sys.argv[1:4]
b = Image.open(ren).convert('RGB'); a = Image.open(ref).convert('RGB').resize(b.size, Image.LANCZOS)
W, H = b.size; g = 12
pile = Image.new('RGB', (W, 2 * H + g), (239, 239, 239)); pile.paste(a, (0, 0)); pile.paste(b, (0, H + g)); pile.save(out + '-cote-a-cote.png')
fondu = Image.blend(a, b, 0.5)
bords = ImageOps.autocontrast(b.convert('L').filter(ImageFilter.FIND_EDGES)).point(lambda v: 255 if v > 60 else 0)
trait = a.copy(); trait.paste((255, 40, 200), mask=bords)
sup = Image.new('RGB', (W, 2 * H + g), (239, 239, 239)); sup.paste(fondu, (0, 0)); sup.paste(trait, (0, H + g)); sup.save(out + '-superposition.png')
print('ok', out)
