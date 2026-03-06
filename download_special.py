import urllib.request
import os

images = {
    '1_car.jpg': '1928_Ford_Model_A_Tudor_Sedan.jpg',
    '1_logo_1.jpg': 'Spirit_of_Ecstasy.jpg',
    '1_logo_2.jpg': 'Mercedes-Benz_Star.jpg',
    '2_car.jpg': '1936_Chrysler_Airflow_4-door_sedan.jpg',
    '2_logo_1.jpg': '1953_Cadillac_Series_62_hood_ornament.jpg',
    '2_logo_2.jpg': 'GAZ-21_Volga_hood_ornament.jpg',
    '3_car.jpg': '1999_Ford_Taurus_SE_sedan.jpg',
    '3_logo_1.svg': 'Ford_Motor_Company_Logo.svg',
    '3_logo_2.svg': 'Volkswagen_logo_2012.svg',
    '4_car.jpg': 'VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    '4_logo_1.png': 'Nissan_logo.png',
    '4_logo_2.svg': 'Kia_Motors_new_logo.svg'
}

out_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

for name, filename in images.items():
    try:
        url = f"https://commons.wikimedia.org/wiki/Special:FilePath/{filename}"
        print(f"Downloading {name}...")
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response:
            with open(os.path.join(out_dir, name), 'wb') as f:
                f.write(response.read())
        print(f"Saved {name}")
    except Exception as e:
        print(f"Failed {name}: {e}")
