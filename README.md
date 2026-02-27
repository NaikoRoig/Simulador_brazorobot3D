# 🤖 Mirror-Bot System | Digital Twin & Predictive AI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.95.0%2B-009688.svg?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

Mirror-Bot is a cutting-edge **Industrial Digital Twin** solution integrated with **Predictive Maintenance AI**. It provides real-time 3D synchronization of robotic arms (6DOF) while simultaneously monitoring asset health through synthetic IoT data streams.

---

## 🚀 Key Features

- **Real-Time Digital Twin**: Low-latency 3D synchronization using Three.js and WebSockets (FastAPI).
- **Predictive Maintenance Engine**: AI-driven health monitoring (Vibration, Temperature, Pressure) with failure prediction.
- **Trajectory Validation**: Mirroring system to validate robot movements before physical execution.
- **Interactive Dashboard**: Modern industrial UI with live OEE (Overall Equipment Effectiveness) tracking.
- **Anomaly Simulation**: Built-in tools to test AI response to extreme operating conditions.

---

## 🛠️ Tech Stack

- **Backend**: Python, FastAPI, WebSockets, asyncio.
- **Frontend**: Vanilla JS, Three.js (3D Rendering), Google Fonts (Orbitron/Inter).
- **Core AI**: Predictive Maintenance algorithms & Trajectory Adapters.
- **Simulation**: Custom IoT sensors streaming at 2Hz.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[IoT Simulator] -->|Sensor Data| B(FastAPI Backend)
    C[Digital Twin Engine] -->|Robot State| B
    B -->|WebSocket Payload| D[Web Dashboard]
    D -->|Real-time Rendering| E[Three.js Viewport]
    D -->|Health Status| F[AI Console]
    G[Control System] <--> B
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10 or higher.
- A modern web browser.

### Steps
1. **Clone the repository**:
   ```bash
   git clone https://github.com/NaikoRoig/Simulador_brazorobot3D.git
   cd Simulador_brazorobot3D
   ```

2. **Install dependencies**:
   ```bash
   pip install fastapi uvicorn
   ```

3. **Run the system**:
   - For Windows users: Simply double-click on `lanzar_monitor.bat`.
   - Manual start:
     ```bash
     cd backend
     python main.py
     ```

4. **Access the Dashboard**:
   Open your browser and navigate to `http://localhost:8000`.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

Created with ❤️ by **NaikoRoig** for Advanced Industrial Robotics.
