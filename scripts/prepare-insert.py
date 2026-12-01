"""Recover the printed distance glyphs without OCR or invented distance values.

Usage: python scripts/prepare-insert.py path/to/betétlap.pdf
Requires PyMuPDF, NumPy, SciPy and Pillow. Routine video rendering needs only
the committed atlas/registration JSON, Pillow and ffmpeg.
"""
from pathlib import Path
import hashlib, json, math, sys
import fitz
import numpy as np
from scipy.ndimage import label, find_objects
from PIL import Image, ImageChops

A = Path(__file__).resolve().parent / 'demo-assets'
pdf = Path(sys.argv[1])
document = fitz.open(pdf)
page = document[0]
# Upright lower-left panel; Kecskemét is the sixth of nine origin columns.
panel = (690, 2656, 3355, 4518)
pix = page.get_pixmap(matrix=fitz.Matrix(1, 1), clip=fitz.Rect(panel))
image = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
components, _ = label(np.asarray(image).min(2) < 130)
digits, dots = [], []
for index, slices in enumerate(find_objects(components), 1):
    if slices is None:
        continue
    y, x = slices
    w, h = x.stop-x.start, y.stop-y.start
    area = int((components[slices] == index).sum())
    box = (x.start, y.start, x.stop, y.stop)
    if .85 < w/h < 1.15 and 21 < w < 28 and area/(w*h) > .7:
        dots.append(box)
    elif 10 <= h <= 21 and 1 <= w <= 15:
        digits.append(box)

rows = []
for box in sorted(digits, key=lambda b: (b[1]+b[3])/2):
    yc = (box[1]+box[3])/2
    if rows and abs(yc-rows[-1][0]) < 3:
        rows[-1][1].append(box)
    else:
        rows.append([yc, [box]])
groups = list(dots)
for _, row in rows:
    group = []
    for box in sorted(row):
        if group and box[0]-group[-1][2] > 7:
            groups.append((group[0][0], min(b[1] for b in group), group[-1][2], max(b[3] for b in group)))
            group = []
        group.append(box)
    if group:
        groups.append((group[0][0], min(b[1] for b in group), group[-1][2], max(b[3] for b in group)))

circles = json.loads((A/'psd_apertures.json').read_text())
def center(box):
    return ((box[0]+box[2])/2, (box[1]+box[3])/2)
# The eight self-distance dots register the physical sheet to the front.
# Each tuple: origin, origin-column, dot position within panel, front aperture.
references = [
    ('Mosonmagyaróvár',0,(439,561),51), ('Miskolc',1,(1665,489),221),
    ('Komárom',2,(753,703),60), ('Kiskunhalas',3,(1208,1380),160),
    ('Keszthely',4,(420,1167),78), ('Kaposvár',6,(797.5,1344.5),109),
    ('Jászberény',7,(1484,809),204), ('Hódmezővásárhely',8,(1701.5,1344.5),165)
]
ax, step, offset = np.linalg.lstsq(
    [[p[0], column, 1] for _,column,p,_ in references],
    [center(circles[i]['box'])[0] for _,_,_,i in references], rcond=None)[0]
ay, dy = np.linalg.lstsq(
    [[p[1],1] for _,_,p,_ in references],
    [center(circles[i]['box'])[1] for _,_,_,i in references], rcond=None)[0]
dx = offset + 5*step
entries = []
atlas = Image.new('RGBA', (2048, math.ceil((len(circles)-2)/16)*96))
large = page.get_pixmap(matrix=fitz.Matrix(3,3), clip=fitz.Rect(panel))
large_image = Image.frombytes('RGB',(large.width,large.height),large.samples).convert('L')
# Keep every origin column for physical sliding, rather than only the
# Kecskemét samples. Render the original outlined sheet at twice native scale.
large_image.resize((pix.width*2,pix.height*2),Image.Resampling.LANCZOS).save(A/'insert-panel.webp',lossless=True,method=6)
used = set()
for i, circle in enumerate(circles):
    if i in (0, 233):  # globe artwork and diagonal city-selection opening
        continue
    mx, my = center(circle['box'])
    px, py = (mx-dx)/ax, (my-dy)/ay
    def distance(box):
        x,y = center(box)
        return math.hypot(x-px,y-py)
    box = min(groups, key=distance)
    if distance(box) > 10 or box in used:
        raise ValueError(f'Aperture {circle["name"]} requires manual registration review')
    used.add(box)
    grey = large_image.crop(tuple(v*3 for v in (box[0]-1,box[1]-1,box[2]+1,box[3]+1)))
    glyph = Image.new('RGBA',grey.size,'#262532')
    glyph.putalpha(ImageChops.invert(grey))
    n = len(entries)
    x,y = (n%16)*128,(n//16)*96
    if glyph.width > 128 or glyph.height > 96:
        raise ValueError('Glyph exceeds atlas cell')
    atlas.alpha_composite(glyph,(x,y))
    entries.append({'object':circle['name'],'source_box':list(box),
                    'registration_error':round(distance(box),4),
                    'atlas_box':[x,y,x+glyph.width,y+glyph.height]})
atlas.save(A/'insert-glyphs.webp',lossless=True,method=6)
metadata = {'source':pdf.name,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
            'page':1,'panel':list(panel),'origin':'Kecskemét','origin_column':5,
            'registration':{'scale_x':ax,'scale_y':ay,'offset_x':dx,'offset_y':dy,
                            'column_pitch':float(-step),'offset_x_origin0':float(offset)},
            'note':'Original printed glyphs, no OCR or current route calculations.',
            'glyphs':entries}
(A/'insert-registration.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
print(f'Extracted {len(entries)} original distance glyphs; maximum registration error {max(e["registration_error"] for e in entries):.2f}px.')
