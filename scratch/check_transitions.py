from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')

# Check row 0 along x
row0 = [im.getpixel((x, 0))[0] for x in range(1024)]
# find where transitions happen (e.g. difference > 30)
transitions_x = []
for x in range(1, 1024):
    if abs(row0[x] - row0[x-1]) > 20:
        transitions_x.append(x)

print("Transitions X (first 20):", transitions_x[:20])
diffs_x = [transitions_x[i] - transitions_x[i-1] for i in range(1, len(transitions_x))]
print("Diffs X:", diffs_x[:20])

# Check col 0 along y
col0 = [im.getpixel((0, y))[0] for y in range(1024)]
transitions_y = []
for y in range(1, 1024):
    if abs(col0[y] - col0[y-1]) > 20:
        transitions_y.append(y)

print("Transitions Y (first 20):", transitions_y[:20])
diffs_y = [transitions_y[i] - transitions_y[i-1] for i in range(1, len(transitions_y))]
print("Diffs Y:", diffs_y[:20])
