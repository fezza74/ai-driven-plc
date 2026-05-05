import socket
import struct
import threading
import time
from virtual_plc.executor import compile_rules

HOST = "0.0.0.0"
PORT = 5020  # Port 502 requires privileges, so we use 5020

# simple coil map (digital outputs)
COILS = [0] * 16  # 16 coils
REGISTERS = [0] * 16  # 16 holding registers

def handle_client(conn, addr):
    print(f"Client connected to: {addr}")
    try:
        while True:
            # Modbus TCP header: 7 bytes
            header = conn.recv(7)
            if not header:
                break

            transaction_id, protocol_id, length, unit_id = struct.unpack(">HHHB", header)
            pdu = conn.recv(length - 1)
            if not pdu:
                break

            function_code = pdu[0]

            if function_code == 1:  # Read Coils
                start, quantity = struct.unpack(">HH", pdu[1:5])
                print(f"Read Coils request: start={start}, quantity={quantity}")  # debug print
                bits = COILS[start:start+quantity]
                print(f"bits: {bits}")  # debug print
                # pack bits into bytes
                byte_count = (quantity + 7) // 8
                data = 0
                for i, bit in enumerate(bits):
                    if bit:
                        data |= (1 << i)
                resp_pdu = struct.pack("BB", function_code, byte_count) + data.to_bytes(byte_count, "little")
            elif function_code == 3:  # Read Holding Registers
                start, quantity = struct.unpack(">HH", pdu[1:5])
                values = REGISTERS[start:start+quantity]
                byte_count = quantity * 2
                data = b""
                for val in values:
                    data += struct.pack(">H", val)
                resp_pdu = struct.pack("BB", function_code, byte_count) + data
            elif function_code == 5:  # Write Single Coil
                address, value = struct.unpack(">HH", pdu[1:5])
                COILS[address] = 1 if value == 0xFF00 else 0
                resp_pdu = pdu  # echo request
            elif function_code == 6:  # Write Single Register
                address, value = struct.unpack(">HH", pdu[1:5])
                REGISTERS[address] = value
                resp_pdu = pdu  # echo request

            else:
                # unsupported function
                resp_pdu = struct.pack("BB", function_code + 0x80, 1)  # exception code 1

            resp_length = len(resp_pdu) + 1
            resp_header = struct.pack(">HHHB", transaction_id, protocol_id, resp_length, unit_id)
            conn.sendall(resp_header + resp_pdu)
    finally:
        print(f"Client disconnected: {addr}")
        conn.close()

def plc_scan():
    global COILS, REGISTERS, RULES

    context = {"COILS": COILS, "REGISTERS": REGISTERS}

    while True:
        for rule in RULES:
            rule(context)
        time.sleep(0.1) # simulate PLC scan cycle (100ms)

def main():
    global RULES
    RULES = compile_rules("examples/simple_logic.st")  # Load and compile ST logic
    threading.Thread(target=plc_scan, daemon=True).start()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Modbus TCP PLC listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()