from flask import Flask, render_template_string
import struct
import socket

HOST = '127.0.0.1'
PORT = 5020

app = Flask(__name__)

def read_coil():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        # function 1: Read Coils
        pdu = struct.pack('>BHH', 1, 0, 8)  # function code, starting address, quantity
        header = struct.pack('>HHHB', 1, 0, len(pdu)+1, 1)  # transaction id, protocol id, length, unit id
        s.sendall(header + pdu)

        resp_header = s.recv(7)
        resp_pdu = s.recv(3)
        byte_count = resp_pdu[1]
        data = resp_pdu[2:2+byte_count]

        coils = []
        for i in range(8):
            coils.append((data[0] >> i) & 1)
        return coils
    
def read_register():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        # function 3: Read Holding Registers
        pdu = struct.pack('>BHH', 3, 0, 4)  # function code, starting address, quantity
        header = struct.pack('>HHHB', 1, 0, len(pdu)+1, 1)  # transaction id, protocol id, length, unit id
        s.sendall(header + pdu)

        resp_header = s.recv(7)
        resp_pdu = s.recv(11)
        byte_count = resp_pdu[1]
        data = resp_pdu[2:2+byte_count]

        registers = []
        for i in range(0, byte_count, 2):
            registers.append(struct.unpack('>H', data[i:i+2])[0])
        return registers
        
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <mtitle>PLC HMI Dashboard</title>
    <meta http-equiv="refresh" content="5"> 
    <style>
        body { font-family: Arial; padding: 20px; }
        .box { padding: 10px; border: 1px solid #ccc; margin-bottom: 20px; }
        .coil { display: inline-block; width: 40px; height: 40px; margin: 5px;
                border-radius: 5px; text-align: center; line-height: 40px; }
        .on { background: #4CAF50; color: white; }
        .off { background: #ccc; }
    </style>
</head>
<body>
    <h1>PLC HMI Dashboard</h1>

    <div class="box">
        <h2>Coils</h2>
        {% for c in coils %}
            <div class="coil {{ 'on' if c else 'off' }}">{{ loop.index0 }}</div>
        {% endfor %}
    </div>

    <div class="box">
        <h2>Registers</h2>
        <ul>
        {% for r in registers %}
            <li>REG{{ loop.index0 }} = {{ r }}</li>
        {% endfor %}
        </ul>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    coils = read_coil()
    registers = read_register()
    return render_template_string(HTML_TEMPLATE, coils=coils, registers=registers)

if __name__ == "__main__":
    app.run(port=8080, debug=True)