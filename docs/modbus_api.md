# Modbus API Integration

This document describes how the Virtual PLC integrates with Modbus TCP.

---

## 1. Address Mapping

A typical mapping between PLC memory and Modbus areas is:

- Coils → Modbus Coils (function codes 01 and 05)  
- Registers → Modbus Holding Registers (function codes 03 and 06)  

Suggested address ranges:

- Coils: addresses 0 to 15  
- Registers: addresses 40000 to 40015  

---

## 2. Reading Coils

Modbus function code 01 (Read Coils) is used to read boolean coil values.  
The server returns the current state of the PLC coils.

---

## 3. Writing Coils

Modbus function code 05 (Write Single Coil) is used to modify a coil.  
The PLC runtime must update its internal coil memory accordingly.

---

## 4. Reading Registers

Modbus function code 03 (Read Holding Registers) is used to read numeric registers.  
The server returns the current values stored in the PLC registers.

---

## 5. Writing Registers

Modbus function code 06 (Write Single Register) is used to write a numeric value into a register.  
The PLC runtime must update its internal register memory.

---

## 6. Synchronization With the Runtime

The Modbus server must:

- Read values directly from runtime.coils and runtime.registers  
- Write incoming Modbus updates into the same memory areas  
- Ensure thread‑safe access if the PLC scan cycle runs in parallel  

---

## 7. Example Use Cases

Modbus integration allows:

- Connecting SCADA systems  
- Connecting external simulators  
- Hardware‑in‑the‑loop testing  
- Interfacing with industrial tools and dashboards  
