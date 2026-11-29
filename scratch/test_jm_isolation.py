from PIL import Image, ImageFilter

poly_mask = Image.open('scratch/test_jm_poly.png')
w, h = poly_mask.size
poly_pix = poly_mask.load()

orig = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
orig_pix = orig.load()

# Create pure JM monogram image
jm_only = Image.new('RGBA', (w, h), (0, 0, 0, 0))
jm_pix = jm_only.load()

for y in range(h):
    for x in range(w):
        if poly_pix[x, y] == 255:
            r, g, b = orig_pix[x, y]
            gx = int(x * 50 / 1024)
            gy = int(y * 50 / 1024)
            is_even = (gx + gy) % 2 == 0
            grid_val = 219.0 if is_even else 148.0
            delta = grid_val - 183.5
            
            sat = max(r, g, b) - min(r, g, b)
            diff = abs(r - grid_val)
            
            # Check if this pixel is the background grid showing through
            is_bg_grid = (sat <= 4 and diff <= 14)
            
            if not is_bg_grid:
                # Remove grid modulation on subtle edges
                if sat < 25:
                    nr = int(max(0, min(255, r - delta)))
                    ng = int(max(0, min(255, g - delta)))
                    nb = int(max(0, min(255, b - delta)))
                else:
                    nr, ng, nb = r, g, b
                jm_pix[x, y] = (nr, ng, nb, 255)

# Crop to the actual bounding box of the JM monogram with a nice 20px padding
bbox = jm_only.getbbox()
print("Actual bounding box of JM monogram:", bbox)
cropped_jm = jm_only.crop(bbox)
print("Cropped size:", cropped_jm.size)

cropped_jm.save('scratch/jm_isolated_pure.png')
print("Saved scratch/jm_isolated_pure.png successfully!")
