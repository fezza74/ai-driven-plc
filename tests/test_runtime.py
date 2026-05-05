import pytest
from virtual_plc.runtime import VirtualPLC

def test_initial_state():
    plc = VirtualPLC()
    assert isinstance(plc.coils, list)
    assert isinstance(plc.registers, list)
    assert all(c in (0, 1) for c in plc.coils)
    assert all(isinstance(r, (int, float)) for r in plc.registers)

def test_set_coil():
    plc = VirtualPLC()
    plc.set_coil(3, 1)
    assert plc.coils[3] == 1

def test_set_register():
    plc = VirtualPLC()
    plc.set_register(2, 123)
    assert plc.registers[2] == 123

def test_scan_runs_without_errors():
    plc = VirtualPLC()
    plc.scan()  # deve semplicemente non crashare
