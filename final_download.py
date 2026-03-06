import requests
import os

urls = {
    'img_1920_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/4/4e/1928_Ford_Model_A_Tudor_Sedan.jpg',
    'img_1920_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/4/41/Spirit_of_Ecstasy.jpg',
    'img_1950_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/d/da/1936_Chrysler_Airflow_4-door_sedan.jpg',
    'img_1950_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/5/58/1953_Cadillac_Series_62_hood_ornament.jpg',
    'img_1990_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/c/ca/1999_Ford_Taurus_SE_sedan.jpg',
    'img_1990_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/6/6d/Volkswagen_logo_2019.svg',
    'img_2020_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/9/91/VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    'img_2020_logo.png': 'https://upload.wikimedia.org/wikipedia/commons/8/8c/Nissan_logo.png'
}

img_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'
headers = {'User-Agent': 'Mozilla/5.0'}

for name, url in urls.items():
    try:
        print(f"Downloading {name}...")
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code == 200:
            with open(os.path.join(img_dir, name), 'wb') as f:
                f.write(r.content)
        else:
            print(f"Error {r.status_code} for {name}")
    except Exception as e:
        print(f"Failed {name}: {e}")

print("Done")
