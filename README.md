# QR-code-scanner-using-ESP32-CAM
Final project for Microprocessors I. To create a QR code scanner using an ESP32-CAM, upload the image data via WiFi to a web-server. The web-server will then read the byte information of the image and display the correct object the QR code is linked to.
Author: Alexis X. Gonzalez Alvarado
Course: Microprocessors I
Professor: Daniel Mera

Project Description
This project implements a object identification system using an ESP32-CAM microcontroller, QR codes, wireless communication, and a python Flask server.
The ESP32-CAM captures images approximately every three seconds and transmits them through Wi-Fi to a local server. The server processes the received images, decodes the QR codes, and searches a predefined Python dictionary for matching object identifiers.
When an object is successfully identified, its name, category, color, description, and corresponding image are displayed on a web-based interface.
The project demonstrates a practical application of microcontroller programming, wireless communication, image processing, and Internet of Things (IoT) technology

Objectives:
-Implement automatic image acquisition using the ESP32-CAM
-Establish wireless communication between a microcontroller and a local server
-Decode QR codes using server-side image processing
-Retrieve object information results through a web interface
-Develop a functional prototype using minimal electronic components

Hardware Requirements
-ESP32-CAM
-ESP32-CAM-MB programming adapter
-USB cable
-Laptop or desktop computer
-Wi-Fi network or mobile hotspot
-Printed QR codes.

Software Requirements
-Arduino IDE
-ESP32 Arduino board package
-Python
-Flask
-OpenCV
-Numpy
-Web browser

System Architecture
1. The ESP32-CAM initializes its camera
2. The microcontroller connects to the Wi-Fi network
3. An image is captured
4. The image is transmitted to the Flask server using an HTTP POST request
5. The server decodes the QR code
6. The extracted identifier is compared with the object dictionary
7. The corresponding object information is displayed on the webpage
8. the process repeats after a three-second delay

Installation and Configuration
1. Install Python Dependencies

Run the following command:
python -m pip install -r requirements.txt

2. Configure the ESP32-CAM

Open the Arduino sketch using the Arduino IDE.
Replace the Wi-Fi credentials with the credentials of your network.

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

Configure the server URL using the IPv4 address of the computer hosting the Flask server.
const char* serverURL = "http://YOUR_SERVER_IP:10000/upload";
Select the AI Thinker ESP32-CAM board and upload the program.

3. Start the Flask Server

Navigate to the server directory and execute:

python app.py

The server operates on port 10000.

4. Open the Web Interface

Open a web browser on the computer hosting the server and navigate to:

http://localhost:10000

5. Operate the Scanner

Connect the ESP32-CAM to a USB power source.
Ensure that the ESP32-CAM and the computer hosting the server are connected to the same Wi-Fi network.
Place a registered QR code in front of the camera. The corresponding object information will be displayed on the webpage after successful identification.

Use the QR codes provided in the QR codes folder in Github to scan it

This project demonstrates the feasibility of implementing an object identification system using an ESP32-CAM and server-side image processing. The prototype successfully integrates embedded systems, wireless communication, and web development while minimal external electronic components.
