from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')
w, h = im.size
pix = im.load()

# Test grid de-modulation
demod = Image.new('RGB', (w, h))
demod_pix = demod.load()

for y in range(h):
    for x in range(w):
        r, g, b = pix[x, y]
        gx = int(x * 50 / 1024)
        gy = int(y * 50 / 1024)
        is_even = (gx + gy) % 2 == 0
        grid_val = 219.0 if is_even else 148.0
        delta = grid_val - 183.5
        
        # Estimate alpha: 1 inside solid emblem, 0 far outside
        # Saturation
        sat = max(r, g, b) - min(r, g, b)
        # If sat is low (< 10) and not solid dark metal, it's mostly background
        lum = 0.299*r + 0.587*g + 0.114*b
        
        # In outer areas, subtract delta directly:
        nr = int(max(0, min(255, r - delta)))
        ng = int(max(0, min(255, g - delta)))
        nb = int(max(0, min(255, b - delta)))
        demod_pix[x, y] = (nr, ng, nb)

demod.save('scratch/demod_test.png')
print("Saved scratch/demod_test.png")
