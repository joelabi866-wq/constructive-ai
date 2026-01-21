import os
import cv2
import numpy as np

input_folder = r"C:\Users\Admin\Documents\Constrution_ai\Raw_images\unsafe_ladder"

for root, dirs, files in os.walk(input_folder):
    for file in files:
        if not file.lower().endswith(".jpg"):
            continue

        path = os.path.join(root, file)

        img = cv2.imread(path)
        if img is None:
            continue

        h, w = img.shape[:2]

        # 1. Resize only if very large (keeps aspect ratio)
        max_width = 1280
        if w > max_width:
            scale = max_width / w
            new_w = int(w * scale)
            new_h = int(h * scale)
            img = cv2.resize(img, (new_w, new_h))

        # 2. Fix extremely dark images slightly
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        brightness = np.mean(gray)

        if brightness < 60:   # only brighten if very dark
            img = cv2.convertScaleAbs(img, alpha=1.2, beta=30)

        # Save updated image
        cv2.imwrite(path, img)

        print(f"Processed: {file}")
