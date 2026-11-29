from PIL import Image

im = Image.open('scratch/test_on_login_light.png')
# Check samples from outer edge towards center
# Light background is (220, 234, 247)
# Let's inspect along y=500 from x=50 to x=250
samples = []
for x in range(50, 250, 15):
    samples.append((x, im.getpixel((x, 500))))

print("Edge samples towards center (y=500):")
for s in samples:
    print(f"x={s[0]}: {s[1]}")
