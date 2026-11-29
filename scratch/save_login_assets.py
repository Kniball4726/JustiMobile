from PIL import Image

cleaned = Image.open('scratch/login_cleaned.png')
# Save as official login image
cleaned.save('mobile/public/justi-login-logo.png')
print("Saved mobile/public/justi-login-logo.png with size:", cleaned.size)

# Also create a 512x512 square centered version if needed
w, h = cleaned.size
max_dim = max(w, h)
square_img = Image.new('RGBA', (max_dim, max_dim), (0, 0, 0, 0))
offset_x = (max_dim - w) // 2
offset_y = (max_dim - h) // 2
square_img.paste(cleaned, (offset_x, offset_y))
square_512 = square_img.resize((512, 512), Image.Resampling.LANCZOS)
square_512.save('mobile/public/justi-login-logo-512.png')
print("Saved mobile/public/justi-login-logo-512.png (512x512)")
