from PIL import Image

im = Image.open('scratch/jm_isolated_pure.png')
w, h = im.size
print(f"Size: {w}x{h}, Mode: {im.mode}")

# Check alpha distribution
alphas = [im.getpixel((x, y))[3] for y in range(h) for x in range(w)]
solid_count = sum(1 for a in alphas if a == 255)
transparent_count = sum(1 for a in alphas if a == 0)
translucent_count = sum(1 for a in alphas if 0 < a < 255)
print(f"Solid: {solid_count}, Transparent: {transparent_count}, Translucent: {translucent_count}")

# Check what color the background cutout areas are
# Let's inspect the 4 corners:
print("Corners:", [im.getpixel((0,0)), im.getpixel((w-1,0)), im.getpixel((0,h-1)), im.getpixel((w-1,h-1))])
