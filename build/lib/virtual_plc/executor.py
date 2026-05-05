from src.virtual_plc.parser import load_logic_file

def compile_rules(filename):
    paresed_rules = load_logic_file(filename)
    compiled_rules = []
    for rule in paresed_rules:
        target = rule["target"]
        expression = rule["expression"]
        # very basic compilation: just convert to Python syntax
        expr_py = expression.replace("AND", "and").replace("OR", "or").replace("NOT", "not")
        
        import re
        expr_py = re.sub(r"COIL(\d+)", r"COILS[\1]", expr_py)
        expr_py = re.sub(r"REG(\d+)", r"REGISTERS[\1]", expr_py)

        target_py = re.sub(r"COIL(\d+)", r"COILS[\1]", target)
        target_py = re.sub(r"REG(\d+)", r"REGISTERS[\1]", target_py)

        code = f"{target_py} = int({expr_py})"

        def make_rule(code_str):
            def rule_func(context):
                safe_globals = {
                    "int": int,
                    "max": max,
                    "min": min,
                }
                exec(code_str, safe_globals, context)

            return rule_func
        
        compiled_rules.append(make_rule(code))
    return compiled_rules