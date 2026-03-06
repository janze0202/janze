import shutil
import os

src_dir = r"C:\Users\Al Ron\.gemini\antigravity\brain\49e04fcb-25dc-4722-812c-473966a6b795"
dest_dir = r"C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images"

files = {
    "era1_car_extra_1772797418820.png": "era1_car_extra.png",
    "era1_logo_extra_1772797432713.png": "era1_logo_extra.png",
    "era2_car_extra_1772797449763.png": "era2_car_extra.png",
    "era2_logo_extra_1772797466713.png": "era2_logo_extra.png",
    "era3_car_extra_1772797483486.png": "era3_car_extra.png",
    "era3_logo_extra_1772797497010.png": "era3_logo_extra.png",
    "era4_car_extra_1772797512711.png": "era4_car_extra.png",
    "era4_logo_extra_1772797533823.png": "era4_logo_extra.png"
}

os.makedirs(dest_dir, exist_ok=True)

for src_name, dest_name in files.items():
    src_path = os.path.join(src_dir, src_name)
    dest_path = os.path.join(dest_dir, dest_name)
    try:
        shutil.copy(src_path, dest_path)
        print(f"Copied {src_name} to {dest_name}")
    except Exception as e:
        print(f"Error copying {src_name}: {e}")
