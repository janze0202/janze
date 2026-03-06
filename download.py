import urllib.request
import os

urls = {
    'boxy_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/4/4e/1928_Ford_Model_A_Tudor_Sedan.jpg',
    'streamline_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/d/da/1936_Chrysler_Airflow_4-door_sedan.jpg',
    'aero_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/9/93/Porsche_911_Carrera_S_%28992%29_IMG_3661.jpg',
    'ev_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/9/91/VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    'old_logo.png': 'https://upload.wikimedia.org/wikipedia/commons/5/5e/Cadillac_logo.png',
    'new_logo.png': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Volkswagen_logo_2019.svg/1024px-Volkswagen_logo_2019.svg.png'
}

img_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'

opener = urllib.request.build_opener()
opener.addheaders = [('User-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)')]
urllib.request.install_opener(opener)

for k, v in urls.items():
    print(f"Downloading {k}...")
    urllib.request.urlretrieve(v, os.path.join(img_dir, k))

print("All done!")
