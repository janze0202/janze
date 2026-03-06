import urllib.request
import os

images = {
    '1920_car.jpg': 'https://loremflickr.com/800/600/vintage,car/all',
    '1920_logo.jpg': 'https://loremflickr.com/800/600/rolls,royce,logo/all',
    '1950_car.jpg': 'https://loremflickr.com/800/600/classic,car,1950/all',
    '1950_logo.jpg': 'https://loremflickr.com/800/600/cadillac,logo/all',
    '1990_car.jpg': 'https://loremflickr.com/800/600/car,1990/all',
    '1990_logo.jpg': 'https://loremflickr.com/800/600/volkswagen,logo/all',
    '2020_car.jpg': 'https://loremflickr.com/800/600/electric,car,modern/all',
    '2020_logo.jpg': 'https://loremflickr.com/800/600/nissan,logo,flat/all'
}

out_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'

for name, url in images.items():
    try:
        print(f"Downloading {name}...")
        urllib.request.urlretrieve(url, os.path.join(out_dir, name))
    except Exception as e:
        print(f"Failed {name}: {e}")
print("Done")
