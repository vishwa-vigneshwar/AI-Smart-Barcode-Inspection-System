import cv2
from pyzbar.pyzbar import decode
import numpy as np
import winsound
import os
import datetime
from openpyxl import Workbook, load_workbook

# =========================
# SETTINGS
# =========================
excel_file = "scanned_data.xlsx"
img_folder = "scanned_images"
os.makedirs(img_folder, exist_ok=True)

# Excel setup
if not os.path.exists(excel_file):
    wb = Workbook()
    ws = wb.active
    ws.append(["Barcode", "Time", "Image"])
    wb.save(excel_file)

# Camera
cap = cv2.VideoCapture(0)

# Variables
scanned_set = set()
total = 0
unique = 0
last_data = "-"

# =========================
# EXIT BUTTON LOGIC
# =========================
exit_flag = False

def mouse_click(event, x, y, flags, param):
    global exit_flag
    if event == cv2.EVENT_LBUTTONDOWN:
        if 550 < x < 630 and 10 < y < 50:
            exit_flag = True

cv2.namedWindow("AI Barcode System PRO MAX")
cv2.setMouseCallback("AI Barcode System PRO MAX", mouse_click)

print("🔥 Smart Scanner PRO MAX Started")

# =========================
# MAIN LOOP
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    barcodes = decode(frame)

    for b in barcodes:
        data = b.data.decode("utf-8")
        pts = b.polygon

        # Draw polygon (tilt support)
        if len(pts) == 4:
            pts = np.array([(p.x, p.y) for p in pts], dtype=np.int32)
            cv2.polylines(frame, [pts], True, (0,255,0), 2)

        cv2.putText(frame, data, (b.rect.left, b.rect.top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

        total += 1
        last_data = data

        # New barcode
        if data not in scanned_set:
            scanned_set.add(data)
            unique += 1

            # Beep
            winsound.Beep(1000, 200)

            # Time
            now = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

            # Save image
            img_name = f"{img_folder}/{data}_{now}.jpg"
            cv2.imwrite(img_name, frame)

            # Save Excel
            wb = load_workbook(excel_file)
            ws = wb.active
            ws.append([data, now, img_name])
            wb.save(excel_file)

    # =========================
    # DASHBOARD UI
    # =========================
    cv2.rectangle(frame, (0,0), (300,120), (0,0,0), -1)

    cv2.putText(frame, f"Total: {total}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

    cv2.putText(frame, f"Unique: {unique}", (10,60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,0), 2)

    cv2.putText(frame, f"Last: {last_data}", (10,90),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

    # =========================
    # EXIT BUTTON
    # =========================
    cv2.rectangle(frame, (550,10), (630,50), (0,0,255), -1)
    cv2.putText(frame, "EXIT", (560,40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    # =========================
    # DISPLAY
    # =========================
    cv2.imshow("AI Barcode System PRO MAX", frame)

    if exit_flag or cv2.waitKey(1) == 27:
        break

# =========================
# CLEANUP
# =========================
cap.release()
cv2.destroyAllWindows()
