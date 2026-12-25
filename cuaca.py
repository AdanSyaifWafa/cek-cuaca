# import requests
# from rahasia import key

# kota = "Jakarta"
# response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={kota}&appid={key}&units=metric")

# if response.status_code == 200:
#     data = response.json()
#     print(f"{data['name']}")
#     print(f"{data['main']['temp']}")
# else:
#     print(f"data tidak ditemukan {response.status_code}")    

print("==========================================================================")    

# import requests
# from rahasia import key

# ada While true
# while True:
#     kota = input("Masukan nama kota('s' keluar dari program): ").lower().strip()
#     if kota == 's':
#         print("berhasil keluar dari program")
#         break
    
#     response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={kota}&appid={key}&units=metric")

#     if response.status_code == 200:
#         data = response.json()
#         print(f"{data['name']}")
#         print(f"{data['main']['temp']}")
#     else:
#         print(f"data tidak tersedia {response.status_code}")
#         continue

print("==========================================================================")    

import requests
from rahasia import key

while True:
    kota = input("Masukan nama kota('s' keluar dari program): ").lower().strip()
    if kota == 's':
        print("berhasil keluar dari program")
        break

    try:
        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={kota}&appid={key}&units=metric",
            timeout=10,
        )
    except requests.exceptions.RequestException:
        print("gagal terhubung ke internet, cek sinyal kamu")
        continue

    if response.status_code == 200:
        data = response.json()
        print(f"{data['name']}")
        print(f"{data['main']['temp']} derajat Celcius")
    else:
        print(f"data tidak tersedia {response.status_code}")