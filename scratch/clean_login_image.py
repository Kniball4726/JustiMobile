import math
from PIL import Image, ImageFilter

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795904137720_4a0ec117.jpg')
w, h = im.size
pix = im.load()

# Level the background checkerboard
# On 50x50 grid:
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

# Build comprehensive mask for:
# 1. JM Monogram (metallic frame, neon tubes, chevron)
# 2. Wave aura texture
# 3. Circuit board traces & glowing nodes
# 4. Outer soft fade
cx, cy = 512, 501
clean_login = Image.new('RGBA', (w, h), (0, 0, 0, 0))
cl_pix = clean_login.load()

# Bounding box of content: x in [65, 960], y in [105, 895]
for y in range(h):
    for x in range(w):
        r, g, b = l_pix[x, y]
        sat = max(r, g, b) - min(r, g, b)
        lum = 0.299*r + 0.587*g + 0.114*b
        dist = math.hypot(x - cx, y - cy)
        
        blue_excess = b - r
        green_excess = g - r
        
        # Central metallic body
        is_metal = (dist < 320 and lum < 95 and sat < 25)
        is_refl = (dist < 320 and lum > 210 and sat > 6)
        
        # Neon lines & circuits
        is_neon_or_circuit = (blue_excess > 14 or green_excess > 12) and (b > 60 or g > 60)
        
        # Wave aura in center
        is_wave = (dist < 380 and (blue_excess > 6 or lum < 120) and sat > 8)
        
        # Circuit nodes
        is_node = (dist < 490 and sat > 18 and (b > 130 or g > 130))
        
        if is_metal or is_refl or is_neon_or_circuit or is_wave or is_node:
            cl_pix[x, y] = (r, g, b, 255)

# Crop to content bounding box
bbox = clean_login.getbbox()
print("Login image content bbox:", bbox)
cropped = clean_login.crop(bbox)

# Add a subtle 15px border padding for clean aesthetic
pad = 16
padded = Image.new('RGBA', (cropped.size[0] + pad*2, cropped.size[1] + pad*2), (0, 0, 0, 0))
padded.paste(cropped, (pad, pad))

padded.save('scratch/login_cleaned.png')
print("Saved scratch/login_cleaned.png with size:", padded.size)
