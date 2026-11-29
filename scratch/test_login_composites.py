from PIL import Image

cleaned = Image.open('scratch/login_cleaned.png')
w, h = cleaned.size

# Light mode #DCEAF7:
light_bg = Image.new('RGBA', (w, h), (220, 234, 247, 255))
light_bg.alpha_composite(cleaned)
light_bg.save('scratch/test_login_cleaned_light.png')

# Dark mode #1E293B:
dark_bg = Image.new('RGBA', (w, h), (30, 41, 59, 255))
dark_bg.alpha_composite(cleaned)
dark_bg.save('scratch/test_login_cleaned_dark.png')

print("Composites saved!")
