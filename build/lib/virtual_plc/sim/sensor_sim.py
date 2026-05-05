import time
import socket
import struct
from src.virtual_plc.sim.modbus_client import send_request

HOST = "127.0.0.1"
PORT = 5020

def write_coil(sock, address, value):
    payload = struct.pack(">HH", address, 0xFF00 if value else 0x0000)
    send_request(sock, 5, payload)

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("Sensor Connected to Modbus PLC")

        state = 0
        # Simulate sensor input by toggling coil 0 every second
        while True:
            state = 1 -state  # toggle between 0 and 1
            write_coil(s, 1, state) # write to coil 1 to simulate sensor input
            print(f"[SENSOR] coil 1 -> {state}") 
            time.sleep(2)

if __name__ == "__main__":
    main()