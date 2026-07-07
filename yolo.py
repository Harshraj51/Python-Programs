from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # “nano” version – fastest & lightest
results = model("dog.jpeg")
results[0].show()   # bounding boxes show karega
# model.predict(source=0, show=True)
