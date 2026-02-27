from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from core.iot_engine import IoTSimulator, data_streamer
from core.predictive_maint import PredictiveMaintenanceAI
from core.rl_adapter import RLTrajectoryAdapter
import asyncio
import json
import os

app = FastAPI()

# Core instances
iot_sim = IoTSimulator()
ai_maintenance = PredictiveMaintenanceAI()
rl_traject = RLTrajectoryAdapter()

# Frontend distribution
app.mount("/static", StaticFiles(directory="../frontend"), name="static")

@app.websocket("/ws/digital-twin")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # 1. Get IoT Data
            sensor_data = iot_sim.get_reading()
            data_dict = {
                "vibration": sensor_data.vibration,
                "temperature": sensor_data.temperature,
                "pressure": sensor_data.pressure,
                "timestamp": sensor_data.timestamp
            }

            # 2. Run Predictive AI
            health_analysis = ai_maintenance.analyze_health(data_dict)

            # 3. Simulate Robot Position (Mirroring)
            # In a real system, this would come from the PLC/ROS
            robot_state = {
                "joints": [0, 0, 0, 0, 0, 0], # Placeholder for 6DOF
                "pos": [1.2, 0.5, 0.8]
            }

            # 4. Pack and Send
            payload = {
                "sensors": data_dict,
                "health": health_analysis,
                "robot": robot_state
            }
            
            await websocket.send_text(json.dumps(payload))
            await asyncio.sleep(0.5) # 2Hz Update rate for Digital Twin

    except WebSocketDisconnect:
        print("Client disconnected")

@app.get("/")
async def root():
    return {"message": "Mirror-Bot Backend Active", "status": "online"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
