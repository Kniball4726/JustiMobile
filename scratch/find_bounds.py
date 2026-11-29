from PIL import Image, ImageFilter

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

# Let's see the center of the logo and bounds:
# Scan where the colored/metallic emblem is located
min_x, max_x = w, 0
min_y, max_y = h, 0

for y in range(h):
    for x in range(w):
        r, g, b = im.getpixel((x, y))
        sat = max(r, g, b) - min(r, g, b)
        # If there's color saturation (> 8) or significant luminance deviation from grid:
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        expected = 219 if (gx + gy) % 2 == 0 else 148
        diff = abs(r - expected)
        if sat > 10 or diff > 25:
            if x < min_x: min_x = x
            if x > max_x: max_x = x
            if y < min_y: min_y = y
            if y > max_y: max_y = y

print(f"Emblem bounds: x in [{min_x}, {max_x}], y in [{min_y}, {max_y}]")
print(f"Emblem width: {max_x - min_x}, height: {max_y - min_y}")
print(f"Center: ({(min_x + max_x)//2}, {(min_y + max_y)//2})")
