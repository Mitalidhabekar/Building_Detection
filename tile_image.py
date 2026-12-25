from PIL import Image
import os

image_path = "test_images/area_test.png"

output_folder = "tiles"

os.makedirs(output_folder, exist_ok=True)

img = Image.open(image_path)

tile_size = 256

width, height = img.size

count = 0

for y in range(0, height, tile_size):
    for x in range(0, width, tile_size):

        tile = img.crop(
            (x, y, x + tile_size, y + tile_size)
        )

        tile.save(
            f"{output_folder}/tile_{count}.jpg"
        )

        count += 1

print("Image tiled successfully!")