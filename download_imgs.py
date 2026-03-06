import urllib.request
import os

urls = {
    '1_car_1920s.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/1928_Ford_Model_A_Tudor_Sedan.jpg/800px-1928_Ford_Model_A_Tudor_Sedan.jpg',
    '1_logo_rolls.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/Spirit_of_Ecstasy.jpg/800px-Spirit_of_Ecstasy.jpg',
    '1_logo_merc.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/b3/Mercedes-Benz_Star.jpg/800px-Mercedes-Benz_Star.jpg',
    
    '2_car_1950s.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/da/1936_Chrysler_Airflow_4-door_sedan.jpg/800px-1936_Chrysler_Airflow_4-door_sedan.jpg',
    '2_logo_cadillac.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/58/1953_Cadillac_Series_62_hood_ornament.jpg/800px-1953_Cadillac_Series_62_hood_ornament.jpg',
    '2_logo_gaz.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/05/GAZ-21_Volga_hood_ornament.jpg/800px-GAZ-21_Volga_hood_ornament.jpg',
    
    '3_car_1990s.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/ca/1999_Ford_Taurus_SE_sedan.jpg/800px-1999_Ford_Taurus_SE_sedan.jpg',
    '3_logo_vw_3d.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Volkswagen_logo_2019.svg/800px-Volkswagen_logo_2019.svg.png',
    '3_logo_bmw_3d.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/BMW.svg/800px-BMW.svg.png',
    
    '4_car_ev.jpg': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/91/VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg/800px-VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    '4_logo_vw_flat.png': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Volkswagen_logo_2019.svg/800px-Volkswagen_logo_2019.svg.png',
    '4_logo_bmw_flat.png': 'https://upload.wikimedia.org/wikipedia/commons/thumb/f/f8/BMW_logo_%282020%29.svg/800px-BMW_logo_%282020%29.svg.png',
    '4_logo_nissan_flat.png': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Nissan_logo.png/800px-Nissan_logo.png'
}

img_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'

opener = urllib.request.build_opener()
opener.addheaders = [('User-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')]
urllib.request.install_opener(opener)

for k, v in urls.items():
    try:
        print(f"Downloading {k}...")
        urllib.request.urlretrieve(v, os.path.join(img_dir, k))
    except Exception as e:
        print(f"Failed {k}: {e}")

print("Done")
