# 🚦 Crowd Control System using Raspberry Pi Pico

> A smart embedded system that monitors crowd density in real-time using IR sensors and automatically controls entry through a servo motor while providing visual and audio alerts.

<p align="center">
  <img src="images/prototype.jpg" alt="Crowd Control System Prototype" width="700"/>
</p>

---

## 📖 Overview

The **Crowd Control System** is an embedded systems project designed to improve safety in crowded public areas by automatically monitoring the number of people entering and exiting a designated space.

The system uses **Infrared (IR) sensors** to count people, a **Raspberry Pi Pico** to process the data, a **16×2 LCD** to display the crowd status, a **voice module with speaker** for announcements, and a **servo motor** to control the entrance gate.

When the number of people exceeds the predefined limit, the system automatically closes the gate, displays warning messages, and plays an audio alert to prevent further entry.

---

# 🎯 Problem Statement

Managing large crowds manually in public places such as malls, temples, railway stations, stadiums, and event venues is inefficient and prone to errors.

This project provides an automated solution that:

- Monitors crowd density in real-time
- Prevents overcrowding
- Improves public safety
- Reduces human intervention

---

# ✨ Features

- 👥 Real-time people counting
- 🚪 Automatic gate control
- 📟 LCD status display
- 🔊 Voice warning announcements
- ⚡ Fast response using Raspberry Pi Pico
- 💰 Low-cost implementation
- 🔧 Easy to build and maintain

---

# 🛠 Hardware Components

| Component | Purpose |
|------------|---------|
| Raspberry Pi Pico | Main controller |
| IR Sensors | Detect people entering and exiting |
| 16×2 LCD Display | Display crowd status |
| Servo Motor | Open/Close gate |
| Voice Module | Store warning messages |
| Speaker | Audio alerts |
| Breadboard | Circuit connections |
| Jumper Wires | Wiring |
| USB Cable | Power supply |

---

# 💻 Software Requirements

- MicroPython / Embedded Python
- Thonny IDE
- Raspberry Pi Pico SDK
- LCD Library
- Servo Library

---

# ⚙️ System Architecture

```text
                  +------------------+
                  |    IR Sensors    |
                  +--------+---------+
                           |
                           |
                  +--------v---------+
                  | Raspberry Pi Pico|
                  +--------+---------+
                           |
        ------------------------------------------
        |                 |                     |
        |                 |                     |
+-------v------+   +------v------+      +------v------+
| LCD Display  |   | Servo Motor |      | Voice Module|
+--------------+   +-------------+      +------+------+
                                                 |
                                          +------v------+
                                          |  Speaker    |
                                          +-------------+
```

---

# 🔄 Working Principle

1. The IR sensors detect people entering and leaving the area.
2. Raspberry Pi Pico updates the total crowd count.
3. The crowd count is compared with the predefined threshold.
4. If the crowd is within the limit:
   - Gate remains open.
   - LCD displays **Normal Crowd**.
5. If the crowd reaches the warning level:
   - LCD displays **Medium Crowd**.
6. If the crowd exceeds the limit:
   - Servo motor closes the gate.
   - LCD displays **Overcrowded**.
   - Voice module plays warning announcements.

---

# 📊 Flowchart

```text
             START
                |
                |
        Initialize System
                |
                |
      Detect Entry/Exit Person
                |
                |
        Update Crowd Count
                |
                |
      Is Count > Threshold?
          /             \
        NO               YES
        |                 |
 Display Normal      Display Warning
 Keep Gate Open      Play Voice Alert
                     Close Gate
          \          /
            Continue
                |
               END
```

---

# 📷 Project Images

## Prototype

```
images/prototype.jpg
```

## Circuit

```
images/circuit.jpg
```

## LCD Output

```
images/lcd_output.jpg
```

## Working Model

```
images/working.jpg
```

---

# 📁 Project Structure

```
Crowd-Control-System/
│
├── README.md
├── LICENSE
├── main.py
├── requirements.txt
│
├── images/
│   ├── prototype.jpg
│   ├── circuit.jpg
│   ├── lcd_output.jpg
│   └── working.jpg
│
├── code/
│   └── crowd_control.py
│
├── diagrams/
│   ├── architecture.png
│   └── flowchart.png
│
└── docs/
    ├── Report.pdf
    └── Presentation.pptx
```

---

# 🚀 Future Enhancements

- 📱 IoT-based remote monitoring
- ☁ Cloud database integration
- 🤖 AI camera-based people detection
- 📊 Web dashboard
- 📈 Crowd analytics
- 📲 Mobile application
- 🚨 Emergency evacuation system

---

# 🌍 Applications

- Shopping Malls
- Railway Stations
- Airports
- Stadiums
- Temples
- Hospitals
- Exhibition Centers
- Concert Halls
- Metro Stations
- Government Offices

---

# 📈 Advantages

- Real-time monitoring
- Automatic crowd control
- Low power consumption
- Cost-effective
- Easy installation
- High reliability
- Improves public safety
- Reduces manual work

---

# ⚠️ Limitations

- IR sensors may miscount when multiple people enter together.
- Performance decreases in complex crowd movements.
- Limited monitoring range.
- No internet connectivity in the current prototype.

---

# 🧪 Results

The prototype successfully:

- Counted people entering and exiting.
- Displayed live crowd status.
- Controlled gate operation automatically.
- Generated voice alerts during overcrowding.
- Demonstrated stable real-time performance.

---

# 📚 Technologies Used

- Raspberry Pi Pico
- Embedded Systems
- MicroPython
- IR Sensors
- Servo Motor
- LCD Display
- Voice Module
- Electronics

---

# 👨‍💻 Team Members

- **Sannithi Bhaskar**
- Mohith Kumar
- Vardhan Reddy
- Tanvi Rishitha
- Mohana Rupa
- Haarika D

---

# 👨‍🏫 Guide

**Assistant Professor**

Engineering Clinic Project

VIT-AP University

---

# 📄 License

This project is developed for **academic and educational purposes**.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

---

<p align="center">
<b>Developed with ❤️ by Team Crowd Control System</b>
</p>
