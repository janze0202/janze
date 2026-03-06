import shutil
import glob
import os

src_dir = r"C:\Users\Al Ron\.gemini\antigravity\brain\49e04fcb-25dc-4722-812c-473966a6b795"
dest_dir = r"C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images"

os.makedirs(dest_dir, exist_ok=True)

patterns = {
    "era3_car_main_*.png": "era3_car_main.png",
    "era4_car_main_*.png": "era4_car_main.png"
}

for pattern, dest_name in patterns.items():
    matches = glob.glob(os.path.join(src_dir, pattern))
    if matches:
        src_path = matches[0]
        dest_path = os.path.join(dest_dir, dest_name)
        try:
            shutil.copy(src_path, dest_path)
            print(f"Copied {os.path.basename(src_path)} to {dest_name}")
        except Exception as e:
            print(f"Error copying {src_path}: {e}")
    else:
        print(f"No match for {pattern}")
