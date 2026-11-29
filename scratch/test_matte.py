from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

# Let's inspect what an extracted alpha looks like
# For each pixel, compute how much it belongs to foreground vs background grid
# Let's write an experimental script to produce a transparent PNG
out = Image.new('RGBA', (w, h), (0, 0, 0, 0))

# For a smooth grid estimate:
# Note that near grid edges (1 pixel boundary) there's antialiasing between 219 and 148
for y in range(h):
    for x in range(w):
        r, g, b = im.getpixel((x, y))
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        grid_val = 219 if (gx + gy) % 2 == 0 else 148
        
        # Color saturation
        sat = max(r, g, b) - min(r, g, b)
        
        # Deviation from the gray grid value
        diff = max(abs(r - grid_val), abs(g - grid_val), abs(b - grid_val))
        
        # If it's pure grid (sat <= 4 and diff <= 12): alpha = 0
        if sat <= 4 and diff <= 12:
            out.putpixel((x, y), (0, 0, 0, 0))
        else:
            # Foreground pixel
            out.putpixel((x, y), (r, g, b, 255))

out.save('scratch/matte_test_1.png')
print("Saved scratch/matte_test_1.png")
