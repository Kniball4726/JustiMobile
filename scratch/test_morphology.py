from PIL import Image, ImageFilter

# Load the mask of all elements we created earlier:
mask = Image.open('scratch/mask_symbol.png')
w, h = mask.size

# The circuit lines have thickness 3-5 pixels.
# The JM monogram has thickness 40-90 pixels.
# If we apply a MinFilter (erosion) of size 9 or 11:
# All circuit lines thinner than 10px vanish completely!
# Then applying MaxFilter (dilation) of the same size restores the exact JM monogram!

eroded = mask.filter(ImageFilter.MinFilter(11))
# Dilation to restore monogram to its exact boundary plus 2px padding
restored = eroded.filter(ImageFilter.MaxFilter(15))

# Soft blur for smooth anti-aliased edge
monogram_mask = restored.filter(ImageFilter.GaussianBlur(1.5))
monogram_mask.save('scratch/monogram_mask.png')
print("Monogram mask generated via morphological filtering!")
