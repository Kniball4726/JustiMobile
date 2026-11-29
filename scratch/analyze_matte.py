from PIL import Image, ImageFilter

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Let's inspect the image by testing:
# 1. Background grid estimation:
# Every pixel (x, y) has a grid value:
# gx = int(x * 50 / 1024), gy = int(y * 50 / 1024)
# is_even = (gx + gy) % 2 == 0
# grid_val = 219 if is_even else 148

# Let's see: what if we measure the mask of the emblem + circuits + glow?
# Let's create an alpha mask:
# Solid parts:
# - The metallic body of JM: dark gray/slate (R,G,B < 95)
# - The cyan/blue neon lines: R < 120, G > 140, B > 200 or G > 220
# - The circuit traces: G > R + 20 or B > R + 30
# - The aura / glow: saturation > 6 or deviation from grid > 15
print("Analyzing image regions...")
