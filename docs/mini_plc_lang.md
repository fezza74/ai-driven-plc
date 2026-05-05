# Mini PLC Language (ST Subset)

This document describes the simplified Structured Text language supported by the Virtual PLC.

---

## 1. Assignment

A rule assigns a value to a coil or register.

Examples:

COIL3 = NOT COIL1  
REG1 = REG0 + 10  

The left side must always be:

- COILx  
- REGx  

---

## 2. Boolean Operators

Supported boolean operators:

- AND  
- OR  
- NOT  

Example:

COIL2 = COIL0 AND COIL1  

---

## 3. Arithmetic Operators

Supported arithmetic operators:

- +  
- -  
- *  
- /  

Example:

REG1 = REG0 * 2  

---

## 4. Supported Types

- Coils: boolean values (0 or 1)  
- Registers: numeric values (integer or float)  

---

## 5. Limitations

The current language subset has the following limitations:

- No parentheses  
- No IF / THEN / ELSE  
- No timers  
- No comparison operators such as >, <, =  
- No nested expressions  

---

## 6. Planned Extensions

Future extensions may include:

- Timers (TON, TOF, TP)  
- Edge detection (R_TRIG, F_TRIG)  
- Comparison operators  
- Parentheses for expression grouping  
