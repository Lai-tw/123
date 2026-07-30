1.安裝套件

wget https://github.com/Dao-AILab/flash-attention/releases/download/v2.7.3/flash_attn-2.7.3+cu11torch2.2cxx11abiFALSE-cp311-cp311-linux_x86_64.whl
conda create -n yolov13 python=3.11
conda activate yolov13
pip install -r requirements.txt
pip install -e .

2.創建虛擬環境
conda create --name you name python=3.5

3.訓練模型
yolo task=detect mode=train imgsz=1280 batch=2 epochs=300 data=/home/user/WDC2TB/g11316005/UT_2025_T4/datasets/visdrone_fisheye8k_all.yaml model=Yolov13_CA_MLCA_P3_CA_P4.yaml hsv_h=0.015 hsv_s=0.7 hsv_v=0.4 flipud=0.0 fliplr=0.5 scale=0.5 mosaic=1.0 mixup=0.1 copy_paste=0.15 device=0  project=. \ name=train13s_CA_MLCA_P3_CA_P4_0417

4.模型推論
yolo predict model=train13s_CA_MLCA_P3_CA_P4_0417/weights/best.pt source= /home/user/WDC2TB/g11316005/UT_2025_T4/datasets/fisheye_test/images/ project=. \ name=predict13_s_CA_MLCA_P3_CA_P4_0417 imgsz=1280 device=0 iou=0.65 conf=0.5 save_txt=True save_conf=True

5.驗證F1-sorce
一、json轉txt檔
python yolo2coco.py --images_dir /home/user/WDC2TB/g11316005/UT_2025_T4/datasets/fisheye_test/images/ --labels_dir /home/user/WDC2TB/g11316005/UT_2025_T4/train/YoloV13/predict13_s_fisheye8k1223/labels/ --output yolov13_s.json --conf 1 --submission 1 --is_fisheye8k 1
 mv yolov13_s.json detections.json

 開始計算F1-sorce
 cd evaluation_Linux
 python eval_f1.py 
 
6.
WBF融合
 python wbf_four_official_json.py --pred1 yolov13_l_best_checkpoint.json --pred2 train13s_CA_MLCA-4_0126_14153.json --pred3 yolov10_x_best_checkpoint.json --pred4 yolor_d6.json --w1 1.1 --w2 1.0 --w3 0.6 --w4 0.4 --iou 0.68 --skip 0.004 --topk 300 --cls_conf "0:0.52,1:0.37,2:0.52,3:0.20,4:0.57" --score_mode avg_absent --out wbf_4model_y13_y10_yolor_iou068.json

產生JSON檔後重新計算F1-sorce，看結果是否高於單一模型

cp wbf_4model_y13_y10_yolor_iou068.json detections.json && python eval_f1.py
