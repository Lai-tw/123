from ultralytics import YOLO

model = YOLO('yolov13{n/s/l/x}.pt')  # Replace with the desired model scale

# 執行驗證並獲取結果
results = model.val(
    data='/home/user/WDC2TB/g11316005/yolov12-main/yolov12-main/data/fisheye.yaml', 
    save_json=True, 
    verbose=False,
    batch=4,      # 批次大小
    imgsz=1280,     # 圖像大小
    conf=0.25,     # 信心閾值
    iou=0.45,        # IoU 閾值name='val_s'
    name='epoch250_y12_l_val_visdrone_fish8k_1280_0620_batch1_best_2GAM',  # 儲存驗證結果的名稱
    #val_l_Fisheye0507

    )