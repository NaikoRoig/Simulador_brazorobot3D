import random

class RLTrajectoryAdapter:
    """
    Autonomous adaptation module using simulated Reinforcement Learning.
    Adjusts trajectories in real-time to avoid collisions based on proximity sensors.
    """
    def __init__(self):
        self.learning_rate = 0.01
        self.collision_proximity = 0.5 # meters
        self.safe_margin = 1.2

    def solve_trajectory(self, current_pos, target_pos, objects_nearby):
        """
        Simulates an RL policy deciding the next safe movement.
        """
        is_safe = True
        correction_vector = [0, 0, 0]

        for obj in objects_nearby:
            dist = self._calculate_distance(current_pos, obj["pos"])
            if dist < self.safe_margin:
                is_safe = False
                # Calculate simple avoidance (repulsion)
                correction_vector = [
                    (current_pos[i] - obj["pos"][i]) * 0.5 for i in range(3)
                ]
        
        return {
            "next_step": [target_pos[i] + correction_vector[i] for i in range(3)],
            "autonomous_correction": not is_safe,
            "confidence": 0.92 if is_safe else 0.75
        }

    def _calculate_distance(self, p1, p2):
        return sum((a - b)**2 for a, b in zip(p1, p2))**0.5
