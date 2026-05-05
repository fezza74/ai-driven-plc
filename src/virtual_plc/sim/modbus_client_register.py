import socket
import struct

HOST = "127.0.0.1"
PORT = 5020

def send_request(sock, function_code, payload, unit_id=1, transaction_id=1):
    pdu = struct.pack("B", function_code) + payload
    length = len(pdu) + 1
    header = struct.pack(">HHHB", transaction_id, 0, length, unit_id)
    sock.sendall(header + pdu)
    response_header = sock.recv(7)
    t_id, proto_id, length, u_id = struct.unpack(">HHHB", response_header)
    response_pdu = sock.recv(length - 1)
    return response_pdu

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    print("Connected to Modbus PLC")

    # write register 0 with value 1234
    payload = struct.pack(">HH", 0, 1234)
    response = send_request(s, 6, payload)
    print("Write Single Register response:", response)
    # read 4 registers from 0
    payload = struct.pack(">HH", 0, 4)
    response = send_request(s, 3, payload)
    fc = response[0]
    byte_count = response[1]
    data = response[2:2+byte_count]
    values = []
    for i in range(0, byte_count, 2):
        values.append(struct.unpack(">H", data[i:i+2])[0])
    print("Read Holding Registers:", values)