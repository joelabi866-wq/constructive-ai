import os
import cv2

folder =r"C:\Users\Admin\Documents\Constrution_ai\Raw_images\unsafe_ladder"
for root, dirs, files in os.walk(folder):
    for file in files:
        file_path = os.path.join(root, file)

        # Skip already jpg files
        if file.lower().endswith(".jpg"):
            continue

        # Try to read image
        img = cv2.imread(file_path)
        if img is None:
            print(f"Skipping non-image: {file}")
            continue

        # Create new jpg filename
        filename = os.path.splitext(file)[0]
        new_path = os.path.join(root, filename + ".jpg")

        # Save as jpg
        cv2.imwrite(new_path, img)

        # Delete original file
        os.remove(file_path)

        print(f"Converted and deleted: {file} → {filename}.jpg")
