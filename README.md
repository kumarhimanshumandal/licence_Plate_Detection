 🚗 Car Number Plate Detection

🌐 *Project Repository*
🔗 Visit the repo: [Car Number Plate Detection](https://github.com/kumarhimanshumandal/licence_Plate_Detection.git)
🔗 GitHub SSH: git@github.com:kumarhimanshumandal/licence_Plate_Detection.git
🔗 GitHub CLI: gh repo clone kumarhimanshumandal/licence_Plate_Detection
👤 Author: *kumarhimanshumandal*

---

## 📖 About

This project demonstrates *automatic car number plate detection* using two approaches:

* *YOLOv5 (Deep Learning)* – trained on a custom dataset for accurate plate detection.
* *Haar Cascade (Classical Computer Vision)* – using OpenCV’s built-in cascade classifier for lightweight detection.

It allows detection from both *webcam streams* and *static images*.

---

## 🚀 Features

🔍 Real-Time Detection – Detect number plates live from a webcam.
🤖 YOLOv5 Model – High-accuracy detection using deep learning.
⚡ Haar Cascade – Lightweight CPU-based detection.
📂 Dataset Integration – Custom labeled dataset for YOLO training.
📊 Training Summary – Includes precision, recall, and mAP scores.

---

## 🛠 Tech Stack

🧠 *YOLOv5* – Deep Learning model.
📷 *OpenCV* – Computer vision operations.
🐍 *Python* – Core programming language.
📊 *NumPy, Pandas, Matplotlib* – Data & visualization libraries.
🔥 *PyTorch* – YOLOv5 backend framework.

---

## 🔧 Setup Instructions

*Clone the repository*

bash
# HTTPS
git clone https://github.com/kumarhimanshumandal/licence_Plate_Detection.git

# SSH
git clone git@github.com:kumarhimanshumandal/licence_Plate_Detection.git

# GitHub CLI
gh repo clone kumarhimanshumandal/licence_Plate_Detection


*Navigate to project folder*

bash
cd licence_Plate_Detection


*Install dependencies*

bash
pip install -r requirements.txt


---

## 🚀 How to Run

### *YOLOv5 (Custom Trained Model)*

Run YOLO detection on webcam:

bash
python yolov5/detect.py --weights best.pt --source 0 --conf-thres 0.25


Run YOLO on validation images:

bash
python yolov5/detect.py --weights best.pt --source datasets/plates/images/val --conf-thres 0.25


👉 Results saved in: yolov5/runs/detect/exp/

---

### *Haar Cascade (OpenCV)*

Run Haar-based detection on webcam:

bash
python number_plate.py


Press *Q* to quit.

---

## 📊 Training Summary (YOLOv5)

* *Dataset:* 149 manually captured & labeled images
* *Train/Val Split:* 120 / 30
* *Model:* YOLOv5n (lightweight nano version)
* *Epochs:* 30

*Results:*

* Precision: *0.989*
* Recall: *0.933*
* mAP\@50: *0.991*

---

## 📌 Notes

✅ Use *YOLOv5* for higher accuracy.
⚡ Haar Cascade is faster but less accurate (good for demos).
📂 Trained weights are saved in **best.pt**.

---

## 📧 Contact

For any inquiries or feedback:
📩 Email: *[himanshutundi@gmail.com](mailto:himanshutundi@gmail.com)*
🐙 GitHub: [*kumarhimanshumandal*](https://github.com/kumarhimanshumandal)
