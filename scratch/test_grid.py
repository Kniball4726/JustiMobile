from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

# Let's check how the background grid behaves across x and y
# Check color saturation (max(R,G,B) - min(R,G,B))
# Checkerboard has near 0 saturation (|R-G| <= 2, |G-B| <= 2)
# Any colored pixel (glow, circuit, cyan/blue, shadow) has either saturation or differs from the grid.

# Let's sample edges
print("w, h:", w, h)
for y in range(0, 100, 10):
    sat_list = []
    for x in range(0, 100, 10):
        r, g, b = im.getpixel((x, y))
        sat = max(r, g, b) - min(r, g, b)
        sat_list.append(sat)
    print(f"y={y} sat:", sat_list)
