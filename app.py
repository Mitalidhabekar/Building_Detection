import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np

# Title
st.title("Satellite Building Detection using YOLOv8")

# Load model
model = YOLO("runs/detect/train4/weights/best.pt")

# Upload image
uploaded_file = st.file_uploader(
    "Upload Satellite Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Open image
    image = Image.open(uploaded_file)

    # Convert image
    image_np = np.array(image)

    # Show uploaded image
    st.subheader("Uploaded Image")
    st.image(image, use_container_width=True)

    # Tile settings
    tile_size = 512

    width, height = image.size

    total_buildings = 0

    detected_images = []

    confidence_scores = []

    # Tile loop
    for y in range(0, height, tile_size):

        for x in range(0, width, tile_size):

            # Crop tile
            tile = image.crop(
                (x, y, x + tile_size, y + tile_size)
            )

            tile_np = np.array(tile)

            # Run prediction
            results = model.predict(
                tile_np,
                conf=0.15
            )

            # Get boxes
            boxes = results[0].boxes

            # Count buildings
            count = len(boxes)

            total_buildings += count

            # Store confidence values
            for box in boxes:

                conf = float(box.conf[0])

                confidence_scores.append(conf)

            # Plot detections
            plotted = results[0].plot()

            detected_images.append(plotted)

    # Show detected images
    st.subheader("Detected Buildings")

    for img in detected_images:

        st.image(img, channels="BGR")

    # Average confidence
    if len(confidence_scores) > 0:

        avg_confidence = (
            sum(confidence_scores)
            / len(confidence_scores)
        ) * 100

    else:

        avg_confidence = 0

    # Show results
    st.success(
        f"Total Buildings Detected: {total_buildings}"
    )

    st.info(
        f"Average Detection Confidence: {avg_confidence:.2f}%"
    )