# Virtual PLC – Architecture Overview

This document describes the internal architecture of the Virtual PLC Runtime.

---

## 1. Overview

The Virtual PLC is composed of five main subsystems:

1. Runtime – manages memory, scan cycle, and rule execution  
2. Parser – converts ST-like logic into internal rule structures  
3. Executor – evaluates parsed rules and updates memory  
4. HMI API – exposes REST endpoints for coils, registers, and state  
5. Web HMI – browser-based interface for interacting with the PLC  

The system mimics the behavior of a real PLC:  
a cyclic scan loop reads inputs, executes logic, and updates outputs.

---

## 2. Memory Model

The PLC exposes two memory areas:

- Coils: boolean outputs (0/1)  
- Registers: numeric values (int/float)

Default configuration: 16 coils, 16 registers.

---

## 3. Scan Cycle

The runtime executes a continuous loop:

1. Read current memory  
2. Evaluate all rules  
3. Write results to coils/registers  
4. Sleep for 100 ms  
5. Repeat  

This behavior matches industrial PLCs.

---

## 4. Parser

The parser accepts a simplified Structured Text (ST) syntax, such as:

COIL3 = NOT COIL1  
COIL2 = COIL0 AND COIL1  
REG1 = REG0 + 10  

It produces rule objects like:

target: COIL3  
expr: [NOT, COIL1]

---

## 5. Executor

The executor evaluates expressions using:

- Boolean operators: AND, OR, NOT  
- Arithmetic operators: +, -, *, /  
- Memory references: COILx, REGx  

The executor writes results back into the runtime memory.

---

## 6. HMI API (FastAPI)

Endpoints:

- GET /api/state  
- POST /api/coil/{index}/{value}  
- POST /api/register/{index}/{value}  

These endpoints allow the web HMI to interact with the PLC.

---

## 7. Web HMI

The HMI is built with:

- HTML templates (Jinja2)  
- JavaScript (fetch API)  
- CSS for layout  

Features:

- Clickable coils  
- Sliders for registers  
- Automatic refresh every 500 ms  

---

## 8. Data Flow Diagram

HMI → API → Runtime Memory → Logic Execution → Updated Memory → HMI

---

## 9. Extensibility

The architecture supports:

- Timers (TON/TOF/TP)  
- Edge detection (R_TRIG/F_TRIG)  
- Modbus TCP server  
- Custom widgets in the HMI  
- Hot-reload of ST logic  
