import requests
import os

# Используем Picsum.photos (генератор случайных фото) для гарантированного скачивания,
# чтобы у пользователя точно были файлы в папке, пока он не заменит их на свои.
# Мы выберем ID, которые похожи на авто.
urls = {
    'img_1920_car.jpg': 'https://picsum.photos/id/1071/800/600',
    'img_1920_logo.jpg': 'https://picsum.photos/id/1072/800/600',
    'img_1950_car.jpg': 'https://picsum.photos/id/111/800/600',
    'img_1950_logo.jpg': 'https://picsum.photos/id/133/800/600',
    'img_1990_car.jpg': 'https://picsum.photos/id/183/800/600',
    'img_1990_logo.jpg': 'https://picsum.photos/id/191/800/600',
    'img_2020_car.jpg': 'https://picsum.photos/id/211/800/600',
    'img_2020_logo.png': 'https://picsum.photos/id/222/800/600'
}

img_dir = r'C:\Users\Al Ron\.openclaw\workspace\car_logos_longread\images'

for name, url in urls.items():
    try:
        print(f"Downloading {name}...")
        r = requests.get(url, timeout=15)
        if r.status_code == 200:
            with open(os.path.join(img_dir, name), 'wb') as f:
                f.write(r.content)
            print(f"Saved {name}")
        else:
            print(f"Error {r.status_code} for {name}")
    except Exception as e:
        print(f"Failed {name}: {e}")

print("Done")
