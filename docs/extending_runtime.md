# Extending the Virtual PLC Runtime

This guide explains how to add new features to the PLC runtime.

---

## 1. Adding New Instructions

To add new ST instructions:

1. Extend the parser to recognize the new syntax  
2. Add evaluation logic in the executor  
3. Update documentation and examples  

Example: adding comparison operators such as >, <, =.

---

## 2. Adding Timers (TON, TOF, TP)

Timers require:

- Internal state storage  
- Elapsed time tracking  
- Integration into the scan cycle  

A timer typically stores:

- Start time  
- Current elapsed time  
- Output state  

---

## 3. Adding Edge Detection (R_TRIG, F_TRIG)

Edge detection requires storing the previous cycle value of a signal.

Rising edge: previous = 0 and current = 1  
Falling edge: previous = 1 and current = 0  

This requires:

- A memory area for previous values  
- Updating it at each scan cycle  

---

## 4. Adding New Memory Areas

You can add:

- Inputs (I)  
- Outputs (Q)  
- Internal bits (M)  

To support them:

- Extend the memory model in runtime.py  
- Update the parser to recognize new tokens  
- Update the executor to evaluate them  

---

## 5. Adding Modbus TCP

The project includes a Modbus server module.  
To integrate it fully:

1. Map coils and registers to Modbus addresses  
2. Start the Modbus server in a background thread  
3. Synchronize Modbus writes with PLC memory  

---

## 6. Adding Hot-Reload of Logic

You can reload logic at runtime by:

- Watching the .st file for changes  
- Re-parsing the logic  
- Replacing the rule list in the runtime  

This allows editing logic without restarting the PLC.

---

## 7. Adding Custom HMI Widgets

To add new widgets:

1. Add HTML elements  
2. Add JavaScript handlers  
3. Add API endpoints  
4. Update CSS  

Examples:

- Lamps  
- Gauges  
- Trend charts  
- Buttons  
