from flask import Flask, request, jsonify, render_template
import datetime

app = Flask(__name__)

# In-memory storage: {vehicle_id: [ {lat, lng, time}, ... ] }
vehicles = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/location", methods=["POST"])
def receive_location():
    data = request.get_json()
    vehicle_id = data.get("vehicle_id", "unknown")
    lat = data.get("lat")
    lng = data.get("lng")
    vehicle_type = data.get("vehicle_type", "four-wheeler")  # default
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if vehicle_id not in vehicles:
        vehicles[vehicle_id] = []
    vehicles[vehicle_id].append({"lat": lat, "lng": lng, "time": timestamp, "vehicle_type": vehicle_type})

    return jsonify({"status": "success", "message": "Location received"})

@app.route("/api/location", methods=["GET"])
def get_locations():
    return jsonify(vehicles)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
