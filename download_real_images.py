import urllib.request
import os

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'}

images = {
    '1920_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/1928_Ford_Model_A_Tudor_Sedan.jpg/800px-1928_Ford_Model_A_Tudor_Sedan.jpg',
    '1920_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Spirit_of_Ecstasy.jpg/800px-Spirit_of_Ecstasy.jpg',
    '1950_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/1936_Chrysler_Airflow_4-door_sedan.jpg/800px-1936_Chrysler_Airflow_4-door_sedan.jpg',
    '1950_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/58/1953_Cadillac_Series_62_hood_ornament.jpg/800px-1953_Cadillac_Series_62_hood_ornament.jpg',
    '1990_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/1999_Ford_Taurus_SE_sedan.jpg/800px-1999_Ford_Taurus_SE_sedan.jpg',
    '1990_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Volkswagen_logo_2012.svg/800px-Volkswagen_logo_2012.svg.png',
    '2020_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg/800px-VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    '2020_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Nissan_logo.png/800px-Nissan_logo.png'
}

out_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'
os.makedirs(out_dir, exist_ok=True)

for name, url in images.items():
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response:
            with open(os.path.join(out_dir, name), 'wb') as f:
                f.write(response.read())
        print(f"Downloaded {name}")
    except Exception as e:
        print(f"Error downloading {name}: {e}")
