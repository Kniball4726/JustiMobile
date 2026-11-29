from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

min_x, max_x = w, 0
min_y, max_y = h, 0

# Cyan/blue circuit traces and glow: b > r + 20 and g > r + 10 or b > 180 and b > r + 40
for y in range(h):
    for x in range(w):
        r, g, b = im.getpixel((x, y))
        # check if it is part of the blue/cyan circuit or metallic logo
        is_circuit = (b > r + 25 and (g > r + 15 or b > 140))
        # or dark metallic JM emblem (r < 90, g < 90, b < 110)
        is_metallic = (r < 80 and g < 80 and b < 95)
        if is_circuit or is_metallic:
            if x < min_x: min_x = x
            if x > max_x: max_x = x
            if y < min_y: min_y = y
            if y > max_y: max_y = y

print(f"Content bounds: x in [{min_x}, {max_x}], y in [{min_y}, {max_y}]")
print(f"Content width: {max_x - min_x}, height: {max_y - min_y}")
