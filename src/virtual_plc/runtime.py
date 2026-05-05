import time
import threading
from typing import List, Callable
from virtual_plc.parser import load_logic_file
from virtual_plc.executor import compile_rules

class VirtualPLC:
    """
    Complete PLC Runtime:
    - Digital coils
    - Analog registers
    - Scan cycle
    - Compiled ST logic execution
    - HMI and Modbus methods
    """
    def __init__(self, logic_file: str | None = None):
        # PLC memories
        self.coils: List[int] = [0] * 16  # Digital outputs
        self.registers: List[float] = [0.0] * 16  # Analog registers

        # Compiled logic
        self.rules: List[Callable] = []

        # If ST logic file provided, load and compile it
        if logic_file:
            self.load_logic(logic_file)

        # Run PLC cycle in a separate thread
        self.running = True
        self.thread = threading.Thread(target = self._scan_loop, daemon=True)
        self.thread.start()

    # HMI and Modbus placeholders
    def set_coil(self,index: int, value: bool):
        if 0 <= index < len(self.coils):
            self.coils[index] = 1 if value else 0

    def set_register(self, index: int, value: float):
        if 0 <= index < len(self.registers):
            self.registers[index] = int(value)

    def get_coils(self):
        return self.coils
    
    def get_registers(self):
        return self.registers
    
    # ST Logic
    def load_logic(self, logic_file: str):
        # Load and compile ST logic from file
        self.rules = compile_rules(logic_file)

    # PLC Cycle
    def _scan_loop(self):
        # PLC scan cycle: execute rules every 100ms
        while self.running:
            self.scan()
            time.sleep(0.1)

    def scan(self):
        # Execute all compiled rules
        context = {
            'COILS': self.coils,
            'REGISTERS': self.registers
        }
        for rule in self.rules:
            rule(context)

    #stopping the PLC
    def stop(self): 
        self.running = False
        self.thread.join()

# Manul testing
if __name__ == "__main__":
    virtualPLC = VirtualPLC('examples/simple_logic.st')
    print('PLC is running. Press Ctrl+C to stop.')
    while True:
        time.sleep(1)
        