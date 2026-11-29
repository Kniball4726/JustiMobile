from PIL import Image, ImageFilter, ImageDraw
import math

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Step 1: Create cleaned transparent PNG
# Level the background checkerboard first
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
        
        # In areas with low saturation, level out the grid delta
        sat = max(r, g, b) - min(r, g, b)
        if sat < 25:
            nr = int(max(0, min(255, r - delta)))
            ng = int(max(0, min(255, g - delta)))
            nb = int(max(0, min(255, b - delta)))
            l_pix[x, y] = (nr, ng, nb)
        else:
            l_pix[x, y] = (r, g, b)

# Step 2: Build fine-tuned alpha mask
# Identify:
# - Central JM metallic body + glowing tubes
# - Circuit lines + nodes
# - Aura glow
mask = Image.new('L', (w, h), 0)
m_pix = mask.load()

cx, cy = 512, 501

for y in range(h):
    for x in range(w):
        r, g, b = l_pix[x, y]
        sat = max(r, g, b) - min(r, g, b)
        lum = 0.299*r + 0.587*g + 0.114*b
        dist = math.hypot(x - cx, y - cy)
        
        # Color cues
        blue_excess = b - r
        green_excess = g - r
        is_colored = (blue_excess > 12 or green_excess > 10 or sat > 14)
        
        # Metallic cues in central area
        is_metal = (dist < 380 and lum < 95 and sat < 20)
        
        # High-contrast highlight/glass reflection
        is_reflection = (dist < 380 and lum > 210 and sat > 6)
        
        # Circuit node glow
        is_node = (dist < 490 and (b > 160 or g > 160) and (blue_excess > 20 or green_excess > 20))
        
        if is_colored or is_metal or is_reflection or is_node:
            m_pix[x, y] = 255

# Apply a gentle dilation and blur to ensure the outer glow smoothly fades out without cutoffs
# 1-pixel dilation
mask_dilated = mask.filter(ImageFilter.MaxFilter(3))
# Soft blur on edges
mask_blurred = mask_dilated.filter(ImageFilter.GaussianBlur(1.5))

# Create transparent image
transparent_img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
t_pix = transparent_img.load()
mb_pix = mask_blurred.load()

for y in range(h):
    for x in range(w):
        alpha = mb_pix[x, y]
        if alpha > 0:
            r, g, b = l_pix[x, y]
            t_pix[x, y] = (r, g, b, alpha)

transparent_img.save('scratch/jm_transparent.png')
print("Saved scratch/jm_transparent.png successfully!")

# Step 3: Create Premium Dark Squircle App Icon (512x512)
# An app icon badge with deep dark sapphire gradient
icon_size = 512
icon_bg = Image.new('RGBA', (icon_size, icon_size), (0, 0, 0, 0))
draw = ImageDraw.Draw(icon_bg)

# Draw squircle
corner_radius = 116
draw.rounded_rectangle([0, 0, icon_size - 1, icon_size - 1], radius=corner_radius, fill=(9, 20, 38, 255), outline=(56, 189, 248, 70), width=3)

# Radial ambient glow at center
glow_img = Image.new('RGBA', (icon_size, icon_size), (0, 0, 0, 0))
glow_draw = ImageDraw.Draw(glow_img)
glow_draw.ellipse([icon_size//2 - 160, icon_size//2 - 160, icon_size//2 + 160, icon_size//2 + 160], fill=(0, 160, 255, 30))
glow_img = glow_img.filter(ImageFilter.GaussianBlur(30))
icon_bg.alpha_composite(glow_img)

# Resize transparent JM emblem to fit nicely with comfortable safe-zone margins (approx 84% of icon)
emblem_size = int(icon_size * 0.86)
emblem_resized = transparent_img.resize((emblem_size, emblem_size), Image.Resampling.LANCZOS)

offset = (icon_size - emblem_size) // 2
icon_bg.alpha_composite(emblem_resized, (offset, offset))

icon_bg.save('scratch/jm_app_icon_512.png')
print("Saved scratch/jm_app_icon_512.png successfully!")
