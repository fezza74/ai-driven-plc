import time

class PLC:
    def __init__(self):
        self.inputs = {"Sensor": False}
        self.outputs = {"Lamp": False}
    def scan(self):
        self.outputs["Lamp"] = self.inputs["Sensor"]
    def run(self):
        print("Starting PLC...")
        while True:
            self.scan()
            print(f"Sensor: {self.inputs['Sensor']}, Lamp: {self.outputs['Lamp']}")
            time.sleep(0.5)
if __name__ == "__main__":
    plc = PLC()
    plc.run()