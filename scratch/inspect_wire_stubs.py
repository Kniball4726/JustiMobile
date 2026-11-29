from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')

# Let's inspect the perimeter of the JM monogram:
# 1. Left tip of J hook:
# Scan x from 170 to 220, y from 530 to 600
print("Left tip of J:")
for x in range(175, 210, 5):
    p = [im.getpixel((x, y)) for y in range(540, 580, 5)]
    print(f"x={x}: {[max(c[2]-c[0], c[1]-c[0]) for c in p]}")

# 2. Top left peak:
# Around x=340, y=250..280
print("Top left peak:")
for y in range(250, 275, 5):
    print(f"y={y}:", im.getpixel((340, y)))

# 3. Top right peak:
# Around x=685, y=250..280
print("Top right peak:")
for y in range(250, 275, 5):
    print(f"y={y}:", im.getpixel((685, y)))

# 4. Right edge of M:
# Around x=725..750, y=550..650
print("Right edge of M:")
for x in range(720, 750, 5):
    print(f"x={x}:", im.getpixel((x, 600)))
