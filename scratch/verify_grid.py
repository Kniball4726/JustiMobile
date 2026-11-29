from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')

# Let's test outer corners with gx, gy
matches = 0
total = 0
for y in range(0, 100):
    for x in range(0, 100):
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        is_even = (gx + gy) % 2 == 0
        expected = 219 if is_even else 148
        actual = im.getpixel((x, y))[0]
        # JPEG compression can vary by +-3
        if abs(actual - expected) <= 6:
            matches += 1
        total += 1

print(f"Corner match rate: {matches} / {total} ({matches*100.0/total:.2f}%)")
