from PIL import Image, ImageDraw, ImageFilter

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Level the background grid
leveled = Image.new('RGB', (w, h))
l_pix = leveled.load()
for y in range(h):
    for x in range(w):
        r, g, b = pix[x, y]
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        is_even = (gx + gy) % 2 == 0
        grid_val = 219.0 if is_even else 148.0
        delta = grid_val - 183.5
        sat = max(r, g, b) - min(r, g, b)
        if sat < 25:
            nr = int(max(0, min(255, r - delta)))
            ng = int(max(0, min(255, g - delta)))
            nb = int(max(0, min(255, b - delta)))
            l_pix[x, y] = (nr, ng, nb)
        else:
            l_pix[x, y] = (r, g, b)

# Create polygon mask enclosing the JM monogram strictly
# We define a tight bounding mask for the JM monogram
jm_mask = Image.new('L', (w, h), 0)
draw = ImageDraw.Draw(jm_mask)

# Points outlining the JM monogram envelope:
# 1. Leftmost J hook: around x=186, y=540 to y=600
# 2. Sweep of J bottom: x=200..340, y=600..690
# 3. Bottom of M: x=340..745, y=650..695
# 4. Right edge of M: x=740..680, y=690..255
# 5. Right peak of M: x=680..690, y=255
# 6. Diagonal to center: x=680..512, y=255..560
# 7. Chevron top: x=465..555, y=270..360
# 8. Left peak of M/J: x=340..350, y=255
# 9. Left vertical stem of J: x=340..350, y=255..540
# 10. Inner cutout of J hook: x=240..330, y=540..620

# Let's draw the convex hull / polygon enclosing the JM monogram:
polygon_outer = [
    (186, 542), # J hook top left
    (186, 600), # J hook bottom left
    (240, 678), # J bottom curve
    (340, 688), # J bottom right
    (620, 688), # M bottom left
    (742, 682), # M bottom right
    (736, 520), # M right edge
    (690, 256), # M right peak
    (660, 264), # M right peak inner
    (548, 355), # Chevron right base
    (512, 274), # Chevron top peak
    (476, 355), # Chevron left base
    (364, 264), # M left peak inner
    (340, 256), # M left peak
    (334, 520), # J stem left
    (280, 520), # J inner cutout
    (240, 535), # J hook inner
    (186, 542), # Back to start
]

draw.polygon(polygon_outer, fill=255)

# Also ensure the inner cutouts are handled if needed:
# - Cutout between J and J hook: between x=250..330, y=540..610
# - Cutout inside the chevron: small triangle at (512, 310)
# - Cutout inside the M arch at bottom: (650..700, 620..680)

jm_mask.save('scratch/test_jm_poly.png')
print("Polygon mask saved!")
