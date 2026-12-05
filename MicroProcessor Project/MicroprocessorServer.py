
from flask import Flask, request, render_template, jsonify
import cv2
import numpy as np
import os
from datetime import datetime
from threading import Lock

app = Flask(__name__)

# Create static folder if it does not exist
os.makedirs(app.static_folder, exist_ok=True)

IMAGE_PATH = os.path.join(
    app.static_folder, "received_image.jpg"
)

# Simple object database
objects = {
    "APPLE001": {
        "name": "Apple",
        "category": "Fruit",
        "color": "Red",
        "description": "A red apple.",
        "image": "/static/images/apple.jpg"
    },

    "ORANGE001": {
        "name": "Orange",
        "category": "Fruit",
        "color": "Orange",
        "description": "A citrus fruit.",
        "image": "/static/images/orange.jpg"
    },

    "BANANA001": {
        "name": "Banana",
        "category": "Fruit",
        "color": "Yellow",
        "description": "A yellow banana.",
        "image": "/static/images/bananas.jpg"
    }
}

# Store information about the latest scan
latest_scan = {
    "status": "Waiting for image",
    "qr_data": "",
    "object": None,
    "image_received": False,
    "timestamp": "",
    "version": 0
}

scan_lock = Lock()


# Main webpage
@app.route("/")
def index():
    return render_template("index.html")


# Receive images from ESP32-CAM
@app.route("/upload", methods=["POST"])
def upload_image():

    # Receive raw JPEG bytes
    image_data = request.data

    if not image_data:
        return "No image received", 400

    print("Image received successfully!")
    print("Image size:", len(image_data), "bytes")

    # Convert bytes into a NumPy array
    image_array = np.frombuffer(
        image_data, dtype=np.uint8
    )

    # Convert array into an OpenCV image
    image = cv2.imdecode(
        image_array, cv2.IMREAD_COLOR
    )

    if image is None:
        return "Invalid image", 400

    # Initialize QR code detector
    detector = cv2.QRCodeDetector()

    # Detect and decode QR code
    qr_data, points, _ = detector.detectAndDecode(image)

    qr_data = qr_data.strip()

    # Check if QR code was detected
    if qr_data:

        print("QR code detected:", qr_data)

        # Search for object in dictionary
        if qr_data in objects:

            identified_object = objects[qr_data]
            status = "Object identified"

            print("Object:", identified_object["name"])

        else:

            identified_object = None
            status = "Unknown object"

    else:

        identified_object = None
        status = "No QR code detected"

    with scan_lock:

        # Save the original camera image
        temp_path = IMAGE_PATH + ".tmp"

        with open(temp_path, "wb") as file:
            file.write(image_data)

        os.replace(temp_path, IMAGE_PATH)

        # Update latest scan information
        latest_scan.update({
            "status": status,
            "qr_data": qr_data,
            "object": identified_object,
            "image_received": True,
            "timestamp": datetime.now().strftime(
                "%H:%M:%S"
            ),
            "version": latest_scan["version"] + 1
        })

    return status, 200


# Send latest scan information to webpage
@app.route("/latest")
def latest():

    with scan_lock:
        return jsonify(latest_scan.copy())


# Start Flask server
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=10000
    )
