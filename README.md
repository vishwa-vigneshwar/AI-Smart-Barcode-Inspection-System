# 🔥 AI Smart Barcode Inspection System

## 📌 Overview

This project is a **real-time AI-based barcode scanning and inspection system** built using Python and OpenCV.

It can:

* Detect barcodes automatically (any position)
* Handle tilted barcodes
* Provide real-time validation
* Save scan logs (Excel)
* Save scanned images
* Show live dashboard

---

## 🚀 Features

✅ Auto barcode detection
✅ Tilt correction (angle support)
✅ Beep sound on scan
✅ Excel logging (.xlsx)
✅ Image saving
✅ Live dashboard (Total / Unique / Last scan)
✅ Exit button UI

---

## 🧠 Tech Stack

* Python 3.10+
* OpenCV
* Pyzbar
* NumPy
* EasyOCR (optional)
* OpenPyXL

---

## 📂 Project Structure

```
project/
│
├── test.py
├── requirements.txt
├── setup.bat
├── scanned_data.xlsx
└── scanned_images/
```

---

## ⚙️ Setup Instructions

### 1. Create Environment

```
python -m venv ai_env
ai_env\Scripts\activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Project

```
python test.py
```

---

## 📊 Output

### Excel File

* `scanned_data.xlsx`
* Stores barcode, timestamp, image path

### Images

* Saved in `scanned_images/`

---

## ⚠️ Known Issues & Fixes

### ❌ NumPy Error

```
numpy.core.multiarray failed to import
```

✔ Fix:

```
pip install numpy==1.26.4
```

---

### ❌ OpenCV GUI Error

```
cv2.imshow not working
```

✔ Fix:

```
pip install opencv-python==4.8.0.76
```

---

### ❌ Headless OpenCV Installed

✔ Remove:

```
pip uninstall opencv-python-headless -y
```

---

### ❌ Dependency Conflict (Ultralytics / Torch)

✔ Fix:

```
pip install ultralytics --no-deps
pip install torch==2.2.2 torchvision==0.17.2
```

---

## 🧠 Future Improvements

* Web dashboard (React + Node)
* Mobile app integration
* Cloud logging
* YOLO-based detection

---

## 👨‍💻 Author

Developed by Vishwa 💀🔥

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
