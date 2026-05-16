# Vehicle Tracking System

A real-time multi-vehicle tracking system built using **Flask**, **Leaflet.js**, and **OpenStreetMap (OSM)**. This project simulates GPS-enabled vehicles sending live location data to a Flask backend, which is then visualized on an interactive map frontend.

---

# Features

* Real-time vehicle tracking on OpenStreetMap

* Multiple vehicles tracked simultaneously

* Colored travel path (polyline) for each vehicle

* Live moving vehicle markers

* Different marker icons for two-wheelers and four-wheelers

* Timeline showing vehicle movement history

* Color-coded vehicle paths and timeline entries

* Multiple map layers (OSM, CARTO Light, CARTO Dark, Google Streets, Google Satellite)

* Layer controller for switching between map styles

* REST API-based communication using Flask

* Auto-adjusting map bounds to display all vehicles

* Popup details on marker hover

* Dynamic legend box displaying vehicle details

---

# Technologies Used

## Backend

* Python
* Flask

## Frontend

* HTML
* CSS
* JavaScript
* Leaflet.js
* OpenStreetMap (OSM)

## Communication

* REST API (GET & POST requests)

---

# Project Structure

```text
multi-vehicle-tracking/
│
├── app.py
├── simulator1.py
├── simulator2.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── car.png
│   └── bike.png
│
└── README.md
```

---

# How the System Works

## 1. Simulator

The simulator acts like a GPS device installed inside a vehicle.

Important:
Before running the simulator on another device or over a local network, update:

```python
SERVER_URL = "http://YOUR_IPV4_ADDRESS:5000/api/location"
```

Replace `YOUR_IPV4_ADDRESS` with the IPv4 address of the machine running the Flask server.

Example:

```python
SERVER_URL = "http://192.168.1.5:5000/api/location"
```

You can find your IPv4 address using:

### Windows

```bash
ipconfig
```

Look for:

```text
IPv4 Address
```

The simulator acts like a GPS device installed inside a vehicle.

* Sends live coordinates periodically
* Supports multiple vehicles
* Accepts:

  * Vehicle ID
  * Vehicle Type
  * Starting Coordinates

Example data sent:

```json
{
  "vehicle_id": "vehicle_1",
  "vehicle_type": "four-wheeler",
  "lat": 22.5726,
  "lng": 88.3639
}
```
Here simulator1 runs taking vehicle_id(vehicle_1), vehicle_type(four-wheeler) and the starting coordinates(22.5726, 88.3639 (Kolkata)) as written in the code.

But simulator2 takes user-input of all these values.

More vehicles can be added by running these simulators multiple times in different terminals.

---

## 2. Flask Backend

The Flask server:

* Receives vehicle location data through API endpoints
* Stores data temporarily using an in-memory Python dictionary
* Provides stored data to the frontend

### API Endpoints

#### POST `/api/location`

Receives vehicle location data.

#### GET `/api/location`

Returns all tracked vehicle data.

---

## 3. Frontend

The frontend uses:

* Leaflet.js
* OpenStreetMap tiles

to display:

* Vehicle markers
* Travel paths
* Timeline
* Legend box
* Live updates
* Layer controller
* Multiple map layers 

---

# In-Memory Data Storage

This project currently uses an in-memory Python dictionary instead of a traditional database.

Example structure:

```python
vehicles = {
    "vehicle_1": [
        {
            "lat": 22.57,
            "lng": 88.36,
            "time": "2025-09-02 10:30:00",
            "vehicle_type": "four-wheeler"
        }
    ]
}
```

Note:
Data is temporary and gets erased when the Flask server stops.

Future improvements may include:

* MySQL
* PostgreSQL
* MongoDB
* SQLite

---

# Installation & Setup

## 1. Create Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 2. Install Dependencies

```bash
pip install flask requests
```

---

## 3. Run Flask Server

```bash
python app.py
```

Server runs at:

```text
http://127.0.0.1:5000
```

---

## 4. Run Simulator

Open another terminal:

```bash
python simulator1.py
```

This simulator will run taking the initial coordinates according to the code.

In a new terminal:

```bash
python simulator2.py
```

This simulator will ask for:

* Vehicle ID
* Vehicle Type
* Starting Latitude
* Starting Longitude

You can run multiple simulators simultaneously.

---

# User Interface Features

## Vehicle Marker Icons

* Four-wheelers use car icons
* Two-wheelers use bike icons

## Interactive Map Layers

The frontend supports multiple map styles:

* OpenStreetMap
* CARTO Light Theme
* CARTO Dark Theme
* Google Streets
* Google Satellite

Users can switch between layers using the built-in Leaflet layer controller.

## Hover Popups

Vehicle details appear when hovering over markers.

## Dynamic Polylines

Each vehicle path is shown with a unique color.

## Timeline

Displays:

* Vehicle ID
* Timestamp
* Coordinates

## Legend Box

Displays:

* Vehicle names
* Associated colors/icons

---