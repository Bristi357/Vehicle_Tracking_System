import requests, time, random

SERVER_URL = "http://192.168.31.242:5000/api/location"

VEHICLE_ID = input("Enter Vehicle ID: ")
vehicle_type = input("Enter vehicle type (two-wheeler/four-wheeler): ").strip().lower()
lat = float(input("Enter starting latitude: "))
lng = float(input("Enter starting longitude: "))

while True:
    lat += random.uniform(-0.001, 0.001)
    lng += random.uniform(-0.001, 0.001)

    data = {"vehicle_id": VEHICLE_ID, "lat": lat, "lng": lng, "vehicle_type": vehicle_type}
    try:
        requests.post(SERVER_URL, json=data)
        print("Sent:", data)
    except:
        print("Failed to send")

    time.sleep(3)
