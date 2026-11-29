from PIL import Image

im = Image.open('scratch/jm_isolated_pure.png')
w, h = im.size
# Let's inspect where pixels are NOT transparent:
# Are there gray pixels in the interior that shouldn't be there?
# Let's find any pixels with low saturation (sat < 5) and luminance between 130 and 230:
gray_pixels = []
for y in range(h):
    for x in range(w):
        r, g, b, a = im.getpixel((x, y))
        if a > 0:
            sat = max(r, g, b) - min(r, g, b)
            lum = 0.299*r + 0.587*g + 0.114*b
            if sat <= 4 and 130 < lum < 230:
                gray_pixels.append((x, y, r, g, b))

print(f"Number of gray checkerboard-like pixels in the image: {len(gray_pixels)}")
if gray_pixels:
    print("First 10 gray pixels:", gray_pixels[:10])
