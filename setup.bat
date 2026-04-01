@echo off
echo 🔥 Setting up AI Barcode Project...

:: Create env
python -m venv ai_env

:: Activate
call ai_env\Scripts\activate

:: Upgrade pip
python -m pip install --upgrade pip

:: Install dependencies
pip install numpy==1.26.4
pip install opencv-python==4.8.0.76
pip install pyzbar easyocr openpyxl
pip install matplotlib polars psutil requests ultralytics-thop
pip install torch==2.2.2 torchvision==0.17.2

echo ✅ Setup Completed!
echo Run:
echo ai_env\Scripts\activate
echo python test.py

pause
