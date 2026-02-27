import random
import time
import asyncio
from dataclasses import dataclass

@dataclass
class SensorData:
    timestamp: float
    vibration: float  # mm/s
    temperature: float # °C
    pressure: float    # bar
    anomaly_detected: bool = False

class IoTSimulator:
    """
    Simulates real-time IoT sensor streams for the Mirror-Bot.
    Includes logic for anomaly injection to test predictive maintenance.
    """
    def __init__(self):
        self.base_vibration = 2.5
        self.base_temp = 45.0
        self.base_pressure = 6.0
        self.anomaly_mode = False

    def toggle_anomaly(self):
        self.anomaly_mode = not self.anomaly_mode

    def get_reading(self) -> SensorData:
        noise = lambda val, scale: val + random.uniform(-scale, scale)
        
        if self.anomaly_mode:
            # Inject erratic patterns (potential failure)
            vibration = noise(self.base_vibration * 3, 1.5)
            temp = noise(self.base_temp + 15, 5.0)
            pressure = noise(self.base_pressure + 2.0, 0.5)
            anomaly = True
        else:
            vibration = noise(self.base_vibration, 0.2)
            temp = noise(self.base_temp, 0.5)
            pressure = noise(self.base_pressure, 0.1)
            anomaly = vibration > 3.5 or temp > 55.0

        return SensorData(
            timestamp=time.time(),
            vibration=round(vibration, 2),
            temperature=round(temp, 1),
            pressure=round(pressure, 2),
            anomaly_detected=anomaly
        )

async def data_streamer(callback):
    simulator = IoTSimulator()
    while True:
        data = simulator.get_reading()
        await callback(data)
        await asyncio.sleep(1) # 1Hz sampling
