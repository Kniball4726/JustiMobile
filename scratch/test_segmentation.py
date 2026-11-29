from PIL import Image, ImageFilter, ImageOps
import math

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

# Let's inspect different color regions in the image:
# 1. Neon cyan / blue lines: high saturation, high B and/or G
# 2. Circuit lines & nodes: glowing cyan/blue
# 3. Metallic JM border: dark charcoal / slate (luminance < 100)
# 4. Wave texture / aura: in the center region (radius < 380 from (512, 500))

# Let's build a smart segmenter:
# Let's compute for every pixel:
# - sat: max(R,G,B) - min(R,G,B)
# - lum: 0.299*R + 0.587*G + 0.114*B
# - dist_from_center: sqrt((x - 512)**2 + (y - 501)**2)

print("Testing segmentation...")
mask_symbol = Image.new('L', (w, h), 0)

for y in range(h):
    for x in range(w):
        r, g, b = im.getpixel((x, y))
        sat = max(r, g, b) - min(r, g, b)
        lum = 0.299*r + 0.587*g + 0.114*b
        
        # Check if cyan/blue glow or circuit:
        is_blue_glow = (b > r + 15 and b > 70) or (g > r + 15 and g > 70)
        # Check if dark metallic JM body:
        is_dark_metal = (lum < 90 and sat < 30)
        # Check if bright highlight / reflection:
        is_highlight = (lum > 225 and sat > 10)
        
        dist = math.hypot(x - 512, y - 501)
        
        if is_blue_glow or (is_dark_metal and dist < 360) or is_highlight:
            mask_symbol.putpixel((x, y), 255)

# Save mask
mask_symbol.save('scratch/mask_symbol.png')
print("Saved scratch/mask_symbol.png")
