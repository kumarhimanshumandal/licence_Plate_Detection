Car Number Plate Detection 🚗🔍

This project demonstrates automatic car number plate detection using two approaches:

YOLOv5 (Deep Learning) – trained on custom-labeled images.

Haar Cascade (Classical Computer Vision) – using OpenCV’s built-in cascade classifier.

Car-Number-Plates-Detection/
│
├── best.pt                # Trained YOLOv5 model weights
├── classes.txt            # Class list (only: license-plate)
├── data/plates.yaml       # Dataset config for YOLO
├── datasets/              # Images + labels (train/val)
├── yolov5/                # YOLOv5 codebase
├── model/                 # Haar cascade XML file
├── number_plate.py        # Haar Cascade script
├── capture_images.py      # Script to capture training images
├── requirements.txt       # Dependencies
├── README.md              # Project description
└── _backup_.../           # Old runs & helper scripts (not required)


🚀 How to Run
1. YOLOv5 (custom trained model)

Run YOLO detection on webcam: 
Easiest way (recommended)

Just double-click:

run_yolo.bat

Manual command (if you prefer CMD)

From the project root:

python yolov5\detect.py --weights best.pt --source 0 --conf-thres 0.25

Run YOLO on validation images:

python yolov5\detect.py --weights best.pt --source datasets\plates\images\val --conf-thres 0.25

Results will be saved in yolov5\runs\detect\exp.


2. Haar Cascade (OpenCV)

Run Haar-based plate detection on webcam:

python number_plate.py


Press Q to quit.

🛠 Requirements

Install dependencies:

pip install -r requirements.txt


Key packages:

torch

opencv-python

numpy

matplotlib

pandas

📊 Training Summary

Dataset: 149 manually captured & labeled images

Train/Val Split: 120 / 30

Model: YOLOv5n (nano, lightweight)

Epochs: 30

Results:

Precision: 0.989
Recall: 0.933
mAP@50: 0.991

📌 Notes

Use YOLOv5 for higher accuracy.

Haar Cascade is faster but less accurate (useful for quick CPU demos).

Your trained model is stored in best.pt.