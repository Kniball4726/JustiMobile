from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Let's inspect the JM emblem:
# Where does the metallic body start and end?
# Leftmost part of the J hook:
# Bottom of the J hook:
# Topmost part: the two arch peaks and the chevron ^ above the center V
# Rightmost part of the M leg:
# Bottom of the M legs:

# Let's detect pixels that belong specifically to the solid metallic frame or inner neon tubes:
# Note:
# Metallic frame: dark slate/charcoal (R,G,B in range [20, 85], with sat < 25)
# Neon tubes: high brightness cyan/blue inside the metallic channels
# Chevron: top center, chevron shape with blue neon
# All of this is connected or within a tight bounding polygon/box!

min_x, max_x = 1000, 0
min_y, max_y = 1000, 0

for y in range(200, 720):
    for x in range(180, 760):
        r, g, b = pix[x, y]
        sat = max(r, g, b) - min(r, g, b)
        lum = 0.299*r + 0.587*g + 0.114*b
        
        # Metallic frame
        is_metal = (lum < 85 and sat < 20)
        # Neon channel
        is_neon = (b > r + 30 and (g > r + 15 or b > 140))
        # Glass reflection on metallic edge
        is_refl = (lum > 180 and sat > 10 and (b > r or g > r))
        
        if is_metal or is_neon or is_refl:
            if x < min_x: min_x = x
            if x > max_x: max_x = x
            if y < min_y: min_y = y
            if y > max_y: max_y = y

print(f"Monogram tight bounds: x in [{min_x}, {max_x}], y in [{min_y}, {max_y}]")
print(f"Width: {max_x - min_x}, Height: {max_y - min_y}")
print(f"Center: ({(min_x+max_x)//2}, {(min_y+max_y)//2})")
