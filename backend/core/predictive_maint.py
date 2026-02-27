from typing import Dict, Any

class PredictiveMaintenanceAI:
    """
    Mirror-Bot Core AI: Analyzes sensor patterns to detect imminent failures.
    Provides piece-specific diagnostics and estimated Time-To-Failure (TTF).
    """
    def __init__(self):
        self.failure_thresholds = {
            "vibration": 5.0,
            "temperature": 70.0,
            "pressure": 9.0
        }
        # Components map for specific diagnosis
        self.component_fault_map = {
            "vibration": ("Rodamiento Eje Principal", "8 horas"),
            "temperature": ("Motor de Tracción J2", "12 horas"),
            "pressure": ("Circuito Hidráulico Pinza", "4 horas")
        }

    def analyze_health(self, data: Dict[str, Any]) -> Dict[str, Any]:
        alerts = []
        health_status = "HEALTHY" # GREEN
        
        # Check for critical thresholds
        if data["vibration"] > self.failure_thresholds["vibration"]:
            health_status = "CRITICAL" # RED
            piece, ttf = self.component_fault_map["vibration"]
            alerts.append({"piece": piece, "ttf": ttf, "cause": "Vibración Excesiva"})
            
        elif data["temperature"] > 60.0:
            health_status = "WARNING" # YELLOW
            piece, ttf = self.component_fault_map["temperature"]
            alerts.append({"piece": piece, "ttf": ttf, "cause": "Sobrecalentamiento progresivo"})

        return {
            "status": health_status,
            "alerts": alerts,
            "oee_impact": "-15%" if alerts else "0%"
        }
