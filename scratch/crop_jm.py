from PIL import Image

im = Image.open('C:/Users/glrd4/.gemini/antigravity/brain/8c74eee9-d5fa-4395-b6eb-ed9afbeb7141/.user_uploaded/media_1795899723568_f573279a.jpg')

# Let's crop the bounding box of the JM monogram and inspect:
# (left, top, right, bottom)
crop_jm = im.crop((175, 245, 745, 695))
crop_jm.save('scratch/crop_jm_raw.png')
print("Saved scratch/crop_jm_raw.png with size:", crop_jm.size)
