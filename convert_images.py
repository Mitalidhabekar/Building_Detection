import rasterio
from PIL import Image
import numpy as np
import os

input_folder = "images"
output_folder = "jpg_images"

os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):

    if file.endswith(".tif"):

        tif_path = os.path.join(input_folder, file)

        with rasterio.open(tif_path) as src:

            img = src.read()

            # Convert bands to RGB
            img = np.transpose(img, (1, 2, 0))

            # Normalize image
            img = ((img - img.min()) / (img.max() - img.min()) * 255).astype(np.uint8)

            # If more than 3 bands
            if img.shape[2] > 3:
                img = img[:, :, :3]

            image = Image.fromarray(img)

            jpg_name = file.replace(".tif", ".jpg")

            image.save(
                os.path.join(output_folder, jpg_name)
            )

print("GeoTIFF converted successfully!")