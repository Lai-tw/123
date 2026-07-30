from ultralytics import YOLO

model = YOLO('/home/user/WDC2TB/g11316005/yolov13/runs/detect/train13_s_fisheye8k1030/weights/best.pt')
results = model.predict('/home/user/WDC2TB/g11316005/Fisheye8K_data/test/' ,
                        save=True, 
                        name='13_s1030',  # 儲存預測結果的名稱
                        # conf=0.01,
                        # iou=0.75,
                        # conf=0.25,
                        # iou=0.45,
                        # conf=0.25,
                        # iou=0.5,
                        # conf=0.01,  # 信心閾值
                        # iou=0.5,
                        # conf=0.25,
                        # iou=0.55,
                        conf=0.5,
                        iou=0.5,
                        save_txt=True, 
                        save_conf=True,
                        #  conf=0.25, iou=0.6, device=[0], show=True ,predict_l_Fisheye0507,y12_l_predict_visdrone_fish8k_1280_0527,predict_l_Fisheye_1280_Fisheye0507_best
                        )