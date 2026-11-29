from PIL import Image

mask = Image.open('scratch/mask_symbol.png')
w, h = mask.size
total = w * h
white = sum(1 for p in mask.getdata() if p > 128)
print(f"Mask white pixels: {white} / {total} ({white*100.0/total:.2f}%)")
