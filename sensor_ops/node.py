# sensor_ops/node.py
import random


class SensorNode:
    def __init__(self, node_id):
        self.node_id = node_id
        self.status = "ACTIVE"

    def baca_sensor(self):
        # 20% chance error
        if random.random() < 0.2:
            raise Exception(f"Sensor {self.node_id} mengalami malfungsi!")

        suhu = round(random.uniform(20.0, 35.0), 1)
        kelembapan = round(random.uniform(40.0, 80.0), 1)
        return suhu, kelembapan
