@echo off
cd /d D:\Projects\Car-Number-Plates-Detection
python yolov5\detect.py --weights best.pt --source 0 --conf-thres 0.25
pause
