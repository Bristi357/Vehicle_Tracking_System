import requests, time, random

SERVER_URL = "http://192.168.31.242:5000/api/location"
VEHICLE_ID = "vehicle_1"

lat, lng = 22.5726, 88.3639  # Start at Kolkata

while True:
    lat += random.uniform(-0.001, 0.001)
    lng += random.uniform(-0.001, 0.001)

    data = {"vehicle_id": VEHICLE_ID, "lat": lat, "lng": lng}
    try:
        requests.post(SERVER_URL, json=data)
        print("Sent:", data)
    except:
        print("Failed to send")

    time.sleep(3)

