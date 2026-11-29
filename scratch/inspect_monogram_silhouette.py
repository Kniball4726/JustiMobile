from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')

# 1. Top chevron peak at x=512:
for y in range(240, 320, 2):
    p = im.getpixel((512, y))
    print(f"y={y}: {p}")

# 2. Leftmost J hook at y=550..600:
leftmost_x = 1000
for y in range(500, 650):
    for x in range(160, 240):
        r, g, b = im.getpixel((x, y))
        # metallic border or neon tube
        if (b > r + 30) or (r < 80 and g < 80 and b < 90):
            if x < leftmost_x:
                leftmost_x = x

print(f"Leftmost J hook x: {leftmost_x}")

# 3. Rightmost M leg at y=260..680:
rightmost_x = 0
for y in range(260, 700):
    for x in range(700, 770):
        r, g, b = im.getpixel((x, y))
        if (b > r + 30) or (r < 80 and g < 80 and b < 90):
            if x > rightmost_x:
                rightmost_x = x

print(f"Rightmost M leg x: {rightmost_x}")

# 4. Topmost point (either chevron or arch peaks):
topmost_y = 1000
for x in range(300, 740):
    for y in range(240, 320):
        r, g, b = im.getpixel((x, y))
        if (b > r + 30) or (r < 80 and g < 80 and b < 90):
            if y < topmost_y:
                topmost_y = y

print(f"Topmost point y: {topmost_y}")

# 5. Bottommost point:
bottommost_y = 0
for x in range(180, 750):
    for y in range(630, 720):
        r, g, b = im.getpixel((x, y))
        if (b > r + 30) or (r < 80 and g < 80 and b < 90):
            if y > bottommost_y:
                bottommost_y = y

print(f"Bottommost point y: {bottommost_y}")
