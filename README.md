# Hand Gesture Controlled LED System ✋💡

## Project Overview

The Hand Gesture Controlled LED System is a computer vision-based project that controls five LEDs using real-time hand gestures.

The system uses a webcam to detect hand movements with Python, OpenCV and MediaPipe. The detected finger positions are sent to an Arduino through USB serial communication, which controls the LEDs.

## Features

- Real-time hand gesture detection.
- Controls 5 LEDs using individual fingers.
- Uses MediaPipe for hand landmark detection.
- Uses OpenCV for live camera processing.
- Arduino serial communication at 9600 baud.
- Displays detected hand, finger status and FPS.
- Supports laptop and external cameras.

## Components Required

| Component | Quantity |
|---|---:|
| Arduino UNO | 1 |
| LEDs | 5 |
| 220Ω resistors | 5 |
| Breadboard | 1 |
| Jumper wires | Required |
| USB cable | 1 |
| Webcam | 1 |

## Software Requirements

- Python
- Arduino IDE
- OpenCV
- MediaPipe
- PySerial

## Hardware Connections

| LED | Arduino Pin |
|---|---|
| Thumb | D2 |
| Index Finger | D3 |
| Middle Finger | D4 |
| Ring Finger | D5 |
| Pinky Finger | D6 |

Connect each LED in series with a 220Ω resistor. Connect the LED cathodes to GND.

## Working Principle

1. The webcam captures the user's hand.
2. MediaPipe detects 21 hand landmarks.
3. Python identifies whether each finger is raised or lowered.
4. The finger positions are converted into a five-digit binary message.
5. The message is transmitted to Arduino using serial communication.
6. Arduino switches the corresponding LEDs ON or OFF.

**Example:**

`10100`

- Thumb: ON
- Index: OFF
- Middle: ON
- Ring: OFF
- Pinky: OFF

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/anushaat21/hand-gesture-led-control.git
```

### Step 2: Open the Project

```bash
cd hand-gesture-led-control
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
pip install opencv-python
```

### Step 4: Upload Arduino Code

1. Open Arduino IDE.
2. Open `arduino/gesture_led/gesture_led.ino`.
3. Connect Arduino to your computer.
4. Select the correct board and COM port.
5. Upload the program.

### Step 5: Run the Python Program

```bash
python gesture.py --port COM10 --cam 0
```

Replace `COM10` with your Arduino's actual COM port.

### Step 6: Control LEDs

Show your hand in front of the webcam.

- Raise a finger to turn its corresponding LED ON.
- Lower a finger to turn its corresponding LED OFF.
- Press `q` to exit.

## Project Structure

```text
hand-gesture-led-control/
│
├── arduino/
│   └── gesture_led/
│       └── gesture_led.ino
│
├── tools/
│   ├── test_camera.py
│   ├── test_hand.py
│   └── test_serial.py
│
├── docs/
│   ├── wiring_diagram.png
│   ├── banner.png
│   └── demo_leds.jpg
│
├── gesture.py
└── requirements.txt
```

## Technologies Used

- Python
- OpenCV
- MediaPipe
- Arduino UNO
- Embedded C / Arduino C++
- Serial Communication
- Computer Vision

## Applications

- Touchless control systems
- Human-computer interaction
- Smart home automation
- Assistive technology
- Robotics and automation

## Author

**Anusha A T**

GitHub: https://github.com/anushaat21

---
