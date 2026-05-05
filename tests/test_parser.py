from virtual_plc.parser import parse_logic

def test_parse_simple_logic():
    logic = """
    COIL1 = COIL0 AND COIL2
    REG1 = REG0 + 10
    """
    rules = parse_logic(logic)
    assert len(rules) == 2
    assert rules[0]["target"] == "COIL1"
    assert rules[1]["target"] == "REG1"
