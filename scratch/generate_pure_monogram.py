from PIL import Image, ImageFilter, ImageDraw
import math

# Load the original image
orig = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = orig.size
orig_pix = orig.load()

# Step 1: Accurate Polygon Mask of the JM Monogram
# Follow the exact outer contour of the metallic JM lettermark
poly_mask = Image.new('L', (w, h), 0)
draw_poly = ImageDraw.Draw(poly_mask)

# Points outlining the JM monogram envelope tightly:
polygon_outer = [
    (186, 542), # Punta gancho J
    (186, 600), # Gancho J exterior izquierdo
    (240, 678), # Curva inferior J
    (340, 688), # Base inferior J
    (620, 688), # Base pata central M
    (742, 682), # Base pata derecha M
    (736, 520), # Borde exterior derecho M
    (690, 256), # Pico superior derecho M
    (660, 264), # Interior pico derecho
    (548, 355), # Base derecha chevron
    (512, 274), # Vértice superior chevron
    (476, 355), # Base izquierda chevron
    (364, 264), # Interior pico izquierdo M
    (340, 256), # Pico superior izquierdo M/J
    (334, 520), # Columna izquierda J
    (280, 520), # Corte interior gancho J
    (240, 535), # Interior gancho J
    (186, 542), # Cierre
]
draw_poly.polygon(polygon_outer, fill=255)
poly_pix = poly_mask.load()

# Step 2: Extract monogram pixels with precise alpha
# Create a high-res RGBA image
jm_clean = Image.new('RGBA', (w, h), (0, 0, 0, 0))
jm_pix = jm_clean.load()

# To get clean edges without background checkerboard bleeding:
# We know the checkerboard values are ~219 (light) and ~148 (dark) with 0 saturation.
# The metallic border of JM has dark slate color: R, G, B in [25, 75].
# The neon tubes have high saturation (cyan/blue).
# The glass reflections have high brightness with tint.

for y in range(h):
    for x in range(w):
        if poly_pix[x, y] == 255:
            r, g, b = orig_pix[x, y]
            gx = int(x * 50 / 1024)
            gy = int(y * 50 / 1024)
            is_even = (gx + gy) % 2 == 0
            grid_val = 219.0 if is_even else 148.0
            
            sat = max(r, g, b) - min(r, g, b)
            diff = abs(r - grid_val)
            
            # Check if this pixel is the background grid showing through
            is_bg = (sat <= 4 and diff <= 12)
            
            if not is_bg:
                # Level out any background delta modulation
                delta = grid_val - 183.5
                if sat < 20:
                    nr = int(max(0, min(255, r - delta)))
                    ng = int(max(0, min(255, g - delta)))
                    nb = int(max(0, min(255, b - delta)))
                else:
                    nr, ng, nb = r, g, b
                jm_pix[x, y] = (nr, ng, nb, 255)

# Step 3: Anti-aliasing with sub-pixel edge feathering
alpha = jm_clean.split()[3]
# Erode slightly (1px) to kill any single-pixel edge noise, then smooth
alpha_smooth = alpha.filter(ImageFilter.GaussianBlur(1.2))
jm_clean.putalpha(alpha_smooth)

# Step 4: Crop tightly to the monogram
bbox = jm_clean.getbbox()
print("Monogram bbox:", bbox)
cropped = jm_clean.crop(bbox)

# Save test renders on:
# 1. Transparent PNG
cropped.save('scratch/jm_pure_transparent.png')

# 2. On Light Blue Login Header (#DCEAF7)
cw, ch = cropped.size
login_test_light = Image.new('RGBA', (cw + 60, ch + 60), (220, 234, 247, 255))
login_test_light.alpha_composite(cropped, (30, 30))
login_test_light.save('scratch/test_on_login_light_clean.png')

# 3. On Dark Slate (#1E293B)
login_test_dark = Image.new('RGBA', (cw + 60, ch + 60), (30, 41, 59, 255))
login_test_dark.alpha_composite(cropped, (30, 30))
login_test_dark.save('scratch/test_on_login_dark_clean.png')

# 4. On Pure White (#FFFFFF)
test_white = Image.new('RGBA', (cw + 60, ch + 60), (255, 255, 255, 255))
test_white.alpha_composite(cropped, (30, 30))
test_white.save('scratch/test_on_white.png')

print("All test composites saved successfully!")
