from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size

# Let's inspect where the JM monogram itself is located:
# The monogram consists of:
# - Left: The "J" curve and stem
# - Center: The V of the M with the upward chevron (^) above it
# - Right: The right stem of the M
# - All within a dark metallic 3D beveled frame with neon cyan on J and neon blue on M

# Let's find the exact bounding box of the solid JM emblem:
# The metallic body has luminance < 100, or bright neon lines (lum > 120 with high sat)
# Outer circuits start further out (dist > 280-320 from center)

# Let's sample along horizontal and vertical lines across the JM emblem
cx, cy = 512, 501
print("Center (512, 501)")

# Let's check vertical bounds of the JM emblem at center x=512 (between the two peaks and chevron)
# and at x=340 (left peak of J/M) and x=680 (right peak of M)
for y in range(200, 750, 20):
    p_left = im.getpixel((340, y))
    p_mid = im.getpixel((512, y))
    p_right = im.getpixel((680, y))
    # print sample
