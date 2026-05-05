def load_logic_file(filename):
    rules = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):  # ignore empty lines and comments
                continue
            if "=" not in line:
                raise ValueError(f"Invalid logic line: {line}")
            
            left, right = line.split("=", 1)
            left = left.strip()
            right = right.strip()

            rule = {
                "target": left,
                "expression": right
            }
            rules.append(rule)
    return rules