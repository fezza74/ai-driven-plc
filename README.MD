# Virtual PLC Runtime

A lightweight and extensible PLC simulator written in Python.  
It includes a Structured Text–like logic engine, a cyclic scan loop, a REST API, a web-based HMI, and optional Modbus TCP integration.

---

## Features

- 16 coils and 16 registers  
- Simplified Structured Text (ST) parser  
- Rule executor with boolean and arithmetic operations  
- Cyclic scan loop (PLC-style)  
- FastAPI backend for REST communication  
- Web HMI built with HTML, CSS, and JavaScript  
- Optional Modbus TCP server  
- Easily extensible (timers, triggers, new memory areas)

---

## Project Structure

src/virtual_plc/  
• runtime.py – PLC memory and scan cycle  
• parser.py – ST-like logic parser  
• executor.py – rule evaluator  
• modbus_server.py – optional Modbus TCP server  
• hmi/  
  • app.py – FastAPI application  
  • templates/index.html – web HMI  
  • static/js/hmi_control.js – HMI logic  
  • static/css/ – styles  

examples/ – example logic files  
docs/ – documentation  
tests/ – pytest test suite  

---

## Getting Started

### Install dependencies

pip install -r requirements.txt

### Run the HMI

uvicorn virtual_plc.hmi.app:app --reload

Then open:

http://localhost:8000

---

## Writing Logic

Example of supported ST-like syntax:

COIL2 = COIL0 AND COIL1  
COIL3 = NOT COIL1  
REG1 = REG0 + 10  

Save your logic in a .st file and load it into the runtime.

---

## Documentation

Full documentation is available in the docs/ folder:

- docs/index.md – Documentation index
- docs/architecture.md
- docs/mini_plc_lang.md
- docs/extending_runtime.md
- docs/modbus_api.md
- docs/CHANGELOG.md
- docs/ROADMAP.md
- docs/CONTRIBUTING.md
- docs/ascii_architecture.md

---

## License

MIT License
