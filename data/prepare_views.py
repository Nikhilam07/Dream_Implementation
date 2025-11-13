import os
from PIL import Image

# Input and output directories
input_dir = 'raw_images'             # Folder where your original images are
output_dir = 'data/orange_views'     # Destination folder

# Make sure output directory exists
os.makedirs(output_dir, exist_ok=True)

# Resize settings
resize_to = (512, 512)  # or any size DreamGaussian accepts

# Process images
for idx, filename in enumerate(sorted(os.listdir(input_dir))):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        img = Image.open(os.path.join(input_dir, filename)).convert("RGBA")
        img = img.resize(resize_to, Image.ANTIALIAS)
        img.save(os.path.join(output_dir, f"{idx:04d}.png"))

print("✅ Converted and saved all images as RGBA.")
