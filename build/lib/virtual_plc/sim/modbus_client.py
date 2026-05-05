import socket
import struct
import time

HOST = "127.0.0.1"
PORT = 5020

def send_request(sock, function_code, payload, unit_id=1, transaction_id=1):
    pdu = struct.pack("B", function_code) + payload
    length = len(pdu) + 1
    header = struct.pack(">HHHB", transaction_id, 0, length, unit_id)
    sock.sendall(header + pdu)
    
    # receive header
    resp_header = sock.recv(7)
    t_id, proto_id, length, u_id = struct.unpack(">HHHB", resp_header)
    resp_pdu = sock.recv(length - 1)
    return resp_pdu

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("Connected to Modbus PLC on {}:{}".format(HOST, PORT))

        # write coil 0 ON
        payload = struct.pack(">HH", 0, 0xFF00)
        resp = send_request(s, 5, payload)
        print("Write Single Coil response:", resp)

        # read 8 coils starting from address 0
        payload = struct.pack(">HH", 0, 8)
        resp = send_request(s, 1, payload)
        fc = resp[0]
        byte_count = resp[1]
        data = int.from_bytes(resp[2:2+byte_count], "little")
        bits = [(data >> i) & 1 for i in range(8)]
        print("Read Coils:", bits)

        time.sleep(1)

if __name__ == "__main__":
    main()