from ultralytics import YOLO

model = YOLO('yolov13x.yaml')

# Train the model
results = model.train(
  data='/home/user/WDC2TB/g11316005/UT_2025_T4/train/YoloV13/data/y13visdronefish.yaml',
  epochs=2, 
  batch=1, 
  imgsz=1280,
  save_period=50,  # 每隔多少輪保存一次模型權重
  name='y13_x_test', 
#   scale=0.5,  # S:0.9; L:0.9; X:0.9
#   mosaic=1.0,
#   mixup=0.0,  # S:0.05; L:0.15; X:0.2
#   copy_paste=0.1,  # S:0.15; L:0.5; X:0.6
  device="0",
)

# Evaluate model performance on the validation set
#metrics = model.val('coco.yaml')

# Perform object detection on an image
# results = model("path/to/your/image.jpg")
# results[0].show()
