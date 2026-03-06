import requests
import os

# Используем прямые ссылки на JPG файлы через Pixabay (не требуют сложных заголовков) или Unsplash Source
urls = {
    'img_1920_car.jpg': 'https://cdn.pixabay.com/photo/2012/11/02/13/02/car-63930_1280.jpg',
    'img_1920_logo.jpg': 'https://cdn.pixabay.com/photo/2015/09/02/12/25/mercedes-918494_1280.jpg',
    'img_1950_car.jpg': 'https://cdn.pixabay.com/photo/2016/04/01/12/16/car-1300629_1280.jpg',
    'img_1950_logo.jpg': 'https://cdn.pixabay.com/photo/2016/11/22/23/15/car-1851111_1280.jpg',
    'img_1990_car.jpg': 'https://cdn.pixabay.com/photo/2016/11/18/12/51/automobile-1834274_1280.jpg',
    'img_1990_logo.jpg': 'https://cdn.pixabay.com/photo/2016/12/07/15/24/volkswagen-1889652_1280.jpg',
    'img_2020_car.jpg': 'https://cdn.pixabay.com/photo/2020/05/14/19/14/car-5171018_1280.jpg',
    'img_2020_logo.png': 'https://cdn.pixabay.com/photo/2017/03/27/14/56/auto-2179220_1280.png'
}

img_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

for name, url in urls.items():
    try:
        print(f"Downloading {name}...")
        r = requests.get(url, headers=headers, timeout=15)
        if r.status_code == 200:
            with open(os.path.join(img_dir, name), 'wb') as f:
                f.write(r.content)
            print(f"Saved {name}")
        else:
            print(f"Error {r.status_code} for {name}")
    except Exception as e:
        print(f"Failed {name}: {e}")

print("Done")
