from PIL import Image, ImageFilter
import math

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Create pure clean mask:
# Central JM emblem + glowing neon lines + circuits
# Exclude gray checkerboard shadow completely
clean_transparent = Image.new('RGBA', (w, h), (0, 0, 0, 0))
ct_pix = clean_transparent.load()

cx, cy = 512, 501

for y in range(h):
    for x in range(w):
        r, g, b = pix[x, y]
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        is_even = (gx + gy) % 2 == 0
        grid_val = 219.0 if is_even else 148.0
        delta = grid_val - 183.5
        
        sat = max(r, g, b) - min(r, g, b)
        lum = 0.299*r + 0.587*g + 0.114*b
        dist = math.hypot(x - cx, y - cy)
        
        blue_excess = b - r
        green_excess = g - r
        
        # 1. Central metallic body of JM (within radius 320)
        # Metallic frame: dark slate
        is_central_metal = (dist < 320 and lum < 88 and sat < 25)
        # Metallic highlight reflection
        is_central_reflection = (dist < 320 and lum > 215 and sat > 8)
        
        # 2. Glowing cyan/blue tubes and circuit lines (anywhere)
        is_neon_or_circuit = (blue_excess > 16 or green_excess > 14) and (b > 65 or g > 65)
        
        # 3. Outer circuit nodes (cyan dots)
        is_node = (dist < 480 and sat > 20 and (b > 140 or g > 140))
        
        if is_central_metal or is_central_reflection or is_neon_or_circuit or is_node:
            # Clean pixel: if it had some checkerboard modulation, subtract delta
            if sat < 30:
                nr = int(max(0, min(255, r - delta)))
                ng = int(max(0, min(255, g - delta)))
                nb = int(max(0, min(255, b - delta)))
            else:
                nr, ng, nb = r, g, b
            ct_pix[x, y] = (nr, ng, nb, 255)

# Smooth edges with 1px alpha-only blur without color bleed
alpha_channel = clean_transparent.split()[3]
# Filter out tiny isolated noise pixels
alpha_filtered = alpha_channel.filter(ImageFilter.MedianFilter(3))
clean_transparent.putalpha(alpha_filtered)

clean_transparent.save('scratch/jm_ultra_clean.png')
print("Saved scratch/jm_ultra_clean.png successfully!")
