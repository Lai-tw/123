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

