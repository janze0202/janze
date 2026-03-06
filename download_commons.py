import urllib.request
import os
import json

client_id = "YOUR_UNSPLASH_ACCESS_KEY" # I don't have one right now, let's just use placeholder API if needed

# Let's use reliable placeholder service that generates images with text, but since user wants real images, 
# I will use Wikipedia Commons original file URLs with proper headers.

urls = {
    '1920_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/4/4e/1928_Ford_Model_A_Tudor_Sedan.jpg',
    '1920_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/4/41/Spirit_of_Ecstasy.jpg',
    '1950_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/d/da/1936_Chrysler_Airflow_4-door_sedan.jpg',
    '1950_logo.jpg': 'https://upload.wikimedia.org/wikipedia/commons/5/58/1953_Cadillac_Series_62_hood_ornament.jpg',
    '1990_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/c/ca/1999_Ford_Taurus_SE_sedan.jpg',
    '1990_logo.png': 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Volkswagen_logo_2012.svg/1024px-Volkswagen_logo_2012.svg.png',
    '2020_car.jpg': 'https://upload.wikimedia.org/wikipedia/commons/9/91/VW_ID.3_1st_Max_Pro_Performance_Makena-T%C3%BCrkis_vl.jpg',
    '2020_logo.png': 'https://upload.wikimedia.org/wikipedia/commons/8/8c/Nissan_logo.png'
}

out_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'
os.makedirs(out_dir, exist_ok=True)

for name, url in urls.items():
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'CoolBot/1.0 (https://example.com; coolbot@example.com)',
            'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
        })
        with urllib.request.urlopen(req) as response:
            with open(os.path.join(out_dir, name), 'wb') as f:
                f.write(response.read())
        print(f"Downloaded {name}")
    except Exception as e:
        print(f"Error downloading {name}: {e}")
