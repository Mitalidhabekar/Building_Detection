from ultralytics import YOLO

# Load model
model = YOLO("runs/detect/train4/weights/best.pt")

# Predict
results = model.predict(
    source="tiles",
    save=True,
    conf=0.25
)

# Total building counter
total_buildings = 0

for result in results:

    building_count = len(result.boxes)

    total_buildings += building_count

    print(f"Tile Buildings: {building_count}")

print(f"\nTOTAL BUILDINGS DETECTED: {total_buildings}")