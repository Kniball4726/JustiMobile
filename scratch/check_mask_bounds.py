from PIL import Image

m = Image.open('scratch/monogram_mask.png')
w, h = m.size

min_x, max_x = w, 0
min_y, max_y = h, 0

for y in range(h):
    for x in range(w):
        if m.getpixel((x, y)) > 64:
            if x < min_x: min_x = x
            if x > max_x: max_x = x
            if y < min_y: min_y = y
            if y > max_y: max_y = y

print(f"Mask bounds: x in [{min_x}, {max_x}], y in [{min_y}, {max_y}]")
print(f"Width: {max_x - min_x}, Height: {max_y - min_y}")
print(f"Center: ({(min_x+max_x)//2}, {(min_y+max_y)//2})")
