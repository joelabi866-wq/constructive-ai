import os

folder = r"C:\Users\Admin\Documents\Constrution_ai\Raw_images\unsafe_ladder"

count = 1

for root, dirs, files in os.walk(folder):
    for file in files:
        if not file.lower().endswith(".jpg"):
            continue

        old_path = os.path.join(root, file)

        new_name = f"img_{count:04d}.jpg"   # img_0001.jpg, img_0002.jpg...
        new_path = os.path.join(root, new_name)

        # Skip if already renamed
        if old_path == new_path:
            continue

        os.rename(old_path, new_path)
        print(f"Renamed: {file} → {new_name}")

        count += 1

print("Renaming complete.")
