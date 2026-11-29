from PIL import Image

transparent = Image.open('scratch/jm_transparent.png')
w, h = transparent.size

# 1. Light mode login background: #DCEAF7 = (220, 234, 247)
bg_light = Image.new('RGBA', (w, h), (220, 234, 247, 255))
bg_light.alpha_composite(transparent)
bg_light.save('scratch/test_on_login_light.png')

# 2. Dark mode login background: #1E293B = (30, 41, 59)
bg_dark = Image.new('RGBA', (w, h), (30, 41, 59, 255))
bg_dark.alpha_composite(transparent)
bg_dark.save('scratch/test_on_login_dark.png')

print("Composites saved!")
