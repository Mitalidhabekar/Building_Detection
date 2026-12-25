from ultralytics import YOLO

# Load small YOLOv8 model
model = YOLO("yolov8n.pt")

# Start training
model.train(
    data="dataset.yaml",
    epochs=50,
    imgsz=640,
    batch=4
)
