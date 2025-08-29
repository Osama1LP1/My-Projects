import requests
import time
try:
    print ("--Welcome to OpenWeather\n")
    my_key ="329ecfb08de91fce2db7007d29c00434"
    country = input("Enter country: ").capitalize()
    api = f"https://api.openweathermap.org/data/2.5/weather?q={country}&appid={my_key}&units=metric&lang=en"
    respone = requests.get(api)
    data = respone.json()
    print (f"city: {data['name']}")
except Exception as e:
    print (f"Error: |{e}|")
else:
    print ("-" * 5)
    time.sleep(1)
    for i in data['weather']:
        for n, y in i.items():
            print (f"{n}: {y}")
    print ("-" * 5)
    time.sleep(1)
    for i, y in data['main'].items():
        print (f"{i}: {y}")
    time.sleep(1)
